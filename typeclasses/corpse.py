"""
Corpse typeclass -- harvestable remains of a hunted creature.

A Corpse is spawned by Creature.at_death() (Task H3.2) and bridges hunting (H2)
to harvesting (H4). It stores the dead creature's data and computes its decay
stage *lazily*, on demand -- the same pattern as ResourceNode regeneration, with
no per-corpse ticker. State is derived from elapsed in-game time whenever a
player looks at or harvests it, so an idle corpse costs nothing.

Decay timeline (game-hours, from PolishedWorld_Creature_Harvesting_Design.md;
the world runs at 4x real time, so these are ~1/4 as long in real hours):

    fresh    0-12h    all parts, full quality
    stale    12-48h   soft parts degrading
    rotting  48-96h   soft parts mostly gone, hard parts remain
    skeleton 96h+     only bones

The age read against those thresholds comes from the decay clock
(`world/decay.py`; Decay Clock Decomposition DKD4, DKD5). The body's record,
started at creation and settled at every move, names the counter its room
reads -- indoors the sheltered one, season alone; outdoors the exposed one,
season x weather -- and a cellar's factor of 0.25. Cold slows it, heat and rain
speed it up, and the age never falls when the weather turns. A body from before
the clock is adopted the first time its age is read.
"""

import inflect

from evennia import AttributeProperty
from evennia.objects.models import ObjectDB
from evennia.objects.objects import DefaultObject
from evennia.utils import logger

from world import gametime_utils
from world import haven
from world import activity_log
from world import decay
from .objects import ObjectParent

_INFLECT = inflect.engine()

# Known by its path, as `world/encumbrance.py` knows it: no import of the class.
_COIN_PILE = "typeclasses.coin.CoinPile"


# Decay stage indices.
FRESH, STALE, ROTTING, SKELETON = 0, 1, 2, 3
_STAGE_NAMES = {FRESH: "fresh", STALE: "stale", ROTTING: "rotting", SKELETON: "skeletal"}

# Game-hour thresholds for stage transitions: fresh->stale, stale->rotting,
# rotting->skeleton. Straight from the harvesting design's decay timeline.
_DECAY_THRESHOLDS_HOURS = (12, 48, 96)

# Game-hours after death at which even the skeleton is spent and the corpse
# should be cleaned up: 96 (skeleton onset) + 48 (linger window) = 144.
_CORPSE_EXPIRY_HOURS = 144

_SECONDS_PER_GAME_HOUR = 3600

# The rates by season and weather live in `world/decay.py` (`SEASON_RATES`,
# `WEATHER_RATES`), where the clock and the death contract read them.


class Corpse(ObjectParent, DefaultObject):
    """
    The harvestable corpse of a hunted creature.

    Carries the dead creature's SIZ and harvest template (so H4 knows which parts
    it yields and how much), the in-game time of death, and a record of which
    parts have already been taken. Decay stage is *computed* from the decay
    clock's record (`db.decay`), never stored, so it is always correct without
    a ticker.
    """

    # --- Stored data --------------------------------------------------------
    # autocreate=True so every corpse has real db rows the harvest code reads
    # without None-guards. Defaults match the rabbit (the only creature so far).
    creature_type = AttributeProperty(default="rabbit", autocreate=True)
    creature_siz = AttributeProperty(default=4, autocreate=True)
    creature_natural_ap = AttributeProperty(default=0, autocreate=True)
    # Absolute in-game seconds at death. H3.2 MUST set this with the SAME
    # accessor (gametime_utils.get_absolute_gametime) so the diff is meaningful.
    death_time = AttributeProperty(default=0, autocreate=True)
    # {part_key: True} for parts already harvested. H4 atomic-claims into this.
    harvested = AttributeProperty(default=dict, autocreate=True)

    def at_object_creation(self):
        """Lock the corpse against pickup and default its time of death."""
        super().at_object_creation()
        # A whole carcass is not pocket loot -- you harvest parts from it in
        # place (H4). Mirrors Creature's get-lock and the design's "can't pick
        # up corpses normally".
        self.locks.add("get:false()")
        # Default death to "now" unless a caller already supplied it (H3.2 passes
        # it via create_object attributes). Guard against clobbering an explicit
        # value: passed attributes and at_object_creation can run in either order
        # depending on create path, and `not <nonzero>` keeps the real time.
        if not self.db.death_time:
            self.db.death_time = gametime_utils.get_absolute_gametime()
        # The decay clock's record (DKD3), at age 0 at the place it lies:
        # `create_object` has set the location before this hook runs
        # (evennia/objects/manager.py:97). A fault here must not take the body
        # with it -- a death would leave nothing -- so it is logged, and the
        # body is adopted the first time its age is read (`_adopted`).
        try:
            decay.start(self)
        except Exception:
            logger.log_trace(f"Corpse.at_object_creation: decay.start failed for {self.dbref}")

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        Settle the decay record at the new place (DKD3): the age so far is
        booked at the old place's pace, and the body reads its new room's
        counter and factor from here on. A staff `tel` fires this hook too; a
        raw assignment of `location` does not (Decay DKP15, a known hole).

        Evennia also calls this at creation, with `source_location` None
        (objects.py:1976), after `at_object_creation` has started the record.

        A body from before the clock is adopted first, at the rate of the
        place it has just reached (`_adopted`), since `settle` refuses a thing
        with no record. This hook must not
        raise (objects.py:1331), so a fault is logged and the body moves on;
        its next reading adopts or settles it.
        """
        super().at_post_move(source_location, move_type=move_type, **kwargs)
        try:
            self._adopted()
            decay.settle(self)
        except Exception:
            logger.log_trace(f"Corpse.at_post_move: decay settle failed for {self.dbref}")

    # --- Lazy decay ---------------------------------------------------------

    def _adopted(self):
        """
        Give a body with no decay record its record (DKD5), once.

        Hours used = the unscaled span since death x the rate at its place
        now (`decay.rate_at`). Outdoors that is what the old product (span x
        season x weather x cellar) read at this moment, so the body looks as
        it did the moment before; indoors the rain and snow no longer count
        (DKD4). From here on it only goes forward. A body that has a record is
        left alone, so a second reading adopts nothing.
        """
        if self.attributes.has(decay.RECORD_ATTR):
            return
        used = self._raw_elapsed_game_hours() * decay.rate_at(self)
        decay.start(self, used=used)

    def _raw_elapsed_game_hours(self):
        """
        Unscaled game-hours since death. Monotone: it only grows while the
        server runs, and it stands still while the server is down (the game
        clock is runtime-based).

        Decay reads it once, to adopt a body from before the clock
        (`_adopted`); after that the age is the record's. The owner's loot
        grace on PlayerCorpse reads this one: a clock no weather or place
        changes.

        max(0, ...) guards against a death_time in the apparent future (e.g. a
        gametime reset), clamping to "just died" rather than going negative.
        """
        now = gametime_utils.get_absolute_gametime()
        return max(0, now - int(self.db.death_time)) / _SECONDS_PER_GAME_HOUR

    def _elapsed_game_hours(self):
        """
        Effective game-hours since death: the body's age on the decay clock
        (`decay.age`), adopting a body from before the clock first.

        Each span is counted at the pace that held during it, so the age
        never falls when the weather turns (DKD4; BACKLOG *Decay time can run
        backwards when the weather turns*). The owner's grace still reads the
        unscaled clock (`_raw_elapsed_game_hours`).
        """
        self._adopted()
        return decay.age(self)

    @property
    def age_hours(self):
        """
        The body's age on the decay clock, in effective game hours: the
        public reader of `_elapsed_game_hours`, adopting a body from before
        the clock first. `harvest` gives every food it cuts this age (Food
        Decomposition FOD3; Cooking E3), read once per harvest.
        """
        return self._elapsed_game_hours()

    @property
    def decay_stage(self):
        """Decay stage 0 (fresh) .. 3 (skeleton), computed on demand. No ticker."""
        hours = self._elapsed_game_hours()
        stage = FRESH
        for threshold in _DECAY_THRESHOLDS_HOURS:
            if hours >= threshold:
                stage += 1
            else:
                break
        return stage  # 3 thresholds -> naturally bounded at SKELETON (3)

    @property
    def decay_stage_name(self):
        """Human-readable decay stage ('fresh' .. 'skeletal')."""
        return _STAGE_NAMES[self.decay_stage]

    @property
    def is_expired(self):
        """
        True once even the skeleton has lingered out its window -- the no-ticker
        equivalent of the design's "crumbles to dust" cleanup.

        This property *decides*; it never deletes. The callers that act on it
        (look, harvest, a player entering the room, the ambient sweeper NPC)
        all hand the deletion to `crumble()`, the single writer for expiry.
        """
        return self._elapsed_game_hours() >= _CORPSE_EXPIRY_HOURS

    # --- Expiry -------------------------------------------------------------

    def crumble(self):
        """
        End this corpse, leaving what it held in its room (DL1). The single
        writer (P-2) for corpse expiry.

        Callers decide *whether* the corpse has expired (`is_expired`); this
        method only carries that decision out, and it is the only code that
        does. Three call sites reach it and do nothing else:
        `PlayerCorpse.return_appearance` (look), `CmdHarvest` step 4 (harvest)
        and `Room.at_object_receive` (a player entering the room). There is no
        ticker.

        With a room, each held object -- an item or a `CoinPile` -- is moved
        to the room with `move_to(room, quiet=True)` and its hooks (DLD16): the
        room's `at_object_receive` pushes its viewers (W4.2) and sweeps only
        for an arrival with an account, so nothing here re-enters a sweep; a
        pile's `at_pre_move` admits a room (DL7 (3)). Only the carcass is
        deleted. An object that will not move is logged and stays inside, and
        the carcass's `delete()` sends it to its `home` (`clear_contents`):
        misplaced, never destroyed.

        With no room there is no floor (DL8 (4)): each object is deleted. A
        pile is deleted through its own guard, which hands its coin to the
        Treasury and writes a `sweep` line; with no Treasury the guard refuses,
        and the pile goes to its `home` with the carcass's deletion.

        The room's line is decided by state, not by which path called: the
        clause *what it held lies where it fell* appears only when something
        was held (DLD17). The `crumble` line carries `left`, what reached the
        room, and `lost`, what was deleted for want of one; a pile is never in
        `lost`, since its coin is swept and its `sweep` line says so (DLD18).

        Multiplayer note: commands run one at a time on the reactor, so the
        risk is not parallel deletion but a stale reference -- a look and a
        harvest, or a sweep, reaching an instance that is already gone. A
        second `delete()` on the same instance raises `ObjectDoesNotExist`, and
        `is_expired` on it raises (its Attributes are cleared). The pk check
        comes first and turns a repeated call into a quiet no-op.

        Returns:
            bool: True if the corpse crumbled, False if it was already deleted.
        """
        if not self.pk:
            return False
        contents = list(self.contents)
        room = self.location
        if room:
            held = ", and what it held lies where it fell" if contents else ""
            room.msg_contents(f"|xThe {self.key} finally crumbles to dust{held}.|n")
        # What happens to an item that then lies on the floor is OQ-DL1
        # (BACKLOG *Decay for an item that lies*): its own end, not the body's.
        left, lost = [], []
        for obj in contents:
            key = obj.key  # read before a move or a delete
            if room:
                try:
                    if obj.move_to(room, quiet=True):
                        left.append(key)
                    else:
                        logger.log_err(
                            f"Corpse {self.dbref} crumbling: {obj} ({obj.dbref}) "
                            f"refused the move to {room.dbref}; it goes to its "
                            f"home {obj.home}."
                        )
                except Exception:
                    logger.log_trace(
                        f"Corpse {self.dbref} crumbling: moving {obj} to "
                        f"{room.dbref} failed; it goes to its home."
                    )
            else:
                is_pile = obj.is_typeclass(_COIN_PILE, exact=False)
                if obj.delete() and not is_pile:
                    lost.append(key)
        # Launch Minimum L2.2: the corpse is its own actor (no player caused
        # this), so the line is written while it still has an id and a room --
        # after the contents, and before the carcass itself: a deleted
        # object's dbref reads "#None".
        activity_log.record(
            "crumble",
            self,
            owner=self.db.owner,
            left=left,
            lost=lost,
        )
        self.delete()
        return True

    # --- Appearance ---------------------------------------------------------

    def return_appearance(self, looker, **kwargs):
        """Append the current decay state to the corpse's description."""
        appearance = super().return_appearance(looker, **kwargs)
        return f"{appearance}\nIt looks {self.decay_stage_name}."


class PlayerCorpse(Corpse):
    """
    The remains of a dead player character.

    Inherits Corpse's lazy, tickerless decay wholesale: Corpse.at_object_creation
    stamps death_time (gametime_utils.get_absolute_gametime), locks the carcass
    against pickup (get:false()), and decay_stage/is_expired compute on demand.
    Unlike a creature Corpse it holds the player's REAL dropped objects, looted
    individually via ordinary get-locks -- not harvestable parts.

    Inherited creature_type/creature_siz defaults (rabbit/4) are meaningless here,
    and autocreate stores them on every player corpse. They stay harmless only
    because CmdHarvest refuses on is_player_corpse right after its expiry check,
    before any template lookup reads them. H7.1 keeps this class
    minimal; H7.3b adds the loot-access lock (get_from) and the CmdContainerGet
    integration.
    """

    # Distinguishes player corpses from creature corpses: CmdHarvest refuses
    # on it. autocreate=True stores True on every PlayerCorpse; a creature
    # Corpse has no such Attribute, so `corpse.db.is_player_corpse` is None
    # there -- the falsy answer the harvest guard relies on.
    is_player_corpse = AttributeProperty(default=True, autocreate=True)

    # Player loot deserves a more forgiving recovery window than a rabbit
    # carcass (144h). The visual decay pace is INHERITED unchanged (skeletal at
    # 96h); only the cleanup window extends, so the corpse -- and the loot it
    # still holds -- lingers as a skeleton until this point, giving a dead player
    # time to run back, with the first claim theirs (_PLAYER_GRACE_HOURS below).
    # Read on the decay clock like all decay (cold slows it, heat and rain
    # speed it), so the player contract promises "days", never this number.
    _PLAYER_EXPIRY_HOURS = 288

    # Owner-first loot grace (roadmap, Death-consequence policy (iii)): for
    # this many game-hours after death only the owner may take from the corpse;
    # then anyone may -- unless the body lies in a haven, where the claim lasts
    # for as long as it lies there (HV4, `grace_active`). A calibration knob,
    # not a contract term. UNSCALED game-hours (`_raw_elapsed_game_hours`), so
    # the weather can never re-lock an opened corpse; a staff hand can, by
    # flagging its room a haven, and taking the flag off opens a body past this
    # many hours at once (Haven Decomposition §11, 2). 72 = 3 game days = 18
    # real hours at TIME_FACTOR 4, a quarter of the neutral recovery window. It
    # must stay below the FASTEST possible expiry (288 / 3.0 in summer rain =
    # 96), or a body could crumble before anyone but its owner may touch it;
    # tests/test_death_contract.py derives that bound from `decay.fastest_rate()`.
    _PLAYER_GRACE_HOURS = 72

    # --- The name (Names K3, NM-T11) ------------------------------------------

    def owner_character(self):
        """The character this body was, or None if it no longer exists."""
        owner_id = self.db.owner
        if owner_id is None:
            return None
        owner = ObjectDB.objects.get_id(owner_id)
        return owner if hasattr(owner, "living_name") else None

    def _names(self, looker, count=1):
        """
        (singular, plural) as `looker` reads them: *the body of <the owner as
        the looker knows them>* (lock 3 B), *your body* for the owner (lock 4
        B), *a body* when the owner is gone.
        """
        words = _INFLECT.number_to_words(count, threshold=12)
        owner = self.owner_character()
        if owner is None:
            return "a body", f"{words} bodies"
        if looker is not None and looker == owner:
            return "your body", f"your {words} bodies"
        name = owner.living_name(looker)
        return f"the body of {name}", f"{words} bodies of {name}"

    def get_display_name(self, looker=None, **kwargs):
        """The body named as `looker` knows its owner; the key names nobody."""
        return self._names(looker)[0]

    def get_numbered_name(self, count, looker, **kwargs):
        """
        The body's own singular and plural, in place of Evennia's, which would
        put an article before *the body of* and store each reader's form as a
        searchable alias (objects.py, `get_numbered_name`) -- a recog any
        stranger could then search for. No alias is written here.
        """
        singular, plural = self._names(looker, count)
        if kwargs.get("return_string"):
            return singular if count == 1 else plural
        return singular, plural

    def at_object_creation(self):
        """Inherit the carcass get-lock + death stamp, then lock looting owner-first."""
        super().at_object_creation()   # get:false() + death_time default
        # Owner-first looting via the get_from lock. This is a DIFFERENT lock
        # from the inherited get:false(): get_from governs taking items OUT of
        # the corpse (CmdContainerGet), and is the first of two checks on
        # putting items IN: `put` asks it first (containers.py:265) and refuses
        # with db.put_err_msg -- unset here, so the contrib's generic line --
        # and whoever passes it, the owner always, is refused by
        # ObjectParent.at_pre_put_in with the same words. Nobody puts anything
        # into a body, in a haven or out (Haven Decomposition §4 P2). get
        # governs pocketing the carcass itself.
        # corpse_grace() (server/conf/lockfuncs.py) reads `owner`, the clock
        # and the body's room at access time, so the lock string never changes
        # and nothing has to fire when the grace ends or a haven is flagged.
        self.locks.add("get_from:corpse_grace()")
        # The command prints this on refusal and is the only writer of that line
        # (the lockfunc stays silent). Static on purpose: the time left is shown
        # by `look`, which can compute it. It promises no later day, since in a
        # haven none comes (HV-T3); a body made before keeps its old line.
        self.db.get_from_err_msg = "That body's belongings are still its owner's to reclaim."

    @property
    def grace_active(self):
        """
        True while only the owner may loot: for as long as the body lies in
        a haven (HV4), else for _PLAYER_GRACE_HOURS on the unscaled clock,
        which the weather never turns back. A staff flag on the room can.
        """
        return haven.is_haven(self.location) or (
            self._raw_elapsed_game_hours() < self._PLAYER_GRACE_HOURS
        )

    @property
    def is_expired(self):
        """Override the base 144h window with the longer player recovery window."""
        return self._elapsed_game_hours() >= self._PLAYER_EXPIRY_HOURS

    def return_appearance(self, looker, **kwargs):
        """
        Lazy expiry trigger + loot display + the owner's claim.

        On look: if the corpse has lingered past its recovery window, it -- and
        every item still inside -- crumbles away via `crumble()`, the single
        writer for expiry. This is one of three no-ticker triggers for the loot
        sink (harvest and a player entering the room are the others): items not
        recovered in time are destroyed with the body. (Coin is not an item in a
        corpse today; when it becomes one in Stage 5 it is swept, never
        destroyed -- see `crumble()`.) Otherwise we defer to the inherited
        appearance, which already lists contents via the {things} template
        slot, so a looter sees exactly what is left to take without needing
        CmdContainerLook. While the owner's grace runs, one line says whose
        claim it is and roughly how long it lasts -- the time-left half of the
        refusal that `get_from_err_msg` cannot carry; in a haven, that it lasts
        for as long as the body lies there, since there is no span to count.

        Multiplayer note: the first trigger past expiry crumbles the corpse;
        a later look/get finds nothing (a graceful "not found"), and a stale
        reference reaching `crumble()` again is a no-op, never a half-deleted
        corpse or a second delete.
        """
        if self.is_expired:
            self.crumble()
            return ""
        appearance = super().return_appearance(looker, **kwargs)
        if not self.grace_active:
            return appearance
        whose = "Your" if looker.id == self.db.owner else "Its owner's"
        # In a haven the claim has no end, so there is no span to count (HV4).
        if haven.is_haven(self.location):
            return (
                f"{appearance}\n{whose} claim on what it holds lasts for as "
                "long as it lies here."
            )
        # Local import: world.death_contract imports this module.
        from world.death_contract import format_game_span

        left = self._PLAYER_GRACE_HOURS - self._raw_elapsed_game_hours()
        return (
            f"{appearance}\n{whose} claim on what it holds lasts about "
            f"{format_game_span(left)} more."
        )

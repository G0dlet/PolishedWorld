"""
Creature typeclass.

Non-puppetable fauna that players hunt and fight: `hunt` is one Mongoose
Legend skill check (commands/hunting_commands.py, Task H2.2), `attack` is close
combat (world/fight.py), in which a creature defends with Evade. A Creature
takes no turn of its own -- it neither strikes nor flees -- until slice DR's
turn (Dangerous Rooms DRD3); what that turn will read is the species' data
below.

A Creature carries the data the downstream tasks read:

    siz              -- Mongoose Legend SIZ; scales harvest yield (H4).
    natural_ap       -- natural armour, the same at every location; the fight
                        reads it through `armour_at`, by
                        `creature_wounds.armour_points_of` (CE9, MLD8).
    harvest_template -- key into the harvest tables (H4.2); decides which parts
                        its corpse yields.
    flee_skill       -- opposed value the hunt check rolls against (H2.2).
    con              -- Mongoose Legend CON, set by the prototype; None for a
                        creature that has none and cannot be hurt (CE3, CE13).
    resilience       -- set only where the book's row leaves CON x 3 + 10
                        (CE7). Both are read through world.creature_wounds.
    evade            -- Evade %, the creature's defence in close combat.
    combat_actions   -- Combat Actions, the size of its pool. Both are set
                        by the prototype and None for a creature that does
                        not defend (Close Combat ML2); the fight reads them
                        through `evade_value` and `combat_actions_max`
                        (ML-T9), the hunt never does.
    temper           -- whether the species goes for prey by itself (DR4);
                        False on the class, the rabbit's answer. Read by
                        `has_temper`, and by the turn (DR-T16) and `hunt`
                        (DR-T11).
    strike_rank      -- the species' Strike Rank (DR6 (2)), read through
                        `strike_rank_value` for the opening beat (DR-T10).
    athletics        -- Athletics %, read for Knockback (DR-T21) and the
                        leap (DR-T22).
    natural_weapons  -- the natural weapons' rows, name -> skill, damage
                        and size in the weapon rows' keys (DR8 (2)), and a
                        verb and a noun if the species gives them; read by
                        `fighting_with` (DR-T9).
    leaps            -- whether the species opens a fight with a leap
                        (DR11 (1); DR-T22). All five are set by the
                        prototype, and a read writes no row (DR-T8).

What a creature's turn asks of anything in a room (Combat Design DR4;
Dangerous Rooms DRD5 (2)), False on `ObjectParent` as `is_body` is: a
creature is never prey (`is_prey`), and answers `has_temper` by its field.

What the fight asks a body (Close Combat MLD8) a creature answers by a
character's names: `fighting_with` (its natural weapon of the highest
skill, Dangerous Rooms DR-T9), `armour_at`, `evade_value`,
`strike_rank_value` (its field, DR-T10), `combat_actions_max`,
`is_helpless` (OUT or DYING), `physical_modifier` (0), and `note_fought`
and `attempt_skill_improvement`, which do nothing here -- a creature is
not stamped and has no skills to improve. `world/fight.py` never asks for
the class (tests/test_fight_census.py). `attack` asks `is_body` first,
True here and on a character, False on everything else (ML-T14b).

What the slot asks a body (Combat Design DR2; Dangerous Rooms DR-T1) a
creature answers by a character's names too: `may_hold_slot` (while it
lives) and `start_refusal` (OUT or DYING), so it holds the slot a
character holds.

What the creature's hurt stores -- `general_damage` and `damage_source` --
is not declared here: world.creature_wounds owns it, writes it only in its
door, and reads it through `damage_of` (CE-T2). `look` at a hurt creature
gains one line after its description, from `creature_wounds.hurt_of`
(CE12); its name, the search path, does not change.

A creature's death leaves a `slay` line in the activity log, with its
species, who struck and how (Combat Design DR13; Dangerous Rooms DR-T5):
`at_death` is told how by its three callers.

`at_death()` is intentionally a minimal stub here: it announces the kill and
removes the creature. Task H3.2 overrides the body to spawn a Corpse first, once
the Corpse typeclass (H3.1) exists. Defining the seam now lets the hunt command
(H2.2) call a stable method without H1.1 depending on code not yet written.
"""

from evennia import AttributeProperty
from evennia.objects.objects import DefaultObject

from .objects import ObjectParent
from evennia.utils import logger
from evennia.utils.create import create_object

from world import activity_log, body, creature_turn, creature_wounds, gametime_utils, gear, fight, names, wounds
from typeclasses.corpse import Corpse


class Creature(ObjectParent, DefaultObject):
    """
    A passive, huntable creature.

    Stationary, and it strikes no one until DR's turn reads its `temper` (DR4).
    It exists to be found in a room, hunted via a
    skill check, and converted into a harvestable corpse on death. It is a plain
    object (not a Character): no account, no cmdset, no per-creature AI ticker --
    renewability is handled centrally by CreatureSpawnScript (H1.3), which is far
    cheaper than per-creature scripts once many creatures exist.
    """

    # --- Mongoose Legend / harvest data -------------------------------------
    # autocreate=True so every creature has a real db.<attr> row that downstream
    # systems (hunt check, harvest yield) read without a None guard.
    siz = AttributeProperty(default=8, autocreate=True)
    natural_ap = AttributeProperty(default=0, autocreate=True)
    harvest_template = AttributeProperty(default="rabbit", autocreate=True)
    flee_skill = AttributeProperty(default=30, autocreate=True)

    # --- Constitution (Creatures CE3, CE7, CE13) ------------------------------
    # autocreate=False, unlike the four above, and written out because
    # Evennia's default is True: here None *is* the answer -- no CON, no Hit
    # Points -- so a row holding None says nothing, and a read must not write
    # one. Only the prototype writes them.
    con = AttributeProperty(default=None, autocreate=False)
    resilience = AttributeProperty(default=None, autocreate=False)

    # --- Close combat (Close Combat ML2) -------------------------------------
    # autocreate=False for the reason `con` has it: None is the answer -- a
    # creature without them does not defend (ML-T9) -- so a read must not
    # write a row. Only the prototype writes them. `flee_skill` is the
    # hunt's and stays apart (CE10).
    evade = AttributeProperty(default=None, autocreate=False)
    combat_actions = AttributeProperty(default=None, autocreate=False)

    # --- The species (Combat Design DR4, DR6, DR8; Dangerous Rooms DR-T8) ----
    # autocreate=False for `con`'s reason: the class's value is the answer
    # for a species that has none, and a read must not write a row, so a
    # creature made before these existed reads as one made after. Figures
    # and rows are None, flags False; only the prototype writes them.
    temper = AttributeProperty(default=False, autocreate=False)
    strike_rank = AttributeProperty(default=None, autocreate=False)
    athletics = AttributeProperty(default=None, autocreate=False)
    natural_weapons = AttributeProperty(default=None, autocreate=False)
    leaps = AttributeProperty(default=False, autocreate=False)

    def at_object_creation(self):
        """Lock the creature so it cannot be picked up, given, or traded."""
        super().at_object_creation()
        # get:false() -> `get <creature>` is refused. A live animal is not loot;
        # only its corpse (H3) is. This also blocks carrying a creature in
        # inventory or pushing it through barter as if it were an item.
        self.locks.add("get:false()")

    def get_display_desc(self, looker, **kwargs):
        """
        The description, then one line of how the creature fares (Creatures
        CE12), as `typeclasses/durable.py` adds its condition, then one line
        when it lies on the ground, `fight.LIES_IT` (DR10, DRD7 (3);
        Dangerous Rooms DR-T20). A creature OUT or DYING already lies and
        gets no second line; STANDING's *still on its feet* gives way to it.
        An unhurt creature, and one without CON (CE13), that does not lie
        gets the description back unchanged. It reads and writes nothing
        else, so any number of lookers may look at once.
        """
        base = super().get_display_desc(looker, **kwargs)
        hurt = creature_wounds.hurt_of(self)
        lying = fight.lies(self) and hurt not in (creature_wounds.OUT, creature_wounds.DYING)
        lines = [] if lying and hurt == creature_wounds.STANDING else [
            creature_wounds.LOOK_LINES.get(hurt)]
        if lying:
            lines.append(fight.LIES_IT)
        line = " ".join(text for text in lines if text)
        if not line:
            return base
        return f"{base}\n\n{line}" if base else line

    def name_in_sentence(self, looker=None, **kwargs):
        """
        This creature's name inside a sentence, as `looker` reads it: *the
        rabbit* (Close Combat MLD11). The definite article, because the body
        is already in the scene the line tells of; not Evennia's
        `get_numbered_name`, which gives *a rabbit*. A creature with a name
        of its own would need an override; none exists. For a `mapping`,
        hand `world.names.InSentence(self)`. Reads nothing else.

        Args:
            looker (Object, optional): who reads the sentence.

        Returns:
            str: the name with its article.
        """
        return f"the {self.get_display_name(looker, **kwargs)}"

    # --- Close combat: what the fight asks (Close Combat MLD8) ---------------
    # A character answers the same questions by the same names, so
    # `world/fight.py` never asks which kind of body it holds (the census in
    # tests/test_fight_census.py). What only a character has -- the stamp,
    # the improvement -- is here too, and does nothing.

    def armour_at(self, location):
        """
        The Armour Points that protect one Hit Location: the creature's
        natural armour, the same at every location, through its one reader
        `creature_wounds.armour_points_of` (CE9; MLD8). The location is
        checked as `gear.armour_at` checks a character's, so a wrong call
        fails on either body.

        Args:
            location (str): a key of `body.LOCATIONS`.

        Returns:
            int: 0 or more.

        Raises:
            ValueError: for a location the body does not have.
        """
        if location not in body.LOCATIONS:
            raise ValueError(
                f"unknown Hit Location {location!r}; expected one of {body.LOCATIONS}"
            )
        return creature_wounds.armour_points_of(self)

    def fighting_with(self):
        """
        What the creature strikes with (Combat Design DR8 (2); MLD8): the
        natural weapon of its highest skill, ties to the first in the
        prototype's order, as `gear.natural_weapon`'s row -- an item it is
        not (Dangerous Rooms OQ-DR8). It holds nothing, so it has no style
        and no second hand. It reads its field and writes nothing.

        Returns:
            fight.FightingWith: `main` the row, or None for a species with no
                natural weapon, which cannot attack.
        """
        best = None
        for name, fields in (self.natural_weapons or {}).items():
            if best is None or fields["skill"] > best[1]["skill"]:
                best = (name, fields)
        row = gear.natural_weapon(*best) if best is not None else None
        return fight.FightingWith(None, row, None, ())

    def shooting_with(self):
        """
        What the creature shoots with: nothing (Combat Design PJ10 (5);
        Projectiles PJD11 (3)). A character answers its launcher by the
        same name, so `world/fight.py` never asks which kind of body it
        holds.

        Returns:
            None
        """
        return None

    def evade_value(self):
        """
        Evade %, the field the prototype sets (ML2; MLD8).

        Returns:
            int or None: None for a creature that does not defend; its pool
                is 0, and the fight never asks.
        """
        return self.evade

    def athletics_value(self):
        """
        Athletics %, the field the prototype sets (DR10 (6); Dangerous Rooms
        DRD5 (1), DR-T21), read for *Knockback* and the leap.

        Returns:
            int or None: None for a species with none, which a blow does not
                knock down (the rabbit).
        """
        return self.athletics

    def size_value(self):
        """
        SIZ, the field (`siz`), read for *Knockback* (core p. 137; DR-T21).

        Returns:
            int
        """
        return self.siz

    def strike_rank_value(self):
        """
        Strike Rank, the field the prototype sets (Combat Design DR6 (2);
        MLD8), read for the opening beat: the species' printed figure, never
        worked out from characteristics a creature has not. It reads its
        field and writes nothing.

        Returns:
            int or None: None for a species with none, which has no opening.
        """
        return self.strike_rank

    def combat_actions_max(self):
        """
        The size of the creature's pool: its `combat_actions` field, the
        book's printed row and never the characteristics' rule (ML2; ML-T8).
        A creature without `evade` or `combat_actions` does not defend.

        Returns:
            int: 0 when either field is None.
        """
        if self.evade is None or self.combat_actions is None:
            return 0
        return self.combat_actions

    def at_pre_move(self, destination, move_type="move", **kwargs):
        """
        A creature that walks out under attack takes every attacker's free
        exchange (SR3, Close Combat ML-T24), as a character does; one that
        falls stays, one the free exchange lays on the ground among them
        (`fight.disengage`; DR-T26b). One that lies on the ground does not
        walk out, and nothing is said (DR10 (4); Dangerous Rooms DR-T20).
        Only a traverse, which the hunt's flight is too (Hunt Reconciliation
        HR-T2; HRD7); a teleport is free.
        """
        if move_type == "traverse" and fight.lies(self):
            return False
        if move_type == "traverse" and not fight.disengage(self):
            return False
        return super().at_pre_move(destination, move_type=move_type, **kwargs)

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        A creature that arrives away from home sets its walk home (DR7 (4);
        Dangerous Rooms DR-T14): `creature_turn.arrived` decides, and sets a
        delayed call or nothing. The hunt's flight comes here too, a
        traverse with its hooks (Hunt Reconciliation HR-T2; HRD7).
        """
        super().at_post_move(source_location, move_type=move_type, **kwargs)
        creature_turn.arrived(self)

    def is_helpless(self):
        """
        Whether a blow at the creature is a critical with no roll (HB1;
        MLD8): its stored state lies senseless, OUT or DYING (CE6, CE8).
        The kind alone is read, as `hurt_of` reads it for `look`, so the two
        agree; a STANDING creature at 0 or below is on its feet. It writes
        nothing.

        Returns:
            bool: False for a creature without a state, or without CON.
        """
        state = creature_wounds.state_of(self)
        return state is not None and state["kind"] in (
            creature_wounds.OUT, creature_wounds.DYING
        )

    def is_body(self):
        """
        Whether a fight can meet this: a creature is a body (Close Combat
        ML-T14b). `attack` asks the target, never its class; `ObjectParent`
        answers False for everything else.

        Returns:
            bool: True.
        """
        return True

    def has_temper(self):
        """
        Whether this creature goes for prey by itself (DR4 (1); DRD5 (2),
        DR-T8): its `temper` field, False on the class. A word one day is
        still a yes (BACKLOG *Animals as individuals*). It writes nothing.

        Returns:
            bool
        """
        return bool(self.temper)

    def at_attacked(self, attacker):
        """
        An attack on this creature has begun (DR9; Dangerous Rooms DRD3,
        DR-T13): `fight.begin` and `fight.turn_to` say so, and the creature's
        turn decides -- one with no temper flees. `world/fight.py` never
        imports `world/creature_turn.py`; this hook does.

        Args:
            attacker (Object): who attacks it.
        """
        creature_turn.attacked(self, attacker)

    def next_target(self, current):
        """
        Whom this creature strikes at a beat (DR5; Dangerous Rooms DR-T17):
        `fight._beat` asks, and the creature's turn chooses again with
        `current` kept -- another that stands when it has fallen, None when
        nobody is left. `world/fight.py` never imports the turn; this does.

        Args:
            current (Object): the fight's target now.

        Returns:
            Object or None
        """
        return creature_turn.next_target(self, current)

    def at_fight_ended(self):
        """
        This creature's fight has ended (DR3's fourth event; Dangerous Rooms
        DRD3, DR-T15): `fight` says so at each end of `_beat`, the slot
        already empty, and the creatures in its room look about.
        """
        creature_turn.look_about_soon(self.location)

    def at_fight_changed(self):
        """
        Nothing: a creature has no panel (Character Panel CLD5; CL-T8).
        `Character` carries the same hook, and pushes by it.
        """
        return None

    def may_be_surprised(self):
        """
        Whether HB3's surprise is read for this body: no (DR9 (3); DR-T13).
        A creature's slot holds a flight, a pursuit or the walk home, never
        a chore, and a blow must not break its flight off.

        Returns:
            bool: False.
        """
        return False

    def physical_modifier(self):
        """
        The modifier on the creature's physical tests: 0 (MLD8). It has no
        load, no fatigue gauge and no maimed location.

        Returns:
            int: 0.
        """
        return 0

    def note_fought(self):
        """
        Nothing: a creature is not stamped (ML13). It heals from its anchor
        (CE11), and nothing reads a stamp on it (MLD9).
        """
        return None

    def rolls_fumble_table(self):
        """
        Whether a fumbled attack or Evade rolls a table: a creature's does,
        the book's Natural Weapon Fumbles (core p. 130; Combat Design DR8
        (4); Dangerous Rooms DR-T25), which `fumble_table` names.

        Returns:
            bool: True.
        """
        return True

    def fumble_table(self):
        """
        Which table a creature's fumble rolls (DR8 (4); DR-T25): the
        Natural Weapon Fumbles, for each of its fumbles, an Evade's too.

        Returns:
            str: `fight.NATURAL`.
        """
        return fight.NATURAL

    def attempt_skill_improvement(self, skill_key, outcome, meaningful=True):
        """
        Nothing: a creature has no skills to improve (ML20; MLD8). The
        signature is `Character.attempt_skill_improvement`'s, so the fight
        calls both alike.

        Returns:
            None: as a character's gated-out attempt answers.
        """
        return None

    # --- The slot: what it asks (Combat Design DR2) ---------------------------
    # A character answers the same two questions by the same names, so
    # `world/timed_actions.py` never asks which kind of body it holds.

    def may_hold_slot(self):
        """
        Whether the creature may hold the timed-action slot (DR2; Dangerous
        Rooms DR-T1): while it lives. A creature dies by `at_death`, which
        deletes it, so a deleted one answers False; one that lies DYING
        lives, holds what it holds and begins nothing (`start_refusal`).

        Returns:
            bool
        """
        return bool(self.pk)

    def start_refusal(self):
        """
        The line the creature is told when it may begin nothing, or None
        (DR2; DR-T1): `wounds.OUT_COLD`, a character's line for the same
        thing, while it lies OUT or DYING -- the state `is_helpless` reads.
        Its `msg` drops the line: nobody plays a creature.

        Returns:
            str or None
        """
        if self.is_helpless():
            return wounds.OUT_COLD
        return None

    def apply_health_damage(self, amount, *, location, source=None, made=None,
                            how=None, quiet_clock=False):
        """
        The one door for a creature's hurt, with a character's name and
        arguments (Creatures CE9; Combat Design PV2, PD1): ML's blow and
        PJ's shot both come here. It puts the amount on the creature
        through `creature_wounds.damage`, which checks and writes, and
        carries out the death the answer gives (CE5).

        Args:
            amount (int): what got through the armour (WO6). 0 or less
                writes nothing.
            location (str): checked as a character's is (WO5) and not used:
                General Hit Points have no locations.
            source (Object, str or None): what dealt the blow; stored. Only
                an object reaches `at_death` as the killer -- a string, as
                the survival ticker gives a character, would be asked to
                `msg()` half-way through the death -- so anything else dies
                with no killer, and the room reads *dies*.
            made (dict or None): the attack roll's successful `skill_check`
                dict, when the source has one.
            how (str or None): how the hurt was dealt, which a death at
                this door hands to `at_death` for the `slay` line:
                `creature_wounds.HOW_BLOW` or `HOW_SHOT` (PJ12, PJD15).
                Left out, it is a blow; only the exchange knows a shot.
            quiet_clock (bool): a character's; taken and not used, since a
                creature has no wound's clock.

        Raises:
            ValueError: for a `how` outside `creature_wounds.DOOR_HOWS`
                (PJ-T1's STOPP 0), and from `creature_wounds.damage` --
                among them a creature without CON (CE13) -- each before
                anything is written.

        Returns:
            dict or None: the door's answer -- None if nothing was written,
                else its seven keys (`creature_wounds.damage`) -- for the
                caller to read. `dies` is whether this blow kills, by the
                rating or by the Critical Wound table (CE5, CE8).
        """
        # PJ-T1: the word is checked before `damage` writes, as a location
        # is (WO5), so a wrong word leaves no wound behind it.
        how = creature_wounds.HOW_BLOW if how is None else how
        if how not in creature_wounds.DOOR_HOWS:
            raise ValueError(
                f"apply_health_damage: how {how!r} is not one of "
                f"{sorted(creature_wounds.DOOR_HOWS)}"
            )
        outcome = creature_wounds.damage(self, amount, location, made, source=source)
        if outcome and outcome["dies"]:
            self.at_death(source if isinstance(source, DefaultObject) else None,
                          how=how)
        return outcome

    def at_death(self, killer=None, *, how, by=None):
        """
        Resolve this creature's death.

        H1.1 STUB: announce the kill and delete the creature. Task H3.2 will
        override this to spawn a Corpse (carrying siz / harvest_template /
        death_time) at this location *before* deleting, wiring the
        hunt -> corpse half of the loop.

        Args:
            killer (Object or None): the hunter, for messaging/attribution.
            how (str): how it died, for the `slay` line: one of
                `creature_wounds.HOW_BLOW` or `HOW_SHOT`, told by the door
                (PJ-T1), `HOW_WOUNDS` by the alarm and `HOW_HUNT` by `hunt`
                (DR-T5). Required, so a new
                road to death cannot leave it out.
            by (Object or None): who struck, for the `slay` line; None means
                the killer. The alarm passes the stored source, which may
                stand elsewhere while the room reads *dies* (DRD10 (3)).

        The `slay` line is the last step before the delete, after the corpse,
        so it is written exactly when the creature is deleted: here a step
        that raises leaves the creature alive, where a character's death
        guards each of its steps. Guarded itself: the log never stops the
        delete.

        Guarded against double resolution: if two actions race to kill the same
        creature in one tick, only the first does the work. H2.2 adds a
        hunt-time lock as the primary guard; this `pk` check is defence in depth.
        """
        if not self.pk:
            # Already deleted (e.g. resolved by a concurrent action this tick).
            return

        location = self.location
        if location:
            if killer:
                # The killer per reader (Names NM-T10); the creature through
                # `names.InSentence`, the rabbit with its article (MLD11). Its
                # corpse keeps the key.
                location.msg_contents(
                    "$You() fells $you(creature).", from_obj=killer, exclude=[killer],
                    mapping={"creature": names.InSentence(self)},
                )
                killer.msg(f"You fell {self.name_in_sentence(killer)}.")
            else:
                location.msg_contents(
                    "$You(creature) dies.", mapping={"creature": names.InSentence(self)}
                )

        # Spawn the harvestable corpse BEFORE deleting the creature, copying
            # the data H4 needs to compute yields. death_time uses the SAME
            # accessor as Corpse's lazy decay (gametime_utils.get_absolute_gametime)
            # so the elapsed-time diff is meaningful. We already hold `location`.
            create_object(
                Corpse,
                key=f"{self.key} corpse",
                location=location,
                attributes=[
                    ("creature_siz", self.db.siz),
                    ("creature_type", self.db.harvest_template),
                    ("creature_natural_ap", self.db.natural_ap),
                    ("death_time", gametime_utils.get_absolute_gametime()),
                    ("desc", f"The lifeless body of a {self.key}."),
                ],
            )

        try:
            self._record_slay(how, killer if by is None else by)
        except Exception:
            logger.log_trace(f"at_death: slay line failed for {self}")
        self.delete()

    def _species_of(self):
        """
        The species' key, its tag in the category `creature`, as the `death`
        line's cause reads a creature (`characters._cause_of`; DR-T2's
        convention); `unknown` without one. Never `key` (DR-T5).
        """
        species = self.tags.get(category="creature", return_list=True)
        return species[0] if species else "unknown"

    def _record_slay(self, how, by):
        """
        Write this death's `slay` line (DR13; DRD10 (3); DR-T5): `species`,
        `by` as `[dbref, key]` -- the log's form for another body -- or None
        when nothing that still exists struck, and `how`. The actor is the
        creature, the room `record`'s own.
        """
        striker = ([by.dbref, by.key]
                   if isinstance(by, DefaultObject) and by.pk else None)
        activity_log.record("slay", self, species=self._species_of(),
                            by=striker, how=how)

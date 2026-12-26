"""
Consumable item typeclasses: Food, Fish, WaterVessel and Drink.

Food is single-use (consumed entirely on eat). A WaterVessel carries water,
several draughts of one kind, and can be refilled at a water source; a Drink
is the WaterVessel one drinks from (a waterskin). Per-item values use
AttributeProperty so builders can inspect them with `examine` and override
them per prototype.

Gauge restoration is applied by the eat/drink commands (Task 4.2): Food ->
hunger, Drink -> thirst. These typeclasses only carry the data + a small
helper; they do not touch character traits themselves, keeping item and
command responsibilities separated.

Food is on the decay clock (Food Decomposition FO-T2; FOD2, FOD4): every
piece carries the clock's record (`world/decay.py`), and its age, read in
three stages by its `shelf_life`, ends it at three times that. A food is
ended by a reading (FOD4): the room's sweep for what lies on a floor
(`Room.sweep_expired`), `look` and `eat` for the one piece, and `inventory`
for the pack (`read_pack`). Nothing ends in a move hook.
"""

from evennia import AttributeProperty
from evennia.utils import logger
from evennia.utils.utils import inherits_from, iter_to_str

from typeclasses.durable import DurableObject
from typeclasses.objects import Object
from world import activity_log, decay, fishing, water


class Food(Object):
    """
    A single-use food item that restores hunger when eaten, and that spoils.

    The clock (FOD2): `at_object_creation` starts the record where the food
    is made, and `at_post_move` settles it wherever the food goes, so its age
    is counted at the pace of each place in turn -- a pack's (sheltered, or
    nothing in a statue's), a room's, a cellar's. A spawned food is born in
    no room and reads that until its first move. Both hooks log a fault and
    never raise, as the corpse's do: a food whose record failed is adopted at
    its first reading. So is a food from before the clock, with no hours
    used: it has no time of birth to count from, so it is fresh from then.

    The stages (FOD2): fresh below `shelf_life` effective hours, turning from
    1x, off from 2x, and ended (`is_expired`) from 3x. A look shows the
    stage's line from `stage_lines` -- never a number, and never in the name,
    so stacks and `eat meat` match as they did. The age is read, never
    stored, and every reader adopts first.
    """

    FRESH, TURNING, OFF = 0, 1, 2
    STAGE_NAMES = ("fresh", "turning", "off")
    # Each bound in multiples of `shelf_life` (Food Decomposition §3).
    TURNING_AT = 1
    OFF_AT = 2
    ENDS_AT = 3
    # What a reader says of a food past its end, as it is ended (FO-T5,
    # OQ-FO4 (b)). No verb to agree with the name: berries and meat alike.
    END_LINE = "There is nothing left of {name} but rot."
    # What `inventory` tells once of what has turned in the pack (FO-T6;
    # Decay DKP14); names listed, so no verb agrees with them.
    PACK_LINES = {
        1: "Something in your pack has begun to turn: {names}.",
        2: "Something in your pack has gone off: {names}.",
    }
    # The room's one line for the food a sweep ends (OQ-FO5): no names, no
    # count, however much there was. A corpse keeps its own line.
    ROOM_LINE = "|xWhat food lay here has rotted away.|n"
    DEFAULT_STAGE_LINES = (
        "It looks fresh.",
        "It has begun to turn.",
        "It has gone off.",
    )

    # How much hunger one serving restores.
    restore_amount = AttributeProperty(20, autocreate=True)
    # Message shown to the eater. {key} is replaced with the item's name.
    consume_message = AttributeProperty("You eat {key}.", autocreate=True)
    # Effective game hours a food is fresh; a prototype sets its own (§3).
    shelf_life = AttributeProperty(24, autocreate=True)
    # One line per stage, fresh to off, shown at a look (Tone Guide §5).
    stage_lines = AttributeProperty(DEFAULT_STAGE_LINES, autocreate=True)
    # The stage its bearer was last told of at `inventory` (DKP14): told
    # once. Not stored until it is first written.
    stage_told = AttributeProperty(0, autocreate=False)

    def at_object_creation(self):
        """Start the clock's record where the food is made (FOD2)."""
        super().at_object_creation()
        try:
            decay.start(self)
        except Exception:
            logger.log_trace(f"Food.at_object_creation: decay.start failed for {self.dbref}")

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        Settle the record at the new place (FOD2): the age so far is booked
        at the old place's pace. Evennia also calls this at an object's
        first save, with `source_location` None. A raw assignment of
        `location` runs no hook (Decay DKP15); for a trade between two packs
        the record already reads right, since every pack with a player reads
        sheltered at factor 1 (FO-T1; OQ-FO3, Adam, 2026-12-21). Nothing ends
        here: `get` calls `at_get` after the move, on an object that would be
        gone (lesson 615). This hook must not raise (objects.py:1331).
        """
        super().at_post_move(source_location, move_type=move_type, **kwargs)
        try:
            self._adopted()
            decay.settle(self)
        except Exception:
            logger.log_trace(f"Food.at_post_move: decay settle failed for {self.dbref}")

    def _adopted(self):
        """
        Give a food with no record its record, fresh, once (FOD2). A food
        that has one is left alone, so a second reading adopts nothing.
        """
        if self.attributes.has(decay.RECORD_ATTR):
            return
        decay.start(self)

    @property
    def age_hours(self):
        """Effective game hours this food has used (`decay.age`)."""
        self._adopted()
        return decay.age(self)

    @property
    def stage(self):
        """FRESH, TURNING or OFF, read from the age. No ticker."""
        hours = self.age_hours
        shelf = float(self.shelf_life)
        if hours >= self.OFF_AT * shelf:
            return self.OFF
        if hours >= self.TURNING_AT * shelf:
            return self.TURNING
        return self.FRESH

    @property
    def stage_name(self):
        """The stage's word, as the log writes it."""
        return self.STAGE_NAMES[self.stage]

    @property
    def is_expired(self):
        """
        True once the food has ended. This decides and never deletes: the
        callers that act on it hand the end to `crumble()`.
        """
        return self.age_hours >= self.ENDS_AT * float(self.shelf_life)

    def stage_line(self):
        """The line a look shows for the stage now."""
        lines = self.stage_lines or self.DEFAULT_STAGE_LINES
        return lines[self.stage]

    def hand_down(self, made):
        """
        Give `made`, the dried or the roast food just made of this one, what
        it should keep of it. The rack and the roast call this before this
        food is deleted. A portion of meat is like any other, and gives
        nothing; the age is the caller's.
        """

    def crumble(self, tell=True):
        """
        End this food: the single writer of a food's end (P-2), as the
        corpse's `crumble()` is of a body's. Callers decide whether it has
        ended (`is_expired`); this carries the end out.

        A food that is carried tells its bearer alone, `END_LINE`, never the
        room (Decay DKP14). A reader that ends several at once -- `eat`,
        `inventory`, the sweep -- or one that says the line itself -- `look`
        -- passes `tell=False` and says one line of its own.

        One `crumble` line, with the food as its actor: `stage`, the stage's
        word, and `in_room`, the outermost room it lay in -- the reserved
        `room` names where it was, which in a pack is the character. Written
        before the delete, since a deleted object's dbref reads "#None". No
        line to anyone here: the room's and the bearer's are FO-T6's.

        The pk check comes first, so a second call on a stale reference is a
        quiet no-op.

        Returns:
            bool: True if the food ended, False if it was already gone.
        """
        if not self.pk:
            return False
        room = decay.room_of(self)
        bearer = decay.holder_of(self) if tell else None
        line = END_LINE_FOR(self, bearer) if bearer is not None else None
        activity_log.record(
            "crumble",
            self,
            stage=self.stage_name,
            in_room=room.dbref if room is not None else None,
        )
        self.delete()
        if line is not None:
            bearer.msg(line)
        return True

    def return_appearance(self, looker, **kwargs):
        """
        Append the stage's line to the food's description (FOD2). A food past
        its end is ended by the look, which shows `END_LINE` in place of the
        description (FOD4; FO-T6 STOPP 0, point 3), as a look ends a player's
        body (`PlayerCorpse.return_appearance`).
        """
        if self.is_expired:
            line = END_LINE_FOR(self, looker)
            self.crumble(tell=False)
            return line
        appearance = super().return_appearance(looker, **kwargs)
        return f"{appearance}\n{self.stage_line()}"



class Fish(Food):
    """
    A caught fish (Fishing Design FD3; Fishing Decomposition FID11): a food
    that knows its species, its size and how hard the catch was on it. The
    dried and the roast fish are of this class too, and know their size alone
    (`hand_down`, FI-T9).

    `world.fishing.land` writes every field, and what the fish restores, once,
    at the catch. `damage` is no wear: a fish has no `condition`. It is hours
    already used when the clock started, so the clock alone says how fresh the
    fish is, and the harm's line at a look says why it will not keep.

    A look says the size and the harm in words, each on a line between the
    description and the stage. The centimetres and the kilograms are for the
    log: no text in the game counts in them, since every food is ENC 0. The
    name says neither, so that two of a species stack and `eat` can choose
    between them.
    """

    # What each of `fishing.FILL`'s bands looks like.
    SIZE_LINES = {
        fishing.SMALL: "There is little on it, a few mouthfuls.",
        fishing.MIDDLING: "It is a fair size, with a decent meal on it.",
        fishing.LARGE: "It is a large one, with as much meat on it as a rabbit.",
    }
    # A whole fish has no line.
    HARM_LINES = {
        "bruised": "It is bruised along one side, and will not keep as well.",
        "torn": "The hook has torn it open, and it will not keep long.",
    }

    # The catch, as `fishing.measure` drew it. None on a fish that was spawned
    # and never landed, which says nothing of its size. A dried or a roast one
    # has its `siz` and nothing more.
    species = AttributeProperty(None, autocreate=False)
    length_cm = AttributeProperty(None, autocreate=False)
    weight_kg = AttributeProperty(None, autocreate=False)
    siz = AttributeProperty(None, autocreate=False)
    # A key of `fishing.HARM`.
    damage = AttributeProperty("whole", autocreate=False)

    def get_display_desc(self, looker, **kwargs):
        """The description, then the size and the harm, a line each."""
        lines = [super().get_display_desc(looker, **kwargs)]
        if self.siz is not None:
            lines.append(self.SIZE_LINES[fishing.band_of(self.siz)])
        if self.damage in self.HARM_LINES:
            lines.append(self.HARM_LINES[self.damage])
        return "\n".join(lines)

    def hand_down(self, made):
        """Its size, and the fill that goes with it."""
        fishing.hand_down(self, made)


def END_LINE_FOR(food, looker):
    """`Food.END_LINE` with the food's name as `looker` sees it."""
    return Food.END_LINE.format(name=food.get_display_name(looker))


def _names(foods, looker):
    """Each name once, in the order met, as a list in words."""
    names = []
    for food in foods:
        name = food.get_display_name(looker)
        if name not in names:
            names.append(name)
    return iter_to_str(names, endsep=" and")


def read_pack(holder):
    """
    Read every food `holder` carries, containers included (FOD4; Decay
    DKP14), and return what to tell the holder before the list: one line
    for what has ended, which is ended here, quietly; then one line for what
    has turned, and one for what has gone off, since the holder was last
    told (`stage_told`). Each food is told of a stage once. Bounded as the
    walk out is (`decay._MAX_DEPTH`).

    Returns:
        list of str: the lines, in that order; empty when nothing is news.
    """
    foods = []
    level = list(holder.contents)
    for _ in range(decay._MAX_DEPTH):
        if not level:
            break
        deeper = []
        for thing in level:
            if inherits_from(thing, Food) and thing.pk:
                foods.append(thing)
            deeper.extend(thing.contents)
        level = deeper
    lines = []
    ended = [food for food in foods if food.is_expired]
    if ended:
        lines.append(Food.END_LINE.format(name=_names(ended, holder)))
        for food in ended:
            food.crumble(tell=False)
    news = {Food.TURNING: [], Food.OFF: []}
    for food in foods:
        if not food.pk:
            continue
        stage = food.stage
        if stage > food.stage_told:
            news[stage].append(food)
            food.stage_told = stage
    for stage in (Food.TURNING, Food.OFF):
        if news[stage]:
            lines.append(Food.PACK_LINES[stage].format(names=_names(news[stage], holder)))
    return lines


class WaterVessel(DurableObject, Object):
    """
    A vessel that carries water: draughts of one kind, filled and poured out.

    `drink`, `refill` and `empty` ask for this class (Water Vessels VSD2), so
    every vessel is filled, worn and emptied by the same rules. One that is
    not made to be drunk from -- anything but a `Drink`, below -- can be drunk
    from all the same, at the price of what is spilled (`DRINK_SPILL`).
    """

    # Survival Loop SL4/SL5. Wear per refill on DurableObject's 0-100 axis: a
    # crafted skin starts at 96/80/48/24 by band (world/recipes.py), which is
    # 12/10/6/3 refills. A vessel is replaced, not mended.
    REFILL_WEAR = 8
    mendable = False

    # Draughts that go over the side with each one drunk straight from the
    # vessel (VSD2, amended 2026-12-24). At 3 a bucket drunk from lasts as
    # long as a gourd of the same make, 6/5/4/3 draughts of 24/20/16/12, and
    # `pour` into a skin saves the rest. BACKLOG *Survival loop tuning*'s to
    # move; tests/test_leather_vessels.py pins the comparison.
    DRINK_SPILL = 3

    # Sips remaining and capacity.
    charges = AttributeProperty(5, autocreate=True)
    max_charges = AttributeProperty(5, autocreate=True)
    # Whether this container can be refilled at a water source.
    refillable = AttributeProperty(True, autocreate=True)
    # Survival Loop SL3: the kind of water inside ("fresh"; brine is Water
    # slice 3). None on a vessel filled before kinds existed reads as fresh
    # through held_kind() -- no backfill.
    water_kind = AttributeProperty(None, autocreate=False)

    def is_empty(self):
        """Return True if no sips remain."""
        return self.charges <= 0

    def held_kind(self):
        """
        The kind of water this vessel holds.

        Returns:
            str or None: None when empty; otherwise the stored kind, or
            "fresh" for a vessel filled before kinds were stored (SL3).
        """
        if self.is_empty():
            return None
        return self.water_kind or "fresh"

    def contents_line(self):
        """How full it is, and of what, for `look` (VS-T4b)."""
        return water.fullness_line(self.charges, self.max_charges, self.held_kind())

    def pour_out(self):
        """Empty the vessel: no sips left and no kind. Wears nothing (SL3)."""
        self.charges = 0
        self.water_kind = None

    def take_draught(self):
        """
        Take out one draught to drink, and what is spilled with it.

        The caller has already refused an empty vessel. The kind goes with
        the last of the water (SL3). Wears nothing.

        Returns:
            int: the draughts spilled, never more than were left.
        """
        spilled = min(self.DRINK_SPILL, self.charges - 1)
        self.charges -= 1 + spilled
        if self.is_empty():
            self.pour_out()
        return spilled

    def refill(self, kind="fresh"):
        """
        Refill to capacity with water of `kind`.

        The caller has already refused a vessel holding another kind
        (`refill`, SL3), so the kind is stamped, not compared.

        Args:
            kind (str): The source's `water_kind`.

        Returns:
            bool: True if anything was added; False if already full.
        """
        if self.charges >= self.max_charges:
            return False
        self.charges = self.max_charges
        self.water_kind = kind
        # Survival Loop SL4: every fill wears the vessel on the shared axis.
        # `refill` splits it on the dip after condition reaches 0 (is_broken),
        # so the last fill is still drunk.
        self.apply_wear(self.REFILL_WEAR)
        return True

    def room_left(self):
        """How many draughts more the vessel would take."""
        return self.max_charges - self.charges

    def pour_into(self, other):
        """
        Pour into `other`: as much as it has room for, or all there is.

        The caller has already refused an empty vessel, a full one, unlike
        kinds and a spent `other` (`pour`, VSD6), so nothing is asked here.
        `other` takes the kind and wears as at a source: without that a
        bucket would be a refill that costs a skin nothing. This vessel wears
        nothing, as when it is emptied.

        Args:
            other (WaterVessel): the vessel filled.
        """
        moved = min(self.charges, other.room_left())
        other.water_kind = self.held_kind()
        other.charges += moved
        self.charges -= moved
        if self.is_empty():
            self.pour_out()  # SL3: the kind goes with the last draught
        other.apply_wear(other.REFILL_WEAR)


class Drink(WaterVessel):
    """
    A vessel made to be drunk from: a sip restores thirst and spills nothing.

    A skin made before `WaterVessel` existed is stored under this class's
    path and is one without a migration (Water Vessels VSD2).
    """

    DRINK_SPILL = 0
    # How much thirst one sip restores.
    restore_amount = AttributeProperty(15, autocreate=True)
    consume_message = AttributeProperty("You drink from {key}.", autocreate=True)

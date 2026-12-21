"""
Consumable item typeclasses: Food and Drink.

Food is single-use (consumed entirely on eat). Drink is charge-based and
refillable (a waterskin holds several sips and can be refilled at a water
source). Per-item values use AttributeProperty so builders can inspect them
with `examine` and override them per prototype.

Gauge restoration is applied by the eat/drink commands (Task 4.2): Food ->
hunger, Drink -> thirst. These typeclasses only carry the data + a small
helper; they do not touch character traits themselves, keeping item and
command responsibilities separated.

Food is on the decay clock (Food Decomposition FO-T2; FOD2, FOD4): every
piece carries the clock's record (`world/decay.py`), and its age, read in
three stages by its `shelf_life`, ends it at three times that. Nothing yet
ends a food but a call to `crumble()`; `eat`, the sweep and `inventory`
read it from FO-T5 and FO-T6.
"""

from evennia import AttributeProperty
from evennia.utils import logger

from typeclasses.durable import DurableObject
from typeclasses.objects import Object
from world import activity_log, decay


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

    def crumble(self):
        """
        End this food: the single writer of a food's end (P-2), as the
        corpse's `crumble()` is of a body's. Callers decide whether it has
        ended (`is_expired`); this carries the end out.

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
        activity_log.record(
            "crumble",
            self,
            stage=self.stage_name,
            in_room=room.dbref if room is not None else None,
        )
        self.delete()
        return True

    def return_appearance(self, looker, **kwargs):
        """Append the stage's line to the food's description (FOD2)."""
        appearance = super().return_appearance(looker, **kwargs)
        return f"{appearance}\n{self.stage_line()}"


class Drink(DurableObject, Object):
    """A charge-based, refillable drink container that restores thirst."""

    # Survival Loop SL4/SL5. Wear per refill on DurableObject's 0-100 axis: a
    # crafted skin starts at 96/80/48/24 by band (world/recipes.py), which is
    # 12/10/6/3 refills. A vessel is replaced, not mended.
    REFILL_WEAR = 8
    mendable = False

    # How much thirst one sip restores.
    restore_amount = AttributeProperty(15, autocreate=True)
    # Sips remaining and capacity.
    charges = AttributeProperty(5, autocreate=True)
    max_charges = AttributeProperty(5, autocreate=True)
    # Whether this container can be refilled at a water source.
    refillable = AttributeProperty(True, autocreate=True)
    consume_message = AttributeProperty("You drink from {key}.", autocreate=True)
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

    def pour_out(self):
        """Empty the vessel: no sips left and no kind. Wears nothing (SL3)."""
        self.charges = 0
        self.water_kind = None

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

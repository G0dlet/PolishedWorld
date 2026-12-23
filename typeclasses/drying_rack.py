"""
The drying rack (Food Decomposition FO-T8; FOD5, Cooking CP11).

A frame of sticks and twine (`DryingRackRecipe`) that a player sets down under
open sky and hangs fresh raw meat on, with the containers' own commands:
`put venison on rack`, `get venison from rack`. Anyone may hang and anyone may
take (CQ12, for now).

A piece that arrives is stamped, in `HUNG_ATTR`, with the weather script's
*drying* counter as it stands (`world/decay.py`) and with who hung it. The
drying itself is the difference between the counter and the stamp, read on
demand (FO-T9): no ticker, and a rack in a wet week makes no progress. While
it hangs the piece is food in the open like any other and rots at the exposed
pace; taken down before it is done it is the raw meat it was, with the age it
has.

A rack that holds anything cannot be taken up. So the place of what hangs on
it never changes under it, and a piece dries where it was hung.
"""

from evennia.utils import logger
from evennia.utils.utils import inherits_from

from typeclasses.consumables import Food
from typeclasses.containers import Container
from world import decay
from world.prototypes import DRIED_FORMS

# The stamp on a piece that hangs: {"drying": the counter when it was hung,
# "by": who hung it, or None when nobody's hands did}.
HUNG_ATTR = "hung"


def dried_form(thing):
    """
    The prototype key of what `thing` dries to (`DRIED_FORMS`), or None. Read
    from the tag `spawn` gives everything it makes, so meat that was carried
    before there was a rack hangs too.
    """
    if not inherits_from(thing, Food):
        return None
    for raw, dried in DRIED_FORMS:
        if thing.tags.has(raw, category="from_prototype"):
            return dried
    return None


class DryingRack(Container):
    """
    A container that holds pieces, not ENC: `MAX_PIECES` of raw meat, which
    has no ENC to count. The contrib's `capacity` is not read here.
    """

    MAX_PIECES = 6

    # What the room reads when something is hung (CmdPut reads `put_line`).
    put_line = "$You() $conj(hang) {name} on {container}."

    # Each refusal in a line of its own (FO-T8 STOPP 0, val 5).
    CARRIED = "Set the rack down first."
    INDOORS = "Nothing dries indoors. The rack must stand in the open."
    NOT_MEAT = "Only raw meat can be hung to dry."
    NOT_FRESH = {
        Food.TURNING: "It has begun to turn. Only fresh meat is worth drying.",
        Food.OFF: "It has gone off, and is past drying.",
    }
    FULL = "There is no room left on the rack."
    LOADED = "Take down what hangs on the rack first."

    def at_object_creation(self):
        super().at_object_creation()
        # What `get` says when `at_pre_get` refuses, which is only when loaded.
        self.db.get_err_msg = self.LOADED

    def at_pre_get(self, getter, **kwargs):
        """Refuse to be taken up while anything hangs."""
        return not self.contents and super().at_pre_get(getter, **kwargs)

    def refusal(self, thing):
        """
        Why `thing` cannot be hung here now, or None when it can.

        Returns:
            str or None: the line for whoever tries.
        """
        place = self.location
        if place is None or place.location is not None:
            return self.CARRIED
        if place.db.is_indoor:
            return self.INDOORS
        if dried_form(thing) is None:
            return self.NOT_MEAT
        if thing.stage != Food.FRESH:
            return self.NOT_FRESH[thing.stage]
        if len(self.contents) >= self.MAX_PIECES:
            return self.FULL
        return None

    def at_pre_put_in(self, putter, target, **kwargs):
        """
        Refuse with a line that says why (`refusal`). Replaces the container's
        own check, which counts ENC, and sets the flag `CmdPut` reads (W4.2).
        """
        line = self.refusal(target)
        if line is None:
            return True
        putter.msg(line)
        putter.ndb._put_refused = True
        return False

    def put_order(self, things):
        """
        The order in which to hang from a stack of alike pieces: what may hang
        first, the oldest of it before the rest, as `eat` picks (FO-T8 STOPP
        0, val 4). A piece's name does not tell its age, so a turning piece on
        top of the pack must not hide a fresh one.
        """
        def key(thing):
            if dried_form(thing) is None:
                return (True, 0.0)
            return (thing.stage != Food.FRESH, -thing.age_hours)

        return sorted(things, key=key)

    def at_object_receive(self, moved_obj, source_location, move_type="move", **kwargs):
        """
        Stamp what is hung, once it hangs: a move that was refused leaves no
        stamp. A fault is logged and never raised, since `move_to` would answer
        that a move already made had failed (objects.py:1331).
        """
        super().at_object_receive(moved_obj, source_location, move_type=move_type, **kwargs)
        try:
            by = source_location
            if by is not None and not by.is_body():
                by = None
            moved_obj.attributes.add(
                HUNG_ATTR, {"drying": decay.counter(decay.DRYING), "by": by})
        except Exception:
            logger.log_trace(f"DryingRack.at_object_receive: no stamp for {moved_obj.dbref}")

    def at_object_leave(self, moved_obj, target_location, move_type="move", **kwargs):
        """Take the stamp off what is taken down: hung again, it starts again."""
        super().at_object_leave(moved_obj, target_location, move_type=move_type, **kwargs)
        moved_obj.attributes.remove(HUNG_ATTR)

"""
The drying rack (Food Decomposition FO-T8, FO-T9; FOD5, Cooking CP11).

A frame of sticks and twine (`DryingRackRecipe`) that a player sets down under
open sky and hangs fresh raw meat or fish on, with the containers' own commands:
`put venison on rack`, `get venison from rack`. Anyone may hang and anyone may
take (CQ12, for now).

A piece that arrives is stamped, in `HUNG_ATTR`, with the weather script's
*drying* counter as it stands (`world/decay.py`) and with who hung it. How far
it has dried is the difference between the counter and the stamp. At `NEEDED`
hours it is dry, and is replaced by its dried form (`DRIED_FORMS`), unless it
had gone off by then. While it hangs the piece is food in the open like any
other and rots at the exposed pace, so a wet spell can spoil it; taken down
before it is dry it is the raw meat it was, with the age it has.

The change is made at a reading, and there are three: a look at the rack, a
`get ... from` it, and the wake of the weather script (`read_all`), every two
game hours. The third is there since a reading knows how old a piece is and
not how old it was when it got dry: rain that fell after would count against
it, and meat hung before a night's sleep would be dry in time and rotten when
its owner came back (FO-T9 STOPP 0, val 2, measured against the game's own
weather). There is no script and no ticker of the rack's own.

A rack that holds anything cannot be taken up. So the place of what hangs on
it never changes under it, and a piece dries where it was hung.
"""

from evennia.prototypes.spawner import spawn
from evennia.utils import logger
from evennia.utils.utils import inherits_from, iter_to_str

from typeclasses.consumables import Food
from typeclasses.containers import Container
from world import activity_log, decay, weather
from world.prototypes import DRIED_FORMS

# The stamp on a piece that hangs: {"drying": the counter when it was hung,
# "by": who hung it, or None when nobody's hands did}.
HUNG_ATTR = "hung"

# Drying hours a piece needs: hours of clear weather in spring. Set against the
# weather the game rolls and not against a clear sky (FO-T9 STOPP 0, val 1;
# Adam, 2026-12-23): with rain a third of the time, meat two hours old gets
# dry before it goes off nine times in ten, and with the document's first
# number, 24, about one in five.
NEEDED = 12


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


def dry_by(piece, hours):
    """
    Move a hung `piece` along as `hours` hours of clear weather would: that
    much dried, and that much older. The one expression a test and the
    in-game protocol share, as `decay.age_by` is for an age (DKD5).
    """
    hung = dict(piece.attributes.get(HUNG_ATTR))
    hung["drying"] -= float(hours)
    piece.attributes.add(HUNG_ATTR, hung)
    decay.age_by(piece, hours)


def read_all():
    """
    Dry what is done on every rack in the world: the weather script's wake
    calls this (`WeatherScript.at_repeat`). A fault in one rack is logged and
    does not keep the others from being read. Nothing is ended here and no one
    is told anything: what has rotted away is told to whoever comes and looks.
    """
    for rack in DryingRack.objects.all():
        try:
            rack.dry_what_is_done()
        except Exception:
            logger.log_trace(f"drying_rack.read_all: {rack.dbref} was not read")


class DryingRack(Container):
    """
    A container that holds pieces, not ENC: `MAX_PIECES` of raw meat or fish,
    which have no ENC to count. The contrib's `capacity` is not read here.
    """

    MAX_PIECES = 6

    # What the room reads when something is hung (CmdPut reads `put_line`).
    put_line = "$You() $conj(hang) {name} on {container}."

    # Each refusal in a line of its own (FO-T8 STOPP 0, val 5).
    CARRIED = "Set the rack down first."
    INDOORS = "Nothing dries indoors. The rack must stand in the open."
    NOT_MEAT = "Only raw meat and fish can be hung to dry."
    NOT_FRESH = {
        Food.TURNING: "It has begun to turn. Only what is fresh is worth drying.",
        Food.OFF: "It has gone off, and is past drying.",
    }
    FULL = "There is no room left on the rack."
    LOADED = "Take down what hangs on the rack first."

    # The look's lines (FO-T9 STOPP 0, val 3): how far each piece has come, by
    # thirds of `NEEDED`; a word with nothing under it is not shown.
    WET, HALF, NEARLY, DRY, OFF = (
        "Still wet", "Half dry", "Nearly dry", "Dry", "Gone off")
    WEATHER_LINES = {
        "raining": "Nothing dries in the rain.",
        "snowing": "Nothing dries in the snow.",
        "foggy": "The fog slows the drying.",
    }
    EMPTY = "Nothing hangs on it."
    ENDED = "What hung here has rotted away."
    SOME_ENDED = "Some of what hung here has rotted away."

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
        Stamp what is hung to dry, once it hangs: a move that was refused
        leaves no stamp, and a piece already dry gets none. A fault is logged and never raised, since `move_to` would answer
        that a move already made had failed (objects.py:1331).
        """
        super().at_object_receive(moved_obj, source_location, move_type=move_type, **kwargs)
        try:
            if dried_form(moved_obj) is None:
                return
            by = source_location
            if by is not None and not by.is_body():
                by = None
            self._stamp(moved_obj, by)
        except Exception:
            logger.log_trace(f"DryingRack.at_object_receive: no stamp for {moved_obj.dbref}")

    def at_object_leave(self, moved_obj, target_location, move_type="move", **kwargs):
        """Take the stamp off what is taken down: hung again, it starts again."""
        super().at_object_leave(moved_obj, target_location, move_type=move_type, **kwargs)
        moved_obj.attributes.remove(HUNG_ATTR)

    def _stamp(self, piece, by=None):
        piece.attributes.add(HUNG_ATTR, {"drying": decay.counter(decay.DRYING), "by": by})

    # --- the drying (FO-T9) ---

    def dried_hours(self, piece):
        """
        Drying hours `piece` has had here. One with no stamp, whose stamping
        failed, is stamped now and starts from nothing.
        """
        if not piece.attributes.has(HUNG_ATTR):
            self._stamp(piece)
        return decay.counter(decay.DRYING) - float(piece.attributes.get(HUNG_ATTR)["drying"])

    def _is_done(self, piece):
        """
        True when a raw piece has had its hours and had not gone off when it
        had them. The hours past `NEEDED` are taken off its age first: it was
        dry by then, however late it is read.
        """
        if dried_form(piece) is None:
            return False
        over = self.dried_hours(piece) - NEEDED
        if over < 0:
            return False
        return piece.age_hours - over < piece.OFF_AT * float(piece.shelf_life)

    def dry_what_is_done(self):
        """Replace every piece that is done with its dried form."""
        for piece in list(self.contents):
            if self._is_done(piece):
                self._make_dried(piece)

    def _make_dried(self, piece):
        """
        The dried form in the raw piece's place, born fresh, with what the raw
        one hands down (`Food.hand_down`: a fish's size), and one `craft` line
        (OQ-FO10): the actor is who hung it, since the weather's wake has
        no reader to name, or the rack when nobody's hands did or they are
        gone; `in_room` is where the rack stands, since the reserved `room` is
        where the actor is now. The raw piece is deleted last, so a fault in
        the making is logged and leaves it hanging. What was half made is
        deleted, since every reading tries again and would leave another.
        """
        dried = None
        try:
            dried = spawn(dried_form(piece))[0]
            piece.hand_down(dried)
            if not dried.move_to(self, quiet=True, move_type="dry"):
                raise RuntimeError("the dried piece did not reach the rack")
        except Exception:
            logger.log_trace(f"DryingRack: {piece.dbref} was not dried")
            if dried is not None:
                dried.delete()
            return
        activity_log.record(
            "craft",
            piece.attributes.get(HUNG_ATTR)["by"] or self,
            recipe=dried.key,
            consumed=[piece.key],
            product=[dried.key],
            quality=None,
            tier=None,
            duration=None,
            in_room=self.location.dbref if self.location else None,
        )
        piece.delete()

    def read(self):
        """
        A reading by someone who is there: dry what is done, then end what has
        rotted away.

        Returns:
            str or None: the line for the reader when something was ended,
                `ENDED`, or `SOME_ENDED` when something still hangs.
        """
        self.dry_what_is_done()
        ended = [p for p in self.contents if inherits_from(p, Food) and p.is_expired]
        for piece in ended:
            piece.crumble(tell=False)
        if not ended:
            return None
        return self.SOME_ENDED if self.contents else self.ENDED

    def before_get_from(self, getter):
        """
        `CmdGet` calls this before it searches the rack (OQ-FO9), so that a
        piece dried at this reading can be named in the same command.
        """
        line = self.read()
        if line:
            getter.msg(line)

    def return_appearance(self, looker, **kwargs):
        """Read the rack, then show it, below what has rotted away."""
        line = self.read()
        appearance = super().return_appearance(looker, **kwargs)
        return f"{line}\n{appearance}" if line else appearance

    def _word(self, piece):
        """The look's word for one piece."""
        if inherits_from(piece, Food) and piece.stage == Food.OFF:
            return self.OFF
        if dried_form(piece) is None:
            return self.DRY
        third = self.dried_hours(piece) * 3 / NEEDED
        return self.WET if third < 1 else self.HALF if third < 2 else self.NEARLY

    def get_display_things(self, looker, **kwargs):
        """
        In place of *You see*: a line for each word that has pieces under it,
        and what the weather does to those still drying.
        """
        words = {word: [] for word in (self.WET, self.HALF, self.NEARLY, self.DRY, self.OFF)}
        for piece in self.contents_get(content_type="object"):
            words[self._word(piece)].append(piece)
        lines = [
            f"|w{word}:|n {self._listed(pieces, looker)}."
            for word, pieces in words.items() if pieces
        ]
        if not lines:
            return self.EMPTY
        if words[self.WET] or words[self.HALF] or words[self.NEARLY]:
            line = self.WEATHER_LINES.get(weather.get_current_weather())
            if line:
                lines.append(line)
        return "\n".join(lines)

    @staticmethod
    def _listed(pieces, looker):
        """The pieces by name, counted, as a room lists its things."""
        names = {}
        for piece in pieces:
            names.setdefault(piece.get_display_name(looker), []).append(piece)
        return iter_to_str([
            same[0].get_numbered_name(len(same), looker, key=name, return_string=True)
            for name, same in sorted(names.items())
        ], endsep=" and")

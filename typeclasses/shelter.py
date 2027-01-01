"""
What keeps rain and snow off a body outdoors (Shelter Decomposition RO-T1;
Housing Design BP8, Temperature Design KP6 and KQ9).

A shelter stands in a room and has places. A body that stands there and asks
gets a free one, first come, first served, and keeps it until it has left: no
command is typed for it (ROD1).

    over(body)  -> the shelter that keeps rain and snow off `body`, or None
    seek(body)  -> the same, and tells a body that finds no place why (RO-T7)

`seek` is asked by `world/wet.py` when something falls. A look at a shelter says
who has a place and what is left, and gives none. What falls on the room is
still `typeclasses/fire.py`'s question, `wet_over(room)`, and so is what of it
reaches a fire, `wet_over_fire(room)`, which asks `stands_in(room)` here (ROD2;
RO-T4). That module imports this one; it is called back by `LeanTo.crumble`,
`Tent.fall` and `Tent.take_down`.

The lean-to is one of them, built by `build lean-to`
(`commands/shelter_commands.py`; RO-T2). The weather wears it, and the same
command renews it (ROD4; RO-T3). It holds one record on `world/decay.py`'s
clock, and its state, its name and its end are worked out at a reading: there
is no script and no ticker. Whoever asks for shelter is a reader too, so one
who sits under it as the rain takes it is told.

The tent is the other: a thing one carries, pitched by `pitch tent` and taken
down by `take down tent` (ROD5, ROD6; RO-T5). It is somebody's. One of its
places is always the pitcher's, and the others are for those let in by `invite`
(OQ-RO6). All that makes it pitched is one stamp, and any move takes that off.
The weather wears it while it is pitched, a point of its condition for every
TENT_POINT_HOURS (ROD5; RO-T6). At nothing it stands no more, and is still
pitched: anyone may take it down, and `repair` mends it in the hand.

A shelter is dry and not warm (ROD8). `is_indoor` stays as it is, so the
regime, the weather's lines, the garments' wear and what lies on the ground
read the open sky as before.
"""

from evennia.utils import delay, logger
from evennia.utils.utils import int2str, iter_to_str

from typeclasses.durable import DurableObject
from typeclasses.objects import Object
from world import activity_log, client_state, decay

# What a lean-to takes, and the real seconds it takes to build (ROD3). No book
# has one; the numbers are starting values.
LEAN_TO_STICKS = 6
LEAN_TO_FIBRES = 4
LEAN_TO_SECONDS = 60
# Exposed hours it stands (ROD4): about two real days in spring, one in summer
# and six in winter (Shelter Decomposition section 4, 1).
LEAN_TO_HOURS = 240

# The real seconds a tent takes to pitch (ROD5): two game minutes, and *Arms of
# Legend* has "a few".
TENT_SECONDS = 30
# The exposed hours that take a point of a pitched tent's condition (ROD5): one
# that is whole lasts about eleven real days in spring (Shelter Decomposition
# section 4, 1).
TENT_POINT_HOURS = 12
# The stamp on a tent that is pitched: {"by": who pitched it, "guests": those
# they have invited, "exposed": the weather's counter, to which its wear is
# charged}. A character that is deleted reads as None there.
PITCHED_ATTR = "pitched"
# The hours under a point it had when it was last taken down. They count at the
# next pitching: an evening is some nine, and would else never wear it.
HOURS_LEFT_ATTR = "hours_left_over"


def stands_in(room):
    """The shelters in `room` that stand, of every kind. A reading: it ends nothing."""
    return [thing for thing in room.contents
            if thing.is_typeclass(Shelter, exact=False) and thing.stands]


def over(body):
    """
    The shelter that keeps rain and snow off `body`, or None.

    A body that has a place keeps that one. The free places are looked at
    after, so that nobody has a place in two shelters; and first where one is
    kept for this body, so that whoever has a tent leaves the lean-to to
    others. Asking is what takes a place, what ends a lean-to that is past its
    life, and what charges a tent for the weather.
    """
    room = body.location
    if room is None:
        return None
    end_fallen(room)
    for tent in tents_in(room):
        tent.charge()
    standing = stands_in(room)
    for shelter in standing:
        if body in shelter.under():
            return shelter
    standing.sort(key=lambda shelter: not shelter.keeps_for(body))
    return next((shelter for shelter in standing if shelter.take_place(body)), None)


def seek(body):
    """
    `over(body)` for the survival tick, which tells a body that finds no place
    beside a shelter why, once.

    What was told is `ndb.left_out_told`, the line itself, so another answer is
    told too. A place empties it, and so do a walk and a login
    (`Character.at_post_move`, `at_post_puppet`). Clear weather does not: it
    turns too often.
    """
    found = over(body)
    line = None if found else _why_left_out(body)
    if line and line != body.ndb.left_out_told:
        body.msg(f"|y{line}|n")
    body.ndb.left_out_told = line
    return found


def _why_left_out(body):
    """
    Why no shelter in the room has a place for `body`; None if none stands
    there. A full one that would have had it comes before one that is closed.
    """
    standing = stands_in(body.location) if body.location else []
    if not standing:
        return None
    return next((shelter.NO_ROOM for shelter in standing if shelter.open_to(body)),
                Tent.NOT_INVITED)


def tents_in(room):
    """The tents that are pitched in `room`, worn through or not; one that lies there is none."""
    return [thing for thing in room.contents
            if thing.is_typeclass(Tent, exact=False) and thing.pitched]


def lean_to_in(room):
    """The lean-to in `room`, or None. A room holds one (ROD4)."""
    return next((thing for thing in room.contents
                 if thing.is_typeclass(LeanTo, exact=False)), None)


def end_fallen(room):
    """
    End a lean-to in `room` that is past its life, so that it is in nobody's
    way, and let a tent there that the weather has worn through give way.
    `Room.sweep_expired` ends more than this and is for an arrival; this is for
    whoever is there already.
    """
    for thing in _fallen_in(room):
        thing.fall()


def end_fallen_soon(room):
    """
    `end_fallen(room)` on the reactor's next turn, for whoever only reads and
    may be in the middle of a list that holds the shelter.

    Returns:
        bool: True if there is one to end.
    """
    if not _fallen_in(room):
        return False
    delay(0, end_fallen, room)
    return True


def _fallen_in(room):
    """The shelters in `room` that are over, and of which nobody has been told."""
    return [thing for thing in room.contents
            if thing.is_typeclass(Shelter, exact=False) and thing.has_fallen]


class Shelter(Object):
    """
    The base of what one can stand under. It has no places of its own; what
    is built on it says how many, and when it no longer stands.

    Who is under it is kept in `ndb` and never stored: a reload forgets it,
    and the next survival tick deals the places out again.
    """

    # How many bodies it keeps dry.
    PLACES = 0
    # Where one is who has a place, as a look says it.
    WHERE = "under it"
    # Told by the tick to one it would have had.
    NO_ROOM = "There is no room left under the shelter."

    # Whether it keeps anything off now.
    stands = True
    # Whether it is over and nobody has been told: `fall()` is owed. A reading,
    # and never a write.
    has_fallen = False

    def under(self):
        """
        Those who have a place, first come first; a copy.

        Whoever is gone is passed over here, at the reading, and not at the
        step out: no walk in the game has to ask about shelters. It writes
        nothing, since a look asks too: `take_place` drops them.
        """
        return [body for body in self.ndb.under or () if self._may_stay(body)]

    def take_place(self, body):
        """
        Give `body` a place if one is free. The caller has seen that it has
        none already.

        Returns:
            bool: True if it got one.
        """
        under = self.under()
        if len(under) >= self.PLACES or not self._may_stay(body):
            return False
        self.ndb.under = [*under, body]
        return True

    def keeps_for(self, body):
        """Whether a place here is meant for `body` and not for just anyone."""
        return False

    def open_to(self, body):
        """Whether `body` would have a place here if one were free."""
        return True

    def places_line(self, looker):
        """
        Who has a place, by the names `looker` knows them by and `looker`
        first, and what room is left. A reading: it gives nobody a place.
        """
        # Imported at the call: characters.py reaches this module by world/wet.py.
        from typeclasses.characters import capital

        under = self.under()
        names = ["you"] if looker in under else []
        names += [body.living_name(looker) for body in under if body != looker]
        left = self._room_left(looker, "more" if names else self.WHERE)
        if not names:
            return left
        verb = "is" if len(names) == 1 and looker not in under else "are"
        return f"{capital(iter_to_str(names, endsep=' and'))} {verb} {self.WHERE}. {left}"

    def _room_left(self, looker, more):
        """The free places in words; `more` ends *There is room for two ...*."""
        free = self.PLACES - len(self.under())
        if not free:
            return "There is no room for more."
        return f"There is room for {int2str(free)} {more}."

    def _may_stay(self, body):
        """
        Whether `body` can hold a place: one that is in the room where this
        stands, as a deleted one is not, and is no statue. A thing that cannot
        say whether it is one, as a creature cannot, holds none (OQ-RO3).
        """
        return body.location == self.location and not getattr(body, "is_statue", True)


class LeanTo(Shelter):
    """
    Sticks and fibre put up against the weather, with places for two (ROD1,
    ROD3). It belongs to nobody, and stays where it was built.

    It ends after LEAN_TO_HOURS on the *exposed* counter (ROD4) and keeps two
    dry until then. Its state, by thirds of that life, shows in its display
    name, as a fire's does; the key stays `lean-to`, which is what a player
    types.
    """

    PLACES = 2
    NO_ROOM = "There is no room left under the lean-to."

    SOUND, SAGGING, FAILING = "lean-to", "sagging lean-to", "failing lean-to"
    DESCS = {
        SOUND: "A slope of sticks, lashed with plant fibre and set with its back to "
               "the weather. There is not much room under it.",
        SAGGING: "The slope has begun to sag. Some of its sticks have slipped, and the "
                 "fibre that holds them is fraying. It could do with new sticks and "
                 "fibre.",
        FAILING: "The whole slope leans, and creaks when the wind takes it. A few frayed "
                 "strands hold what sticks there are. It will not stand much longer "
                 "without new sticks and fibre.",
    }
    FALLS = "|xThe lean-to gives way, and the weather scatters what is left.|n"

    def at_object_creation(self):
        """
        Start the clock where it is built. A fault is logged and never
        raised, as a food's is: the first reading starts it instead.
        """
        super().at_object_creation()
        self.locks.add("get:false()")
        self.db.get_err_msg = "A lean-to stays where it was built."
        try:
            decay.start(self)
        except Exception:
            logger.log_trace(f"LeanTo.at_object_creation: decay.start failed for {self.dbref}")

    # --- the reading ---

    @property
    def age_hours(self):
        """Exposed game hours it has stood since it was built or renewed."""
        if not self.attributes.has(decay.RECORD_ATTR):
            decay.start(self)
        return decay.age(self)

    @property
    def is_expired(self):
        """
        True once it is past its life. This decides and never deletes: whoever
        acts on it hands the end to `crumble()`.
        """
        return self.age_hours >= LEAN_TO_HOURS

    @property
    def stands(self):
        """One past its life keeps nothing off, swept or not."""
        return not self.is_expired

    @property
    def has_fallen(self):
        """Past its life: it is gone once that has been told."""
        return self.is_expired

    @property
    def word(self):
        """Its state in words, by thirds of its life."""
        thirds = self.age_hours * 3 / LEAN_TO_HOURS
        if thirds < 1:
            return self.SOUND
        return self.SAGGING if thirds < 2 else self.FAILING

    @property
    def wants_mending(self):
        """Whether new sticks would do it any good yet (OQ-RO1)."""
        return self.word != self.SOUND

    # --- what is done to it ---

    def renew(self):
        """New sticks: its whole life again, and never more than that."""
        decay.start(self)
        client_state.push_room_soon(self.location)

    def fall(self):
        """Its end, as any shelter's."""
        self.crumble()

    def crumble(self):
        """
        End this lean-to: the single writer of its end (P-2), as a fire's
        `crumble()` is. The room gets one line and the activity log one
        `crumble`. Then a fire that it kept the rain off is read, so whoever
        sits there reads why it went out (ROD2).

        Returns:
            bool: True if it ended, False if it was already gone.
        """
        if not self.pk:
            return False
        # Imported at the call: it imports this module.
        from typeclasses import fire

        room = self.location
        if room:
            room.msg_contents(self.FALLS)
        activity_log.record("crumble", self)
        self.delete()
        if room:
            fire.read_in(room)
        return True

    # --- how it reads ---

    def get_display_name(self, looker=None, **kwargs):
        """The state's word: the key is what is typed, not what is seen."""
        return self.word

    def get_display_desc(self, looker, **kwargs):
        """The state's description, and who is under it while it stands."""
        desc = self.DESCS[self.word]
        return f"{desc}\n\n{self.places_line(looker)}" if self.stands else desc

    def return_appearance(self, looker, **kwargs):
        """A look at one past its life shows it, and then it falls (RO-T4)."""
        if self.location:
            end_fallen_soon(self.location)
        return super().return_appearance(looker, **kwargs)


class Tent(DurableObject, Shelter):
    """
    Cloth over poles, carried until it is pitched, with places for four
    (ROD1, ROD5; *Arms of Legend*).

    Pitched, it is a shelter and cannot be lifted; `take_down` is what gives
    it back. It is pitched by the stamp `PITCHED_ATTR` alone, which
    `at_post_move` takes off however it is moved, so a tent that is carried or
    lies about is never one that stands. A tent whose pitcher has been deleted
    is anyone's: to shelter in, and to take down (ROD6).

    `pitched` and `stands` are two questions. The weather takes a point of its
    condition for every TENT_POINT_HOURS it is pitched (ROD5), and at nothing
    it keeps nothing off and stands no more. It is pitched all the same, until
    somebody takes it down, and that may be anyone (ROD6).

    The wear is worked out at a reading, `condition_now`, which writes nothing;
    `charge` writes the whole points, and `fall` the last one, since the room is
    to be told of it.

    The key stays `tent`. While it is pitched it is seen as *pitched tent*, and
    has that as an alias, so it can be asked for by what the room lists.
    """

    PLACES = 4
    WHERE = "in it"
    NO_ROOM = "There is no room left in the tent."
    # Told by the tick to one who is not let in.
    NOT_INVITED = "The tent keeps the weather off those who are invited, and you are not."

    PITCHED = "pitched tent"
    TAKEN_DOWN = "$You() $conj(take) down the tent."
    GIVES_WAY = ("|xThe last sound seam in the tent gives way, and it keeps nothing off "
                 "any more.|n")
    WORN_THROUGH = ("It is worn through and keeps nothing off. Anyone may take it down, "
                    "and it must be down before it can be mended.")

    def at_object_creation(self):
        super().at_object_creation()
        # What `get` says when `at_pre_get` refuses, which is only when pitched.
        self.db.get_err_msg = "The tent is pitched. It must be taken down first."

    def at_pre_get(self, getter, **kwargs):
        """Refuse to be picked up while it is pitched; a superuser passes a lock."""
        return not self.pitched and super().at_pre_get(getter, **kwargs)

    # --- the reading ---

    @property
    def pitched(self):
        """Whether it is pitched, worn through or not."""
        return bool(self.attributes.has(PITCHED_ATTR))

    @property
    def stands(self):
        """Whether it keeps anything off: pitched, and not worn through."""
        return self.pitched and self.condition_now > 0

    @property
    def condition_now(self):
        """Its condition less the points the weather has not been charged for yet."""
        return max(0, self.condition - int(self._hours() // TENT_POINT_HOURS))

    @property
    def has_fallen(self):
        """The weather has taken the last point, and it is not charged."""
        return self.condition > 0 and self.condition_now == 0

    def _hours(self):
        """The exposed hours it has been pitched and is not charged for."""
        if not self.pitched:
            return 0
        return decay.counter(decay.EXPOSED) - self.attributes.get(PITCHED_ATTR)["exposed"]

    @property
    def pitcher(self):
        """Who pitched it; None if it is not pitched, or if they are no more."""
        return self.attributes.get(PITCHED_ATTR)["by"] if self.pitched else None

    @property
    def guests(self):
        """Those who have been invited since it was pitched; a copy."""
        if not self.pitched:
            return []
        return [guest for guest in self.attributes.get(PITCHED_ATTR)["guests"] if guest]

    def keeps_for(self, body):
        """The pitcher and the guests; nobody in particular if it is anyone's."""
        return self.pitcher is not None and (body == self.pitcher or body in self.guests)

    def open_to(self, body):
        """Those it keeps places for, and everyone if it is anyone's."""
        return self.pitcher is None or self.keeps_for(body)

    def take_place(self, body):
        """
        One place is the pitcher's, there or not, and the others are the
        guests', first come first (OQ-RO6). Anyone's tent is open to all.
        """
        pitcher = self.pitcher
        if pitcher is not None and body != pitcher:
            others = [one for one in self.under() if one != pitcher]
            if body not in self.guests or len(others) >= self.PLACES - 1:
                return False
        return super().take_place(body)

    # --- what is done to it ---

    def pitch(self, char):
        """
        Pitch it where `char` stands. The caller has seen that `char` carries
        it. The counter is read before the move: a fault there leaves the tent
        in hand. The hours left over from the last pitching are put before it.

        Returns:
            bool: False, with nothing changed, if the room would not have it.
        """
        exposed = decay.counter(decay.EXPOSED) - self.attributes.get(HOURS_LEFT_ATTR, 0)
        if not self.move_to(char.location, quiet=True, move_type="drop"):
            return False
        self.attributes.add(PITCHED_ATTR, {"by": char, "guests": [], "exposed": exposed})
        self.aliases.add(self.PITCHED)
        return True

    def invite(self, char):
        """Let `char` in until the tent is taken down."""
        stamp = dict(self.attributes.get(PITCHED_ATTR))
        stamp["guests"] = [*self.guests, char]
        self.attributes.add(PITCHED_ATTR, stamp)

    def charge(self):
        """
        Take the whole points the weather has worn off its condition. The stamp
        goes forward by what was charged and no further, so the hours under a
        point are kept, and it is one number however often it is read.
        """
        points = int(self._hours() // TENT_POINT_HOURS)
        if points:
            self.apply_wear(points)
            stamp = dict(self.attributes.get(PITCHED_ATTR))
            stamp["exposed"] += points * TENT_POINT_HOURS
            self.attributes.add(PITCHED_ATTR, stamp)

    def fall(self):
        """
        Charge the last point and tell the room, in one step. Then a fire that
        it kept the rain off is read, as when a lean-to ends (ROD2). It stays
        where it is, pitched.
        """
        # Imported at the call: it imports this module.
        from typeclasses import fire

        self.charge()
        self.location.msg_contents(self.GIVES_WAY)
        fire.read_in(self.location)

    def take_down(self, char):
        """
        Give it back to the hands of `char`, who may have it: the caller has
        asked. The room gets one line, and then a fire that it kept the rain
        off is read, as when a lean-to ends (ROD2).

        Returns:
            bool: False if `char` cannot carry it, and it stands as it stood.
        """
        # Imported at the call: it imports this module.
        from typeclasses import fire

        room = self.location
        if not self.move_to(char, quiet=True, move_type="get"):
            return False
        room.msg_contents(self.TAKEN_DOWN, from_obj=char)
        fire.read_in(room)
        return True

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        However it was moved, it is charged for the weather, is not pitched any
        more, and nobody is under it. A fault in the clock is logged and spares
        it the wear: it must not be pitched in somebody's hands.
        """
        super().at_post_move(source_location, move_type=move_type, **kwargs)
        if self.pitched:
            try:
                self.charge()
                # What it stood at nothing is not held against it once mended.
                self.attributes.add(HOURS_LEFT_ATTR, 0 if self.is_broken else self._hours())
            except Exception:
                logger.log_trace(f"Tent.at_post_move: {self.dbref} was not charged")
        self.attributes.remove(PITCHED_ATTR)
        self.aliases.remove(self.PITCHED)
        self.ndb.under = None

    # --- how it reads ---

    def get_display_name(self, looker=None, **kwargs):
        """*pitched tent* while it is pitched."""
        return self.PITCHED if self.pitched else super().get_display_name(looker, **kwargs)

    def get_display_desc(self, looker, **kwargs):
        """
        The description, whose it is and who is in it while it is pitched, and
        the condition last.
        Put together here, as a book's is: the line comes between two that
        `DurableObject` would join.
        """
        parts = [super(DurableObject, self).get_display_desc(looker, **kwargs)]
        if self.pitched:
            parts.append(f"{self._whose(looker)} {self.places_line(looker)}" if self.stands
                         else self.WORN_THROUGH)
        parts.append(self.condition_line(self.condition_now))
        return "\n\n".join(parts)

    def return_appearance(self, looker, **kwargs):
        """
        A look charges it. The last point waits for the reactor's next turn, so
        that what the room is told comes after the look (RO-T4).
        """
        if self.has_fallen:
            end_fallen_soon(self.location)
        else:
            self.charge()
        return super().return_appearance(looker, **kwargs)

    def _whose(self, looker):
        """Who pitched it, by the name `looker` knows them by, a statue too."""
        # Imported at the call: characters.py reaches this module by world/wet.py.
        from typeclasses.characters import capital

        pitcher = self.pitcher
        if pitcher is None:
            return "Whoever pitched it is gone. Anyone may shelter in it, or take it down."
        if pitcher == looker:
            return "You pitched it, and say who may shelter in it."
        let_in = "has invited you" if self.keeps_for(looker) else "you are not invited"
        return f"{capital(pitcher.absent_name(looker))} pitched it, and {let_in}."

    def _room_left(self, looker, more):
        """The free places, and the one that is kept for whoever pitched it."""
        pitcher = self.pitcher
        if pitcher is None or pitcher in self.under():
            return super()._room_left(looker, more)
        name = "you" if pitcher == looker else pitcher.absent_name(looker)
        free = self.PLACES - 1 - len(self.under())
        if not free:
            return f"The one place left is kept for {name}."
        return f"There is room for {int2str(free)} {more}, and one place is kept for {name}."

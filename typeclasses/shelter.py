"""
What keeps rain and snow off a body outdoors (Shelter Decomposition RO-T1;
Housing Design BP8, Temperature Design KP6 and KQ9).

A shelter stands in a room and has places. A body that stands there and asks
gets a free one, first come, first served, and keeps it until it has left: no
command is typed for it (ROD1).

    over(body)  -> the shelter that keeps rain and snow off `body`, or None

It is asked by `world/wet.py` when something falls. What falls on the room is
still `typeclasses/fire.py`'s question, `wet_over(room)`, and so is what of it
reaches a fire, `wet_over_fire(room)`, which asks `stands_in(room)` here (ROD2;
RO-T4). That module imports this one; the one call back is in `crumble`.

The lean-to is the first of them, built by `build lean-to`
(`commands/shelter_commands.py`; RO-T2). The weather wears it, and the same
command renews it (ROD4; RO-T3). It holds one record on `world/decay.py`'s
clock, and its state, its name and its end are worked out at a reading: there
is no script and no ticker. Whoever asks for shelter is a reader too, so one
who sits under it as the rain takes it is told.

A shelter is dry and not warm (ROD8). `is_indoor` stays as it is, so the
regime, the weather's lines, the garments' wear and what lies on the ground
read the open sky as before.
"""

from evennia.utils import delay, logger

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


def stands_in(room):
    """The shelters in `room` that stand, of every kind. A reading: it ends nothing."""
    return [thing for thing in room.contents
            if thing.is_typeclass(Shelter, exact=False) and thing.stands]


def over(body):
    """
    The shelter that keeps rain and snow off `body`, or None.

    A body that has a place keeps that one. The free places are looked at
    after, so that nobody has a place in two shelters. Asking is what takes a
    place, and what ends a lean-to that is past its life.
    """
    room = body.location
    if room is None:
        return None
    end_fallen(room)
    standing = stands_in(room)
    for shelter in standing:
        if body in shelter.under():
            return shelter
    return next((shelter for shelter in standing if shelter.take_place(body)), None)


def lean_to_in(room):
    """The lean-to in `room`, or None. A room holds one (ROD4)."""
    return next((thing for thing in room.contents
                 if thing.is_typeclass(LeanTo, exact=False)), None)


def end_fallen(room):
    """
    End a lean-to in `room` that is past its life, so that it is in nobody's
    way. `Room.sweep_expired` ends more than this and is for an arrival; this
    is for whoever is there already.
    """
    for thing in _fallen_in(room):
        thing.crumble()


def end_fallen_soon(room):
    """
    `end_fallen(room)` on the reactor's next turn, for whoever only reads and
    may be in the middle of a list that holds the lean-to.

    Returns:
        bool: True if there is one to end.
    """
    if not _fallen_in(room):
        return False
    delay(0, end_fallen, room)
    return True


def _fallen_in(room):
    """The lean-tos in `room` that are past their life and not yet ended."""
    return [thing for thing in room.contents
            if thing.is_typeclass(LeanTo, exact=False) and thing.is_expired]


class Shelter(Object):
    """
    The base of what one can stand under. It has no places of its own; what
    is built on it says how many, and when it no longer stands.

    Who is under it is kept in `ndb` and never stored: a reload forgets it,
    and the next survival tick deals the places out again.
    """

    # How many bodies it keeps dry.
    PLACES = 0

    # Whether it keeps anything off now.
    stands = True

    def under(self):
        """
        Those who have a place, first come first; a copy.

        Whoever is gone is dropped here, at the reading, and not at the step
        out: no walk in the game has to ask about shelters.
        """
        self.ndb.under = [body for body in self.ndb.under or () if self._may_stay(body)]
        return list(self.ndb.under)

    def take_place(self, body):
        """
        Give `body` a place if one is free. The caller has seen that it has
        none already.

        Returns:
            bool: True if it got one.
        """
        if len(self.under()) >= self.PLACES or not self._may_stay(body):
            return False
        self.ndb.under.append(body)
        return True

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
        """The state's description."""
        return self.DESCS[self.word]

    def return_appearance(self, looker, **kwargs):
        """A look at one past its life shows it, and then it falls (RO-T4)."""
        if self.location:
            end_fallen_soon(self.location)
        return super().return_appearance(looker, **kwargs)

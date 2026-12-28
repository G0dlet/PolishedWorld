"""
What keeps rain and snow off a body outdoors (Shelter Decomposition RO-T1;
Housing Design BP8, Temperature Design KP6 and KQ9).

A shelter stands in a room and has places. A body that stands there and asks
gets a free one, first come, first served, and keeps it until it has left: no
command is typed for it (ROD1).

    over(body)  -> the shelter that keeps rain and snow off `body`, or None

It is asked by `world/wet.py` when something falls. What falls on the room is
still `typeclasses/fire.py`'s question, `wet_over(room)`.

A shelter is dry and not warm (ROD8). `is_indoor` stays as it is, so the
regime, the weather's lines, the garments' wear and what lies on the ground
read the open sky as before.
"""

from typeclasses.objects import Object


def over(body):
    """
    The shelter that keeps rain and snow off `body`, or None.

    A body that has a place keeps that one. The free places are looked at
    after, so that nobody has a place in two shelters. Asking is what takes a
    place.
    """
    room = body.location
    if room is None:
        return None
    standing = [thing for thing in room.contents
                if thing.is_typeclass(Shelter, exact=False) and thing.stands]
    for shelter in standing:
        if body in shelter.under():
            return shelter
    return next((shelter for shelter in standing if shelter.take_place(body)), None)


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

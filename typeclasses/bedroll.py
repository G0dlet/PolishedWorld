"""
typeclasses/bedroll.py

The bedroll (Sleep and Bedroll NI-T8, NID5): a bed to carry, which anyone can
make and which the sleeping wears out.

It is bedding while it has any condition left (`is_bedding`, which
`world.sleep.bedding_for` asks of what a body carries). A point of condition
goes for every `POINT_HOURS` slept on it, and the seconds left over are kept on
the roll, so that naps add up. At nothing it is worn through and not gone:
`repair` mends it as a garment, with cloth and twine.

This module is the one writer of what a sleep wears off it. How long a sleep
was, and that it counts for a night at the most, is `world/sleep.py`'s, which
calls `slept_on` once as each sleep ends, at the keyboard and away alike.

Its start condition is set by the craft's quality, as a garment's is
(world/recipes.py, _apply_quality_condition): 100, 90, 70 or 50, which at two
points a night is 50, 45, 35 or 25 nights.
"""

from typeclasses.durable import DurableObject
from typeclasses.objects import Object

HOUR = 3600

# The seconds slept that have not come to a whole point yet.
LEFT_OVER_ATTR = "slept_left_over"


class Bedroll(DurableObject, Object):
    """A bed to carry: bedding until it is worn through, and mended."""

    # Game hours slept to a point of condition (NID5). Reasoned and not
    # measured: BACKLOG, *Survival loop tuning*.
    POINT_HOURS = 4

    WORN_THROUGH = "It is worn through and gives no rest until it is mended."

    def is_bedding(self):
        """Whether it gives a whole rest (`world.sleep.bedding_for`)."""
        return not self.is_broken

    def slept_on(self, seconds):
        """
        Wear it by one sleep. At nothing what is left over goes too, and is not
        held against the roll once it is mended.

        Args:
            seconds (int): seconds of the game's time slept, a night's at most.
        """
        if self.is_broken:
            return
        slept = self.attributes.get(LEFT_OVER_ATTR, 0) + seconds
        points, left_over = divmod(slept, self.POINT_HOURS * HOUR)
        if points:
            self.apply_wear(int(points))
        self.attributes.add(LEFT_OVER_ATTR, 0 if self.is_broken else left_over)

    def contents_line(self):
        """Its own line for `look`, over the condition: that it is worn through."""
        return self.WORN_THROUGH if self.is_broken else ""

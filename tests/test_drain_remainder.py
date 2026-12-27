"""
The fraction a survival tick cannot take is carried to the next one. Cold and
Heat, Task TH-T1 (docs/PolishedWorld_Cold_And_Heat_Decomposition.md, THD3).

WHY THIS MODULE EXISTS
----------------------
Hunger and thirst are gauges with a whole-number base, and Evennia's
`GaugeTrait` rounds such a gauge every time it is read. The tick used to
subtract its rate as it was, so 1.32 points of hunger became 1 at the next
read: four stacks of cold, the most a body can have, never made anyone
hungrier. A test that ticks once cannot see it, since one tick of 1.32 is one
point under both; these tests count over a run of ticks.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Twenty ticks at each number of stacks take what the rate adds up to, whole
  points only. The totals are typed and not computed from the buffs' mods: a
  test that reads the constant reads the value a mutation of it changes.
- The stress is set by the real `apply_thermal_stress`, from a pinned room and
  a given worn warmth, so the road from the clothes to the gauge is walked.
- A body in comfort drains as before, tick for tick, and stores nothing.
- A fraction outlives a tick in comfort, and one gauge does not read the
  other's.
- When the fraction comes out even the Attribute is gone, not 0.
- The sum does not drift: a hundred ticks at each rate the stress can give
  take the exact total. Floats alone lose a point somewhere on that road.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_drain_remainder
"""

from fractions import Fraction
from unittest import mock

from evennia.utils.test_resources import EvenniaTest

from world import survival_ticker

WORN = "world.thermal.worn_warmth"


class _Drain(EvenniaTest):
    """char1 full, in a room whose regime the test pins."""

    def setUp(self):
        super().setUp()
        self.hunger = self.char1.traits.hunger
        self.thirst = self.char1.traits.thirst

    def tick(self, regime, worn, times=1):
        """`times` ticks in a `regime` room, wearing `worn` warmth."""
        self.room1.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            for _ in range(times):
                survival_ticker._deplete_character(self.char1)

    def refill(self):
        for gauge in (self.hunger, self.thirst):
            gauge.current = gauge.max
        for key in ("hunger_remainder", "thirst_remainder"):
            self.char1.attributes.remove(key)

    def taken(self):
        return self.hunger.max - self.hunger.current, self.thirst.max - self.thirst.current


class TestTheStressDoesWhatItSays(_Drain):
    def test_cold_speeds_hunger_from_the_first_stack(self):
        # (worn warmth, stacks, hunger taken by twenty ticks)
        for worn, stacks, hunger in ((3, 1, 21), (2, 2, 23), (1, 3, 24), (0, 4, 26)):
            with self.subTest(stacks=stacks):
                self.refill()
                self.tick("cold", worn, times=20)
                self.assertEqual(self.char1.buffs.get("cold_stress").stacks, stacks)
                self.assertEqual(self.taken(), (hunger, 40))

    def test_heat_speeds_thirst_from_the_first_stack(self):
        # (worn warmth, stacks, thirst taken by twenty ticks)
        for worn, stacks, thirst in ((2, 1, 44), (3, 2, 48), (4, 3, 52), (9, 8, 72)):
            with self.subTest(stacks=stacks):
                self.refill()
                self.tick("hot", worn, times=20)
                self.assertEqual(self.char1.buffs.get("heat_stress").stacks, stacks)
                self.assertEqual(self.taken(), (20, thirst))


class TestComfort(_Drain):
    def test_a_body_in_comfort_drains_as_before_and_stores_nothing(self):
        for tick in range(1, 6):
            self.tick("temperate", 2)
            self.assertEqual(self.taken(), (tick, 2 * tick))
        self.assertFalse(self.char1.attributes.has("hunger_remainder"))
        self.assertFalse(self.char1.attributes.has("thirst_remainder"))

    def test_a_fraction_outlives_a_tick_in_comfort(self):
        self.tick("cold", 0, times=3)      # 3.96: three taken
        self.assertEqual(self.taken()[0], 3)
        self.tick("temperate", 2)          # 4.96: a whole point, no more
        self.assertEqual(self.taken()[0], 4)
        self.tick("cold", 0)               # 6.28: two at once
        self.assertEqual(self.taken()[0], 6)


class TestTheRemainder(_Drain):
    def test_one_gauge_does_not_read_the_others(self):
        self.char1.db.hunger_remainder = 0.5
        self.tick("temperate", 2)
        self.assertEqual(self.taken(), (1, 2))
        self.tick("hot", 4)                # thirst 2.6, and hunger's half apart
        self.assertEqual(self.taken(), (2, 4))
        self.assertEqual(self.char1.db.hunger_remainder, 0.5)
        self.assertEqual(self.char1.db.thirst_remainder, 0.6)

    def test_an_even_sum_leaves_no_attribute(self):
        self.tick("hot", 2, times=4)       # 8.8
        self.assertEqual(self.char1.db.thirst_remainder, 0.8)
        self.tick("hot", 2)                # 11.0
        self.assertEqual(self.taken()[1], 11)
        self.assertFalse(self.char1.attributes.has("thirst_remainder"))

    def test_a_hundred_ticks_take_the_exact_total(self):
        rates = ["1.08", "1.16", "1.24", "1.32"] + [f"{2 + n / 5:.1f}" for n in range(1, 10)]
        for rate in rates:
            with self.subTest(rate=rate):
                self.char1.attributes.remove("hunger_remainder")
                total = 0
                for tick in range(1, 101):
                    total += survival_ticker._whole_points(self.char1, "hunger", float(rate))
                    self.assertEqual(total, int(Fraction(rate) * tick), f"tick {tick}")

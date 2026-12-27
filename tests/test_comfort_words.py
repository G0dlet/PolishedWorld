"""
How warm a body is, as a word, and `status` saying it. Cold and Heat, Task
TH-T2 (docs/PolishedWorld_Cold_And_Heat_Decomposition.md, THD1, THD2, THD5).

WHY THIS MODULE EXISTS
----------------------
Clothes, season and weather have set a body's stress since Epic A, and nothing
said so. `thermal.comfort_of` is the one reading, and both the buffs and the
words are made from it: two sums that agree today are two that can part.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The whole table of words, three climates by eight degrees of warmth, typed
  from the decomposition's section 4 and not computed from the bands.
- Where the reading looks: a pinned room, an indoor one, and no room at all.
- A garment worn to nothing warms nothing (THD5); one at half does half; one
  with no condition counts as whole, which is what the old `or 100` was for.
- The row in `status`: the word and its cost for each side, no cost in
  comfort, no digit in it (KQ6), under the fatigue row.
- The reading is live and writes nothing: after a step the word is the new
  room's while the buff is still the old one's, and the next tick agrees with
  the word.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_comfort_words
"""

from unittest import mock

from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.character_commands import CmdStatus
from typeclasses.clothing import ClothingWithBuffs
from world import survival_ticker, thermal

WORN = "world.thermal.worn_warmth"

# Worn warmth 0 to 7, left to right.
WORDS = {
    "cold": ("very cold", "very cold", "cold", "chilly",
             "comfortable", "comfortable", "comfortable", "comfortable"),
    "temperate": ("chilly", "comfortable", "comfortable", "comfortable",
                  "comfortable", "warm", "hot", "sweltering"),
    "hot": ("comfortable", "comfortable", "warm", "hot",
            "sweltering", "sweltering", "sweltering", "sweltering"),
}


def _garment(wearer, slot, warmth, condition=100):
    """A worn piece of clothing, put on without the command's messages."""
    piece = create_object(ClothingWithBuffs, key=f"{slot} piece", location=wearer)
    piece.db.clothing_type = slot
    piece.db.warmth = warmth
    piece.db.condition = condition
    piece.db.worn = True
    return piece


class TestTheWords(EvenniaTest):
    def test_the_whole_table(self):
        for regime, words in WORDS.items():
            self.room1.db.thermal_regime = regime
            for worn, word in enumerate(words):
                with self.subTest(regime=regime, worn=worn), \
                        mock.patch(WORN, return_value=worn):
                    self.assertEqual(thermal.comfort_of(self.char1).word, word)

    def test_the_side_and_the_stacks(self):
        self.room1.db.thermal_regime = "cold"
        with mock.patch(WORN, return_value=0):
            self.assertEqual(thermal.comfort_of(self.char1)[:], ("very cold", "cold", 4))
        with mock.patch(WORN, return_value=9):
            self.assertEqual(thermal.comfort_of(self.char1)[:], ("warm", "heat", 1))
        with mock.patch(WORN, return_value=5):
            self.assertEqual(thermal.comfort_of(self.char1)[:], ("comfortable", None, 0))

    def test_indoors_and_nowhere_are_temperate(self):
        with mock.patch.object(type(self.room1), "room_states", ["winter", "snowing"]):
            self.assertEqual(thermal.comfort_of(self.char1).word, "very cold")   # receipt
            self.room1.db.is_indoor = True
            self.assertEqual(thermal.comfort_of(self.char1).word, "chilly")
        self.char1.db_location = None
        self.assertEqual(thermal.comfort_of(self.char1).word, "chilly")


class TestAWornOutGarment(EvenniaTest):
    def warmth_at(self, condition):
        piece = _garment(self.char1, "top", 4, condition)
        warmth = thermal.worn_warmth(self.char1)
        piece.delete()
        return warmth

    def test_worn_to_nothing_it_warms_nothing(self):
        self.assertEqual(self.warmth_at(0), 0)

    def test_half_worn_it_does_half(self):
        self.assertEqual(self.warmth_at(50), 2)

    def test_without_a_condition_it_counts_as_whole(self):
        self.assertEqual(self.warmth_at(None), 4)


class TestStatus(EvenniaCommandTest):
    def rows(self, regime, worn):
        self.room1.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            return self.call(CmdStatus(), "", caller=self.char1).splitlines()

    def row(self, regime, worn):
        return next((r.strip() for r in self.rows(regime, worn) if "Warmth:" in r), None)

    def test_each_side_says_its_word_and_its_cost(self):
        self.assertEqual(self.row("cold", 0), "Warmth:  very cold (you hunger and tire faster)")
        self.assertEqual(self.row("temperate", 0), "Warmth:  chilly (you hunger and tire faster)")
        self.assertEqual(self.row("hot", 3), "Warmth:  hot (you thirst and tire faster)")

    def test_comfort_costs_nothing(self):
        self.assertEqual(self.row("temperate", 2), "Warmth:  comfortable")

    def test_it_stands_under_fatigue(self):
        rows = self.rows("cold", 0)
        fatigue = next(i for i, r in enumerate(rows) if "Fatigue:" in r)
        self.assertIn("Warmth:", rows[fatigue + 1])


class TestTheReadingIsLive(EvenniaCommandTest):
    def test_the_word_follows_the_step_and_the_tick_follows_the_word(self):
        self.room1.db.thermal_regime = "cold"
        self.room2.db.thermal_regime = "temperate"
        thermal.apply_thermal_stress(self.char1)
        self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 4)
        self.char1.move_to(self.room2, quiet=True)
        out = self.call(CmdStatus(), "", caller=self.char1)
        self.assertIn("Warmth:  chilly", out)
        # The reading wrote nothing: the buff is still the old room's.
        self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 4)
        survival_ticker._deplete_character(self.char1)
        self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 1)

    def test_the_buffs_are_the_readings(self):
        self.room1.db.thermal_regime = "cold"
        for side, key, other in (("cold", "cold_stress", "heat_stress"),
                                 ("heat", "heat_stress", "cold_stress")):
            with self.subTest(side=side), \
                    mock.patch.object(thermal, "comfort_of",
                                      return_value=thermal.Comfort("a word", side, 6)):
                thermal.apply_thermal_stress(self.char1)
                self.assertEqual(self.char1.buffs.get(key).stacks, 6)
                self.assertFalse(self.char1.buffs.has(other))

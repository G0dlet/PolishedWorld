"""
A fire takes the cold away. Cold and Heat, Task TH-T4
(docs/PolishedWorld_Cold_And_Heat_Decomposition.md, THD4).

WHY THIS MODULE EXISTS
----------------------
Temperature Design's KP8 added a fire's warmth to the worn: by that, a clothed
cook in spring is sweltering beside the pot. The fire takes up to three stacks
of cold instead, and never adds heat.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The whole table by a fire, three climates by eight degrees of warmth, typed
  by hand: the cold row is three words milder, and the heat's words stand where
  they stood without one.
- Embers warm and ash does not; two fires warm as one; one in the next room,
  and one in the snow, warm nobody.
- What else stands in a room: a thing that warms and is no fire (a hearth to
  come), one without the method, and no room at all.
- `build fire` tells the builder and the others after its own line, and sets
  their stacks; the rain and the snow that take it do too.
- Only one with a player is reckoned anew: a wolf has no buffs to set, and a
  statue does not tick. A fault in one body leaves the next one its line.
- The helps name the fire, without a figure.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fire_warmth
"""

import re
from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.character_commands import CmdStatus
from commands.fire_commands import CmdBuildFire
from tests.test_fire import BUILT, RAIN_TAKES_IT, SNOW_TAKES_IT, FireMixin
from typeclasses import fire as fires
from typeclasses.fire import Fire
from world import thermal

WORN = "world.thermal.worn_warmth"

# Worn warmth 0 to 7, left to right, beside a fire.
WORDS = {
    "cold": ("chilly", "comfortable", "comfortable", "comfortable",
             "comfortable", "comfortable", "comfortable", "comfortable"),
    "temperate": ("comfortable", "comfortable", "comfortable", "comfortable",
                  "comfortable", "warm", "hot", "sweltering"),
    "hot": ("comfortable", "comfortable", "warm", "hot",
            "sweltering", "sweltering", "sweltering", "sweltering"),
}
CHILLY = "Gooseflesh rises on your arms."
VERY_COLD = "You are shivering, and you cannot stop."
COLD_GONE = "The cold lets go of you."


class TestByAFire(FireMixin, EvenniaTest):
    def word(self, regime="cold", worn=0):
        self.char1.location.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            return thermal.comfort_of(self.char1).word

    def test_the_whole_table(self):
        self.lit()
        for regime, words in WORDS.items():
            for worn, word in enumerate(words):
                with self.subTest(regime=regime, worn=worn):
                    self.assertEqual(self.word(regime, worn), word)

    def test_what_is_left_of_the_cold_is_what_the_tick_charges(self):
        self.lit()
        self.char1.location.db.thermal_regime = "cold"
        with mock.patch(WORN, return_value=0):
            thermal.apply_thermal_stress(self.char1)
        self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 1)

    def test_embers_warm_and_ash_does_not(self):
        fire = self.lit(0.25)
        self.assertEqual(fire.word, Fire.EMBERS)                # receipt
        self.assertEqual(self.word(worn=1), "comfortable")
        fires.burn_by(fire, 1)
        self.assertEqual(self.word(worn=1), "very cold")

    def test_two_fires_warm_as_one(self):
        self.lit()
        self.lit()
        self.assertEqual(self.word(), "chilly")

    def test_one_in_the_next_room_warms_nobody(self):
        self.lit(room=self.cellar)
        self.assertEqual(self.word(), "very cold")

    def test_no_fire_warms_in_the_snow(self):
        self.lit()
        self.assertEqual(self.word(), "chilly")                 # receipt
        self.script.set_weather("snowing")
        self.assertEqual(self.word(), "very cold")

    def test_what_warms_need_not_be_a_fire(self):
        hearth = create_object("typeclasses.objects.Object", key="hearth",
                               location=self.char1.location)
        self.assertEqual(self.word(), "very cold")              # no such method
        hearth.radiant_warmth = lambda: 2
        self.assertEqual(self.word(), "cold")
        self.lit()
        self.assertEqual(self.word(), "chilly")                 # the strongest

    def test_nowhere_there_is_no_fire(self):
        self.char1.db_location = None
        with mock.patch(WORN, return_value=0):
            self.assertEqual(thermal.comfort_of(self.char1).word, "chilly")


class _Room(FireMixin):
    """char1 is dressed one degree warm in the field, which is cold."""

    def setUp(self):
        super().setUp()
        self.field.db.thermal_regime = "cold"
        self._stack.enter_context(mock.patch(WORN, return_value=1))
        thermal.apply_thermal_stress(self.char1)
        self.lines.clear()

    def stacks(self, char=None):
        buff = (char or self.char1).buffs.get("cold_stress")
        return buff.stacks if buff else 0


class TestTheRoomIsTold(_Room, EvenniaCommandTest):
    def test_the_builder_reads_that_the_cold_lets_go(self):
        self.assertEqual(self.stacks(), 3)                      # receipt
        self.give("wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [BUILT, COLD_GONE])
        self.assertEqual(self.stacks(), 0)

    def test_one_who_stands_there_is_told_too(self):
        self.give("wood", "wood", "flint")
        self.char2.location = self.field
        thermal.apply_thermal_stress(self.char2)
        with mock.patch.object(type(self.char2), "has_account", True), \
                mock.patch.object(self.char2, "msg") as msg:
            self.type("build fire")
        self.assertIn(mock.call(f"|g{COLD_GONE}|n"), msg.call_args_list)
        self.assertEqual(self.stacks(self.char2), 0)

    def test_the_rain_that_takes_it_brings_the_cold_back(self):
        self.lit()
        thermal.apply_thermal_stress(self.char1)
        self.script.set_weather("raining")
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, [RAIN_TAKES_IT, VERY_COLD])
        self.assertEqual(self.stacks(), 3)

    def test_the_snow_too(self):
        self.lit()
        thermal.apply_thermal_stress(self.char1)
        self.script.set_weather("snowing")
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, [SNOW_TAKES_IT, VERY_COLD])

    def test_only_one_with_a_player_is_reckoned_anew(self):
        wolf = create_object("typeclasses.creatures.Creature", key="wolf",
                             location=self.field)
        self.char2.location = self.field
        self.assertFalse(self.char2.has_account)                # receipt
        with mock.patch.object(thermal, "apply_thermal_stress") as apply, \
                mock.patch.object(thermal.logger, "log_trace") as logged:
            thermal.apply_to_room(self.field)
        self.assertEqual(apply.call_args_list, [mock.call(self.char1)])
        logged.assert_not_called()
        self.assertTrue(wolf.pk)

    def test_a_fault_in_one_leaves_the_next(self):
        self.char2.location = self.field
        reckoned = []

        def apply(char):
            reckoned.append(char)
            if len(reckoned) == 1:
                raise RuntimeError

        with mock.patch.object(type(self.char2), "has_account", True), \
                mock.patch.object(thermal, "apply_thermal_stress", apply), \
                mock.patch.object(thermal.logger, "log_trace") as logged:
            thermal.apply_to_room(self.field)
        self.assertCountEqual(reckoned, [self.char1, self.char2])
        logged.assert_called_once()


class TestTheHelps(EvenniaTest):
    def test_they_name_the_fire_and_no_figure(self):
        from world import warmth_help

        for name, text, words in (
            ("warmth", warmth_help.help_text(), "A fire takes the cold off everyone near it"),
            ("build fire", CmdBuildFire.__doc__, "it keeps the cold off everyone in the room"),
            ("status", CmdStatus.__doc__, "a fire takes the cold away"),
        ):
            with self.subTest(help=name):
                text = " ".join(text.split())
                self.assertIn(words, text)
                self.assertIsNone(re.search(r"\d", text), text)

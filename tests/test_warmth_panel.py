"""
The survival panel says how warm you are. Cold and Heat, Task TH-T6
(docs/PolishedWorld_Cold_And_Heat_Decomposition.md, THD8).

WHY THIS MODULE EXISTS
----------------------
`status` reads the warmth when it is asked, so after a step indoors it says
another word at once. The panel is told and does not ask: without a push at
each thing that changes the word, the two would say different things until the
next tick, up to ten minutes later.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The snapshot's word is the one `status` prints, for all seven, with its side
  and nothing else: no number, no cost.
- One frame, with the word after the deed, at a step, a teleport, a garment on
  and off, a mended one, a fire that is built, and a turn of the weather by
  both of its writers. None when what was mended is not worn.
- The turn of the weather with a fire in the open: the frame is built after the
  fire has been read, so the room still hears what put it out. A frame built
  inside the turn would put it out in silence.
- A step with a fault in the snapshot still moves the body and says nothing of
  a failure; a step says no line about warmth (KP1).
- An overloaded step, which writes fatigue too, is one frame with both.

The frames are read where they leave for the browser, `session.data_out`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_warmth_panel
"""

import json
from contextlib import contextmanager
from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from commands.character_commands import CmdStatus
from commands.repair_commands import CmdRepair
from tests.test_client_state import ReactorMixin, _sent
from tests.test_fire import BUILT, SNOW_TAKES_IT, VERY_COLD, FireMixin
from typeclasses.clothing import ClothingWithBuffs
from world import client_state, encumbrance
from world.skillcheck import CRITICAL
# The real one, taken before any fixture stands in for it.
from world.weather import broadcast_weather_change

WORN = "world.thermal.worn_warmth"

SNOW_FALLS = "Snow begins to drift down from the sky."

COMFORTABLE = {"word": "comfortable", "side": None}
CHILLY = {"word": "chilly", "side": "cold"}
DEEP_COLD = {"word": "very cold", "side": "cold"}


class _Panel(ReactorMixin, FireMixin):
    """char1 stands naked in the field, which is cold; the cellar is not."""

    def setUp(self):
        super().setUp()
        self.field.db.thermal_regime = "cold"
        self.cellar.db.thermal_regime = "hot"
        self.settle()

    def settle(self):
        """Send what the fixture asked for, and forget it."""
        self.reactor.run()
        self.lines.clear()

    @contextmanager
    def frames(self):
        """The `survival` snapshots char1's browser gets from the block."""
        got = []
        with mock.patch.object(self.session, "data_out") as spy:
            yield got
            self.reactor.run()
        got.extend(payload[0][0] for domain, payload in _sent(spy) if domain == "survival")

    def assertWarmth(self, frames, *expected):
        self.assertEqual([frame["warmth"] for frame in frames], list(expected))

    def garment(self, warmth=3, condition=100, worn=False):
        piece = create_object(ClothingWithBuffs, key="coat", location=self.char1)
        piece.db.clothing_type = "top"
        piece.db.warmth = warmth
        piece.db.condition = condition
        if worn:
            piece.wear(self.char1, True, quiet=True)
        self.settle()
        return piece


class TestTheSnapshot(_Panel, EvenniaCommandTest):
    CASES = (
        ("cold", 5, "comfortable", None),
        ("cold", 3, "chilly", "cold"),
        ("cold", 2, "cold", "cold"),
        ("cold", 0, "very cold", "cold"),
        ("hot", 2, "warm", "heat"),
        ("hot", 3, "hot", "heat"),
        ("hot", 7, "sweltering", "heat"),
    )

    def test_it_is_the_word_status_prints(self):
        for regime, worn, word, side in self.CASES:
            self.field.db.thermal_regime = regime
            with self.subTest(word=word), mock.patch(WORN, return_value=worn):
                snap = client_state.survival_snapshot(self.char1)["warmth"]
                self.assertEqual(snap, {"word": word, "side": side})
                self.assertEqual(json.loads(json.dumps(snap)), snap)
                rows = self.call(CmdStatus(), "", caller=self.char1).splitlines()
                (row,) = [r for r in rows if "Warmth:" in r]
                self.assertEqual(row.split("Warmth:")[1].split("(")[0].strip(), word)

    def test_nowhere_it_still_has_a_word(self):
        self.char1.db_location = None
        self.assertEqual(client_state.survival_snapshot(self.char1)["warmth"], CHILLY)


class TestAStep(_Panel, EvenniaCommandTest):
    def test_one_frame_with_the_new_rooms_word(self):
        for move_type in ("traverse", "teleport"):
            with self.subTest(move_type=move_type):
                with self.frames() as inside:
                    self.char1.move_to(self.cellar, move_type=move_type)
                with self.frames() as outside:
                    self.char1.move_to(self.field, move_type=move_type)
                self.assertWarmth(inside, COMFORTABLE)
                self.assertWarmth(outside, DEEP_COLD)

    def test_it_says_no_line(self):
        self.char1.move_to(self.cellar, move_type="traverse")
        self.char1.move_to(self.field, move_type="traverse")
        self.reactor.run()
        self.assertTrue(self.lines)                             # receipt: the looks
        self.assertNotIn(VERY_COLD, self.lines)

    def test_a_fault_in_the_snapshot_still_moves_the_body(self):
        with mock.patch.object(client_state, "survival_snapshot", side_effect=RuntimeError("no")), \
                mock.patch.object(client_state.logger, "log_trace") as trace, \
                self.frames() as frames:
            self.assertTrue(self.char1.move_to(self.cellar, move_type="traverse"))
        trace.assert_called_once()                              # receipt: it was tried
        self.assertEqual(self.char1.location, self.cellar)
        self.assertEqual(frames, [])

    def test_an_overloaded_step_is_one_frame_with_both(self):
        self.char1.traits.fatigue.current = 80
        with mock.patch.object(type(self.char1), "encumbrance_state",
                               new_callable=mock.PropertyMock,
                               return_value=encumbrance.OVERLOADED), \
                self.frames() as frames:
            self.char1.move_to(self.cellar, move_type="traverse")
        self.assertWarmth(frames, COMFORTABLE)
        self.assertEqual(frames[0]["fatigue"]["current"],
                         80 - encumbrance.OVERLOAD_MOVE_FATIGUE)


class TestAGarment(_Panel, EvenniaCommandTest):
    def test_on_and_off(self):
        coat = self.garment()
        with self.frames() as on:
            coat.wear(self.char1, True, quiet=True)
        with self.frames() as off:
            coat.remove(self.char1, quiet=True)
        self.assertWarmth(on, CHILLY)
        self.assertWarmth(off, DEEP_COLD)

    def repair(self):
        self.give("cloth", "twine")
        self.settle()
        self.char1.cooldowns.reset("repair")
        with mock.patch("commands.repair_commands.skill_check",
                        return_value={"result": CRITICAL, "success": True}), \
                mock.patch.object(self.char1, "attempt_skill_improvement", return_value=None), \
                mock.patch.object(self.char1, "_improvement_feedback", return_value=""), \
                self.frames() as frames:
            self.call(CmdRepair(), "coat", caller=self.char1)
        return frames

    def test_one_that_is_mended_as_it_is_worn(self):
        coat = self.garment(warmth=4, condition=10, worn=True)
        frames = self.repair()
        self.assertEqual(coat.db.condition, 100)                # receipt
        self.assertWarmth(frames, COMFORTABLE)

    def test_one_that_is_only_carried_changes_nothing(self):
        coat = self.garment(warmth=4, condition=10)
        frames = self.repair()
        self.assertEqual(coat.db.condition, 100)                # receipt
        self.assertEqual(frames, [])


class TestAFire(_Panel, EvenniaCommandTest):
    def test_the_builder(self):
        self.give("wood", "wood", "flint")
        self.settle()
        with self.frames() as frames:
            self.assertEqual(self.type("build fire")[0], BUILT)
        self.assertWarmth(frames, CHILLY)

    def test_one_who_stands_there_and_a_fault_in_the_reckoning(self):
        self.lit()
        self.settle()
        from world import thermal

        with mock.patch.object(thermal, "apply_thermal_stress", side_effect=RuntimeError("no")), \
                mock.patch.object(thermal.logger, "log_trace") as trace, \
                self.frames() as frames:
            thermal.apply_to_room(self.field)
        trace.assert_called_once()                              # receipt
        self.assertWarmth(frames, CHILLY)


class TestTheWeather(_Panel, EvenniaCommandTest):
    """
    The field's pin is off: its cold is the snow's. The clock fixture
    (tests/test_decay.py) mutes the broadcast for both writers; here it runs,
    since the push is in it.
    """

    def setUp(self):
        super().setUp()
        for name in ("world.weather.broadcast_weather_change",
                     "commands.admin_commands.broadcast_weather_change"):
            self._stack.enter_context(mock.patch(name, broadcast_weather_change))
        self.field.db.thermal_regime = None
        self.char1.permissions.add("Builder")
        self.settle()

    def by_command(self, state):
        self.type(f"weather {state}")

    def by_the_wake(self, state):
        self.lines.clear()
        with mock.patch("world.weather.roll_weather", return_value=state):
            self.script.at_repeat()

    def test_both_writers_tell_the_panel(self):
        for turn in (self.by_command, self.by_the_wake):
            with self.subTest(turn=turn.__name__):
                with self.frames() as snow:
                    turn("snowing")
                with self.frames() as clear:
                    turn("clear")
                self.assertWarmth(snow, DEEP_COLD)
                self.assertWarmth(clear, COMFORTABLE)

    def test_the_room_still_hears_the_snow_take_its_fire(self):
        for turn in (self.by_command, self.by_the_wake):
            with self.subTest(turn=turn.__name__):
                fire = self.lit()
                self.settle()
                with self.frames() as frames:
                    turn("snowing")
                self.assertFalse(fire.is_lit)
                heard = [l for l in self.lines if l in (SNOW_FALLS, SNOW_TAKES_IT)]
                self.assertEqual(heard, [SNOW_FALLS, SNOW_TAKES_IT])
                self.assertWarmth(frames, DEEP_COLD)
                fire.delete()
                turn("clear")
                self.settle()

    def test_a_state_without_a_line_still_reaches_the_panel(self):
        from world import weather

        with mock.patch.dict(weather.WEATHER_MESSAGES, {}, clear=True), self.frames() as frames:
            self.by_command("snowing")
        self.assertWarmth(frames, DEEP_COLD)

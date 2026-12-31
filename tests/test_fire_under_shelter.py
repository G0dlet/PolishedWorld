"""
A fire burns under a shelter. Shelter, Task RO-T4
(docs/PolishedWorld_Shelter_Decomposition.md, ROD2).

WHY THIS MODULE EXISTS
----------------------
Rain and snow put an outdoor fire out, and none can be lit in them. Beside a
shelter that stands neither holds. When the shelter ends in the rain, the fire
goes with it, and whoever sits there reads why, in the order it happened.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Lit in rain and in snow, by a lean-to and by a bare shelter: the question is
  every shelter's, so the tent can use it. The fire takes no place.
- One that burns when the weather turns, through `read_all`.
- The body with no place is wetted beside the fire that burns, and one with a
  place is dried by it.
- The lean-to's end: at a tick, at `build lean-to`, at an arrival, at a look at
  it or at the room, and at the weather's turn. Each time the lean-to's line,
  the fire's and the cold's, once each and in that order, and one reckoning of
  the warmth.
- One past its life saves nothing. A reading of the fire deletes nothing while
  a list is being made: it asks for the end on the next turn of the reactor.
- `build fire` and `feed fire` end it first, so no wood is lost to it.
- What changes nothing: fair weather, a roof, a second shelter that stands, a
  fire that is cold already. A fault in the fire does not stop the lean-to's
  end.

`typeclasses.shelter.delay` is a reactor turned by hand, `next_turn()`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fire_under_shelter
"""

import re
from unittest import mock

from evennia.utils.test_resources import EvenniaCommandTest

from commands.fire_commands import CmdBuildFire
from tests.test_client_state import _FakeReactor
from tests.test_fire import BUILT, COLD, IN_RAIN, IN_SNOW, RAIN_TAKES_IT, SNOW_TAKES_IT
from tests.test_fire_warmth import COLD_GONE, VERY_COLD
from tests.test_lean_to import BEGUN
from tests.test_lean_to_wear import FALLS, _Worn
from tests.test_wet import DAMP
from typeclasses import fire as fires
from typeclasses import shelter
from typeclasses.fire import Fire
from world import decay, survival_ticker, thermal, wet

ENDS = [FALLS, RAIN_TAKES_IT, VERY_COLD]


class _Camp(_Worn):
    """char1 in a cold field in the rain, with a player, and dressed one degree warm."""

    def setUp(self):
        super().setUp()
        self.reactor = _FakeReactor()
        self._stack.enter_context(mock.patch(
            "typeclasses.shelter.delay", side_effect=self.reactor.delay, create=True))
        self.field.db.thermal_regime = "cold"
        self._stack.enter_context(mock.patch("world.thermal.worn_warmth", return_value=1))
        thermal.apply_thermal_stress(self.char1)
        self.lines.clear()

    def next_turn(self):
        """Turn the reactor once; every line char1 got from it."""
        self.lines.clear()
        self.reactor.run()
        return list(self.lines)

    def camp(self, hours=0):
        """A lean-to of that age and a lit fire, with char1 warm beside them."""
        thing, fire = self.lean_to(), self.lit()
        thermal.apply_thermal_stress(self.char1)
        self.assertTrue(fire.is_lit)                            # receipt
        if hours:
            decay.age_by(thing, hours)
        self.lines.clear()
        return thing, fire

    def tick(self):
        """One survival tick of char1; every line it got."""
        self.lines.clear()
        survival_ticker._deplete_character(self.char1)
        return list(self.lines)


class TestItIsLit(_Camp, EvenniaCommandTest):
    def test_in_rain_and_in_snow_beside_either_kind(self):
        for state, refusal in (("raining", IN_RAIN), ("snowing", IN_SNOW)):
            self.script.set_weather(state)
            for kind in (self.lean_to, self.shelter):
                with self.subTest(state=state, kind=kind.__name__):
                    self.give("wood", "wood", "flint")
                    self.assertEqual(self.type("build fire"), [refusal])    # receipt
                    self.assertEqual(len(self.carried("wood")), 2)
                    thing = kind()
                    self.assertEqual(self.type("build fire"), [BUILT, COLD_GONE])
                    (fire,) = self.here()
                    self.assertTrue(fire.is_lit)
                    for left in [thing, fire, *self.char1.contents]:
                        left.delete()
                    thermal.apply_thermal_stress(self.char1)

    def test_one_with_no_place_left_lights_it_too(self):
        thing = self.shelter(places=0)
        self.give("wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [BUILT, COLD_GONE])
        self.assertEqual(thing.under(), [])

    def test_one_past_its_life_is_ended_and_the_wood_is_kept(self):
        self.lean_to(240)
        self.give("wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [FALLS, IN_RAIN])
        self.assertEqual((self.here(), self.standing()), ([], []))
        self.assertEqual(len(self.carried("wood")), 2)

    def test_a_shelter_in_the_next_room_is_none_here(self):
        self.shelter(room=self.cellar)
        self.give("wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [IN_RAIN])


class TestItBurnsOn(_Camp, EvenniaCommandTest):
    def test_when_the_weather_turns(self):
        self.script.set_weather("clear")
        for kind in (self.lean_to, self.shelter):
            for state in ("raining", "snowing"):
                with self.subTest(kind=kind.__name__, state=state):
                    thing, fire = kind(), self.lit()
                    self.script.set_weather(state)
                    self.lines.clear()
                    fires.read_all()
                    self.assertEqual(self.lines, [])
                    self.assertEqual(fire.hours_left, 4)
                    thing.delete()
                    fire.delete()

    def test_who_has_a_place_is_dried_by_it_and_who_has_none_is_wetted(self):
        thing, fire = self.camp()
        second, third = self.player("Second"), self.player("Third")
        for char, points in ((self.char1, 0), (second, 0), (third, 10)):
            with self.subTest(char=char.key):
                char.db.wet = 6
                wet.advance(char)
                self.assertEqual(char.db.wet or 0, points)
        self.assertEqual(thing.under(), [self.char1, second])   # the fire took no place
        self.assertTrue(fire.is_lit)

    def test_it_is_fed(self):
        _thing, fire = self.camp()
        self.give("wood")
        self.type("feed fire")
        self.assertEqual(fire.hours_left, 6)

    def test_it_burns_down_all_the_same(self):
        _thing, fire = self.camp()
        fires.burn_by(fire, 4)
        self.assertFalse(fire.is_lit)
        self.assertIsNone(fire.put_out_by)


class TestItGoesWithTheShelter(_Camp, EvenniaCommandTest):
    def assertOut(self, thing, fire):
        self.assertIsNone(thing.pk)
        self.assertFalse(fire.is_lit)
        self.assertEqual(fire.put_out_by, "raining")
        self.assertEqual(fire.hours_lost, 4)
        self.assertEqual(self.next_turn(), [])                  # and nothing twice

    def test_the_end_itself(self):
        thing, fire = self.camp()
        with mock.patch.object(thermal, "apply_to_room", wraps=thermal.apply_to_room) as warmth:
            thing.crumble()
        self.assertEqual(self.lines, ENDS)
        warmth.assert_called_once_with(self.field)
        self.assertOut(thing, fire)

    def test_in_snow(self):
        thing, _fire = self.camp()
        self.script.set_weather("snowing")
        thing.crumble()
        self.assertEqual(self.lines, [FALLS, SNOW_TAKES_IT, VERY_COLD])

    def test_at_a_tick(self):
        """The tick asks the warmth before the rain; the cause is still read first."""
        thing, fire = self.camp(240)
        self.assertEqual(self.tick(), [*ENDS, DAMP])
        self.assertEqual(self.char1.db.wet, 4)
        self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 3)
        self.assertOut(thing, fire)

    def test_at_a_look_at_the_room(self):
        thing, fire = self.camp(240)
        seen = " ".join(self.type("look"))
        self.assertIn("a blazing fire", seen)
        self.assertIn("a failing lean-to", seen)
        self.assertNotIn(FALLS, seen)
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOut(thing, fire)

    def test_at_a_look_at_the_lean_to(self):
        thing, fire = self.camp(240)
        self.assertIn(shelter.LeanTo.DESCS[thing.FAILING], self.type("look lean-to"))
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOut(thing, fire)

    def test_at_a_reading_of_the_fire(self):
        thing, fire = self.camp(240)
        self.assertEqual(fire.word, Fire.BLAZING)
        self.assertIsNotNone(thing.pk)
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOut(thing, fire)

    def test_at_an_arrival(self):
        thing, fire = self.camp(240)
        self.char1.location = self.cellar
        self.char1.account = self.account                       # an arrival is a player's
        self.lines.clear()
        self.char1.move_to(self.field)
        self.assertLess(self.lines.index(FALLS), self.lines.index(RAIN_TAKES_IT))
        self.assertEqual((self.lines.count(FALLS), self.lines.count(RAIN_TAKES_IT)), (1, 1))
        self.assertOut(thing, fire)

    def test_as_a_new_one_is_begun(self):
        thing, fire = self.camp(240)
        self.stock()
        self.begin()
        self.assertEqual(self.lines, [*ENDS, BEGUN])
        self.assertOut(thing, fire)

    def test_as_the_fire_is_fed_and_the_wood_is_kept(self):
        thing, fire = self.camp(240)
        self.give("wood")
        self.assertEqual(self.type("feed fire"), [*ENDS, COLD])
        self.assertEqual(len(self.carried("wood")), 1)
        self.assertOut(thing, fire)

    def test_as_the_weather_turns(self):
        self.script.set_weather("clear")
        thing, fire = self.camp(240)
        self.script.set_weather("raining")
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, ENDS)
        self.assertOut(thing, fire)


class TestWhatChangesNothing(_Camp, EvenniaCommandTest):
    def test_fair_weather(self):
        self.script.set_weather("clear")
        thing, fire = self.camp()
        thing.crumble()
        self.assertEqual(self.lines, [FALLS])
        self.assertEqual(fire.hours_left, 4)

    def test_in_fair_weather_a_reading_ends_no_lean_to(self):
        self.script.set_weather("clear")
        thing, fire = self.camp(240)
        self.assertTrue(fire.is_lit)
        self.assertEqual(self.next_turn(), [])
        self.assertIsNotNone(thing.pk)

    def test_under_a_roof(self):
        fire = self.lit(room=self.cellar)
        with mock.patch.object(shelter, "stands_in") as asked:
            self.assertTrue(fire.is_lit)
        asked.assert_not_called()

    def test_a_second_shelter_that_stands(self):
        thing, fire = self.camp(240)
        self.shelter()
        thing.crumble()
        self.assertEqual(self.lines, [FALLS])
        self.assertTrue(fire.is_lit)
        self.assertEqual(self.next_turn(), [])

    def test_a_fire_that_is_cold_already(self):
        thing, fire = self.camp()
        fires.burn_by(fire, 5)
        thing.crumble()
        self.assertEqual(self.lines, [FALLS])
        self.assertIsNone(fire.put_out_by)

    def test_a_shelter_that_does_not_stand_saves_nothing(self):
        thing, fire = self.shelter(), self.lit()
        thing.stands = False
        self.assertFalse(fire.is_lit)

    def test_a_room_that_is_gone_by_the_next_turn(self):
        self.char1.location = self.cellar
        _thing, fire = self.lean_to(240), self.lit(room=self.field)
        self.assertTrue(fire.is_lit)
        self.assertEqual(len(self.reactor.queue), 1)            # receipt
        self.field.delete()
        self.assertEqual(self.next_turn(), [])

    def test_a_fault_in_the_fire_does_not_stop_the_end(self):
        thing, _fire = self.camp()
        with mock.patch.object(Fire, "read", side_effect=RuntimeError), \
                mock.patch("typeclasses.fire.logger.log_trace") as logged:
            self.assertTrue(thing.crumble())
        logged.assert_called_once()
        self.assertIsNone(thing.pk)

    def test_a_lean_to_that_will_not_end_leaves_the_other_fires_read(self):
        """At the weather's turn: the fault is one fire's, and logged."""
        self.script.set_weather("clear")
        self.camp(240)
        self.cellar.db.is_indoor = False
        other = self.lit(room=self.cellar)
        self.script.set_weather("raining")
        with mock.patch.object(shelter.LeanTo, "crumble", side_effect=RuntimeError), \
                mock.patch("typeclasses.fire.logger.log_trace") as logged:
            fires.read_all()
        logged.assert_called_once()
        self.assertEqual(other.put_out_by, "raining")


class TestTheHelp(_Camp, EvenniaCommandTest):
    def test_it_names_the_lean_to_and_no_figure(self):
        text = " ".join(CmdBuildFire.__doc__.split())
        self.assertIn("Beside a lean-to", text)
        self.assertIsNone(re.search(r"\d", text), text)

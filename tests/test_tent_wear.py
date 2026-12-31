"""
The tent's wear and its mending. Shelter, Task RO-T6
(docs/PolishedWorld_Shelter_Decomposition.md, ROD5, ROD6).

WHY THIS MODULE EXISTS
----------------------
A tent that stood in the weather for a month was as whole as on its first day.
Now it loses a point of its condition for every twelve exposed hours it stands
pitched. At nothing it keeps nothing off, and is still pitched until somebody
takes it down, whoever that is. `repair` makes it a tent again.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Whole points and no part of one: the hours under a point are kept from one
  reading to the next, and from one pitching to the next.
- The same number however often it is read; a long absence in one reading.
- Pitched and standing are two questions: one at nothing is refused to `get`
  and has its name, and shelters neither a body nor a fire.
- The last point is told once, before the fire that goes with it, and never
  in the middle of a list.
- A tent that is carried or lies about wears nothing, and neither does one
  that is at nothing already: mended, it begins with no hours against it.
- A poorly made tent begins more worn.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_tent_wear
"""

from unittest import mock

from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_fire import IN_RAIN, RAIN_TAKES_IT
from tests.test_fire_under_shelter import _Camp
from tests.test_fire_warmth import VERY_COLD
from tests.test_tent import (
    BEGUN, DOWN, NO_TENT_OF_YOURS, NOT_TAKEN, NOT_YOURS, PITCHED, STANDS, _Pitch,
)
from tests.test_wet import DAMP
from typeclasses import fire as fires
from typeclasses import shelter
from typeclasses.fire import Fire
from world import decay, thermal
from world.recipes import TentRecipe

GIVES_WAY = "The last sound seam in the tent gives way, and it keeps nothing off any more."
WORN_THROUGH = "Your tent is worn through and would keep nothing off. It must be mended first."
NO_USE = "Your tent is worn through and keeps nothing off. There is no use in inviting anyone."
SPENT = ("It is worn through and keeps nothing off. Anyone may take it down, and it must be "
         "down before it can be mended.")
ENDS = [GIVES_WAY, RAIN_TAKES_IT, VERY_COLD]


class _Weathered(_Camp, _Pitch):
    """char1 in a cold field in the rain, and a weather whose clock can be put forward."""

    def pass_hours(self, hours):
        """Let the exposed counter go forward by `hours`, and nothing else."""
        decay.counter(decay.EXPOSED)                            # seeds the clock
        counters = dict(self.script.attributes.get(decay.COUNTERS_ATTR))
        counters[decay.EXPOSED] += hours
        self.script.attributes.add(decay.COUNTERS_ATTR, counters)

    def worn(self, by=None, condition=1):
        """A tent pitched by `by` whose last points are due, and not charged."""
        thing = self.tent(by=by or self.char1)
        thing.condition = condition
        self.pass_hours(12 * condition)
        self.assertEqual(thing.condition, condition)            # receipt
        return thing

    def spent(self, by=None):
        """A tent that is pitched and at nothing, and the room has been told."""
        thing = self.tent(by=by or self.char1)
        thing.condition = 0
        return thing


class TestThePoints(_Weathered, EvenniaCommandTest):
    def test_eleven_hours_and_twelve(self):
        thing = self.tent(by=self.char1)
        for hours, condition in ((11, 100), (1, 99), (11, 99), (1, 98)):
            self.pass_hours(hours)
            self.assertIn(f"Condition: {condition}%", self.type("look tent"))
            self.assertEqual(thing.condition, condition)

    def test_rain_and_season_wear_it(self):
        """Summer is 2 an hour, and the rain is half as much again."""
        self.season = "summer"
        self.script.set_weather("raining")
        thing = self.tent(by=self.char1)
        self.at_hour(3)
        self.assertEqual(thing.condition_now, 100)
        self.at_hour(4)
        self.assertEqual(thing.condition_now, 99)

    def test_read_often_and_read_once(self):
        often, once = self.tent(by=self.char1), self.tent(by=self.char1)
        for _ in range(100):
            self.pass_hours(5)
            often.charge()
        once.charge()
        self.assertEqual((often.condition, once.condition), (59, 59))

    def test_a_reading_writes_nothing(self):
        thing = self.worn()
        stamp = dict(thing.attributes.get(shelter.PITCHED_ATTR))
        self.assertFalse(thing.stands)
        self.assertEqual(thing.condition_now, 0)
        shelter.stands_in(self.field)
        self.assertEqual(thing.condition, 1)
        self.assertEqual(dict(thing.attributes.get(shelter.PITCHED_ATTR)), stamp)

    def test_who_seeks_shelter_charges_it(self):
        thing = self.tent(by=self.char1)
        self.pass_hours(30)
        self.assertEqual(self.after(), 4)
        self.assertEqual(thing.condition, 98)

    def test_a_long_absence_is_one_reading(self):
        thing = self.tent(by=self.char1)
        self.pass_hours(12 * 5000)
        self.assertEqual(self.tick(), [GIVES_WAY, DAMP])
        self.assertEqual(thing.condition, 0)

    def test_the_guests_are_kept_when_it_is_charged(self):
        thing = self.tent(by=self.char1)
        guest = self.player("Guest")
        thing.invite(guest)
        self.pass_hours(12)
        thing.charge()
        self.assertEqual((thing.pitcher, thing.guests), (self.char1, [guest]))


class TestTwoEvenings(_Weathered, EvenniaCommandTest):
    def test_the_hours_under_a_point_are_kept(self):
        thing = self.tent(by=self.char1)
        self.pass_hours(9)
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertEqual(thing.condition, 100)
        thing.attributes.reset_cache()
        self.pass_hours(500)                                    # carried
        self.assertTrue(thing.pitch(self.char1))
        self.assertEqual(thing.condition_now, 100)
        self.pass_hours(9)
        self.type("take down tent")
        self.assertEqual(thing.condition, 99)
        thing.pitch(self.char1)
        self.pass_hours(5)
        self.assertEqual(thing.condition_now, 99)
        self.pass_hours(1)
        self.assertEqual(thing.condition_now, 98)

    def test_whole_points_are_charged_as_it_is_taken_down(self):
        thing = self.tent(by=self.char1)
        self.pass_hours(30)
        self.type("take down tent")
        self.assertEqual(thing.condition, 98)

    def test_staff_who_move_it_do_not_spare_it(self):
        thing = self.tent(by=self.char1)
        self.pass_hours(30)
        thing.move_to(self.cellar, quiet=True, move_type="teleport")
        self.assertEqual(thing.condition, 98)
        self.assertFalse(thing.pitched)

    def test_a_loose_one_does_not_wear(self):
        lying, carried = self.tent(), self.packed()
        self.pass_hours(1200)
        for thing in (lying, carried):
            self.assertEqual((thing.condition_now, thing.condition), (100, 100))
            thing.move_to(self.cellar, quiet=True)
            self.assertEqual(thing.condition, 100)

    def test_a_fault_in_the_clock_does_not_leave_it_pitched_in_the_hand(self):
        thing = self.tent(by=self.char1)
        with mock.patch("typeclasses.shelter.decay.counter", side_effect=RuntimeError), \
                mock.patch("typeclasses.shelter.logger.log_trace") as logged:
            self.assertTrue(thing.move_to(self.char1, quiet=True, move_type="get"))
        logged.assert_called_once()
        self.assertFalse(thing.pitched)
        self.assertEqual(thing.condition, 100)


class TestTheLastPoint(_Weathered, EvenniaCommandTest):
    def beside(self):
        """A tent whose last point is due, not charged, and a fire that burns beside it."""
        thing = self.tent(by=self.char1)
        thing.condition = 1
        fire = self.lit()
        thermal.apply_thermal_stress(self.char1)
        self.assertTrue(fire.is_lit)                            # receipt
        self.pass_hours(12)
        self.lines.clear()
        return thing, fire

    def assertOver(self, thing, fire):
        self.assertEqual(thing.condition, 0)
        self.assertTrue(thing.pitched)
        self.assertEqual(fire.put_out_by, "raining")
        self.assertEqual(self.next_turn(), [])                  # and nothing twice
        shelter.end_fallen(self.field)
        self.assertEqual(self.lines, [])

    def test_at_a_tick(self):
        thing, fire = self.beside()
        self.assertEqual(self.tick(), [*ENDS, DAMP])
        self.assertOver(thing, fire)

    def test_with_four_under_it(self):
        thing = self.tent(by=self.char1)
        guests = [self.player(f"Guest{n}") for n in range(3)]
        for guest in guests:
            thing.invite(guest)
        bodies = [self.char1, *guests]
        self.assertEqual([shelter.over(body) for body in bodies], [thing] * 4)
        thing.condition = 1
        self.pass_hours(12)
        self.assertEqual([shelter.over(body) for body in bodies], [None] * 4)
        self.assertEqual(self.lines.count(GIVES_WAY), 1)

    def test_at_a_look_at_the_room(self):
        thing, fire = self.beside()
        seen = " ".join(self.type("look"))
        self.assertIn("a blazing fire", seen)
        self.assertIn(PITCHED, seen)
        self.assertNotIn(GIVES_WAY, seen)
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOver(thing, fire)

    def test_at_a_look_at_the_tent(self):
        thing, fire = self.beside()
        seen = self.type("look tent")
        self.assertIn("Condition: 0%", seen)
        self.assertIn(SPENT, seen)
        self.assertNotIn(GIVES_WAY, seen)
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOver(thing, fire)

    def test_at_a_reading_of_the_fire(self):
        thing, fire = self.beside()
        self.assertEqual(fire.word, Fire.BLAZING)
        self.assertEqual(self.next_turn(), ENDS)
        self.assertOver(thing, fire)

    def test_as_it_is_taken_down(self):
        thing, fire = self.beside()
        self.assertEqual(self.type("take down tent"), [*ENDS, DOWN])
        self.assertEqual((thing.condition, thing.location), (0, self.char1))
        self.assertFalse(fire.is_lit)

    def test_as_the_weather_turns(self):
        self.script.set_weather("clear")
        thing, fire = self.beside()
        self.script.set_weather("raining")
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, ENDS)
        self.assertOver(thing, fire)

    def test_beside_another_that_stands_the_fire_burns_on(self):
        _thing, fire = self.beside()
        self.lean_to()
        shelter.end_fallen(self.field)
        self.assertEqual(self.lines, [GIVES_WAY])
        self.assertTrue(fire.is_lit)


class TestWornThrough(_Weathered, EvenniaCommandTest):
    def test_it_shelters_nobody_and_is_still_pitched(self):
        thing = self.spent()
        self.assertEqual((thing.pitched, thing.stands), (True, False))
        self.assertIsNone(shelter.over(self.char1))
        self.assertEqual(self.after(), 10)
        self.assertIn(PITCHED, self.listed())
        self.assertEqual(self.type("get tent"), [NOT_TAKEN])
        self.assertIs(thing.location, self.field)
        self.assertEqual(thing.pitcher, self.char1)

    def test_no_fire_is_lit_beside_it(self):
        self.spent()
        self.give("wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [IN_RAIN])

    def test_anyone_takes_it_down(self):
        thing = self.tent(by=self.other())
        self.assertEqual(self.type("take down tent"), [NOT_YOURS])
        thing.condition = 0
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertIs(thing.location, self.char1)

    def test_anyone_takes_down_one_whose_last_point_is_due(self):
        thing = self.worn(by=self.other())
        self.assertEqual(self.type("take down tent"), [GIVES_WAY, DOWN])
        self.assertIs(thing.location, self.char1)

    def test_ones_own_before_one_that_is_worn_through(self):
        theirs, mine = self.spent(by=self.other()), self.tent(by=self.char1)
        self.type("take down tent")
        self.assertEqual((theirs.pitched, mine.pitched), (True, False))
        self.type("take down tent")
        self.assertFalse(theirs.pitched)

    def test_the_look_says_what_can_be_done(self):
        self.spent()
        seen = self.type("look tent")
        self.assertIn(SPENT, seen)
        self.assertIn("Condition: 0%", seen)
        self.assertFalse([line for line in seen if "pitched it" in line])

    def test_nobody_is_invited_into_it(self):
        self.other()
        name = self.char2.get_display_name(self.char1)
        thing = self.spent()
        self.assertEqual(self.type(f"invite {name}"), [NO_USE])
        self.assertEqual(thing.guests, [])
        self.spent(by=self.char2)
        whole = self.tent(by=self.char1)
        self.type(f"invite {name}")
        self.assertEqual((thing.guests, whole.guests), ([], [self.char2]))
        thing.delete()
        whole.delete()
        self.assertEqual(self.type(f"invite {name}"), [NO_TENT_OF_YOURS])


class TestPitchedAgain(_Weathered, EvenniaCommandTest):
    def mend(self, thing, result="success"):
        """`repair tent` by char1, with what it takes, to that result."""
        self.give("cloth", "twine", "needle")
        self.char1.cooldowns.clear()
        outcome = {"result": result, "success": result in ("success", "critical"),
                   "roll": 1, "target": 50}
        with mock.patch("commands.repair_commands.skill_check", return_value=outcome), \
                mock.patch.object(self.char1, "attempt_skill_improvement", return_value=None), \
                mock.patch.object(self.char1, "_improvement_feedback", return_value=""):
            self.type("repair tent")
        self.lines.clear()
        return thing.condition

    def test_mended_from_nothing(self):
        thing = self.worn()
        self.pass_hours(12 * 40 + 7)                            # it goes on standing there
        self.type("take down tent")
        self.assertEqual(thing.condition, 0)
        self.assertEqual(self.mend(thing), 30)
        self.assertEqual(self.finish(self.pitching()), [STANDS])
        self.assertEqual(thing.condition_now, 30)
        self.assertIs(shelter.over(self.char1), thing)
        self.pass_hours(11)
        self.assertEqual(thing.condition_now, 30)
        self.pass_hours(1)
        self.assertEqual(thing.condition_now, 29)

    def test_one_that_is_worn_through_is_not_pitched(self):
        thing = self.packed()
        thing.condition = 0
        self.assertIsNone(self.pitching())
        self.assertEqual(self.lines, [WORN_THROUGH])
        self.assertIs(thing.location, self.char1)

    def test_a_sound_one_in_the_same_hands_is(self):
        spent, sound = self.packed(), self.packed()
        spent.condition = 0
        call = self.pitching()
        self.assertEqual(self.lines, [BEGUN])
        self.assertEqual(self.finish(call), [STANDS])
        self.assertEqual((spent.pitched, sound.pitched), (False, True))

    def test_botched_in_the_middle_of_the_work(self):
        thing = self.packed()
        thing.condition = 5
        call = self.pitching()
        self.assertEqual(self.mend(thing, "fumble"), 0)
        self.assertEqual(self.finish(call), [WORN_THROUGH])
        self.assertIs(thing.location, self.char1)
        self.assertFalse(thing.pitched)


class TestAsItIsMade(_Weathered, EvenniaCommandTest):
    def test_a_poor_one_begins_more_worn(self):
        for quality, condition in ((110, 100), (100, 90), (50, 70), (25, 50)):
            with self.subTest(quality=quality):
                thing = self.packed()
                thing.db.quality = quality
                TentRecipe(self.char1)._finalize_item(thing, {})
                self.assertEqual(thing.condition, condition)
                self.assertEqual("superior tent" in thing.aliases.all(), quality > 100)
                thing.delete()

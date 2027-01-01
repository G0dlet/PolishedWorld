"""
Tests for the bedroll (Sleep and Bedroll NI-T8, NID5): anyone can make a bed to
carry, and it wears out. `tests/test_sleep.py` has what is bedding in general,
`tests/test_sleeping.py` and `tests/test_night_away.py` the two sleeps.

Each class presses one bug:

    TestMade            a roll behind a gate, or that no recipe makes; one that
                        starts as good whoever made it
    TestTheHours        a part of a point lost between two naps, or kept for a
                        roll that has come to nothing
    TestWhichOne        one at nothing that is bedding still, one in a pack
                        that is not found, one in a pack on the ground that is
    TestAtTheKeyboard   a sleep that wears nothing, or a long one that wears
                        by its length; the pallets wearing the roll
    TestAway            the same for the time away, and the night of one that
                        logs out asleep on a roll's last point
    TestGoneMeanwhile   a roll deleted or given away while its owner is a statue
    TestTold            a roll that comes to nothing in silence, or is told of
                        to one who cannot hear it or no longer has it
    TestMended          a roll that `repair` does not give back

The clock and the fixtures are those of `tests/test_night_away.py`. The figures
are written by hand: a point for four of the game's hours, at most two a sleep;
at the keyboard four hours are five real minutes, and away they are one hour.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_bedroll
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import craft
from evennia.prototypes.spawner import spawn

from commands.repair_commands import CmdRepair
from tests.test_night_away import NIGHT, AwayBase
from tests.test_sleeping import HOUR, MINUTE
from tests.test_work_command import captured_messages
from typeclasses.bedroll import Bedroll
from typeclasses.durable import DurableObject
from world import sleep
from world.knowledge import render_recipe_detail_by_name

WORN_THROUGH = (
    "Your bedroll has worn through under you, and gives no rest until it is mended.")
LOOK_WORN = "It is worn through and gives no rest until it is mended."
# Four hours from 20 points are not enough.
WAKE = "You wake, and get to your feet. You have not slept your fill."
STARTLED = "You start awake."
WEEK = 7 * 24 * 4            # game hours
NEEDS = ("cloth", "cloth", "plant_fiber", "plant_fiber", "twine")


class RollBase(AwayBase):
    """char1 on bare ground, with what rolls the test gives it."""

    def setUp(self):
        super().setUp()
        self.room1.db.is_bedded = False

    def give(self, key, location=None):
        (thing,) = spawn(key)
        thing.location = location or self.char1
        return thing

    def roll(self, condition=100, location=None):
        roll = self.give("bedroll", location)
        roll.condition = condition
        return roll

    def nap(self, game_hours, gauge=20, hours_awake=30):
        """A sleep at the keyboard of that many hours, ended by `wake`."""
        self.lie_down(gauge, hours_awake, bedded=False)
        self.world.run(game_hours * HOUR / 48)
        sleep.get_up(self.char1)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.world.run(0)

    def slept_away(self, game_hours, gauge=40, hours_awake=10):
        self.body(gauge, hours_awake, bedded=False)
        said = self.away(game_hours)
        self.world.run(0)
        return said


class TestMade(RollBase):

    def test_the_prototype(self):
        roll = self.roll()
        self.assertIsInstance(roll, Bedroll)
        self.assertIsInstance(roll, DurableObject)
        self.assertEqual((roll.key, roll.db.enc), ("bedroll", 1))
        self.assertTrue(roll.mendable)
        self.assertEqual(self.char1.search("roll", quiet=True), [roll])

    def test_the_card(self):
        detail = render_recipe_detail_by_name("bedroll")
        self.assertIsNotNone(detail)
        for words in ("2x cloth", "2x fiber", "1x twine", "needle",
                      "Craft 20% minimum", "30 seconds"):
            self.assertIn(words, detail)

    def make(self, face, skill=20):
        """One craft with the d100 set, by one who has learned nothing."""
        self.assertFalse(self.char1.knows_recipe("bedroll"))
        self.char1.skills.get("craft").current = skill
        inputs = [self.give(key) for key in NEEDS]
        needle = self.give("bone_needle")
        with mock.patch("world.skillcheck.randint", return_value=face):
            made = craft(self.char1, "bedroll", *inputs, needle)
        return made, inputs

    def test_its_quality_is_where_it_starts(self):
        for face, condition in ((1, 100), (15, 90), (50, 70), (100, 50)):
            made, inputs = self.make(face)
            self.assertEqual(len(made or ()), 1, face)
            (roll,) = made
            self.assertIsInstance(roll, Bedroll)
            self.assertEqual(roll.location, self.char1)
            self.assertEqual(roll.condition, condition, face)
            self.assertEqual([thing.pk for thing in inputs], [None] * 5)
            self.assertIs(sleep.bedding_for(self.char1), roll)
            roll.delete()

    def test_below_the_floor_nothing_is_spent(self):
        made, inputs = self.make(1, skill=19)
        self.assertFalse(made)
        self.assertTrue(all(thing.pk for thing in inputs))


class TestTheHours(RollBase):
    """The roll by itself: `slept_on` is given the seconds of one sleep."""

    def worn_by(self, *hours, start=100):
        roll = self.roll(start)
        for each in hours:
            roll.slept_on(each * HOUR)
        return start - roll.condition

    def test_a_point_for_every_four_hours(self):
        for hours, points in (((3.99,), 0), ((4,), 1), ((7.99,), 1), ((8,), 2)):
            self.assertEqual(self.worn_by(*hours), points, hours)

    def test_naps_add_up(self):
        self.assertEqual(self.worn_by(2, 2), 1)
        self.assertEqual(self.worn_by(3, 3, 3, 3), 3)
        self.assertEqual(self.worn_by(7, 1, 7, 1), 4)
        self.assertEqual(self.worn_by(*[0.1] * 40), 1)

    def test_each_roll_has_its_own(self):
        one, other = self.roll(), self.roll()
        one.slept_on(2 * HOUR)
        other.slept_on(2 * HOUR)
        self.assertEqual((one.condition, other.condition), (100, 100))

    def test_nothing_is_the_floor_and_takes_what_was_left_over(self):
        roll = self.roll(1)
        roll.slept_on(7 * HOUR)
        self.assertEqual(roll.condition, 0)
        roll.slept_on(8 * HOUR)
        roll.condition = 30
        roll.slept_on(3 * HOUR)
        self.assertEqual(roll.condition, 30)
        roll.slept_on(1 * HOUR)
        self.assertEqual(roll.condition, 29)


class TestWhichOne(RollBase):

    def test_at_one_and_at_nothing(self):
        roll = self.roll(1)
        self.assertIs(sleep.bedding_for(self.char1), roll)
        roll.condition = 0
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_in_a_pack_that_is_carried(self):
        roll = self.roll(location=self.give("backpack"))
        self.assertIs(sleep.bedding_for(self.char1), roll)

    def test_in_a_pack_on_the_ground(self):
        self.roll(location=self.give("backpack", self.room1))
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_on_the_ground(self):
        self.roll(location=self.room1)
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_in_anothers_pack(self):
        self.roll(location=self.give("backpack", self.char2))
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_what_a_body_that_is_carried_has(self):
        self.char2.location = self.char1
        self.roll(location=self.char2)
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_the_most_worn_first_wherever_it_is(self):
        self.roll(60)
        worn = self.roll(20, self.give("backpack"))
        self.roll(40)
        self.roll(0)
        self.assertIs(sleep.bedding_for(self.char1), worn)
        worn.location = self.room1
        self.assertEqual(sleep.bedding_for(self.char1).condition, 40)


class TestAtTheKeyboard(RollBase):

    def test_a_night(self):
        roll = self.roll()
        said = self.lie_down(40, 20, bedded=False)
        self.assertIn("You lie down and pull the quiet over you.", said)
        self.assertEqual(self.minutes_to_waking(), 10)
        self.assertEqual(self.gauge.current, 100)
        self.assertEqual(roll.condition, 98)

    def test_two_naps_are_a_point(self):
        roll = self.roll()
        self.nap(2)
        self.assertEqual(roll.condition, 100)
        self.nap(2)
        self.assertEqual(roll.condition, 99)

    def test_ten_hours_are_eight(self):
        """And the two beyond are not kept for the next sleep."""
        roll = self.roll()
        self.lie_down(0, 20, bedded=False)
        self.assertEqual(self.minutes_to_waking(), 12.5)
        self.assertEqual(roll.condition, 98)
        self.nap(2)
        self.assertEqual(roll.condition, 98)

    def test_not_before_it_ends(self):
        roll = self.roll()
        self.lie_down(0, 20, bedded=False)
        self.world.run(6 * MINUTE)
        self.assertEqual(roll.condition, 100)

    def test_the_pallets_spare_it(self):
        roll = self.roll()
        self.lie_down(40, 20, bedded=True)
        self.minutes_to_waking()
        roll.slept_on(3 * HOUR)
        self.assertEqual(roll.condition, 100)

    def test_one_roll_of_two(self):
        worn, whole = self.roll(50), self.roll(90)
        self.nap(8)
        self.assertEqual((worn.condition, whole.condition), (48, 90))

    def test_in_the_pack(self):
        roll = self.roll(location=self.give("backpack"))
        self.nap(8)
        self.assertEqual(roll.condition, 98)

    def test_a_collapse_sleeps_on_it_too(self):
        roll = self.roll()
        self.body(0, 30, bedded=False)
        self.char1.collapse()
        self.assertEqual(self.char1.db.sleep["bedding"], roll)
        self.world.run(8)
        self.assertEqual(self.gauge.current, 1)
        self.world.run(5 * MINUTE)
        sleep.get_up(self.char1)
        self.assertEqual(roll.condition, 99)

    def test_however_it_ends(self):
        for end in (sleep.rouse, sleep.startle, sleep.lose, sleep.leave):
            roll = self.roll()
            self.lie_down(20, 30, bedded=False)
            self.world.run(5 * MINUTE)
            end(self.char1)
            self.assertFalse(sleep.is_asleep(self.char1))
            self.assertEqual(roll.condition, 99, end.__name__)
            roll.delete()

    def test_it_is_bedding_until_morning(self):
        roll = self.roll(1)
        self.lie_down(20, 30, bedded=False)
        self.assertEqual(self.minutes_to_waking(), 10)
        self.assertEqual(self.gauge.current, 100)
        self.assertEqual(roll.condition, 0)
        said = self.lie_down(20, 30, bedded=False)
        self.assertIn("bare ground", said)

    def test_a_fault_in_the_wear_wakes_the_body_all_the_same(self):
        self.roll()
        self.lie_down(20, 30, bedded=False)
        with mock.patch.object(Bedroll, "slept_on", side_effect=RuntimeError("no")), \
                mock.patch("world.sleep.logger.log_trace") as logged:
            sleep.get_up(self.char1)
        self.assertEqual(logged.call_count, 1)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertEqual(len(self.log_lines()), 1)


class TestAway(RollBase):

    def test_a_night_and_a_week(self):
        for hours in (8, 24, WEEK):
            roll = self.roll()
            self.assertEqual(self.slept_away(hours), [NIGHT], hours)
            self.assertEqual(self.gauge.current, 100, hours)
            self.assertEqual(roll.condition, 98, hours)
            roll.delete()

    def test_a_night_lowers_nobody_on_it(self):
        self.roll()
        self.slept_away(8, gauge=100)
        self.assertEqual(self.gauge.current, 100)

    def test_time_that_gave_nothing_wears_it(self):
        """No line for the player and none in the log, and a point all the same."""
        roll = self.roll()
        self.assertEqual(self.slept_away(4, gauge=100), [])
        self.assertEqual(self.log_lines(), [])
        self.assertEqual(roll.condition, 99)

    def test_ten_seconds_cost_nothing(self):
        roll = self.roll()
        for _ in range(20):
            self.slept_away(40 / HOUR)
        self.assertEqual(roll.condition, 100)

    def test_naps_at_the_keyboard_and_away_add_up(self):
        roll = self.roll()
        self.nap(2)
        self.slept_away(2)
        self.assertEqual(roll.condition, 99)

    def test_the_pallets_spare_it(self):
        roll = self.roll()
        self.body(40, 10, bedded=True)
        self.away(WEEK)
        self.assertEqual(roll.condition, 100)

    def test_one_that_logs_out_asleep_has_two_sleeps(self):
        roll = self.roll()
        self.lie_down(20, 30, bedded=False)
        self.world.run(5 * MINUTE)
        self.log_out()
        self.assertEqual(roll.condition, 99)
        self.world.run(24 * HOUR)
        self.log_in()
        self.assertEqual(roll.condition, 97)

    def test_the_night_goes_on_on_a_roll_that_the_keyboard_wore_out(self):
        """A dropped line costs nothing (NID1)."""
        roll = self.roll(1)
        self.lie_down(20, 30, bedded=False)
        self.world.run(5 * MINUTE)
        self.log_out()
        self.assertEqual(roll.condition, 0)
        self.assertEqual(self.char1.db.sleep["bedding"], roll)
        self.world.run(24 * HOUR)
        with captured_messages(self.char1) as seen:
            self.account.puppet_object(self.session, self.char1)
            self.world.run(0)
        self.assertEqual(self.gauge.current, 100)
        self.assertLess(seen.index(NIGHT), seen.index(WORN_THROUGH))

    def test_one_that_was_awake_looks_for_bedding_as_it_goes(self):
        self.roll(0)
        self.slept_away(8, gauge=100)
        self.assertEqual(self.gauge.current, 80)


class TestGoneMeanwhile(RollBase):

    def test_deleted(self):
        roll = self.roll()
        self.body(40, 10, bedded=False)
        self.log_out()
        roll.delete()
        self.world.run(6 * HOUR)
        with mock.patch("world.sleep.logger.log_trace") as logged:
            self.assertEqual(self.log_in(), [NIGHT])
        logged.assert_not_called()
        self.assertEqual(self.gauge.current, 100)

    def test_given_away(self):
        """It was slept on, whoever has it now; and it is not theirs to hear of."""
        roll = self.roll(2)
        other = self.roll(50, self.char2)
        self.body(40, 10, bedded=False)
        self.log_out()
        roll.location = self.char2
        self.world.run(6 * HOUR)
        with captured_messages(self.char1) as mine, captured_messages(self.char2) as theirs:
            self.account.puppet_object(self.session, self.char1)
            self.world.run(0)
        self.assertIn(NIGHT, mine)
        self.assertEqual((roll.condition, other.condition), (0, 50))
        self.assertNotIn(WORN_THROUGH, mine + theirs)


class TestTold(RollBase):

    def told(self, end, condition=1, location=None):
        """What char1 reads from an ending after four hours."""
        self.roll(condition, location)
        self.lie_down(20, 30, bedded=False)
        self.world.run(5 * MINUTE)
        with captured_messages(self.char1) as seen, captured_messages(self.char2) as room:
            end(self.char1)
            self.world.run(0)
        self.assertNotIn(WORN_THROUGH, room)
        return [line for line in seen if line in (WORN_THROUGH, WAKE, STARTLED)]

    def test_after_the_waking(self):
        self.assertEqual(self.told(sleep.get_up), [WAKE, WORN_THROUGH])

    def test_after_the_line_of_what_woke_it(self):
        self.assertEqual(self.told(sleep.startle), [STARTLED, WORN_THROUGH])

    def test_in_the_pack(self):
        self.assertEqual(self.told(sleep.get_up, location=self.give("backpack")),
                         [WAKE, WORN_THROUGH])

    def test_one_that_holds_is_not_told_of(self):
        self.assertEqual(self.told(sleep.get_up, condition=2), [WAKE])

    def test_the_senseless_and_the_dead_are_not(self):
        self.assertEqual(self.told(sleep.lose), [])

    def test_the_look_says_so(self):
        roll = self.roll(1)
        self.assertNotIn(LOOK_WORN, roll.return_appearance(self.char1))
        roll.condition = 0
        text = roll.return_appearance(self.char1)
        self.assertLess(text.index(LOOK_WORN), text.index("Condition:"))


class TestMended(RollBase):

    def test_a_roll_at_nothing_is_bedding_again(self):
        roll = self.roll(0)
        for key in ("cloth", "twine", "bone_needle"):
            self.give(key)
        self.char1.skills.get("craft").current = 50
        with mock.patch("world.skillcheck.randint", return_value=40):
            said = self.call(CmdRepair(), "bedroll", caller=self.char1)
        self.assertIn("in better shape now", said)
        self.assertEqual(roll.condition, 30)
        self.assertIs(sleep.bedding_for(self.char1), roll)
        self.nap(8)
        self.assertEqual(roll.condition, 28)

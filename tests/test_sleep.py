"""
Unit tests for world/sleep.py: the rates of sleep and rest (Sleep and Bedroll
NI-T1, NID2).

Each class presses one bug:

    TestTheRows       a number of the book's typed wrong, or a ceiling that
                      is no longer the top of its fatigue level
    TestPointsFor     hours turned into points at the wrong row, a part of a
                      point given, or a float's error that costs a whole one
    TestRealSeconds   the factor left out or applied the wrong way: the
                      decomposition's table of what each thing takes at the
                      keyboard (its §4, 3), written out by hand
    TestANight        the night's bound read with `>` instead of `>=`

The figures are written by hand and never read back from the module.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleep
"""

from django.conf import settings
from django.test import SimpleTestCase

from world import fatigue, sleep


class TestTheRows(SimpleTestCase):
    """The book's rows, and their tie to the fatigue table."""

    def test_hours_a_level(self):
        self.assertEqual(sleep.BEDDED.hours, 2)
        self.assertEqual(sleep.GROUND.hours, 4)
        self.assertEqual(sleep.REST.hours, 4)

    def test_ceilings(self):
        self.assertEqual(sleep.BEDDED.ceiling, 100)
        self.assertEqual(sleep.GROUND.ceiling, 80)
        self.assertEqual(sleep.REST.ceiling, 80)

    def test_each_ceiling_is_the_top_of_its_level(self):
        # A point more would be the next level: a rest would end Fresh.
        tops = {level.word: level.upper for level in fatigue.LEVELS}
        self.assertEqual(sleep.BEDDED.ceiling, tops["fresh"])
        self.assertEqual(sleep.GROUND.ceiling, tops["winded"])
        self.assertEqual(sleep.REST.ceiling, tops["winded"])


class TestPointsFor(SimpleTestCase):
    """Game hours to whole points of the gauge."""

    def test_a_level_takes_the_rows_hours(self):
        for row in (sleep.BEDDED, sleep.GROUND, sleep.REST):
            self.assertEqual(sleep.points_for(row, row.hours), 20, row)

    def test_from_wearied_to_each_ceiling(self):
        # §4, 3: 40 to 100 on bedding is 1.5 real hours away, 6 in the game;
        # 40 to 80 on the ground is 2, which is 8.
        self.assertEqual(sleep.points_for(sleep.BEDDED, 6), 60)
        self.assertEqual(sleep.points_for(sleep.GROUND, 8), 40)

    def test_a_part_of_a_point_is_not_given(self):
        self.assertEqual(sleep.points_for(sleep.GROUND, 0.19), 0)
        self.assertEqual(sleep.points_for(sleep.GROUND, 0.39), 1)

    def test_a_floats_error_costs_no_point(self):
        # Hours added up a point's length at a time: eight tenths of an hour
        # on bedding come to 0.7999..., which a plain division makes 7.
        for row in (sleep.BEDDED, sleep.GROUND):
            hours = 0.0
            for point in range(1, 101):
                hours += row.hours / 20
                self.assertEqual(sleep.points_for(row, hours), point, (row, point))


class TestRealSeconds(SimpleTestCase):
    """What each thing takes at the keyboard, twelve times the book (NID2)."""

    def test_the_clock_the_figures_stand_on(self):
        self.assertEqual(settings.TIME_FACTOR, 4)

    def test_a_point(self):
        self.assertEqual(sleep.seconds_a_point(sleep.BEDDED), 7.5)
        self.assertEqual(sleep.seconds_a_point(sleep.GROUND), 15)
        self.assertEqual(sleep.seconds_a_point(sleep.REST), 15)

    def test_a_level(self):
        self.assertEqual(sleep.real_seconds(sleep.BEDDED.hours), 150)
        self.assertEqual(sleep.real_seconds(sleep.GROUND.hours), 300)
        self.assertEqual(sleep.real_seconds(sleep.REST.hours), 300)

    def test_a_night(self):
        self.assertEqual(sleep.real_seconds(sleep.NIGHT_HOURS), 600)

    def test_the_game_clocks_own_factor_is_read(self):
        with self.settings(TIME_FACTOR=8):
            self.assertEqual(sleep.seconds_a_point(sleep.REST), 7.5)


class TestANight(SimpleTestCase):
    """Eight game hours is a night and starts the day again; less is a nap."""

    def test_the_bound(self):
        self.assertFalse(sleep.is_night(0))
        self.assertFalse(sleep.is_night(7.99))
        self.assertTrue(sleep.is_night(8))
        self.assertTrue(sleep.is_night(200))

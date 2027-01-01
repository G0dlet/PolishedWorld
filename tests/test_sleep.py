"""
Unit tests for world/sleep.py: the rates of sleep and rest (Sleep and Bedroll
NI-T1, NID2), and what is bedding (NI-T2, NID3).

Each class presses one bug:

    TestTheRows       a number of the book's typed wrong, or a ceiling that
                      is no longer the top of its fatigue level
    TestPointsFor     hours turned into points at the wrong row, a part of a
                      point given, or a float's error that costs a whole one
    TestRealSeconds   the factor left out or applied the wrong way: the
                      decomposition's table of what each thing takes at the
                      keyboard (its §4, 3), written out by hand
    TestANight        the night's bound read with `>` instead of `>=`
    TestIsBedded      a roof taken for a bed, or a flag read by its being there
    TestBeddingFor    a shelter that gives rest, a bedroll worn where there are
                      pallets, one on the ground slept on by whoever is near,
                      or one that answers no and is taken all the same
    TestBeddedCensus  a second reader of the room's flag

The bedroll has its own module, `tests/test_bedroll.py` (NI-T8). A plain object
that is given the method stands for it here. What the seed writes is
`tests/test_seeding.py`'s.

The figures are written by hand and never read back from the module.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleep
"""

from django.conf import settings
from django.test import SimpleTestCase
from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaTest

from tests.test_haven import production_census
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


class TestIsBedded(EvenniaTest):
    """The one reader of the room's flag, in the form of `is_haven`."""

    def test_no_room_is_not_bedded(self):
        self.assertIs(sleep.is_bedded(None), False)

    def test_a_room_without_the_attribute_is_not_bedded(self):
        self.assertIs(sleep.is_bedded(self.room1), False)

    def test_a_roof_is_no_bed(self):
        self.room1.db.is_indoor = True
        self.assertIs(sleep.is_bedded(self.room1), False)

    def test_true_is_and_false_is_not(self):
        self.room1.db.is_bedded = True
        self.room2.db.is_bedded = False
        self.assertIs(sleep.is_bedded(self.room1), True)
        self.assertIs(sleep.is_bedded(self.room2), False)

    def test_the_string_no_is_bedded(self):
        # What `@set here/is_bedded = no` stores. Bedded, on purpose.
        self.room1.db.is_bedded = "no"
        self.assertIs(sleep.is_bedded(self.room1), True)


class TestBeddingFor(EvenniaTest):
    """What a body lies on: the room, a thing it carries, or nothing (NID3)."""

    character_typeclass = "typeclasses.characters.Character"

    def thing(self, location, answer=True):
        """A thing that says whether it is bedding, as the bedroll does."""
        thing = create_object("typeclasses.objects.Object", key="roll", location=location)
        thing.is_bedding = lambda: answer
        return thing

    def test_the_bare_ground_is_none(self):
        create_object("typeclasses.objects.Object", key="stick", location=self.char1)
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_a_bedded_room_answers_with_itself(self):
        self.room1.db.is_bedded = True
        self.assertIs(sleep.bedding_for(self.char1), self.room1)
        self.assertIs(sleep.bedding_for(self.char2), self.room1)

    def test_what_is_carried_answers_with_itself(self):
        roll = self.thing(self.char1)
        self.assertIs(sleep.bedding_for(self.char1), roll)

    def test_it_is_its_carriers_alone(self):
        self.thing(self.char1)
        self.assertIsNone(sleep.bedding_for(self.char2))

    def test_the_pallets_come_before_what_is_carried(self):
        # So a bedroll does not wear in the temple (NI-T8).
        self.thing(self.char1)
        self.room1.db.is_bedded = True
        self.assertIs(sleep.bedding_for(self.char1), self.room1)

    def test_what_lies_in_the_room_is_not(self):
        self.thing(self.room1)
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_a_thing_that_answers_no_is_passed_over(self):
        self.thing(self.char1, answer=False)
        self.assertIsNone(sleep.bedding_for(self.char1))
        roll = self.thing(self.char1)
        self.assertIs(sleep.bedding_for(self.char1), roll)

    def test_a_tent_is_not_carried_or_pitched(self):
        (tent,) = spawn("tent")
        tent.location = self.char1
        self.assertIsNone(sleep.bedding_for(self.char1))
        self.assertTrue(tent.pitch(self.char1))
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_a_lean_to_is_not(self):
        lean_to = create_object("typeclasses.shelter.LeanTo", key="lean-to",
                                location=self.room1)
        self.assertIsNone(sleep.bedding_for(self.char1))
        # Nobody can lift one; asked all the same.
        lean_to.location = self.char1
        self.assertIsNone(sleep.bedding_for(self.char1))

    def test_a_body_that_is_nowhere(self):
        self.char1.location = None
        self.assertIsNone(sleep.bedding_for(self.char1))
        roll = self.thing(self.char1)
        self.assertIs(sleep.bedding_for(self.char1), roll)


class TestBeddedCensus(SimpleTestCase):
    """The flag is named in the reader and the seed only, as the haven's is."""

    def test_only_the_reader_and_the_seed_name_the_flag(self):
        self.assertEqual(
            production_census("is_bedded"),
            {"world/sleep.py", "world/seeding.py", "world/seed_data.py"},
            "NID3: whoever wants to know what a body lies on asks "
            "world.sleep.bedding_for, or says why here.",
        )

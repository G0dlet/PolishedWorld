"""
Rain and snow are asked of a body, and a shelter has places. Shelter, Task
RO-T1 (docs/PolishedWorld_Shelter_Decomposition.md, ROD1, ROD7).

WHY THIS MODULE EXISTS
----------------------
What falls was asked of a room alone, so nothing that stands in one could keep
anybody dry. `typeclasses/shelter.py` answers for one body: `over(body)`. These
tests make a bare shelter by hand; the lean-to is `tests/test_lean_to.py`'s.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The rate under it, typed and not read from the module: two points drier a
  tick in rain and in snow, and the weather's own when nothing falls. The rain's
  rate is not added to it, and a hood does not change it.
- What comes before what: a body under a shelter is dried by what warms the
  room, at the fire's rate; one who found no place is wetted beside it.
- The places: first come, first served, and kept from one tick to the next,
  whoever asks first. The next in line has one as soon as it is free: after a
  walk, a logout, a death and a deletion.
- One body, one place, also where two shelters stand; and the second shelter
  takes whom the first has no room for.
- Who gets none: a statue, a creature, and a body that is nowhere.
- One that no longer stands keeps nobody dry, and one in another room, or
  carried, neither.
- Under a roof nobody is asked for a place.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_shelter
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaTest

from tests.test_client_state import _awake
from tests.test_wet import START, _Wet
from typeclasses import shelter
from typeclasses.characters import Character
from typeclasses.shelter import Shelter
from world import wet

# START is 6. In the open rain makes it 10 and snow 8.
UNDER_COVER = 4


class _Shelter(_Wet):
    """char1 stands in the field in the rain, and has a player."""

    def setUp(self):
        super().setUp()
        self.script.set_weather("raining")

    def shelter(self, places=2, room=None):
        """One with `places`, in the field if no other room is given."""
        thing = create_object(Shelter, key="shelter", location=room or self.field)
        thing.PLACES = places
        return thing

    def player(self, key, room=None):
        """One more character with a player, in the field."""
        char = create_object(Character, key=key, location=room or self.field)
        self._stack.enter_context(_awake(char, mock.Mock()))
        return char

    def hearth(self):
        thing = create_object("typeclasses.objects.Object", key="hearth", location=self.field)
        thing.radiant_warmth = lambda: 3
        return thing


class TestTheRate(_Shelter, EvenniaTest):
    def test_what_falls_does_not_reach_a_body_under_it(self):
        for state, in_the_open in (("raining", 10), ("snowing", 8)):
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), in_the_open)     # receipt
                thing = self.shelter()
                self.assertEqual(self.after(), UNDER_COVER)
                thing.delete()

    def test_in_other_weather_it_changes_nothing(self):
        self.shelter()
        for state, points in (("clear", 2), ("foggy", 4)):
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), points)

    def test_in_other_weather_no_place_is_asked_for(self):
        thing = self.shelter()
        self.script.set_weather("clear")
        self.after()
        self.assertEqual(thing.under(), [])

    def test_a_hood_changes_nothing_under_it(self):
        self.shelter()
        self.wears("hood")
        self.assertEqual(self.after(), UNDER_COVER)

    def test_a_dry_body_stays_dry_and_is_not_written_to(self):
        self.shelter()
        wet.advance(self.char1)
        self.assertFalse(self.has_wet())

    def test_what_warms_the_room_dries_at_its_own_rate(self):
        self.shelter()
        self.hearth()
        self.assertEqual(self.after(points=12), 4)

    def test_one_with_no_place_is_wetted_beside_what_warms(self):
        self.shelter(places=0)
        self.hearth()
        self.assertEqual(self.after(), 10)

    def test_under_a_roof_nothing_is_asked(self):
        thing = self.shelter(room=self.cellar)
        self.char1.location = self.cellar
        self.assertEqual(self.after(), 2)
        self.assertEqual(thing.under(), [])


class TestThePlaces(_Shelter, EvenniaTest):
    def setUp(self):
        super().setUp()
        self.thing = self.shelter(places=2)
        self.second, self.third = self.player("Second"), self.player("Third")

    def who(self, *chars):
        """Which of `chars` have a shelter, asked in that order."""
        return [char.key for char in chars if shelter.over(char)]

    def test_the_third_of_two_is_not_covered(self):
        self.assertEqual(self.who(self.char1, self.second, self.third),
                         [self.char1.key, "Second"])
        self.assertIs(shelter.over(self.second), self.thing)

    def test_a_place_is_kept_whoever_asks_first(self):
        self.who(self.char1, self.second, self.third)
        self.assertEqual(self.who(self.third, self.second, self.char1),
                         ["Second", self.char1.key])

    def test_the_third_is_wetted_and_the_first_is_not(self):
        for char in (self.char1, self.second, self.third):
            char.db.chargen_complete = True
            wet.advance(char)
        self.assertEqual([c.db.wet for c in (self.char1, self.second, self.third)],
                         [None, None, 4])

    def test_a_walk_frees_the_place(self):
        self.who(self.char1, self.second)
        self.char1.location = self.cellar
        self.assertEqual(self.who(self.third), ["Third"])
        self.char1.location = self.field
        self.assertEqual(self.who(self.char1), [])

    def test_a_logout_frees_the_place(self):
        self.who(self.char1, self.second)
        with mock.patch.object(self.second.sessions, "count", return_value=0):
            self.assertTrue(self.second.is_statue)              # receipt
            self.assertEqual(self.who(self.third), ["Third"])
        self.assertEqual(self.who(self.second), [])

    def test_a_deletion_frees_the_place(self):
        self.who(self.char1, self.second)
        self.second.delete()
        self.assertEqual(self.who(self.third), ["Third"])

    def test_a_death_frees_the_place(self):
        self.char1.home = self.cellar
        self.who(self.char1, self.second)
        self.char1.at_character_death()
        self.assertIsNot(self.char1.location, self.field)       # receipt
        self.assertEqual(self.who(self.third), ["Third"])

    def test_who_is_under_it_first_come_first(self):
        self.who(self.second, self.char1, self.third)
        self.assertEqual(self.thing.under(), [self.second, self.char1])

    def test_the_answer_is_a_copy(self):
        self.who(self.char1)
        self.thing.under().clear()
        self.assertEqual(self.thing.under(), [self.char1])

    def test_a_second_shelter_takes_whom_the_first_cannot(self):
        other = self.shelter(places=2)
        self.who(self.char1, self.second)
        self.assertIs(shelter.over(self.third), other)

    def test_one_body_has_one_place(self):
        other = self.shelter(places=2)
        self.who(self.char1, self.second, self.third)
        self.char1.location = self.cellar                       # a place in the first
        self.assertIs(shelter.over(self.third), other)
        self.assertEqual(self.thing.under(), [self.second])


class TestWhoGetsNone(_Shelter, EvenniaTest):
    def test_a_statue(self):
        self.shelter()
        self.char2.location = self.field
        self.assertTrue(self.char2.is_statue)                   # receipt
        self.assertIsNone(shelter.over(self.char2))

    def test_a_creature(self):
        thing = self.shelter()
        rabbit = create_object("typeclasses.creatures.Creature", key="rabbit",
                               location=self.field)
        self.assertIsNone(shelter.over(rabbit))
        self.assertEqual(thing.under(), [])

    def test_a_body_that_is_nowhere(self):
        self.char1.db_location = None
        self.assertIsNone(shelter.over(self.char1))


class TestWhatKeepsNobodyDry(_Shelter, EvenniaTest):
    def test_one_that_no_longer_stands(self):
        thing = self.shelter()
        self.assertIs(shelter.over(self.char1), thing)          # receipt
        with mock.patch.object(Shelter, "stands", False):
            self.assertIsNone(shelter.over(self.char1))
            self.assertEqual(self.after(points=START), 10)

    def test_one_in_another_room(self):
        self.shelter(room=self.cellar)
        self.assertIsNone(shelter.over(self.char1))

    def test_one_that_is_carried(self):
        thing = self.shelter()
        thing.location = self.char1
        self.assertIsNone(shelter.over(self.char1))

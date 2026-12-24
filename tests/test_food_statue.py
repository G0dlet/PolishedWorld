"""
Stone does not rot (Food Decomposition FO-T3; FOD3, Decay DKP6).

What a statue carries reads the sheltered counter at factor 0 (FO-T1), and a
factor counts from the next settle, so the statue's events settle the pack:
`turn_to_stone` on every road into stone, `at_post_puppet` when the player is
back (OQ-FO2, Adam, 2026-12-21: first in each, each in its own `try`). The
death moves the pack into the body without hooks, so it settles the body's
contents after the move (FO-T3 STOPP 0, point 2).

The game's clock is pinned as `tests/test_decay.py` pins it: room1 is a
summer field, so sheltered runs at 2 and exposed in rain at 3.

- TestAPackThroughTheStone -- a food carried through a log-out, a span and a
  log-in has the age it left with, and ages again from the log-in:
  `turn_to_stone` does not settle (FOM11), `at_post_puppet` does not (FOM12).
- TestTheFloorBesideTheStatue -- a food lying by the statue keeps ageing.
- TestAGiftToAStatue -- `give` to a statue (lesson 224): the food's own move
  reads the statue, from the gift on.
- TestABodyAWoundHolds -- a body a wound holds is no statue: its food ages
  until the hold ends and it turns to stone (FOM13: the settle at the
  unpuppet, before the hold is asked, misses the wound's road).
- TestAPlayersCorpse -- food that went into the body at a death reads the
  room's pace (FOM51: the death does not settle).
"""

from unittest import mock

from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.inventory_commands import CmdGive
from tests.test_activity_log import ActivityLogMixin
from tests.test_food_clock import FoodMixin
from typeclasses.corpse import PlayerCorpse
from world import decay, wounds

CHARACTER = "typeclasses.characters.Character"


class StatueMixin(FoodMixin):
    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.script.set_weather("raining")

    def log_out(self):
        self.account.unpuppet_object(self.session)

    def log_in(self):
        self.account.puppet_object(self.session, self.char1)


class TestAPackThroughTheStone(StatueMixin, EvenniaTest):
    def test_the_age_it_left_with_and_ageing_from_the_log_in(self):
        food = self.food()
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 20.0)
        self.log_out()
        self.assertTrue(self.char1.is_statue)    # a receipt: the road was taken
        self.at_hour(30)
        self.assertAlmostEqual(food.age_hours, 20.0)
        self.log_in()
        self.assertFalse(self.char1.is_statue)
        self.assertAlmostEqual(food.age_hours, 20.0)
        self.at_hour(35)
        self.assertAlmostEqual(food.age_hours, 30.0)


class TestTheFloorBesideTheStatue(StatueMixin, EvenniaTest):
    def test_a_food_lying_by_the_statue_ages(self):
        food = self.food(self.field)
        self.log_out()
        self.assertTrue(self.char1.is_statue)
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 30.0)


class TestAGiftToAStatue(StatueMixin, EvenniaCommandTest):
    def test_the_food_does_not_age_from_the_gift_on(self):
        self.char2.location = self.field
        self.assertTrue(self.char2.is_statue)    # char2 has no player
        food = self.food(key="lump")
        self.at_hour(5)
        self.call(CmdGive(), f"lump = {self.char2.key}", caller=self.char1)
        self.assertEqual(food.location, self.char2)
        self.assertAlmostEqual(food.age_hours, 10.0)
        self.at_hour(20)
        self.assertAlmostEqual(food.age_hours, 10.0)


class TestABodyAWoundHolds(StatueMixin, EvenniaTest):
    def test_its_food_ages_until_it_turns_to_stone(self):
        food = self.food()
        self.char1.db.wound_clocks = {"right leg": wounds._now() + 10 ** 6}
        self.log_out()
        self.assertFalse(self.char1.is_statue)   # held: a body, not a statue
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 20.0)
        self.assertTrue(wounds.stop_clock(self.char1, "right leg"))
        self.assertTrue(self.char1.is_statue)    # the hold ended: stone
        self.at_hour(30)
        self.assertAlmostEqual(food.age_hours, 20.0)


class TestAPlayersCorpse(ActivityLogMixin, StatueMixin, EvenniaTest):
    def test_food_that_went_into_the_body_reads_the_rooms_pace(self):
        food = self.food()
        with mock.patch.object(self.char1, "msg"):
            self.char1.at_character_death()
        (body,) = [o for o in self.field.contents if isinstance(o, PlayerCorpse)]
        self.assertEqual(food.location, body)
        self.assertEqual(food.db.decay["counter"], decay.EXPOSED)
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 30.0)

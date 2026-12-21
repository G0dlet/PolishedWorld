"""
`eat` reads the food (Food Decomposition FO-T5; FOD4, Cooking CP14).

When every match is a `Food` of one key, `eat` takes the oldest whose stage
is not off; when the word matches unlike foods it asks, as before. Fresh
eats whole; turning gives half the restore, rounded down, and a line after
the food's own; off is refused and kept. The food is read before the gauge
(OQ-FO4, Adam, 2026-12-21): *You aren't hungry.* comes only for good food.
A piece past its end is ended at the reading, with one line, and `eat` goes
on with the rest. The `consume` line gains `stage`; `delta` stays what the
gauge gained.

The game's clock is pinned (`tests/test_decay.py`'s RecordMixin through
FoodMixin); ages are moved with `decay.age_by`. Venison restores 15.

- TestTheOldestGoodPortion -- three alike of three ages: the turning one,
  then the fresh, then the refusal (FOM17: the freshest chosen; FOM18: off
  food eaten). Two alike of one age: one is eaten, nothing is asked.
- TestAllOff -- none eaten, none deleted (FOM18).
- TestUnlikeFoodsAreAskedAbout -- rabbit and venison under `meat`.
- TestTurning -- 7 of 15, and the two lines in order (FOM19: the half
  rounded up).
- TestTheConsumeLine -- `stage` and `delta` (FOM20: `stage` missing).
- TestTheOrder -- off food is refused to a full eater for what it is;
  good food to a full eater is *You aren't hungry.*
- TestPastItsEnd -- a piece past its end is ended at the reading, with one
  line; alike pieces past their end go with one line, and the good one is
  eaten.
"""

from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import OFF_LINE, TURNING_LINE, CmdEat
from tests.test_activity_log import ActivityLogMixin
from tests.test_food_clock import FoodMixin
from typeclasses.consumables import Food
from world import decay

CHARACTER = "typeclasses.characters.Character"
VENISON = "raw venison"


class EatMixin(ActivityLogMixin, FoodMixin):
    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.char1.traits.hunger.current = 50

    def portion(self, prototype="deer_meat", hours=0):
        food = spawn(prototype)[0]
        food.move_to(self.char1, quiet=True)
        if hours:
            decay.age_by(food, hours)
        return food

    def eat(self, what):
        return self.call(CmdEat(), what, caller=self.char1)

    @property
    def hunger(self):
        return self.char1.traits.hunger.current


class TestTheOldestGoodPortion(EatMixin, EvenniaCommandTest):
    def test_turning_then_fresh_then_the_refusal(self):
        fresh, turning, off = (self.portion(hours=h) for h in (0, 30, 50))
        self.assertEqual(fresh.key, VENISON)     # a receipt: three alike
        self.eat("venison")
        self.assertIsNone(turning.pk)
        self.assertTrue(fresh.pk and off.pk)
        self.eat("venison")
        self.assertIsNone(fresh.pk)
        out = self.eat("venison")
        self.assertIn(OFF_LINE, out)
        self.assertTrue(off.pk)
        self.assertEqual(self.hunger, 50 + 7 + 15)

    def test_two_alike_of_one_age_are_not_asked_about(self):
        first, second = self.portion(), self.portion()
        out = self.eat("venison")
        self.assertNotIn("More than one match", out)
        self.assertEqual(sum(1 for f in (first, second) if f.pk), 1)
        self.assertEqual(self.hunger, 65)


class TestAllOff(EatMixin, EvenniaCommandTest):
    def test_none_is_eaten_or_deleted(self):
        portions = [self.portion(hours=h) for h in (50, 55, 60)]
        out = self.eat("venison")
        self.assertIn(OFF_LINE, out)
        self.assertTrue(all(p.pk for p in portions))
        self.assertEqual(self.hunger, 50)


class TestUnlikeFoodsAreAskedAbout(EatMixin, EvenniaCommandTest):
    def test_rabbit_and_venison_under_meat(self):
        rabbit = self.portion("rabbit_meat")
        venison = self.portion("deer_meat")
        out = self.eat("meat")
        self.assertIn("More than one match", out)
        self.assertTrue(rabbit.pk and venison.pk)
        self.assertEqual(self.hunger, 50)


class TestTurning(EatMixin, EvenniaCommandTest):
    def test_seven_of_fifteen_and_both_lines_in_order(self):
        food = self.portion(hours=30)
        message = food.consume_message.format(key=food.get_display_name(self.char1))
        out = self.eat("venison")
        self.assertEqual(self.hunger, 57)
        self.assertLess(out.index(message[:20]), out.index(TURNING_LINE))

    def test_fresh_gives_the_whole_and_no_turning_line(self):
        self.portion()
        out = self.eat("venison")
        self.assertEqual(self.hunger, 65)
        self.assertNotIn(TURNING_LINE, out)


class TestTheConsumeLine(EatMixin, EvenniaCommandTest):
    def test_stage_and_delta(self):
        for hours, stage, delta in ((0, "fresh", 15), (30, "turning", 7)):
            with self.subTest(stage=stage):
                self.portion(hours=hours)
                self.eat("venison")
                entry = self.activity_records("consume")[-1]
                self.assertEqual((entry["stage"], entry["delta"]), (stage, delta))


class TestTheOrder(EatMixin, EvenniaCommandTest):
    def full(self):
        self.char1.traits.hunger.current = self.char1.traits.hunger.max

    def test_off_food_is_refused_to_a_full_eater_for_what_it_is(self):
        self.full()
        food = self.portion(hours=50)
        out = self.eat("venison")
        self.assertIn(OFF_LINE, out)
        self.assertNotIn("You aren't hungry.", out)
        self.assertTrue(food.pk)

    def test_good_food_to_a_full_eater(self):
        self.full()
        food = self.portion(hours=30)
        out = self.eat("venison")
        self.assertIn("You aren't hungry.", out)
        self.assertTrue(food.pk)


class TestPastItsEnd(EatMixin, EvenniaCommandTest):
    def end_line(self, food):
        return Food.END_LINE.format(name=food.get_display_name(self.char1))

    def test_the_one_piece_is_ended_with_one_line(self):
        food = self.portion(hours=80)
        line = self.end_line(food)
        out = self.eat("venison")
        self.assertIn(line, out)
        self.assertIsNone(food.pk)
        self.assertEqual(self.hunger, 50)

    def test_alike_pieces_past_their_end_go_and_the_good_one_is_eaten(self):
        gone = [self.portion(hours=h) for h in (80, 90)]
        good = self.portion()
        line = self.end_line(gone[0])
        out = self.eat("venison")
        self.assertEqual(out.count(line), 1)
        self.assertTrue(all(not g.pk for g in gone))
        self.assertIsNone(good.pk)
        self.assertEqual(self.hunger, 65)

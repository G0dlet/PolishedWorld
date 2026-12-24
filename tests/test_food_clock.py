"""
Food on the decay clock (Food Decomposition FO-T2; FOD2, FOD4).

Every `Food` carries the clock's record: started at creation, settled in
`at_post_move`, adopted fresh at its first reading when it has none. Its age
is read in three stages by its `shelf_life` -- fresh, turning from 1x, off
from 2x -- and it has ended from 3x (`is_expired`). `look` shows one line for
its stage and never a number. `crumble()` ends it once and logs one
`crumble` line.

The game's clock is pinned as `tests/test_decay.py` pins it (`RecordMixin`:
room1 is a summer field, outdoors; room2 a cellar, indoors and cold), and
every age is moved with `decay.age_by`, the one expression the in-game
protocol uses too (DKD5).

- TestAFoodIsBornOnTheClock -- a food made in a pack, or spawned and moved
  into one, is fresh at the pack's place: a move that does not settle
  (FOM6) leaves the spawn's place, nowhere and exposed.
- TestTheThreeStages -- the stages and the end at their bounds, one hour
  each side: the turning bound at 3x (FOM7), the end at 2x (FOM8).
- TestLookReadsTheStage -- the line of the stage, and no number.
- TestAFoodWithNoRecord -- a food from before the clock is adopted fresh at
  its first reading, once: adoption with hours used (FOM5).
- TestAFoodSetDownInACellar -- the move settles, so the cellar's quarter
  counts from the drop (FOM6).
- TestAFoodInASackThatMoves -- the sack settles what it holds (FO-T7b): the
  sack's own hook gone (FOM55) leaves the food on the clock of the place the
  sack left, at the open's pace in a cellar and at the cellar's in the open.
  A fault there is logged, and the move is not said to have failed.
- TestCrumble -- twice ends it once, with one line naming the stage and the
  room it lay in (FOM9).
- TestAFaultInTheClock -- a fault in `decay.start` is logged; the food is
  made, and read later.
- TestThePrototypes -- the four foods' numbers and lines, transcribed here
  and not imported (FOM10: berries with the meat's shelf life).
"""

from unittest import mock

from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaTest

from tests.test_decay import RecordMixin
from typeclasses.consumables import Food
from world import decay

FOOD = "typeclasses.consumables.Food"
SACK = "typeclasses.containers.Container"

# Transcribed from Food Decomposition §3 and FO-T2's STOPP 0 (Adam,
# 2026-12-21), not imported: a changed number must fail here.
MEAT_LINES = (
    "The flesh is firm.",
    "It has begun to turn; the smell is sweetish.",
    "It has gone off and stinks.",
)
BERRY_LINES = (
    "They are plump and firm.",
    "They are soft and bruised.",
    "They have gone to mould.",
)
DEFAULT_LINES = (
    "It looks fresh.",
    "It has begun to turn.",
    "It has gone off.",
)
PROTOTYPES = {
    "berries": (48, BERRY_LINES),
    "rabbit_meat": (24, MEAT_LINES),
    "wolf_meat": (24, MEAT_LINES),
    "deer_meat": (24, MEAT_LINES),
}


class FoodMixin(RecordMixin):
    """char1 has a player and stands in the field."""

    def setUp(self):
        super().setUp()
        self.char1.location = self.field

    def food(self, location=None, key="lump"):
        return create_object(FOOD, key=key, location=location or self.char1)

    def spawned(self, prototype_key):
        return spawn(prototype_key)[0]


class TestAFoodIsBornOnTheClock(FoodMixin, EvenniaTest):
    def test_a_food_made_in_a_pack_is_fresh_at_the_packs_place(self):
        self.script.set_weather("raining")
        food = self.food()
        self.assertEqual(food.stage, Food.FRESH)
        self.assertAlmostEqual(food.age_hours, 0.0)
        self.assertEqual(food.db.decay["counter"], decay.SHELTERED)
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 20.0)

    def test_a_spawned_food_moved_into_a_pack_reads_the_pack(self):
        meat = self.spawned("rabbit_meat")
        self.assertIsNone(meat.location)
        self.assertEqual(meat.db.decay["counter"], decay.EXPOSED)
        meat.move_to(self.char1, quiet=True)
        self.assertEqual(meat.db.decay["counter"], decay.SHELTERED)
        self.assertEqual(meat.db.decay["factor"], 1.0)
        self.assertEqual(meat.stage, Food.FRESH)


class TestTheThreeStages(FoodMixin, EvenniaTest):
    def test_each_bound_one_hour_each_side(self):
        food = self.food()
        self.assertEqual(food.shelf_life, 24)
        steps = (
            (23, Food.FRESH, False),
            (2, Food.TURNING, False),    # 25
            (22, Food.TURNING, False),   # 47
            (2, Food.OFF, False),        # 49
            (22, Food.OFF, False),       # 71
            (2, Food.OFF, True),         # 73
        )
        for hours, stage, expired in steps:
            decay.age_by(food, hours)
            with self.subTest(age=food.age_hours):
                self.assertEqual(food.stage, stage)
                self.assertIs(food.is_expired, expired)


class TestLookReadsTheStage(FoodMixin, EvenniaTest):
    def last_line(self, food):
        return food.return_appearance(self.char1).rstrip().splitlines()[-1]

    def test_the_line_follows_the_stage_and_holds_no_number(self):
        meat = self.spawned("rabbit_meat")
        meat.move_to(self.char1, quiet=True)
        seen = [self.last_line(meat)]
        decay.age_by(meat, 25)
        seen.append(self.last_line(meat))
        decay.age_by(meat, 24)
        seen.append(self.last_line(meat))
        self.assertEqual(tuple(seen), MEAT_LINES)
        for line in seen:
            self.assertFalse(any(ch.isdigit() for ch in line), line)

    def test_a_food_with_no_lines_of_its_own_reads_the_default(self):
        food = self.food()
        self.assertEqual(self.last_line(food), DEFAULT_LINES[0])


class TestAFoodWithNoRecord(FoodMixin, EvenniaTest):
    def test_it_is_adopted_fresh_at_its_first_reading_and_only_once(self):
        food = self.food(self.field)
        food.attributes.remove(decay.RECORD_ATTR)
        self.at_hour(10)
        self.assertEqual(food.stage, Food.FRESH)
        self.assertAlmostEqual(food.age_hours, 0.0)
        self.assertTrue(food.attributes.has(decay.RECORD_ATTR))
        self.at_hour(15)
        self.assertAlmostEqual(food.age_hours, 10.0)


class TestAFoodSetDownInACellar(FoodMixin, EvenniaTest):
    def test_the_drop_settles_and_the_cellar_counts_from_there(self):
        self.char1.location = self.cellar
        food = self.food()
        self.at_hour(4)
        self.assertAlmostEqual(food.age_hours, 8.0)
        food.move_to(self.cellar, quiet=True)
        self.assertEqual(food.db.decay["factor"], decay.COLD_STORAGE_FACTOR)
        self.at_hour(44)
        self.assertAlmostEqual(food.age_hours, 28.0)


class TestAFoodInASackThatMoves(FoodMixin, EvenniaTest):
    """In summer rain: 3 an hour in the open, 2 in a pack, a half in a cellar."""

    def setUp(self):
        super().setUp()
        self.script.set_weather("raining")

    def sack_with_food(self, location):
        sack = create_object(SACK, key="sack", location=location)
        return sack, self.food(sack)

    def test_a_sack_taken_up_from_the_field(self):
        sack, food = self.sack_with_food(self.field)
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 30.0)
        self.assertTrue(sack.move_to(self.char1, quiet=True))
        self.assertAlmostEqual(food.age_hours, 30.0)
        self.at_hour(20)
        self.assertAlmostEqual(food.age_hours, 50.0)

    def test_a_sack_set_down_in_a_cellar(self):
        sack, food = self.sack_with_food(self.field)
        self.at_hour(10)
        sack.move_to(self.cellar, quiet=True)
        self.at_hour(20)
        self.assertAlmostEqual(food.age_hours, 35.0)

    def test_a_sack_carried_out_of_a_cellar_leaves_the_cold_behind(self):
        sack, food = self.sack_with_food(self.cellar)
        self.at_hour(10)
        self.assertAlmostEqual(food.age_hours, 5.0)
        sack.move_to(self.field, quiet=True)
        self.at_hour(20)
        self.assertAlmostEqual(food.age_hours, 35.0)

    def test_a_fault_is_logged_and_the_move_stands(self):
        sack, food = self.sack_with_food(self.field)
        with mock.patch.object(decay, "settle_carried", side_effect=RuntimeError("clock")), \
                mock.patch("typeclasses.containers.logger.log_trace") as trace:
            self.assertTrue(sack.move_to(self.char1, quiet=True))
        self.assertTrue(trace.called)
        self.assertEqual(sack.location, self.char1)


class TestCrumble(FoodMixin, EvenniaTest):
    def test_twice_ends_it_once_with_one_line(self):
        food = self.food()
        decay.age_by(food, 73)
        with mock.patch("world.activity_log.record") as record:
            self.assertTrue(food.crumble())
            self.assertFalse(food.crumble())
        record.assert_called_once()
        args, kwargs = record.call_args
        self.assertEqual(args[0], "crumble")
        self.assertEqual(kwargs, {"stage": "off", "in_room": self.field.dbref})
        self.assertFalse(food.pk)

    def test_a_food_in_no_room_names_none(self):
        food = self.food()
        food.location = None
        with mock.patch("world.activity_log.record") as record:
            food.crumble()
        self.assertIsNone(record.call_args.kwargs["in_room"])


class TestAFaultInTheClock(FoodMixin, EvenniaTest):
    def test_the_food_is_made_and_read_later(self):
        with mock.patch.object(decay, "start", side_effect=RuntimeError("clock")), \
                mock.patch("typeclasses.consumables.logger.log_trace") as trace:
            food = self.food()
        self.assertTrue(food.pk)
        self.assertTrue(trace.called)
        self.assertFalse(food.attributes.has(decay.RECORD_ATTR))
        self.assertEqual(food.stage, Food.FRESH)
        self.assertTrue(food.attributes.has(decay.RECORD_ATTR))


class TestThePrototypes(FoodMixin, EvenniaTest):
    def test_the_four_foods_numbers_and_lines(self):
        for key, (shelf_life, lines) in PROTOTYPES.items():
            with self.subTest(prototype=key):
                food = self.spawned(key)
                self.assertIsInstance(food, Food)
                self.assertEqual(food.shelf_life, shelf_life)
                self.assertEqual(tuple(food.stage_lines), lines)

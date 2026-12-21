"""
One sweep for whatever has ended; the pack read at `inventory` (Food
Decomposition FO-T6; FOD4, Cooking E7, Decay DKP13, DKP14).

`Room.sweep_expired` ends whatever in the room has `is_expired` and
`crumble()` -- corpses and food -- and returns how many things it ended
(OQ-FO5, Adam, 2026-12-21). A corpse keeps its own line; the food a sweep
ends gets one grey line for the room, however much there was. A food carried
when it ends is told to its bearer alone (`crumble(tell=True)`); the readers
that end several at once -- `inventory`, `eat` -- end them quietly and say
one line. `inventory` reads the pack before the list, containers in it
too: what has ended goes, and what has turned or gone off since its bearer
was last told is told once (`stage_told`). A look at a food past its end
ends it (FOD4; FO-T6 STOPP 0, point 3), as a look ends a player's body.

The game's clock is pinned (`tests/test_decay.py`'s RecordMixin through
FoodMixin); the field is room1, the cellar room2. A food is 24 hours fresh,
so it has ended at 72.

- TestTheSweep -- ten foods, one line (FOM21: corpses alone; FOM22: a line
  for each food); a corpse and a food both go, and the corpse's line is its
  own; nothing is ended in a pack or in a chest on the floor (OQ-FO6,
  pinned: a food in a container ends at its own next reading).
- TestWhoSweeps -- a player's arrival sweeps; a creature's does not (FOM25).
- TestTheBearer -- a carried food that ends is told to its bearer, never to
  the room (FOM23).
- TestInventory -- what has ended goes, with one line, containers too;
  a turning is told once and not twice (FOM24); an off food is told.
- TestLook -- a look at a food past its end ends it, with the line.
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.inventory_commands import CmdInventory
from tests.test_activity_log import ActivityLogMixin
from tests.test_food_clock import FoodMixin
from typeclasses.consumables import Food
from world import decay

CHARACTER = "typeclasses.characters.Character"
CONTAINER = "typeclasses.containers.Container"
CORPSE = "typeclasses.corpse.Corpse"
CREATURE = "typeclasses.creatures.Creature"
ROOM_LINE = "What food lay here has rotted away."


class SweepMixin(ActivityLogMixin, FoodMixin):
    character_typeclass = CHARACTER

    def ended(self, location, key="lump"):
        food = self.food(location, key=key)
        decay.age_by(food, 80)
        self.assertTrue(food.is_expired)      # a receipt
        return food

    def lines_to(self, room):
        return mock.patch.object(room, "msg_contents")


class TestTheSweep(SweepMixin, EvenniaTest):
    def test_ten_foods_one_line(self):
        foods = [self.ended(self.field, key="berries") for _ in range(10)]
        with self.lines_to(self.field) as said:
            self.assertEqual(self.field.sweep_expired(), 10)
        self.assertTrue(all(not f.pk for f in foods))
        texts = [str(call.args[0]) for call in said.call_args_list]
        self.assertEqual(sum(ROOM_LINE in t for t in texts), 1)
        self.assertEqual(len(texts), 1)

    def test_a_corpse_and_a_food_both_go_and_the_corpse_has_its_line(self):
        corpse = create_object(CORPSE, key="carcass", location=self.field)
        decay.age_by(corpse, 1000)
        food = self.ended(self.field)
        with self.lines_to(self.field) as said:
            self.assertEqual(self.field.sweep_expired(), 2)
        self.assertFalse(corpse.pk or food.pk)
        texts = [str(call.args[0]) for call in said.call_args_list]
        self.assertEqual(len(texts), 2)
        self.assertTrue(any("crumbles to dust" in t for t in texts))
        self.assertTrue(any(ROOM_LINE in t for t in texts))

    def test_nothing_in_a_pack_and_no_line(self):
        food = self.ended(self.char1)
        with self.lines_to(self.field) as said:
            self.assertEqual(self.field.sweep_expired(), 0)
        self.assertTrue(food.pk)
        said.assert_not_called()

    def test_a_food_in_a_chest_on_the_floor_is_not_swept(self):
        chest = create_object(CONTAINER, key="chest", location=self.field)
        food = self.ended(chest)
        self.assertEqual(self.field.sweep_expired(), 0)
        self.assertTrue(food.pk)


class TestWhoSweeps(SweepMixin, EvenniaTest):
    def test_a_players_arrival_sweeps(self):
        self.char1.location = self.cellar
        food = self.ended(self.field)
        self.char1.move_to(self.field, quiet=True)
        self.assertFalse(food.pk)

    def test_a_creatures_arrival_does_not(self):
        creature = create_object(CREATURE, key="wolf", location=self.cellar)
        food = self.ended(self.field)
        creature.move_to(self.field, quiet=True)
        self.assertTrue(food.pk)


class TestTheBearer(SweepMixin, EvenniaTest):
    def test_the_bearer_is_told_and_the_room_is_not(self):
        food = self.ended(self.char1)
        line = Food.END_LINE.format(name=food.get_display_name(self.char1))
        with mock.patch.object(self.char1, "msg") as told, \
                self.lines_to(self.field) as said:
            self.assertTrue(food.crumble())
        told.assert_called_once_with(line)
        said.assert_not_called()


class TestInventory(SweepMixin, EvenniaCommandTest):
    def inventory(self):
        return self.call(CmdInventory(), "", caller=self.char1)

    def test_what_has_ended_goes_with_one_line_containers_too(self):
        pouch = create_object(CONTAINER, key="pouch", location=self.char1)
        foods = [self.ended(self.char1, key="berries"), self.ended(self.char1, key="berries"),
                 self.ended(pouch, key="berries")]
        out = self.inventory()
        self.assertEqual(out.count("There is nothing left of"), 1)
        self.assertTrue(all(not f.pk for f in foods))
        self.assertLess(out.index("There is nothing left of"), out.index("You are carrying"))

    def test_a_turning_is_told_once_and_not_twice(self):
        food = self.food(key="lump")
        decay.age_by(food, 30)
        self.assertIn("Something in your pack has begun to turn: lump.", self.inventory())
        self.assertNotIn("begun to turn", self.inventory())

    def test_an_off_food_is_told(self):
        food = self.food(key="lump")
        decay.age_by(food, 50)
        self.assertIn("Something in your pack has gone off: lump.", self.inventory())

    def test_a_fresh_pack_says_nothing_of_its_food(self):
        self.food(key="lump")
        out = self.inventory()
        self.assertNotIn("Something in your pack", out)
        self.assertNotIn("There is nothing left", out)


class TestLook(SweepMixin, EvenniaTest):
    def test_a_look_at_a_food_past_its_end_ends_it(self):
        food = self.ended(self.char1)
        line = Food.END_LINE.format(name=food.get_display_name(self.char1))
        self.assertEqual(food.return_appearance(self.char1), line)
        self.assertFalse(food.pk)

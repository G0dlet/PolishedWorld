"""
The rotting log and its worms: where an angler finds bait (Fishing
Decomposition, Task FI-T12; FID8).

A log is a plain `ResourceNode` that `forage` works with bare hands. It gives
four worms at a time (`yield_count`), and says what is left in words of its
own (`stock_lines`). A worm is a plain object, not food, with no clock; the
tag `("worms", "bait")` is how `fish` finds it at FI-T14 and FI-T15. Where the
maps hold a log is `tests/test_atlas_maps.py`'s (FI-T13).

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestForage -- no tool is asked for (FIM31); four worms come at a time
  (FIM63), or what is left; a spawn that fails gives all of them back
  (FIM67); a node that states no count gives one, named with its article.
* TestTheStock -- twelve, and one back each half game hour.
* TestTheWords -- each stock has its line and no number (FIM68), and a node
  without `stock_lines` keeps the base's.
* TestTheWorms -- no food (FIM32), no clock, no material; the bait tag names
  the prototype (FIM66), which is the key `world/fish_data.py` uses.
* TestTheName -- worms are counted by their plural (FIM64), and a log is not
  *log*, which is a length of wood in the pack (FIM65).

The game's clock is pinned. Expected numbers and words are typed by hand,
never imported. No `subTest`: a loop gathers its faults in a list (see
tests/test_fishing_draw.py).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_rotting_log
"""

from unittest import mock

from evennia.commands.default.general import CmdLook
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdEat
from commands.foraging_commands import CmdForage
from commands.inventory_commands import CmdDrop, CmdGet, CmdInventory
from tests.test_activity_log import ActivityLogMixin
from typeclasses.consumables import Food
from typeclasses.objects import Object
from typeclasses.resources import ResourceNode
from world.fish_data import SPECIES

CLOCK = "typeclasses.resources.get_absolute_gametime"
START = 1_000_000
HALF_HOUR = 1800

MANY = "Under the loose bark the wood is thick with worms."
SOME = "Here and there a worm shifts under the bark."
FEW = "A worm or two draws back into the wood."
NONE = "The bark has been turned over already. No worms show for now."
WORDS = {0: NONE, 1: FEW, 4: FEW, 5: SOME, 8: SOME, 9: MANY, 12: MANY}

SPAWN_FAILED = "You reach out, but something goes wrong"


class LogBase(EvenniaCommandTest):
    """char1 in a wood, at a log, with the clock at START."""

    character_typeclass = "typeclasses.characters.Character"
    room_typeclass = "typeclasses.rooms.Room"

    def setUp(self):
        super().setUp()
        patcher = mock.patch(CLOCK, return_value=START)
        self.clock = patcher.start()
        self.addCleanup(patcher.stop)
        self.log = self.lay("rotting_log", self.room1)

    def lay(self, prototype, where):
        obj = spawn(prototype)[0]
        obj.move_to(where, quiet=True, move_hooks=False)
        return obj

    def pass_time(self, seconds):
        self.clock.return_value += seconds

    def say(self, command, args="", caller=None):
        return self.call(command, args, caller=caller or self.char1)

    def forage(self, args="", caller=None):
        (caller or self.char1).cooldowns.clear()
        return self.say(CmdForage(), args, caller)

    def worms(self, holder=None):
        return [o for o in (holder or self.char1).contents if o.key == "worm"]


class TestForage(ActivityLogMixin, LogBase):
    def test_bare_hands_take_four(self):
        self.assertEqual(self.char1.contents, [])   # receipt: no tool carried
        out = self.forage()
        self.assertIn("You forage four worms from the rotting log", out)
        self.assertEqual(len(self.worms()), 4)
        self.assertEqual(self.log.get_available(), 8)
        self.assertFalse(self.char1.cooldowns.ready("forage"))

    def test_the_last_ones_are_what_is_left(self):
        self.log.available = 3
        self.assertIn("You forage three worms from", self.forage())
        self.assertEqual((len(self.worms()), self.log.get_available()), (3, 0))

    def test_a_single_one_is_a_worm(self):
        self.log.available = 1
        self.assertIn("You forage a worm", self.forage())
        self.assertEqual(len(self.worms()), 1)

    def test_an_empty_log_gives_none(self):
        self.log.available = 0
        self.assertIn("has nothing left to pick right now", self.forage())
        self.assertEqual(self.worms(), [])

    def test_two_share_what_is_left(self):
        self.log.available = 6
        self.forage()
        self.forage(caller=self.char2)
        self.assertEqual((len(self.worms()), len(self.worms(self.char2))), (4, 2))
        self.assertEqual(self.log.get_available(), 0)

    def test_a_failed_spawn_gives_all_four_back(self):
        with mock.patch(
            "commands.foraging_commands.spawn", side_effect=RuntimeError("test")
        ), mock.patch("commands.foraging_commands.logger.log_trace"):
            self.assertIn(SPAWN_FAILED, self.forage())
        self.assertEqual(self.log.get_available(), 12)
        self.assertEqual(self.worms(), [])
        self.assertTrue(self.char1.cooldowns.ready("forage"))

    def test_the_log_line_has_each_worm(self):
        self.forage()
        (entry,) = self.activity_records()
        self.assertEqual(
            {key: entry[key] for key in ("kind", "command", "node", "prototype", "yields", "success")},
            {"kind": "gather", "command": "forage", "node": "rotting log",
             "prototype": "worms", "yields": ["worm"] * 4, "success": True},
        )

    def test_a_node_with_no_count_gives_one_with_its_article(self):
        bush = self.lay("berry_bush", self.room1)
        out = self.forage("bush")
        self.assertIn("You forage a handful of berries from the berry bush.", out)
        self.assertEqual(bush.get_available(), 4)
        self.assertEqual([o.key for o in self.char1.contents], ["handful of berries"])


class TestTheStock(LogBase):
    def test_it_is_a_node_with_twelve(self):
        self.assertIs(type(self.log), ResourceNode)
        self.assertEqual((self.log.max_yield, self.log.get_available()), (12, 12))
        self.assertIsNone(self.log.required_tool)
        self.assertFalse(self.log.access(self.char1, "get"))

    def test_one_comes_back_each_half_hour(self):
        self.log.harvest(12)
        seen = []
        for seconds in (0, HALF_HOUR - 1, 1, 3 * HALF_HOUR, 8 * HALF_HOUR, 99 * HALF_HOUR):
            self.pass_time(seconds)
            seen.append(self.log.get_available())
        self.assertEqual(seen, [0, 0, 1, 4, 12, 12])


class TestTheWords(LogBase):
    def test_each_stock_has_its_line(self):
        faults = []
        for stock, line in WORDS.items():
            self.log.available = stock
            shown = self.log.get_display_desc(self.char1)
            if shown.split("\n")[-1] != line or any(c.isdigit() for c in shown):
                faults.append((stock, shown))
        self.assertEqual(faults, [])

    def test_a_look_has_the_description_and_the_line(self):
        out = self.say(CmdLook(), "rotting log")
        self.assertIn("A fallen trunk, long dead and gone soft.", out)
        self.assertIn(MANY, out)

    def test_a_node_without_lines_keeps_the_bases(self):
        bush = self.lay("berry_bush", self.room1)
        seen = []
        for stock in (0, 1, 3, 5):
            bush.available = stock
            seen.append(bush.get_display_desc(self.char1).split("\n")[-1])
        self.assertEqual(seen, [
            "It has been picked clean; no berries remain for now.",
            "Only a few berries are left to gather.",
            "There are some berries here to gather.",
            "It is heavy with berries, ripe for the gathering.",
        ])


class TestTheWorms(LogBase):
    def test_they_are_not_food(self):
        worm = self.lay("worms", self.char1)
        self.assertNotIsInstance(worm, Food)
        self.assertIs(type(worm), Object)
        self.char1.traits.hunger.current = 10
        self.assertIn("You can't eat worm", self.say(CmdEat(), "worm"))
        self.assertIsNotNone(worm.pk)
        self.assertEqual(self.char1.traits.hunger.current, 10)

    def test_they_have_no_clock_and_no_weight(self):
        worm = self.lay("worms", self.char1)
        held = {attr.key for attr in worm.attributes.all()}
        self.assertEqual(held & {"shelf_life", "stage_lines", "restore_amount"}, set())
        self.assertEqual(worm.db.enc, 0)

    def test_the_bait_tag_names_the_prototype(self):
        worm = self.lay("worms", self.char1)
        self.assertEqual(worm.tags.get(category="bait"), "worms")
        self.assertTrue(worm.tags.has("worms", category="from_prototype"))
        self.assertIsNone(worm.tags.get(category="crafting_material"))

    def test_every_bait_a_fish_takes_can_be_had(self):
        baits = {key for row in SPECIES.values() for key in row["bait"]}
        self.assertEqual(baits, {"worms"})
        faults = [key for key in baits
                  if self.lay(key, self.char1).tags.get(category="bait") != key]
        self.assertEqual(faults, [])


class TestTheName(LogBase):
    def test_worms_are_counted(self):
        self.forage()
        self.assertIn("four worms", self.say(CmdInventory()))
        self.assertIn("You drop three worms.", self.say(CmdDrop(), "3 worms"))
        self.assertIn("You pick up two worms.", self.say(CmdGet(), "2 worms"))
        self.assertIn("You drop a worm.", self.say(CmdDrop(), "worm"))
        self.assertEqual(len(self.worms()), 2)

    def test_log_is_the_wood_in_the_pack(self):
        self.lay("wood", self.char1)
        out = self.say(CmdLook(), "log")
        self.assertIn("A length of green timber", out)
        self.assertNotIn("More than one match", out)

    def test_get_log_takes_the_wood_beside_it(self):
        wood = self.lay("wood", self.room1)
        self.assertIn("You pick up a length of wood.", self.say(CmdGet(), "log"))
        self.assertIs(wood.location, self.char1)

    def test_forage_log_finds_it_among_the_forests_nodes(self):
        for key in ("tree", "stick_deadfall", "berry_bush", "flint_scatter"):
            self.lay(key, self.room1)
        self.lay("wood", self.char1)
        self.assertIn("Forage what?", self.forage())
        self.assertIn("You forage four worms", self.forage("log"))

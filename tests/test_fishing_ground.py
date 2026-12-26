"""
A fishing ground: a node whose stock is read off the water (Fishing
Decomposition, Task FI-T10; FID6, Fishing Design FD2).

`FishingGround` is a `ResourceNode` with one thing of its own, the words for
its stock. The prototype `fishing_ground` has no `yield_prototype`, so
`forage` passes it by; `strike` takes from it at FI-T15. Where the maps hold
one is `tests/test_atlas_maps.py`'s (FI-T13).

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestTheWords -- each stock from none to six has its line, in words for
  water and with no number (FIM27, FIM56); a look carries the line and the
  room's list does not.
* TestForage -- alone, a ground is nothing to forage; beside a berry bush,
  the bush is what a bare `forage` finds (FIM28).
* TestTheStock -- `harvest` takes one, two who reach for the last fish get
  one between them, and it regrows as any node does, one each two game hours.
* TestTheName -- Evennia's search matches the start of any word in a name.
  The player's name for the ground is therefore not *fishing ground*: `eat
  fish` with only a dried or a roast one in the pack would answer with a list
  (FIM57). And no word of it names the sea, or `drink water` would find it.

The game's clock is pinned. Expected numbers and words are typed by hand,
never imported. No `subTest`: a loop gathers its faults in a list (see
tests/test_fishing_draw.py).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fishing_ground
"""

from unittest import mock

from evennia.commands.default.general import CmdLook
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdDrink, CmdEat
from commands.foraging_commands import CmdForage, CmdRefill
from typeclasses.resources import FishingGround, ResourceNode
from world import room_text

CLOCK = "typeclasses.resources.get_absolute_gametime"
START = 1_000_000
HOUR = 3600

RISING = "Fish are rising: a small splash, and then another further along."
QUIET = "It is quiet. Once in a while something breaks the surface."
STILL = "Nothing is stirring for now. The water heaves and settles."
WORDS = {0: STILL, 1: QUIET, 2: QUIET, 3: QUIET, 4: RISING, 5: RISING, 6: RISING}

SALT = "The sea is salt; it would only make the thirst worse."


class GroundBase(EvenniaCommandTest):
    """char1 on the shore, at a ground, with the clock at START."""

    character_typeclass = "typeclasses.characters.Character"
    room_typeclass = "typeclasses.rooms.Room"

    def setUp(self):
        super().setUp()
        patcher = mock.patch(CLOCK, return_value=START)
        self.clock = patcher.start()
        self.addCleanup(patcher.stop)
        self.room1.db.coast = True
        self.ground = self.lay("fishing_ground", self.room1)

    def lay(self, prototype, where):
        obj = spawn(prototype)[0]
        obj.move_to(where, quiet=True, move_hooks=False)
        return obj

    def pass_time(self, seconds):
        self.clock.return_value += seconds

    def say(self, command, args=""):
        return self.call(command, args, caller=self.char1)


class TestTheWords(GroundBase):
    def test_each_stock_has_its_line(self):
        faults = []
        for stock, line in WORDS.items():
            self.ground.available = stock
            shown = self.ground.get_display_desc(self.char1).split("\n")[-1]
            if shown != line:
                faults.append((stock, shown))
        self.assertEqual(faults, [])

    def test_no_number_is_shown(self):
        faults = []
        for stock in WORDS:
            self.ground.available = stock
            shown = self.ground.get_display_desc(self.char1)
            if any(char.isdigit() for char in shown):
                faults.append(shown)
        self.assertEqual(faults, [])

    def test_a_look_has_the_description_and_the_line(self):
        out = self.say(CmdLook(), "feeding ground")
        self.assertIn("The bottom falls away steeply here", out)
        self.assertIn(RISING, out)

    def test_the_rooms_list_has_the_name_alone(self):
        things = room_text.room_lists(self.room1, self.char1)["things"]
        self.assertIn("a feeding ground", things)

    def test_the_words_follow_the_time(self):
        self.ground.available = 0
        self.assertIn(STILL, self.say(CmdLook(), "feeding ground"))
        self.pass_time(2 * HOUR)
        self.assertIn(QUIET, self.say(CmdLook(), "feeding ground"))
        self.pass_time(6 * HOUR)
        self.assertIn(RISING, self.say(CmdLook(), "feeding ground"))


class TestForage(GroundBase):
    def test_a_ground_is_nothing_to_forage(self):
        for args in ("", "feeding ground"):
            self.assertIn("There is nothing here to forage.", self.say(CmdForage(), args))
        self.assertEqual(self.ground.get_available(), 6)
        self.assertTrue(self.char1.cooldowns.ready("forage"))

    def test_beside_a_bush_the_bush_is_foraged(self):
        self.lay("berry_bush", self.room1)
        self.assertIn("You forage", self.say(CmdForage()))
        self.assertEqual(self.ground.get_available(), 6)


class TestTheStock(GroundBase):
    def test_it_is_a_ground_and_a_node_with_six(self):
        self.assertIs(type(self.ground), FishingGround)
        self.assertIsInstance(self.ground, ResourceNode)
        self.assertEqual(self.ground.max_yield, 6)
        self.assertEqual(self.ground.get_available(), 6)
        self.assertFalse(self.ground.access(self.char1, "get"))

    def test_harvest_takes_one(self):
        self.assertEqual(self.ground.harvest(), 1)
        self.assertEqual(self.ground.get_available(), 5)

    def test_the_last_fish_is_taken_once(self):
        self.ground.available = 1
        self.assertEqual([self.ground.harvest(), self.ground.harvest()], [1, 0])

    def test_one_comes_back_each_two_hours(self):
        for _ in range(6):
            self.ground.harvest()
        seen = []
        for seconds in (0, 2 * HOUR - 1, 1, 2 * HOUR, 8 * HOUR, 40 * HOUR):
            self.pass_time(seconds)
            seen.append(self.ground.get_available())
        self.assertEqual(seen, [0, 0, 1, 2, 6, 6])

    def test_a_harvest_keeps_the_hour_already_waited(self):
        for _ in range(6):
            self.ground.harvest()
        self.pass_time(3 * HOUR)
        self.assertEqual(self.ground.harvest(), 1)
        self.pass_time(HOUR)
        self.assertEqual(self.ground.get_available(), 1)


class TestTheName(GroundBase):
    def test_eat_fish_finds_the_fish(self):
        for prototype, name in (("dried_fish", "dried fish"), ("roast_fish", "roast fish")):
            self.char1.traits.hunger.current = 10
            fish = self.lay(prototype, self.char1)
            self.assertIn(f"You eat {name}.", self.say(CmdEat(), "fish"))
            self.assertIsNone(fish.pk)

    def test_look_fish_finds_the_fish(self):
        self.lay("dried_fish", self.char1)
        out = self.say(CmdLook(), "fish")
        self.assertIn("dried stiff as bark", out)
        self.assertNotIn("More than one match", out)

    def test_ground_finds_the_ground(self):
        self.assertIn(RISING, self.say(CmdLook(), "ground"))

    def test_the_sea_is_still_salt(self):
        faults = []
        for word in ("", "sea", "water", "seawater", "ocean", "brine"):
            out = self.say(CmdDrink(), word)
            if SALT not in out:
                faults.append((word, out))
        self.assertEqual(faults, [])
        self.assertIn(SALT, self.say(CmdRefill()))

"""
Unit tests for `commands.grid_commands` and its place in the character's
cmdset (World Grid Foundation Decomposition, Task XG-T2; XGD3).

Nothing here loads a map: a coordinate needs a grid, and the first grid is
spawned at XG-T4, where `teleport (X,Y,Z)` and `map` are tried in the game.
These tests hold which class answers to each name, who may use them, and
that the rooms which are not on the grid are reached as before.

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheCharacterSet -- the character's cmdset answers `teleport`, `open`
  and `map` with the contrib's classes, and nothing answers `goto` or
  `path`. A test per command, since the order in `CharacterCmdSet` decides
  only the two that have a default of the same key: the grid set added
  before `super()` gives `teleport` and `open` back to the defaults, while
  `map` has no default to lose to (XGM7). `goto` comes in with the
  contrib's whole set (XGM6) or added alone (XGM8).
- TestWhoMayUseThem -- a player is refused all three and a builder may use
  all three. Read through `Command.access`, since `.call()` runs no lock.
- TestPlainRooms -- the commands the set holds, used with a name or a
  #dbref and no coordinate, between two rooms that are not on the grid:
  the defaults' behaviour stands in the rooms the alpha has.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_commands
"""
from evennia.contrib.grid.xyzgrid.commands import (
    CmdMap,
    CmdXYZOpen,
    CmdXYZTeleport,
)
from evennia.utils import create
from evennia.utils.test_resources import EvenniaCommandTest

from commands.default_cmdsets import CharacterCmdSet


def answers(cmdset):
    """Each name the cmdset answers to, with any leading `@` taken off."""
    names = {}
    for cmd in cmdset.commands:
        for name in [cmd.key, *cmd.aliases]:
            names[name.lstrip("@")] = cmd
    return names


def command(name):
    """The command the character's cmdset gives for `name`."""
    return answers(CharacterCmdSet())[name]


class TestTheCharacterSet(EvenniaCommandTest):
    def test_teleport_is_the_contribs(self):
        self.assertIs(type(command("teleport")), CmdXYZTeleport)

    def test_open_is_the_contribs(self):
        self.assertIs(type(command("open")), CmdXYZOpen)

    def test_map_is_the_contribs(self):
        self.assertIs(type(command("map")), CmdMap)

    def test_nobody_has_goto_or_path(self):
        names = answers(CharacterCmdSet())
        self.assertIn("look", names)   # receipt: the cmdset was built
        self.assertNotIn("goto", names)
        self.assertNotIn("path", names)


class TestWhoMayUseThem(EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        # No account: the lock reads the object's own permissions.
        self.builder = create.create_object(
            "typeclasses.characters.Character", key="Mason",
            location=self.room1, home=self.room1,
        )
        self.builder.permissions.add("Builder")

    def tearDown(self):
        self.builder.delete()
        super().tearDown()

    def test_a_player_is_refused_all_three(self):
        # char2 is puppeted by account2, which holds Evennia's default
        # `Player` and nothing more.
        for name in ("teleport", "open", "map"):
            self.assertFalse(command(name).access(self.char2, "cmd"), name)

    def test_a_builder_may_use_all_three(self):
        for name in ("teleport", "open", "map"):
            self.assertTrue(command(name).access(self.builder, "cmd"), name)


class TestPlainRooms(EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.meadow = create.create_object("typeclasses.rooms.Room", key="Meadow")
        self.brook = create.create_object("typeclasses.rooms.Room", key="Brook")
        self.char1.move_to(self.meadow, quiet=True, move_type="teleport")

    def tearDown(self):
        self.char1.move_to(self.room1, quiet=True, move_type="teleport")
        self.meadow.delete()
        self.brook.delete()
        super().tearDown()

    def test_teleport_by_dbref(self):
        self.call(command("teleport"), self.brook.dbref, cmdstring="teleport")
        self.assertEqual(self.char1.location, self.brook)

    def test_teleport_by_name(self):
        self.call(command("teleport"), "Brook", cmdstring="teleport")
        self.assertEqual(self.char1.location, self.brook)

    def test_teleport_an_object_to_a_room_by_name(self):
        self.call(command("teleport"), "Obj = Brook", cmdstring="teleport")
        self.assertEqual(self.obj1.location, self.brook)

    def test_open_by_name(self):
        self.call(command("open"), "ford = Brook", cmdstring="open")
        exits = [ex for ex in self.meadow.exits if ex.key == "ford"]
        self.assertEqual(len(exits), 1)
        self.assertEqual(exits[0].destination, self.brook)

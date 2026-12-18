"""
Unit tests for `typeclasses.gridrooms` and the XYZGrid installation (World
Grid Foundation Decomposition, Task XG-T1, and the title XG-T4's walk
mended; World Grid Design XG7, XG8; XGD4, XGD9).

Nothing here loads a map or spawns a room: that is XG-T3 and XG-T4. These
tests hold the two classes the spawner will make, the settings that make the
spawner pick them, and the package the grid needs to load at all.

WHAT EACH CLASS PRESSURES
-------------------------
- TestGridRoomOrder -- which parent each of the room's methods resolves to.
  `GridRoom(Room, XYZRoom)` is a valid MRO too, so nothing fails at import if
  the bases are turned round; `get_display_name` is the method that shows it
  (XGM1). `Room`'s `get_display_desc`, which asks Extended Room's next
  (BF-T6), and `Room`'s other hooks are read as well, so that a later edit
  that puts a third base in front is caught.
- TestGridExitOrder -- the exit keeps `Exit.at_failed_traverse` and
  `ObjectParent.at_object_delete` (XGD9). No name is defined both by
  `XYZExit` and by `Exit` or `ObjectParent` today, so turning the exit's
  bases round changes no method; the last test reads the MRO itself (XGM4).
- TestMinimapOff -- XG8: the minimap is off in the foundation, on the class,
  so a map that says nothing about it is off as well.
- TestPrototypesNameOurClasses -- the spawner builds from the prototypes
  `xyz_room` and `xyz_exit`. Found through the prototype search, not by
  importing the contrib's module, so the test also fails when that module is
  not in `PROTOTYPE_MODULES` (XGM5) or an override is left out (XGM2, XGM3).
- TestGridRoomCreate -- a room made by `GridRoom.create` has run
  `Room.at_object_creation`, and the contrib's manager finds it by
  coordinate through `GridRoom.objects` (a family query sees only imported
  subclasses; this module imports `typeclasses.gridrooms` itself).
- TestTheBuildersTitle -- a builder reads a grid room's dbref once. The
  contrib's name already holds it, and Evennia 6.1.0's room template adds
  `(#id)` after the name as well; XG-T4's walk found the two. A player reads
  the name alone, before the fix and after it.
- TestScipyPin -- XGD4: SciPy is in `requirements.txt` by itself, and the
  version installed is the version pinned. A machine that has not run
  `pip install -r requirements.txt` fails here, not at `evennia xyzgrid`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_room
"""
import os
import re

from django.conf import settings
from django.test import SimpleTestCase
from evennia.contrib.grid.extended_room.extended_room import ExtendedRoom
from evennia.contrib.grid.xyzgrid.xyzroom import (
    XYZExit,
    XYZExitManager,
    XYZManager,
    XYZRoom,
)
from evennia.prototypes.prototypes import search_prototype
from evennia.utils.test_resources import EvenniaTest

from typeclasses.exits import Exit
from typeclasses.gridrooms import GridExit, GridRoom
from typeclasses.objects import ObjectParent
from typeclasses.rooms import Room


def owner(cls, name):
    """The first class in `cls`'s MRO whose own body defines `name`."""
    for klass in cls.__mro__:
        if name in vars(klass):
            return klass
    return None


class TestGridRoomOrder(SimpleTestCase):
    """The room's methods come from the parent XG7 says they come from."""

    def test_contrib_draws_the_room(self):
        self.assertIs(owner(GridRoom, "return_appearance"), XYZRoom)

    def test_contrib_names_the_room(self):
        # The method that shows the order: Room defines it too.
        self.assertIs(owner(Room, "get_display_name"), Room)
        self.assertIs(owner(GridRoom, "get_display_name"), XYZRoom)

    def test_contrib_manager(self):
        self.assertIsInstance(GridRoom.objects, XYZManager)

    def test_the_projects_room_describes_the_room(self):
        # Room's hook asks Extended Room's chain first and lays the fragment
        # library's lines after it (Biome Fragments BF6, BF-T6); on Room, so
        # that every room can use it, not on GridRoom alone (BFM16).
        self.assertIs(owner(GridRoom, "get_display_desc"), Room)
        after_room = GridRoom.__mro__[GridRoom.__mro__.index(Room) + 1:]
        asked = next(k for k in after_room if "get_display_desc" in vars(k))
        self.assertIs(asked, ExtendedRoom)

    def test_room_hooks_are_the_projects(self):
        for name in (
            "at_object_creation",
            "at_object_receive",
            "at_object_leave",
            "get_display_exits",
            "get_display_characters",
            "get_display_things",
        ):
            with self.subTest(name=name):
                self.assertIs(owner(GridRoom, name), Room)

    def test_object_parent_is_inherited(self):
        self.assertIs(owner(GridRoom, "at_object_delete"), ObjectParent)


class TestGridExitOrder(SimpleTestCase):
    """The exit keeps what the project's `Exit` does (XGD9)."""

    def test_failed_traverse_is_the_projects(self):
        self.assertIs(owner(GridExit, "at_failed_traverse"), Exit)

    def test_delete_pushes_the_room(self):
        self.assertIs(owner(GridExit, "at_object_delete"), ObjectParent)

    def test_contrib_manager_and_create(self):
        self.assertIsInstance(GridExit.objects, XYZExitManager)
        self.assertIs(owner(GridExit, "create"), XYZExit)

    def test_contrib_comes_first(self):
        # No method shows the exit's order today (see the module docstring),
        # so the MRO is read directly: the room's order, contrib first.
        mro = GridExit.__mro__
        self.assertLess(mro.index(XYZExit), mro.index(Exit))


class TestMinimapOff(SimpleTestCase):
    """XG8: off in the foundation, on the class."""

    def test_off_on_the_class(self):
        self.assertIs(owner(GridRoom, "map_display"), GridRoom)
        self.assertIs(GridRoom.map_display, False)


class TestPrototypesNameOurClasses(SimpleTestCase):
    """The spawner's two parents make the project's classes."""

    def _typeclass(self, key):
        found = search_prototype(key=key, require_single=True, no_db=True)
        return found[0]["typeclass"]

    def test_room_prototype(self):
        self.assertEqual(
            self._typeclass("xyz_room"), "typeclasses.gridrooms.GridRoom"
        )

    def test_exit_prototype(self):
        self.assertEqual(
            self._typeclass("xyz_exit"), "typeclasses.gridrooms.GridExit"
        )


class TestGridRoomCreate(EvenniaTest):
    """A grid room made in the database is a project room."""

    XYZ = (0, 0, "test_grid_room")

    def setUp(self):
        super().setUp()
        self.room, errors = GridRoom.create("Grid Test", xyz=self.XYZ)
        self.assertFalse(errors)

    def tearDown(self):
        self.room.delete()
        super().tearDown()

    def test_room_creation_ran(self):
        self.assertEqual(self.room.db.desc, "You see nothing special.")
        self.assertEqual(self.room.db.room_message_rate, 0)

    def test_found_by_coordinate(self):
        self.assertEqual(GridRoom.objects.get_xyz(xyz=self.XYZ), self.room)


class TestTheBuildersTitle(EvenniaTest):
    """A builder reads a grid room's dbref once, a player not at all."""

    character_typeclass = "typeclasses.characters.Character"
    XYZ = (2, 3, "test_grid_room")

    def setUp(self):
        super().setUp()
        self.room, errors = GridRoom.create("Grid Test", xyz=self.XYZ)
        self.assertFalse(errors)
        # char1's account is a Developer in EvenniaTest; char2's a player.
        self.char2.account.permissions.remove("Developer")
        self.char2.account.permissions.add("Player")

    def tearDown(self):
        self.room.delete()
        super().tearDown()

    def title(self, looker):
        return self.room.return_appearance(looker).splitlines()[0]

    def test_a_builder_reads_the_dbref_once(self):
        title = self.title(self.char1)
        self.assertIn(f"Grid Test[#{self.room.id}(2,3,test_grid_room)]", title)
        self.assertEqual(title.count(f"#{self.room.id}"), 1)

    def test_a_player_reads_the_name(self):
        self.assertEqual(self.title(self.char2), "|cGrid Test|n")

    def test_the_room_says_it_once(self):
        self.assertIs(owner(GridRoom, "get_extra_display_name_info"), GridRoom)


class TestScipyPin(SimpleTestCase):
    """XGD4: pinned by itself, and installed at the pin."""

    def test_installed_at_the_pin(self):
        path = os.path.join(settings.GAME_DIR, "requirements.txt")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        pins = re.findall(r"^scipy==(\S+)\s*$", text, flags=re.MULTILINE)
        self.assertEqual(len(pins), 1, "requirements.txt pins scipy once")
        self.assertFalse(
            re.search(r"^evennia\[", text, flags=re.MULTILINE),
            "SciPy is pinned by itself, not through evennia[extra]",
        )

        import scipy

        self.assertEqual(scipy.__version__, pins[0])

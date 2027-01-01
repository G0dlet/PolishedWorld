"""
Unit tests for a spawned grid map walked with the project's hooks (World
Grid Foundation Decomposition, Task XG-T4; World Grid Design XG6-XG9;
XGD9).

XG-T1 held which parent each method of `GridRoom` and `GridExit` comes from,
and XG-T3 read the map without making an object. Here the map is put in the
database the way `evennia xyzgrid add` and `evennia xyzgrid spawn` put it
there, and a character walks through it with the real exit command, so what
runs is what runs in the game.

THE HELPER
----------
`spawn_grid` makes the grid's script, adds each map and spawns the lot, as
the contrib's own tests do (`xyzgrid/tests.py` `_MapTest`). It takes a
module path or a dict:

- A module is added the way the launcher's `add` adds it
  (`launchcmd.py` `_option_add`): through `maps_from_module`, which writes
  `module_path` into the map's data. The grid's `reload` then reads the
  module again (`xyzgrid.py` `reload`).
- A dict has no module to be read from, so `reload` parses what the grid's
  Attribute gives back. That is a `_SaverDict`, not a `dict`, and the
  prototype validator takes an embedded parent only when it is a `dict`
  (`prototypes.py` `validate_prototype`): it searches for the
  `_SaverDict` as a key and finds nothing. A dict map therefore names its
  parents by key (`"xyz_room"`). `alpha_north` embeds `ROOM` and works only
  because it is added as a module.

The module imports `typeclasses.gridrooms`, so `GridRoom.objects` finds the
rooms (a family query sees only imported subclasses; Decomposition §4). The
grid writes a path matrix to `settings.CACHE_DIR` at every load
(`xymap.py` `_CACHE_DIR`); the tests point it at a temporary folder, so a
run leaves nothing in the working tree.

WHAT EACH CLASS PRESSURES
-------------------------
Each mutant below was applied once, by hand, and every test its class
names failed against it (no XGM number: XG-T4 has none, Decomposition §5).
A test marked *receipt* stays green under its class's mutant: it shows that
the step, the look or the fallback ran at all.

- TestTheSpawnedClasses -- every room the spawner makes is a `GridRoom`
  and every exit a `GridExit`. Mutant: the two `XYZ..._PROTOTYPE_OVERRIDE`
  lines taken out of `server/conf/settings.py`, so the contrib's own classes
  are made.
- TestTheStep -- one step `north` from The Stile: the character lands in Old
  Field, both rooms push their panels (W4.2), the creatures' turn is told of
  the arrival (DR3) and of the leaving, with the grid exit as `exit_obj`
  (DR7). Mutant: `GridRoom` given `DefaultRoom`'s `at_object_receive` and
  `at_object_leave`, the hooks a grid room has without the project's `Room`.
  The landing is the receipt.
- TestTheRoomsOwnData -- `world.haven.is_haven` and
  `world.distance.start` read what a prototype states. `alpha_north` states
  the defaults, which an unstated attribute reads the same, so the map's rooms
  are read for the attributes being there, and a two-room dict map states a
  haven and a close start. Mutants: `_attr` in `alpha_north` writing the
  category `"grid"` (the readers look in none) fails the first test;
  `distance.ATTRIBUTE` set to `"start_range"` fails the first and the third;
  `haven.is_haven` reading `room.db.haven` fails the second.
- TestLook -- the project's `look` shows the room's name, text and exits
  and sends no map (XG8). Mutant: `GridRoom.map_display = True`. The room
  shown is the receipt.
- TestCollapsedAtAGridExit -- a collapsed body that tries a grid exit is told
  `CANNOT_MOVE` once and nothing after it (XGD9, Survival Loop S3.4).
  Mutant: `GridExit(XYZExit)`, the contrib's exit without the project's.
- TestTheSeason -- the description follows the season: The Stile's winter
  text in winter, its own text in summer, which has no text of its own (XG-T3:
  only `desc_winter` is written). Mutant: `GridRoom` given
  `DefaultObject.get_display_desc`, so Extended Room's is passed over. The
  summer fallback is the receipt.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_walk
"""
import tempfile
from unittest import mock

from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid
from evennia.utils.test_resources import EvenniaTest

from typeclasses.gridrooms import GridExit, GridRoom
from world import client_state, creature_turn, distance, fatigue, haven
from world.maps import alpha_north

MAP_MODULE = "world.maps.alpha_north"
ZCOORD = "alpha_north"

# Two rooms side by side. Parents are named by key, not embedded: see the
# module docstring.
WALK_ZCOORD = "test_grid_walk"
WALK_MAP = {
    "zcoord": WALK_ZCOORD,
    "map": "\n + 0 1\n\n 0 #-#\n\n + 0 1\n",
    "prototypes": {
        ("*", "*"): {
            "prototype_parent": "xyz_room",
            "key": "Open Ground",
            "attrs": [("is_haven", False, None, ""), ("start_distance", None, None, "")],
        },
        (1, 0): {
            "prototype_parent": "xyz_room",
            "key": "Safe Ground",
            "attrs": [("is_haven", True, None, ""), ("start_distance", "close", None, "")],
        },
    },
}


def spawn_grid(*maps):
    """
    Make the grid's script, add each map and spawn them all.

    Args:
        *maps (str or dict): a module path, added as `evennia xyzgrid add`
            adds it, or a map's data as a dict.

    Returns:
        XYZGrid: the grid's script. Its `delete()` removes every room and
            exit it made.
    """
    grid, errors = XYZGrid.create("grid")
    if errors:
        raise RuntimeError(f"XYZGrid.create: {errors}")
    for source in maps:
        if isinstance(source, str):
            grid.add_maps(*grid.maps_from_module(source))
        else:
            grid.add_maps(dict(source))
    grid.spawn()
    return grid


def _said(msg_mock):
    """What a patched `msg` received as text (a text tuple gives its string)."""
    said = []
    for call in msg_mock.call_args_list:
        text = call.args[0] if call.args else call.kwargs.get("text")
        said.append(str(text[0] if isinstance(text, tuple) else text))
    return said


class _GridWalkBase(EvenniaTest):
    """`alpha_north` spawned, char1 standing at The Stile."""

    character_typeclass = "typeclasses.characters.Character"
    MAPS = (MAP_MODULE,)

    def setUp(self):
        super().setUp()
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        patcher = mock.patch.object(xymap, "_CACHE_DIR", cache.name)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.grid = spawn_grid(*self.MAPS)

    def tearDown(self):
        # Before EvenniaTest's own: a deleted room moves what stands in it
        # home and tells it so (objects.py `clear_contents`), which needs the
        # character's account still to be there.
        self.grid.delete()
        super().tearDown()

    def room(self, x, y, z=ZCOORD):
        return GridRoom.objects.get_xyz(xyz=(x, y, z))

    def stand_at_the_stile(self):
        stile = self.room(*alpha_north.JOIN)
        self.char1.move_to(stile, quiet=True, move_hooks=False)
        return stile


class TestTheSpawnedClasses(_GridWalkBase):

    def test_every_room_is_a_grid_room(self):
        rooms = list(GridRoom.objects.filter_xyz(xyz=("*", "*", ZCOORD)))
        self.assertEqual(len(rooms), 12)
        for room in rooms:
            with self.subTest(room=room.key):
                self.assertIs(type(room), GridRoom)

    def test_every_exit_is_a_grid_exit(self):
        exits = list(GridExit.objects.filter_xyz(xyz=("*", "*", ZCOORD)))
        self.assertEqual(len(exits), 24)   # 12 links, one exit each way
        for exit_obj in exits:
            with self.subTest(exit=exit_obj.key, xyz=exit_obj.xyz):
                self.assertIs(type(exit_obj), GridExit)


class TestTheStep(_GridWalkBase):

    def setUp(self):
        super().setUp()
        self.stile = self.stand_at_the_stile()
        self.field = self.room(1, 1)
        self.exit = self.stile.exits[0]
        self.assertEqual((self.exit.key, self.exit.destination), ("north", self.field))

    def walk(self):
        with mock.patch.object(client_state, "push_room_soon") as soon, \
                mock.patch.object(creature_turn, "came_in") as came_in, \
                mock.patch.object(creature_turn, "look_about_soon") as look_about, \
                mock.patch.object(creature_turn, "left") as left:
            self.char1.execute_cmd("north")
        return soon, came_in, look_about, left

    def test_the_step_lands_in_old_field(self):
        self.walk()
        self.assertEqual(self.char1.location, self.field)
        self.assertEqual(self.field.key, "Old Field")

    def test_both_rooms_push_their_panels(self):
        soon, *_ = self.walk()
        self.assertEqual(soon.call_args_list, [mock.call(self.stile), mock.call(self.field)])

    def test_the_creatures_are_told_of_the_arrival(self):
        _soon, came_in, look_about, _left = self.walk()
        came_in.assert_called_once_with(self.char1, self.field)
        look_about.assert_called_once_with(self.field)

    def test_the_creatures_are_told_of_the_leaving_by_the_grid_exit(self):
        *_, left = self.walk()
        left.assert_called_once_with(self.char1, self.stile, self.exit)
        self.assertIs(type(left.call_args.args[2]), GridExit)


class TestTheRoomsOwnData(_GridWalkBase):

    MAPS = (MAP_MODULE, WALK_MAP)

    def test_the_maps_rooms_state_both_attributes(self):
        for room in GridRoom.objects.filter_xyz(xyz=("*", "*", ZCOORD)):
            with self.subTest(room=room.key):
                self.assertTrue(room.attributes.has("is_haven"))
                self.assertTrue(room.attributes.has(distance.ATTRIBUTE))
                self.assertFalse(haven.is_haven(room))
                self.assertEqual(distance.start(room), "open")

    def test_a_prototype_makes_a_haven(self):
        self.assertTrue(haven.is_haven(self.room(1, 0, WALK_ZCOORD)))
        self.assertFalse(haven.is_haven(self.room(0, 0, WALK_ZCOORD)))

    def test_a_prototype_sets_where_a_fight_begins(self):
        self.assertEqual(distance.start(self.room(1, 0, WALK_ZCOORD)), "close")
        self.assertEqual(distance.start(self.room(0, 0, WALK_ZCOORD)), "open")


class TestLook(_GridWalkBase):

    def setUp(self):
        super().setUp()
        self.stile = self.stand_at_the_stile()

    def look(self):
        # A test run's game clock follows the real one, a game year in 91 days,
        # and The Stile has a text of its own for winter and for no other season.
        with mock.patch("world.gametime_utils.get_season", return_value="autumn"), \
                mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("look")
        return msg

    def test_the_room_is_shown(self):
        shown = "\n".join(_said(self.look()))
        self.assertIn("The Stile", shown)
        self.assertIn("A dry-stone wall runs across the slope", shown)
        self.assertIn("north", shown)

    def test_no_map_is_sent(self):
        for call in self.look().call_args_list:
            text = call.kwargs.get("text", call.args[0] if call.args else None)
            with self.subTest(text=str(text)[:40]):
                if isinstance(text, tuple):
                    self.assertNotEqual(text[1].get("type"), "xymap")


class TestCollapsedAtAGridExit(_GridWalkBase):

    def test_one_reason(self):
        stile = self.stand_at_the_stile()
        self.char1.db.collapsed = True
        with mock.patch("world.sleep.arm"), \
                mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("north")
        self.assertEqual(self.char1.location, stile)
        self.assertEqual(_said(msg), [fatigue.CANNOT_MOVE])


class TestTheSeason(_GridWalkBase):

    def desc_in(self, season):
        stile = self.stand_at_the_stile()
        with mock.patch("world.gametime_utils.get_season", return_value=season):
            return stile.get_display_desc(self.char1)

    def test_winter(self):
        self.assertTrue(self.desc_in("winter").startswith("Snow lies banked against the wall"))

    def test_summer_falls_back_to_the_rooms_own_text(self):
        self.assertTrue(self.desc_in("summer").startswith("A dry-stone wall runs across the slope"))

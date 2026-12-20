"""
Unit tests for a dict and a list in a grid map's prototype (World Grid Design
OQ-XG12).

XG6 has a room's own data stand in the map's prototypes, and a room that
spawns creatures states `spawn_creatures`, a dict. XG-T7 found such a dict
reaching the room empty, on a map added as a dict. The map the game is given
is added from its module, and there the dict and a list arrive whole: the grid
reads the module again at every load (`xyzgrid.py` `reload`), so the spawner
gets the module's own dict. A map added as a dict is parsed from what the
grid's Attribute gives back, a `_SaverDict`, and the spawner's `value_to_obj`
(`prototypes.py`) rebuilds its dicts and lists empty: it takes a dict only
when its type is `dict` exactly.

THE DEPLOY PATH
---------------
Each command of `evennia xyzgrid` is a process of its own, so it finds the
grid's script with nothing in `ndb` and loads it (`get_xyzgrid`). `add` and
`spawn` here do the same (`launchcmd.py` `_option_add`, `_option_spawn`),
with the `ndb` emptied first.

WHAT EACH CLASS PRESSURES
-------------------------
- TestAModuleMapKeepsItsValues -- the Warren, added from
  `tests.grid_creature_map` and spawned as the Alpha Runbook §7 does: the
  dict and the list are on the room whole, the creatures' spawner fills the
  room from it, and a second spawn after the module's value changed writes
  the new value whole. Mutant XGM25 (the Warren's count written as a
  string) fails the dict and the fill.
- TestAGeneratedMapsCreatures -- LS-T7 (LSD15): a map the generator
  writes (`tools.atlas_maps.source`, on `tests.test_atlas_maps`'s made-up
  atlas with its creature table), added from a module and spawned. A
  warren and a den state their creatures as plain dicts, the den its wait
  and its range's tag, and every room of the range carries the tag; the
  spawner fills a warren and stamps the den before its wait; a wolf whose
  home is the den has the range, a room two steps out inside it and a room
  outside not. The module stands in `sys.modules` under a name of its own
  for the test's length, which is where `importlib.import_module` finds it
  at `add` and at every `reload`.
- TestADictMapLosesThem -- the same map added as a dict: both values are
  on the room empty. This is Evennia 6.1.0's behaviour, held so that an
  upgrade that changes it is seen: if it fails, read `value_to_obj` and
  `reload` again before a map is added any other way than from its module.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_creatures
"""
import sys
import tempfile
import types
from unittest import mock

from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid, get_xyzgrid
from evennia.utils import create
from evennia.utils.search import search_tag
from evennia.utils.test_resources import EvenniaTest

from tests import grid_creature_map
from tests.test_atlas_maps import (CREATURE_TABLE, HOME, SQUARE, made_up_extraction,
                                   oracle_within)
from tools import atlas_maps
from typeclasses.gridrooms import GridRoom
from typeclasses.scripts import MISSING_SINCE, CreatureSpawnScript
from world import creature_turn

MAP_MODULE = "tests.grid_creature_map"
ZCOORD = grid_creature_map.ZCOORD


def launcher():
    """The grid as a new `evennia xyzgrid` process finds it."""
    for grid in XYZGrid.objects.all():
        grid.ndb.grid = None
        grid.ndb.loaded = False
    return get_xyzgrid()


def add(source):
    """`evennia xyzgrid add`: a module path, or (not the deploy path) a dict."""
    grid = launcher()
    if isinstance(source, str):
        grid.add_maps(*grid.maps_from_module(source))
    else:
        grid.add_maps(source)
    grid.reload()


def spawn():
    """`evennia xyzgrid spawn`, answered Y."""
    launcher().spawn()


class _GridCreaturesBase(EvenniaTest):

    def setUp(self):
        super().setUp()
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        patcher = mock.patch.object(xymap, "_CACHE_DIR", cache.name)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        for grid in XYZGrid.objects.all():
            grid.delete()
        super().tearDown()

    def warren(self):
        return GridRoom.objects.get_xyz(xyz=(*grid_creature_map.WARREN, ZCOORD))


class TestAModuleMapKeepsItsValues(_GridCreaturesBase):

    def setUp(self):
        super().setUp()
        add(MAP_MODULE)
        spawn()

    def test_the_dict_reaches_the_room_whole(self):
        self.assertEqual(dict(self.warren().db.spawn_creatures), {"rabbit": 2})

    def test_the_list_reaches_the_room_whole(self):
        self.assertEqual(list(self.warren().db.test_signs), ["burrows", "droppings"])

    def test_the_creatures_spawner_fills_the_room(self):
        script = create.create_script(CreatureSpawnScript, key="spawn_test",
                                      autostart=False)
        script.at_repeat()   # at most one per species and tick
        rabbits = search_tag("rabbit", category="creature").filter(db_home=self.warren())
        self.assertEqual(rabbits.count(), 1)

    def test_a_second_spawn_writes_the_new_value_whole(self):
        changed = grid_creature_map.warren(creatures={"rabbit": 3, "wolf": 1})
        with mock.patch.dict(grid_creature_map.PROTOTYPES,
                             {grid_creature_map.WARREN: changed}):
            spawn()
        warren = self.warren()
        self.assertEqual(dict(warren.db.spawn_creatures), {"rabbit": 3, "wolf": 1})
        self.assertEqual(list(warren.db.test_signs), ["burrows", "droppings"])


GENERATED_MODULE = "tests_generated_creature_map"
GENERATED_Z = "test_generated_creatures"


class TestAGeneratedMapsCreatures(_GridCreaturesBase):

    def setUp(self):
        super().setUp()
        atlas = atlas_maps.load(made_up_extraction())
        self.plan = atlas_maps.plan(atlas, HOME, {HOME}, {SQUARE: "settlement"},
                                    creatures=CREATURE_TABLE)
        module = types.ModuleType(GENERATED_MODULE)
        exec(compile(atlas_maps.source(atlas, GENERATED_Z, self.plan), GENERATED_MODULE, "exec"),
             module.__dict__)
        patcher = mock.patch.dict(sys.modules, {GENERATED_MODULE: module})
        patcher.start()
        self.addCleanup(patcher.stop)
        add(GENERATED_MODULE)
        spawn()
        self.dens = sorted(self.plan.ranges)
        self.warrens = sorted(room for room, prototype, _, _ in self.plan.creatures
                              if prototype == "rabbit")
        self.assertTrue(self.dens and self.warrens)  # vacuity guard

    def room(self, world):
        ox, oy = self.plan.origin
        return GridRoom.objects.get_xyz(xyz=(world[0] - ox, world[1] - oy, GENERATED_Z))

    def tag(self, den):
        return f"alpha.range.{GENERATED_Z}.{den[0]}.{den[1]}"

    def test_a_warren_and_a_den_state_what_the_map_says(self):
        warren, den = self.room(self.warrens[0]), self.room(self.dens[0])
        self.assertEqual(dict(warren.db.spawn_creatures), {"rabbit": 2})
        self.assertIsNone(warren.attributes.get("spawn_wait"))
        self.assertTrue(warren.tags.has("creature_spawn", category="room_flag"))
        self.assertEqual(dict(den.db.spawn_creatures), {"wolf": 1})
        self.assertEqual(den.db.spawn_wait, 600)
        self.assertTrue(den.tags.has("creature_spawn", category="room_flag"))
        self.assertIn(self.tag(self.dens[0]),
                      den.tags.get(category=creature_turn.RANGE_CATEGORY, return_list=True))

    def test_every_room_of_a_range_carries_its_tag_and_no_room_outside(self):
        own = set(self.plan.rooms)
        for den in self.dens:
            inside = oracle_within(den, own - {SQUARE}, 2)
            for world in sorted(own):
                with self.subTest(den=den, room=world):
                    tags = self.room(world).tags.get(category=creature_turn.RANGE_CATEGORY,
                                                     return_list=True) or []
                    self.assertEqual(self.tag(den) in tags, world in inside)

    def test_the_spawner_fills_a_warren_and_stamps_the_den(self):
        script = create.create_script(CreatureSpawnScript, key="spawn_test", autostart=False)
        script.at_repeat()
        warren, den = self.room(self.warrens[0]), self.room(self.dens[0])
        rabbits = search_tag("rabbit", category="creature").filter(db_home=warren)
        wolves = search_tag("wolf", category="creature").filter(db_home=den)
        self.assertEqual((rabbits.count(), wolves.count()), (1, 0))
        self.assertIn("wolf", dict(den.attributes.get(MISSING_SINCE) or {}))

    def test_a_wolf_at_home_in_the_den_follows_inside_its_range(self):
        den = self.dens[0]
        wolf = spawn_one("wolf", self.room(den))
        inside = sorted(oracle_within(den, set(self.plan.rooms) - {SQUARE}, 2)
                        - oracle_within(den, set(self.plan.rooms), 1))
        outside = sorted(set(self.plan.rooms) - oracle_within(den, set(self.plan.rooms), 2))
        self.assertTrue(inside and outside)  # vacuity guard
        self.assertEqual(creature_turn.range_of(wolf), {self.tag(den)})
        self.assertTrue(creature_turn._inside(wolf, self.room(inside[0])))
        self.assertFalse(creature_turn._inside(wolf, self.room(outside[0])))


def spawn_one(species, room):
    """One creature of `species` with `room` for its home, as the spawner places it."""
    CreatureSpawnScript._spawn_one(species, room)
    return search_tag(species, category="creature").filter(db_home=room).first()


class TestADictMapLosesThem(_GridCreaturesBase):

    def setUp(self):
        super().setUp()
        add({
            "zcoord": ZCOORD,
            "map": grid_creature_map.MAP,
            "prototypes": grid_creature_map.PROTOTYPES,
        })
        spawn()

    def test_both_values_reach_the_room_empty(self):
        warren = self.warren()
        self.assertEqual(dict(warren.db.spawn_creatures), {})
        self.assertEqual(list(warren.db.test_signs), [])

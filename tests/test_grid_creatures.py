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
- TestADictMapLosesThem -- the same map added as a dict: both values are
  on the room empty. This is Evennia 6.1.0's behaviour, held so that an
  upgrade that changes it is seen: if it fails, read `value_to_obj` and
  `reload` again before a map is added any other way than from its module.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_creatures
"""
import tempfile
from unittest import mock

from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid, get_xyzgrid
from evennia.utils import create
from evennia.utils.search import search_tag
from evennia.utils.test_resources import EvenniaTest

from tests import grid_creature_map
from typeclasses.gridrooms import GridRoom
from typeclasses.scripts import CreatureSpawnScript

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

"""
Unit tests for the first grid map, `world/maps/alpha_north.py` (World Grid
Foundation Decomposition, Task XG-T3; World Grid Design XG4-XG6; XGD5).

No object is made. The map is read and parsed the way the grid reads it at
each load (`xyzgrid.py` `maps_from_module`, then `XYMap(dict(mapdata))`),
and each room's prototype is read as the contrib flattens it before a
spawn. Spawning the map is XG-T4.

Two things the contrib does that these tests work around:

- `XYMap` is not given the module path itself. In Evennia 6.1.0 that path
  reaches `.get` on the string and raises (`xymap.py:363`); the grid never
  takes it.
- The tests read the database, read only. A room's parent is named,
  `xyz_room`, and flattening searches for it among the prototypes saved in
  the database as well as the modules (`spawner.py` `_get_prototype` calls
  `search_prototype` without `no_db`).

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheMapParses -- the contrib can read the module at all: it finds
  `XYMAP_DATA`, the map string parses, and the Z coordinate is the one XGD5
  names.
- TestTheMapIsSmall -- XG5: a map holds at most 25 x 25 rooms (XGM11).
- TestPrototypesMatchNodes -- every node has a prototype of its own and every
  prototype stands on a node. A room keyed to a coordinate that is not on the
  map loses its text without an error, and a node with none is spawned from
  the wildcard. This is also what catches a south link drawn at the join
  (XGM10): the join is on the map's bottom row, so a node drawn below it
  moves every row up by one and the prototypes no longer meet their nodes.
- TestEveryRoomStatesItsOwnData -- XG6, XGD2: every room's flattened
  prototype states each field in `world.maps.ROOM_OWN_DATA`, so a second
  spawn writes all of them and the seed's grid pass (XG-T7) never has to
  guess. The fields come from the wildcard; a room's own prototype states
  only what differs (XGM9). Every room is a `GridRoom`, which shows that the
  wildcard's parent reaches `xyz_room` and the settings' override.
- TestTheJoin -- the node the seed's exit from the Meadow reaches (XG-T5)
  exists and has no link south, so the seed's `south` back to the Meadow is
  the only exit of that name there.
- TestRoomText -- what STOPP 0 and STOPP 1 took (Adam, 2026-12-16): every
  room has a winter of its own, no room spawns creatures, and no name holds
  `(`, `)` and `,` together (lesson candidate 6: the contrib's `teleport`
  reads such a name as a coordinate).
- TestEveryMapsCreatures -- OQ-XG12: on every map in
  `world.seed_data.GRID_MAPS`, and on `tests.grid_creature_map`, whose Warren
  spawns, a room carries the `creature_spawn` flag exactly when it states
  creatures, and states them in the form the creatures' spawner reads: a
  plain `dict` of a creature prototype's key and a count above nought
  (`typeclasses/scripts.py` `CreatureSpawnScript.at_repeat`). Mutants XGM24
  (`alpha_north` states creatures without the flag) and XGM25 (the Warren's
  count written as a string).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_map
"""
from django.test import SimpleTestCase
from evennia.contrib.grid.xyzgrid.xymap import XYMap
from evennia.utils.utils import variable_from_module

from evennia.prototypes.prototypes import search_prototype

from world.maps import ROOM_OWN_DATA
from world.seed_data import GRID_MAPS

MAP_MODULE = "world.maps.alpha_north"
ZCOORD = "alpha_north"
MAX_SIDE = 25

# The `room_flag` tag the creatures' spawner reads (world/seeding.py
# SPAWN_TAG). Name a coordinate here to let one room carry it.
SPAWN_ROOMS = ()
SPAWN_TAG = ("creature_spawn", "room_flag")

# The maps the shape of `spawn_creatures` is read on: the game's, and the
# tests' map whose Warren spawns, so the reading is never vacuous.
CREATURE_MAPS = {**GRID_MAPS, "test_grid_creatures": "tests.grid_creature_map"}


def parsed_map(module=MAP_MODULE, zcoord=ZCOORD):
    """The map as the grid reads it from the module, parsed."""
    mapdata = variable_from_module(module, "XYMAP_DATA")
    xymap = XYMap(dict(mapdata), Z=zcoord)
    xymap.parse()
    return xymap


def attr_keys(prototype):
    return {attr[0] for attr in prototype.get("attrs", ())}


def attr_value(prototype, key):
    for attr in prototype.get("attrs", ()):
        if attr[0] == key:
            return attr[1]
    return None


class GridMapTestCase(SimpleTestCase):
    # Read only: the search for the parent prototype `xyz_room` (docstring).
    databases = {"default"}

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.xymap = parsed_map()
        cls.nodes = {(node.X, node.Y): node for node in cls.xymap.node_index_map.values()}


class TestTheMapParses(GridMapTestCase):
    def test_the_module_parses(self):
        self.assertTrue(self.nodes)

    def test_the_z_coordinate(self):
        from world.maps.alpha_north import XYMAP_DATA

        self.assertEqual(XYMAP_DATA["zcoord"], ZCOORD)


class TestTheMapIsSmall(GridMapTestCase):
    def test_at_most_25_by_25(self):
        self.assertLessEqual(self.xymap.max_X + 1, MAX_SIDE)
        self.assertLessEqual(self.xymap.max_Y + 1, MAX_SIDE)


class TestPrototypesMatchNodes(GridMapTestCase):
    def test_every_node_has_its_own_prototype_and_every_prototype_a_node(self):
        from world.maps.alpha_north import PROTOTYPES

        room_coords = {key for key in PROTOTYPES if len(key) == 2 and "*" not in key}
        self.assertEqual(room_coords, set(self.nodes))


class TestEveryRoomStatesItsOwnData(GridMapTestCase):
    def test_every_room_states_every_field(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                # Flattening moves a prototype's `desc` into its `attrs`.
                self.assertTrue(attr_value(node.prototype, "desc"))
                missing = set(ROOM_OWN_DATA) - attr_keys(node.prototype)
                self.assertEqual(missing, set())

    def test_every_room_is_a_grid_room(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                self.assertEqual(node.prototype.get("typeclass"), "typeclasses.gridrooms.GridRoom")


class TestTheJoin(GridMapTestCase):
    def test_the_join_exists_and_has_no_south_link(self):
        from world.maps.alpha_north import JOIN

        self.assertIn(JOIN, self.nodes)
        self.assertNotIn("s", self.nodes[JOIN].links)


class TestRoomText(GridMapTestCase):
    def test_every_room_has_its_own_winter(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                self.assertTrue(attr_value(node.prototype, "desc_winter"))

    def test_no_room_spawns_creatures_unless_named_here(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                tags = {tuple(tag[:2]) for tag in node.prototype.get("tags", ())}
                spawns = ("creature_spawn", "room_flag") in tags or bool(
                    attr_value(node.prototype, "spawn_creatures")
                )
                self.assertEqual(spawns, coord in SPAWN_ROOMS)

    def test_no_name_reads_as_a_coordinate(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                key = node.prototype.get("key", "")
                self.assertFalse(all(char in key for char in "(),"), key)


class TestEveryMapsCreatures(SimpleTestCase):
    databases = {"default"}

    def test_a_room_flagged_for_creatures_states_them_as_the_spawner_reads(self):
        spawning = 0
        for zcoord, module in CREATURE_MAPS.items():
            for node in parsed_map(module, zcoord).node_index_map.values():
                prototype = node.prototype
                tags = {tuple(tag[:2]) for tag in prototype.get("tags", ())}
                creatures = attr_value(prototype, "spawn_creatures")
                with self.subTest(map=zcoord, coord=(node.X, node.Y)):
                    self.assertEqual(SPAWN_TAG in tags, bool(creatures))
                    if not creatures:
                        continue
                    spawning += 1
                    self.assertIs(type(creatures), dict)
                    for key, count in creatures.items():
                        self.assertEqual(len(search_prototype(key=key, no_db=True)), 1, key)
                        self.assertIs(type(count), int)
                        self.assertGreater(count, 0)
        self.assertTrue(spawning)   # vacuity guard: the Warren

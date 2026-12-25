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

An edge node (`world.maps.legend.EdgeNode`) is a node the spawn never
builds: it has no prototype. Where a test reads a game map's rooms it reads
`map_rooms`, which leaves the edge nodes out, as `tests/test_room_fragments.py`
and `tests/test_room_refusals.py` do (Large Surfaces LS-T9).

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheMapParses -- the contrib can read the module at all: it finds
  `XYMAP_DATA`, the map string parses, and the Z coordinate is the one XGD5
  names.
- TestTheMapIsSmall -- XG5, as World Grid Design Rev 12 counts it: every
  map in `GRID_MAPS` holds at most 625 rooms (Large Surfaces LSD11, LS-T4;
  XGM11, LSM12). Counted, not measured on a side: the peninsula's largest
  cell is 579 rooms spanning 29 x 33, and 4115 spans 27 x 22. A map's
  edge nodes are counted with its rooms, so the ceiling holds what the
  spawn reads: 4114's 579 rooms and 32 edge nodes are 611 (LS-T9).
- TestPrototypesMatchNodes -- every node has a prototype of its own and every
  prototype stands on a node. A room keyed to a coordinate that is not on the
  map loses its text without an error, and a node with none is spawned from
  the wildcard. This is also what catches a south link drawn at the join
  (XGM10): the join is on the map's bottom row, so a node drawn below it
  moves every row up by one and the prototypes no longer meet their nodes.
- TestEveryRoomStatesItsOwnData -- XG6, XGD2: on every map in
  `world.seed_data.GRID_MAPS`, every room's flattened prototype states each
  field in `world.maps.ROOM_OWN_DATA`, so a second spawn writes all of them
  and the seed's grid pass (XG-T7) never has to guess. The fields come from
  the wildcard; a room's own prototype states only what differs (XGM9).
  Every room is a `GridRoom`, which shows that the wildcard's parent reaches
  `xyz_room` and the settings' override.
- TestEveryRoomStatesItsWords -- Biome Fragments Decomposition BFD3: on
  every map in `GRID_MAPS`, a room states a `desc`, and it is empty only
  where the room states a `biome`. On `tests.grid_fragment_map` every room
  keeps the rule but Bare, which states none, and the rule must find it.
  The `desc` is read from the map's own prototype, not the flattened one:
  flattening fills a `desc` the room does not state with the contrib's
  *An empty room.* from `xyz_room`, which a test here holds (Evennia 6.1.0,
  found at BF-T5's STOPP 0), so the flattened `desc` is true for a room
  that states none. Mutant BFM14 (Glade's `"desc": ""` left out).
- TestTheJoin -- the node the seed's exit from the Meadow reaches (XG-T5)
  exists and has no link south, so the seed's `south` back to the Meadow is
  the only exit of that name there.
- TestRoomText -- what STOPP 0 and STOPP 1 took (Adam, 2026-12-16): every
  room has a winter of its own, no room spawns creatures, and no name holds
  `(`, `)` and `,` together (lesson candidate 6: the contrib's `teleport`
  reads such a name as a coordinate).
- TestTheGeneratedMaps -- Large Surfaces LSD2, LSD13 (LS-T4): every map
  the generator opens (`tools.atlas_maps.OPEN`) stands in `GRID_MAPS` under
  its name; a generated room is a `GridRoom`, never indoors, states its
  cell's `atlas_cell` and `height`, and is named by its `biome` (`NAMES`),
  which is `shore` on the coast and only there (FI-T2; Coast Design SH1),
  and alike in the cell's other rooms. The rooms read are the
  peninsula's 2,376 over its five cells (LSD13, LS-T9). That the module is
  what the generator writes is `tests/test_atlas_maps.py`'s.
- TestEveryMapsCreatures -- OQ-XG12: on every map in
  `world.seed_data.GRID_MAPS`, and on `tests.grid_creature_map`, whose Warren
  spawns, a room carries the `creature_spawn` flag exactly when it states
  creatures, and states them in the form the creatures' spawner reads: a
  plain `dict` of a creature prototype's key and a count above nought
  (`typeclasses/scripts.py` `CreatureSpawnScript.at_repeat`). Mutants XGM24
  (`alpha_north` states creatures without the flag) and XGM25 (the Warren's
  count written as a string). Since LS-T7 the generated `knagoz_4115` spawns
  too (LSD15), and since LS-T9 111 rooms over the five cells, so the
  reading holds on a generated map; mutant LSM20 (the generator writing
  `spawn_creatures` without the flag) is killed here only once the map is
  written again, and before that by the drift test in
  `tests/test_atlas_maps.py`.

- TestEveryEdgeNode -- Large Surfaces LSD9, LSD16 (c) (LS-T8): on every
  map in `GRID_MAPS` and on the two maps of `tests.grid_edge_atlas`, each
  `EdgeNode`'s target is a room on the neighbour's map, the neighbour's map
  is among the maps read, and from the target the step back toward each
  room beside the node meets an edge node leading to that room (`edge_faults`).
  Since LS-T9 the peninsula's five maps hold 213 edge nodes, read with the
  test maps' 9; the two test maps carry two broken readings, which show
  that each fault is seen: West read alone names its neighbour's map among
  none, and West with one target moved to another of East's rooms has no way back
  (mutant LSM25, the form test not asking for the node back). An edge node
  missing from its map's `options` fails when the map is parsed, before any
  of this (`world/maps/legend.py`). Mutants LSM22 (the contrib's one-link
  check put back) and LSM24 (the neighbour's map misnamed) are met here too.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_map
"""
import sys
import types
from unittest import mock

from django.test import SimpleTestCase
from evennia.contrib.grid.xyzgrid.xymap import XYMap
from evennia.utils.utils import variable_from_module

from evennia.prototypes.prototypes import search_prototype

from tests import grid_edge_atlas, grid_fragment_map
from tools import atlas_maps
from world.maps import ROOM_OWN_DATA
from world.maps.legend import EdgeNode
from world.seed_data import GRID_MAPS

MAP_MODULE = "world.maps.alpha_north"
ZCOORD = "alpha_north"
MAX_ROOMS = 625

# The `room_flag` tag the creatures' spawner reads (world/seeding.py
# SPAWN_TAG). Name a coordinate here to let one room carry it.
SPAWN_ROOMS = ()
SPAWN_TAG = ("creature_spawn", "room_flag")

# The maps the shape of `spawn_creatures` is read on: the game's, and the
# tests' map whose Warren spawns, so the reading is never vacuous.
CREATURE_MAPS = {**GRID_MAPS, "test_grid_creatures": "tests.grid_creature_map"}

# The tests' map whose Bare breaks the words' rule, so that the rule's
# reading is never vacuous.
FRAGMENT_MAP = "tests.grid_fragment_map"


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


def own_prototype(module, node):
    """The node's prototype as the map's module states it, not flattened."""
    prototypes = variable_from_module(module, "XYMAP_DATA")["prototypes"]
    return prototypes.get((node.X, node.Y), prototypes.get(("*", "*")))


def map_rooms(module=MAP_MODULE, zcoord=ZCOORD):
    """A map's nodes that the spawn builds as rooms: every node but an `EdgeNode`
    (Large Surfaces LS-T9). An edge node has no prototype and is never built."""
    return [node for node in parsed_map(module, zcoord).node_index_map.values()
            if not isinstance(node, EdgeNode)]


def states_desc(prototype):
    """Whether a map's prototype, or a parent the map holds, states `desc`."""
    while isinstance(prototype, dict):
        if "desc" in prototype:
            return True
        # A parent named by key is not the map's: `xyz_room` and the like.
        prototype = prototype.get("prototype_parent")
    return False


def keeps_the_words_rule(module, node):
    """BFD3: a `desc` stated, and empty only where a `biome` is."""
    flat = node.prototype
    return states_desc(own_prototype(module, node)) and bool(
        attr_value(flat, "desc") or attr_value(flat, "biome")
    )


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


class TestTheMapIsSmall(SimpleTestCase):
    databases = {"default"}

    def test_at_most_625_rooms_on_every_map(self):
        for zcoord, module in GRID_MAPS.items():
            with self.subTest(map=zcoord):
                xymap = parsed_map(module, zcoord)
                self.assertLessEqual(len(xymap.node_index_map), MAX_ROOMS)


class TestPrototypesMatchNodes(GridMapTestCase):
    def test_every_node_has_its_own_prototype_and_every_prototype_a_node(self):
        from world.maps.alpha_north import PROTOTYPES

        room_coords = {key for key in PROTOTYPES if len(key) == 2 and "*" not in key}
        self.assertEqual(room_coords, set(self.nodes))


class TestEveryRoomStatesItsOwnData(GridMapTestCase):
    def test_every_room_states_every_field(self):
        for zcoord, module in GRID_MAPS.items():
            for node in map_rooms(module, zcoord):
                with self.subTest(map=zcoord, coord=(node.X, node.Y)):
                    missing = set(ROOM_OWN_DATA) - attr_keys(node.prototype)
                    self.assertEqual(missing, set())

    def test_every_room_is_a_grid_room(self):
        for coord, node in self.nodes.items():
            with self.subTest(coord=coord):
                self.assertEqual(node.prototype.get("typeclass"), "typeclasses.gridrooms.GridRoom")


class TestEveryRoomStatesItsWords(SimpleTestCase):
    databases = {"default"}

    def breaches(self, zcoord, module):
        return {
            (node.X, node.Y)
            for node in map_rooms(module, zcoord)
            if not keeps_the_words_rule(module, node)
        }

    def test_every_room_of_the_games_maps_keeps_the_rule(self):
        for zcoord, module in GRID_MAPS.items():
            with self.subTest(map=zcoord):
                self.assertEqual(self.breaches(zcoord, module), set())

    def test_on_the_fragment_map_only_bare_breaks_it(self):
        self.assertEqual(
            self.breaches(grid_fragment_map.ZCOORD, FRAGMENT_MAP), {grid_fragment_map.BARE}
        )

    def test_flattening_gives_bare_the_contribs_text(self):
        # Why the rule reads the map's own prototype: a room that states no
        # `desc` has one once flattened (Evennia 6.1.0). If this fails, read
        # `xyz_room` again; the flattened `desc` may then be enough.
        xymap = parsed_map(FRAGMENT_MAP, grid_fragment_map.ZCOORD)
        bare = xymap.get_node_from_coord(grid_fragment_map.BARE)
        self.assertEqual(attr_value(bare.prototype, "desc"), "An empty room.")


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


class TestTheGeneratedMaps(SimpleTestCase):
    databases = {"default"}

    def test_every_open_map_stands_in_grid_maps(self):
        for name in atlas_maps.OPEN:
            with self.subTest(map=name):
                self.assertEqual(GRID_MAPS.get(name), f"world.maps.{name}")

    def test_a_generated_room_is_an_outdoor_grid_room_named_by_its_place(self):
        rooms = shores = 0
        for zcoord, module in GRID_MAPS.items():
            if zcoord not in atlas_maps.MAPS:
                continue
            cell = {}
            for node in map_rooms(module, zcoord):
                rooms += 1
                prototype = node.prototype
                biome = attr_value(prototype, "biome")
                coast = attr_value(prototype, "coast")
                with self.subTest(map=zcoord, coord=(node.X, node.Y)):
                    self.assertEqual(prototype.get("typeclass"), "typeclasses.gridrooms.GridRoom")
                    self.assertIs(attr_value(prototype, "is_indoor"), False)
                    self.assertEqual(prototype.get("key"), atlas_maps.NAMES[biome])
                    self.assertEqual(biome == "shore", coast)
                    shores += coast
                    cell.setdefault((None if coast else biome,
                                     attr_value(prototype, "atlas_cell"),
                                     attr_value(prototype, "height")), 0)
            with self.subTest(map=zcoord):
                # LSD6: one cell, alike throughout, and stated; the shore's
                # rooms (None here) have the cell and the height of the rest.
                facts = {key[1:] for key in cell}
                self.assertEqual(len(facts), 1)
                self.assertNotIn(None, next(iter(facts)))
                self.assertEqual(len({key[0] for key in cell} - {None}), 1)
        self.assertEqual(rooms, 2376)   # the peninsula's five cells (LSD13, LS-T9)
        self.assertEqual(shores, 152)   # SH2


class TestEveryMapsCreatures(SimpleTestCase):
    databases = {"default"}

    def test_a_room_flagged_for_creatures_states_them_as_the_spawner_reads(self):
        spawning = 0
        for zcoord, module in CREATURE_MAPS.items():
            for node in map_rooms(module, zcoord):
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
        self.assertTrue(spawning)   # vacuity guard: the Warren, and the peninsula's 111 rooms


# The contrib's names of the four directions, as an edge node's `links` holds them.
LINK_STEPS = {"n": (0, 1), "e": (1, 0), "s": (0, -1), "w": (-1, 0)}


def edge_faults(maps):
    """Each edge node's fault on maps {zcoord: module}, as (fault, zcoord, (X, Y)).

    - `unknown`: the target's map is not among `maps` (LSD16 c).
    - `not a room`: no room stands at the target on that map.
    - `no way back`: a room beside the node lies in a direction from it; from
      the target, a step in that direction must find an edge node of the
      neighbour's map leading back to that room (LSD9).

    Gives back the faults and the number of edge nodes read.
    """
    parsed = {z: parsed_map(module, z) for z, module in maps.items()}
    at = {z: {(n.X, n.Y): n for n in xymap.node_index_map.values()} for z, xymap in parsed.items()}
    faults, read = [], 0
    for zcoord, nodes in at.items():
        for here, node in sorted(nodes.items()):
            if not isinstance(node, EdgeNode):
                continue
            read += 1
            tx, ty, tz = node.get_spawn_xyz()
            if tz not in at:
                faults.append(("unknown", zcoord, here))
                continue
            target = at[tz].get((tx, ty))
            if target is None or isinstance(target, EdgeNode):
                faults.append(("not a room", zcoord, here))
                continue
            for direction, room in sorted(node.links.items()):
                dx, dy = LINK_STEPS[direction]
                back = at[tz].get((tx + dx, ty + dy))
                if not (isinstance(back, EdgeNode)
                        and tuple(back.get_spawn_xyz()) == (room.X, room.Y, zcoord)):
                    faults.append(("no way back", zcoord, here))
    return faults, read


class TestEveryEdgeNode(SimpleTestCase):
    databases = {"default"}

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.edge_maps = grid_edge_atlas.install(cls.addClassCleanup)

    def west(self):
        name = grid_edge_atlas.NAMES[grid_edge_atlas.WEST]
        return {name: self.edge_maps[name]}

    def test_every_edge_node_leads_to_a_room_of_a_known_map_and_back(self):
        faults, read = edge_faults({**GRID_MAPS, **self.edge_maps})
        self.assertEqual(faults, [])
        self.assertEqual(read, 222)   # the peninsula's 213, West's 4 and East's 5

    def test_west_read_alone_names_a_map_among_none(self):
        faults, read = edge_faults(self.west())
        self.assertEqual(read, 4)
        self.assertEqual({fault for fault, _, _ in faults}, {"unknown"})
        self.assertEqual(len(faults), 4)

    def test_a_target_moved_to_another_room_has_no_way_back(self):
        west_name = grid_edge_atlas.NAMES[grid_edge_atlas.WEST]
        east_name = grid_edge_atlas.NAMES[grid_edge_atlas.EAST]
        west = sys.modules[self.edge_maps[west_name]]
        edges = dict(west.XYMAP_DATA["options"]["edges"])
        moved = min(edges)
        # East's room farthest from the border: no edge node of West's map
        # stands a step from it.
        east = {(n.X, n.Y) for n in parsed_map(self.edge_maps[east_name], east_name)
                .node_index_map.values() if not isinstance(n, EdgeNode)}
        far = max(east, key=lambda q: (q[0] + q[1], q))
        edges[moved] = (*far, east_name)
        broken = types.ModuleType("tests_broken_edge_west")
        broken.XYMAP_DATA = {**west.XYMAP_DATA, "options": {"edges": edges}}
        with mock.patch.dict(sys.modules, {"tests_broken_edge_west": broken}):
            faults, _ = edge_faults({west_name: "tests_broken_edge_west",
                                     east_name: self.edge_maps[east_name]})
        self.assertEqual({fault for fault, _, _ in faults}, {"no way back"})
        self.assertIn(("no way back", west_name, moved), faults)

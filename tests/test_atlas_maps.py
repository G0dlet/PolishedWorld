"""
A cell of the extraction as rooms: the generator's first half (Large
Surfaces Decomposition LS-T2; LSD3-LSD8, LSD10, LSD12, LSD13, LSD16).

The rules are held on a small extraction made up here, against an oracle
written apart from the code: every room of the frame is asked for its
nearest cell by plain arithmetic, with no tree and no growing ring, and
what the generator says of a cell is read off that. A few things are held
outright besides — a room's centre, the frame's Y turned, the origin — and
the rules are then read on the committed extraction, whose figures the
decomposition measured (§4, Appendices A-C).

The generator's ways to fail are to let a room's corner decide its cell, to
leave Y as the generator's (south), to count a diagonal step into the sea as
coast, to take the origin from the edge nodes (it then moves when a
neighbour is opened), and to let a river cell through.

A joined side of a square left out (LS-T5; LSD12) states no reason, and its
room is named in the plan's `joins`; the committed join is held against
the seed's rows (`world.seed_data.GRID_EXITS`) and `alpha_north`'s
`CELL_JOIN`, so the generator and the seed name the same two rooms.

The second half writes a map module (LS-T4; LSD2, LSD6, LSD13). Its form
is read on the made-up atlas -- the wildcard, the rooms that differ, the
names, the map string read back by a reader written here -- and on the
committed extraction the drift test holds every open map's committed module
equal to what the generator writes now, to the byte. The check reads the
file and writes nothing: a check that wrote the module first would always
find it equal, and a changed copy beside it is what shows the check sees a
change at all (LSM14).

The resources (LS-T6; LSD14, BF11): the block rule is read on the made-up
atlas against an oracle written here -- the world frame cut into blocks,
each block's forest rooms scored by a digest computed apart from the code
-- so a block cut from the map's frame, or a share of rooms in place of
one to a block, gives other rooms. One node to a block that holds a room
of the key, none in a square left out, nothing moved when a neighbour is
opened, and a node's row named by its world coordinate. On the committed
extraction the counts are the table's (`world/room_resources.py`, written
out by hand here), a spring is never more than ten steps away, and no
world block holds two nodes of a prototype across the five cells.

A room's key (FI-T2; Coast Design SH1, SH2, Fishing Decomposition FID2):
`shore` when a step leads into the sea, else its cell's biome, read over the
whole made-up frame against an oracle -- a diagonal does not count, a lake is
not the sea, and a room of the water has none. It is asked of the function
itself, since `plan` refuses a cell beside a lake before it reads a key. A
plan lays the rows of every key its rooms have, and on the five cells the
rooms the function calls `shore` are the plan's coast, which its own steps
find, and hold no row of the forest's.

The fishing grounds and the rotting logs (FI-T13; Coast Design SH4, Fishing
Decomposition FID6, FID8): the shore's one row and the forest's tenth. 52 of
each on the five cells, their split among the maps written out by hand; a
ground stands on the shore alone, and nothing else does.

The creatures (LS-T7; LSD15): the same block rule, with a table of its
own (`world.room_resources.CREATURES`), picks the rooms that spawn each
species, read against the same oracle; a den's range is every room of the
map within its steps of the den, read against a walk written here; a
room picked by two rows keeps the earlier row's, since a room has one
`spawn_wait`, and the later row's block holds none. The module
writes a spawning room's `creature_spawn` flag beside its
`spawn_creatures` and its wait, and each range's tag,
`alpha.range.<map>.<wx>.<wy>` after the den's world coordinate, on every
room of the range. On the committed extraction 4115 has 12 warrens, 3
dens and 4 roe deer rooms, each den's range 13 rooms, no two ranges sharing
a room, and none nearer the join than four steps; the five cells have 79,
25 and 31 (FI-T2; 82, 27 and 36 before the shore had a key of its own). Two
warrens are lost to an earlier row, both to the deer, each named by its
map's coordinates: (8, 10) of 4116 and (5, 6) of 4257, so a later row that
moves them is seen.

The edge nodes (LS-T8; LSD9, LSD10, LSD16): on the two cells of
`tests.grid_edge_atlas`, whose border steps, each map's edge nodes stand
on the rooms of the other cell beside its own, read against an oracle; the
module writes each in the map string with a link from every room beside it
-- two rooms into one node where the border steps -- and in
`options["edges"]`, its own (X, Y) to (X, Y, map) of the room on the
neighbour's map, worked from the neighbour's origin by LSD10. A map with no
edge node has no import, no legend and no options, so 4115's module is as
it was; an open neighbour with no map's name is refused. A module with
edge nodes imports `world.maps.legend`, which needs Django, so it is run
here with a stand-in for that module (`module_data`); the class itself
and the form on every map are `tests/test_grid_map.py`'s, the crossings in
the test database `tests/test_grid_edges.py`'s.

The peninsula (LS-T9; LSD13, Atlas QQ4): the five cells are open, so the
drift test holds five modules, and `main` prints five plans. The tests
named *alone* read 4115 with no other cell open (`ALONE`), as it was
committed before, and the committed 4115's rooms, read off its map string,
stand at the coordinates 4115 alone gave them (LSD10).

They import nothing of Evennia or Django, and are plain
`unittest.TestCase`s; they need SciPy, as the generator does:

    python3 -m unittest tests.test_atlas_maps

from the repository root.
"""

import collections
import contextlib
import hashlib
import io
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from tests import grid_edge_atlas
from tools import atlas_import, atlas_maps
from world import room_resources, seed_data
from world.maps import ROOM_OWN_DATA, alpha_north

# The made-up atlas: 12 x 12 km, so 24 x 24 rooms; points in the
# generator's frame, y growing south.
#
#     0 sea        1 sea        2 sea
#     3 sea        4 HOME       5 open-able      6 sea
#     7 wetland    8 river      9 by the lake    10 lake
#     11 sea       12 sea       13 sea
#
# Nothing lies west of the wetland, so its cell reaches past the frame's
# west edge; every other land cell lies inside the frame.
WATER = {0: (1.6, 1.3), 1: (5.2, 1.1), 2: (8.7, 1.4), 3: (1.2, 5.1), 6: (11.4, 5.0),
         10: (11.3, 9.2), 11: (3.0, 11.3), 12: (7.0, 11.4), 13: (10.5, 11.2)}
LAND = {  # id: (point, neighbours, biome, river)
    4: ((5.1, 4.9), [0, 1, 2, 3, 5, 7, 8], "forest", 0),
    5: ((8.9, 5.3), [1, 2, 4, 6, 8, 9], "forest", 0),
    7: ((2.1, 8.6), [3, 4, 8, 11], "wetland", 0),
    8: ((6.0, 8.8), [4, 5, 7, 9, 11, 12], "forest", 2),
    9: ((9.6, 8.4), [5, 6, 8, 10, 12, 13], "forest", 0),
}
LAKE = (10,)
HOME, NEIGHBOUR, WETLAND, RIVER, SHORE = 4, 5, 7, 8, 9
ROWS = 24
SQUARE = (10, 14)  # the room at the home cell's point, left out as LSD12 leaves one


def made_up_extraction():
    """An extraction in atlas_import's form, of the atlas above."""
    cells = [[i, list(p), c, 9, biome, 30, r, 12, 0, 0, 10, 20, []]
             for i, (p, c, biome, r) in sorted(LAND.items())]
    extraction = {
        "provenance": {k: None for k in atlas_import.PROVENANCE_KEYS},
        "cell_columns": list(atlas_import.CELL_COLUMNS),
        "cells": cells,
        "water_columns": list(atlas_import.WATER_COLUMNS),
        "water": [[i, list(p)] for i, p in sorted(WATER.items())],
        "rivers": [{"i": 2, "name": "Brook", "type": "River", "cells": [RIVER]}],
        "lakes": [{"i": 3, "name": "Mere", "group": "freshwater", "cells": list(LAKE)}],
        "routes": [], "burgs": [], "markers": [],
    }
    extraction["provenance"].update(height=12, width=12,
                                    settings={"distanceScale": 1, "distanceUnit": "km"})
    atlas_import.check(extraction)
    return extraction


def oracle_centre(room):
    wx, wy = room
    return ((wx + 0.5) * 0.5, (ROWS - wy - 0.5) * 0.5)


POINTS = {**WATER, **{i: v[0] for i, v in LAND.items()}}


def oracle_owner(room):
    """The nearest cell point to the room's centre, by arithmetic; a tie is an error."""
    x, y = oracle_centre(room)
    d = sorted(((px - x) ** 2 + (py - y) ** 2, i) for i, (px, py) in POINTS.items())
    assert d[0][0] != d[1][0], f"a tie at {room}"
    return d[0][1]


OWNER = {(x, y): oracle_owner((x, y)) for x in range(-3, 28) for y in range(-6, 24)}
STEPS = {"north": (0, 1), "east": (1, 0), "south": (0, -1), "west": (-1, 0)}
DIAGONALS = ((1, 1), (1, -1), (-1, 1), (-1, -1))


def oracle_rooms(cell):
    return {r for r, o in OWNER.items() if o == cell}


def oracle_coast(cell, steps=STEPS.values()):
    sea = set(WATER) - set(LAKE)
    return {(x, y) for x, y in oracle_rooms(cell)
            if any(OWNER[(x + dx, y + dy)] in sea for dx, dy in steps)}


class TestTheFrame(unittest.TestCase):
    """LSD3: one frame, X east and Y north, a room's centre deciding."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())

    def test_the_frame_is_read_from_the_provenance(self):
        self.assertEqual((self.atlas.columns, self.atlas.rows), (24, ROWS))

    def test_a_rooms_centre(self):
        self.assertEqual(atlas_maps.centre(self.atlas, (0, 0)), (0.25, 11.75))
        self.assertEqual(atlas_maps.centre(self.atlas, (23, 23)), (11.75, 0.25))

    def test_north_is_up(self):
        """The sea cells 0-2 lie at the atlas's top; their rooms are the world's north."""
        self.assertEqual(atlas_maps.room_at(self.atlas, (5.1, 4.9)), SQUARE)
        self.assertEqual(atlas_maps.owner(self.atlas, (10, 23)), 1)
        self.assertEqual(atlas_maps.owner(self.atlas, (12, 5)), RIVER)

    def test_every_room_is_the_nearest_cells(self):
        frame = [(x, y) for x in range(24) for y in range(ROWS)]
        self.assertEqual(atlas_maps.owners(self.atlas, frame), [OWNER[r] for r in frame])

    def test_a_cells_rooms(self):
        for cell in (HOME, NEIGHBOUR, SHORE):
            self.assertEqual(atlas_maps.rooms(self.atlas, cell), oracle_rooms(cell), cell)
        self.assertGreater(len(oracle_rooms(HOME)), 50)

    def test_a_cell_past_the_frames_edge_raises(self):
        self.assertTrue(any(x < 0 for x, _ in oracle_rooms(WETLAND)))
        with self.assertRaises(atlas_maps.OffTheAtlas):
            atlas_maps.rooms(self.atlas, WETLAND)


# The made-up table: small sides, so the small atlas has several blocks.
TABLE = {"forest": (("spring", 4), ("tree", 3))}
# (creature prototype, block's side, count, spawn_wait, range in steps)
CREATURE_TABLE = {"forest": (("wolf", 6, 1, 600, 2), ("rabbit", 3, 2, None, 0))}
FRAME = range(ROWS)  # the made-up frame is 24 x 24 rooms
# FI-T2: every room of the frame to its key, None for a room of the water.
KEYS = {(x, y): None if o in WATER
        else "shore" if any(OWNER[(x + dx, y + dy)] in set(WATER) - set(LAKE)
                            for dx, dy in STEPS.values())
        else LAND[o][2]
        for (x, y), o in OWNER.items() if x in FRAME and y in FRAME}
FOREST = {r for r, key in KEYS.items() if key == "forest"}
SEASIDE = {r for r, key in KEYS.items() if key == "shore"}


def oracle_digest(*parts):
    """Eight bytes of blake2b over each part as `<length>:<utf-8 bytes>`."""
    key = b"".join(b"%d:" % len(str(p).encode()) + str(p).encode() for p in parts)
    return hashlib.blake2b(key, digest_size=8).digest()


def oracle_offset(prototype, side):
    return tuple(int.from_bytes(oracle_digest(prototype, a), "big") % side for a in "xy")


def oracle_block(room, prototype, side):
    ox, oy = oracle_offset(prototype, side)
    return ((room[0] + ox) // side, (room[1] + oy) // side)


def oracle_picks(prototype, side, candidates):
    """In each block of the world frame, the candidate with the highest digest."""
    best = {}
    for room in sorted(candidates):
        block, score = oracle_block(room, prototype, side), oracle_digest(*room, prototype)
        if block not in best or score > best[block][0]:
            best[block] = (score, room)
    return {room for _, room in best.values()}


def oracle_within(room, rooms, steps):
    """The rooms of `rooms` within `steps` walked steps of `room`, by a plain walk."""
    reached, edge = {room}, {room}
    for _ in range(steps):
        edge = {(x + dx, y + dy) for x, y in edge for dx, dy in STEPS.values()} & rooms - reached
        reached |= edge
    return reached


class TestTheCell(unittest.TestCase):
    """LSD4-LSD8, LSD10, LSD12 on the made-up atlas."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())
        self.alone = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"})
        self.beside = atlas_maps.plan(self.atlas, HOME, {HOME, NEIGHBOUR}, {SQUARE: "settlement"})

    def test_a_square_left_out_has_no_room(self):
        self.assertEqual(self.alone.rooms, oracle_rooms(HOME) - {SQUARE})

    def test_coast_is_a_step_into_the_sea_and_not_a_diagonal(self):
        self.assertEqual(self.alone.coast, oracle_coast(HOME))
        # The made-up atlas has rooms whose only sea is a diagonal away.
        self.assertTrue(oracle_coast(HOME, (*STEPS.values(), *DIAGONALS)) - oracle_coast(HOME))

    def test_each_refusal_states_its_kind(self):
        expected = {}
        for x, y in oracle_rooms(HOME) - {SQUARE}:
            for direction, (dx, dy) in STEPS.items():
                there = (x + dx, y + dy)
                n = OWNER[there]
                kind = ("settlement" if there == SQUARE else None if n == HOME
                        else "sea" if n in WATER else LAND[n][2])
                if kind:
                    expected.setdefault((x, y), {})[direction] = kind
        self.assertEqual(self.alone.refused, expected)
        kinds = {k for ways in expected.values() for k in ways.values()}
        self.assertEqual(kinds, {"sea", "wetland", "forest", "settlement"})

    def test_the_square_left_outs_neighbours_state_its_kind(self):
        x, y = SQUARE
        self.assertEqual(
            {r: ways for r, ways in self.alone.refused.items() if "settlement" in ways.values()},
            {(x, y + 1): {"south": "settlement"}, (x, y - 1): {"north": "settlement"},
             (x + 1, y): {"west": "settlement"}, (x - 1, y): {"east": "settlement"}})

    def test_a_joined_side_states_no_reason_and_names_its_room(self):
        x, y = SQUARE
        joined = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"},
                                 {(SQUARE, "north")})
        self.assertEqual(joined.joins, {(x, y + 1): "south"})
        self.assertEqual(
            {r: ways for r, ways in joined.refused.items() if "settlement" in ways.values()},
            {(x, y - 1): {"north": "settlement"},
             (x + 1, y): {"west": "settlement"}, (x - 1, y): {"east": "settlement"}})
        self.assertNotIn("south", joined.refused.get((x, y + 1), {}))
        self.assertEqual((joined.rooms, joined.coast, joined.origin),
                         (self.alone.rooms, self.alone.coast, self.alone.origin))

    def test_no_join_names_no_room(self):
        self.assertEqual(self.alone.joins, {})

    def test_a_join_on_a_square_not_left_out_raises(self):
        with self.assertRaises(ValueError):
            atlas_maps.plan(self.atlas, HOME, {HOME}, {}, {(SQUARE, "north")})

    def test_a_cell_alone_has_no_edge_node(self):
        self.assertEqual(self.alone.edges, {})
        self.assertIn("forest", {k for r, ways in self.alone.refused.items()
                                 for k in ways.values() if OWNER[r] == HOME})

    def test_an_open_neighbour_gives_edge_nodes_on_its_rooms(self):
        expected = {(x + dx, y + dy): NEIGHBOUR
                    for x, y in oracle_rooms(HOME) for dx, dy in STEPS.values()
                    if OWNER[(x + dx, y + dy)] == NEIGHBOUR}
        self.assertTrue(expected)
        self.assertEqual(self.beside.edges, expected)
        refused_toward = {(x + STEPS[d][0], y + STEPS[d][1])
                          for (x, y), ways in self.beside.refused.items() for d in ways}
        self.assertFalse(refused_toward & set(expected))

    def test_each_edge_node_has_one_back(self):
        back = atlas_maps.plan(self.atlas, NEIGHBOUR, {HOME, NEIGHBOUR}, {SQUARE: "settlement"})
        for node in self.beside.edges:
            self.assertTrue(any((node[0] + dx, node[1] + dy) in back.edges
                                for dx, dy in STEPS.values()), node)
        self.assertTrue(all(cell == HOME for cell in back.edges.values()))

    def test_the_origin(self):
        x0 = min(x for x, _ in self.alone.rooms)
        y0 = min(y for _, y in self.alone.rooms)
        self.assertEqual(self.alone.origin, (x0 - 1, y0 - 1))

    def test_the_origin_stands_still_when_a_neighbour_is_opened(self):
        self.assertEqual(self.beside.origin, self.alone.origin)
        self.assertEqual(self.beside.rooms, self.alone.rooms)
        self.assertTrue(all(x >= self.beside.origin[0] and y >= self.beside.origin[1]
                            for x, y in self.beside.edges))

    def test_a_river_cell_raises_naming_the_backlog_entry(self):
        with self.assertRaises(atlas_maps.NotYetBuilt) as caught:
            atlas_maps.plan(self.atlas, RIVER)
        self.assertIn("Rivers and lake shores on a generated map", str(caught.exception))

    def test_a_lakes_neighbour_raises_naming_the_backlog_entry(self):
        with self.assertRaises(atlas_maps.NotYetBuilt) as caught:
            atlas_maps.plan(self.atlas, SHORE)
        self.assertIn("Rivers and lake shores on a generated map", str(caught.exception))
        self.assertIn("[10]", str(caught.exception))


class TestTheKey(unittest.TestCase):
    """SH1, SH2, FID2 on the made-up atlas: a room's key by its own step into the sea."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())

    def keys(self, rooms):
        rooms = sorted(rooms)
        return dict(zip(rooms, atlas_maps.room_keys(self.atlas, rooms), strict=True))

    def test_every_room_of_the_frame_has_the_oracles_key(self):
        self.assertEqual(set(KEYS.values()), {None, "forest", "wetland", "shore"})  # vacuity guard
        # A shore of the wetland is a shore too: one key for every land.
        self.assertTrue(SEASIDE & oracle_rooms(WETLAND))
        self.assertEqual(self.keys(KEYS), KEYS)

    def test_a_room_with_the_sea_only_diagonally_beside_it_is_not_shore(self):
        beside = oracle_coast(HOME)
        diagonal = oracle_coast(HOME, DIAGONALS) - beside
        self.assertTrue(beside and diagonal)  # vacuity guard
        self.assertEqual(set(self.keys(beside).values()), {"shore"})
        self.assertEqual(set(self.keys(diagonal).values()), {"forest"})

    def test_a_lake_is_not_the_sea(self):
        # Asked of the function: `plan` raises for this cell before it reads a key.
        by_lake = {(x, y) for x, y in oracle_rooms(SHORE)
                   if any(OWNER[(x + dx, y + dy)] in LAKE for dx, dy in STEPS.values())}
        by_lake -= oracle_coast(SHORE)
        self.assertTrue(by_lake)  # vacuity guard
        self.assertEqual(set(self.keys(by_lake).values()), {"forest"})

    def test_no_rooms_have_no_keys(self):
        self.assertEqual(atlas_maps.room_keys(self.atlas, []), [])

    def test_a_plans_keys_are_its_rooms_and_its_shore_is_its_coast(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"})
        self.assertEqual(plan.keys, {room: KEYS[room] for room in plan.rooms})
        self.assertEqual({r for r, key in plan.keys.items() if key == "shore"}, plan.coast)


class TestTheNodes(unittest.TestCase):
    """LSD14 on the made-up atlas: one node to a block of the world frame."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())
        self.left_out = {SQUARE: "settlement"}
        self.alone = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, resources=TABLE)
        self.beside = atlas_maps.plan(self.atlas, HOME, {HOME, NEIGHBOUR}, self.left_out,
                                      resources=TABLE)

    def test_a_cells_nodes_are_the_oracles(self):
        own = oracle_rooms(HOME) - {SQUARE}
        expected = sorted((room, prototype) for prototype, side in TABLE["forest"]
                          for room in oracle_picks(prototype, side, FOREST - {SQUARE}) & own)
        self.assertTrue(expected)  # vacuity guard
        self.assertEqual(list(self.alone.nodes), expected)

    def test_each_key_among_the_rooms_has_its_own_rows_laid(self):
        # FI-T2: a cell with a shore has two keys, and no row of the one
        # stands on a room of the other.
        own = oracle_rooms(HOME) - {SQUARE}
        table = {**TABLE, "shore": (("weed", 4),)}
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, resources=table)
        weed = {room for room, prototype in plan.nodes if prototype == "weed"}
        self.assertTrue(weed)  # vacuity guard
        self.assertEqual(weed, oracle_picks("weed", 4, SEASIDE) & own)
        self.assertEqual([n for n in plan.nodes if n[1] != "weed"], list(self.alone.nodes))
        self.assertFalse({room for room, _ in self.alone.nodes} & SEASIDE)

    def test_one_node_to_each_block_that_holds_a_room_of_the_key(self):
        for prototype, side in TABLE["forest"]:
            with self.subTest(prototype=prototype):
                picked = atlas_maps.block_rooms(self.atlas, "forest", prototype, side, FOREST)
                blocks = collections.Counter(oracle_block(r, prototype, side) for r in picked)
                self.assertEqual(set(blocks),
                                 {oracle_block(r, prototype, side) for r in FOREST})
                self.assertEqual(set(blocks.values()), {1})

    def test_a_block_with_no_room_of_the_key_holds_none(self):
        self.assertEqual(atlas_maps.block_rooms(self.atlas, "wetland", "spring", 4,
                                                oracle_rooms(HOME)), frozenset())

    def test_the_same_rooms_at_every_run(self):
        again = atlas_maps.plan(atlas_maps.load(made_up_extraction()), HOME, {HOME},
                                self.left_out, resources=TABLE)
        self.assertEqual(again.nodes, self.alone.nodes)

    def test_none_in_a_square_left_out(self):
        bare = atlas_maps.plan(self.atlas, HOME, {HOME}, {}, resources=TABLE)
        picked = sorted(room for room, _ in bare.nodes)
        self.assertTrue(picked)  # vacuity guard
        square = picked[0]
        out = atlas_maps.plan(self.atlas, HOME, {HOME}, {square: "settlement"}, resources=TABLE)
        self.assertNotIn(square, {room for room, _ in out.nodes})

    def test_nothing_moves_when_a_neighbour_is_opened(self):
        self.assertTrue(self.beside.edges)  # receipt: the neighbour is open
        self.assertEqual(self.beside.nodes, self.alone.nodes)

    def test_at_most_one_node_of_a_prototype_to_a_room(self):
        self.assertEqual(len(set(self.alone.nodes)), len(self.alone.nodes))
        for key, rows in room_resources.RESOURCES.items():
            with self.subTest(key=key):
                prototypes = [prototype for prototype, _ in rows]
                self.assertEqual(len(prototypes), len(set(prototypes)))

    def test_a_key_with_no_row_holds_no_node(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, resources={})
        self.assertEqual(plan.nodes, ())

    def test_the_table_is_read_by_default(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out)
        for key in ("forest", "shore"):
            with self.subTest(key=key):
                laid = {p for room, p in plan.nodes if plan.keys[room] == key}
                self.assertTrue(laid)  # vacuity guard
                self.assertLessEqual(laid, {p for p, _ in room_resources.RESOURCES.get(key, ())})


class TestTheCreatures(unittest.TestCase):
    """LSD15 on the made-up atlas: the block rule for each species, and a den's range."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())
        self.left_out = {SQUARE: "settlement"}
        self.alone = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out,
                                     creatures=CREATURE_TABLE)
        self.own = oracle_rooms(HOME) - {SQUARE}

    def test_each_species_rooms_are_the_oracles_with_count_and_wait(self):
        expected, taken = [], set()
        for prototype, side, count, wait, _ in CREATURE_TABLE["forest"]:
            picks = oracle_picks(prototype, side, FOREST - {SQUARE}) & self.own - taken
            expected += [(room, prototype, count, wait) for room in picks]
            taken |= picks
        expected.sort()
        self.assertEqual({p for _, p, _, _ in expected}, {"rabbit", "wolf"})  # vacuity guard
        self.assertEqual(list(self.alone.creatures), expected)

    def test_each_key_among_the_rooms_has_its_own_creatures(self):
        table = {**CREATURE_TABLE, "shore": (("seal", 4, 1, None, 0),)}
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, creatures=table)
        seals = {room for room, prototype, _, _ in plan.creatures if prototype == "seal"}
        self.assertTrue(seals)  # vacuity guard
        self.assertEqual(seals, oracle_picks("seal", 4, SEASIDE) & self.own)
        self.assertEqual([c for c in plan.creatures if c[1] != "seal"], list(self.alone.creatures))
        self.assertFalse({room for room, *_ in self.alone.creatures} & SEASIDE)

    def test_a_dens_range_is_every_room_within_its_steps(self):
        dens = [room for room, prototype, _, _ in self.alone.creatures if prototype == "wolf"]
        self.assertTrue(dens)  # vacuity guard
        self.assertEqual(set(self.alone.ranges), set(dens))
        for den in dens:
            with self.subTest(den=den):
                self.assertEqual(self.alone.ranges[den], oracle_within(den, self.own, 2))
                self.assertGreater(len(self.alone.ranges[den]), 5)  # two steps, not one

    def test_a_species_with_no_steps_has_no_range(self):
        warrens = {room for room, prototype, _, _ in self.alone.creatures if prototype == "rabbit"}
        self.assertTrue(warrens)  # vacuity guard
        self.assertFalse(warrens & set(self.alone.ranges))

    def test_none_in_a_square_left_out(self):
        bare = atlas_maps.plan(self.atlas, HOME, {HOME}, {}, creatures=CREATURE_TABLE)
        picked = sorted(room for room, *_ in bare.creatures)
        self.assertTrue(picked)  # vacuity guard
        out = atlas_maps.plan(self.atlas, HOME, {HOME}, {picked[0]: "settlement"},
                              creatures=CREATURE_TABLE)
        self.assertNotIn(picked[0], {room for room, *_ in out.creatures})
        self.assertFalse(any(picked[0] in rooms for rooms in out.ranges.values()))

    def test_nothing_moves_when_a_neighbour_is_opened(self):
        beside = atlas_maps.plan(self.atlas, HOME, {HOME, NEIGHBOUR}, self.left_out,
                                 creatures=CREATURE_TABLE)
        self.assertTrue(beside.edges)  # receipt: the neighbour is open
        self.assertEqual((beside.creatures, beside.ranges), (self.alone.creatures, self.alone.ranges))

    def test_a_room_picked_twice_keeps_the_earlier_rows_creature(self):
        every_room = {"forest": (("wolf", 1, 1, 600, 1), ("rabbit", 1, 1, None, 0))}
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, creatures=every_room)
        self.assertEqual({p for _, p, _, _ in plan.creatures}, {"wolf"})
        self.assertEqual({room for room, *_ in plan.creatures}, self.own & FOREST)

    def test_a_key_with_no_row_holds_no_creature(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out, creatures={})
        self.assertEqual((plan.creatures, plan.ranges), ((), {}))

    def test_the_table_is_read_by_default(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, self.left_out)
        self.assertEqual({p for _, p, _, _ in plan.creatures},
                         {row[0] for row in room_resources.CREATURES["forest"]})


class TestTheNames(unittest.TestCase):
    """LSD13: a map's name finds its cell by the point."""

    def test_a_point_finds_its_cell(self):
        atlas = atlas_maps.load(made_up_extraction())
        self.assertEqual(atlas_maps.cell_for(atlas, (5.1, 4.9)), HOME)

    def test_a_point_that_finds_no_land_cell_raises(self):
        atlas = atlas_maps.load(made_up_extraction())
        for point in ((5.1, 4.95), WATER[0]):
            with self.assertRaises(atlas_maps.UnknownMap):
                atlas_maps.cell_for(atlas, point)

    def test_the_kinds_are_not_biome_keys(self):
        keys = set(atlas_import.BIOME_KEYS.values())
        self.assertNotIn(atlas_maps.SEA, keys)
        self.assertFalse(set(atlas_maps.LEFT_OUT.values()) & (keys | {atlas_maps.SEA}))
        self.assertLessEqual(set(atlas_maps.OPEN), set(atlas_maps.MAPS))


# 4115 with no other cell open, as it was committed before LS-T9: what the
# tests named "alone" read, so that they do not become the five against the
# five once `atlas_maps.OPEN` holds the peninsula.
ALONE = ("knagoz_4115",)


class TestTheCommittedExtraction(unittest.TestCase):
    """The peninsula, as the decomposition measured it (§4; Appendices A-C)."""

    COUNTS = {"knagoz_4114": 579, "knagoz_4115": 405, "knagoz_4116": 436,
              "knagoz_4117": 540, "knagoz_4257": 417}

    @classmethod
    def setUpClass(cls):
        cls.atlas = atlas_maps.load(atlas_import.read(atlas_maps.EXTRACTION))
        cls.five = {name: atlas_maps.plan_map(cls.atlas, name, open_maps=tuple(atlas_maps.MAPS))
                    for name in atlas_maps.MAPS}

    def test_the_frame(self):
        self.assertEqual((self.atlas.columns, self.atlas.rows), (3840, 2160))

    def test_every_name_finds_a_land_cell_of_its_own(self):
        cells = [atlas_maps.cell_for(self.atlas, p) for p in atlas_maps.MAPS.values()]
        self.assertEqual(len(set(cells)), 5)
        self.assertTrue(all(c in self.atlas.land for c in cells))

    def test_each_cells_rooms(self):
        for name, count in self.COUNTS.items():
            cell = atlas_maps.cell_for(self.atlas, atlas_maps.MAPS[name])
            self.assertEqual(len(atlas_maps.rooms(self.atlas, cell)), count, name)

    def test_the_square_left_out_is_4115s_point(self):
        cell = atlas_maps.cell_for(self.atlas, atlas_maps.MAPS["knagoz_4115"])
        self.assertEqual(list(atlas_maps.LEFT_OUT),
                         [atlas_maps.room_at(self.atlas, self.atlas.land[cell]["p"])])
        self.assertEqual(len(atlas_maps.plan_map(self.atlas, "knagoz_4115").rooms), 404)

    def test_the_peninsula(self):
        self.assertEqual(sum(len(p.rooms) for p in self.five.values()), 2376)
        self.assertEqual(sum(len(p.coast) for p in self.five.values()), 152)
        rooms = [r for p in self.five.values() for r in p.rooms]
        xs, ys = [x for x, _ in rooms], [y for _, y in rooms]
        self.assertEqual((min(xs), max(xs), min(ys), max(ys)), (2209, 2287, 961, 1007))

    def test_4115_alone(self):
        alone = atlas_maps.plan_map(self.atlas, "knagoz_4115", open_maps=ALONE)
        self.assertEqual(alone.edges, {})
        self.assertEqual(alone.joins, {(2249, 990): "south"})
        self.assertEqual(alone.origin, (2235, 981))
        self.assertEqual(self.five["knagoz_4115"].origin, alone.origin)
        kinds = {k for ways in alone.refused.values() for k in ways.values()}
        self.assertEqual(kinds, {"forest", "sea", "settlement"})

    def test_the_five_open_have_edges_and_state_only_the_sea_the_bog_and_the_square(self):
        self.assertEqual({n: len(p.edges) for n, p in self.five.items()},
                         {"knagoz_4114": 32, "knagoz_4115": 56, "knagoz_4116": 55,
                          "knagoz_4117": 34, "knagoz_4257": 36})
        kinds = {k for p in self.five.values() for ways in p.refused.values()
                 for k in ways.values()}
        self.assertEqual(kinds, {"sea", "wetland", "settlement"})

    def test_the_functions_shore_is_the_plans_coast_on_the_five(self):
        # FID2: `coast` is found by the plan's steps, the key by the function.
        shore = 0
        for name, plan in self.five.items():
            rooms = sorted(plan.rooms)
            keys = dict(zip(rooms, atlas_maps.room_keys(self.atlas, rooms), strict=True))
            with self.subTest(map=name):
                self.assertEqual(plan.keys, keys)
                self.assertEqual({r for r, key in keys.items() if key == "shore"}, plan.coast)
                self.assertEqual(set(keys.values()), {"forest", "shore"})
            shore += list(keys.values()).count("shore")
        self.assertEqual(shore, 152)

    def test_no_forest_row_stands_on_a_shore_room(self):
        # SH4: the shore holds the fishing ground and nothing else, and no
        # ground stands anywhere but there.
        for name, plan in self.five.items():
            with self.subTest(map=name):
                self.assertEqual({p for room, p in plan.nodes if room in plan.coast},
                                 {"fishing_ground"})
                self.assertNotIn("fishing_ground",
                                 {p for room, p in plan.nodes if room not in plan.coast})
                self.assertFalse({room for room, *_ in plan.creatures} & plan.coast)

    # The table's figures (world/room_resources.py), written out by hand:
    # a prototype's nodes in cell 4115 and on the peninsula (LS-T6's STOPP 0;
    # FI-T2, the shore's 152 rooms no longer the forest's; FI-T13, the ground
    # and the log).
    NODES = {"spring": (5, 50), "tree": (27, 161), "stick_deadfall": (26, 162),
             "fiber_plant": (17, 110), "berry_bush": (18, 111), "stone_outcrop": (8, 50),
             "flint_scatter": (8, 50), "gourd_vine": (7, 50), "clay_bank": (5, 36),
             "rotting_log": (9, 52), "fishing_ground": (7, 52)}

    def test_each_prototypes_nodes_in_4115_and_on_the_peninsula(self):
        here = collections.Counter(p for _, p in self.five["knagoz_4115"].nodes)
        everywhere = collections.Counter(p for plan in self.five.values() for _, p in plan.nodes)
        self.assertEqual({p: (here[p], everywhere[p]) for p in everywhere}, self.NODES)
        self.assertEqual((sum(here.values()), sum(everywhere.values())), (137, 884))

    def test_the_grounds_and_the_logs_on_each_map(self):
        # FI-T13: (grounds, logs), written by hand (Fishing Decomposition §3).
        split = {}
        for name, plan in self.five.items():
            count = collections.Counter(p for _, p in plan.nodes)
            split[name] = (count["fishing_ground"], count["rotting_log"])
        self.assertEqual(split, {"knagoz_4114": (8, 14), "knagoz_4115": (7, 9),
                                 "knagoz_4116": (8, 9), "knagoz_4117": (16, 13),
                                 "knagoz_4257": (13, 7)})

    def test_4115_alone_has_the_nodes_it_has_among_the_five(self):
        alone = atlas_maps.plan_map(self.atlas, "knagoz_4115", open_maps=ALONE)
        self.assertEqual(alone.nodes, self.five["knagoz_4115"].nodes)

    def test_a_spring_is_never_more_than_ten_steps_away(self):
        rooms = set().union(*(plan.rooms for plan in self.five.values()))
        springs = [room for plan in self.five.values() for room, p in plan.nodes if p == "spring"]
        steps = {room: 0 for room in springs}
        queue = collections.deque(springs)
        while queue:
            x, y = queue.popleft()
            for dx, dy in STEPS.values():
                there = (x + dx, y + dy)
                if there in rooms and there not in steps:
                    steps[there] = steps[(x, y)] + 1
                    queue.append(there)
        self.assertEqual(set(steps), rooms)
        self.assertEqual(max(steps.values()), 10)

    def test_no_world_block_holds_two_nodes_of_a_prototype_across_the_five(self):
        sides = dict(row for rows in room_resources.RESOURCES.values() for row in rows)
        blocks = collections.Counter((p, oracle_block(room, p, sides[p]))
                                     for plan in self.five.values() for room, p in plan.nodes)
        self.assertEqual(set(blocks.values()), {1})

    def test_the_creatures_in_4115_and_on_the_peninsula(self):
        here = collections.Counter(p for _, p, _, _ in self.five["knagoz_4115"].creatures)
        everywhere = collections.Counter(p for plan in self.five.values()
                                         for _, p, _, _ in plan.creatures)
        self.assertEqual({p: (here[p], everywhere[p]) for p in everywhere},
                         {"rabbit": (12, 79), "wolf": (3, 25), "roe_deer": (4, 31)})
        self.assertEqual({(p, c, w) for plan in self.five.values() for _, p, c, w in plan.creatures},
                         {("rabbit", 2, None), ("wolf", 1, 21600), ("roe_deer", 1, 1800)})

    def test_the_warrens_an_earlier_row_took(self):
        # The rabbit's own blocks (a side of 6) whose room another row holds,
        # by the map's coordinates: two, both to the roe deer.
        taken = {}
        for name, plan in self.five.items():
            held = {room: (p, c, w) for room, p, c, w in plan.creatures}
            ox, oy = plan.origin
            for room in atlas_maps.block_rooms(self.atlas, "forest", "rabbit", 6, plan.rooms,
                                               atlas_maps.LEFT_OUT):
                if held.get(room, ("rabbit",))[0] != "rabbit":
                    taken[(name, room[0] - ox, room[1] - oy)] = held[room]
        self.assertEqual(taken, {("knagoz_4116", 8, 10): ("roe_deer", 1, 1800),
                                 ("knagoz_4257", 5, 6): ("roe_deer", 1, 1800)})

    def test_4115_alone_has_the_creatures_it_has_among_the_five(self):
        alone = atlas_maps.plan_map(self.atlas, "knagoz_4115", open_maps=ALONE)
        five = self.five["knagoz_4115"]
        self.assertEqual((alone.creatures, alone.ranges), (five.creatures, five.ranges))

    def test_4115s_dens_their_ranges_and_the_join(self):
        plan = self.five["knagoz_4115"]
        self.assertEqual(sorted(plan.ranges),
                         [(2246, 999), (2249, 996), (2257, 988)])
        self.assertEqual({len(rooms) for rooms in plan.ranges.values()}, {13})
        shared = collections.Counter(room for rooms in plan.ranges.values() for room in rooms)
        self.assertEqual(set(shared.values()), {1})
        join = next(iter(plan.joins))
        steps = oracle_within(join, set(plan.rooms), 3)
        self.assertFalse(steps & set(shared))
        self.assertTrue(oracle_within(join, set(plan.rooms), 4) & set(shared))

    def test_no_room_holds_two_species_across_the_five(self):
        for name, plan in self.five.items():
            with self.subTest(map=name):
                rooms = [room for room, *_ in plan.creatures]
                self.assertEqual(len(rooms), len(set(rooms)))

    def test_main_prints_the_open_maps(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(atlas_maps.main([]), 0)
        self.assertEqual(out.getvalue().splitlines(), [
            "knagoz_4114: cell 4114, 579 rooms, 25 coast, 55 refusing (sea, wetland),"
            " 32 edge nodes, origin (2208, 970)",
            "knagoz_4115: cell 4115, 404 rooms, 25 coast, 28 refusing (sea, settlement),"
            " 56 edge nodes, origin (2235, 981)",
            "knagoz_4116: cell 4116, 436 rooms, 23 coast, 23 refusing (sea),"
            " 55 edge nodes, origin (2231, 964)",
            "knagoz_4117: cell 4117, 540 rooms, 42 coast, 42 refusing (sea),"
            " 34 edge nodes, origin (2260, 979)",
            "knagoz_4257: cell 4257, 417 rooms, 37 coast, 37 refusing (sea),"
            " 36 edge nodes, origin (2254, 960)"])


def read_map(text):
    """The rooms and links of a map string, read back by hand (not by the contrib)."""
    lines = text.split("\n")
    marks = [i for i, line in enumerate(lines) if line.startswith(" + ")]
    top, bottom = marks[0] + 2, marks[1] - 2   # the rows between the blank lines
    rows = lines[top:bottom + 1][::-1]         # bottom up: rows[2 * Y] holds Y's rooms
    rooms, east, north = set(), set(), set()
    for r, line in enumerate(rows):
        for c, ch in enumerate(line[3:]):
            if ch == "#":
                rooms.add((c // 2, r // 2))
            elif ch == "-":
                east.add(((c - 1) // 2, r // 2))
            elif ch == "|":
                north.add((c // 2, (r - 1) // 2))
    return rooms, east, north


class StandInEdgeNode:
    """Stands for `world.maps.legend.EdgeNode`, which imports the contrib and so Django."""


def module_data(text):
    """The names a module's text binds: it is plain data, and run as such.

    A map with edge nodes imports `world.maps.legend`; a stand-in module is
    found there while the text runs, and nothing else is imported.
    """
    namespace = {}
    legend = types.ModuleType("world.maps.legend")
    legend.EdgeNode = StandInEdgeNode
    with mock.patch.dict(sys.modules, {"world.maps.legend": legend}):
        exec(compile(text, "<map module>", "exec"), namespace)
    return namespace


def read_edge_nodes(text):
    """The edge nodes of a map string, read back by hand as `read_map` reads rooms."""
    lines = text.split("\n")
    marks = [i for i, line in enumerate(lines) if line.startswith(" + ")]
    rows = lines[marks[0] + 2:marks[1] - 1][::-1]
    return {(c // 2, r // 2) for r, line in enumerate(rows)
            for c, ch in enumerate(line[3:]) if ch == "E"}


class TestTheModule(unittest.TestCase):
    """LS-T4: one cell's plan written as a module, on the made-up atlas."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())
        # The rooms that differ by coast and refusal alone; the creatures' are read below.
        self.plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"},
                                    creatures={})
        self.text = atlas_maps.source(self.atlas, "made_up_4", self.plan)
        self.data = module_data(self.text)
        ox, oy = self.plan.origin
        self.local = {(x - ox, y - oy): (x, y) for x, y in self.plan.rooms}

    def test_the_wildcard_states_every_field_in_its_order(self):
        self.assertEqual(tuple(key for key, _ in atlas_maps.DEFAULTS), ROOM_OWN_DATA)
        attrs = self.data["ROOM"]["attrs"]
        self.assertEqual(tuple(a[0] for a in attrs), ROOM_OWN_DATA)
        self.assertTrue(all(a[2:] == (None, "") for a in attrs))

    def test_the_wildcard_states_the_cells_facts_and_an_empty_desc(self):
        room = self.data["ROOM"]
        values = {a[0]: a[1] for a in room["attrs"]}
        self.assertEqual((values["biome"], values["atlas_cell"], values["height"]),
                         ("forest", HOME, 30))
        self.assertEqual(room["desc"], "")
        self.assertEqual((room["prototype_parent"], room["key"]), ("xyz_room", "Forest"))
        defaults = dict(atlas_maps.DEFAULTS)
        for key in set(ROOM_OWN_DATA) - {"biome", "atlas_cell", "height"}:
            self.assertEqual(values[key], defaults[key], key)

    def test_only_a_room_that_differs_has_a_prototype(self):
        prototypes = self.data["PROTOTYPES"]
        self.assertIs(prototypes[("*", "*")], self.data["ROOM"])
        differs = {here for here, room in self.local.items()
                   if room in self.plan.coast or room in self.plan.refused}
        self.assertEqual(set(prototypes) - {("*", "*")}, differs)
        self.assertTrue(differs and differs < set(self.local))   # vacuity guard

    def test_a_coast_room_is_a_shore_and_a_refusal_is_the_plans(self):
        coast = 0
        for here, own in self.data["PROTOTYPES"].items():
            if here == ("*", "*"):
                continue
            room = self.local[here]
            attrs = {a[0]: a[1] for a in own["attrs"]}
            with self.subTest(room=here):
                self.assertIs(own["prototype_parent"], self.data["ROOM"])
                if room in self.plan.coast:
                    coast += 1
                    self.assertEqual(own["key"], "Shore")
                    self.assertIs(attrs.pop("coast"), True)
                    self.assertEqual(attrs.pop("biome"), "shore")
                else:
                    self.assertNotIn("key", own)
                self.assertEqual(attrs, {"refused": self.plan.refused[room]})
        self.assertEqual(coast, len(self.plan.coast))
        self.assertTrue(coast)   # vacuity guard

    def test_the_map_string_draws_each_room_and_each_link(self):
        rooms, east, north = read_map(self.data["MAP"])
        self.assertEqual(rooms, set(self.local))
        self.assertEqual(east, {(x, y) for x, y in rooms if (x + 1, y) in rooms})
        self.assertEqual(north, {(x, y) for x, y in rooms if (x, y + 1) in rooms})
        self.assertEqual(min(x for x, _ in rooms), 1)   # LSD10's margin of one
        self.assertEqual(min(y for _, y in rooms), 1)

    def test_the_map_data_binds_the_name(self):
        self.assertEqual(self.data["XYMAP_DATA"], {
            "zcoord": "made_up_4", "map": self.data["MAP"], "prototypes": self.data["PROTOTYPES"]})

    def test_the_same_plan_in_another_order_gives_the_same_bytes(self):
        shuffled = self.plan._replace(
            rooms=frozenset(sorted(self.plan.rooms, reverse=True)),
            refused=dict(reversed(list(self.plan.refused.items()))))
        self.assertEqual(atlas_maps.source(self.atlas, "made_up_4", shuffled), self.text)

    def test_a_biome_with_no_name_raises(self):
        for missing in ("forest", "shore"):
            names = {key: name for key, name in atlas_maps.NAMES.items() if key != missing}
            with self.subTest(missing=missing), mock.patch.object(atlas_maps, "NAMES", names):
                with self.assertRaisesRegex(atlas_maps.Unnamed, missing):
                    atlas_maps.source(self.atlas, "made_up_4", self.plan)

    def test_an_open_neighbour_with_no_maps_name_is_refused(self):
        beside = atlas_maps.plan(self.atlas, HOME, {HOME, NEIGHBOUR}, {SQUARE: "settlement"})
        self.assertTrue(beside.edges)   # vacuity guard
        with self.assertRaises(atlas_maps.UnknownMap):
            atlas_maps.source(self.atlas, "made_up_4", beside, names={HOME: "made_up_4"})

    def test_the_rows_name_each_node_by_its_world_coordinate(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"}, resources=TABLE)
        data = module_data(atlas_maps.source(self.atlas, "made_up_4", plan))
        ox, oy = plan.origin
        self.assertTrue(plan.nodes)  # vacuity guard
        self.assertEqual(data["GRID_NODES"], tuple(
            {"seed_id": f"alpha.node.made_up_4.{x}.{y}.{p}",
             "room": (x - ox, y - oy, "made_up_4"), "prototype": p}
            for (x, y), p in plan.nodes))

    def test_a_row_stands_on_a_room_of_the_map(self):
        rooms, _, _ = read_map(self.data["MAP"])
        for row in self.data["GRID_NODES"]:
            with self.subTest(node=row["seed_id"]):
                self.assertIn(row["room"][:2], rooms)

    def test_a_cell_with_no_node_writes_an_empty_table(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"}, resources={})
        data = module_data(atlas_maps.source(self.atlas, "made_up_4", plan))
        self.assertEqual(data["GRID_NODES"], ())
        self.assertNotIn("GRID_NODES", data["XYMAP_DATA"])

    def test_a_spawning_room_states_its_flag_creatures_and_wait(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"},
                               creatures=CREATURE_TABLE)
        data = module_data(atlas_maps.source(self.atlas, "made_up_4", plan))
        ox, oy = plan.origin
        self.assertTrue(plan.creatures)  # vacuity guard
        for (x, y), prototype, count, wait in plan.creatures:
            own = data["PROTOTYPES"][(x - ox, y - oy)]
            attrs = {a[0]: a[1] for a in own["attrs"]}
            with self.subTest(room=(x, y)):
                self.assertIn(("creature_spawn", "room_flag", None), own["tags"])
                self.assertEqual(attrs["spawn_creatures"], {prototype: count})
                self.assertIs(type(attrs["spawn_creatures"]), dict)
                if wait is None:
                    self.assertNotIn("spawn_wait", attrs)
                else:
                    self.assertEqual(attrs["spawn_wait"], wait)

    def test_every_room_of_a_range_carries_its_tag_and_no_other_room_does(self):
        plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"},
                               creatures=CREATURE_TABLE)
        data = module_data(atlas_maps.source(self.atlas, "made_up_4", plan))
        ox, oy = plan.origin
        expected = collections.defaultdict(set)
        for (dx, dy), rooms in plan.ranges.items():
            for x, y in rooms:
                expected[(x - ox, y - oy)].add(f"alpha.range.made_up_4.{dx}.{dy}")
        self.assertTrue(expected)  # vacuity guard
        found = {here: {t[0] for t in own.get("tags", ()) if t[1] == "creature_range"}
                 for here, own in data["PROTOTYPES"].items() if here != ("*", "*")}
        self.assertEqual({k: v for k, v in found.items() if v}, dict(expected))
        flagged = {here for here, own in data["PROTOTYPES"].items() if here != ("*", "*")
                   and ("creature_spawn", "room_flag", None) in own.get("tags", ())}
        self.assertEqual(flagged, {(x - ox, y - oy) for (x, y), *_ in plan.creatures})

    def test_a_value_the_module_cannot_hold_raises(self):
        with self.assertRaises(TypeError):
            atlas_maps._literal(1.5)


EDGE_POINTS = {**grid_edge_atlas.WATER, **{i: v[0] for i, v in grid_edge_atlas.LAND.items()}}


def edge_oracle_owner(room):
    """The nearest cell point of the stepped atlas to the room's centre, by arithmetic."""
    x = (room[0] + 0.5) * 0.5
    y = (grid_edge_atlas.ROWS - room[1] - 0.5) * 0.5
    d = sorted(((px - x) ** 2 + (py - y) ** 2, i) for i, (px, py) in EDGE_POINTS.items())
    assert d[0][0] != d[1][0], f"a tie at {room}"
    return d[0][1]


EDGE_OWNER = {(x, y): edge_oracle_owner((x, y))
              for x in range(grid_edge_atlas.ROWS) for y in range(grid_edge_atlas.ROWS)}


class TestTheEdgeNodes(unittest.TestCase):
    """LS-T8 (LSD9, LSD10): two cells with a stepped border, each open beside the other."""

    @classmethod
    def setUpClass(cls):
        cls.atlas, cls.plans = grid_edge_atlas.plans()
        cls.data = {cell: module_data(text) for cell, text in grid_edge_atlas.sources().items()}

    def own(self, cell):
        return {room for room, n in EDGE_OWNER.items() if n == cell}

    def origin(self, cell):
        rooms = self.own(cell)
        return (min(x for x, _ in rooms) - 1, min(y for _, y in rooms) - 1)

    def edges(self, cell, other):
        """The other cell's rooms a step from one of this cell's own."""
        own, theirs = self.own(cell), self.own(other)
        return {(x + dx, y + dy) for x, y in own for dx, dy in STEPS.values()
                if (x + dx, y + dy) in theirs}

    def pairs(self):
        west, east = grid_edge_atlas.WEST, grid_edge_atlas.EAST
        return ((west, east), (east, west))

    def test_the_oracle_agrees_on_the_rooms_and_the_figures(self):
        figures = {}
        for cell, other in self.pairs():
            with self.subTest(cell=cell):
                self.assertEqual(self.plans[cell].rooms, self.own(cell))
                self.assertEqual(self.plans[cell].origin, self.origin(cell))
                self.assertEqual(set(self.plans[cell].edges), self.edges(cell, other))
                figures[cell] = (len(self.own(cell)), len(self.edges(cell, other)))
        self.assertEqual(figures, {grid_edge_atlas.WEST: (19, 4), grid_edge_atlas.EAST: (21, 5)})

    def test_each_edge_nodes_target_is_its_room_on_the_neighbours_map(self):
        for cell, other in self.pairs():
            with self.subTest(cell=cell):
                self.assertEqual(self.plans[cell].targets,
                                 {e: (other, self.origin(other)) for e in self.edges(cell, other)})

    def test_the_module_states_each_edge_nodes_target_by_its_own_coordinate(self):
        for cell, other in self.pairs():
            ox, oy = self.origin(cell)
            nx, ny = self.origin(other)
            name = grid_edge_atlas.NAMES[other]
            with self.subTest(cell=cell):
                xymap = self.data[cell]["XYMAP_DATA"]
                self.assertEqual(xymap["options"], {"edges": {
                    (x - ox, y - oy): (x - nx, y - ny, name) for x, y in self.edges(cell, other)}})
                self.assertEqual(xymap["legend"], {"E": StandInEdgeNode})
                self.assertEqual(set(xymap), {"zcoord", "map", "legend", "prototypes", "options"})

    def test_the_map_draws_each_edge_node_linked_to_every_room_beside_it(self):
        for cell, other in self.pairs():
            ox, oy = self.origin(cell)
            rooms = {(x - ox, y - oy) for x, y in self.own(cell)}
            nodes = {(x - ox, y - oy) for x, y in self.edges(cell, other)}
            text = self.data[cell]["MAP"]
            found, east, north = read_map(text)
            with self.subTest(cell=cell):
                self.assertEqual(found, rooms)
                self.assertEqual(read_edge_nodes(text), nodes)
                both = rooms | nodes
                linked = lambda a, b: a in rooms or b in rooms
                self.assertEqual(east, {(x, y) for x, y in both
                                        if (x + 1, y) in both and linked((x, y), (x + 1, y))})
                self.assertEqual(north, {(x, y) for x, y in both
                                         if (x, y + 1) in both and linked((x, y), (x, y + 1))})

    def test_where_the_border_steps_two_rooms_step_into_one_node(self):
        for cell, other in self.pairs():
            own = self.own(cell)
            shared = [e for e in self.edges(cell, other)
                      if sum((e[0] - dx, e[1] - dy) in own for dx, dy in STEPS.values()) == 2]
            with self.subTest(cell=cell):
                self.assertEqual(len(shared), {grid_edge_atlas.WEST: 4,
                                               grid_edge_atlas.EAST: 3}[cell])

    def test_a_map_with_no_edge_node_has_no_import_legend_or_options(self):
        atlas = atlas_maps.load(made_up_extraction())
        alone = atlas_maps.plan(atlas, HOME, {HOME}, {SQUARE: "settlement"})
        text = atlas_maps.source(atlas, "made_up_4", alone)
        self.assertEqual(alone.targets, {})
        self.assertNotIn("import", text)
        self.assertEqual(set(module_data(text)["XYMAP_DATA"]), {"zcoord", "map", "prototypes"})


# 28 rooms differ by coast or refusal with the five cells open (LS-T9): 80
# with 4115 alone (LS-T4, LS-T5), less the 52 whose only reason was a closed
# forest cell, now open and crossed by an edge node. LS-T7 adds the 48 that
# spawn or lie in a range and differ in nothing else: 15 spawn and 39 lie in
# the three ranges, 4 of them both (the dens and a warren), and 2 of the 50
# refuse a step into the sea. RD-T2 adds the roe deer's 4, none of them in a
# range, on the coast or refusing a step before.
OWN_PROTOTYPES_4115 = 28 + 48 + 4


class TestTheCommittedModules(unittest.TestCase):
    """LSD2: the committed modules are what the generator writes, to the byte."""

    @classmethod
    def setUpClass(cls):
        cls.atlas = atlas_maps.load(atlas_import.read(atlas_maps.EXTRACTION))

    def test_every_open_map_is_committed_as_the_generator_writes_it(self):
        for name in atlas_maps.OPEN:
            with self.subTest(map=name):
                self.assertFalse(atlas_maps.drifted(self.atlas, name, atlas_maps.module_path(name)))

    def test_a_changed_copy_is_seen_and_left_as_it_was(self):
        committed = atlas_maps.module_path("knagoz_4115").read_text(encoding="utf-8")
        changed = committed.replace('("height", 22, None, "")', '("height", 23, None, "")')
        self.assertNotEqual(changed, committed)
        with tempfile.TemporaryDirectory() as into:
            copy = Path(into) / "knagoz_4115.py"
            copy.write_text(changed, encoding="utf-8")
            self.assertTrue(atlas_maps.drifted(self.atlas, "knagoz_4115", copy))
            self.assertEqual(copy.read_text(encoding="utf-8"), changed)

    def test_4115s_module(self):
        data = module_data(atlas_maps.module_path("knagoz_4115").read_text(encoding="utf-8"))
        rooms, _, _ = read_map(data["MAP"])
        own = {here: p for here, p in data["PROTOTYPES"].items() if here != ("*", "*")}
        self.assertEqual(len(rooms), 404)
        self.assertEqual(len(own), OWN_PROTOTYPES_4115)
        self.assertNotIn((14, 9), own)
        self.assertEqual(sum(p.get("key") == "Shore" for p in own.values()), 25)
        self.assertEqual(sum(("biome", "shore", None, "") in p.get("attrs", ())
                             for p in own.values()), 25)
        self.assertEqual({a[0]: a[1] for a in data["ROOM"]["attrs"]
                          if a[0] in ("biome", "atlas_cell", "height")},
                         {"biome": "forest", "atlas_cell": 4115, "height": 22})

    def test_4115s_rooms_stand_where_they_stood_alone(self):
        # LSD10, LS-T9: the committed module's rooms, read off its map string,
        # are at the coordinates 4115 alone gave them; opening the four
        # neighbours moved no room, so the spawn changes no room's place.
        data = module_data(atlas_maps.module_path("knagoz_4115").read_text(encoding="utf-8"))
        rooms, _, _ = read_map(data["MAP"])
        alone = atlas_maps.plan_map(self.atlas, "knagoz_4115", open_maps=ALONE)
        ox, oy = alone.origin
        self.assertEqual(rooms, {(x - ox, y - oy) for x, y in alone.rooms})
        self.assertEqual(len(rooms), 404)

    def test_4115s_creatures(self):
        data = module_data(atlas_maps.module_path("knagoz_4115").read_text(encoding="utf-8"))
        own = {here: p for here, p in data["PROTOTYPES"].items() if here != ("*", "*")}
        spawning = {here: {a[0]: a[1] for a in p["attrs"]} for here, p in own.items()
                    if ("creature_spawn", "room_flag", None) in p.get("tags", ())}
        self.assertEqual(collections.Counter(str(a["spawn_creatures"]) for a in spawning.values()),
                         {"{'rabbit': 2}": 12, "{'wolf': 1}": 3, "{'roe_deer': 1}": 4})
        self.assertEqual(sorted(here for here, a in spawning.items() if "spawn_wait" in a),
                         [(8, 18), (11, 4), (11, 18), (14, 15), (17, 14), (21, 4), (22, 7)])
        ranges = collections.Counter(t[0] for p in own.values() for t in p.get("tags", ())
                                     if t[1] == "creature_range")
        self.assertEqual(ranges, {"alpha.range.knagoz_4115.2246.999": 13,
                                  "alpha.range.knagoz_4115.2249.996": 13,
                                  "alpha.range.knagoz_4115.2257.988": 13})

    def test_4115s_rows(self):
        data = module_data(atlas_maps.module_path("knagoz_4115").read_text(encoding="utf-8"))
        plan = atlas_maps.plan_map(self.atlas, "knagoz_4115")
        rooms, _, _ = read_map(data["MAP"])
        rows = data["GRID_NODES"]
        self.assertEqual(len(rows), 137)
        self.assertEqual(len({row["room"] for row in rows}), 119)
        ox, oy = plan.origin
        for row in rows:
            with self.subTest(node=row["seed_id"]):
                x, y, zcoord = row["room"]
                self.assertEqual(zcoord, "knagoz_4115")
                self.assertIn((x, y), rooms)
                self.assertEqual(row["seed_id"],
                                 f"alpha.node.knagoz_4115.{x + ox}.{y + oy}.{row['prototype']}")

    def test_each_joined_side_has_the_seeds_two_rows(self):
        rows = {(spec["key"], spec["from"], spec["to"]) for spec in seed_data.GRID_EXITS}
        heath = (*alpha_north.CELL_JOIN, alpha_north.XYMAP_DATA["zcoord"])
        self.assertEqual(len(atlas_maps.JOINED), 1)
        for square, side in atlas_maps.JOINED:
            with self.subTest(side=(square, side)):
                dx, dy = atlas_maps.DIRECTIONS[side]
                room = (square[0] + dx, square[1] + dy)
                found = [(name, p) for name in atlas_maps.OPEN
                         if room in (p := atlas_maps.plan_map(self.atlas, name)).joins]
                self.assertEqual(len(found), 1)
                name, cell_plan = found[0]
                back = atlas_maps.OPPOSITE[side]
                self.assertEqual(cell_plan.joins[room], back)
                local = (room[0] - cell_plan.origin[0], room[1] - cell_plan.origin[1], name)
                self.assertEqual(local, (14, 9, "knagoz_4115"))
                self.assertIn((back, local, heath), rows)
                self.assertIn((side, heath, local), rows)

    def test_main_writes_the_module_where_it_is_told(self):
        out = io.StringIO()
        with tempfile.TemporaryDirectory() as into, contextlib.redirect_stdout(out):
            self.assertEqual(atlas_maps.main(["--write", "--into", into, "knagoz_4115"]), 0)
            written = (Path(into) / "knagoz_4115.py").read_bytes()
        self.assertEqual(written, atlas_maps.module_path("knagoz_4115").read_bytes())
        self.assertEqual(out.getvalue(), f"knagoz_4115: wrote knagoz_4115.py, {len(written)} bytes\n")


if __name__ == "__main__":
    unittest.main()

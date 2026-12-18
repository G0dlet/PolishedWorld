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

They import nothing of Evennia or Django, and are plain
`unittest.TestCase`s; they need SciPy, as the generator does:

    python3 -m unittest tests.test_atlas_maps

from the repository root.
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import atlas_import, atlas_maps
from world import seed_data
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
        alone = atlas_maps.plan_map(self.atlas, "knagoz_4115")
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

    def test_main_prints_the_open_maps(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(atlas_maps.main([]), 0)
        self.assertEqual(out.getvalue().splitlines(), [
            "knagoz_4115: cell 4115, 404 rooms, 25 coast, 80 refusing (forest, sea, settlement),"
            " 0 edge nodes, origin (2235, 981)"])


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


def module_data(text):
    """The names a module's text binds: it is plain data, and run as such."""
    namespace = {}
    exec(compile(text, "<map module>", "exec"), namespace)
    return namespace


class TestTheModule(unittest.TestCase):
    """LS-T4: one cell's plan written as a module, on the made-up atlas."""

    def setUp(self):
        self.atlas = atlas_maps.load(made_up_extraction())
        self.plan = atlas_maps.plan(self.atlas, HOME, {HOME}, {SQUARE: "settlement"})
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
        with mock.patch.object(atlas_maps, "NAMES", {}):
            with self.assertRaises(atlas_maps.Unnamed):
                atlas_maps.source(self.atlas, "made_up_4", self.plan)
        with mock.patch.object(atlas_maps, "COAST_NAMES", {}):
            with self.assertRaises(atlas_maps.Unnamed):
                atlas_maps.source(self.atlas, "made_up_4", self.plan)

    def test_edge_nodes_are_not_written_yet(self):
        beside = atlas_maps.plan(self.atlas, HOME, {HOME, NEIGHBOUR}, {SQUARE: "settlement"})
        with self.assertRaises(atlas_maps.NotYetBuilt):
            atlas_maps.source(self.atlas, "made_up_4", beside)

    def test_a_value_the_module_cannot_hold_raises(self):
        with self.assertRaises(TypeError):
            atlas_maps._literal(1.5)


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
        self.assertEqual(len(own), 80)
        self.assertNotIn((14, 9), own)
        self.assertEqual(sum(p.get("key") == "Shore" for p in own.values()), 25)
        self.assertEqual({a[0]: a[1] for a in data["ROOM"]["attrs"]
                          if a[0] in ("biome", "atlas_cell", "height")},
                         {"biome": "forest", "atlas_cell": 4115, "height": 22})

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

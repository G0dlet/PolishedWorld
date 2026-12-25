#!/usr/bin/env python3
"""
The large surfaces' generator: what a cell of the frozen extraction is as
rooms, and the map module that says so (Large Surfaces Decomposition LS-T2,
LS-T4, LS-T6, LS-T7, LS-T8, LS-T9; LSD2-LSD16).

    python3 -m tools.atlas_maps                       # the open maps' plans, from the repository root
    python3 -m tools.atlas_maps knagoz_4116           # a map by its name, with the open cells as they stand
    python3 -m tools.atlas_maps --write               # write the open maps' modules into world/maps/
    python3 -m tools.atlas_maps --write knagoz_4115   # one map's module

It reads `world/atlas/knagoz.json` with `tools.atlas_import.read` and, for
one cell, says which world rooms are its own, which of them are coast, what
each room refuses and why, where the cell's edge nodes stand and where
each leads, the map's origin, the resource nodes its rooms hold, and the
creatures they spawn.
With `--write` it writes
the map's module, plain data as `world/maps/alpha_north.py` is, and the
module is committed (LSD2): the grid reads it at every load and works
nothing out, and a test holds it equal to what this writes, so the two
cannot drift.

THE RULES
---------
- **The frame (LSD3).** One world frame, its origin at the atlas's
  south-west corner, X east and Y north. A room is a square of `ROOM_KM`,
  and the generator's y grows south, so world room (wx, wy) covers the
  atlas's x from wx * 0.5 km and its y from (rows - wy - 1) * 0.5 km to
  (rows - wy) * 0.5 km, where `rows` is the atlas's height in rooms
  (2,160 for Knagoz, read from the provenance).
- **A room's cell (Atlas QQ5).** The cell whose point is nearest the
  room's *centre*, over every cell of the extraction, land and water: with
  the land cells' points alone a coast cell swells into the sea (LSD1).
- **Four directions (LSD4).** A step north, east, south or west leads to
  a room of the same cell (a link), a room of another open cell (an edge
  node, standing on that room's own world coordinate), or nowhere, and then
  the room states why: `SEA`, the closed land cell's biome key (LSD7), or
  the kind of a square left out (LSD12) -- unless a join is drawn on that
  side of the square (`JOINED`, LS-T5), where the seed lays the exit and
  the room states nothing. Which open cells there are is the
  caller's: a map has edge nodes only toward cells in the same commit
  (LSD16 b).
- **An edge node's target (LSD9, LS-T8)** is the room it stands on, on the
  neighbour's map: its world coordinate less the neighbour's origin, which
  is that cell's least room less one step, as this map's is (LSD10). The
  plan names, for each edge node, the open cell beyond and that origin
  (`targets`).
- **Coast (LSD5)** is a step into a cell of the sea. A lake is not the
  sea, and a diagonal is not a step.
- **A room's key (Coast Design SH1, SH2; Fishing Decomposition FID2)** is
  `shore` when one of its four steps leads into the sea, else its cell's
  biome. `room_keys` gives it, from the atlas alone: which cells are open is
  no part of it, so nothing that reads it moves when a neighbour is opened.
  `plan` finds `coast` by its own steps, since that loop writes the refusals
  too; a test holds the two equal.
- **No river and no lake shore yet (LSD8).** A cell with a river, or one
  that borders a lake, raises `NotYetBuilt`, naming the BACKLOG entry.
- **The origin (LSD10)** is the cell's least room less one step in X and
  in Y, whether or not an edge node stands there, so the rooms stand still
  when a neighbour is opened.
- **The resources (LSD14, LS-T6).** `world.room_resources.RESOURCES`
  gives a biome key its rows, each a node prototype and a block's side.
  The world frame is cut into blocks of that side, offset by a digest of
  the prototype so that the prototypes' blocks do not line up, and in each
  block the room of the key with the highest digest of its world
  coordinate and the prototype holds the node -- a guarantee where a share
  of rooms is an average. The candidates are every room of the frame that
  has the key, its cell open or not, less the squares left out, so nothing
  moves when a neighbouring cell is opened. A cell's nodes are the picked
  rooms that are its own, by the rows of every key its rooms have. The
  digest is `world.room_layers`'s form: blake2b of eight bytes over each
  part as `<length>:<utf-8 bytes>`.
- **The creatures (LSD15, LS-T7).** `world.room_resources.CREATURES`
  gives a biome key its rows, each a creature prototype, a block's side, a
  count, a `spawn_wait` or None, and a range in steps. The rooms are the
  block rule's, as the nodes'; a row with a range tags its room and every
  room of the cell within that many steps of it, walked by the map's links.
  A room has one `spawn_wait`, so it holds one row: the rows are tried
  in the table's order, and a room an earlier row picked is passed over
  by a later one, whose block then holds none. The range keeps to the cell's own rooms, so it stands still
  when a neighbour is opened.
- **A map's name (LSD13)** is written once, in `MAPS`, with its cell's
  point: a cell's id holds within one extraction only (Atlas QP4), so the
  name finds its cell by the point, and `cell_for` raises when the point
  finds none.

THE MODULE (LS-T4)
------------------
`MAP`, then `ROOM`, the wildcard, then `PROTOTYPES`, then `XYMAP_DATA`,
with no import and no function. `ROOM` states every field of
`world.maps.ROOM_OWN_DATA` (`DEFAULTS` here, in its order; a test holds the
two the same), the cell's own facts among them -- `biome`, `atlas_cell` and
`height`, alike throughout the cell (LSD6) but for a shore room's
`biome` -- and `"desc": ""`, so the fragment library's base stands where a
room's own words would (Biome Fragments BFD3). Only a room that differs has a prototype of its own, one
line naming `ROOM` as its parent and stating what differs: a shore room's
name, `biome` and `coast`, and a room's `refused`, the plan's `{direction: kind}`
unchanged (LSD7); a spawning room's `creature_spawn` flag in `room_flag`,
`spawn_creatures` and `spawn_wait` (OQ-XG12's form: a plain dict), and on
each room of a range the range's tag in `creature_range`,
`alpha.range.<map>.<wx>.<wy>` after its den's world coordinate (LS-T7).
Every literal is written by `_literal` in one fixed form
and the rooms are sorted, so the same extraction gives the same bytes. The
map string is labelled 0-9 and again, as `alpha_north`'s is.

A map with edge nodes (LSD9, LS-T8) draws each as `E` on its own
coordinate, linked to every room beside it and to no other edge node, and
has three things more: `from world.maps.legend import EdgeNode` after the
docstring, the one import a map has; `EDGES`, after `PROTOTYPES`, an edge
node's own (X, Y) to the (X, Y, map) of the room it leads to on the
neighbour's map, sorted; and `"legend": {"E": EdgeNode}` and
`"options": {"edges": EDGES}` in `XYMAP_DATA`. The neighbour's map is
named by `MAPS` (or the caller's `names`), and a neighbour with no name
raises `UnknownMap`. A map with none of them is written as before, to the
byte. Last, `GRID_NODES`, outside `XYMAP_DATA`: one
row to a node, in the form of `world.seed_data.GRID_NODES` -- `seed_id`,
`room` as the map's (x, y, zcoord), `prototype` -- sorted by the world
coordinate and then the prototype, which `world/seeding.py`'s grid pass
lays (LS-T6). The seed id is built on the world coordinate (`SEED_ID`),
so a room keeps its node's id whatever the map's origin. The grid reads
only `XYMAP_DATA` and compares only it (`xyzgrid.py`), so a change to the
rows alone needs no spawn: a `reload` and a seed.

A room's name is its key's (`NAMES`), and a room beside the sea is a
*Shore* (Adam, LS-T4's STOPP 0; SH1). A river's name comes with the river
(LSD8). A key with no name raises `Unnamed`.

A creature is the spawner's, not the seed's: the flag and the dict are the
room's own data (XG6), so they stand in `XYMAP_DATA` and a change to them is
a spawn.

Pure functions over an `Atlas` that `load` builds once: nothing here reads
a file but `drifted` and `main`, and nothing writes one but `main`. Of
the game it imports only `world.room_resources`, which is plain data, and
nothing of Evennia or Django; it needs SciPy, which the grid needs already
(`cKDTree`). Run it as a module from the repository root, so that
`tools.atlas_import` is found; the extraction is the repository's own
file, so `-I` is not needed here as it is for a third party's export.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import NamedTuple

from scipy.spatial import cKDTree

from tools import atlas_import
from world import room_resources

ROOT = Path(__file__).resolve().parent.parent
EXTRACTION = ROOT / "world" / "atlas" / "knagoz.json"
MAPS_DIR = ROOT / "world" / "maps"

ROOM_KM = 0.5
DIRECTIONS = {"north": (0, 1), "east": (1, 0), "south": (0, -1), "west": (-1, 0)}
OPPOSITE = {"north": "south", "east": "west", "south": "north", "west": "east"}
SEA = "sea"
SHORE = "shore"  # the key a room's step into the sea gives it (SH1); no cell has it
BACKLOG_RIVERS = "Rivers and lake shores on a generated map"
# A generated node's seed id (LSD14): on the world coordinate, under the
# map's name, so the seed's report of stranded nodes finds it by the map.
SEED_ID = "alpha.node.{zcoord}.{x}.{y}.{prototype}"
# LS-T7: a den's range, by its world coordinate under the map's name, and
# the tags the creatures' spawner and turn read (`world.maps.ROOM_OWN_TAGS`,
# `ROOM_OWN_TAG_CATEGORIES`).
RANGE_TAG = "alpha.range.{zcoord}.{x}.{y}"
SPAWN_FLAG = ("creature_spawn", "room_flag")
RANGE_CATEGORY = "creature_range"

# LSD13: a map's name to its cell's point in the extraction.
MAPS = {
    "knagoz_4114": (1112.63, 586.04),
    "knagoz_4115": (1124.7, 585),
    "knagoz_4116": (1123.5, 590),
    "knagoz_4117": (1136.86, 583.91),
    "knagoz_4257": (1134.36, 593.96),
}
# LSD16 (b): the maps in this commit, the peninsula's five (LS-T9; Atlas QQ4).
OPEN = ("knagoz_4114", "knagoz_4115", "knagoz_4116", "knagoz_4117", "knagoz_4257")
# LSD12: a world room left with no generated room, to the kind its
# neighbours state toward it. The settlement's square, at cell 4115's point.
LEFT_OUT = {(2249, 989): "settlement"}
# LSD12, LS-T5: the sides of a square left out where a join is drawn, as
# (square, the side's direction from it). The join is two rows of
# `world.seed_data.GRID_EXITS`, the room beside the side and a room of the
# hand-drawn map; the room states no reason that way, and
# `tests/test_atlas_maps.py` holds that each side here has its two rows.
JOINED = frozenset({((2249, 989), "north")})

# A generated room's name, by its key (Adam, LS-T4's STOPP 0; SH1). A
# river's comes with the river (LSD8).
NAMES = {"forest": "Forest", SHORE: "Shore"}

# `world.maps.ROOM_OWN_DATA`, in its order, each field at the value the
# wildcard states. The cell's facts are filled in from the extraction.
DEFAULTS = (
    ("is_indoor", False),
    ("is_haven", False),
    ("thermal_regime", None),
    ("start_distance", None),
    ("spawn_creatures", None),
    ("spawn_wait", None),
    ("desc_spring", ""),
    ("desc_summer", ""),
    ("desc_autumn", ""),
    ("desc_winter", ""),
    ("biome", None),
    ("atlas_cell", None),
    ("height", None),
    ("coast", False),
    ("river", None),
    ("refused", None),
)


class NotYetBuilt(Exception):
    """A cell the generator cannot write yet: a river or a lake's shore (LSD8)."""


class UnknownMap(Exception):
    """A map's point finds no land cell in the extraction, or an open cell has no map's name (LSD13)."""


class Unnamed(Exception):
    """A key with no room name in `NAMES`: a cell's biome, or `shore` when it has a coast."""


class OffTheAtlas(Exception):
    """A cell with a room outside the atlas's frame: it reaches the map's edge."""


class Atlas(NamedTuple):
    """The extraction as the rules read it."""
    columns: int               # the frame's width in rooms
    rows: int                  # the frame's height in rooms
    land: dict                 # a land cell's id to its row, by column name
    sea: frozenset             # the ids of the sea's cells
    lakes: frozenset           # the ids of the lakes' cells
    tree: cKDTree              # every cell's point, the index being the id


class CellPlan(NamedTuple):
    """One cell as rooms, in the world frame."""
    cell: int
    rooms: frozenset           # (wx, wy)
    coast: frozenset           # the rooms with a step into the sea
    refused: dict              # a room to {direction: kind}
    edges: dict                # an edge node's (wx, wy) to the open cell it leads into
    origin: tuple              # (wx, wy) of the map's (0, 0)
    joins: dict                # a room beside a joined side to its step into the square
    nodes: tuple               # ((wx, wy), prototype), sorted: the resource nodes (LSD14)
    creatures: tuple = ()      # ((wx, wy), prototype, count, wait), sorted (LSD15)
    ranges: dict = {}          # a den's (wx, wy) to the rooms of its range (LSD15)
    targets: dict = {}         # an edge node's (wx, wy) to (the cell beyond, its map's origin) (LSD9)
    keys: dict = {}            # each room to its key (SH1, FID2)


def load(extraction: dict) -> Atlas:
    """The atlas of an extraction as `atlas_import.read` gives it back."""
    columns = extraction["cell_columns"]
    land = {row[0]: dict(zip(columns, row)) for row in extraction["cells"]}
    points = {i: row["p"] for i, row in land.items()}
    points.update((i, p) for i, p in extraction["water"])
    if sorted(points) != list(range(len(points))):
        raise atlas_import.BadExtraction("the cells' ids are not 0 to n - 1 without a gap")
    lakes = frozenset(i for lake in extraction["lakes"] for i in lake["cells"])
    sea = frozenset(i for i, _ in extraction["water"]) - lakes
    provenance = extraction["provenance"]
    scale = provenance["settings"]["distanceScale"]
    return Atlas(
        columns=round(provenance["width"] * scale / ROOM_KM),
        rows=round(provenance["height"] * scale / ROOM_KM),
        land=land,
        sea=sea,
        lakes=lakes,
        tree=cKDTree([points[i] for i in range(len(points))]),
    )


def centre(atlas: Atlas, room: tuple) -> tuple:
    """The atlas point at the centre of a world room (LSD3)."""
    wx, wy = room
    return ((wx + 0.5) * ROOM_KM, (atlas.rows - wy - 0.5) * ROOM_KM)


def room_at(atlas: Atlas, point) -> tuple:
    """The world room whose square holds an atlas point."""
    x, y = point
    return (int(x // ROOM_KM), atlas.rows - 1 - int(y // ROOM_KM))


def owners(atlas: Atlas, rooms) -> list:
    """Each room's cell: the one whose point is nearest its centre (QQ5)."""
    rooms = list(rooms)
    if not rooms:
        return []
    _, found = atlas.tree.query([centre(atlas, r) for r in rooms])
    return [int(i) for i in found]


def owner(atlas: Atlas, room: tuple) -> int:
    return owners(atlas, [room])[0]


def room_keys(atlas: Atlas, rooms) -> list:
    """Each room's key: `shore` when a step in one of the four directions
    leads into the sea, else its cell's biome (SH1, SH2, FID2); None for a
    room of the water.

    It reads the atlas alone, never which cells are open, and asks the tree
    once for the rooms and everything beside them.
    """
    rooms = list(rooms)
    beside = [(x + dx, y + dy) for x, y in rooms for dx, dy in DIRECTIONS.values()]
    asked = sorted({*rooms, *beside})
    owner_of = dict(zip(asked, owners(atlas, asked)))
    keys = []
    for x, y in rooms:
        n = owner_of[(x, y)]
        if n not in atlas.land:
            keys.append(None)
        elif any(owner_of[(x + dx, y + dy)] in atlas.sea for dx, dy in DIRECTIONS.values()):
            keys.append(SHORE)
        else:
            keys.append(atlas.land[n]["biome"])
    return keys


def cell_for(atlas: Atlas, point) -> int:
    """The land cell whose point is this one exactly (LSD13)."""
    distance, found = atlas.tree.query(point)
    if distance != 0 or int(found) not in atlas.land:
        raise UnknownMap(f"no land cell of the extraction has the point {tuple(point)}")
    return int(found)


def _ring(x0: int, y0: int, k: int) -> list:
    if k == 0:
        return [(x0, y0)]
    return [(x, y) for x in range(x0 - k, x0 + k + 1) for y in range(y0 - k, y0 + k + 1)
            if max(abs(x - x0), abs(y - y0)) == k]


def rooms(atlas: Atlas, cell: int, left_out=()) -> frozenset:
    """A cell's world rooms, less the squares left out.

    The square round the cell's point grows a ring at a time until a ring
    holds none of the cell's rooms; a cell is convex, so none lies beyond.
    A cell with a room outside the frame raises OffTheAtlas: a cell at the
    map's edge reaches past it, and has no edge of its own to stop a ring.
    """
    x0, y0 = room_at(atlas, atlas.land[cell]["p"])
    found, k = set(), 0
    while True:
        ring = _ring(x0, y0, k)
        own = [r for r, o in zip(ring, owners(atlas, ring)) if o == cell]
        if not own and (found or k > 2):
            break
        outside = [r for r in own
                   if not (0 <= r[0] < atlas.columns and 0 <= r[1] < atlas.rows)]
        if outside:
            raise OffTheAtlas(f"cell {cell} has the room {outside[0]} outside the atlas's "
                              f"frame of {atlas.columns} x {atlas.rows}")
        found.update(own)
        k += 1
    return frozenset(found.difference(left_out))


def refuse_unbuilt(atlas: Atlas, cell: int) -> None:
    """Raise NotYetBuilt for a cell with a river, or beside a lake (LSD8)."""
    row = atlas.land[cell]
    if row["r"]:
        raise NotYetBuilt(f"cell {cell} holds river {row['r']}: not built yet "
                          f"(BACKLOG: {BACKLOG_RIVERS})")
    shore = sorted(n for n in row["c"] if n in atlas.lakes)
    if shore:
        raise NotYetBuilt(f"cell {cell} borders the lake cells {shore}: not built yet "
                          f"(BACKLOG: {BACKLOG_RIVERS})")


def _digest(*parts) -> bytes:
    """Eight bytes of blake2b over the parts, each as `<length>:<utf-8 bytes>`."""
    key = bytearray()
    for part in parts:
        data = str(part).encode("utf-8")
        key += b"%d:" % len(data) + data
    return hashlib.blake2b(bytes(key), digest_size=8).digest()


def block_rooms(atlas: Atlas, key: str, prototype: str, side: int, among, left_out=()) -> frozenset:
    """The rooms among `among` that hold `prototype`'s node (LSD14).

    Every block of the world frame that `among` reaches is read whole: its
    rooms in the frame whose key is `key` (`room_keys`), less the squares
    left out, are the candidates, and the one with the highest digest of its
    world coordinate and the prototype is picked. A block with no room of
    the key holds none.
    """
    off_x, off_y = (int.from_bytes(_digest(prototype, axis), "big") % side for axis in "xy")
    blocks = {((x + off_x) // side, (y + off_y) // side) for x, y in among}
    squares = [(bx * side - off_x + i, by * side - off_y + j)
               for bx, by in sorted(blocks) for i in range(side) for j in range(side)]
    squares = [q for q in squares
               if 0 <= q[0] < atlas.columns and 0 <= q[1] < atlas.rows and q not in left_out]
    best = {}
    for room, its_key in zip(squares, room_keys(atlas, squares)):
        if its_key != key:
            continue
        block = ((room[0] + off_x) // side, (room[1] + off_y) // side)
        score = _digest(room[0], room[1], prototype)
        if block not in best or score > best[block][0]:
            best[block] = (score, room)
    among = frozenset(among)
    return frozenset(room for _, room in best.values() if room in among)


def origin_of(rooms) -> tuple:
    """A map's origin: its cell's least room less one step in X and in Y (LSD10)."""
    return (min(x for x, _ in rooms) - 1, min(y for _, y in rooms) - 1)


def within(rooms, room, steps: int) -> frozenset:
    """The rooms of `rooms` within `steps` steps of `room`, walked by four directions."""
    reached, edge = {room}, {room}
    for _ in range(steps):
        edge = {(x + dx, y + dy) for x, y in edge for dx, dy in DIRECTIONS.values()}
        edge = {q for q in edge if q in rooms and q not in reached}
        reached |= edge
    return frozenset(reached)


def plan(atlas: Atlas, cell: int, open_cells=(), left_out=None, joined=(),
         resources=None, creatures=None) -> CellPlan:
    """A cell as rooms: its own, each one's key, its coast, its refusals, its
    edge nodes, its origin, the rooms beside a joined side of a square left
    out, the resource nodes its rooms hold by `resources` (default
    `world.room_resources.RESOURCES`), and the creatures they spawn by
    `creatures` (default `world.room_resources.CREATURES`), with each den's
    range. Each key's rows are laid on the rooms of that key (FID2)."""
    left_out = dict(left_out or {})
    joined = frozenset(joined)
    stray = sorted(square for square, _ in joined if square not in left_out)
    if stray:
        raise ValueError(f"a join is drawn on the square {stray[0]}, which is not left out")
    refuse_unbuilt(atlas, cell)
    own = rooms(atlas, cell, left_out)
    if not own:
        raise UnknownMap(f"cell {cell} has no room of its own")
    steps = [((x, y), d, (x + dx, y + dy))
             for x, y in sorted(own) for d, (dx, dy) in DIRECTIONS.items()
             if (x + dx, y + dy) not in own]
    beyond = [q for _, _, q in steps if q not in left_out]
    owner_of = dict(zip(beyond, owners(atlas, beyond)))
    coast, refused, edges, joins = set(), {}, {}, {}
    for room, direction, there in steps:
        if (there, OPPOSITE[direction]) in joined:
            joins[room] = direction
            continue
        if there in left_out:
            refused.setdefault(room, {})[direction] = left_out[there]
            continue
        n = owner_of[there]
        if n == cell:
            raise RuntimeError(f"room {there} is cell {cell}'s and was not found as its own")
        if n in open_cells:
            edges[there] = n
        elif n in atlas.land:
            refused.setdefault(room, {})[direction] = atlas.land[n]["biome"]
        elif n in atlas.lakes:
            raise NotYetBuilt(f"cell {cell}'s room {room} steps {direction} into the lake "
                              f"cell {n}: not built yet (BACKLOG: {BACKLOG_RIVERS})")
        else:
            refused.setdefault(room, {})[direction] = SEA
            coast.add(room)
    origin = origin_of(own)
    beyond_origins = {n: origin_of(rooms(atlas, n, left_out)) for n in sorted(set(edges.values()))}
    targets = {edge: (n, beyond_origins[n]) for edge, n in edges.items()}
    keys = dict(zip(sorted(own), room_keys(atlas, sorted(own))))
    laid = sorted(set(keys.values()))
    resources = room_resources.RESOURCES if resources is None else resources
    nodes = tuple(sorted((room, prototype) for key in laid
                         for prototype, side in resources.get(key, ())
                         for room in block_rooms(atlas, key, prototype, side, own, left_out)))
    creatures = room_resources.CREATURES if creatures is None else creatures
    spawns, ranges = {}, {}
    rows = [(key, *row) for key in laid for row in creatures.get(key, ())]
    for key, prototype, side, count, wait, steps in rows:
        for room in sorted(block_rooms(atlas, key, prototype, side, own, left_out)):
            if room in spawns:
                continue
            spawns[room] = (prototype, count, wait)
            if steps:
                ranges[room] = within(own, room, steps)
    spawning = tuple(sorted((room, *row) for room, row in spawns.items()))
    return CellPlan(cell, own, frozenset(coast), refused, edges, origin, joins, nodes,
                    spawning, ranges, targets, keys)


def plan_map(atlas: Atlas, name: str, open_maps=OPEN, left_out=None, joined=None) -> CellPlan:
    """A map's plan by its name, with the maps open beside it."""
    open_cells = {cell_for(atlas, MAPS[n]) for n in open_maps}
    return plan(atlas, cell_for(atlas, MAPS[name]), open_cells,
                LEFT_OUT if left_out is None else left_out,
                JOINED if joined is None else joined)


def _literal(value) -> str:
    """A value in the one form a module is written in."""
    if value is None or isinstance(value, bool):
        return repr(value)
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return json.dumps(value)
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_literal(k)}: {_literal(v)}" for k, v in value.items()) + "}"
    if isinstance(value, tuple):
        return "(" + ", ".join(_literal(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    raise TypeError(f"a map module holds no {type(value).__name__}: {value!r}")


def _attr(key: str, value) -> str:
    return f'({_literal(key)}, {_literal(value)}, None, "")'


def _tag(key: str, category: str) -> str:
    return f"({_literal(key)}, {_literal(category)}, None)"


def _labels(count: int) -> str:
    return " ".join(str(i % 10) for i in range(count))


def map_string(rooms, edges=()) -> str:
    """The map string of a map's rooms and edge nodes, in its own X and Y,
    linked by four directions: room to room, and room to edge node (LSD9)."""
    rooms, edges = set(rooms), set(edges)
    nodes = rooms | edges
    max_x = max(x for x, _ in nodes)
    max_y = max(y for _, y in nodes)
    grid = [[" "] * (2 * max_x + 1) for _ in range(2 * max_y + 1)]
    for x, y in nodes:
        grid[2 * y][2 * x] = "#" if (x, y) in rooms else "E"
        if (x + 1, y) in nodes and ((x, y) in rooms or (x + 1, y) in rooms):
            grid[2 * y][2 * x + 1] = "-"
        if (x, y + 1) in nodes and ((x, y) in rooms or (x, y + 1) in rooms):
            grid[2 * y + 1][2 * x] = "|"
    edge = " + " + _labels(max_x + 1)
    lines = [edge, ""]
    for row in range(2 * max_y, -1, -1):
        label = str(row // 2 % 10) if row % 2 == 0 else " "
        lines.append(f" {label} {''.join(grid[row])}".rstrip())
    return "\n".join(lines + ["", edge])


def _map_names(atlas: Atlas) -> dict:
    """Each named map's cell to its name (LSD13)."""
    return {cell_for(atlas, point): name for name, point in MAPS.items()}


def source(atlas: Atlas, name: str, cell_plan: CellPlan, names=None) -> str:
    """A map's module, as text: the plan of one cell written as plain data (LSD2),
    with its edge nodes' class and targets (LSD9). `names` gives a cell its
    map's name; by default `MAPS`'s, read only when the plan has edge nodes."""
    edges = {}
    if cell_plan.targets:
        names = _map_names(atlas) if names is None else names
        ox, oy = cell_plan.origin
        for (x, y), (beyond, (nx, ny)) in sorted(cell_plan.targets.items()):
            if beyond not in names:
                raise UnknownMap(f"{name}'s edge node at {(x, y)} leads into cell {beyond}, "
                                 "which has no map's name")
            edges[(x - ox, y - oy)] = (x - nx, y - ny, names[beyond])
    row = atlas.land[cell_plan.cell]
    biome = row["biome"]
    unnamed = sorted({biome, *cell_plan.keys.values()} - set(NAMES))
    if unnamed:
        raise Unnamed(f"cell {cell_plan.cell} has rooms of the key {unnamed[0]!r}, "
                      "which has no room name in NAMES")
    cell = {"biome": biome, "atlas_cell": cell_plan.cell, "height": row["h"]}
    ox, oy = cell_plan.origin
    local = {(x - ox, y - oy): (x, y) for x, y in cell_plan.rooms}
    lines = [
        '"""',
        f"{name} -- cell {cell_plan.cell} of the frozen extraction as a grid map (Large",
        "Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).",
        "",
        f"Written by `python3 -m tools.atlas_maps --write {name}` from",
        "`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test",
        "holds it equal to what the generator writes (`tests/test_atlas_maps.py`).",
        "",
        f"The map's (0, 0) is the world's {cell_plan.origin} (LSD3, LSD10). {len(cell_plan.rooms)} "
        f"rooms, {len(cell_plan.coast)} of",
        f"them coast and {len(cell_plan.refused)} refusing a step; {len(cell_plan.edges)} edge nodes;",
        f"{len(cell_plan.nodes)} resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);",
        f"{len(cell_plan.creatures)} rooms spawning creatures, {len(cell_plan.ranges)} of them dens "
        f"with a range (LSD15, LS-T7).",
        '"""',
        "",
        *(["from world.maps.legend import EdgeNode", ""] if edges else []),
        f'MAP = r"""\n{map_string(local, edges)}\n"""',
        "",
        "ROOM = {",
        '    "prototype_parent": "xyz_room",',
        f'    "key": {_literal(NAMES[biome])},',
        '    "desc": "",',
        '    "attrs": [',
        *(f"        {_attr(key, cell.get(key, default))}," for key, default in DEFAULTS),
        "    ],",
        "}",
        "",
        "PROTOTYPES = {",
        '    ("*", "*"): ROOM,',
    ]
    spawns = {room: (prototype, count, wait) for room, prototype, count, wait in cell_plan.creatures}
    in_range = {}
    for den, rooms in sorted(cell_plan.ranges.items()):
        for room in rooms:
            in_range.setdefault(room, []).append(RANGE_TAG.format(zcoord=name, x=den[0], y=den[1]))
    for here in sorted(local):
        room = local[here]
        if not (room in cell_plan.coast or room in cell_plan.refused
                or room in spawns or room in in_range):
            continue
        fields = ['"prototype_parent": ROOM']
        attrs, tags = [], []
        key = cell_plan.keys[room]
        if key != biome:
            fields.append(f'"key": {_literal(NAMES[key])}')
            attrs.append(_attr("biome", key))
        if room in cell_plan.coast:
            attrs.append(_attr("coast", True))
        if room in cell_plan.refused:
            attrs.append(_attr("refused", cell_plan.refused[room]))
        if room in spawns:
            prototype, count, wait = spawns[room]
            tags.append(_tag(*SPAWN_FLAG))
            attrs.append(_attr("spawn_creatures", {prototype: count}))
            if wait is not None:
                attrs.append(_attr("spawn_wait", wait))
        tags += [_tag(key, RANGE_CATEGORY) for key in in_range.get(room, ())]
        if tags:
            fields.append(f'"tags": [{", ".join(tags)}]')
        if attrs:
            fields.append(f'"attrs": [{", ".join(attrs)}]')
        lines.append(f"    ({here[0]}, {here[1]}): {{{', '.join(fields)}}},")
    lines += ["}", ""]
    if edges:
        lines.append("EDGES = {")
        lines += [f"    {_literal(here)}: {_literal(target)}," for here, target in sorted(edges.items())]
        lines += ["}", ""]
    lines += [
        "XYMAP_DATA = {",
        f'    "zcoord": {_literal(name)},',
        '    "map": MAP,',
        *(['    "legend": {"E": EdgeNode},'] if edges else []),
        '    "prototypes": PROTOTYPES,',
        *(['    "options": {"edges": EDGES},'] if edges else []),
        "}",
        "",
    ]
    if not cell_plan.nodes:
        lines += ["GRID_NODES = ()", ""]
        return "\n".join(lines)
    lines.append("GRID_NODES = (")
    for (x, y), prototype in cell_plan.nodes:
        seed_id = SEED_ID.format(zcoord=name, x=x, y=y, prototype=prototype)
        lines.append(f"    {{\"seed_id\": {_literal(seed_id)}, \"room\": ({x - ox}, {y - oy}, "
                     f"{_literal(name)}), \"prototype\": {_literal(prototype)}}},")
    lines += [")", ""]
    return "\n".join(lines)


def map_source(atlas: Atlas, name: str) -> str:
    """A map's module by its name, with the open maps and the squares left out as they stand."""
    return source(atlas, name, plan_map(atlas, name))


def module_path(name: str, into: Path = MAPS_DIR) -> Path:
    return into / f"{name}.py"


def drifted(atlas: Atlas, name: str, path: Path) -> bool:
    """Whether the module at `path` is not what the generator writes for `name` now.

    It reads the file and writes nothing: a check that wrote the module
    first would always find it equal (LSM14).
    """
    return path.read_text(encoding="utf-8") != map_source(atlas, name)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("maps", nargs="*", help=f"maps by name (default: {', '.join(OPEN)})")
    parser.add_argument("--extraction", type=Path, default=EXTRACTION)
    parser.add_argument("--write", action="store_true",
                        help="write each map's module rather than print its plan")
    parser.add_argument("--into", type=Path, default=MAPS_DIR,
                        help="where --write puts the modules (default: world/maps/)")
    args = parser.parse_args(argv)
    unknown = [n for n in args.maps if n not in MAPS]
    if unknown:
        print(f"atlas_maps: no map named {', '.join(unknown)}; the maps are {', '.join(MAPS)}",
              file=sys.stderr)
        return 1
    try:
        atlas = load(atlas_import.read(args.extraction))
        for name in args.maps or OPEN:
            if args.write:
                path = module_path(name, args.into)
                text = map_source(atlas, name)
                path.write_text(text, encoding="utf-8")
                print(f"{name}: wrote {path.name}, {len(text.encode())} bytes")
                continue
            p = plan_map(atlas, name)
            kinds = sorted({k for ways in p.refused.values() for k in ways.values()})
            print(f"{name}: cell {p.cell}, {len(p.rooms)} rooms, {len(p.coast)} coast, "
                  f"{len(p.refused)} refusing ({', '.join(kinds) or 'none'}), "
                  f"{len(p.edges)} edge nodes, origin {p.origin}")
    except (atlas_import.BadExtraction, NotYetBuilt, UnknownMap, OffTheAtlas, Unnamed) as err:
        print(f"atlas_maps: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

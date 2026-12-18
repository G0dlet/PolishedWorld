#!/usr/bin/env python3
"""
The large surfaces' generator, its first half: what a cell of the frozen
extraction is as rooms (Large Surfaces Decomposition LS-T2; LSD3-LSD8,
LSD10, LSD12, LSD13, LSD16).

    python3 -m tools.atlas_maps                  # the open maps, from the repository root
    python3 -m tools.atlas_maps knagoz_4116      # a map by its name, with the open cells as they stand

It reads `world/atlas/knagoz.json` with `tools.atlas_import.read` and, for
one cell, says which world rooms are its own, which of them are coast, what
each room refuses and why, where the cell's edge nodes stand, and the map's
origin. The second half, which writes a map module into `world/maps/`, is
LS-T4's; until then the command prints the plan of each map it is given.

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
  the kind of a square left out (LSD12). Which open cells there are is the
  caller's: a map has edge nodes only toward cells in the same commit
  (LSD16 b).
- **Coast (LSD5)** is a step into a cell of the sea. A lake is not the
  sea, and a diagonal is not a step.
- **No river and no lake shore yet (LSD8).** A cell with a river, or one
  that borders a lake, raises `NotYetBuilt`, naming the BACKLOG entry.
- **The origin (LSD10)** is the cell's least room less one step in X and
  in Y, whether or not an edge node stands there, so the rooms stand still
  when a neighbour is opened.
- **A map's name (LSD13)** is written once, in `MAPS`, with its cell's
  point: a cell's id holds within one extraction only (Atlas QP4), so the
  name finds its cell by the point, and `cell_for` raises when the point
  finds none.

Pure functions over an `Atlas` that `load` builds once: nothing here reads
a file but `main`, and nothing writes one yet. It imports nothing of the
game, Evennia or Django; it needs SciPy, which the grid needs already
(`cKDTree`). Run it as a module from the repository root, so that
`tools.atlas_import` is found; the extraction is the repository's own
file, so `-I` is not needed here as it is for a third party's export.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import NamedTuple

from scipy.spatial import cKDTree

from tools import atlas_import

ROOT = Path(__file__).resolve().parent.parent
EXTRACTION = ROOT / "world" / "atlas" / "knagoz.json"

ROOM_KM = 0.5
DIRECTIONS = {"north": (0, 1), "east": (1, 0), "south": (0, -1), "west": (-1, 0)}
SEA = "sea"
BACKLOG_RIVERS = "Rivers and lake shores on a generated map"

# LSD13: a map's name to its cell's point in the extraction.
MAPS = {
    "knagoz_4114": (1112.63, 586.04),
    "knagoz_4115": (1124.7, 585),
    "knagoz_4116": (1123.5, 590),
    "knagoz_4117": (1136.86, 583.91),
    "knagoz_4257": (1134.36, 593.96),
}
# LSD16 (b): the maps in this commit. LS-T9 adds the other four.
OPEN = ("knagoz_4115",)
# LSD12: a world room left with no generated room, to the kind its
# neighbours state toward it. The settlement's square, at cell 4115's point.
LEFT_OUT = {(2249, 989): "settlement"}


class NotYetBuilt(Exception):
    """A cell the generator cannot write yet: a river, or a lake's shore (LSD8)."""


class UnknownMap(Exception):
    """A map's point finds no land cell in the extraction (LSD13)."""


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


def plan(atlas: Atlas, cell: int, open_cells=(), left_out=None) -> CellPlan:
    """A cell as rooms: its own, its coast, its refusals, its edge nodes, its origin."""
    left_out = dict(left_out or {})
    refuse_unbuilt(atlas, cell)
    own = rooms(atlas, cell, left_out)
    if not own:
        raise UnknownMap(f"cell {cell} has no room of its own")
    steps = [((x, y), d, (x + dx, y + dy))
             for x, y in sorted(own) for d, (dx, dy) in DIRECTIONS.items()
             if (x + dx, y + dy) not in own]
    beyond = [q for _, _, q in steps if q not in left_out]
    owner_of = dict(zip(beyond, owners(atlas, beyond)))
    coast, refused, edges = set(), {}, {}
    for room, direction, there in steps:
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
    origin = (min(x for x, _ in own) - 1, min(y for _, y in own) - 1)
    return CellPlan(cell, own, frozenset(coast), refused, edges, origin)


def plan_map(atlas: Atlas, name: str, open_maps=OPEN, left_out=None) -> CellPlan:
    """A map's plan by its name, with the maps open beside it."""
    open_cells = {cell_for(atlas, MAPS[n]) for n in open_maps}
    return plan(atlas, cell_for(atlas, MAPS[name]), open_cells,
                LEFT_OUT if left_out is None else left_out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("maps", nargs="*", help=f"maps by name (default: {', '.join(OPEN)})")
    parser.add_argument("--extraction", type=Path, default=EXTRACTION)
    args = parser.parse_args(argv)
    unknown = [n for n in args.maps if n not in MAPS]
    if unknown:
        print(f"atlas_maps: no map named {', '.join(unknown)}; the maps are {', '.join(MAPS)}",
              file=sys.stderr)
        return 1
    try:
        atlas = load(atlas_import.read(args.extraction))
        for name in args.maps or OPEN:
            p = plan_map(atlas, name)
            kinds = sorted({k for ways in p.refused.values() for k in ways.values()})
            print(f"{name}: cell {p.cell}, {len(p.rooms)} rooms, {len(p.coast)} coast, "
                  f"{len(p.refused)} refusing ({', '.join(kinds) or 'none'}), "
                  f"{len(p.edges)} edge nodes, origin {p.origin}")
    except (atlas_import.BadExtraction, NotYetBuilt, UnknownMap, OffTheAtlas) as err:
        print(f"atlas_maps: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

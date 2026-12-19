"""
The tests' two cells with a stepped border (Large Surfaces Decomposition
LS-T8; LSD9, LSD10, LSD16).

A made-up extraction of 6 x 6 km, so 12 x 12 rooms: two forest cells, West
and East, ringed by eight cells of the sea. Their points lie on a diagonal,
so the border between them is a staircase, and a room beyond it lies north
of one room and east of another: two rooms step into one edge node. West
has 19 rooms and 4 edge nodes, all four reached from two rooms; East has 21
rooms and 5 edge nodes, three of them reached from two. The figures are the
generator's, read with no table of resources or creatures, and the tests
read them against an oracle of their own (`tests/test_atlas_maps.py`).

    3 sea     1 sea      2 sea
                 9 EAST
    0 sea                4 sea
          8 WEST
    5 sea     6 sea      7 sea

The points are in the generator's frame, y growing south. The border is the
line x - y = -0.1 there, which passes through no room's centre, so no room
lies as near one point as the other.

`sources` writes the two maps with `tools.atlas_maps.source`, each with
edge nodes toward the other, and `install` puts them in `sys.modules` under
names of their own for a test's length, where `importlib.import_module`
finds them at `evennia xyzgrid add` and at every `reload` -- the deploy
path's way in, as `tests/test_grid_creatures.py` adds a generated map.

Plain data and the generator, nothing of Evennia: `tests/test_atlas_maps.py`
reads the plans with plain `unittest`. Running a written module imports
`world.maps.legend`, which needs Django's settings, so `install` is for
the tests under `evennia test`.
"""

import sys
import types
from unittest import mock

from tools import atlas_import, atlas_maps

WATER = {0: (0.2, 3.0), 1: (3.0, 0.2), 2: (5.4, 0.6), 3: (0.6, 0.6), 4: (5.8, 3.0),
         5: (0.6, 5.4), 6: (3.0, 5.8), 7: (5.4, 5.4)}
LAND = {  # id: (point, neighbours, biome)
    8: ((2.4, 3.7), [0, 3, 5, 6, 9], "forest"),
    9: ((3.6, 2.5), [1, 2, 4, 7, 8], "forest"),
}
WEST, EAST = 8, 9
ROWS = 12
NAMES = {WEST: "test_edge_west", EAST: "test_edge_east"}
MODULES = {WEST: "tests_generated_edge_west", EAST: "tests_generated_edge_east"}


def extraction():
    """The extraction in atlas_import's form."""
    cells = [[i, list(p), c, 9, biome, 30, 0, 12, 0, 0, 10, 20, []]
             for i, (p, c, biome) in sorted(LAND.items())]
    made = {
        "provenance": {k: None for k in atlas_import.PROVENANCE_KEYS},
        "cell_columns": list(atlas_import.CELL_COLUMNS),
        "cells": cells,
        "water_columns": list(atlas_import.WATER_COLUMNS),
        "water": [[i, list(p)] for i, p in sorted(WATER.items())],
        "rivers": [], "lakes": [], "routes": [], "burgs": [], "markers": [],
    }
    made["provenance"].update(height=6, width=6,
                              settings={"distanceScale": 1, "distanceUnit": "km"})
    atlas_import.check(made)
    return made


def plans():
    """The atlas, and each cell's plan with the other open beside it."""
    atlas = atlas_maps.load(extraction())
    return atlas, {cell: atlas_maps.plan(atlas, cell, set(NAMES), resources={}, creatures={})
                   for cell in NAMES}


def sources():
    """Each cell's module text, by the cell."""
    atlas, by_cell = plans()
    return {cell: atlas_maps.source(atlas, NAMES[cell], by_cell[cell], names=NAMES)
            for cell in NAMES}


def module(path, text):
    """A module of the given text, run as a map module is imported."""
    made = types.ModuleType(path)
    exec(compile(text, path, "exec"), made.__dict__)
    return made


def install(cleanup, modules=None):
    """Put the modules in `sys.modules` until `cleanup` runs; by default the
    two maps as the generator writes them. Gives back {zcoord: module path}."""
    if modules is None:
        modules = {MODULES[cell]: module(MODULES[cell], text) for cell, text in sources().items()}
    patcher = mock.patch.dict(sys.modules, modules)
    patcher.start()
    cleanup(patcher.stop)
    return {made.XYMAP_DATA["zcoord"]: path for path, made in modules.items()}

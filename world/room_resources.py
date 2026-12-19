"""
What a generated room's biome holds: the resource nodes, one to a block
(Large Surfaces Decomposition LS-T6; LSD14, Biome Fragments BF11).

This module is pure data: no Evennia imports, no logic. The generator
(`tools/atlas_maps.py`) reads it, cuts the world frame into blocks of each
row's side, and in each block picks one room of the biome for the row's
prototype; it writes the picked rooms into the map's module as
`GRID_NODES` rows, which `world/seeding.py`'s grid pass lays as it lays
`world.seed_data.GRID_NODES`. A change here is a change to a map module:
write the maps again (`python3 -m tools.atlas_maps --write`) and seed.

`RESOURCES` maps a biome key (Biome Fragments BF2) to its rows, each
(node prototype, block's side in rooms). Only `forest` is filled; a key
with no row holds no node. Each prototype is one of the nine node
prototypes in `world/prototypes.py`, so every source has its sinks already
(pillar 1), and a prototype stands once under a key, so a room holds at
most one node of it.

THE SIDES (Adam, LS-T6's STOPP 0, 2026-12-19)
---------------------------------------------
A spring is one to a block of 8 x 8 (LSD14): 51 on the peninsula, never
more than ten steps to water. The others follow how scarce the prototype
already is (its `max_yield` and `regen_interval`) and what a forest is:
wood and deadfall everywhere, stone and flint seldom, clay only where water
has cut a bank. Cell 4115 then holds 125 nodes in 112 of its 404 rooms,
none with more than two; the five cells hold 829.

    prototype         side   4115   peninsula
    spring              8       5       51
    tree                4      28      173
    stick_deadfall      4      26      172
    fiber_plant         5      18      118
    berry_bush          5      20      116
    stone_outcrop       8       8       54
    flint_scatter       8       8       53
    gourd_vine          8       7       55
    clay_bank          10       5       37
"""

RESOURCES = {
    "forest": (
        ("spring", 8),
        ("tree", 4),
        ("stick_deadfall", 4),
        ("fiber_plant", 5),
        ("berry_bush", 5),
        ("stone_outcrop", 8),
        ("flint_scatter", 8),
        ("gourd_vine", 8),
        ("clay_bank", 10),
    ),
}

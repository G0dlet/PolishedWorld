"""
What a generated room's biome holds: the resource nodes, one to a block
(Large Surfaces Decomposition LS-T6; LSD14, Biome Fragments BF11), and the
creatures, by the same rule (LS-T7; LSD15).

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

# What a biome's rooms spawn, by the same block rule (LS-T7; LSD15). A row
# is (creature prototype, block's side in rooms, count, spawn_wait, range):
# in each block the room of the key with the highest digest of its world
# coordinate and the prototype states `spawn_creatures` `{prototype: count}`
# and the `creature_spawn` flag, and `spawn_wait` when the row gives one
# (`typeclasses/scripts.py` `CreatureSpawnScript`). A range of more than
# nought steps tags the room and every room of its map within that many
# steps with the range's key (`world/creature_turn.py` `range_of`), so the
# creature follows its prey inside it and no farther (Dangerous Rooms DR7).
# Each prototype is one of `world/prototypes.py`'s creatures. A room holds
# one row at most, since it has one `spawn_wait`: the rows are tried in this
# order, and a room an earlier row has picked is passed over by a later one,
# so the rarer row stands first. On the peninsula that happens three times,
# and each time a block of 6 has no warren: cell 4116's room (2234, 969) is
# the wolf's, and (2223, 971) of 4114 and (2239, 974) of 4116 are the roe
# deer's.
#
# Adam, LS-T7's STOPP 0 (2026-12-19): rabbits as the Meadow and Edge of the
# Woods have them, between their 3 and 1, with no wait; a wolf as The Den
# has it, its wait six real hours (DRD8 (4)) and its range two steps, the
# depth of the den's three rooms. Cell 4115 has 12 warrens and 3 dens, the
# nearest den six steps from the join and its range four, each range 13
# rooms and no two sharing one. The five cells had 84 and 27; there a
# range at a coast or a cell's edge is cut short, 7 to 13 rooms, and 6
# rooms of 4117 and 4257 lie in two ranges and carry both tags.
#
# Adam, FA8 (2026-12-20; Roe Deer Decomposition RDD3): a roe deer, one to
# a block of 10, its wait half a real hour and no range, between the wolf's
# row and the rabbit's. The five cells now have 82 warrens, 27 dens and 36
# deer rooms, 4115 of them 12, 3 and 4; four deer rooms lie in a wolf's
# range, a danger to the hunter and nothing to the deer.
CREATURES = {
    "forest": (
        ("wolf", 12, 1, 21600, 2),
        ("roe_deer", 10, 1, 1800, 0),
        ("rabbit", 6, 2, None, 0),
    ),
}

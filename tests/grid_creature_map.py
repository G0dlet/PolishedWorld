"""
A two-room map whose Warren spawns creatures, for `tests/test_grid_creatures.py`
and `tests/test_grid_map.py` (World Grid Design OQ-XG12).

It is a module, not a dict in a test file, because a module is the only way a
map reaches the grid in the game: `evennia xyzgrid add` reads it with
`maps_from_module`, and the grid reads it again at every load (`xyzgrid.py`
`reload`). That is what keeps the Warren's dict and list whole; see
`world/maps/__init__.py`.

The Warren states `spawn_creatures` and the `creature_spawn` flag the
creatures' spawner reads (`typeclasses/scripts.py` `CreatureSpawnScript`), and
a list, `test_signs`, which no game code reads: it holds that a list reaches
the room as a dict does.

Not in `world.seed_data.GRID_MAPS`: the seed never passes this map, and no
database outside the tests has it.
"""

ZCOORD = "test_grid_creatures"

MAP = "\n + 0 1\n\n 0 #-#\n\n + 0 1\n"

WARREN = (0, 0)
CREATURES = {"rabbit": 2}
SIGNS = ["burrows", "droppings"]


def warren(creatures=CREATURES, signs=SIGNS):
    """The Warren's prototype, with the creatures and signs given."""
    return {
        "prototype_parent": "xyz_room",
        "key": "Warren",
        "tags": [("creature_spawn", "room_flag", None)],
        "attrs": [
            ("spawn_creatures", creatures, None, ""),
            ("test_signs", signs, None, ""),
        ],
    }


PROTOTYPES = {
    ("*", "*"): {"prototype_parent": "xyz_room", "key": "Open Ground"},
    WARREN: warren(),
}

XYMAP_DATA = {"zcoord": ZCOORD, "map": MAP, "prototypes": PROTOTYPES}

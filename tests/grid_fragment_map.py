"""
A six-room map for the facts of a room's place and an empty `desc`, for
`tests/test_grid_fragments.py` and `tests/test_grid_map.py` (Biome Fragments
Decomposition BF-T5; BFD3, BFD5).

It is a module, as `tests/grid_creature_map.py` is, because a module is the
only way a map reaches the grid in the game (`world/maps/__init__.py`).

Every room states `biome` and nothing else of `world.maps.ROOM_OWN_DATA`
but what it is here for. Each names `xyz_room` as its parent itself, with no
parent of the map's, so that Bare states no `desc` at all:

    (0, 0) Glade    -- "desc": "", no fact
    (1, 0) Shore    -- "desc": "", on a coast
    (2, 0) Ford     -- "desc": "", on a stream
    (3, 0) Oakwood  -- words of its own
    (4, 0) Hut      -- "desc": "", indoors
    (5, 0) Bare     -- no `desc`: the contrib's text, the rule's breach

Bare is the room `tests/test_grid_map.py`'s rule must find, so that the
rule's reading is never vacuous (Biome Fragments Decomposition §10,
candidate 2). It is no map's model.

Not in `world.seed_data.GRID_MAPS`: the seed never passes this map, and no
database outside the tests has it.
"""

ZCOORD = "test_grid_fragments"

MAP = "\n + 0 1 2 3 4 5\n\n 0 #-#-#-#-#-#\n\n + 0 1 2 3 4 5\n"

BIOME = "forest"
OWN_WORDS = "Old oaks stand close, their roots knuckled over the path."

GLADE = (0, 0)
SHORE = (1, 0)
FORD = (2, 0)
OAKWOOD = (3, 0)
HUT = (4, 0)
BARE = (5, 0)

# The rooms whose `desc` is empty.
EMPTY = (GLADE, SHORE, FORD, HUT)


def _attr(key, value):
    """An attribute in the form a prototype's `attrs` holds it."""
    return (key, value, None, "")


def room(key, *attrs, **desc):
    """A room of the map, keyed `forest`; `desc=...` states its `desc`."""
    prototype = {
        "prototype_parent": "xyz_room",
        "key": key,
        "attrs": [_attr("biome", BIOME), *attrs],
    }
    prototype.update(desc)
    return prototype


PROTOTYPES = {
    ("*", "*"): {"prototype_parent": "xyz_room", "key": "Open Ground"},
    GLADE: room("Glade", desc=""),
    SHORE: room("Shore", _attr("coast", True), desc=""),
    FORD: room("Ford", _attr("river", "stream"), desc=""),
    OAKWOOD: room("Oakwood", desc=OWN_WORDS),
    HUT: room("Hut", _attr("is_indoor", True), desc=""),
    BARE: room("Bare"),
}

XYMAP_DATA = {"zcoord": ZCOORD, "map": MAP, "prototypes": PROTOTYPES}

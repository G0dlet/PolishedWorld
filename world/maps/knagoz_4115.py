"""
knagoz_4115 -- cell 4115 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4115` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2235, 981) (LSD3, LSD10). 404 rooms, 25 of
them coast and 28 refusing a step; 56 edge nodes;
137 resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);
19 rooms spawning creatures, 3 of them dens with a range (LSD15, LS-T7).
"""

from world.maps.legend import EdgeNode

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7

 1 E-#
     |
 0 E-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | |
 9 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | |
 8 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | | |
 7   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 6   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 5   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 4   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 3   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 2   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 1   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 0   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 9   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | |   | | | | | | | | | | | |
 8   E-#-#-#-#-#-#-#-#-#-#-#-#   #-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | |   | | | | | | | | | | | |
 7   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 6     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | | | |
 5       E E E E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                 | | | | | | | | | | | | | | | | | | | |
 4               E E E E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                         | | | | | | | | | | | | | | | |
 3                       E E E E-#-#-#-#-#-#-#-#-#-#-#-#-E
                                 | | | | | | | | | | | |
 2                               E E E E-#-#-#-#-#-#-#-E
                                         | | | | | | |
 1                                       E E E E E-#-E
                                                   |
 0                                                 E

 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7
"""

ROOM = {
    "prototype_parent": "xyz_room",
    "key": "Forest",
    "desc": "",
    "attrs": [
        ("is_indoor", False, None, ""),
        ("is_haven", False, None, ""),
        ("thermal_regime", None, None, ""),
        ("start_distance", None, None, ""),
        ("spawn_creatures", None, None, ""),
        ("spawn_wait", None, None, ""),
        ("desc_spring", "", None, ""),
        ("desc_summer", "", None, ""),
        ("desc_autumn", "", None, ""),
        ("desc_winter", "", None, ""),
        ("biome", "forest", None, ""),
        ("atlas_cell", 4115, None, ""),
        ("height", 22, None, ""),
        ("coast", False, None, ""),
        ("river", None, None, ""),
        ("refused", None, None, ""),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 21): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (2, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (3, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (4, 8): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (4, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (5, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (6, 19): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (6, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (7, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (8, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (8, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (9, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (9, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (9, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (10, 9): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (10, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (10, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (10, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (10, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (11, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (11, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (11, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (11, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (11, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4115.2246.999", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (11, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (11, 20): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (12, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (12, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (12, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (12, 19): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (13, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "settlement"}, None, "")]},
    (13, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (13, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (13, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (13, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2246.999", "creature_range", None)]},
    (13, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (14, 7): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "settlement"}, None, "")]},
    (14, 11): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (14, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (14, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (14, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4115.2249.996", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (14, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (14, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4115.2249.996", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (14, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (15, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "settlement"}, None, "")]},
    (15, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (15, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (15, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (15, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (16, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2249.996", "creature_range", None)]},
    (16, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (17, 14): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (17, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (18, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (19, 5): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (19, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (20, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (20, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (21, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (21, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (21, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (21, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (21, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (22, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (22, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (22, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4115.2257.988", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (22, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (22, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (22, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (23, 5): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (23, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (23, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (23, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (23, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (24, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4115.2257.988", "creature_range", None)]},
    (24, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (24, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (25, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
}

EDGES = {
    (0, 18): (27, 29, "knagoz_4114"),
    (0, 19): (27, 30, "knagoz_4114"),
    (0, 20): (27, 31, "knagoz_4114"),
    (0, 21): (27, 32, "knagoz_4114"),
    (1, 7): (28, 18, "knagoz_4114"),
    (1, 8): (28, 19, "knagoz_4114"),
    (1, 9): (28, 20, "knagoz_4114"),
    (1, 10): (28, 21, "knagoz_4114"),
    (1, 11): (28, 22, "knagoz_4114"),
    (1, 12): (28, 23, "knagoz_4114"),
    (1, 13): (28, 24, "knagoz_4114"),
    (1, 14): (28, 25, "knagoz_4114"),
    (1, 15): (28, 26, "knagoz_4114"),
    (1, 16): (28, 27, "knagoz_4114"),
    (1, 17): (28, 28, "knagoz_4114"),
    (2, 6): (6, 23, "knagoz_4116"),
    (3, 5): (7, 22, "knagoz_4116"),
    (4, 5): (8, 22, "knagoz_4116"),
    (5, 5): (9, 22, "knagoz_4116"),
    (6, 5): (10, 22, "knagoz_4116"),
    (7, 4): (11, 21, "knagoz_4116"),
    (8, 4): (12, 21, "knagoz_4116"),
    (9, 4): (13, 21, "knagoz_4116"),
    (10, 4): (14, 21, "knagoz_4116"),
    (11, 3): (15, 20, "knagoz_4116"),
    (12, 3): (16, 20, "knagoz_4116"),
    (13, 3): (17, 20, "knagoz_4116"),
    (14, 3): (18, 20, "knagoz_4116"),
    (15, 2): (19, 19, "knagoz_4116"),
    (16, 2): (20, 19, "knagoz_4116"),
    (17, 2): (21, 19, "knagoz_4116"),
    (18, 2): (22, 19, "knagoz_4116"),
    (19, 1): (23, 18, "knagoz_4116"),
    (20, 1): (24, 18, "knagoz_4116"),
    (21, 1): (25, 18, "knagoz_4116"),
    (22, 1): (26, 18, "knagoz_4116"),
    (23, 1): (27, 18, "knagoz_4116"),
    (24, 0): (28, 17, "knagoz_4116"),
    (25, 1): (6, 22, "knagoz_4257"),
    (26, 2): (7, 23, "knagoz_4257"),
    (26, 11): (1, 13, "knagoz_4117"),
    (26, 12): (1, 14, "knagoz_4117"),
    (26, 13): (1, 15, "knagoz_4117"),
    (26, 14): (1, 16, "knagoz_4117"),
    (26, 15): (1, 17, "knagoz_4117"),
    (26, 16): (1, 18, "knagoz_4117"),
    (26, 17): (1, 19, "knagoz_4117"),
    (26, 18): (1, 20, "knagoz_4117"),
    (27, 3): (2, 5, "knagoz_4117"),
    (27, 4): (2, 6, "knagoz_4117"),
    (27, 5): (2, 7, "knagoz_4117"),
    (27, 6): (2, 8, "knagoz_4117"),
    (27, 7): (2, 9, "knagoz_4117"),
    (27, 8): (2, 10, "knagoz_4117"),
    (27, 9): (2, 11, "knagoz_4117"),
    (27, 10): (2, 12, "knagoz_4117"),
}

XYMAP_DATA = {
    "zcoord": "knagoz_4115",
    "map": MAP,
    "legend": {"E": EdgeNode},
    "prototypes": PROTOTYPES,
    "options": {"edges": EDGES},
}

GRID_NODES = (
    {"seed_id": "alpha.node.knagoz_4115.2236.1000.flint_scatter", "room": (1, 19, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2236.1001.tree", "room": (1, 20, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2237.989.fiber_plant", "room": (2, 8, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2237.993.gourd_vine", "room": (2, 12, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2237.995.tree", "room": (2, 14, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2237.999.fiber_plant", "room": (2, 18, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2237.1001.fishing_ground", "room": (2, 20, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2238.993.stick_deadfall", "room": (3, 12, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2238.998.rotting_log", "room": (3, 17, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2238.998.stick_deadfall", "room": (3, 17, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2238.999.berry_bush", "room": (3, 18, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2238.999.tree", "room": (3, 18, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2238.1000.tree", "room": (3, 19, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2239.991.tree", "room": (4, 10, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2239.997.stick_deadfall", "room": (4, 16, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2239.1000.gourd_vine", "room": (4, 19, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2239.1001.fishing_ground", "room": (4, 20, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2240.989.berry_bush", "room": (5, 8, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2240.990.stone_outcrop", "room": (5, 9, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2240.995.fiber_plant", "room": (5, 14, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2240.999.rotting_log", "room": (5, 18, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2241.989.stick_deadfall", "room": (6, 8, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2241.990.stick_deadfall", "room": (6, 9, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2241.994.spring", "room": (6, 13, "knagoz_4115"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4115.2241.998.stick_deadfall", "room": (6, 17, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2241.1000.spring", "room": (6, 19, "knagoz_4115"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4115.2241.1000.tree", "room": (6, 19, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2242.988.clay_bank", "room": (7, 7, "knagoz_4115"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4115.2242.994.berry_bush", "room": (7, 13, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2242.997.flint_scatter", "room": (7, 16, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2242.1000.berry_bush", "room": (7, 19, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2243.988.stone_outcrop", "room": (8, 7, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2243.988.tree", "room": (8, 7, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2243.991.fiber_plant", "room": (8, 10, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2243.993.tree", "room": (8, 12, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2243.994.stick_deadfall", "room": (8, 13, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2243.998.tree", "room": (8, 17, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2243.999.fiber_plant", "room": (8, 18, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2243.999.stone_outcrop", "room": (8, 18, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2243.1000.clay_bank", "room": (8, 19, "knagoz_4115"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4115.2243.1001.fishing_ground", "room": (8, 20, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2244.987.tree", "room": (9, 6, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2244.988.stick_deadfall", "room": (9, 7, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2244.996.berry_bush", "room": (9, 15, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2244.999.flint_scatter", "room": (9, 18, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2244.1000.berry_bush", "room": (9, 19, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2245.986.gourd_vine", "room": (10, 5, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2245.986.tree", "room": (10, 5, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2245.991.stick_deadfall", "room": (10, 10, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2245.993.tree", "room": (10, 12, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2245.996.gourd_vine", "room": (10, 15, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2245.1000.rotting_log", "room": (10, 19, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2245.1000.tree", "room": (10, 19, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2246.987.berry_bush", "room": (11, 6, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2246.991.berry_bush", "room": (11, 10, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2246.991.tree", "room": (11, 10, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2246.998.gourd_vine", "room": (11, 17, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2246.999.stone_outcrop", "room": (11, 18, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2246.1000.stick_deadfall", "room": (11, 19, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2247.990.stick_deadfall", "room": (12, 9, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2247.997.fiber_plant", "room": (12, 16, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2247.997.flint_scatter", "room": (12, 16, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2247.999.tree", "room": (12, 18, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2247.1000.fishing_ground", "room": (12, 19, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2248.985.stick_deadfall", "room": (13, 4, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2248.990.spring", "room": (13, 9, "knagoz_4115"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4115.2248.992.stone_outcrop", "room": (13, 11, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2248.995.stick_deadfall", "room": (13, 14, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2248.997.spring", "room": (13, 16, "knagoz_4115"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4115.2249.986.stick_deadfall", "room": (14, 5, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2249.991.fiber_plant", "room": (14, 10, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2249.991.rotting_log", "room": (14, 10, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2249.991.tree", "room": (14, 10, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2249.994.clay_bank", "room": (14, 13, "knagoz_4115"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4115.2249.996.fiber_plant", "room": (14, 15, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2249.998.stick_deadfall", "room": (14, 17, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2250.984.rotting_log", "room": (15, 3, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2250.984.tree", "room": (15, 3, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2250.992.berry_bush", "room": (15, 11, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2250.995.tree", "room": (15, 14, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2250.996.berry_bush", "room": (15, 15, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2250.997.tree", "room": (15, 16, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2250.999.flint_scatter", "room": (15, 18, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2251.986.berry_bush", "room": (16, 5, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2252.988.stick_deadfall", "room": (17, 7, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2252.991.stick_deadfall", "room": (17, 10, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2252.993.fiber_plant", "room": (17, 12, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2252.998.stick_deadfall", "room": (17, 17, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2252.999.gourd_vine", "room": (17, 18, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2253.985.tree", "room": (18, 4, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2253.986.fiber_plant", "room": (18, 5, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2253.988.berry_bush", "room": (18, 7, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2253.991.gourd_vine", "room": (18, 10, "knagoz_4115"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4115.2253.998.fiber_plant", "room": (18, 17, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2253.999.clay_bank", "room": (18, 18, "knagoz_4115"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4115.2253.1000.fishing_ground", "room": (18, 19, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2254.991.fiber_plant", "room": (19, 10, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2254.995.stick_deadfall", "room": (19, 14, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2254.999.tree", "room": (19, 18, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2255.985.fiber_plant", "room": (20, 4, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2255.989.fiber_plant", "room": (20, 8, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2255.990.clay_bank", "room": (20, 9, "knagoz_4115"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4115.2255.992.tree", "room": (20, 11, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2255.993.fiber_plant", "room": (20, 12, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2255.993.stick_deadfall", "room": (20, 12, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2255.995.rotting_log", "room": (20, 14, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2255.996.stick_deadfall", "room": (20, 15, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2255.998.fiber_plant", "room": (20, 17, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2255.999.flint_scatter", "room": (20, 18, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2255.999.rotting_log", "room": (20, 18, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2256.983.berry_bush", "room": (21, 2, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2256.990.tree", "room": (21, 9, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2256.992.berry_bush", "room": (21, 11, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2256.998.berry_bush", "room": (21, 17, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2256.998.stone_outcrop", "room": (21, 17, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2257.987.tree", "room": (22, 6, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2257.998.stick_deadfall", "room": (22, 17, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2257.999.fishing_ground", "room": (22, 18, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2258.984.stone_outcrop", "room": (23, 3, "knagoz_4115"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4115.2258.987.rotting_log", "room": (23, 6, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2258.987.stick_deadfall", "room": (23, 6, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2258.988.tree", "room": (23, 7, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2258.998.tree", "room": (23, 17, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2259.982.rotting_log", "room": (24, 1, "knagoz_4115"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4115.2259.983.stick_deadfall", "room": (24, 2, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2259.985.flint_scatter", "room": (24, 4, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2259.988.stick_deadfall", "room": (24, 7, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2259.991.berry_bush", "room": (24, 10, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2259.998.berry_bush", "room": (24, 17, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2260.983.spring", "room": (25, 2, "knagoz_4115"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4115.2260.992.tree", "room": (25, 11, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2260.999.fishing_ground", "room": (25, 18, "knagoz_4115"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4115.2261.988.berry_bush", "room": (26, 7, "knagoz_4115"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4115.2261.988.fiber_plant", "room": (26, 7, "knagoz_4115"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4115.2261.990.stick_deadfall", "room": (26, 9, "knagoz_4115"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4115.2261.991.flint_scatter", "room": (26, 10, "knagoz_4115"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4115.2261.991.stone_outcrop", "room": (26, 10, "knagoz_4115"), "prototype": "stone_outcrop"},
)

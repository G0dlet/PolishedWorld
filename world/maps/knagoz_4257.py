"""
knagoz_4257 -- cell 4257 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4257` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2254, 960) (LSD3, LSD10). 417 rooms, 37 of
them coast and 37 refusing a step; 36 edge nodes;
157 resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);
22 rooms spawning creatures, 4 of them dens with a range (LSD15, LS-T7).
"""

from world.maps.legend import EdgeNode

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5

 4               E E E E E
                 | | | | |
 3             E-#-#-#-#-#-E E E E
               | | | | | | | | | |
 2           E-#-#-#-#-#-#-#-#-#-#-E E E E
               | | | | | | | | | | | | | |
 1           E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E E E E
             | | | | | | | | | | | | | | | | | | |
 0         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E E
             | | | | | | | | | | | | | | | | | | | | |
 9         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
             | | | | | | | | | | | | | | | | | | | | |
 8         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
           | | | | | | | | | | | | | | | | | | | | | |
 7       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
           | | | | | | | | | | | | | | | | | | | | | |
 6       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
           | | | | | | | | | | | | | | | | | | | | | |
 5       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | | | | | | |
 4     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | | | | | | |
 3     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | | | | | | |
 2     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | |
 1   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | |
 0   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | |
 9 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | |
 8 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | |
 7 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | | | | | |
 6       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
             | | | | | | | | | | | | | | | | | | |
 5           #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                 | | | | | | | | | | | | | | |
 4               #-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                     | | | | | | | | | | | |
 3                   #-#-#-#-#-#-#-#-#-#-#-#
                         | | | | | | | |
 2                       #-#-#-#-#-#-#-#
                             | | | |
 1                           #-#-#-#

 0

 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5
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
        ("atlas_cell", 4257, None, ""),
        ("height", 35, None, ""),
        ("coast", False, None, ""),
        ("river", None, None, ""),
        ("refused", None, None, ""),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 7): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (2, 7): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (3, 6): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (4, 6): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (4, 11): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (5, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (5, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (5, 20): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (6, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (7, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (7, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (8, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (8, 20): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (9, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (10, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (11, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (12, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (12, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (13, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (13, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (13, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (13, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (13, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (14, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (14, 2): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2269.963", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (14, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (14, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (14, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (14, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (14, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (14, 22): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2268.982", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (15, 1): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (15, 2): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (15, 3): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2269.963", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (15, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (15, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (15, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (15, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2268.982", "creature_range", None)]},
    (16, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (16, 2): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (16, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None)]},
    (16, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None), ("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (16, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (16, 20): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (17, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (17, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2269.963", "creature_range", None), ("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (17, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (17, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (18, 2): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (18, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (18, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2272.964", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (18, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (18, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (19, 3): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (19, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2272.964", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (19, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (20, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (20, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2272.964", "creature_range", None)]},
    (20, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (21, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (21, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (21, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (21, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (21, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (22, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (22, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (22, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2276.976", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (22, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (22, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (23, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (23, 6): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (23, 7): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (23, 8): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (23, 9): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (23, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (23, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (23, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (23, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4257.2276.976", "creature_range", None)]},
    (24, 9): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (24, 10): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 11): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 12): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 13): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 14): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4257.2276.976", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (24, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (25, 15): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (25, 16): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (25, 17): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (25, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (25, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
}

EDGES = {
    (0, 7): (23, 3, "knagoz_4116"),
    (0, 8): (23, 4, "knagoz_4116"),
    (0, 9): (23, 5, "knagoz_4116"),
    (1, 10): (24, 6, "knagoz_4116"),
    (1, 11): (24, 7, "knagoz_4116"),
    (2, 12): (25, 8, "knagoz_4116"),
    (2, 13): (25, 9, "knagoz_4116"),
    (2, 14): (25, 10, "knagoz_4116"),
    (3, 15): (26, 11, "knagoz_4116"),
    (3, 16): (26, 12, "knagoz_4116"),
    (3, 17): (26, 13, "knagoz_4116"),
    (4, 18): (27, 14, "knagoz_4116"),
    (4, 19): (27, 15, "knagoz_4116"),
    (4, 20): (27, 16, "knagoz_4116"),
    (5, 21): (28, 17, "knagoz_4116"),
    (5, 22): (24, 1, "knagoz_4115"),
    (6, 23): (25, 2, "knagoz_4115"),
    (7, 24): (26, 3, "knagoz_4115"),
    (8, 24): (2, 5, "knagoz_4117"),
    (9, 24): (3, 5, "knagoz_4117"),
    (10, 24): (4, 5, "knagoz_4117"),
    (11, 24): (5, 5, "knagoz_4117"),
    (12, 23): (6, 4, "knagoz_4117"),
    (13, 23): (7, 4, "knagoz_4117"),
    (14, 23): (8, 4, "knagoz_4117"),
    (15, 23): (9, 4, "knagoz_4117"),
    (16, 22): (10, 3, "knagoz_4117"),
    (17, 22): (11, 3, "knagoz_4117"),
    (18, 22): (12, 3, "knagoz_4117"),
    (19, 22): (13, 3, "knagoz_4117"),
    (20, 21): (14, 2, "knagoz_4117"),
    (21, 21): (15, 2, "knagoz_4117"),
    (22, 21): (16, 2, "knagoz_4117"),
    (23, 21): (17, 2, "knagoz_4117"),
    (24, 20): (18, 1, "knagoz_4117"),
    (25, 20): (19, 1, "knagoz_4117"),
}

XYMAP_DATA = {
    "zcoord": "knagoz_4257",
    "map": MAP,
    "legend": {"E": EdgeNode},
    "prototypes": PROTOTYPES,
    "options": {"edges": EDGES},
}

GRID_NODES = (
    {"seed_id": "alpha.node.knagoz_4257.2255.967.fishing_ground", "room": (1, 7, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2255.968.fiber_plant", "room": (1, 8, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2255.969.berry_bush", "room": (1, 9, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2256.969.stick_deadfall", "room": (2, 9, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2257.966.fishing_ground", "room": (3, 6, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2257.969.tree", "room": (3, 9, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2257.970.stick_deadfall", "room": (3, 10, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2258.968.berry_bush", "room": (4, 8, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2258.968.clay_bank", "room": (4, 8, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2258.968.flint_scatter", "room": (4, 8, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2258.975.stick_deadfall", "room": (4, 15, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2259.966.fiber_plant", "room": (5, 6, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2259.966.flint_scatter", "room": (5, 6, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2259.966.tree", "room": (5, 6, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2259.967.stick_deadfall", "room": (5, 7, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2259.973.clay_bank", "room": (5, 13, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2259.974.tree", "room": (5, 14, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2260.966.rotting_log", "room": (6, 6, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2260.969.fiber_plant", "room": (6, 9, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2260.970.berry_bush", "room": (6, 10, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2260.972.stone_outcrop", "room": (6, 12, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2260.975.stone_outcrop", "room": (6, 15, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2260.980.gourd_vine", "room": (6, 20, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2261.964.fishing_ground", "room": (7, 4, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2261.965.stick_deadfall", "room": (7, 5, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2261.965.stone_outcrop", "room": (7, 5, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2261.968.gourd_vine", "room": (7, 8, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2261.972.rotting_log", "room": (7, 12, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2261.972.tree", "room": (7, 12, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2261.975.fiber_plant", "room": (7, 15, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2261.976.stick_deadfall", "room": (7, 16, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2261.977.fiber_plant", "room": (7, 17, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2261.979.stick_deadfall", "room": (7, 19, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2261.980.berry_bush", "room": (7, 20, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2261.983.tree", "room": (7, 23, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2262.964.fishing_ground", "room": (8, 4, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2262.971.clay_bank", "room": (8, 11, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2262.971.stick_deadfall", "room": (8, 11, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2262.973.spring", "room": (8, 13, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2262.975.berry_bush", "room": (8, 15, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2262.983.fiber_plant", "room": (8, 23, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2263.964.spring", "room": (9, 4, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2263.964.tree", "room": (9, 4, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2263.965.fiber_plant", "room": (9, 5, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2263.968.tree", "room": (9, 8, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2263.969.spring", "room": (9, 9, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2263.969.stick_deadfall", "room": (9, 9, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2263.971.stone_outcrop", "room": (9, 11, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2263.976.berry_bush", "room": (9, 16, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2263.978.tree", "room": (9, 18, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2263.981.berry_bush", "room": (9, 21, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2264.965.berry_bush", "room": (10, 5, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2264.967.clay_bank", "room": (10, 7, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2264.972.stick_deadfall", "room": (10, 12, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2264.973.berry_bush", "room": (10, 13, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2264.975.rotting_log", "room": (10, 15, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2264.975.stick_deadfall", "room": (10, 15, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2264.978.stick_deadfall", "room": (10, 18, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2264.981.flint_scatter", "room": (10, 21, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2265.962.fishing_ground", "room": (11, 2, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2265.963.gourd_vine", "room": (11, 3, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2265.965.stick_deadfall", "room": (11, 5, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2265.966.rotting_log", "room": (11, 6, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2265.967.tree", "room": (11, 7, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2265.969.flint_scatter", "room": (11, 9, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2265.972.tree", "room": (11, 12, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2266.963.berry_bush", "room": (12, 3, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2266.963.fiber_plant", "room": (12, 3, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2266.963.tree", "room": (12, 3, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2266.975.fiber_plant", "room": (12, 15, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2266.976.gourd_vine", "room": (12, 16, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2267.962.gourd_vine", "room": (13, 2, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2267.964.spring", "room": (13, 4, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2267.970.tree", "room": (13, 10, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2267.974.stick_deadfall", "room": (13, 14, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2267.976.stone_outcrop", "room": (13, 16, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2267.978.fiber_plant", "room": (13, 18, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2267.979.stick_deadfall", "room": (13, 19, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2268.961.fishing_ground", "room": (14, 1, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2268.963.flint_scatter", "room": (14, 3, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2268.964.berry_bush", "room": (14, 4, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2268.966.stick_deadfall", "room": (14, 6, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2268.968.fiber_plant", "room": (14, 8, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2268.969.berry_bush", "room": (14, 9, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2268.970.stick_deadfall", "room": (14, 10, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2268.978.tree", "room": (14, 18, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2268.982.tree", "room": (14, 22, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2269.962.stick_deadfall", "room": (15, 2, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2269.962.stone_outcrop", "room": (15, 2, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2269.965.rotting_log", "room": (15, 5, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2269.974.berry_bush", "room": (15, 14, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2269.980.berry_bush", "room": (15, 20, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2269.982.stick_deadfall", "room": (15, 22, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2270.962.fiber_plant", "room": (16, 2, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2270.962.tree", "room": (16, 2, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2270.967.tree", "room": (16, 7, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2270.969.fiber_plant", "room": (16, 9, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2270.975.spring", "room": (16, 15, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2271.962.fishing_ground", "room": (17, 2, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2271.966.spring", "room": (17, 6, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2271.975.fiber_plant", "room": (17, 15, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2271.976.tree", "room": (17, 16, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2272.963.flint_scatter", "room": (18, 3, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2272.968.tree", "room": (18, 8, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2272.973.flint_scatter", "room": (18, 13, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2272.973.stick_deadfall", "room": (18, 13, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2272.973.tree", "room": (18, 13, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2272.976.berry_bush", "room": (18, 16, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2272.981.tree", "room": (18, 21, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2273.963.fishing_ground", "room": (19, 3, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2273.964.berry_bush", "room": (19, 4, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2273.965.stick_deadfall", "room": (19, 5, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2273.967.berry_bush", "room": (19, 7, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2273.968.gourd_vine", "room": (19, 8, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2273.977.fiber_plant", "room": (19, 17, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2273.981.stone_outcrop", "room": (19, 21, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2274.964.spring", "room": (20, 4, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2274.969.stick_deadfall", "room": (20, 9, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2274.971.berry_bush", "room": (20, 11, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2274.972.clay_bank", "room": (20, 12, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2274.975.stick_deadfall", "room": (20, 15, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2274.978.stick_deadfall", "room": (20, 18, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2274.978.tree", "room": (20, 18, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2275.965.clay_bank", "room": (21, 5, "knagoz_4257"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4257.2275.965.gourd_vine", "room": (21, 5, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2275.965.stick_deadfall", "room": (21, 5, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2275.965.stone_outcrop", "room": (21, 5, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2275.967.tree", "room": (21, 7, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2275.968.tree", "room": (21, 8, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2275.969.fiber_plant", "room": (21, 9, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2275.972.rotting_log", "room": (21, 12, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2275.979.gourd_vine", "room": (21, 19, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2276.965.fishing_ground", "room": (22, 5, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2276.966.fiber_plant", "room": (22, 6, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2276.968.stick_deadfall", "room": (22, 8, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2276.971.stone_outcrop", "room": (22, 11, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2276.972.spring", "room": (22, 12, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2276.973.gourd_vine", "room": (22, 13, "knagoz_4257"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4257.2276.973.tree", "room": (22, 13, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2276.979.fiber_plant", "room": (22, 19, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2276.980.tree", "room": (22, 20, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2277.967.fishing_ground", "room": (23, 7, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2277.970.tree", "room": (23, 10, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2277.971.rotting_log", "room": (23, 11, "knagoz_4257"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4257.2277.971.stick_deadfall", "room": (23, 11, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2277.972.fiber_plant", "room": (23, 12, "knagoz_4257"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4257.2277.975.tree", "room": (23, 15, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2277.976.berry_bush", "room": (23, 16, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2277.976.flint_scatter", "room": (23, 16, "knagoz_4257"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4257.2278.970.fishing_ground", "room": (24, 10, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2278.971.fishing_ground", "room": (24, 11, "knagoz_4257"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4257.2278.975.spring", "room": (24, 15, "knagoz_4257"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4257.2278.976.berry_bush", "room": (24, 16, "knagoz_4257"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4257.2278.976.tree", "room": (24, 16, "knagoz_4257"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4257.2278.977.stick_deadfall", "room": (24, 17, "knagoz_4257"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4257.2278.979.stone_outcrop", "room": (24, 19, "knagoz_4257"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4257.2279.976.fishing_ground", "room": (25, 16, "knagoz_4257"), "prototype": "fishing_ground"},
)

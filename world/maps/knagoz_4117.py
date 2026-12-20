"""
knagoz_4117 -- cell 4117 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4117` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2260, 979) (LSD3, LSD10). 540 rooms, 42 of
them coast and 42 refusing a step; 34 edge nodes;
196 resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);
28 rooms spawning creatures, 8 of them dens with a range (LSD15, LS-T7).
"""

from world.maps.legend import EdgeNode

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7

 8                       #-#-#-#
                         | | | |
 7               #-#-#-#-#-#-#-#-#
                 | | | | | | | | |
 6             #-#-#-#-#-#-#-#-#-#-#
               | | | | | | | | | | |
 5           #-#-#-#-#-#-#-#-#-#-#-#-#
             | | | | | | | | | | | | |
 4         #-#-#-#-#-#-#-#-#-#-#-#-#-#-#
           | | | | | | | | | | | | | | |
 3       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | |
 2     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | |
 1   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | |
 0 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | |
 9 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | |
 8 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | |
 7 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | |
 6 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | | |
 5 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | | | |
 4 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | | | | |
 3 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | | | | | | | |
 2   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | | |
 1   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | | |
 0   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 9   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 8   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 7   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | |
 6   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | |
 5   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | |
 4     E E E E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
               | | | | | | | | | | | | | | | | | |
 3             E E E E-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                       | | | | | | | | | | | | |
 2                     E E E E-#-#-#-#-#-#-#-#-#
                               | | | | | | |
 1                             E E E E-#-#-#
                                       | |
 0                                     E E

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
        ("atlas_cell", 4117, None, ""),
        ("height", 31, None, ""),
        ("coast", False, None, ""),
        ("river", None, None, ""),
        ("refused", None, None, ""),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (1, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (1, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None), ("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (1, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None)]},
    (1, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2261.997", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (1, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None)]},
    (1, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None)]},
    (1, 21): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (2, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (2, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (2, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2262.994", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (2, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (2, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None), ("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (2, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None)]},
    (2, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2261.997", "creature_range", None)]},
    (2, 22): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (3, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (3, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (3, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (3, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2261.997", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (3, 23): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (4, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2262.994", "creature_range", None)]},
    (4, 24): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (5, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (5, 25): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (6, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (6, 26): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (7, 23): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (7, 27): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, "")]},
    (8, 27): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (9, 5): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (9, 25): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (9, 27): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (10, 27): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (11, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (11, 26): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)]},
    (11, 27): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)]},
    (11, 28): {"prototype_parent": ROOM, "key": "Shore", "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2271.1007", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "west": "sea"}, None, ""), ("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (12, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (12, 20): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (12, 27): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)]},
    (12, 28): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (13, 3): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (13, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (13, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (13, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (13, 24): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (13, 28): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2271.1007", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (14, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (14, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (14, 14): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2274.993", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (14, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (14, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (14, 28): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (15, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (15, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (15, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2274.993", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (15, 27): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (16, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (16, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2274.993", "creature_range", None)]},
    (16, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (16, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (16, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (16, 23): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (16, 26): {"prototype_parent": ROOM, "key": "Shore", "tags": [("creature_spawn", "room_flag", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (17, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (17, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (17, 18): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2277.997", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (17, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (17, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (17, 25): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (18, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (18, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (18, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (18, 24): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (19, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (19, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2277.997", "creature_range", None)]},
    (19, 23): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (20, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (20, 8): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (20, 21): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (20, 22): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (21, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (21, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2283.982", "creature_range", None)]},
    (21, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (22, 2): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2283.982", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (22, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2283.982", "creature_range", None)]},
    (22, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2283.982", "creature_range", None)]},
    (22, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)]},
    (22, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (23, 3): {"prototype_parent": ROOM, "key": "Shore", "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2283.982", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, ""), ("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (23, 4): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2283.982", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (23, 5): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2283.982", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (23, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (23, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (23, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)]},
    (23, 16): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)]},
    (23, 17): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)]},
    (23, 18): {"prototype_parent": ROOM, "key": "Shore", "tags": [("creature_spawn", "room_flag", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (24, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (24, 6): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (24, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (24, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2285.992", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (24, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None), ("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (24, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)]},
    (24, 16): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2284.995", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (24, 17): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (25, 7): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (25, 8): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (25, 9): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (25, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (25, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (25, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4117.2285.992", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (25, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (25, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None), ("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (25, 16): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2284.995", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (26, 10): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (26, 11): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (26, 12): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"east": "sea"}, None, "")]},
    (26, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (26, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)]},
    (26, 15): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (27, 13): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4117.2285.992", "creature_range", None)], "attrs": [("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (27, 14): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
}

EDGES = {
    (0, 13): (25, 11, "knagoz_4115"),
    (0, 14): (25, 12, "knagoz_4115"),
    (0, 15): (25, 13, "knagoz_4115"),
    (0, 16): (25, 14, "knagoz_4115"),
    (0, 17): (25, 15, "knagoz_4115"),
    (0, 18): (25, 16, "knagoz_4115"),
    (0, 19): (25, 17, "knagoz_4115"),
    (0, 20): (25, 18, "knagoz_4115"),
    (1, 5): (26, 3, "knagoz_4115"),
    (1, 6): (26, 4, "knagoz_4115"),
    (1, 7): (26, 5, "knagoz_4115"),
    (1, 8): (26, 6, "knagoz_4115"),
    (1, 9): (26, 7, "knagoz_4115"),
    (1, 10): (26, 8, "knagoz_4115"),
    (1, 11): (26, 9, "knagoz_4115"),
    (1, 12): (26, 10, "knagoz_4115"),
    (2, 4): (8, 23, "knagoz_4257"),
    (3, 4): (9, 23, "knagoz_4257"),
    (4, 4): (10, 23, "knagoz_4257"),
    (5, 4): (11, 23, "knagoz_4257"),
    (6, 3): (12, 22, "knagoz_4257"),
    (7, 3): (13, 22, "knagoz_4257"),
    (8, 3): (14, 22, "knagoz_4257"),
    (9, 3): (15, 22, "knagoz_4257"),
    (10, 2): (16, 21, "knagoz_4257"),
    (11, 2): (17, 21, "knagoz_4257"),
    (12, 2): (18, 21, "knagoz_4257"),
    (13, 2): (19, 21, "knagoz_4257"),
    (14, 1): (20, 20, "knagoz_4257"),
    (15, 1): (21, 20, "knagoz_4257"),
    (16, 1): (22, 20, "knagoz_4257"),
    (17, 1): (23, 20, "knagoz_4257"),
    (18, 0): (24, 19, "knagoz_4257"),
    (19, 0): (25, 19, "knagoz_4257"),
}

XYMAP_DATA = {
    "zcoord": "knagoz_4117",
    "map": MAP,
    "legend": {"E": EdgeNode},
    "prototypes": PROTOTYPES,
    "options": {"edges": EDGES},
}

GRID_NODES = (
    {"seed_id": "alpha.node.knagoz_4117.2261.996.stick_deadfall", "room": (1, 17, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2261.999.spring", "room": (1, 20, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2262.994.fiber_plant", "room": (2, 15, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2262.1000.berry_bush", "room": (2, 21, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2262.1000.stick_deadfall", "room": (2, 21, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2263.987.tree", "room": (3, 8, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2263.990.stone_outcrop", "room": (3, 11, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2263.992.stick_deadfall", "room": (3, 13, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2263.993.spring", "room": (3, 14, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2263.1001.fiber_plant", "room": (3, 22, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2264.986.stick_deadfall", "room": (4, 7, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2264.987.clay_bank", "room": (4, 8, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2264.989.gourd_vine", "room": (4, 10, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2264.990.gourd_vine", "room": (4, 11, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2264.990.tree", "room": (4, 11, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2264.993.tree", "room": (4, 14, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2264.995.stick_deadfall", "room": (4, 16, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2264.996.tree", "room": (4, 17, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2264.1000.tree", "room": (4, 21, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2264.1003.fiber_plant", "room": (4, 24, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2265.987.flint_scatter", "room": (5, 8, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2265.989.fiber_plant", "room": (5, 10, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2265.990.tree", "room": (5, 11, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2265.994.tree", "room": (5, 15, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2265.998.stick_deadfall", "room": (5, 19, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2265.999.gourd_vine", "room": (5, 20, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2265.999.stone_outcrop", "room": (5, 20, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2266.984.stick_deadfall", "room": (6, 5, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2266.985.tree", "room": (6, 6, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2266.987.berry_bush", "room": (6, 8, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2266.992.gourd_vine", "room": (6, 13, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2266.998.gourd_vine", "room": (6, 19, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2266.999.tree", "room": (6, 20, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2266.1000.fiber_plant", "room": (6, 21, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2266.1003.stick_deadfall", "room": (6, 24, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2266.1004.fiber_plant", "room": (6, 25, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2267.986.gourd_vine", "room": (7, 7, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2267.989.stick_deadfall", "room": (7, 10, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2267.990.berry_bush", "room": (7, 11, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2267.990.stick_deadfall", "room": (7, 11, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2267.996.berry_bush", "room": (7, 17, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2267.996.stick_deadfall", "room": (7, 17, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1000.stick_deadfall", "room": (7, 21, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1002.berry_bush", "room": (7, 23, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1002.clay_bank", "room": (7, 23, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1002.flint_scatter", "room": (7, 23, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1004.tree", "room": (7, 25, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1006.berry_bush", "room": (7, 27, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1006.stick_deadfall", "room": (7, 27, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2267.1006.stone_outcrop", "room": (7, 27, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2268.985.spring", "room": (8, 6, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2268.986.fiber_plant", "room": (8, 7, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2268.1001.tree", "room": (8, 22, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2268.1004.stick_deadfall", "room": (8, 25, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2269.986.stone_outcrop", "room": (9, 7, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2269.990.clay_bank", "room": (9, 11, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2269.991.tree", "room": (9, 12, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2269.992.fiber_plant", "room": (9, 13, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2269.996.tree", "room": (9, 17, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2269.1002.berry_bush", "room": (9, 23, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2269.1005.spring", "room": (9, 26, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2270.986.tree", "room": (10, 7, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2270.989.spring", "room": (10, 10, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2270.992.tree", "room": (10, 13, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2270.993.stone_outcrop", "room": (10, 14, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2270.998.flint_scatter", "room": (10, 19, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2270.1001.fiber_plant", "room": (10, 22, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2271.982.stone_outcrop", "room": (11, 3, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2271.987.stick_deadfall", "room": (11, 8, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2271.990.berry_bush", "room": (11, 11, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2271.990.fiber_plant", "room": (11, 11, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2271.993.stick_deadfall", "room": (11, 14, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2271.996.berry_bush", "room": (11, 17, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2271.998.stick_deadfall", "room": (11, 19, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2271.1001.spring", "room": (11, 22, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2271.1005.flint_scatter", "room": (11, 26, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2271.1007.stick_deadfall", "room": (11, 28, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2272.984.fiber_plant", "room": (12, 5, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2272.984.stick_deadfall", "room": (12, 5, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2272.986.spring", "room": (12, 7, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2272.987.berry_bush", "room": (12, 8, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2272.995.fiber_plant", "room": (12, 16, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2272.1000.tree", "room": (12, 21, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2272.1003.stick_deadfall", "room": (12, 24, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2272.1004.tree", "room": (12, 25, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2272.1006.berry_bush", "room": (12, 27, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2272.1007.fiber_plant", "room": (12, 28, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2273.992.tree", "room": (13, 13, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2273.999.stone_outcrop", "room": (13, 20, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2273.999.tree", "room": (13, 20, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2273.1003.berry_bush", "room": (13, 24, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2273.1006.gourd_vine", "room": (13, 27, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2273.1006.stone_outcrop", "room": (13, 27, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2273.1007.spring", "room": (13, 28, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2274.982.clay_bank", "room": (14, 3, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2274.994.stick_deadfall", "room": (14, 15, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2274.997.berry_bush", "room": (14, 18, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2274.1001.spring", "room": (14, 22, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2274.1002.fiber_plant", "room": (14, 23, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2274.1007.flint_scatter", "room": (14, 28, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2274.1007.gourd_vine", "room": (14, 28, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2275.987.tree", "room": (15, 8, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2275.994.gourd_vine", "room": (15, 15, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2275.997.fiber_plant", "room": (15, 18, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2275.997.stick_deadfall", "room": (15, 18, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2275.998.flint_scatter", "room": (15, 19, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2275.1004.fiber_plant", "room": (15, 25, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2275.1006.stick_deadfall", "room": (15, 27, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2276.982.berry_bush", "room": (16, 3, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2276.982.fiber_plant", "room": (16, 3, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2276.988.berry_bush", "room": (16, 9, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2276.990.tree", "room": (16, 11, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2276.996.fiber_plant", "room": (16, 17, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2276.1000.tree", "room": (16, 21, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2276.1004.gourd_vine", "room": (16, 25, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2276.1005.berry_bush", "room": (16, 26, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2276.1005.stick_deadfall", "room": (16, 26, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2276.1005.tree", "room": (16, 26, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2277.981.stick_deadfall", "room": (17, 2, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2277.983.stick_deadfall", "room": (17, 4, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2277.983.tree", "room": (17, 4, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2277.987.flint_scatter", "room": (17, 8, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2277.988.stick_deadfall", "room": (17, 9, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2277.991.berry_bush", "room": (17, 12, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2277.992.stick_deadfall", "room": (17, 13, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2277.995.spring", "room": (17, 16, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2277.998.clay_bank", "room": (17, 19, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2277.1000.clay_bank", "room": (17, 21, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2277.1004.tree", "room": (17, 25, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2278.982.berry_bush", "room": (18, 3, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2278.984.tree", "room": (18, 5, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2278.988.fiber_plant", "room": (18, 9, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2278.991.tree", "room": (18, 12, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2278.1000.stick_deadfall", "room": (18, 21, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2278.1003.stone_outcrop", "room": (18, 24, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2278.1003.tree", "room": (18, 24, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2279.982.flint_scatter", "room": (19, 3, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2279.986.stick_deadfall", "room": (19, 7, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2279.989.berry_bush", "room": (19, 10, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2279.989.stone_outcrop", "room": (19, 10, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2279.996.stick_deadfall", "room": (19, 17, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2279.999.tree", "room": (19, 20, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2279.1001.berry_bush", "room": (19, 22, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2279.1002.stick_deadfall", "room": (19, 23, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2280.980.fiber_plant", "room": (20, 1, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2280.980.spring", "room": (20, 1, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2280.980.stick_deadfall", "room": (20, 1, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2280.995.tree", "room": (20, 16, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2280.1001.stick_deadfall", "room": (20, 22, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2281.982.stick_deadfall", "room": (21, 3, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2281.983.flint_scatter", "room": (21, 4, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2281.986.gourd_vine", "room": (21, 7, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2281.996.tree", "room": (21, 17, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2281.999.clay_bank", "room": (21, 20, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2281.999.flint_scatter", "room": (21, 20, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2281.999.spring", "room": (21, 20, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2282.981.gourd_vine", "room": (22, 2, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2282.981.stone_outcrop", "room": (22, 2, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2282.982.tree", "room": (22, 3, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2282.984.fiber_plant", "room": (22, 5, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2282.986.spring", "room": (22, 7, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2282.991.berry_bush", "room": (22, 12, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2282.991.stick_deadfall", "room": (22, 12, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2282.996.berry_bush", "room": (22, 17, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2282.997.fiber_plant", "room": (22, 18, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2282.998.gourd_vine", "room": (22, 19, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2283.982.berry_bush", "room": (23, 3, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2283.982.stick_deadfall", "room": (23, 3, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2283.988.clay_bank", "room": (23, 9, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2283.990.berry_bush", "room": (23, 11, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2283.991.gourd_vine", "room": (23, 12, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2283.992.tree", "room": (23, 13, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2283.993.stick_deadfall", "room": (23, 14, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2283.995.fiber_plant", "room": (23, 16, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2283.996.flint_scatter", "room": (23, 17, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2283.997.berry_bush", "room": (23, 18, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2284.984.gourd_vine", "room": (24, 5, "knagoz_4117"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4117.2284.984.tree", "room": (24, 5, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2284.989.tree", "room": (24, 10, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2284.990.fiber_plant", "room": (24, 11, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2284.992.stone_outcrop", "room": (24, 13, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2284.996.clay_bank", "room": (24, 17, "knagoz_4117"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4117.2285.986.fiber_plant", "room": (25, 7, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2285.986.tree", "room": (25, 7, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2285.988.stick_deadfall", "room": (25, 9, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2285.994.stick_deadfall", "room": (25, 15, "knagoz_4117"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4117.2286.989.berry_bush", "room": (26, 10, "knagoz_4117"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4117.2286.989.fiber_plant", "room": (26, 10, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2286.989.stone_outcrop", "room": (26, 10, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2286.990.tree", "room": (26, 11, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2286.992.fiber_plant", "room": (26, 13, "knagoz_4117"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4117.2286.993.stone_outcrop", "room": (26, 14, "knagoz_4117"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4117.2286.994.spring", "room": (26, 15, "knagoz_4117"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4117.2287.992.flint_scatter", "room": (27, 13, "knagoz_4117"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4117.2287.992.tree", "room": (27, 13, "knagoz_4117"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4117.2287.993.stick_deadfall", "room": (27, 14, "knagoz_4117"), "prototype": "stick_deadfall"},
)

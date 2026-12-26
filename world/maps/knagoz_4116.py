"""
knagoz_4116 -- cell 4116 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4116` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2231, 964) (LSD3, LSD10). 436 rooms, 23 of
them coast and 23 refusing a step; 55 edge nodes;
157 resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);
22 rooms spawning creatures, 6 of them dens with a range (LSD15, LS-T7).
"""

from world.maps.legend import EdgeNode

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9

 4             E
               |
 3           E-#-E E E E
               | | | | |
 2           E-#-#-#-#-#-E E E E
               | | | | | | | | |
 1           E-#-#-#-#-#-#-#-#-#-E E E E
             | | | | | | | | | | | | | |
 0         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E E E E
             | | | | | | | | | | | | | | | | | |
 9         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E E E E E
             | | | | | | | | | | | | | | | | | | | | | | |
 8         E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | | | | | | |
 7       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | | | | | | |
 6       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | | | | | |
 5       E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | | | | |
 4     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | | | | |
 3     E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 2   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 1   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 0   E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | | |
 9 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | | |
 8 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | | |
 7 E-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | |
 6   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | |
 5       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | |
 4         #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                   | | | | | | | | | | | | | | | |
 3                 #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                           | | | | | | | | | |
 2                         #-#-#-#-#-#-#-#-#-#
                                 | | | | |
 1                               #-#-#-#-#

 0

 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9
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
        ("atlas_cell", 4116, None, ""),
        ("height", 22, None, ""),
        ("coast", False, None, ""),
        ("river", None, None, ""),
        ("refused", None, None, ""),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 6): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (2, 6): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (2, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (3, 5): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (3, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2234.970", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (3, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (3, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (4, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (4, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (4, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (4, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (5, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (5, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2234.970", "creature_range", None)]},
    (5, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (5, 19): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (6, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (6, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (6, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (6, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (7, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (7, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (7, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (7, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (7, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (7, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2238.976", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (7, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (7, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (8, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (8, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (8, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (8, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (8, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (8, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (8, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (8, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (9, 3): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (9, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (9, 5): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2240.969", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (9, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (9, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (9, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2238.976", "creature_range", None)]},
    (10, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (10, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (10, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (10, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (10, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (11, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (11, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2240.969", "creature_range", None)]},
    (11, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (11, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (12, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (12, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (12, 8): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (12, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (12, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (12, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (13, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (13, 18): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (13, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (13, 20): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2244.984", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (13, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (14, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (14, 19): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (14, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (14, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (15, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (15, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (15, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 11): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2244.984", "creature_range", None)]},
    (16, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (16, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (16, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (16, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (17, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (17, 2): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (17, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (17, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2248.968", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (17, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (17, 6): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (18, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (18, 2): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (18, 3): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (18, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (18, 5): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (18, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (18, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (19, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (19, 4): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2248.968", "creature_range", None)]},
    (19, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (19, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (19, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (20, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (20, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (20, 8): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2251.973", "creature_range", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (20, 9): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4116.2251.973", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (20, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (20, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (21, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"east": "sea", "south": "sea"}, None, "")]},
    (21, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (21, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (21, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (22, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (22, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4116.2251.973", "creature_range", None)]},
    (22, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (23, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (23, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (23, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
}

EDGES = {
    (0, 7): (23, 1, "knagoz_4114"),
    (0, 8): (23, 2, "knagoz_4114"),
    (0, 9): (23, 3, "knagoz_4114"),
    (1, 10): (24, 4, "knagoz_4114"),
    (1, 11): (24, 5, "knagoz_4114"),
    (1, 12): (24, 6, "knagoz_4114"),
    (2, 13): (25, 7, "knagoz_4114"),
    (2, 14): (25, 8, "knagoz_4114"),
    (3, 15): (26, 9, "knagoz_4114"),
    (3, 16): (26, 10, "knagoz_4114"),
    (3, 17): (26, 11, "knagoz_4114"),
    (4, 18): (27, 12, "knagoz_4114"),
    (4, 19): (27, 13, "knagoz_4114"),
    (4, 20): (27, 14, "knagoz_4114"),
    (5, 21): (28, 15, "knagoz_4114"),
    (5, 22): (28, 16, "knagoz_4114"),
    (5, 23): (28, 17, "knagoz_4114"),
    (6, 24): (2, 7, "knagoz_4115"),
    (7, 23): (3, 6, "knagoz_4115"),
    (8, 23): (4, 6, "knagoz_4115"),
    (9, 23): (5, 6, "knagoz_4115"),
    (10, 23): (6, 6, "knagoz_4115"),
    (11, 22): (7, 5, "knagoz_4115"),
    (12, 22): (8, 5, "knagoz_4115"),
    (13, 22): (9, 5, "knagoz_4115"),
    (14, 22): (10, 5, "knagoz_4115"),
    (15, 21): (11, 4, "knagoz_4115"),
    (16, 21): (12, 4, "knagoz_4115"),
    (17, 21): (13, 4, "knagoz_4115"),
    (18, 21): (14, 4, "knagoz_4115"),
    (19, 20): (15, 3, "knagoz_4115"),
    (20, 20): (16, 3, "knagoz_4115"),
    (21, 20): (17, 3, "knagoz_4115"),
    (22, 20): (18, 3, "knagoz_4115"),
    (23, 19): (19, 2, "knagoz_4115"),
    (24, 3): (1, 7, "knagoz_4257"),
    (24, 4): (1, 8, "knagoz_4257"),
    (24, 5): (1, 9, "knagoz_4257"),
    (24, 19): (20, 2, "knagoz_4115"),
    (25, 6): (2, 10, "knagoz_4257"),
    (25, 7): (2, 11, "knagoz_4257"),
    (25, 19): (21, 2, "knagoz_4115"),
    (26, 8): (3, 12, "knagoz_4257"),
    (26, 9): (3, 13, "knagoz_4257"),
    (26, 10): (3, 14, "knagoz_4257"),
    (26, 19): (22, 2, "knagoz_4115"),
    (27, 11): (4, 15, "knagoz_4257"),
    (27, 12): (4, 16, "knagoz_4257"),
    (27, 13): (4, 17, "knagoz_4257"),
    (27, 19): (23, 2, "knagoz_4115"),
    (28, 14): (5, 18, "knagoz_4257"),
    (28, 15): (5, 19, "knagoz_4257"),
    (28, 16): (5, 20, "knagoz_4257"),
    (28, 18): (24, 1, "knagoz_4115"),
    (29, 17): (6, 21, "knagoz_4257"),
}

XYMAP_DATA = {
    "zcoord": "knagoz_4116",
    "map": MAP,
    "legend": {"E": EdgeNode},
    "prototypes": PROTOTYPES,
    "options": {"edges": EDGES},
}

GRID_NODES = (
    {"seed_id": "alpha.node.knagoz_4116.2232.971.fiber_plant", "room": (1, 7, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2232.971.tree", "room": (1, 7, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2233.970.fishing_ground", "room": (2, 6, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2233.972.gourd_vine", "room": (2, 8, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2233.973.tree", "room": (2, 9, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2233.975.clay_bank", "room": (2, 11, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2234.970.stick_deadfall", "room": (3, 6, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2234.970.tree", "room": (3, 6, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2234.972.stone_outcrop", "room": (3, 8, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2234.976.stick_deadfall", "room": (3, 12, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2235.968.fishing_ground", "room": (4, 4, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2235.969.stick_deadfall", "room": (4, 5, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2235.971.flint_scatter", "room": (4, 7, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2235.971.stick_deadfall", "room": (4, 7, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2235.973.fiber_plant", "room": (4, 9, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2235.974.rotting_log", "room": (4, 10, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2235.976.rotting_log", "room": (4, 12, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2235.979.berry_bush", "room": (4, 15, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2235.980.flint_scatter", "room": (4, 16, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2235.981.fiber_plant", "room": (4, 17, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2235.981.stick_deadfall", "room": (4, 17, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2236.971.berry_bush", "room": (5, 7, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2236.976.stick_deadfall", "room": (5, 12, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2236.978.tree", "room": (5, 14, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2236.980.berry_bush", "room": (5, 16, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2236.980.tree", "room": (5, 16, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2236.983.stick_deadfall", "room": (5, 19, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2237.969.berry_bush", "room": (6, 5, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2237.972.spring", "room": (6, 8, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2237.976.gourd_vine", "room": (6, 12, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2237.976.tree", "room": (6, 12, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2237.983.flint_scatter", "room": (6, 19, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2237.985.fiber_plant", "room": (6, 21, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2237.986.berry_bush", "room": (6, 22, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2238.971.berry_bush", "room": (7, 7, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2238.971.fiber_plant", "room": (7, 7, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2238.975.tree", "room": (7, 11, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2238.980.clay_bank", "room": (7, 16, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2238.986.stick_deadfall", "room": (7, 22, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2239.967.fishing_ground", "room": (8, 3, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2239.968.tree", "room": (8, 4, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2239.970.stone_outcrop", "room": (8, 6, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2239.978.flint_scatter", "room": (8, 14, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2239.979.spring", "room": (8, 15, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2239.981.tree", "room": (8, 17, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2239.983.stick_deadfall", "room": (8, 19, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2239.984.gourd_vine", "room": (8, 20, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2240.968.clay_bank", "room": (9, 4, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2240.969.berry_bush", "room": (9, 5, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2240.970.gourd_vine", "room": (9, 6, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2240.970.stick_deadfall", "room": (9, 6, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2240.973.rotting_log", "room": (9, 9, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2240.986.tree", "room": (9, 22, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2241.968.stick_deadfall", "room": (10, 4, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2241.976.spring", "room": (10, 12, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2241.976.stick_deadfall", "room": (10, 12, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2241.976.tree", "room": (10, 12, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2241.980.rotting_log", "room": (10, 16, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2241.981.berry_bush", "room": (10, 17, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2241.981.stick_deadfall", "room": (10, 17, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2241.983.fiber_plant", "room": (10, 19, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2241.983.spring", "room": (10, 19, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2241.986.flint_scatter", "room": (10, 22, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2242.967.fishing_ground", "room": (11, 3, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2242.968.fiber_plant", "room": (11, 4, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2242.974.tree", "room": (11, 10, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2242.978.berry_bush", "room": (11, 14, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2242.978.fiber_plant", "room": (11, 14, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2242.985.rotting_log", "room": (11, 21, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2243.968.flint_scatter", "room": (12, 4, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2243.975.berry_bush", "room": (12, 11, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2243.975.fiber_plant", "room": (12, 11, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2243.976.stick_deadfall", "room": (12, 12, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2243.977.gourd_vine", "room": (12, 13, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2244.967.tree", "room": (13, 3, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2244.970.tree", "room": (13, 6, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2244.971.gourd_vine", "room": (13, 7, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2244.973.berry_bush", "room": (13, 9, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2244.981.tree", "room": (13, 17, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2244.982.stick_deadfall", "room": (13, 18, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2245.966.fishing_ground", "room": (14, 2, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2245.970.stick_deadfall", "room": (14, 6, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2245.974.tree", "room": (14, 10, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2245.975.clay_bank", "room": (14, 11, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2245.981.stone_outcrop", "room": (14, 17, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2245.983.tree", "room": (14, 19, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2245.984.berry_bush", "room": (14, 20, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2246.966.berry_bush", "room": (15, 2, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2246.966.fiber_plant", "room": (15, 2, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2246.966.flint_scatter", "room": (15, 2, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2246.968.stick_deadfall", "room": (15, 4, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2246.971.spring", "room": (15, 7, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2246.977.tree", "room": (15, 13, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2246.978.stick_deadfall", "room": (15, 14, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2247.966.rotting_log", "room": (16, 2, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2247.966.stone_outcrop", "room": (16, 2, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2247.968.clay_bank", "room": (16, 4, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2247.968.fiber_plant", "room": (16, 4, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2247.968.stick_deadfall", "room": (16, 4, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2247.969.tree", "room": (16, 5, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2247.976.fiber_plant", "room": (16, 12, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2247.979.fiber_plant", "room": (16, 15, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2247.984.flint_scatter", "room": (16, 20, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2248.965.fishing_ground", "room": (17, 1, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2248.966.berry_bush", "room": (17, 2, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2248.967.tree", "room": (17, 3, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2248.971.stick_deadfall", "room": (17, 7, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2248.976.berry_bush", "room": (17, 12, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2248.976.stick_deadfall", "room": (17, 12, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2248.983.fiber_plant", "room": (17, 19, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2249.966.spring", "room": (18, 2, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2249.971.flint_scatter", "room": (18, 7, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2249.975.rotting_log", "room": (18, 11, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2249.975.tree", "room": (18, 11, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2249.979.stick_deadfall", "room": (18, 15, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2249.982.spring", "room": (18, 18, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2249.984.berry_bush", "room": (18, 20, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2250.966.fiber_plant", "room": (19, 2, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2250.966.flint_scatter", "room": (19, 2, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2250.967.tree", "room": (19, 3, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2250.970.gourd_vine", "room": (19, 6, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2250.970.tree", "room": (19, 6, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2250.973.spring", "room": (19, 9, "knagoz_4116"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4116.2250.975.fiber_plant", "room": (19, 11, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2250.983.tree", "room": (19, 19, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2251.968.stick_deadfall", "room": (20, 4, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2251.974.rotting_log", "room": (20, 10, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2251.978.fiber_plant", "room": (20, 14, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2251.979.gourd_vine", "room": (20, 15, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2251.979.stick_deadfall", "room": (20, 15, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2252.966.fishing_ground", "room": (21, 2, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2252.971.berry_bush", "room": (21, 7, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2252.976.stone_outcrop", "room": (21, 12, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2252.979.tree", "room": (21, 15, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2252.982.stone_outcrop", "room": (21, 18, "knagoz_4116"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4116.2253.967.fishing_ground", "room": (22, 3, "knagoz_4116"), "prototype": "fishing_ground"},
    {"seed_id": "alpha.node.knagoz_4116.2253.970.fiber_plant", "room": (22, 6, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2253.974.stick_deadfall", "room": (22, 10, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2253.980.tree", "room": (22, 16, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2253.983.stick_deadfall", "room": (22, 19, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2254.969.tree", "room": (23, 5, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2254.972.stick_deadfall", "room": (23, 8, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2254.973.tree", "room": (23, 9, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2254.978.flint_scatter", "room": (23, 14, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2255.976.fiber_plant", "room": (24, 12, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2255.976.tree", "room": (24, 12, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2255.978.stick_deadfall", "room": (24, 14, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2256.973.berry_bush", "room": (25, 9, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2256.973.rotting_log", "room": (25, 9, "knagoz_4116"), "prototype": "rotting_log"},
    {"seed_id": "alpha.node.knagoz_4116.2256.979.berry_bush", "room": (25, 15, "knagoz_4116"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4116.2256.982.stick_deadfall", "room": (25, 18, "knagoz_4116"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4116.2257.976.tree", "room": (26, 12, "knagoz_4116"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4116.2257.981.clay_bank", "room": (26, 17, "knagoz_4116"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4116.2257.981.flint_scatter", "room": (26, 17, "knagoz_4116"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4116.2257.982.gourd_vine", "room": (26, 18, "knagoz_4116"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4116.2258.981.fiber_plant", "room": (27, 17, "knagoz_4116"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4116.2259.981.tree", "room": (28, 17, "knagoz_4116"), "prototype": "tree"},
)

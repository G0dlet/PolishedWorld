"""
knagoz_4114 -- cell 4114 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4114` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2208, 970) (LSD3, LSD10). 579 rooms, 25 of
them coast and 55 refusing a step; 32 edge nodes;
203 resource nodes in `GRID_NODES`, laid by the seed (LSD14, LS-T6);
37 rooms spawning creatures, 6 of them dens with a range (LSD15, LS-T7).
"""

from world.maps.legend import EdgeNode

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9

 3                                                   #-#
                                                     | |
 2                                                 #-#-#-#-E
                                                   | | | |
 1                                             #-#-#-#-#-#-E
                                               | | | | | |
 0                                           #-#-#-#-#-#-#-E
                                             | | | | | | |
 9                                         #-#-#-#-#-#-#-#-E
                                           | | | | | | | | |
 8                                       #-#-#-#-#-#-#-#-#-#-E
                                         | | | | | | | | | |
 7                                   #-#-#-#-#-#-#-#-#-#-#-#-E
                                     | | | | | | | | | | | |
 6                                 #-#-#-#-#-#-#-#-#-#-#-#-#-E
                                   | | | | | | | | | | | | |
 5                               #-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                                 | | | | | | | | | | | | | |
 4                           #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                             | | | | | | | | | | | | | | | |
 3                         #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                           | | | | | | | | | | | | | | | | |
 2                       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                         | | | | | | | | | | | | | | | | | |
 1                     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                       | | | | | | | | | | | | | | | | | | |
 0                 #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                   | | | | | | | | | | | | | | | | | | | | |
 9               #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                 | | | | | | | | | | | | | | | | | | | | | |
 8               #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                 | | | | | | | | | | | | | | | | | | | | | |
 7             #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
               | | | | | | | | | | | | | | | | | | | | | | |
 6             #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
               | | | | | | | | | | | | | | | | | | | | | | |
 5           #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
             | | | | | | | | | | | | | | | | | | | | | | | |
 4           #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
             | | | | | | | | | | | | | | | | | | | | | | |
 3         #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | | | | | |
 2       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | | | | |
 1       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
         | | | | | | | | | | | | | | | | | | | | | | | |
 0     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 9     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | | |
 8   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
     | | | | | | | | | | | | | | | | | | | | | | | | |
 7   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
       | | | | | | | | | | | | | | | | | | | | | | | |
 6     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
           | | | | | | | | | | | | | | | | | | | | |
 5         #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
               | | | | | | | | | | | | | | | | | | |
 4             #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                   | | | | | | | | | | | | | | | | |
 3                 #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                       | | | | | | | | | | | | | |
 2                     #-#-#-#-#-#-#-#-#-#-#-#-#-#-E
                                 | | | | | | | | |
 1                               #-#-#-#-#-#-#-#-#-E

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
        ("atlas_cell", 4114, None, ""),
        ("height", 22, None, ""),
        ("coast", False, None, ""),
        ("river", None, None, ""),
        ("refused", None, None, ""),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 7): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "wetland"}, None, "")]},
    (1, 8): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (2, 6): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (2, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (2, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)]},
    (2, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("refused", {"west": "wetland"}, None, "")]},
    (2, 10): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (3, 6): {"prototype_parent": ROOM, "key": "Shore", "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)], "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (3, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)]},
    (3, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)]},
    (3, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (3, 11): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "wetland"}, None, "")]},
    (3, 12): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (4, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (4, 7): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2210.977", "creature_range", None)]},
    (4, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (4, 13): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (5, 5): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (5, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (5, 14): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "wetland"}, None, "")]},
    (5, 15): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (6, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (6, 6): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (6, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (6, 16): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "wetland"}, None, "")]},
    (6, 17): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (7, 4): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (7, 18): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "wetland"}, None, "")]},
    (7, 19): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (8, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (8, 7): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (8, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (8, 20): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (9, 3): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (9, 9): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2218.980", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (9, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (9, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (9, 20): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland"}, None, "")]},
    (10, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (10, 8): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (10, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (10, 10): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2218.980", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (10, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (10, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (10, 21): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (11, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (11, 9): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (11, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (11, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (11, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (11, 22): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (12, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (12, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2218.980", "creature_range", None)]},
    (12, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (12, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (12, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (12, 15): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (12, 23): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (13, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (13, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (13, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (13, 13): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2221.983", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (13, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (13, 15): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (13, 21): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (13, 24): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, ""), ("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (14, 2): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (14, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (14, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (14, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (14, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (14, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (14, 24): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland"}, None, "")]},
    (15, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea", "west": "sea"}, None, "")]},
    (15, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2221.983", "creature_range", None)]},
    (15, 14): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 19): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (15, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (15, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (15, 23): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (15, 25): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (16, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (16, 11): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (16, 20): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (16, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (16, 22): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2224.992", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (16, 23): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (16, 24): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (16, 26): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (17, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (17, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (17, 21): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (17, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (17, 23): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (17, 27): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (18, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (18, 2): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (18, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (18, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (18, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (18, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (18, 21): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (18, 22): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2224.992", "creature_range", None)]},
    (18, 27): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland"}, None, "")]},
    (19, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (19, 10): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (19, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (19, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2227.982", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (19, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (19, 14): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (19, 28): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (20, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (20, 2): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (20, 11): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (20, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (20, 13): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (20, 24): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (20, 29): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (21, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (21, 2): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (21, 12): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2227.982", "creature_range", None)]},
    (21, 30): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (22, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (22, 4): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (22, 27): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (22, 31): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (23, 1): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"south": "sea"}, None, "")]},
    (23, 26): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (23, 27): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (23, 28): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (23, 31): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland"}, None, "")]},
    (24, 12): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (24, 25): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (24, 26): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (24, 27): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2232.997", "creature_range", None)], "attrs": [("spawn_creatures", {"wolf": 1}, None, ""), ("spawn_wait", 21600, None, "")]},
    (24, 28): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (24, 29): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (24, 32): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, "")]},
    (25, 17): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (25, 25): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (25, 26): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (25, 27): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (25, 28): {"prototype_parent": ROOM, "tags": [("alpha.range.knagoz_4114.2232.997", "creature_range", None)]},
    (25, 32): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"roe_deer": 1}, None, ""), ("spawn_wait", 1800, None, "")]},
    (25, 33): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("refused", {"north": "wetland", "west": "wetland"}, None, ""), ("spawn_creatures", {"rabbit": 2}, None, "")]},
    (26, 23): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (26, 27): {"prototype_parent": ROOM, "tags": [("creature_spawn", "room_flag", None), ("alpha.range.knagoz_4114.2232.997", "creature_range", None)], "attrs": [("spawn_creatures", {"rabbit": 2}, None, "")]},
    (26, 33): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (27, 32): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("biome", "shore", None, ""), ("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
}

EDGES = {
    (24, 1): (1, 7, "knagoz_4116"),
    (24, 2): (1, 8, "knagoz_4116"),
    (24, 3): (1, 9, "knagoz_4116"),
    (25, 4): (2, 10, "knagoz_4116"),
    (25, 5): (2, 11, "knagoz_4116"),
    (25, 6): (2, 12, "knagoz_4116"),
    (26, 7): (3, 13, "knagoz_4116"),
    (26, 8): (3, 14, "knagoz_4116"),
    (27, 9): (4, 15, "knagoz_4116"),
    (27, 10): (4, 16, "knagoz_4116"),
    (27, 11): (4, 17, "knagoz_4116"),
    (28, 12): (5, 18, "knagoz_4116"),
    (28, 13): (5, 19, "knagoz_4116"),
    (28, 14): (5, 20, "knagoz_4116"),
    (28, 29): (1, 18, "knagoz_4115"),
    (28, 30): (1, 19, "knagoz_4115"),
    (28, 31): (1, 20, "knagoz_4115"),
    (28, 32): (1, 21, "knagoz_4115"),
    (29, 15): (6, 21, "knagoz_4116"),
    (29, 16): (6, 22, "knagoz_4116"),
    (29, 17): (6, 23, "knagoz_4116"),
    (29, 18): (2, 7, "knagoz_4115"),
    (29, 19): (2, 8, "knagoz_4115"),
    (29, 20): (2, 9, "knagoz_4115"),
    (29, 21): (2, 10, "knagoz_4115"),
    (29, 22): (2, 11, "knagoz_4115"),
    (29, 23): (2, 12, "knagoz_4115"),
    (29, 24): (2, 13, "knagoz_4115"),
    (29, 25): (2, 14, "knagoz_4115"),
    (29, 26): (2, 15, "knagoz_4115"),
    (29, 27): (2, 16, "knagoz_4115"),
    (29, 28): (2, 17, "knagoz_4115"),
}

XYMAP_DATA = {
    "zcoord": "knagoz_4114",
    "map": MAP,
    "legend": {"E": EdgeNode},
    "prototypes": PROTOTYPES,
    "options": {"edges": EDGES},
}

GRID_NODES = (
    {"seed_id": "alpha.node.knagoz_4114.2209.978.clay_bank", "room": (1, 8, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2209.978.fiber_plant", "room": (1, 8, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2209.978.gourd_vine", "room": (1, 8, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2210.977.stick_deadfall", "room": (2, 7, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2210.979.clay_bank", "room": (2, 9, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2210.979.flint_scatter", "room": (2, 9, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2210.980.stick_deadfall", "room": (2, 10, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2211.977.fiber_plant", "room": (3, 7, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2212.976.fiber_plant", "room": (4, 6, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2212.977.berry_bush", "room": (4, 7, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2212.978.tree", "room": (4, 8, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2212.979.stone_outcrop", "room": (4, 9, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2212.980.gourd_vine", "room": (4, 10, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2212.980.spring", "room": (4, 10, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2212.982.stone_outcrop", "room": (4, 12, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2212.982.tree", "room": (4, 12, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2212.983.berry_bush", "room": (4, 13, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2213.976.stick_deadfall", "room": (5, 6, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2213.978.tree", "room": (5, 8, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2213.980.stick_deadfall", "room": (5, 10, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2213.981.spring", "room": (5, 11, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2213.984.fiber_plant", "room": (5, 14, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2213.984.stick_deadfall", "room": (5, 14, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2213.984.tree", "room": (5, 14, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2213.985.flint_scatter", "room": (5, 15, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2214.982.gourd_vine", "room": (6, 12, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2214.986.stick_deadfall", "room": (6, 16, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2214.987.fiber_plant", "room": (6, 17, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2215.981.fiber_plant", "room": (7, 11, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2215.982.berry_bush", "room": (7, 12, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2215.982.fiber_plant", "room": (7, 12, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2215.984.stick_deadfall", "room": (7, 14, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2215.988.fiber_plant", "room": (7, 18, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2215.989.spring", "room": (7, 19, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2215.989.tree", "room": (7, 19, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2216.975.tree", "room": (8, 5, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2216.981.tree", "room": (8, 11, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2216.990.berry_bush", "room": (8, 20, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2216.990.clay_bank", "room": (8, 20, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2216.990.gourd_vine", "room": (8, 20, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2216.990.stick_deadfall", "room": (8, 20, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2217.974.berry_bush", "room": (9, 4, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2217.975.berry_bush", "room": (9, 5, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2217.975.stick_deadfall", "room": (9, 5, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2217.985.berry_bush", "room": (9, 15, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2217.986.flint_scatter", "room": (9, 16, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2217.989.stick_deadfall", "room": (9, 19, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2217.990.spring", "room": (9, 20, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2218.973.stick_deadfall", "room": (10, 3, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2218.973.tree", "room": (10, 3, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2218.975.clay_bank", "room": (10, 5, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2218.977.stone_outcrop", "room": (10, 7, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2218.979.flint_scatter", "room": (10, 9, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2218.980.stick_deadfall", "room": (10, 10, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2218.983.tree", "room": (10, 13, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2218.987.tree", "room": (10, 17, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2219.973.flint_scatter", "room": (11, 3, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2219.973.stone_outcrop", "room": (11, 3, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2219.974.berry_bush", "room": (11, 4, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2219.974.fiber_plant", "room": (11, 4, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2219.976.tree", "room": (11, 6, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2219.980.spring", "room": (11, 10, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2219.983.berry_bush", "room": (11, 13, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2219.991.stone_outcrop", "room": (11, 21, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2219.992.fiber_plant", "room": (11, 22, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2220.973.stick_deadfall", "room": (12, 3, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2220.975.stick_deadfall", "room": (12, 5, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2220.981.clay_bank", "room": (12, 11, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2220.981.stick_deadfall", "room": (12, 11, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2220.985.berry_bush", "room": (12, 15, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2220.985.spring", "room": (12, 15, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2220.989.tree", "room": (12, 19, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2220.991.stick_deadfall", "room": (12, 21, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2220.992.flint_scatter", "room": (12, 22, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2220.992.tree", "room": (12, 22, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2221.973.fiber_plant", "room": (13, 3, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2221.978.berry_bush", "room": (13, 8, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2221.978.tree", "room": (13, 8, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2221.983.tree", "room": (13, 13, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2221.984.stick_deadfall", "room": (13, 14, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2221.988.stone_outcrop", "room": (13, 18, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2221.989.stick_deadfall", "room": (13, 19, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2221.990.berry_bush", "room": (13, 20, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2222.973.gourd_vine", "room": (14, 3, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2222.975.gourd_vine", "room": (14, 5, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2222.985.fiber_plant", "room": (14, 15, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2222.989.tree", "room": (14, 19, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2222.993.tree", "room": (14, 23, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2222.994.clay_bank", "room": (14, 24, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2222.994.stick_deadfall", "room": (14, 24, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2223.972.spring", "room": (15, 2, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2223.974.stick_deadfall", "room": (15, 4, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2223.975.tree", "room": (15, 5, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2223.984.tree", "room": (15, 14, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2223.987.berry_bush", "room": (15, 17, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2223.989.fiber_plant", "room": (15, 19, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2223.995.gourd_vine", "room": (15, 25, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2224.973.stone_outcrop", "room": (16, 3, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2224.974.berry_bush", "room": (16, 4, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2224.978.fiber_plant", "room": (16, 8, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2224.979.berry_bush", "room": (16, 9, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2224.981.stick_deadfall", "room": (16, 11, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2224.986.gourd_vine", "room": (16, 16, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2224.991.berry_bush", "room": (16, 21, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2224.994.fiber_plant", "room": (16, 24, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2224.996.tree", "room": (16, 26, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2225.972.fiber_plant", "room": (17, 2, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2225.972.stick_deadfall", "room": (17, 2, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2225.974.stone_outcrop", "room": (17, 4, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2225.978.clay_bank", "room": (17, 8, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2225.985.stick_deadfall", "room": (17, 15, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2225.985.tree", "room": (17, 15, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2225.989.fiber_plant", "room": (17, 19, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2225.991.tree", "room": (17, 21, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2225.997.spring", "room": (17, 27, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2226.975.tree", "room": (18, 5, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2226.976.spring", "room": (18, 6, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2226.981.clay_bank", "room": (18, 11, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2226.984.fiber_plant", "room": (18, 14, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2226.986.stick_deadfall", "room": (18, 16, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2226.987.spring", "room": (18, 17, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2226.991.stick_deadfall", "room": (18, 21, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2226.992.gourd_vine", "room": (18, 22, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2226.993.stone_outcrop", "room": (18, 23, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2226.993.tree", "room": (18, 23, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2226.994.fiber_plant", "room": (18, 24, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2226.996.berry_bush", "room": (18, 26, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2226.997.fiber_plant", "room": (18, 27, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2226.997.stick_deadfall", "room": (18, 27, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2227.979.tree", "room": (19, 9, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2227.981.berry_bush", "room": (19, 11, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2227.981.stick_deadfall", "room": (19, 11, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2227.982.stick_deadfall", "room": (19, 12, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2227.988.stone_outcrop", "room": (19, 18, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2227.989.stick_deadfall", "room": (19, 19, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2227.991.flint_scatter", "room": (19, 21, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2227.997.tree", "room": (19, 27, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2227.998.stick_deadfall", "room": (19, 28, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2227.998.stone_outcrop", "room": (19, 28, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2228.974.berry_bush", "room": (20, 4, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2228.977.stick_deadfall", "room": (20, 7, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2228.979.gourd_vine", "room": (20, 9, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2228.980.tree", "room": (20, 10, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2229.972.spring", "room": (21, 2, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2229.972.stick_deadfall", "room": (21, 2, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2229.977.flint_scatter", "room": (21, 7, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2229.979.fiber_plant", "room": (21, 9, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2229.979.tree", "room": (21, 9, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2229.988.flint_scatter", "room": (21, 18, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2229.989.tree", "room": (21, 19, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2229.992.stick_deadfall", "room": (21, 22, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2229.996.tree", "room": (21, 26, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2229.998.berry_bush", "room": (21, 28, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2229.1000.berry_bush", "room": (21, 30, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2229.1000.clay_bank", "room": (21, 30, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2229.1000.flint_scatter", "room": (21, 30, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2230.972.flint_scatter", "room": (22, 2, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2230.983.gourd_vine", "room": (22, 13, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2230.986.berry_bush", "room": (22, 16, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2230.992.stone_outcrop", "room": (22, 22, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2230.993.berry_bush", "room": (22, 23, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2230.993.tree", "room": (22, 23, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2230.996.stick_deadfall", "room": (22, 26, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2230.999.stone_outcrop", "room": (22, 29, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2231.972.tree", "room": (23, 2, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2231.977.berry_bush", "room": (23, 7, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2231.983.tree", "room": (23, 13, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2231.985.tree", "room": (23, 15, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2231.986.stick_deadfall", "room": (23, 16, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2231.989.spring", "room": (23, 19, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2232.974.fiber_plant", "room": (24, 4, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2232.982.berry_bush", "room": (24, 12, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2232.992.clay_bank", "room": (24, 22, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2232.992.spring", "room": (24, 22, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2232.998.gourd_vine", "room": (24, 28, "knagoz_4114"), "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.knagoz_4114.2232.999.spring", "room": (24, 29, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2232.1000.fiber_plant", "room": (24, 30, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2232.1002.tree", "room": (24, 32, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2233.980.stone_outcrop", "room": (25, 10, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2233.981.fiber_plant", "room": (25, 11, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2233.981.stick_deadfall", "room": (25, 11, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2233.983.stick_deadfall", "room": (25, 13, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2233.988.stone_outcrop", "room": (25, 18, "knagoz_4114"), "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.knagoz_4114.2233.990.tree", "room": (25, 20, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2233.992.berry_bush", "room": (25, 22, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2233.992.fiber_plant", "room": (25, 22, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2233.998.tree", "room": (25, 28, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2233.1000.berry_bush", "room": (25, 30, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2233.1000.clay_bank", "room": (25, 30, "knagoz_4114"), "prototype": "clay_bank"},
    {"seed_id": "alpha.node.knagoz_4114.2233.1002.fiber_plant", "room": (25, 32, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2233.1003.stick_deadfall", "room": (25, 33, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2234.983.fiber_plant", "room": (26, 13, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2234.990.fiber_plant", "room": (26, 20, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2234.990.stick_deadfall", "room": (26, 20, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2234.991.flint_scatter", "room": (26, 21, "knagoz_4114"), "prototype": "flint_scatter"},
    {"seed_id": "alpha.node.knagoz_4114.2234.996.berry_bush", "room": (26, 26, "knagoz_4114"), "prototype": "berry_bush"},
    {"seed_id": "alpha.node.knagoz_4114.2234.996.stick_deadfall", "room": (26, 26, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2234.998.stick_deadfall", "room": (26, 28, "knagoz_4114"), "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.knagoz_4114.2235.986.tree", "room": (27, 16, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2235.988.spring", "room": (27, 18, "knagoz_4114"), "prototype": "spring"},
    {"seed_id": "alpha.node.knagoz_4114.2235.992.tree", "room": (27, 22, "knagoz_4114"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4114.2236.996.fiber_plant", "room": (28, 26, "knagoz_4114"), "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.knagoz_4114.2236.997.stick_deadfall", "room": (28, 27, "knagoz_4114"), "prototype": "stick_deadfall"},
)

"""
knagoz_4115 -- cell 4115 of the frozen extraction as a grid map (Large
Surfaces Decomposition LS-T4; LSD2, LSD6, LSD13).

Written by `python3 -m tools.atlas_maps --write knagoz_4115` from
`world/atlas/knagoz.json`. Do not edit it by hand: write it again. A test
holds it equal to what the generator writes (`tests/test_atlas_maps.py`).

The map's (0, 0) is the world's (2235, 981) (LSD3, LSD10). 404 rooms, 25 of
them coast and 81 refusing a step; 0 edge nodes.
"""

MAP = r"""
 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6

 1   #
     |
 0   #-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | |
 9   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
     | | | | | | | | | | | | | | | | | | | |
 8   #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 7     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 6     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 5     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 4     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 3     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 2     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 1     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | |
 0     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | | | | | | | | | | | | | | |
 9     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | |   | | | | | | | | | | | |
 8     #-#-#-#-#-#-#-#-#-#-#-#   #-#-#-#-#-#-#-#-#-#-#-#
       | | | | | | | | | | | |   | | | | | | | | | | | |
 7     #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
         | | | | | | | | | | | | | | | | | | | | | | | |
 6       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                 | | | | | | | | | | | | | | | | | | | |
 5               #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                         | | | | | | | | | | | | | | | |
 4                       #-#-#-#-#-#-#-#-#-#-#-#-#-#-#-#
                                 | | | | | | | | | | | |
 3                               #-#-#-#-#-#-#-#-#-#-#-#
                                         | | | | | | |
 2                                       #-#-#-#-#-#-#
                                                   |
 1                                                 #

 0

 + 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6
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
    (1, 18): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (1, 19): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (1, 20): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (1, 21): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea", "west": "forest"}, None, "")]},
    (2, 7): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (2, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 9): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 10): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 11): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 12): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 13): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 14): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 15): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 16): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 17): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "forest"}, None, "")]},
    (2, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (3, 6): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (3, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (4, 6): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (4, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (5, 6): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (5, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (6, 6): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (6, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (7, 5): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (7, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (8, 5): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (8, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (9, 5): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (9, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (10, 5): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (10, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (11, 4): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (11, 20): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (12, 4): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (12, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (13, 4): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (13, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "settlement"}, None, "")]},
    (13, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (14, 4): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (14, 7): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "settlement"}, None, "")]},
    (14, 9): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "settlement"}, None, "")]},
    (14, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (15, 3): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (15, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"west": "settlement"}, None, "")]},
    (15, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (16, 3): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (16, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (17, 3): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (17, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (18, 3): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (18, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (19, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest", "west": "forest"}, None, "")]},
    (19, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (20, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (20, 19): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "sea"}, None, "")]},
    (21, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (21, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (22, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (22, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (23, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"south": "forest"}, None, "")]},
    (23, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (24, 1): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest", "south": "forest", "west": "forest"}, None, "")]},
    (24, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea"}, None, "")]},
    (25, 2): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest", "south": "forest"}, None, "")]},
    (25, 11): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 12): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 13): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 14): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 15): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 16): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 17): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (25, 18): {"prototype_parent": ROOM, "key": "Shore", "attrs": [("coast", True, None, ""), ("refused", {"north": "sea", "east": "forest"}, None, "")]},
    (26, 3): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest", "south": "forest"}, None, "")]},
    (26, 4): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 5): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 6): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 7): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 8): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 9): {"prototype_parent": ROOM, "attrs": [("refused", {"east": "forest"}, None, "")]},
    (26, 10): {"prototype_parent": ROOM, "attrs": [("refused", {"north": "forest", "east": "forest"}, None, "")]},
}

XYMAP_DATA = {
    "zcoord": "knagoz_4115",
    "map": MAP,
    "prototypes": PROTOTYPES,
}

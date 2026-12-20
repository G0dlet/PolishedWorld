"""
The grid's maps (World Grid Design XG4; Foundation Decomposition XG-T3).

Each module here is one map the XYZGrid contrib can read: a `MAP` string,
the `PROTOTYPES` its rooms are built from and the `XYMAP_DATA` dict that
binds them to a Z coordinate. They are added to the grid and built outside
the game, never with `dig` or `desc` (XG4):

    evennia xyzgrid add world.maps.alpha_north
    evennia xyzgrid spawn

`legend.py` here is not a map: it holds `EdgeNode`, the node a generated
map steps through into an open neighbour's room (Large Surfaces LSD9,
LS-T8), and a map with edge nodes imports it. The maps are the ones
`world.seed_data.GRID_MAPS` names, never every module here.

A spawn writes everything a prototype states over the room, and deletes a
room that is no longer on the map. What stands *in* a room -- a resource
node, a scroll -- is the seed's, keyed by the room's coordinate (XG6).

THE ROOM'S OWN DATA
-------------------
`ROOM_OWN_DATA` names the attributes that are a grid room's own: the ones
the seed writes on the alpha's nine rooms (`world/seeding.py`
`_seed_rooms`), the seasonal descriptions Extended Room reads, and the three
facts of a room's place the biome fragment library reads (Biome Fragments
Design BF9; Decomposition BFD5): `biome`, `None` or one of
`world.room_fragments.BIOME_KEYS`; `coast`, true or false; and `river`,
`None` or one of `RIVER_GRADES` there, as `world.room_layers.lines_for`
takes them; `atlas_cell` and `height`, the cell's id in the frozen
extraction and its raw height, alike throughout a generated cell and `None`
on a hand-drawn map (BF9; Large Surfaces LSD6, LS-T4), which nothing in the
game reads yet; and `refused`, `None` or `{direction: kind}`, what a step
where the room has no exit is told (Large Surfaces LSD7, LS-T3; the kinds'
words are `world.room_refusals.WORDS`, the commands
`commands/direction_commands.py`). Every map's wildcard prototype states
each of them at its default, so a second spawn writes all of them and
none is left behind from an earlier map.

Two readers hold this one list, so it stands here and nowhere else:

- `tests/test_grid_map.py` checks that every room of every map states each
  field (XG-T3).
- The seed's grid pass removes, from a spawned room, a field in this list
  that the room's prototype no longer states (XGD2; XG-T7). A map whose
  wildcard states every field never leaves one to remove -- the spawn
  writes the default over it -- so the pass matters for a map that does
  not, as the test maps in `tests/test_seeding.py` do not.

A dict or a list in a prototype reaches the room whole, because a map here
is added from its module (`evennia xyzgrid add`) and the grid reads the
module again at every load (`xyzgrid.py` `reload`): the spawner gets the
module's own dict. A map added as a dict is parsed from the grid's
Attribute, a `_SaverDict`, and the spawner's `value_to_obj`
(`prototypes.py`) rebuilds its dicts and lists empty (Evennia 6.1.0). So a
map is only ever added from its module, and a room that spawns states
`spawn_creatures` as a plain dict, `{creature prototype key: count}`, with
the `creature_spawn` flag in `room_flag` beside it (OQ-XG12, settled:
`tests/test_grid_creatures.py` holds the deploy path, `tests/test_grid_map.py`
the form on every map).

`ROOM_OWN_TAGS` and `ROOM_OWN_TAG_CATEGORIES` are the same for tags: the
`creature_spawn` flag in `room_flag` by name, and every tag in
`creature_range`, whose names are free (a range is whatever its rooms are
called). A map states a tag in a prototype's `tags`; a spawn adds it but never
takes it away (`exact=False`), so the seed's grid pass removes one the room's
prototype no longer states (XG-T7). Only these: `room_flag` is not taken
whole, because a house may flag a room there too (Housing BP4) and nothing
here may remove what a house, a fight or a sweep wrote.

`desc` is in neither list: every prototype states it, and Extended Room
falls back to it when a season's description is empty (`extended_room.py`
`get_stateful_desc` reads `desc_<season>` with `or`), so an empty
`desc_spring` is the same as none.

An empty `desc` is a room with no words of its own: a room that states a
`biome` may state `"desc": ""`, and the library's base stands where its words
would (Biome Fragments Design BF6; Decomposition BFD3). The room must still
state it. A prototype that states no `desc` is flattened with the contrib's
*An empty room.* from `xyz_room`, which every spawn writes over the room, and
nothing tells that text from words of the room's own (Biome Fragments
Decomposition §4). `tests/test_grid_map.py` holds that every room states a
`desc`, and that it is empty only where the room states a `biome`.
"""

ROOM_OWN_DATA = (
    "is_indoor",
    "is_haven",
    "thermal_regime",
    "start_distance",
    "spawn_creatures",
    "spawn_wait",
    "desc_spring",
    "desc_summer",
    "desc_autumn",
    "desc_winter",
    "biome",
    "atlas_cell",
    "height",
    "coast",
    "river",
    "refused",
)

# By name: (tag, category).
ROOM_OWN_TAGS = (
    ("creature_spawn", "room_flag"),
)

# Every tag in these categories.
ROOM_OWN_TAG_CATEGORIES = (
    "creature_range",
)

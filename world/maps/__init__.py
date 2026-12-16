"""
The grid's maps (World Grid Design XG4; Foundation Decomposition XG-T3).

Each module here is one map the XYZGrid contrib can read: a `MAP` string,
the `PROTOTYPES` its rooms are built from and the `XYMAP_DATA` dict that
binds them to a Z coordinate. They are added to the grid and built outside
the game, never with `dig` or `desc` (XG4):

    evennia xyzgrid add world.maps.alpha_north
    evennia xyzgrid spawn

A spawn writes everything a prototype states over the room, and deletes a
room that is no longer on the map. What stands *in* a room -- a resource
node, a scroll -- is the seed's, keyed by the room's coordinate (XG6).

THE ROOM'S OWN DATA
-------------------
`ROOM_OWN_DATA` names the attributes that are a grid room's own: the ones
the seed writes on the alpha's nine rooms (`world/seeding.py`
`_seed_rooms`) and the seasonal descriptions Extended Room reads. Every
map's wildcard prototype states each of them at its default, so a second
spawn writes all of them and none is left behind from an earlier map.

Two readers hold this one list, so it stands here and nowhere else:

- `tests/test_grid_map.py` checks that every room of every map states each
  field (XG-T3).
- The seed's grid pass removes, from a spawned room, a field in this list
  that the room's prototype no longer states (XGD2; XG-T7, whose STOPP 0
  may still change what the list holds).

Tags are not here. `creature_spawn` and a creature range are tags, not
attributes, and what the grid pass does with them is XG-T7's.

`desc` is not here either: every prototype states it, and Extended Room
falls back to it when a season's description is empty (`extended_room.py`
`get_stateful_desc` reads `desc_<season>` with `or`), so an empty
`desc_spring` is the same as none.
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
)

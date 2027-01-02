"""
Build the alpha's authored area from `world/seed_data.py`. Alpha content epic,
Task AC3.1.

    from world.seeding import seed_world
    seed_world()   # -> {"rooms": {"created": 9, "skipped": 0}, "exits": ..., "nodes": ...,
                   #     "scrolls": ..., "maps": {"joined": 1, "unspawned": 0,
                   #                               "cleared": 0, "stranded": 0},
                   #     "gone": {"nodes": 0, "creatures": 0, "removed": 0}}
    seed_world(remove_gone=True)   # and deletes what "gone" counts (FID3)

    from world.seeding import reseed_scroll
    reseed_scroll("tent")   # staff replenishment, one recipe (Launch Minimum L3.3)

IDEMPOTENT, NOT A SYNC
----------------------
Every object the seeder creates carries the tag `(<seed_id>, "seed")`, given
at creation (not added afterwards, so a crash can never leave an untagged
object that the next run would duplicate). Before creating, the seeder looks
the seed_id up; if it exists, it is skipped and left exactly as it is. A second
run is therefore a no-op, and the function is safe on a database that already
has the area (Adam's dev database) as well as on a fresh one (AC3.2's setup
hook). It never updates an object it seeded -- see seed_data's "CHANGING THIS
DATA" for why and what to do instead. The one thing it takes away is a grid
room's own data its prototype no longer states (the grid pass, below); a
second run finds nothing more to take.

SCROLLS ARE PLACED ONCE (Launch Minimum L3.3)
---------------------------------------------
A deleted room or node comes back on the next run, because its seed tag went
with it. A scroll is deleted by design -- `learn` consumes it -- and a re-run
that put it back would hand out the recipe again every time an admin re-seeded
to repair something else. So every scroll the seeder places is also recorded in
a ledger (`ServerConfig` key `SCROLL_LEDGER_KEY`, a list of seed_ids), and
`seed_world()` skips a scroll whose seed_id is in the ledger *or* still exists.
The ledger is written after the scroll is spawned and stamped, so it never
claims a scroll that was not made. Replenishing is a staff decision, one recipe
at a time: `reseed_scroll(<recipe>)` ignores the ledger and spawns one scroll
if none carrying that seed tag exists anywhere -- on the floor, in someone's
pack -- and deletes nothing.

FAILURE IS LOUD
---------------
Nothing here catches exceptions. AC3.2 calls this from `at_initial_setup()`,
where an exception stops startup and the step re-runs on the next start
(Alpha Content Decomposition, AD7 / finding 5) -- the right outcome, where a
swallowed error would leave an empty world recorded as built. Limbo, every
node prototype and the scroll prototype are resolved before anything is
created, so bad data fails before half an area exists. A run that dies midway anyway is recovered by
running it again: what was built is skipped, the rest is created.

THE GRID PASS (World Grid Foundation XG-T5, XG-T6; XG3, XG6, XG9, XGD7)
-------------------------------------------------------------------------
Last, the seed joins the grid's maps to the area: `seed_data.GRID_EXITS` are
exits with a coordinate (x, y, zcoord) at one end or both, and
`seed_data.GRID_NODES` are resource nodes whose room is a coordinate, each
resolved through `GridRoom.objects`. They are counted under "exits" and "nodes" like the
others. The seed
never adds or spawns a map (World Grid Design XG4), and on a fresh database
it runs at the first start, before `evennia xyzgrid spawn` can (it needs
Limbo). So a map with no room in the database is passed: nothing is laid for
it, it is counted under "maps" as "unspawned", and a warning names the two
commands and asks for a second `seed_world()`. A map that has rooms is
"joined", and a coordinate the seed names and cannot find there raises, as a
missing seeded room does: every room an exit or a node of a map needs is
resolved before anything of that map is laid. A row lies on its `from`
end's map; one whose other end is on a map with no rooms is held (Large
Surfaces LS-T5): it is not laid, nor counted, and a warning names it and
the map, while the rest of its own map is laid. A seed after that map's
spawn lays it. A generated map's module states its own rows as
`GRID_NODES`, in the same form, written by `tools/atlas_maps.py` (Large
Surfaces LS-T6; LSD14): the pass reads them from each module in
`GRID_MAPS` (`_grid_nodes`) and lays them with the table's, so a node of a
generated cell is laid, skipped and reported as any grid node is. A map
whose module states none, as `alpha_north`'s, adds none. The exits are
the project's `Exit`, not `GridExit`: they are not the map's, and a second spawn deletes
only the map's own exits (`xymap_legend.py` `spawn_links`). A second spawn
leaves an object lying in a grid room where it is (World Grid Foundation
Decomposition §4), so a node stays; one whose room is taken off the map is
moved to its home, Limbo, by the room's deletion (`objects.py`
`clear_contents`).

The pass also removes, from each room of a joined map, what is the room's
own (`world.maps`: `ROOM_OWN_DATA`, `ROOM_OWN_TAGS`,
`ROOM_OWN_TAG_CATEGORIES`) and its prototype -- read from the grid at the
room's coordinate -- no longer states (XG-T7; XGD2, OQ-XG3): a spawn writes
what a prototype states but never takes a tag away. Each room that lost
something gets a log line naming it, and is counted under "maps" as
"cleared". A seeded node that stands on no room of its map -- its room left
the map -- is named in a warning and counted as "stranded"; it is left where
it is, and never laid again while it exists. A room off the map as the grid
now holds it is passed over: the next spawn deletes it.

WHAT A ROOM NO LONGER HOLDS (Fishing Decomposition FI-T4; FID3)
---------------------------------------------------------------
A map written again can take a row away, and the object laid by the old row
stays: the room is still there, so nothing above names it. On each joined
map, after the rooms are cleared, the pass finds the nodes whose seed_id no
row states, and the creatures whose home is a room of the map that does not
name their species in `spawn_creatures`. Each is named in a warning and
counted under "gone", and kept. `seed_world(remove_gone=True)` deletes them
instead, one log line each, and counts them as "removed". A creature is
deleted, not killed: no corpse, no `slay` line. A fight with it ends at its
next beat, as with any target that is gone (`fight.GONE`). Spawn the map
first: until then its rooms still name the creatures of the old rows.
The setup hook calls the seed without the word, so a start never deletes.

WHAT IT DOES NOT DO
-------------------
It never creates the Treasury (AD7): `typeclasses/treasury.py` holds that a
database must not silently acquire a money-holding object nobody placed. The
Treasury is an admin step in AC3.2's runbook. It touches no object without one
of its own seed tags, but for the grid pass's two removals above, both only
on a joined map in `GRID_MAPS`: from a room, only what `world.maps` names; and,
on the word `remove_gone`, a creature at home in a room that does not name it.
It deletes nothing without that word.

MULTIPLAYER
-----------
Seeding runs once per database -- from the setup hook before any player exists,
or from an admin `@py`. It takes no lock: two admins seeding the same database
at the same moment could both miss a lookup and build a pair. That is not a
case worth code; it is a case for not doing that.
"""

from collections.abc import Mapping
from importlib import import_module

from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from evennia.contrib.grid.xyzgrid.utils import MapError
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid
from evennia.objects.models import ObjectDB
from evennia.prototypes.prototypes import search_prototype
from evennia.server.models import ServerConfig
from evennia.prototypes.spawner import spawn
from evennia.utils import logger
from evennia.utils.create import create_object
from evennia.utils.search import search_object, search_tag

from typeclasses.gridrooms import GridRoom
from world import seed_data
from world.maps import ROOM_OWN_DATA, ROOM_OWN_TAG_CATEGORIES, ROOM_OWN_TAGS

SEED_CATEGORY = "seed"
# Every seeded room carries this; the placement rule is stated against it.
AREA_TAG = ("alpha_area", "seed_area")
# What CreatureSpawnScript.at_repeat queries (typeclasses/scripts.py); a test
# runs the script's own query against the seeded rooms.
SPAWN_TAG = ("creature_spawn", "room_flag")
# A creature's range (Dangerous Rooms DR7 (2), DRD8 (2)): a room's
# `creature_range` is written as a tag in this category, which
# world/creature_turn.py reads as RANGE_CATEGORY. A copy and not an import,
# so that the seeder loads nothing of the creatures; a test holds the two
# equal, as one runs the script's own query against SPAWN_TAG.
RANGE_CATEGORY = "creature_range"
# The category of a creature's species tag, `creature_turn`'s
# CREATURE_TAG_CATEGORY: a copy for the same reason, held equal by a test.
CREATURE_CATEGORY = "creature"

ROOM_TYPECLASS = "typeclasses.rooms.Room"
EXIT_TYPECLASS = "typeclasses.exits.Exit"

# The prototype `inscribe` spawns and `learn` consumes (world/prototypes.py).
SCROLL_PROTOTYPE = "scroll"
# ServerConfig key: the seed_ids of every scroll the seeder has ever placed.
SCROLL_LEDGER_KEY = "seed.scrolls_placed"


def find_seeded(seed_id):
    """
    Return the object carrying `(seed_id, "seed")`, or None.

    More than one match means someone duplicated a seeded object by hand; the
    first is used and the rest reported, never deleted: which of them is the
    right one is not the seeder's to say.
    """
    matches = list(search_tag(seed_id, category=SEED_CATEGORY))
    if len(matches) > 1:
        logger.log_warn(
            f"seed_world: {len(matches)} objects carry seed tag {seed_id!r}; "
            f"using {matches[0].dbref}"
        )
    return matches[0] if matches else None


def _resolve_limbo(limbo):
    """The object Limbo-side exits stand in: the argument, else DEFAULT_HOME."""
    if limbo is not None:
        return limbo
    dbref = settings.DEFAULT_HOME
    matches = search_object(dbref)
    if not matches:
        raise RuntimeError(
            f"seed_world: DEFAULT_HOME {dbref!r} does not exist -- "
            "no Limbo to put the area's entrance in"
        )
    return matches[0]


def _prototype(prototype_key):
    """The shipped prototype dict for `prototype_key`; raises if there is none."""
    found = search_prototype(key=prototype_key, no_db=True)
    if len(found) != 1:
        raise ValueError(
            f"seed_world: prototype {prototype_key!r} matched {len(found)} prototypes"
        )
    return found[0]


def _grid_nodes():
    """
    The rows of every node in a grid room: `seed_data.GRID_NODES`, then each
    map's own `GRID_NODES` in `GRID_MAPS`'s order (LS-T6). A module that
    cannot be imported raises: a map named here must load.
    """
    rows = list(seed_data.GRID_NODES)
    for module in seed_data.GRID_MAPS.values():
        rows.extend(getattr(import_module(module), "GRID_NODES", ()))
    return rows


def _check_prototypes():
    """Fail before building anything if a node or the scroll prototype is unknown."""
    for node in seed_data.NODES + tuple(_grid_nodes()):
        _prototype(node["prototype"])
    _prototype(SCROLL_PROTOTYPE)


def _room(seed_id):
    """A room this seed built; raises if it is missing (rooms are built first)."""
    room = find_seeded(seed_id)
    if room is None:
        raise RuntimeError(f"seed_world: seeded room {seed_id!r} not found")
    return room


def _seed_rooms(counts):
    for spec in seed_data.ROOMS:
        if find_seeded(spec["seed_id"]):
            counts["skipped"] += 1
            continue
        attributes = [("desc", spec["desc"]), ("is_indoor", bool(spec["is_indoor"]))]
        tags = [(spec["seed_id"], SEED_CATEGORY), AREA_TAG]
        if spec["thermal_regime"]:
            attributes.append(("thermal_regime", spec["thermal_regime"]))
        # On the haven alone; a room without the Attribute is none (HV2, HV3).
        if spec["is_haven"]:
            attributes.append(("is_haven", True))
        # On the temple alone; a room without the Attribute is bare (NID3).
        if spec["is_bedded"]:
            attributes.append(("is_bedded", True))
        if spec["spawn_creatures"]:
            attributes.append(("spawn_creatures", dict(spec["spawn_creatures"])))
            tags.append(SPAWN_TAG)
        # Where the seed gives a wait alone (DRD8 (3)); a room without the
        # Attribute is filled as soon as it is short.
        if spec["spawn_wait"]:
            attributes.append(("spawn_wait", spec["spawn_wait"]))
        # Where the seed gives a range alone (DRD8 (2)); a room without the
        # tag is in none, and a creature whose home has none follows nobody.
        if spec["creature_range"]:
            tags.append((spec["creature_range"], RANGE_CATEGORY))
        # Where the seed gives a start alone (PJD5 (2)); a room without the
        # Attribute begins open, and only world/distance.py reads it.
        if spec["start_distance"]:
            attributes.append(("start_distance", spec["start_distance"]))
        create_object(
            typeclass=ROOM_TYPECLASS,
            key=spec["key"],
            attributes=attributes,
            tags=tags,
        )
        counts["created"] += 1


def _seed_exits(counts, limbo):
    for spec in seed_data.EXITS:
        if find_seeded(spec["seed_id"]):
            counts["skipped"] += 1
            continue
        source = limbo if spec["from"] == seed_data.LIMBO else _room(spec["from"])
        create_object(
            typeclass=EXIT_TYPECLASS,
            key=spec["key"],
            aliases=list(spec["aliases"]),
            location=source,
            destination=_room(spec["to"]),
            tags=[(spec["seed_id"], SEED_CATEGORY)],
        )
        counts["created"] += 1


def _is_coordinate(end):
    """True for a grid end, (x, y, zcoord); False for a seed_id."""
    return isinstance(end, tuple)


def _grid_room(xyz):
    """The grid room at `xyz`; raises if the spawned map has none there."""
    try:
        return GridRoom.objects.get_xyz(xyz=tuple(xyz))
    except ObjectDoesNotExist:
        raise RuntimeError(
            f"seed_world: map {xyz[2]!r} is spawned but has no room at {tuple(xyz)}"
        ) from None


def _end(end):
    """An exit's end: a grid room for a coordinate, else a seeded room."""
    return _grid_room(end) if _is_coordinate(end) else _room(end)


def _has_rooms(zcoord):
    """True if the map `zcoord` has a room in the database."""
    return GridRoom.objects.filter_xyz(xyz=("*", "*", zcoord)).exists()


def _other_map_unspawned(spec, zcoord):
    """The map at a row's other end, if not `zcoord` and it has no rooms; else None."""
    for end in (spec["from"], spec["to"]):
        if _is_coordinate(end) and end[2] != zcoord and not _has_rooms(end[2]):
            return end[2]
    return None


def _grid_map(spec):
    """The zcoord of the map a GRID_EXITS or GRID_NODES row lies on."""
    if "room" in spec:
        return spec["room"][2]
    return (spec["from"] if _is_coordinate(spec["from"]) else spec["to"])[2]


def _seed_grid(exit_counts, node_counts, map_counts, gone_counts, remove_gone):
    exits_by_map, nodes_by_map = {}, {}
    for spec in seed_data.GRID_EXITS:
        exits_by_map.setdefault(_grid_map(spec), []).append(spec)
    for spec in _grid_nodes():
        nodes_by_map.setdefault(_grid_map(spec), []).append(spec)

    for zcoord in dict.fromkeys([*seed_data.GRID_MAPS, *exits_by_map, *nodes_by_map]):
        exits = exits_by_map.get(zcoord, [])
        nodes = nodes_by_map.get(zcoord, [])
        if not _has_rooms(zcoord):
            map_counts["unspawned"] += 1
            logger.log_warn(
                f"seed_world: map {zcoord!r} has no rooms, so its {len(exits)} "
                f"exits and {len(nodes)} nodes are not laid: run `evennia xyzgrid add "
                f"{seed_data.GRID_MAPS[zcoord]}` (if not added) and "
                "`evennia xyzgrid spawn`, then seed_world() again"
            )
            continue
        # Every room first, so a coordinate the map lacks raises before
        # anything of the map is laid.
        unseeded = [spec for spec in exits if not find_seeded(spec["seed_id"])]
        exits_todo = []
        for spec in unseeded:
            other = _other_map_unspawned(spec, zcoord)
            if other is not None:
                logger.log_warn(
                    f"seed_world: exit {spec['seed_id']} is not laid: map {other!r} "
                    "at its other end has no rooms; spawn it, then seed_world() again"
                )
                continue
            exits_todo.append((spec, _end(spec["from"]), _end(spec["to"])))
        nodes_todo = [
            (spec, _grid_room(spec["room"]))
            for spec in nodes
            if not find_seeded(spec["seed_id"])
        ]
        exit_counts["skipped"] += len(exits) - len(unseeded)
        node_counts["skipped"] += len(nodes) - len(nodes_todo)
        map_counts["cleared"] += _clear_rooms(zcoord)
        for spec, source, destination in exits_todo:
            create_object(
                typeclass=EXIT_TYPECLASS,
                key=spec["key"],
                aliases=list(spec["aliases"]),
                location=source,
                destination=destination,
                tags=[(spec["seed_id"], SEED_CATEGORY)],
            )
            exit_counts["created"] += 1
        for spec, room in nodes_todo:
            _spawn_node(spec, room)
            node_counts["created"] += 1
        # After the rooms are cleared, so a room that lost its creatures names
        # none; before the stranded, so what is deleted is not named there.
        _sweep_gone(zcoord, {spec["seed_id"] for spec in nodes}, gone_counts, remove_gone)
        map_counts["stranded"] += _report_stranded(zcoord)
        map_counts["joined"] += 1


def _xymap(zcoord):
    """The grid's XYMap for `zcoord`; raises if the grid or the map is missing."""
    grids = XYZGrid.objects.all()
    if not grids:
        raise RuntimeError(
            f"seed_world: map {zcoord!r} has rooms but there is no XYZGrid script"
        )
    xymap = grids[0].get_map(zcoord)
    if xymap is None:
        raise RuntimeError(
            f"seed_world: map {zcoord!r} has rooms but the grid holds no such map: "
            f"run `evennia xyzgrid add {seed_data.GRID_MAPS.get(zcoord, '<module>')}`"
        )
    return xymap


def _stated(prototype):
    """The attribute names and (tag, category) pairs a flattened prototype states."""
    attrs = {attr[0] for attr in prototype.get("attrs") or ()}
    # A top-level key the spawner does not know is written as an attribute.
    attrs.update(prototype)
    tags = set()
    for tag in prototype.get("tags") or ():
        if isinstance(tag, str):
            tags.add((tag.lower(), None))
        else:
            tags.add((str(tag[0]).lower(), tag[1] if len(tag) > 1 else None))
    return attrs, tags


def _clear_room(room, xymap):
    """
    Remove from `room` what is its own and its prototype no longer states.

    Returns:
        list: what was removed, as the log line names it.
    """
    try:
        node = xymap.get_node_from_coord(tuple(room.xyz[:2]))
    except MapError:
        node = None
    if node is None or not node.prototype:
        # Off the map as the grid now holds it: the next spawn deletes it.
        return []
    stated_attrs, stated_tags = _stated(node.prototype)
    removed = []
    for name in ROOM_OWN_DATA:
        if name not in stated_attrs and room.attributes.has(name):
            room.attributes.remove(name)
            removed.append(name)
    own_tags = [*ROOM_OWN_TAGS] + [
        (key, category)
        for category in ROOM_OWN_TAG_CATEGORIES
        for key in room.tags.get(category=category, return_list=True) or ()
    ]
    for key, category in own_tags:
        if (key, category) not in stated_tags and room.tags.has(key, category=category):
            room.tags.remove(key, category=category)
            removed.append(f"{key} ({category})")
    return removed


def _clear_rooms(zcoord):
    """
    The pass's first half on a spawned map (XG-T7; XGD2, OQ-XG3): each room
    loses what is its own (`world.maps`' three lists) and its prototype no
    longer states. One log line per room that lost something; returns how
    many did.
    """
    xymap = _xymap(zcoord)
    cleared = 0
    for room in GridRoom.objects.filter_xyz(xyz=("*", "*", zcoord)):
        removed = _clear_room(room, xymap)
        if removed:
            cleared += 1
            logger.log_info(
                f"seed_world: {tuple(room.xyz)} {room.dbref} lost "
                f"{', '.join(removed)}: no longer in its prototype"
            )
    return cleared


def _map_nodes(zcoord):
    """
    Every object seeded as a node of `zcoord`'s map, by its seed_id's form,
    `alpha.node.<zcoord>.<x>.<y>.<prototype>`: a node whose row is gone is
    found too, and one of a seeded room (`alpha.node.<room>.<prototype>`)
    is not.
    """
    return ObjectDB.objects.filter(
        db_tags__db_category=SEED_CATEGORY,
        db_tags__db_key__startswith=f"alpha.node.{zcoord}.",
    ).distinct()


def _gone_nodes(zcoord, seed_ids):
    """Yield (node, what, why) for each node of the map that no row in `seed_ids` states."""
    for node in _map_nodes(zcoord):
        seed_id = node.tags.get(category=SEED_CATEGORY)
        if seed_id not in seed_ids:
            yield node, f"node {seed_id!r}", "no row states it"


def _gone_creatures(zcoord):
    """
    Yield (creature, what, why) for each creature at home in a room of the map
    whose `spawn_creatures` does not name its species -- the count
    `CreatureSpawnScript` makes, by home and species tag, wherever it stands.
    A creature whose home is elsewhere, Limbo above all, is no room's of the
    map and is not asked.
    """
    rooms = GridRoom.objects.filter_xyz(xyz=("*", "*", zcoord))
    creatures = search_tag(category=CREATURE_CATEGORY).filter(db_home__in=rooms)
    for creature in creatures.distinct():
        species = creature.tags.get(category=CREATURE_CATEGORY, return_list=True)
        home = creature.home
        named = home.db.spawn_creatures
        if isinstance(named, Mapping) and any(name in named for name in species):
            continue
        yield (creature, f"creature {'/'.join(species)!r}",
               f"its home {home.key} {tuple(home.xyz)} does not name it")


def _sweep_gone(zcoord, seed_ids, counts, remove):
    """
    Name what the rooms of a joined map no longer hold (FID3): its nodes
    without a row in `seed_ids`, and its creatures their home does not name.
    With `remove` each is deleted instead; a creature leaves no body. One log
    line each. Adds to `counts`: "nodes", "creatures" and "removed".
    """
    for kind, found in (
        ("nodes", list(_gone_nodes(zcoord, seed_ids))),
        ("creatures", list(_gone_creatures(zcoord))),
    ):
        counts[kind] += len(found)
        for obj, what, why in found:
            where = obj.location
            line = (
                f"seed_world: {what} {obj.dbref} in "
                f"{f'{where.key} {where.dbref}' if where else 'nothing'}: {why}"
            )
            if not remove:
                logger.log_warn(f"{line}. Kept; seed_world(remove_gone=True) deletes it")
            elif obj.delete():
                counts["removed"] += 1
                logger.log_info(f"{line}; removed")
            else:
                logger.log_warn(f"{line}, but it refused to be deleted")


def _report_stranded(zcoord):
    """
    Warn about every node seeded on `zcoord`'s map that stands on no room of
    it -- its room was taken off the map, and the room's deletion moved it
    home (`objects.py` `clear_contents`). The seed finds it by its tag, so
    it never lays it again; it leaves it where it is (where it goes is
    staff's to say) and names it. Found by the seed_id's form (`_map_nodes`)
    -- the map's coordinate in a hand-drawn map's row, the world's in a
    generated one's (LSD14), under the map's name either way -- so a node
    whose row is gone is found too, unless `_sweep_gone` has deleted it.
    Returns how many.
    """
    stranded = 0
    for node in _map_nodes(zcoord):
        where = node.location
        if getattr(where, "xyz", (None, None, None))[2] == zcoord:
            continue
        stranded += 1
        logger.log_warn(
            f"seed_world: node {node.tags.get(category=SEED_CATEGORY)!r} {node.dbref} "
            f"stands in {where.key if where else 'nothing'} "
            f"({where.dbref if where else '-'}), on no room of map {zcoord!r}: "
            "its room left the map. The seed leaves it there and never lays it "
            "again; delete it or move it back by hand"
        )
    return stranded


def _spawn_node(spec, room):
    """
    Spawn the node a NODES or GRID_NODES row names into `room`; return it.

    The shipped prototype itself, plus where the node stands and its seed
    tag -- so the node is tagged ("<key>", "from_prototype") like anything
    `@spawn <key>` makes. Not a child prototype: a child without a
    prototype_key gets a hashed one from the spawner, and a child that repeats
    its parent's key is refused ("tries to parent itself"). search_prototype
    returns a shallow copy of the module's dict, so top-level keys are ours to
    replace; tags gets a new list, never an in-place append into one the
    module might share. A row's own "desc" replaces the prototype's (species
    is flavour, AD2); the home is left to the spawner, DEFAULT_HOME.
    """
    prototype = _prototype(spec["prototype"])
    prototype["location"] = room
    prototype["tags"] = list(prototype.get("tags", [])) + [(spec["seed_id"], SEED_CATEGORY)]
    if spec.get("desc"):
        prototype["desc"] = spec["desc"]
    spawned = spawn(prototype)
    if not spawned:
        raise RuntimeError(f"seed_world: spawning {spec['seed_id']!r} failed")
    return spawned[0]


def _seed_nodes(counts):
    for spec in seed_data.NODES:
        if find_seeded(spec["seed_id"]):
            counts["skipped"] += 1
            continue
        _spawn_node(spec, _room(spec["room"]))
        counts["created"] += 1


def _placed_scrolls():
    """The seed_ids in the scroll ledger, as a set (empty on a fresh database)."""
    return set(ServerConfig.objects.conf(SCROLL_LEDGER_KEY, default=list))


def _scroll_row(recipe_name):
    """The SCROLLS row for `recipe_name`; raises ValueError if there is none."""
    for spec in seed_data.SCROLLS:
        if spec["recipe"] == recipe_name:
            return spec
    raise ValueError(
        f"no seeded scroll for recipe {recipe_name!r} -- "
        f"world/seed_data.py SCROLLS names: "
        f"{', '.join(row['recipe'] for row in seed_data.SCROLLS)}"
    )


def _place_scroll(spec):
    """
    Spawn one scroll for `spec`, stamp it, and record it in the ledger.

    Tagged and placed at spawn, as the nodes are, so it is never an untagged
    object; stamped right after, through `Scroll.stamp` -- the scroll's identity
    (`db.recipe` and its key) is never set by hand. The ledger write comes last.
    """
    prototype = _prototype(SCROLL_PROTOTYPE)
    prototype["location"] = _room(spec["room"])
    prototype["tags"] = list(prototype.get("tags", [])) + [(spec["seed_id"], SEED_CATEGORY)]
    spawned = spawn(prototype)
    if not spawned:
        raise RuntimeError(f"seed_world: spawning {spec['seed_id']!r} failed")
    scroll = spawned[0]
    scroll.stamp(spec["recipe"])
    placed = _placed_scrolls()
    placed.add(spec["seed_id"])
    ServerConfig.objects.conf(SCROLL_LEDGER_KEY, sorted(placed))
    return scroll


def _seed_scrolls(counts):
    placed = _placed_scrolls()
    for spec in seed_data.SCROLLS:
        # The ledger catches a scroll that was placed and learned; find_seeded
        # catches one that exists without a ledger entry (a dev database that
        # was seeded by hand, or a run that died between spawn and ledger).
        if spec["seed_id"] in placed or find_seeded(spec["seed_id"]):
            counts["skipped"] += 1
            continue
        _place_scroll(spec)
        counts["created"] += 1


def reseed_scroll(recipe_name):
    """
    Put one scroll of `recipe_name` back in its seeded room, if none exists.

    The staff replenishment path (Launch Minimum LM9: *manual, for the alpha*;
    the runbook line is L4.1's). It ignores the ledger -- that is what makes it
    a deliberate act rather than a side effect of `seed_world()` -- but not the
    world: while a scroll with this seed tag exists anywhere, it spawns nothing.
    It never deletes.

    Args:
        recipe_name (str): a recipe with a row in `seed_data.SCROLLS`.

    Returns:
        Scroll or None: the new scroll, or None if one already exists.

    Raises:
        ValueError: no SCROLLS row names `recipe_name` (a typo must not make
            a scroll the seed does not know about).
        RuntimeError: the seeded room does not exist (run `seed_world()` first).
    """
    spec = _scroll_row(recipe_name)
    if find_seeded(spec["seed_id"]) is not None:
        return None
    return _place_scroll(spec)


def seed_world(limbo=None, *, remove_gone=False):
    """
    Build every room, exit and node in `world/seed_data.py` that does not
    exist yet, and place every scroll that has never been placed.

    Args:
        limbo (Object, optional): where the area's entrance exit stands.
            Defaults to settings.DEFAULT_HOME; tests pass their own room.
        remove_gone (bool): delete what the "gone" counts name, where the
            seed otherwise names and keeps it (FID3). By name alone, so that
            nothing deletes by a slip.

    Returns:
        dict: {"rooms" | "exits" | "nodes" | "scrolls":
            {"created": int, "skipped": int},
            "maps": {"joined": int, "unspawned": int, "cleared": int,
            "stranded": int},
            "gone": {"nodes": int, "creatures": int, "removed": int}}. "gone"
            counts what was found, deleted or not. A scroll in the ledger
            counts as skipped whether or not it still exists. An exit into a
            grid map counts under "exits", and a node in one under "nodes",
            only when its map is joined.

    Raises:
        RuntimeError, ValueError: no Limbo, an unknown node or scroll
            prototype, a failed spawn, or a spawned map without a room the
            seed names. Deliberately uncaught -- see the module docstring.
    """
    limbo = _resolve_limbo(limbo)
    _check_prototypes()

    summary = {
        "rooms": {"created": 0, "skipped": 0},
        "exits": {"created": 0, "skipped": 0},
        "nodes": {"created": 0, "skipped": 0},
        "scrolls": {"created": 0, "skipped": 0},
        "maps": {"joined": 0, "unspawned": 0, "cleared": 0, "stranded": 0},
        "gone": {"nodes": 0, "creatures": 0, "removed": 0},
    }
    # Order matters: exits, nodes and scrolls look their rooms up by seed tag.
    _seed_rooms(summary["rooms"])
    _seed_exits(summary["exits"], limbo)
    _seed_nodes(summary["nodes"])
    _seed_scrolls(summary["scrolls"])
    # Last: an exit into the grid stands in a seeded room (the grid pass).
    _seed_grid(summary["exits"], summary["nodes"], summary["maps"], summary["gone"],
               remove_gone)
    return summary

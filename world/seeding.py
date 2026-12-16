"""
Build the alpha's authored area from `world/seed_data.py`. Alpha content epic,
Task AC3.1.

    from world.seeding import seed_world
    seed_world()   # -> {"rooms": {"created": 9, "skipped": 0}, "exits": ..., "nodes": ...,
                   #     "scrolls": ..., "maps": {"joined": 1, "unspawned": 0}}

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
hook). It never updates an existing object -- see seed_data's "CHANGING THIS
DATA" for why and what to do instead.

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
exits with a coordinate (x, y, zcoord) at one end, and `seed_data.GRID_NODES`
are resource nodes whose room is a coordinate, each resolved through
`GridRoom.objects`. They are counted under "exits" and "nodes" like the
others. The seed
never adds or spawns a map (World Grid Design XG4), and on a fresh database
it runs at the first start, before `evennia xyzgrid spawn` can (it needs
Limbo). So a map with no room in the database is passed: nothing is laid for
it, it is counted under "maps" as "unspawned", and a warning names the two
commands and asks for a second `seed_world()`. A map that has rooms is
"joined", and a coordinate the seed names and cannot find there raises, as a
missing seeded room does: every room an exit or a node of a map needs is
resolved before anything of that map is laid. The exits are the project's
`Exit`, not `GridExit`: they are not the map's, and a second spawn deletes
only the map's own exits (`xymap_legend.py` `spawn_links`). A second spawn
leaves an object lying in a grid room where it is (World Grid Foundation
Decomposition §4), so a node stays; one whose room is taken off the map is
moved to its home, Limbo, by the room's deletion (`objects.py`
`clear_contents`).

WHAT IT DOES NOT DO
-------------------
It never creates the Treasury (AD7): `typeclasses/treasury.py` holds that a
database must not silently acquire a money-holding object nobody placed. The
Treasury is an admin step in AC3.2's runbook. It touches no object without one
of its own seed tags.

MULTIPLAYER
-----------
Seeding runs once per database -- from the setup hook before any player exists,
or from an admin `@py`. It takes no lock: two admins seeding the same database
at the same moment could both miss a lookup and build a pair. That is not a
case worth code; it is a case for not doing that.
"""

from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from evennia.prototypes.prototypes import search_prototype
from evennia.server.models import ServerConfig
from evennia.prototypes.spawner import spawn
from evennia.utils import logger
from evennia.utils.create import create_object
from evennia.utils.search import search_object, search_tag

from typeclasses.gridrooms import GridRoom
from world import seed_data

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
    first is used and the rest reported, never deleted -- deleting is not the
    seeder's job.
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


def _check_prototypes():
    """Fail before building anything if a node or the scroll prototype is unknown."""
    for node in seed_data.NODES + seed_data.GRID_NODES:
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


def _grid_map(spec):
    """The zcoord of the map a GRID_EXITS or GRID_NODES row lies on."""
    if "room" in spec:
        return spec["room"][2]
    return (spec["from"] if _is_coordinate(spec["from"]) else spec["to"])[2]


def _seed_grid(exit_counts, node_counts, map_counts):
    exits_by_map, nodes_by_map = {}, {}
    for spec in seed_data.GRID_EXITS:
        exits_by_map.setdefault(_grid_map(spec), []).append(spec)
    for spec in seed_data.GRID_NODES:
        nodes_by_map.setdefault(_grid_map(spec), []).append(spec)

    for zcoord in dict.fromkeys([*exits_by_map, *nodes_by_map]):
        exits = exits_by_map.get(zcoord, [])
        nodes = nodes_by_map.get(zcoord, [])
        if not GridRoom.objects.filter_xyz(xyz=("*", "*", zcoord)).exists():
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
        exits_todo = [
            (spec, _end(spec["from"]), _end(spec["to"]))
            for spec in exits
            if not find_seeded(spec["seed_id"])
        ]
        nodes_todo = [
            (spec, _grid_room(spec["room"]))
            for spec in nodes
            if not find_seeded(spec["seed_id"])
        ]
        exit_counts["skipped"] += len(exits) - len(exits_todo)
        node_counts["skipped"] += len(nodes) - len(nodes_todo)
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
        map_counts["joined"] += 1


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


def seed_world(limbo=None):
    """
    Build every room, exit and node in `world/seed_data.py` that does not
    exist yet, and place every scroll that has never been placed.

    Args:
        limbo (Object, optional): where the area's entrance exit stands.
            Defaults to settings.DEFAULT_HOME; tests pass their own room.

    Returns:
        dict: {"rooms" | "exits" | "nodes" | "scrolls":
            {"created": int, "skipped": int},
            "maps": {"joined": int, "unspawned": int}}. A scroll in the ledger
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
        "maps": {"joined": 0, "unspawned": 0},
    }
    # Order matters: exits, nodes and scrolls look their rooms up by seed tag.
    _seed_rooms(summary["rooms"])
    _seed_exits(summary["exits"], limbo)
    _seed_nodes(summary["nodes"])
    _seed_scrolls(summary["scrolls"])
    # Last: an exit into the grid stands in a seeded room (the grid pass).
    _seed_grid(summary["exits"], summary["nodes"], summary["maps"])
    return summary

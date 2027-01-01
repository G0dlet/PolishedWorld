"""
The alpha's authored area, as data. Alpha content epic, Task AC3.1.

This module is pure data: no Evennia imports, no logic. `world/seeding.py`
builds it into a database with `seed_world()` (and one scroll at a time with
`reseed_scroll()`); the only other readers are `tests/test_recipe_sources.py`,
which counts `SCROLLS` as a source for knowledge-gated recipes, and
`world/arrival.py`, which reads `ARRIVAL_ROOM` when a character is made.

WHY THE WORLD IS DATA IN GIT
----------------------------
A room typed in with `dig` and `desc` lives in one database and nowhere else.
The alpha's area has to come up identically on Adam's dev database, on a fresh
one (AC3.2's setup hook) and on the public test server, so it is written down
here and versioned with the code that depends on it.

SEED IDS
--------
Every room, exit and node has a `seed_id` -- a stable, readable name that the
seeder stores as the tag `(<seed_id>, "seed")` on the object it creates and
looks up before creating it again. The schema:

    alpha.room.<room>                 a room
    alpha.exit.<from-room>.<name>     an exit, named after where it stands
    alpha.node.<room>.<prototype>     a resource node
    alpha.node.<zcoord>.<x>.<y>.<prototype>
                                      a resource node in a grid room: the
                                      coordinate, not the room's name, which
                                      the map may change (XG6, XG9). A
                                      generated map's rows, in its own
                                      module, carry the world's coordinate
                                      (Large Surfaces LSD14, LS-T6)
    alpha.scroll.<recipe>             a stamped recipe scroll (spaces in the
                                      recipe name become underscores)

A seed_id is an identity, not a label: renaming one makes the seeder build a
second object next to the first. Room keys and descs can be reworded freely
here -- but see "CHANGING THIS DATA" below for what that does to a database
that already has the area.

CHANGING THIS DATA
------------------
The seeder skips anything whose seed_id already exists; it never updates an
object it seeded (no-backfill, and the database is the only writer of a built
world -- a node's `available` and `last_regen`, or a desc a builder edited in
game, must never be overwritten by a re-seed). A change made here therefore
reaches fresh databases only. To push it into an existing one, delete the
object in game and run `seed_world()` again.

THE PLACEMENT RULE (roadmap, Stage 6 entry)
-------------------------------------------
Resource nodes exist only through this seed, and only in the alpha's area: an
`alpha_area` room, or a grid room of a map in `GRID_MAPS` (World Grid Design,
question 2, narrowed the Rev 27 interim rule so; XG-T6). At most one node of
each prototype per room: two of a kind in one room would make `forage <node>`
a multimatch. `tests/test_seeding.py` asserts all three.

ROOM FIELDS
-----------
    seed_id         see above
    key             the room's name
    desc            the room's description (`db.desc`)
    is_indoor       sheltered: always temperate (world/thermal.py), and no
                    weather echoes (world/weather.py)
    thermal_regime  None = follow season and weather; "cold" / "temperate" /
                    "hot" pins a microclimate (world/thermal.py:thermal_regime)
    is_haven        a haven (world/haven.py, PV3): no attack begins there and a
                    player's body stays its owner's. Written only when True;
                    a room without the Attribute is no haven (HV2, HV3)
    is_bedded       bedded throughout (world/sleep.py, NID3): whoever sleeps
                    there has bedding. Written only when True. The desc says
                    what they lie on
    spawn_creatures None, or {creature prototype_key: target count}; the
                    seeder also adds the tag CreatureSpawnScript queries
    spawn_wait      None, or the real seconds of the server's runtime a
                    species must have been missing before the room is filled
                    again (Dangerous Rooms DRD8 (3)). Written only when given;
                    a room without the Attribute is filled as soon as it is
                    short (typeclasses/scripts.py:CreatureSpawnScript)
    creature_range  None, or the key of the range the room lies in: a tag in
                    the category `world/creature_turn.py` reads, so that a
                    creature whose home lies in it follows its prey inside it
                    (Dangerous Rooms DR7 (2), DRD8 (2)). A haven is never in
                    one. Written only when given
    start_distance  None, or the name of a step in `world/distance.py`'s
                    STEPS: where a pair of bodies begins in the room (PJ2 (3),
                    PJD5). Written only when given; a room without the
                    Attribute begins "open", and only `distance.start` reads
                    it. The Den alone is "close" (PJ6 (5))

SCROLL FIELDS (Launch Minimum L3.3)
-----------------------------------
    seed_id         see above
    recipe          the canonical recipe name the scroll is stamped with
                    (`Scroll.stamp`), a `requires_knowledge` recipe
    room            the seed_id of the room it is placed in

Scrolls are the one seeded object a player consumes (`learn` deletes it), so
"skip, never sync" needs more than the seed tag here: the seeder records every
scroll it has placed, and `seed_world()` never places one twice, even after it
was learned. Replenishing is a staff decision, one recipe at a time, with
`reseed_scroll(<recipe>)` (see world/seeding.py).
"""

# The one exit that does not start in a seeded room stands in Limbo -- the
# database's DEFAULT_HOME, which the seeder resolves. Limbo itself is created by
# Evennia, not by this seed.
LIMBO = "limbo"

ROOMS = (
    {
        "seed_id": "alpha.room.temple",
        "key": "Old Temple",
        "desc": (
            "Weathered stone pillars hold up a roof of old timber, and the air "
            "inside is still and dry. An altar of grey stone stands at the far "
            "end, worn smooth by many hands. Pallets of straw lie along one wall, "
            "each with the hollow of some earlier sleeper in it. Daylight falls "
            "through the open doorway onto the flagstones."
        ),
        "is_indoor": True,
        "thermal_regime": None,
        "is_haven": True,
        "is_bedded": True,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": None,
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.clearing",
        "key": "Temple Clearing",
        "desc": (
            "A wide clearing opens before the temple steps. Paths of trodden "
            "earth lead north into tall grass, east towards the sound of "
            "running water and west under the trees. A berry bush grows at the "
            "edge, and fallen branches lie where the wind has left them."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": None,
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.meadow",
        "key": "Meadow",
        "desc": (
            "Tall grass and wildflowers sway across an open meadow. Fibrous "
            "plants grow thick among the grass, and a gourd vine trails over "
            "the ground. Small tracks wind between the tussocks."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": {"rabbit": 3},
        "spawn_wait": None,
        "creature_range": None,
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.brook",
        "key": "Brook",
        "desc": (
            "A clear brook runs over pebbles here, fed by a spring that wells "
            "up between mossy stones. Its bank is a slope of grey clay, slick "
            "where the water has worked at it."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": None,
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.woods",
        "key": "Edge of the Woods",
        "desc": (
            "Old trees stand close together, their branches meeting overhead. "
            "The ground is soft with fallen leaves. To the north it rises "
            "towards bare rock; to the east the clearing shows between the "
            "trunks. To the west a narrow game trail slips away into deeper "
            "shade."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": {"rabbit": 1},
        "spawn_wait": None,
        # Outside the den's range: the pursuit ends at the edge (DRD8).
        "creature_range": None,
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.ridge",
        "key": "Stony Ridge",
        "desc": (
            "The trees give way to a bare ridge of broken rock. Stone juts from "
            "the hillside in rough outcrops, and dark nodules of flint lie "
            "scattered among the scree."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": None,
        "start_distance": None,
    },
    # Dangerous Rooms DR12, DRD8: three rooms in a row west of Edge of the
    # Woods, the den a dead end, the three one range. The player chooses the
    # danger twice before meeting it, and a pursuit ends at the edge.
    {
        "seed_id": "alpha.room.trail",
        "key": "Game Trail",
        "desc": (
            "No bird sings here. A narrow trail runs west between the trunks, "
            "trodden by something lower than a man. Tufts of grey hair hang "
            "on the bramble at knee height. The prints in the soft ground are "
            "a dog's, and larger."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": "alpha.range.den",
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.hollow",
        "key": "The Hollow",
        "desc": (
            "A sour, musky smell hangs under the trees. The ground drops into "
            "a hollow thick with fern. Bones lie in the leaf mould, cracked "
            "for the marrow. To the north a track through the fern is beaten "
            "flat."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": None,
        "spawn_wait": None,
        "creature_range": "alpha.range.den",
        "start_distance": None,
    },
    {
        "seed_id": "alpha.room.den",
        "key": "The Den",
        "desc": (
            "It smells of wet fur and old meat. A shelf of rock leans out over "
            "bare, trampled earth. Gnawed bone lies about a low opening under "
            "the stone."
        ),
        "is_indoor": False,
        "thermal_regime": None,
        "is_haven": False,
        "is_bedded": False,
        "spawn_creatures": {"wolf": 1},
        # A calibration constant (DRD8 (4)): six real hours, one game day at
        # TIME_FACTOR 4 -- time to fetch the fallen's bodies and coin after a
        # win (DL1), and a new source of hide, bone and meat not to be ground.
        # The first wolf waits it too: the script stamps the room the first
        # time it finds the wolf missing (DRD8 (3)).
        "spawn_wait": 21600,
        "creature_range": "alpha.range.den",
        # PJ6 (5), PJD5: a tight room -- a shelf of rock over a low opening --
        # where two bodies cannot stand apart, so a pair begins close. The
        # wolf leaves it only in pursuit, and arrives close to its prey.
        "start_distance": "close",
    },
)

# Where a finished character arrives and what becomes its home (Arrival AV2):
# `world.arrival` finds the room by this seed tag at runtime, so it must be a
# seed_id in ROOMS above. Renaming that seed_id without re-tagging the live room
# sends newcomers nowhere -- they are still made, in Limbo, with a log line
# (AV6). To move the arrival, change this one line.
ARRIVAL_ROOM = "alpha.room.temple"

# "from" and "to" are seed_ids (or LIMBO). Every passage inside the area is two
# exits, one each way; the Limbo exit is one-way -- Limbo is admin space.
EXITS = (
    {"seed_id": "alpha.exit.limbo.temple", "key": "temple", "aliases": [],
     "from": LIMBO, "to": "alpha.room.temple"},

    {"seed_id": "alpha.exit.temple.out", "key": "out", "aliases": ["o"],
     "from": "alpha.room.temple", "to": "alpha.room.clearing"},
    {"seed_id": "alpha.exit.clearing.temple", "key": "temple", "aliases": ["in"],
     "from": "alpha.room.clearing", "to": "alpha.room.temple"},

    {"seed_id": "alpha.exit.clearing.north", "key": "north", "aliases": ["n"],
     "from": "alpha.room.clearing", "to": "alpha.room.meadow"},
    {"seed_id": "alpha.exit.meadow.south", "key": "south", "aliases": ["s"],
     "from": "alpha.room.meadow", "to": "alpha.room.clearing"},

    {"seed_id": "alpha.exit.clearing.east", "key": "east", "aliases": ["e"],
     "from": "alpha.room.clearing", "to": "alpha.room.brook"},
    {"seed_id": "alpha.exit.brook.west", "key": "west", "aliases": ["w"],
     "from": "alpha.room.brook", "to": "alpha.room.clearing"},

    {"seed_id": "alpha.exit.clearing.west", "key": "west", "aliases": ["w"],
     "from": "alpha.room.clearing", "to": "alpha.room.woods"},
    {"seed_id": "alpha.exit.woods.east", "key": "east", "aliases": ["e"],
     "from": "alpha.room.woods", "to": "alpha.room.clearing"},

    {"seed_id": "alpha.exit.woods.north", "key": "north", "aliases": ["n"],
     "from": "alpha.room.woods", "to": "alpha.room.ridge"},
    {"seed_id": "alpha.exit.ridge.south", "key": "south", "aliases": ["s"],
     "from": "alpha.room.ridge", "to": "alpha.room.woods"},

    {"seed_id": "alpha.exit.woods.west", "key": "west", "aliases": ["w"],
     "from": "alpha.room.woods", "to": "alpha.room.trail"},
    {"seed_id": "alpha.exit.trail.east", "key": "east", "aliases": ["e"],
     "from": "alpha.room.trail", "to": "alpha.room.woods"},

    {"seed_id": "alpha.exit.trail.west", "key": "west", "aliases": ["w"],
     "from": "alpha.room.trail", "to": "alpha.room.hollow"},
    {"seed_id": "alpha.exit.hollow.east", "key": "east", "aliases": ["e"],
     "from": "alpha.room.hollow", "to": "alpha.room.trail"},

    {"seed_id": "alpha.exit.hollow.north", "key": "north", "aliases": ["n"],
     "from": "alpha.room.hollow", "to": "alpha.room.den"},
    {"seed_id": "alpha.exit.den.south", "key": "south", "aliases": ["s"],
     "from": "alpha.room.den", "to": "alpha.room.hollow"},
)

# The grid's maps the seed joins to the area (World Grid Design XG3), by the
# map's zcoord, with the module `evennia xyzgrid add` takes. The seed never
# adds or spawns a map (XG4: spawn is a deploy step with a backup first); it
# names the module in its log line when a map has no rooms (XGD7). Each map
# here is passed even with no row below: once spawned, its rooms lose what
# their prototypes no longer state (XG-T7). A `knagoz_<cell>` map is written
# by `tools/atlas_maps.py` from the frozen extraction (Large Surfaces LSD2,
# LS-T4); its modules are the ones `tests/test_atlas_maps.py` holds equal
# to the generator, and a map named in `tools.atlas_maps.OPEN` stands here:
# the peninsula's five cells, which border each other and are spawned
# together (LSD16, LS-T9).
GRID_MAPS = {
    "alpha_north": "world.maps.alpha_north",
    "knagoz_4114": "world.maps.knagoz_4114",
    "knagoz_4115": "world.maps.knagoz_4115",
    "knagoz_4116": "world.maps.knagoz_4116",
    "knagoz_4117": "world.maps.knagoz_4117",
    "knagoz_4257": "world.maps.knagoz_4257",
}

# Exits with a grid room at one end or both. A grid end is a coordinate
# (x, y, zcoord), which `world/seeding.py`'s grid pass resolves once the map
# is spawned; any other end is a seed_id. Kept apart from EXITS, which are
# laid on every database: these are laid only where the maps' rooms exist,
# and a row is held, with a warning, while the map at its other end has
# none. The coordinates are `world.maps.alpha_north`'s `JOIN` and
# `CELL_JOIN`, and the cell's room beside the joined side of the
# settlement's square (`tools.atlas_maps.JOINED`), written out because this
# module imports nothing; tests hold them equal. Neither map draws a link
# where these lead, so each is the only exit of its name in its room.
#
# The Meadow and the Stile (XG-T5); Open Heath and the cell's room at
# world (2249, 990), north of the settlement (Large Surfaces LSD12, LS-T5).
GRID_EXITS = (
    {"seed_id": "alpha.exit.meadow.north", "key": "north", "aliases": ["n"],
     "from": "alpha.room.meadow", "to": (1, 0, "alpha_north")},
    {"seed_id": "alpha.exit.stile.south", "key": "south", "aliases": ["s"],
     "from": (1, 0, "alpha_north"), "to": "alpha.room.meadow"},
    {"seed_id": "alpha.exit.heath.north", "key": "north", "aliases": ["n"],
     "from": (1, 3, "alpha_north"), "to": (14, 9, "knagoz_4115")},
    {"seed_id": "alpha.exit.knagoz_4115.14.9.south", "key": "south", "aliases": ["s"],
     "from": (14, 9, "knagoz_4115"), "to": (1, 3, "alpha_north")},
)


# One node of each node prototype but two, the fishing ground and the rotting
# log, which lie on the generated maps alone. The stone axe's three inputs
# (flint, stick, fiber for twine) sit in three different rooms and the tree it
# fells two steps from the temple, so that distance means something once
# weight does (AD8).
NODES = (
    {"seed_id": "alpha.node.clearing.berry_bush",
     "room": "alpha.room.clearing", "prototype": "berry_bush"},
    {"seed_id": "alpha.node.clearing.stick_deadfall",
     "room": "alpha.room.clearing", "prototype": "stick_deadfall"},
    {"seed_id": "alpha.node.meadow.fiber_plant",
     "room": "alpha.room.meadow", "prototype": "fiber_plant"},
    {"seed_id": "alpha.node.meadow.gourd_vine",
     "room": "alpha.room.meadow", "prototype": "gourd_vine"},
    {"seed_id": "alpha.node.brook.spring",
     "room": "alpha.room.brook", "prototype": "spring"},
    {"seed_id": "alpha.node.brook.clay_bank",
     "room": "alpha.room.brook", "prototype": "clay_bank"},
    {"seed_id": "alpha.node.woods.tree",
     "room": "alpha.room.woods", "prototype": "tree"},
    {"seed_id": "alpha.node.ridge.stone_outcrop",
     "room": "alpha.room.ridge", "prototype": "stone_outcrop"},
    {"seed_id": "alpha.node.ridge.flint_scatter",
     "room": "alpha.room.ridge", "prototype": "flint_scatter"},
)


# Nodes in grid rooms (World Grid Foundation XG-T6; XG6, XG9), written by
# hand. A generated map states its own in its module, as `GRID_NODES` of the
# same form, written by `tools/atlas_maps.py` from `world/room_resources.py`
# and laid by the same pass (Large Surfaces LS-T6; LSD14). "room" is a
# coordinate (x, y, zcoord), resolved by `world/seeding.py`'s grid pass once
# the map is spawned, as the grid end of a GRID_EXITS row is; where the map
# has no rooms they are not laid. Kept apart from NODES for that reason. Each
# node's home is Limbo, as every seeded node's (the spawner's DEFAULT_HOME):
# a room taken off the map moves what stands in it there. A row may give its
# own "desc": species is flavour (AD2), so the Birch Stand's tree is a birch
# and yields the same wood. Skip, never sync, holds here too: a desc changed
# below does not reach a node already laid.
#
# Sources and their sinks (pillar 1): the tree's wood goes to the club, the
# quarterstaff, the spear, the bow, the target shield and the tent; the
# outcrop's stones to the stone axe and the milling stones.
GRID_NODES = (
    {"seed_id": "alpha.node.alpha_north.2.2.tree",
     "room": (2, 2, "alpha_north"), "prototype": "tree",
     "desc": (
         "A tall birch, straighter than the rest, its papery bark peeling in "
         "curls. Nothing comes off it by hand."
     )},
    {"seed_id": "alpha.node.alpha_north.0.3.stone_outcrop",
     "room": (0, 3, "alpha_north"), "prototype": "stone_outcrop"},
)


# Launch Minimum LM9: one stamped scroll per knowledge-gated recipe with fewer
# than two profession grantors (world/professions.py) -- linen shirt and leather
# boots (one grantor each) and the thirteen with none. Without these, a recipe
# with no grantor can never be learned by anyone; tests/test_recipe_sources.py
# fails if a gated recipe has neither a grant nor a row here. All in the temple,
# the room every player sees first and where the Treasury stands (OQ2).
SCROLLS = (
    {"seed_id": "alpha.scroll.linen_shirt",
     "recipe": "linen shirt", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.leather_boots",
     "recipe": "leather boots", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.hood",
     "recipe": "hood", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.scrollcase",
     "recipe": "scrollcase", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.bandolier",
     "recipe": "bandolier", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.breeches",
     "recipe": "breeches", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.sack",
     "recipe": "sack", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.backpack",
     "recipe": "backpack", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.shoes",
     "recipe": "shoes", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.robe",
     "recipe": "robe", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.reversible_clothes",
     "recipe": "reversible clothes", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.linen_cuirass",
     "recipe": "linen cuirass", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.saddlebag",
     "recipe": "saddlebag", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.bone_armour",
     "recipe": "bone armour", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.tent",
     "recipe": "tent", "room": "alpha.room.temple"},
    # Gear GR24 (GR-T12): the four pieces of armour, gated as the two that
    # exist are. A database seeded before Gear got exactly these four on its
    # next seed_world(): its ledger knew only the fifteen above.
    {"seed_id": "alpha.scroll.soft_leather_trews",
     "recipe": "soft leather trews", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.bone_helm",
     "recipe": "bone helm", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.hard_leather_vambraces",
     "recipe": "hard leather vambraces", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.hard_leather_hauberk",
     "recipe": "hard leather hauberk", "room": "alpha.room.temple"},
    # Healing HL-T6 (HL3): the healer's kit, whose recipe is the Healing
    # skill. A database seeded before it gets exactly this one on its next
    # seed_world(): the ledger knows the nineteen above.
    {"seed_id": "alpha.scroll.healers_kit",
     "recipe": "healer's kit", "room": "alpha.room.temple"},
    # Water Vessels VSD5: no profession grants the leather vessels. A database
    # seeded before them gets exactly theirs on its next seed_world().
    {"seed_id": "alpha.scroll.leather_waterskin",
     "recipe": "leather waterskin", "room": "alpha.room.temple"},
    {"seed_id": "alpha.scroll.leather_bucket",
     "recipe": "leather bucket", "room": "alpha.room.temple"},
)

"""
Unit tests for the alpha area's seed data and seeder. Alpha content epic,
Task AC3.1.

These run the shipped `seed_data` through the shipped `seed_world()` into the
test database: what fails here fails on a fresh database.

WHAT IS WORTH TESTING HERE
--------------------------
1. **A second run builds nothing.** The whole point of the seeder: AC3.2 calls
   it on every fresh database and Adam calls it on his existing one. Counted
   twice -- by the summary and by the database -- because a summary can lie.
2. **It skips, it never syncs.** A desc edited in game survives a re-seed, and
   a deleted object comes back alone. This pins seed_data's "CHANGING THIS
   DATA" promise from both sides.
3. **The placement rule** (roadmap, Stage 6 entry): every ResourceNode in the
   database stands in an `alpha_area` room (or a grid room, 10 below) and carries a seed tag and its
   prototype's `from_prototype` tag; every node prototype, a subclass's
   too, is placed in the settlement, at most one of each per room, or stands
   in `ON_THE_MAPS_ALONE`, and is then held to a row of `RESOURCES` and to
   the generated maps (Fishing Decomposition FI-T13); and each node
   answers to its own key the way `forage` searches, without a multimatch.
4. **Spawn rooms** are found by the query CreatureSpawnScript itself runs, and
   carry the config it reads; rooms that are not spawn rooms are not found.
5. **The Treasury is not seeded** (AD7). It is found by dbref, not by tag, so
   the test counts its typeclass in the whole database.
6. **The data is sound before it is built**: unique seed_ids, every node
   prototype resolves, every room carries its desc, is_indoor,
   thermal_regime and is_haven (the flag written on the haven alone, HV-T1),
   is_bedded (likewise, on the temple alone, NI-T2),
   and spawn_wait (written only where the seed gives one, DR-T3) and
   start_distance (likewise, Projectiles PJ-T7; read in tests/test_distance.py),
   every exit joins the rooms it names, every room can be
   reached from Limbo and every passage leads back, and a missing
   Limbo stops the seeder before it creates anything.
7. **Scrolls are placed once** (Launch Minimum L3.3): the first run places
   twenty-two stamped scrolls in the temple; a scroll that was learned is not put
   back by `seed_world()` (the ledger), nor is one that exists without a ledger
   entry (find_seeded); `reseed_scroll()` adds exactly one, spawns nothing
   while the seeded scroll exists anywhere, and refuses a recipe with no row.
   The counts are written by hand (lesson 74). That every gated recipe has a
   source is `tests/test_recipe_sources.py`'s job.
8. **The dangerous rooms** (Dangerous Rooms DR-T19; DR12, DRD8): the trail,
   the hollow and the den, their six exits, their range on the three and on
   none of the six older rooms or any haven, the den's wolf and its wait and
   nobody else's, and the six older texts unchanged but for one sentence in
   Edge of the Woods -- all written by hand, so that a mutant of the data
   meets a figure it did not write. A wolf the spawn script places in the
   den reads the three as its range through `creature_turn.range_of`.
9. **The grid pass** (World Grid Foundation XG-T5; XG3, XGD7). With
   `alpha_north` spawned (`spawn_grid` from `tests/test_grid_walk.py`, the
   grid's cache in a temporary folder and the grid deleted before
   `super().tearDown()`), the Meadow's `north` reaches The Stile and its
   `south` comes back, each laid once and kept by a second seed and a second
   spawn, and both are the project's `Exit`; with the test map spawned
   first, which also has a room at (1, 0), the join is still The Stile.
   `alpha_north` stands in `GRID_MAPS` alone in these tests and in the
   idempotency test, and `GRID_EXITS` holds its own rows alone, since a
   generated map is not spawned here (Large Surfaces LS-T4, LS-T5);
   `TestSeedData` reads the real tables, each map's zcoord its module's.
   Without the map the seed returns, counts one unspawned map, names both
   commands in one warning and leaves the nine rooms whole; a seed after the
   spawn then lays the two. A spawned map without its join raises before
   either exit is laid. Mutants (XGM12-XGM15): the lookup with the map's Z
   as a wildcard; the unspawned map raising; the missing node passed over
   in silence; the exits made as `GridExit`.
   **The join to the cell** (Large Surfaces LS-T5; LSD12): with
   `alpha_north` spawned beside a made-up stand-in for `knagoz_4115` -- two
   rooms at (14, 9) and (14, 10), so the spawn takes no minute -- and the
   real tables, Open Heath's `north` reaches the cell's room at (14, 9) and
   its `south` comes back, the summary counts both and the two maps, a
   second seed lays nothing and a second spawn keeps them, and a character
   walks north and back (the red before green). Every row has its way
   back, and the two-ended rows join `CELL_JOIN` to the cell. Without the
   cell the seed does not raise: the Meadow's two are laid, the heath's
   `north` is held with a warning naming it and the map, and a seed after
   the cell's spawn lays the two. Mutants (LSM15-LSM16): the way back left
   out; the join laid where the map is not spawned. These tests stand the
   first map and the cell in `GRID_MAPS` alone (`CELL_AND_FIRST_MAP`): the
   peninsula's other four maps are not spawned here and would each be
   counted unspawned (LS-T9).
10. **Nodes in grid rooms** (World Grid Foundation XG-T6; XG6, XG9). With
   `alpha_north` spawned, the Birch Stand's tree (a birch by its row's own
   desc, the tree prototype otherwise) and the Cairn's outcrop stand in
   their rooms, each laid once, kept by a second seed and a second spawn,
   homed where every seeded node is, and found by `forage` as in a plain
   room; a grid room without a node has nothing to forage. The placement
   rule reads the grid: every node stands in an `alpha_area` room or in a
   grid room of a map in `GRID_MAPS`. Without the map no grid node is laid,
   the warning counts them, and a seed after the spawn lays them; a map
   without its join lays none of them either. A grid node's seed_id carries
   its coordinate. Mutants (XGM16, XGM18): the seed_id without its
   coordinate; a node laid again at every seed. XGM17 is dropped: no grid
   node stands on a coordinate the test map also has.
11. **What a prototype no longer states** (World Grid Foundation XG-T7;
   XGD2, OQ-XG3). A test map (`clear_map`) stands in `GRID_MAPS` alone, is
   spawned and seeded, then spawned again from its changed dict -- a real
   second spawn. The spawn alone leaves the `creature_spawn` flag (§4 of the
   decomposition, the red test); after the seed the room that lost its flag,
   its range, its winter desc and the three facts of its place (`biome`,
   `coast`, `river`; Biome Fragments BF-T5) has lost them all, while an
   attribute and two tags outside the lists stay, and the rooms that kept
   their flag keep it. The pass logs one line naming what it removed and counts the room
   "cleared"; a second seed removes nothing. A node whose room left the map
   is warned about, counted "stranded" and kept. Mutants (XGM19-XGM23): the
   pass skipped; every listed tag removed, stated or not; every attribute
   outside the list removed too; the prototype read from (y, x); the list
   emptied. BFM15 (Biome Fragments BF-T5): a fact left out of the list.
12. **What a room no longer holds** (Fishing Decomposition FI-T4; FID3). A
   small map (`GONE_MAP`) with a node whose row is then taken away and
   creatures whose home names them, names another species or names none.
   Without the word the seed names each in a warning, counts it and keeps
   it; with `remove_gone=True` it is deleted, one log line each. A node with
   a row, a creature its home names, a node with no seed tag, a creature
   whose home is off the map and the settlement's nodes, whose rows are
   `seed_data.NODES`, are never touched. That a fight ends when its target
   is deleted is `tests/test_fight_beat.py`'s. Mutants (FIM9-FIM13, FIM49):
   it deletes without the word; a node that has a row; a creature its home
   names; it reports nothing; an object with no seed tag; the settlement's
   nodes read as the map's.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_seeding
"""
import tempfile
from importlib import import_module
from unittest import mock

from django.test import override_settings
from evennia.contrib.grid.xyzgrid import xymap
from evennia.objects.models import ObjectDB
from evennia.prototypes.prototypes import search_prototype
from evennia.prototypes.spawner import spawn
from evennia.server.models import ServerConfig
from evennia.utils.search import search_tag
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest
from evennia.utils.utils import class_from_module, variable_from_module

from commands.crafting_commands import CmdLearn
from tests.test_activity_log import ActivityLogMixin
from tests.test_grid_walk import MAP_MODULE, WALK_MAP, spawn_grid
from tools.atlas_maps import map_string
from typeclasses.exits import Exit
from typeclasses.gridrooms import GridExit, GridRoom
from typeclasses.resources import ResourceNode
from typeclasses.scripts import CreatureSpawnScript
from world import client_state, creature_turn, seed_data, seeding
from world.haven import is_haven
from world.maps import alpha_north, knagoz_4115
from world.room_resources import RESOURCES
from world.sleep import is_bedded
from world.thermal import thermal_regime
from world.seeding import (
    AREA_TAG,
    SCROLL_LEDGER_KEY,
    SEED_CATEGORY,
    SPAWN_TAG,
    find_seeded,
    reseed_scroll,
    seed_world,
)

NODE_TYPECLASS = "typeclasses.resources.ResourceNode"
SCROLL_TYPECLASS = "typeclasses.scroll.Scroll"


def seeded_objects():
    return list(ObjectDB.objects.get_by_tag(category=SEED_CATEGORY))


# The first map alone, as the grid pass's tests and the idempotency test
# count it: the generated maps in `GRID_MAPS` are not spawned in a test, and
# would each be counted unspawned (Large Surfaces LS-T4).
FIRST_MAP_ALONE = {alpha_north.XYMAP_DATA["zcoord"]: alpha_north.__name__}
# The first map and the cell, as the join's tests count them: the
# peninsula's other four maps are not spawned there either (LS-T9).
CELL_AND_FIRST_MAP = {**FIRST_MAP_ALONE, "knagoz_4115": knagoz_4115.__name__}
# And its rows alone: a row to a generated map would be held, with a
# warning, and the map at its far end counted unspawned (LS-T5).
FIRST_MAP_ROWS = tuple(
    spec for spec in seed_data.GRID_EXITS
    if all(end[2] in FIRST_MAP_ALONE for end in (spec["from"], spec["to"])
           if isinstance(end, tuple))
)


# The cell's room beside the settlement's joined side, written by hand
# (lesson 74), and a made-up stand-in for its map: the real one's 404 rooms
# take most of a minute to spawn. Two rooms, (14, 9) and the one north of
# it, so the room has a grid exit of its own besides the seed's `south`.
CELL_ROOM = (14, 9, "knagoz_4115")
CELL_STANDIN = {
    "zcoord": "knagoz_4115",
    "map": f"\n{map_string({(14, 9), (14, 10)})}\n",
    "prototypes": {
        ("*", "*"): {
            "prototype_parent": "xyz_room",
            "key": "Forest",
            "attrs": [("refused", None, None, "")],
        },
    },
}


# The stand-in's own rows, as the generator writes a map's (LS-T6; LSD14):
# a spring north of the joined room and a tree in it, each named by its
# world coordinate -- the cell's origin is world (2235, 981), so the map's
# (14, 9) is world (2249, 990). Written by hand (lesson 74).
CELL_NODES = (
    {"seed_id": "alpha.node.knagoz_4115.2249.990.tree",
     "room": (14, 9, "knagoz_4115"), "prototype": "tree"},
    {"seed_id": "alpha.node.knagoz_4115.2249.991.spring",
     "room": (14, 10, "knagoz_4115"), "prototype": "spring"},
)
# A stand-in with a third room, east of the spring's, and a row for it:
# respawned as CELL_STANDIN, the room leaves the map and its node is stranded.
CELL_STANDIN_WIDER = {**CELL_STANDIN,
                      "map": f"\n{map_string({(14, 9), (14, 10), (15, 10)})}\n"}
WIDER_NODE = {"seed_id": "alpha.node.knagoz_4115.2250.991.berry_bush",
              "room": (15, 10, "knagoz_4115"), "prototype": "berry_bush"}
# Every generated map's rows, read from its module as the seed reads them.
MAP_ROWS = tuple(row for module in seed_data.GRID_MAPS.values()
                 for row in getattr(import_module(module), "GRID_NODES", ()))
# Nodes the generated maps alone hold, never the settlement (Fishing
# Decomposition, FI-T12's and FI-T13's STOPP 0). A node placed nowhere fails
# test_all_node_prototypes_are_placed_once_per_room_at_most until it is named
# here, and test_what_the_maps_alone_hold_is_laid_there until a map lays it.
ON_THE_MAPS_ALONE = {"fishing_ground", "rotting_log"}


def first_map_alone(test):
    """Stand `alpha_north` in GRID_MAPS alone, with its own GRID_EXITS rows,
    for the rest of `test`."""
    for name, value in (("GRID_MAPS", FIRST_MAP_ALONE), ("GRID_EXITS", FIRST_MAP_ROWS)):
        patcher = mock.patch.object(seed_data, name, value)
        patcher.start()
        test.addCleanup(patcher.stop)


class SeedingBase(EvenniaTest):
    """room1 stands in for Limbo; char1 is the forager in test 3."""

    character_typeclass = "typeclasses.characters.Character"

    def seed(self):
        return seed_world(limbo=self.room1)


class TestIdempotency(SeedingBase):
    def setUp(self):
        super().setUp()
        first_map_alone(self)

    def test_second_run_creates_nothing(self):
        first = self.seed()
        self.assertEqual(first, {
            "rooms": {"created": len(seed_data.ROOMS), "skipped": 0},
            "exits": {"created": len(seed_data.EXITS), "skipped": 0},
            "nodes": {"created": len(seed_data.NODES), "skipped": 0},
            "scrolls": {"created": len(seed_data.SCROLLS), "skipped": 0},
            # No map is spawned here: the grid pass counts and passes it.
            "maps": {"joined": 0, "unspawned": 1, "cleared": 0, "stranded": 0},
            "gone": {"nodes": 0, "creatures": 0, "removed": 0},
        })
        total = (len(seed_data.ROOMS) + len(seed_data.EXITS)
                 + len(seed_data.NODES) + len(seed_data.SCROLLS))
        self.assertEqual(len(seeded_objects()), total)

        second = self.seed()
        self.assertEqual(second, {
            "rooms": {"created": 0, "skipped": len(seed_data.ROOMS)},
            "exits": {"created": 0, "skipped": len(seed_data.EXITS)},
            "nodes": {"created": 0, "skipped": len(seed_data.NODES)},
            "scrolls": {"created": 0, "skipped": len(seed_data.SCROLLS)},
            # No map is spawned here: the grid pass counts and passes it.
            "maps": {"joined": 0, "unspawned": 1, "cleared": 0, "stranded": 0},
            "gone": {"nodes": 0, "creatures": 0, "removed": 0},
        })
        # The database agrees with the summary.
        self.assertEqual(len(seeded_objects()), total)

    def test_reseed_skips_existing_and_rebuilds_only_the_missing(self):
        self.seed()
        temple = find_seeded("alpha.room.temple")
        temple.db.desc = "edited in game"
        find_seeded("alpha.node.woods.tree").delete()

        summary = self.seed()

        self.assertEqual(summary["nodes"], {"created": 1, "skipped": len(seed_data.NODES) - 1})
        self.assertEqual(summary["rooms"]["created"], 0)
        # Skip, not sync: the builder's edit wins over the seed's desc.
        self.assertEqual(find_seeded("alpha.room.temple").db.desc, "edited in game")
        tree = find_seeded("alpha.node.woods.tree")
        self.assertEqual(tree.location, find_seeded("alpha.room.woods"))


class TestPlacementRule(SeedingBase):
    def test_every_resource_node_is_seeded_and_in_the_alpha_area(self):
        self.seed()
        nodes = [o for o in ObjectDB.objects.all() if o.is_typeclass(NODE_TYPECLASS, exact=False)]
        self.assertEqual(len(nodes), len(seed_data.NODES))  # vacuity guard
        for node in nodes:
            with self.subTest(node=node.key):
                seed_id = node.tags.get(category=SEED_CATEGORY)
                self.assertTrue(seed_id)
                # Spawned from its shipped prototype, and tagged as such.
                prototype = next(n["prototype"] for n in seed_data.NODES if n["seed_id"] == seed_id)
                self.assertTrue(node.tags.has(prototype, category="from_prototype"))
                self.assertTrue(node.location.tags.has(AREA_TAG[0], category=AREA_TAG[1]))

    def test_all_node_prototypes_are_placed_once_per_room_at_most(self):
        shipped = {
            p["prototype_key"] for p in search_prototype(no_db=True)
            if issubclass(class_from_module(p["typeclass"]), ResourceNode)
        }
        placed = [n["prototype"] for n in seed_data.NODES]
        self.assertEqual(set(placed), shipped - ON_THE_MAPS_ALONE)
        self.assertLessEqual(ON_THE_MAPS_ALONE, shipped)
        pairs = [(n["room"], n["prototype"]) for n in seed_data.NODES]
        self.assertEqual(len(pairs), len(set(pairs)))

    def test_what_the_maps_alone_hold_is_laid_there(self):
        """Each ON_THE_MAPS_ALONE entry has a row in RESOURCES and a node on a map."""
        stated = {prototype for rows in RESOURCES.values() for prototype, _ in rows}
        laid = {n["prototype"] for n in MAP_ROWS}
        self.assertEqual(ON_THE_MAPS_ALONE - stated, set())
        self.assertEqual(ON_THE_MAPS_ALONE - laid, set())

    def test_each_node_answers_to_its_own_key_as_forage_searches(self):
        self.seed()
        for spec in seed_data.ROOMS:
            room = find_seeded(spec["seed_id"])
            self.char1.location = room
            # The same candidates CmdForage builds (commands/foraging_commands.py).
            nodes = [o for o in room.contents if o.is_typeclass(NODE_TYPECLASS, exact=False)]
            for node in nodes:
                with self.subTest(room=room.key, node=node.key):
                    self.assertEqual(self.char1.search(node.key, candidates=nodes), node)


class TestSpawnRooms(SeedingBase):
    def test_spawn_rooms_are_found_by_the_scripts_query_with_their_config(self):
        self.seed()
        expected = {
            r["seed_id"]: r["spawn_creatures"] for r in seed_data.ROOMS if r["spawn_creatures"]
        }
        self.assertTrue(expected)  # vacuity guard
        # CreatureSpawnScript.at_repeat's own query (typeclasses/scripts.py).
        found = list(search_tag(SPAWN_TAG[0], category=SPAWN_TAG[1]))
        self.assertEqual(
            {r.tags.get(category=SEED_CATEGORY) for r in found}, set(expected)
        )
        for room in found:
            seed_id = room.tags.get(category=SEED_CATEGORY)
            with self.subTest(room=seed_id):
                self.assertEqual(dict(room.db.spawn_creatures), expected[seed_id])
                for creature in room.db.spawn_creatures:
                    proto = search_prototype(key=creature, no_db=True)
                    self.assertEqual(len(proto), 1)


class TestNoTreasury(SeedingBase):
    def test_no_treasury_exists_after_seeding(self):
        self.seed()
        self.assertTrue(seeded_objects())  # vacuity guard: seeding ran
        treasuries = ObjectDB.objects.filter(db_typeclass_path__startswith="typeclasses.treasury")
        self.assertEqual(treasuries.count(), 0)


class TestSeedData(SeedingBase):
    def test_seed_ids_are_unique(self):
        ids = [
            x["seed_id"]
            for x in (
                seed_data.ROOMS + seed_data.EXITS + seed_data.GRID_EXITS
                + seed_data.NODES + seed_data.GRID_NODES + MAP_ROWS + seed_data.SCROLLS
            )
        ]
        self.assertEqual(len(ids), len(set(ids)))

    def test_a_generated_map_states_its_rows_on_its_own_map(self):
        rows = getattr(knagoz_4115, "GRID_NODES", ())
        self.assertEqual(len(rows), 137)
        for spec in rows:
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(spec["room"][2], "knagoz_4115")
                self.assertTrue(spec["seed_id"].startswith("alpha.node.knagoz_4115."))

    def test_the_grid_exits_join_a_room_to_the_maps_join(self):
        join = (*alpha_north.JOIN, alpha_north.XYMAP_DATA["zcoord"])
        room_ids = {room["seed_id"] for room in seed_data.ROOMS}
        one_ended = [spec for spec in seed_data.GRID_EXITS
                     if not all(isinstance(end, tuple) for end in (spec["from"], spec["to"]))]
        self.assertEqual(len(one_ended), 2)
        for spec in one_ended:
            with self.subTest(exit=spec["seed_id"]):
                ends = (spec["from"], spec["to"])
                coordinates = [end for end in ends if isinstance(end, tuple)]
                seed_ids = [end for end in ends if not isinstance(end, tuple)]
                self.assertEqual(coordinates, [join])
                self.assertEqual(len(seed_ids), 1)
                self.assertIn(seed_ids[0], room_ids)

    def test_the_two_ended_rows_join_the_heath_to_the_cell(self):
        # The cell's end is held against the generator in tests/test_atlas_maps.py.
        heath = (*alpha_north.CELL_JOIN, alpha_north.XYMAP_DATA["zcoord"])
        two_ended = [(spec["from"], spec["to"]) for spec in seed_data.GRID_EXITS
                     if all(isinstance(end, tuple) for end in (spec["from"], spec["to"]))]
        self.assertEqual(two_ended, [(heath, CELL_ROOM), (CELL_ROOM, heath)])

    def test_every_grid_exit_has_its_way_back(self):
        back = {"north": "south", "south": "north", "east": "west", "west": "east"}
        rows = {(spec["key"], spec["from"], spec["to"]) for spec in seed_data.GRID_EXITS}
        for key, start, end in sorted(rows, key=repr):
            with self.subTest(exit=(key, start)):
                self.assertIn((back[key], end, start), rows)

    def test_each_grid_map_is_named_by_its_modules_zcoord(self):
        self.assertEqual(
            seed_data.GRID_MAPS[alpha_north.XYMAP_DATA["zcoord"]], alpha_north.__name__
        )
        for zcoord, module in seed_data.GRID_MAPS.items():
            with self.subTest(map=zcoord):
                self.assertEqual(variable_from_module(module, "XYMAP_DATA")["zcoord"], zcoord)

    def test_a_grid_nodes_seed_id_carries_its_coordinate(self):
        self.assertTrue(seed_data.GRID_NODES)  # vacuity guard
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                x, y, zcoord = spec["room"]
                self.assertEqual(
                    spec["seed_id"], f"alpha.node.{zcoord}.{x}.{y}.{spec['prototype']}"
                )

    def test_a_grid_node_stands_on_a_room_of_its_map_once_per_prototype(self):
        rooms = {
            (*coord, alpha_north.XYMAP_DATA["zcoord"])
            for coord in alpha_north.XYMAP_DATA["prototypes"]
            if coord != ("*", "*")
        }
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertIn(spec["room"][2], seed_data.GRID_MAPS)
                self.assertIn(spec["room"], rooms)
        pairs = [(n["room"], n["prototype"]) for n in seed_data.GRID_NODES]
        self.assertEqual(len(pairs), len(set(pairs)))

    def test_every_node_prototype_resolves_to_a_resource_node(self):
        for spec in seed_data.NODES + seed_data.GRID_NODES + MAP_ROWS:
            with self.subTest(node=spec["seed_id"]):
                found = search_prototype(key=spec["prototype"], no_db=True)
                self.assertEqual(len(found), 1)
                # A subclass too: the fishing ground is one (FI-T13).
                self.assertTrue(
                    issubclass(class_from_module(found[0]["typeclass"]), ResourceNode))

    def test_rooms_carry_their_data(self):
        self.seed()
        for spec in seed_data.ROOMS:
            with self.subTest(room=spec["seed_id"]):
                room = find_seeded(spec["seed_id"])
                self.assertEqual(room.key, spec["key"])
                self.assertEqual(room.db.desc, spec["desc"])
                self.assertEqual(room.db.is_indoor, spec["is_indoor"])
                self.assertEqual(room.db.thermal_regime, spec["thermal_regime"])
                # Through the one reader (HV2): the haven and the rooms that are not.
                self.assertIs(is_haven(room), spec["is_haven"])
                # Written on the haven alone (HV-T1's STOPP 0): a room that is
                # no haven holds no Attribute, as a hand-built room does and
                # as `@set here/is_haven =` leaves one. (`has` answers [] for
                # a missing key, not False: Evennia Reference.)
                self.assertIs(bool(room.attributes.has("is_haven")), spec["is_haven"])
                # The same for the pallets (NID3).
                self.assertIs(is_bedded(room), spec["is_bedded"])
                self.assertIs(bool(room.attributes.has("is_bedded")), spec["is_bedded"])
                # Written where the seed gives a wait alone (DR-T3's STOPP 0):
                # a room without one is filled as before (DRD8 (3)).
                self.assertIs(bool(room.attributes.has("spawn_wait")),
                              bool(spec["spawn_wait"]))
                self.assertEqual(room.attributes.get("spawn_wait"), spec["spawn_wait"])
                # Written where the seed gives a start alone (PJD5 (2)): a
                # room without one begins open (world/distance.py).
                self.assertIs(bool(room.attributes.has("start_distance")),
                              bool(spec["start_distance"]))
                self.assertEqual(room.attributes.get("start_distance"),
                                 spec["start_distance"])
        # What is_indoor is for: the temple is temperate whatever the season.
        self.assertEqual(thermal_regime(find_seeded("alpha.room.temple")), "temperate")

    def test_a_room_given_a_wait_in_the_seed_carries_it(self):
        # The den is the one shipped room with a wait (DR-T19); a copy of the
        # rooms with one on the meadow too keeps the seeder's branch honest.
        rooms = [dict(spec) for spec in seed_data.ROOMS]
        meadow = next(r for r in rooms if r["seed_id"] == "alpha.room.meadow")
        meadow["spawn_wait"] = 600
        with mock.patch.object(seed_data, "ROOMS", rooms):
            self.seed()
        self.assertEqual(find_seeded("alpha.room.meadow").db.spawn_wait, 600)
        self.assertFalse(find_seeded("alpha.room.brook").attributes.has("spawn_wait"))

    def test_a_reseed_leaves_the_haven_flags_as_staff_left_them(self):
        # Skip, never sync (HV3): staff who take the flag off the temple and
        # put it on the meadow are not undone by the next seed_world().
        self.seed()
        temple = find_seeded("alpha.room.temple")
        meadow = find_seeded("alpha.room.meadow")
        temple.attributes.remove("is_haven")
        meadow.db.is_haven = True

        self.seed()

        self.assertIs(is_haven(find_seeded("alpha.room.temple")), False)
        self.assertIs(is_haven(find_seeded("alpha.room.meadow")), True)

    def test_the_temple_alone_is_bedded(self):
        self.seed()
        bedded = [s["seed_id"] for s in seed_data.ROOMS
                  if is_bedded(find_seeded(s["seed_id"]))]
        self.assertEqual(bedded, ["alpha.room.temple"])

    def test_a_temple_that_stands_gets_neither_the_pallets_nor_their_words(self):
        # Skip, never sync: a database made before NI-T2 gets both by hand.
        self.seed()
        temple = find_seeded("alpha.room.temple")
        self.assertIs(is_bedded(temple), True)
        temple.attributes.remove("is_bedded")
        temple.db.desc = "The temple as it stood."

        self.seed()

        self.assertIs(is_bedded(temple), False)
        self.assertEqual(temple.db.desc, "The temple as it stood.")

    def test_exits_join_the_rooms_they_name(self):
        self.seed()
        for spec in seed_data.EXITS:
            with self.subTest(exit=spec["seed_id"]):
                ex = find_seeded(spec["seed_id"])
                source = (self.room1 if spec["from"] == seed_data.LIMBO
                          else find_seeded(spec["from"]))
                self.assertEqual(ex.location, source)
                self.assertEqual(ex.destination, find_seeded(spec["to"]))
        limbo_exits = [e for e in seed_data.EXITS if e["from"] == seed_data.LIMBO]
        self.assertEqual(len(limbo_exits), 1)

    def test_every_room_is_reachable_and_every_passage_leads_back(self):
        # Walks the built exits, not the data, so a mistyped "to" shows up as
        # what it is in game: a one-way trap or a room nobody can reach.
        self.seed()
        rooms = {find_seeded(r["seed_id"]) for r in seed_data.ROOMS}
        reached, frontier = set(), [self.room1]
        while frontier:
            here = frontier.pop()
            for ex in here.exits:
                there = ex.destination
                if there in rooms and there not in reached:
                    reached.add(there)
                    frontier.append(there)
        self.assertEqual(reached, rooms)
        for room in rooms:
            for ex in room.exits:
                with self.subTest(exit=f"{room.key} -> {ex.key}"):
                    self.assertIn(room, [back.destination for back in ex.destination.exits])

    @override_settings(DEFAULT_HOME="#999999")
    def test_missing_limbo_stops_before_anything_is_built(self):
        with self.assertRaises(RuntimeError):
            seed_world()
        self.assertEqual(seeded_objects(), [])


# Dangerous Rooms DR-T19 (DR12, DRD8): the trail, the hollow and the den,
# written here by hand, so that a mutant of the seed meets a figure it did
# not write (lesson 74).
DEN_RANGE = "alpha.range.den"
NEW_ROOMS = {
    "alpha.room.trail": "Game Trail",
    "alpha.room.hollow": "The Hollow",
    "alpha.room.den": "The Den",
}
# (seed_id, key, aliases, from, to): three passages, one exit each way.
NEW_EXITS = (
    ("alpha.exit.woods.west", "west", ["w"], "alpha.room.woods", "alpha.room.trail"),
    ("alpha.exit.trail.east", "east", ["e"], "alpha.room.trail", "alpha.room.woods"),
    ("alpha.exit.trail.west", "west", ["w"], "alpha.room.trail", "alpha.room.hollow"),
    ("alpha.exit.hollow.east", "east", ["e"], "alpha.room.hollow", "alpha.room.trail"),
    ("alpha.exit.hollow.north", "north", ["n"], "alpha.room.hollow", "alpha.room.den"),
    ("alpha.exit.den.south", "south", ["s"], "alpha.room.den", "alpha.room.hollow"),
)
# The six rooms that stood before DR, with their texts as they stood
# (`d9af451`). One sentence is added to Edge of the Woods (DRD8 (5)); a
# database that exists gets it by the Alpha Runbook's line (DRD12). The
# temple's stands here with its pallets, a sentence of NI-T2's.
OLDER_DESCS = {
    "alpha.room.temple": (
        "Weathered stone pillars hold up a roof of old timber, and the air "
        "inside is still and dry. An altar of grey stone stands at the far "
        "end, worn smooth by many hands. Pallets of straw lie along one wall, "
        "each with the hollow of some earlier sleeper in it. Daylight falls "
        "through the open doorway onto the flagstones."
    ),
    "alpha.room.clearing": (
        "A wide clearing opens before the temple steps. Paths of trodden "
        "earth lead north into tall grass, east towards the sound of "
        "running water and west under the trees. A berry bush grows at the "
        "edge, and fallen branches lie where the wind has left them."
    ),
    "alpha.room.meadow": (
        "Tall grass and wildflowers sway across an open meadow. Fibrous "
        "plants grow thick among the grass, and a gourd vine trails over "
        "the ground. Small tracks wind between the tussocks."
    ),
    "alpha.room.brook": (
        "A clear brook runs over pebbles here, fed by a spring that wells "
        "up between mossy stones. Its bank is a slope of grey clay, slick "
        "where the water has worked at it."
    ),
    "alpha.room.woods": (
        "Old trees stand close together, their branches meeting overhead. "
        "The ground is soft with fallen leaves. To the north it rises "
        "towards bare rock; to the east the clearing shows between the "
        "trunks."
    ),
    "alpha.room.ridge": (
        "The trees give way to a bare ridge of broken rock. Stone juts from "
        "the hillside in rough outcrops, and dark nodules of flint lie "
        "scattered among the scree."
    ),
}
WOODS_WEST = "To the west a narrow game trail slips away into deeper shade."


def range_keys(room):
    """The keys of `room`'s tags in the category a creature reads its range in."""
    return room.tags.get(category=creature_turn.RANGE_CATEGORY, return_list=True) or []


class TestTheDangerousRooms(SeedingBase):
    """Three rooms west of Edge of the Woods, their range and the den's wolf."""

    def test_the_den_is_seeded(self):
        # The task's red: no seed has a den before DR-T19.
        self.seed()
        den = find_seeded("alpha.room.den")
        self.assertIsNotNone(den)
        self.assertEqual(den.key, "The Den")

    def test_the_three_rooms_are_outdoors_and_none_is_a_haven(self):
        self.seed()
        for seed_id, key in NEW_ROOMS.items():
            with self.subTest(room=seed_id):
                room = find_seeded(seed_id)
                self.assertEqual(room.key, key)
                self.assertIs(room.db.is_indoor, False)
                self.assertIsNone(room.db.thermal_regime)
                self.assertIs(is_haven(room), False)
                self.assertTrue(room.tags.has(AREA_TAG[0], category=AREA_TAG[1]))

    def test_no_node_stands_in_the_three(self):
        self.seed()
        for seed_id in NEW_ROOMS:
            with self.subTest(room=seed_id):
                nodes = [o for o in find_seeded(seed_id).contents
                         if o.is_typeclass(NODE_TYPECLASS, exact=False)]
                self.assertEqual(nodes, [])

    def test_the_six_exits_join_them_both_ways(self):
        self.seed()
        for seed_id, key, aliases, source, destination in NEW_EXITS:
            with self.subTest(exit=seed_id):
                ex = find_seeded(seed_id)
                self.assertEqual(ex.key, key)
                self.assertEqual(sorted(ex.aliases.all()), aliases)
                self.assertEqual(ex.location, find_seeded(source))
                self.assertEqual(ex.destination, find_seeded(destination))
        # The den is a dead end: its one way out is the way in.
        self.assertEqual([ex.key for ex in find_seeded("alpha.room.den").exits], ["south"])

    def test_the_area_has_nine_rooms_and_seventeen_exits(self):
        summary = self.seed()
        self.assertEqual(summary["rooms"], {"created": 9, "skipped": 0})
        self.assertEqual(summary["exits"], {"created": 17, "skipped": 0})
        self.assertEqual(len(list(search_tag(AREA_TAG[0], category=AREA_TAG[1]))), 9)

    def test_a_second_seed_makes_none_of_them_again(self):
        self.seed()
        summary = self.seed()
        self.assertEqual(summary["rooms"], {"created": 0, "skipped": 9})
        self.assertEqual(summary["exits"], {"created": 0, "skipped": 17})
        for seed_id in list(NEW_ROOMS) + [row[0] for row in NEW_EXITS]:
            with self.subTest(seed_id=seed_id):
                self.assertEqual(len(list(search_tag(seed_id, category=SEED_CATEGORY))), 1)

    def test_the_range_is_on_the_three_and_on_none_of_the_six(self):
        self.seed()
        for seed_id in NEW_ROOMS:
            with self.subTest(room=seed_id):
                self.assertEqual(range_keys(find_seeded(seed_id)), [DEN_RANGE])
        for seed_id in OLDER_DESCS:
            with self.subTest(room=seed_id):
                self.assertEqual(range_keys(find_seeded(seed_id)), [])

    def test_no_haven_carries_a_range(self):
        # DR7 (2): a haven is never in one -- `_inside` says so too, but the
        # seed must not ask it to.
        self.seed()
        havens = [r for r in (find_seeded(s["seed_id"]) for s in seed_data.ROOMS)
                  if is_haven(r)]
        self.assertTrue(havens)  # vacuity guard: the temple
        for room in havens:
            with self.subTest(room=room.key):
                self.assertEqual(range_keys(room), [])

    def test_the_seeder_writes_the_category_creatures_read(self):
        # Two copies of one string, so that the seeder imports nothing of the
        # creatures (DR-T19's STOPP 0), as SPAWN_TAG is the script's query.
        self.assertEqual(getattr(seeding, "RANGE_CATEGORY", None),
                         creature_turn.RANGE_CATEGORY)

    def test_the_den_holds_one_wolf_and_waits_six_hours(self):
        self.seed()
        den = find_seeded("alpha.room.den")
        self.assertEqual(dict(den.db.spawn_creatures), {"wolf": 1})
        self.assertTrue(den.tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))
        # 21 600 real seconds, one game day at TIME_FACTOR 4 (DRD8 (4)).
        self.assertEqual(den.attributes.get("spawn_wait"), 21600)

    def test_no_other_room_has_a_wait(self):
        self.seed()
        for spec in seed_data.ROOMS:
            if spec["seed_id"] == "alpha.room.den":
                continue
            with self.subTest(room=spec["seed_id"]):
                self.assertFalse(find_seeded(spec["seed_id"]).attributes.has("spawn_wait"))

    def test_the_wolf_is_the_dens_alone(self):
        self.seed()
        for spec in seed_data.ROOMS:
            if spec["seed_id"] == "alpha.room.den":
                continue
            with self.subTest(room=spec["seed_id"]):
                creatures = find_seeded(spec["seed_id"]).db.spawn_creatures or {}
                self.assertNotIn("wolf", creatures)
        for seed_id in ("alpha.room.trail", "alpha.room.hollow"):
            with self.subTest(room=seed_id):
                room = find_seeded(seed_id)
                self.assertFalse(room.attributes.has("spawn_creatures"))
                self.assertFalse(room.tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))

    def test_a_wolf_spawned_at_the_den_ranges_the_three_and_no_further(self):
        # The seed and DR-T18's reader together: the spawn script's own
        # placement makes the den the wolf's home, and the home its range.
        self.seed()
        den = find_seeded("alpha.room.den")
        with mock.patch("world.client_state.push_room_soon"), \
                mock.patch("world.creature_turn.look_about_soon"):
            CreatureSpawnScript._spawn_one("wolf", den)
        wolf = next(o for o in den.contents if o.tags.has("wolf", category="creature"))
        self.assertEqual(wolf.home, den)
        self.assertEqual(creature_turn.range_of(wolf), {DEN_RANGE})
        for seed_id in NEW_ROOMS:
            with self.subTest(room=seed_id):
                self.assertTrue(creature_turn._inside(wolf, find_seeded(seed_id)))
        for seed_id in OLDER_DESCS:
            with self.subTest(room=seed_id):
                self.assertFalse(creature_turn._inside(wolf, find_seeded(seed_id)))

    def test_the_older_rooms_texts_are_unchanged_but_the_woods(self):
        self.seed()
        for seed_id, desc in OLDER_DESCS.items():
            if seed_id == "alpha.room.woods":
                continue
            with self.subTest(room=seed_id):
                self.assertEqual(find_seeded(seed_id).db.desc, desc)
        self.assertEqual(find_seeded("alpha.room.woods").db.desc,
                         OLDER_DESCS["alpha.room.woods"] + " " + WOODS_WEST)


def scrolls_tagged(seed_id):
    return list(search_tag(seed_id, category=SEED_CATEGORY))


def scroll_count():
    return ObjectDB.objects.filter(db_typeclass_path=SCROLL_TYPECLASS).count()


class TestScrollSeed(EvenniaCommandTest):
    """
    Launch Minimum L3.3: one stamped scroll per SCROLLS row, placed once.

    EvenniaCommandTest (EvenniaTest plus `.call()`), so the learn test runs the
    real `learn` and its delete, not a stand-in for it.
    """

    character_typeclass = "typeclasses.characters.Character"

    def seed(self):
        return seed_world(limbo=self.room1)

    def test_first_run_places_twenty_two_stamped_scrolls_in_the_temple(self):
        summary = self.seed()
        self.assertEqual(summary["scrolls"], {"created": 22, "skipped": 0})
        self.assertEqual(scroll_count(), 22)
        temple = find_seeded("alpha.room.temple")
        for spec in seed_data.SCROLLS:
            with self.subTest(seed_id=spec["seed_id"]):
                scroll = find_seeded(spec["seed_id"])
                self.assertEqual(scroll.typeclass_path, SCROLL_TYPECLASS)
                # Stamped: both halves Scroll.stamp writes.
                self.assertEqual(scroll.db.recipe, spec["recipe"])
                self.assertEqual(scroll.key, f"scroll of {spec['recipe']}")
                self.assertEqual(scroll.location, temple)

    def test_a_learned_scroll_is_not_put_back_by_seed_world(self):
        self.seed()
        find_seeded("alpha.scroll.tent").move_to(self.char1, quiet=True)
        self.call(CmdLearn(), "scroll of tent", caller=self.char1)
        # Receipt that learn ran and consumed it -- the seed tag went with it.
        self.assertTrue(self.char1.knows_recipe("tent"))
        self.assertIsNone(find_seeded("alpha.scroll.tent"))

        summary = self.seed()

        self.assertEqual(summary["scrolls"], {"created": 0, "skipped": 22})
        self.assertIsNone(find_seeded("alpha.scroll.tent"))
        self.assertEqual(scroll_count(), 21)

    def test_a_scroll_missing_from_the_ledger_is_still_skipped_while_it_exists(self):
        self.seed()
        ServerConfig.objects.conf(SCROLL_LEDGER_KEY, delete=True)

        summary = self.seed()

        self.assertEqual(summary["scrolls"], {"created": 0, "skipped": 22})
        self.assertEqual(scroll_count(), 22)

    def test_a_database_seeded_before_gear_gets_exactly_the_four_armour_scrolls(self):
        # Gear GR-T12: Adam's databases were seeded with the fifteen rows
        # that came before GR24's four. The next seed_world() places the four
        # and nothing else -- the ledger holds the fifteen, even the ones
        # learned since -- and the one after that places none. The list is
        # held at the nineteen GR24 knew; HL-T6's row has a test of its own.
        with mock.patch.object(seed_data, "SCROLLS", seed_data.SCROLLS[:15]):
            before = self.seed()
        self.assertEqual(before["scrolls"], {"created": 15, "skipped": 0})
        find_seeded("alpha.scroll.tent").move_to(self.char1, quiet=True)
        self.call(CmdLearn(), "scroll of tent", caller=self.char1)
        self.assertIsNone(find_seeded("alpha.scroll.tent"))   # receipt: learned

        with mock.patch.object(seed_data, "SCROLLS", seed_data.SCROLLS[:19]):
            second = self.seed()
            third = self.seed()

        self.assertEqual(second["scrolls"], {"created": 4, "skipped": 15})
        self.assertEqual(third["scrolls"], {"created": 0, "skipped": 19})
        self.assertEqual(scroll_count(), 18)
        temple = find_seeded("alpha.room.temple")
        for recipe in ("soft leather trews", "bone helm",
                       "hard leather vambraces", "hard leather hauberk"):
            with self.subTest(recipe=recipe):
                scroll = find_seeded(f"alpha.scroll.{recipe.replace(' ', '_')}")
                self.assertEqual(scroll.db.recipe, recipe)
                self.assertEqual(scroll.location, temple)
        self.assertIsNone(find_seeded("alpha.scroll.tent"))

    def test_a_database_seeded_before_healing_gets_exactly_the_healers_kit_scroll(self):
        # Healing HL-T6: every database was seeded with the nineteen rows
        # before the healer's kit's. The next seed_world() places that one
        # and nothing else, and the one after that places none. The list is
        # held at the twenty HL-T6 knew; the vessels' rows have their own.
        with mock.patch.object(seed_data, "SCROLLS", seed_data.SCROLLS[:19]):
            before = self.seed()
        self.assertEqual(before["scrolls"], {"created": 19, "skipped": 0})
        self.assertIsNone(find_seeded("alpha.scroll.healers_kit"))

        with mock.patch.object(seed_data, "SCROLLS", seed_data.SCROLLS[:20]):
            second = self.seed()
            third = self.seed()

        self.assertEqual(second["scrolls"], {"created": 1, "skipped": 19})
        self.assertEqual(third["scrolls"], {"created": 0, "skipped": 20})
        scroll = find_seeded("alpha.scroll.healers_kit")
        self.assertEqual(scroll.db.recipe, "healer's kit")
        self.assertEqual(scroll.key, "scroll of healer's kit")
        self.assertEqual(scroll.location, find_seeded("alpha.room.temple"))
        self.assertEqual(scroll_count(), 20)

    def test_a_database_seeded_before_the_vessels_gets_exactly_theirs(self):
        # Water Vessels VS-T2 and VS-T3: the box and Adam's databases were
        # seeded with the twenty rows before the leather waterskin's and the
        # leather bucket's. The next seed_world() places those two and
        # nothing else, a scroll learned since included, and the one after
        # that places none.
        with mock.patch.object(seed_data, "SCROLLS", seed_data.SCROLLS[:20]):
            before = self.seed()
        self.assertEqual(before["scrolls"], {"created": 20, "skipped": 0})
        find_seeded("alpha.scroll.tent").move_to(self.char1, quiet=True)
        self.call(CmdLearn(), "scroll of tent", caller=self.char1)
        self.assertIsNone(find_seeded("alpha.scroll.tent"))   # receipt: learned

        second = self.seed()
        third = self.seed()

        self.assertEqual(second["scrolls"], {"created": 2, "skipped": 20})
        self.assertEqual(third["scrolls"], {"created": 0, "skipped": 22})
        for recipe in ("leather waterskin", "leather bucket"):
            with self.subTest(recipe=recipe):
                scroll = find_seeded(f"alpha.scroll.{recipe.replace(' ', '_')}")
                self.assertEqual(scroll.db.recipe, recipe)
                self.assertEqual(scroll.location, find_seeded("alpha.room.temple"))
        self.assertEqual(scroll_count(), 21)

    def test_reseed_scroll_adds_exactly_one(self):
        self.seed()
        find_seeded("alpha.scroll.tent").delete()

        first = reseed_scroll("tent")
        second = reseed_scroll("tent")

        self.assertIsNotNone(first)
        self.assertEqual(first.db.recipe, "tent")
        self.assertEqual(first.key, "scroll of tent")
        self.assertEqual(first.location, find_seeded("alpha.room.temple"))
        self.assertIsNone(second)
        self.assertEqual(len(scrolls_tagged("alpha.scroll.tent")), 1)
        self.assertEqual(scroll_count(), 22)

    def test_reseed_scroll_spawns_nothing_while_the_seeded_scroll_is_carried(self):
        self.seed()
        find_seeded("alpha.scroll.tent").move_to(self.char1, quiet=True)

        self.assertIsNone(reseed_scroll("tent"))
        self.assertEqual(len(scrolls_tagged("alpha.scroll.tent")), 1)

    def test_reseed_scroll_refuses_a_recipe_without_a_row(self):
        self.seed()
        # cloth is knowledge-gated but has two profession grantors, so no row.
        with self.assertRaises(ValueError):
            reseed_scroll("cloth")
        self.assertEqual(scroll_count(), 22)


class _GridSeedBase(SeedingBase):
    """The maps in MAPS spawned before each test; none if MAPS is empty.
    With ALONE, `alpha_north` and its rows stand in the tables alone."""

    MAPS = (MAP_MODULE,)
    ALONE = True

    def setUp(self):
        super().setUp()
        if self.ALONE:
            first_map_alone(self)
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        patcher = mock.patch.object(xymap, "_CACHE_DIR", cache.name)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.grid = spawn_grid(*self.MAPS) if self.MAPS else None

    def tearDown(self):
        # Before EvenniaTest's own, as in tests/test_grid_walk.py: a deleted
        # room tells what stands in it, which needs the account still there.
        if self.grid is not None:
            self.grid.delete()
        super().tearDown()

    def stile(self):
        return GridRoom.objects.get_xyz(xyz=(*alpha_north.JOIN, "alpha_north"))


class TestTheGridPassJoinsTheMap(_GridSeedBase):
    def test_the_meadow_leads_north_into_the_stile_and_back(self):
        self.seed()
        meadow, stile = find_seeded("alpha.room.meadow"), self.stile()
        north = find_seeded("alpha.exit.meadow.north")
        south = find_seeded("alpha.exit.stile.south")

        self.assertEqual((north.key, north.location, north.destination), ("north", meadow, stile))
        self.assertEqual((south.key, south.location, south.destination), ("south", stile, meadow))
        self.assertEqual(sorted(e.key for e in meadow.exits), ["north", "south"])
        self.assertEqual([e.key for e in stile.exits].count("south"), 1)

    def test_the_summary_counts_the_two_exits_and_the_joined_map(self):
        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 19, "skipped": 0})
        self.assertEqual(summary["maps"], {"joined": 1, "unspawned": 0, "cleared": 0, "stranded": 0})

    def test_a_second_seed_lays_nothing(self):
        self.seed()
        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 0, "skipped": 19})
        self.assertEqual(summary["maps"], {"joined": 1, "unspawned": 0, "cleared": 0, "stranded": 0})
        for seed_id in ("alpha.exit.meadow.north", "alpha.exit.stile.south"):
            with self.subTest(exit=seed_id):
                self.assertEqual(len(search_tag(seed_id, category=SEED_CATEGORY)), 1)

    def test_both_exits_are_the_projects_exit(self):
        self.seed()
        for seed_id in ("alpha.exit.meadow.north", "alpha.exit.stile.south"):
            with self.subTest(exit=seed_id):
                found = find_seeded(seed_id)
                self.assertEqual(found.typeclass_path, seeding.EXIT_TYPECLASS)
                self.assertIs(type(found), Exit)
                self.assertNotIsInstance(found, GridExit)

    def test_a_second_spawn_leaves_both_exits(self):
        self.seed()
        before = [find_seeded(s).id for s in ("alpha.exit.meadow.north", "alpha.exit.stile.south")]

        self.grid.spawn()

        after = [find_seeded(s) for s in ("alpha.exit.meadow.north", "alpha.exit.stile.south")]
        self.assertEqual([found.id for found in after if found], before)
        self.assertEqual(after[1].location, self.stile())

    def test_a_character_walks_north_and_back(self):
        self.seed()
        meadow = find_seeded("alpha.room.meadow")
        self.char1.move_to(meadow, quiet=True, move_hooks=False)

        with mock.patch.object(client_state, "push_room_soon"), \
                mock.patch.object(creature_turn, "came_in"), \
                mock.patch.object(creature_turn, "look_about_soon"), \
                mock.patch.object(creature_turn, "left"):
            self.char1.execute_cmd("north")
            at_the_stile = self.char1.location
            self.char1.execute_cmd("south")

        self.assertEqual(at_the_stile, self.stile())
        self.assertEqual(self.char1.location, meadow)


def walk(char, *words):
    """Run each word as char1's command; return where char stood after each."""
    stood = []
    with mock.patch.object(client_state, "push_room_soon"), \
            mock.patch.object(creature_turn, "came_in"), \
            mock.patch.object(creature_turn, "look_about_soon"), \
            mock.patch.object(creature_turn, "left"):
        for word in words:
            char.execute_cmd(word)
            stood.append(char.location)
    return stood


class _TheCellBase(_GridSeedBase):
    """The real tables but `GRID_MAPS`; `alpha_north` and the cell's stand-in spawned."""

    MAPS = (MAP_MODULE, CELL_STANDIN)
    ALONE = False
    JOIN = ("alpha.exit.heath.north", "alpha.exit.knagoz_4115.14.9.south")
    # The stand-in's rows in place of the real map's (LS-T6): its 125 rows
    # stand on rooms the stand-in does not have.
    ROWS = CELL_NODES

    def setUp(self):
        patcher = mock.patch.object(knagoz_4115, "GRID_NODES", self.ROWS, create=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        maps = mock.patch.object(seed_data, "GRID_MAPS", CELL_AND_FIRST_MAP)
        maps.start()
        self.addCleanup(maps.stop)
        super().setUp()

    def heath(self):
        return GridRoom.objects.get_xyz(xyz=(*alpha_north.CELL_JOIN, "alpha_north"))

    def cell_room(self):
        return GridRoom.objects.get_xyz(xyz=CELL_ROOM)


class TestTheGridPassJoinsTheCell(_TheCellBase):
    def test_open_heath_leads_north_into_the_cell_and_back(self):
        self.seed()
        heath, room = self.heath(), self.cell_room()
        north, south = (find_seeded(seed_id) for seed_id in self.JOIN)

        self.assertEqual(heath.key, "Open Heath")
        self.assertEqual((north.key, north.location, north.destination), ("north", heath, room))
        self.assertEqual((south.key, south.location, south.destination), ("south", room, heath))
        self.assertEqual(sorted(e.key for e in heath.exits), ["east", "north", "west"])
        self.assertEqual(sorted(e.key for e in room.exits), ["north", "south"])

    def test_the_summary_counts_the_join_and_both_maps(self):
        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 21, "skipped": 0})
        self.assertEqual(summary["maps"], {"joined": 2, "unspawned": 0, "cleared": 0, "stranded": 0})

    def test_a_second_seed_lays_nothing_on_the_cells_side(self):
        self.seed()
        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 0, "skipped": 21})
        for seed_id in self.JOIN:
            with self.subTest(exit=seed_id):
                self.assertEqual(len(search_tag(seed_id, category=SEED_CATEGORY)), 1)

    def test_a_second_spawn_keeps_the_join(self):
        self.seed()
        before = [find_seeded(seed_id).id for seed_id in self.JOIN]

        self.grid.spawn()

        after = [find_seeded(seed_id) for seed_id in self.JOIN]
        self.assertEqual([found.id for found in after if found], before)
        self.assertEqual(after[1].location, self.cell_room())

    def test_a_character_walks_north_into_the_cell_and_back(self):
        # Red before green: before LS-T5 Open Heath has no exit north.
        self.seed()
        self.char1.move_to(self.heath(), quiet=True, move_hooks=False)

        self.assertEqual(walk(self.char1, "north", "south"), [self.cell_room(), self.heath()])


class TestTheGridPassLaysTheCellsNodes(ActivityLogMixin, _TheCellBase):
    """A generated map's own rows (Large Surfaces LS-T6; LSD14): the seed
    reads them from the map's module and lays them as GRID_NODES."""

    def node_room(self, spec):
        return GridRoom.objects.get_xyz(xyz=spec["room"])

    def test_a_generated_room_has_its_rows_nodes(self):
        # Red before green: before LS-T6 a generated room has nothing in it.
        self.seed()
        for spec in CELL_NODES:
            with self.subTest(node=spec["seed_id"]):
                node = find_seeded(spec["seed_id"])
                self.assertIsNotNone(node)
                self.assertEqual(node.location, self.node_room(spec))
                self.assertTrue(node.tags.has(spec["prototype"], category="from_prototype"))

    def test_the_cells_nodes_are_counted_and_a_second_seed_skips_them(self):
        first = self.seed()
        second = self.seed()

        laid = len(seed_data.NODES) + len(seed_data.GRID_NODES) + len(CELL_NODES)
        self.assertEqual(first["nodes"], {"created": laid, "skipped": 0})
        self.assertEqual(second["nodes"], {"created": 0, "skipped": laid})
        for spec in CELL_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(len(search_tag(spec["seed_id"], category=SEED_CATEGORY)), 1)

    def test_drink_at_the_cells_spring(self):
        self.seed()
        self.char1.move_to(self.node_room(CELL_NODES[1]), quiet=True, move_hooks=False)
        thirst = self.char1.traits.thirst
        thirst.current = 10

        with mock.patch("commands.consumption_commands.client_state.push"), \
                mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("drink")

        said = " ".join(str(c.args[0]) for c in msg.call_args_list if c.args)
        self.assertIn("You kneel at the natural spring", said)
        self.assertEqual(thirst.current, 55)

    def test_refill_at_the_cells_spring(self):
        self.seed()
        self.char1.move_to(self.node_room(CELL_NODES[1]), quiet=True, move_hooks=False)
        skin = spawn("waterskin")[0]
        skin.location = self.char1
        skin.charges = 0

        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("refill skin")

        said = " ".join(str(c.args[0]) for c in msg.call_args_list if c.args)
        self.assertIn("You fill the", said)
        self.assertEqual(skin.charges, skin.max_charges)


class TestTheGridPassReportsAStrandedCellNode(_TheCellBase):
    """The stand-in spawned with a third room and its row, then without it."""

    MAPS = (MAP_MODULE, CELL_STANDIN_WIDER)
    ROWS = CELL_NODES + (WIDER_NODE,)

    def test_a_cell_node_whose_room_left_the_map_is_reported(self):
        self.seed()
        self.assertEqual(find_seeded(WIDER_NODE["seed_id"]).location,
                         GridRoom.objects.get_xyz(xyz=WIDER_NODE["room"]))   # receipt: laid
        self.grid.add_maps(dict(CELL_STANDIN))
        self.grid.reload()
        self.grid.spawn()

        with mock.patch.object(seeding.logger, "log_warn") as warn:
            summary = self.seed()

        node = find_seeded(WIDER_NODE["seed_id"])
        self.assertIsNotNone(node)
        self.assertEqual(summary["maps"]["stranded"], 1)
        lines = [c.args[0] for c in warn.call_args_list]
        self.assertEqual(len(lines), 1)
        self.assertIn(WIDER_NODE["seed_id"], lines[0])
        self.assertIn("map 'knagoz_4115'", lines[0])


class TestTheGridPassHoldsTheJoinWithoutTheCell(_TheCellBase):
    MAPS = (MAP_MODULE,)

    def test_the_seed_lays_the_meadows_two_and_holds_the_heaths_north(self):
        with mock.patch.object(seeding.logger, "log_warn") as warn:
            summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 19, "skipped": 0})
        self.assertEqual(summary["maps"], {"joined": 1, "unspawned": 1, "cleared": 0, "stranded": 0})
        self.assertIsNotNone(find_seeded("alpha.exit.meadow.north"))
        self.assertIsNotNone(find_seeded("alpha.exit.stile.south"))
        for seed_id in self.JOIN:
            with self.subTest(exit=seed_id):
                self.assertIsNone(find_seeded(seed_id))
        lines = [c.args[0] for c in warn.call_args_list]
        held = [line for line in lines if "alpha.exit.heath.north" in line]
        self.assertEqual(len(held), 1)
        self.assertIn("map 'knagoz_4115' at its other end has no rooms", held[0])
        self.assertIn("seed_world() again", held[0])
        self.assertTrue(any("map 'knagoz_4115' has no rooms, so its 1 exits" in line
                            for line in lines))

    def test_a_seed_after_the_cells_spawn_lays_the_two(self):
        self.seed()
        # As `evennia xyzgrid add` adds it (launchcmd.py:285-287), then the spawn.
        self.grid.add_maps(dict(CELL_STANDIN))
        self.grid.reload()
        self.grid.spawn()

        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 2, "skipped": 19})
        self.assertEqual(find_seeded("alpha.exit.heath.north").destination, self.cell_room())


class TestTheGridPassFindsTheJoinOnItsOwnMap(_GridSeedBase):
    """The test map is spawned first: it too has a room at (1, 0)."""

    MAPS = (WALK_MAP, MAP_MODULE)

    def test_the_join_is_the_stile_and_not_the_other_maps_room(self):
        self.seed()
        north = find_seeded("alpha.exit.meadow.north")

        self.assertEqual(north.destination, self.stile())
        self.assertEqual(north.destination.key, "The Stile")


class TestTheGridPassWithoutTheMap(_GridSeedBase):
    MAPS = ()

    def test_the_seed_returns_and_counts_one_unspawned_map(self):
        with mock.patch.object(seeding.logger, "log_warn") as warn:
            summary = self.seed()

        self.assertEqual(summary["maps"], {"joined": 0, "unspawned": 1, "cleared": 0, "stranded": 0})
        self.assertEqual(summary["exits"], {"created": 17, "skipped": 0})
        self.assertEqual(summary["nodes"], {"created": 9, "skipped": 0})
        warn.assert_called_once()
        line = warn.call_args.args[0]
        self.assertIn("'alpha_north' has no rooms", line)
        self.assertIn("its 2 exits and 2 nodes are not laid", line)
        self.assertIn("`evennia xyzgrid add world.maps.alpha_north`", line)
        self.assertIn("`evennia xyzgrid spawn`", line)
        self.assertIn("seed_world() again", line)

    def test_the_nine_rooms_are_whole_and_nothing_leads_north(self):
        summary = self.seed()

        self.assertEqual(summary["rooms"], {"created": 9, "skipped": 0})
        for spec in seed_data.ROOMS:
            with self.subTest(room=spec["seed_id"]):
                self.assertIsNotNone(find_seeded(spec["seed_id"]))
        for spec in seed_data.GRID_EXITS:
            with self.subTest(exit=spec["seed_id"]):
                self.assertIsNone(find_seeded(spec["seed_id"]))
        meadow = find_seeded("alpha.room.meadow")
        self.assertEqual([e.key for e in meadow.exits], ["south"])

    def test_a_seed_after_the_spawn_lays_the_two_exits(self):
        self.seed()
        self.grid = spawn_grid(MAP_MODULE)

        summary = self.seed()

        self.assertEqual(summary["exits"], {"created": 2, "skipped": 17})
        self.assertEqual(summary["maps"], {"joined": 1, "unspawned": 0, "cleared": 0, "stranded": 0})
        self.assertEqual(find_seeded("alpha.exit.meadow.north").destination, self.stile())

    def test_no_grid_node_is_laid_and_a_seed_after_the_spawn_lays_them(self):
        self.seed()
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertIsNone(find_seeded(spec["seed_id"]))
        self.grid = spawn_grid(MAP_MODULE)

        summary = self.seed()

        self.assertEqual(summary["nodes"], {"created": 2, "skipped": 9})
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(
                    find_seeded(spec["seed_id"]).location,
                    GridRoom.objects.get_xyz(xyz=spec["room"]),
                )


class TestTheGridPassWithoutItsJoin(_GridSeedBase):
    def test_a_spawned_map_without_the_join_raises_before_laying_anything(self):
        self.stile().delete()

        with self.assertRaises(RuntimeError) as raised:
            self.seed()

        self.assertIn("(1, 0, 'alpha_north')", str(raised.exception))
        for spec in seed_data.GRID_EXITS + seed_data.GRID_NODES:
            with self.subTest(seeded=spec["seed_id"]):
                self.assertIsNone(find_seeded(spec["seed_id"]))


class TestTheGridPassLaysTheNodes(ActivityLogMixin, _GridSeedBase):
    """`alpha_north` spawned: the Birch Stand's tree and the Cairn's outcrop."""

    def room_of(self, spec):
        return GridRoom.objects.get_xyz(xyz=spec["room"])

    def test_each_node_stands_in_its_room_once(self):
        summary = self.seed()

        self.assertEqual(summary["nodes"], {"created": 11, "skipped": 0})
        self.assertEqual(
            {spec["room"]: spec["prototype"] for spec in seed_data.GRID_NODES},
            {(2, 2, "alpha_north"): "tree", (0, 3, "alpha_north"): "stone_outcrop"},
        )
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(len(search_tag(spec["seed_id"], category=SEED_CATEGORY)), 1)
                node = find_seeded(spec["seed_id"])
                self.assertEqual(node.location, self.room_of(spec))
                self.assertTrue(node.tags.has(spec["prototype"], category="from_prototype"))
        self.assertEqual(self.room_of(seed_data.GRID_NODES[0]).key, "Birch Stand")
        self.assertEqual(self.room_of(seed_data.GRID_NODES[1]).key, "Cairn")

    def test_the_birch_is_the_tree_with_its_own_desc(self):
        self.seed()
        birch = find_seeded("alpha.node.alpha_north.2.2.tree")
        woods = find_seeded("alpha.node.woods.tree")

        self.assertTrue(birch.db.desc.startswith("A tall birch"))
        self.assertTrue(woods.db.desc.startswith("A tall ash"))
        for name in ("key", "resource_type", "yield_prototype", "required_tool", "max_yield"):
            with self.subTest(field=name):
                self.assertEqual(getattr(birch, name), getattr(woods, name))

    def test_the_outcrop_keeps_its_prototypes_desc(self):
        self.seed()
        cairn = find_seeded("alpha.node.alpha_north.0.3.stone_outcrop")
        ridge = find_seeded("alpha.node.ridge.stone_outcrop")

        self.assertEqual(cairn.db.desc, ridge.db.desc)

    def test_a_grid_node_is_homed_where_every_seeded_node_is(self):
        self.seed()
        homes = {find_seeded(spec["seed_id"]).home for spec in seed_data.NODES}
        self.assertEqual(len(homes), 1)
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                node = find_seeded(spec["seed_id"])
                self.assertEqual({node.home}, homes)
                self.assertNotEqual(node.home, node.location)

    def test_a_second_seed_lays_none(self):
        self.seed()
        summary = self.seed()

        self.assertEqual(summary["nodes"], {"created": 0, "skipped": 11})
        for spec in seed_data.GRID_NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(len(search_tag(spec["seed_id"], category=SEED_CATEGORY)), 1)

    def test_a_second_spawn_leaves_them(self):
        self.seed()
        before = [find_seeded(spec["seed_id"]).id for spec in seed_data.GRID_NODES]

        self.grid.spawn()

        after = [find_seeded(spec["seed_id"]) for spec in seed_data.GRID_NODES]
        self.assertEqual([node.id for node in after if node], before)
        for spec, node in zip(seed_data.GRID_NODES, after):
            with self.subTest(node=spec["seed_id"]):
                self.assertEqual(node.location, self.room_of(spec))

    def test_forage_finds_the_outcrop_as_in_a_plain_room(self):
        self.seed()
        cairn = GridRoom.objects.get_xyz(xyz=(0, 3, "alpha_north"))
        outcrop = find_seeded("alpha.node.alpha_north.0.3.stone_outcrop")
        stock = outcrop.get_available()
        self.char1.move_to(cairn, quiet=True, move_hooks=False)

        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("forage")

        said = " ".join(str(c.args[0]) for c in msg.call_args_list if c.args)
        self.assertIn("You forage", said)
        self.assertEqual(outcrop.get_available(), stock - 1)
        stones = [
            o for o in self.char1.contents + cairn.contents
            if o.tags.has("stone", category="crafting_material")
        ]
        self.assertEqual(len(stones), 1)

    def test_a_grid_room_without_a_node_has_nothing_to_forage(self):
        self.seed()
        old_field = GridRoom.objects.get_xyz(xyz=(1, 1, "alpha_north"))
        self.char1.move_to(old_field, quiet=True, move_hooks=False)

        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("forage")

        said = " ".join(str(c.args[0]) for c in msg.call_args_list if c.args)
        self.assertIn("There is nothing here to forage.", said)

    def test_the_placement_rule_reads_the_grid(self):
        self.seed()
        nodes = [o for o in ObjectDB.objects.all() if o.is_typeclass(NODE_TYPECLASS, exact=False)]
        rows = {spec["seed_id"]: spec for spec in seed_data.NODES + seed_data.GRID_NODES}
        self.assertEqual(len(nodes), len(rows))  # vacuity guard
        for node in nodes:
            with self.subTest(node=node.key, room=node.location.key):
                seed_id = node.tags.get(category=SEED_CATEGORY)
                self.assertIn(seed_id, rows)
                self.assertTrue(node.tags.has(rows[seed_id]["prototype"], category="from_prototype"))
                room = node.location
                in_area = room.tags.has(AREA_TAG[0], category=AREA_TAG[1])
                on_a_map = isinstance(room, GridRoom) and room.xyz[2] in seed_data.GRID_MAPS
                self.assertTrue(in_area or on_a_map)


# The map XG-T7's tests spawn twice (World Grid Foundation XG-T7; XGD2,
# OQ-XG3). Parents are named by key, as WALK_MAP's are: a dict map cannot
# embed one after a reload (XG-T4). A dict or list value is not stated here:
# one in a map's prototype reaches the room empty (OQ-XG12).
#
#     (0, 1) Burrow  -- states the flag in both versions
#     (0, 0) Den     -- keeps its flag and its range
#     (1, 0) Lair    -- loses its flag, its range, its winter desc and
#                       its three facts (Biome Fragments BF-T5)
#     (2, 0) Hollow  -- taken off the map; a node stands in it
#
# Burrow stands where Lair's coordinate, read as (y, x), lands.
CLEAR_ZCOORD = "test_grid_clear"
CLEAR_NODE = {
    "seed_id": f"alpha.node.{CLEAR_ZCOORD}.2.0.stone_outcrop",
    "room": (2, 0, CLEAR_ZCOORD), "prototype": "stone_outcrop",
}


# The facts of the Lair's place in the first version (BF9). A bool and a
# string reach a room from a dict map; only a dict or a list does not.
LAIR_FACTS = {"biome": "forest", "coast": True, "river": "brook"}


def _attr(key, value):
    return (key, value, None, "")


def clear_map(second):
    """The map before (`second` False) and after its rooms were changed."""
    flagged = [("creature_spawn", "room_flag", None)]
    lair = {
        "prototype_parent": "xyz_room", "key": "Lair",
        "attrs": [_attr("is_haven", False)],
    }
    if not second:
        lair["attrs"].append(_attr("desc_winter", "Snow drifts into the lair."))
        lair["attrs"].extend(_attr(key, value) for key, value in LAIR_FACTS.items())
        lair["tags"] = flagged + [("lairs", "creature_range", None)]
    prototypes = {
        ("*", "*"): {"prototype_parent": "xyz_room", "key": "Open Ground"},
        (0, 1): {"prototype_parent": "xyz_room", "key": "Burrow", "tags": flagged},
        (0, 0): {
            "prototype_parent": "xyz_room", "key": "Den",
            "attrs": [_attr("desc_winter", "Snow on the den.")],
            "tags": flagged + [("dens", "creature_range", None)],
        },
        (1, 0): lair,
    }
    row = " 0 #-#" if second else " 0 #-#-#"
    return {
        "zcoord": CLEAR_ZCOORD,
        "map": f"\n + 0 1 2\n\n 1 #\n   |\n{row}\n\n + 0 1 2\n",
        "prototypes": prototypes,
    }


class TestTheGridPassRemovesWhatAPrototypeNoLongerStates(_GridSeedBase):
    """
    The test map spawned, seeded, changed, spawned again: what the seed's
    grid pass then removes (XG-T7). The first map is not in play; the test
    map stands in GRID_MAPS alone, with one node and no exit.
    """

    MAPS = ()

    def setUp(self):
        super().setUp()
        for name, value in (
            ("GRID_MAPS", {CLEAR_ZCOORD: "tests.test_seeding"}),
            ("GRID_EXITS", ()),
            ("GRID_NODES", (CLEAR_NODE,)),
        ):
            patcher = mock.patch.object(seed_data, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.grid = spawn_grid(clear_map(second=False))
        self.first = self.seed()
        # What no prototype states, on the room that loses the rest.
        lair = self.room(1, 0)
        lair.db.house_owner = "adam"
        lair.tags.add("hut", category="room_flag")
        lair.tags.add("smoky", category="weather")

    def room(self, x, y):
        return GridRoom.objects.get_xyz(xyz=(x, y, CLEAR_ZCOORD))

    def respawn(self):
        """The second spawn, from the changed map, as `xyzgrid add` + `spawn`."""
        self.grid.add_maps(clear_map(second=True))
        self.grid.reload()
        self.grid.spawn()

    def seed_logged(self):
        """A seed, with what it logs: (summary, log_info mock, log_warn mock)."""
        with mock.patch.object(seeding.logger, "log_info") as info, \
                mock.patch.object(seeding.logger, "log_warn") as warn:
            summary = self.seed()
        return summary, info, warn

    def respawn_and_seed(self):
        self.respawn()
        return self.seed_logged()

    def test_the_first_seed_found_the_flags_and_removed_nothing(self):
        # The receipt: the map states what the tests below see removed.
        self.assertEqual(self.first["maps"], {
            "joined": 1, "unspawned": 0, "cleared": 0, "stranded": 0,
        })
        for x, y in ((0, 1), (0, 0), (1, 0)):
            with self.subTest(room=(x, y)):
                self.assertTrue(self.room(x, y).tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))
        self.assertEqual(self.room(1, 0).db.desc_winter, "Snow drifts into the lair.")
        for key, value in LAIR_FACTS.items():
            with self.subTest(fact=key):
                self.assertEqual(self.room(1, 0).attributes.get(key), value)

    def test_the_spawn_alone_leaves_the_flag(self):
        # World Grid Foundation Decomposition §4, as a test: red before green.
        self.respawn()

        self.assertTrue(self.room(1, 0).tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))

    def test_a_room_that_lost_creature_spawn_has_lost_the_tag(self):
        self.respawn_and_seed()

        self.assertFalse(self.room(1, 0).tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))

    def test_a_room_that_lost_its_range_has_lost_it(self):
        self.respawn_and_seed()

        self.assertEqual(self.room(1, 0).tags.get(category="creature_range", return_list=True), [])

    def test_a_room_that_lost_a_winter_desc_has_lost_the_attribute(self):
        self.respawn_and_seed()

        self.assertFalse(self.room(1, 0).attributes.has("desc_winter"))

    def test_a_room_that_lost_its_facts_has_lost_them(self):
        self.respawn_and_seed()

        for key in LAIR_FACTS:
            with self.subTest(fact=key):
                self.assertFalse(self.room(1, 0).attributes.has(key))

    def test_an_attribute_and_tags_outside_the_lists_stay(self):
        self.respawn_and_seed()
        lair = self.room(1, 0)

        self.assertEqual(lair.db.house_owner, "adam")
        self.assertTrue(lair.tags.has("hut", category="room_flag"))
        self.assertTrue(lair.tags.has("smoky", category="weather"))
        self.assertFalse(lair.db.is_haven)

    def test_a_room_that_kept_its_flag_keeps_it(self):
        self.respawn_and_seed()

        for x, y in ((0, 1), (0, 0)):
            with self.subTest(room=(x, y)):
                self.assertTrue(self.room(x, y).tags.has(SPAWN_TAG[0], category=SPAWN_TAG[1]))
        den = self.room(0, 0)
        self.assertEqual(den.tags.get(category="creature_range", return_list=True), ["dens"])
        self.assertEqual(den.db.desc_winter, "Snow on the den.")

    def test_the_pass_says_what_it_removed(self):
        summary, info, _ = self.respawn_and_seed()

        self.assertEqual(summary["maps"]["cleared"], 1)
        lines = [call.args[0] for call in info.call_args_list]
        self.assertEqual(len(lines), 1)
        self.assertIn(f"(1, 0, '{CLEAR_ZCOORD}')", lines[0])
        for removed in ("desc_winter", *LAIR_FACTS,
                        "creature_spawn (room_flag)", "lairs (creature_range)"):
            with self.subTest(removed=removed):
                self.assertIn(removed, lines[0])

    def test_a_second_seed_removes_nothing_more(self):
        self.respawn_and_seed()
        lair = self.room(1, 0)
        before = (sorted(lair.tags.all(return_key_and_category=True)),
                  sorted(a.key for a in lair.attributes.all()))

        summary, info, _ = self.seed_logged()

        self.assertEqual(summary["maps"]["cleared"], 0)
        info.assert_not_called()
        lair = self.room(1, 0)
        self.assertEqual((sorted(lair.tags.all(return_key_and_category=True)),
                          sorted(a.key for a in lair.attributes.all())), before)

    def test_a_node_whose_room_left_the_map_is_reported_and_kept(self):
        node = find_seeded(CLEAR_NODE["seed_id"])
        self.assertEqual(node.location, self.room(2, 0))   # receipt: laid

        summary, _, warn = self.respawn_and_seed()

        node = find_seeded(CLEAR_NODE["seed_id"])
        self.assertIsNotNone(node)
        self.assertEqual(summary["maps"]["stranded"], 1)
        self.assertEqual(summary["nodes"], {"created": 0, "skipped": len(seed_data.NODES) + 1})
        warn.assert_called_once()
        line = warn.call_args.args[0]
        self.assertIn(CLEAR_NODE["seed_id"], line)
        self.assertIn(node.dbref, line)
        self.assertIn(CLEAR_ZCOORD, line)


# The map FI-T4's tests spawn once (Fishing Decomposition FID3): three rooms
# in a line. Den and Warren state `spawn_creatures`, Shore does not. The
# dicts themselves are written by hand in `setUp`: one in a dict map's
# prototype reaches the room empty (OQ-XG12).
GONE_ZCOORD = "test_grid_gone"
GONE_MAP = {
    "zcoord": GONE_ZCOORD,
    "map": "\n + 0 1 2\n\n 0 #-#-#\n\n + 0 1 2\n",
    "prototypes": {
        (0, 0): {"prototype_parent": "xyz_room", "key": "Den",
                 "attrs": [_attr("spawn_creatures", "by hand")]},
        (1, 0): {"prototype_parent": "xyz_room", "key": "Warren",
                 "attrs": [_attr("spawn_creatures", "by hand")]},
        (2, 0): {"prototype_parent": "xyz_room", "key": "Shore"},
    },
}
KEPT_ROW = {"seed_id": f"alpha.node.{GONE_ZCOORD}.0.0.tree",
            "room": (0, 0, GONE_ZCOORD), "prototype": "tree"}
GONE_ROW = {"seed_id": f"alpha.node.{GONE_ZCOORD}.2.0.spring",
            "room": (2, 0, GONE_ZCOORD), "prototype": "spring"}


class TestTheSeedNamesWhatARoomNoLongerHolds(_GridSeedBase):
    """
    The map seeded with two rows, then one row taken away and the Shore's
    creatures with it. Gone: the Shore's spring; the wolf at home in the
    Warren, which names rabbits; and the rabbit at home on the Shore, whose
    `spawn_creatures` the seed's own clear pass takes in the same run.
    """

    MAPS = (GONE_MAP,)
    ALONE = False

    def setUp(self):
        super().setUp()
        for name, value in (
            ("GRID_MAPS", {GONE_ZCOORD: "tests.test_seeding"}),
            ("GRID_EXITS", ()),
            ("GRID_NODES", (KEPT_ROW, GONE_ROW)),
        ):
            patcher = mock.patch.object(seed_data, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.first = self.seed()
        den, warren, shore = (self.room(x) for x in range(3))
        den.db.spawn_creatures = {"wolf": 1}
        warren.db.spawn_creatures = {"rabbit": 2}
        shore.db.spawn_creatures = {"rabbit": 1}
        self.named = [self.creature("wolf", den), self.creature("rabbit", warren)]
        # Out of its home, and counted by it all the same (DR7 (4)).
        self.gone = [self.creature("wolf", warren, stands=den),
                     self.creature("rabbit", shore)]
        # No seed tag: a node laid by hand, and a rabbit of no room's.
        self.by_hand = spawn("tree")[0]
        self.by_hand.location = shore
        self.stray = self.creature("rabbit", self.room1, stands=shore)
        seed_data.GRID_NODES = (KEPT_ROW,)

    def room(self, x):
        return GridRoom.objects.get_xyz(xyz=(x, 0, GONE_ZCOORD))

    def creature(self, species, home, stands=None):
        made = spawn(species)[0]
        made.home = home
        made.location = stands or home
        return made

    def seed_logged(self, **kwargs):
        """A seed, with its lines: (summary, log_info's, log_warn's)."""
        with mock.patch.object(seeding.logger, "log_info") as info, \
                mock.patch.object(seeding.logger, "log_warn") as warn:
            summary = seed_world(limbo=self.room1, **kwargs)
        return (summary, [call.args[0] for call in info.call_args_list],
                [call.args[0] for call in warn.call_args_list])

    def exists(self, obj_id):
        return ObjectDB.objects.filter(id=obj_id).exists()

    def assertNamed(self, lines, spring_dbref):
        """One line for each of the three: the object, its room and why."""
        wolf, rabbit = self.gone_dbrefs
        for dbref, words in (
            (spring_dbref, (GONE_ROW["seed_id"], "Shore", "no row")),
            (wolf, ("wolf", "Warren")),
            (rabbit, ("rabbit", "Shore")),
        ):
            found = [line for line in lines if f"{dbref} " in line]
            with self.subTest(dbref=dbref):
                self.assertEqual(len(found), 1, lines)
                for word in words:
                    self.assertIn(word, found[0])

    def remember(self):
        """The dbrefs and ids before a seed that may delete."""
        self.gone_dbrefs = [creature.dbref for creature in self.gone]
        self.gone_ids = [creature.id for creature in self.gone]
        return find_seeded(GONE_ROW["seed_id"])

    def test_the_first_seed_found_nothing_gone(self):
        # The receipt: both rows laid, and a whole map names nothing.
        self.assertEqual(self.first["gone"], {"nodes": 0, "creatures": 0, "removed": 0})
        self.assertEqual(self.first["nodes"]["created"], len(seed_data.NODES) + 2)

    def test_without_the_word_each_is_named_and_kept(self):
        spring = self.remember()

        summary, info, warn = self.seed_logged()

        self.assertEqual(summary["gone"], {"nodes": 1, "creatures": 2, "removed": 0})
        self.assertEqual(len(warn), 3)
        self.assertNamed(warn, spring.dbref)
        self.assertTrue(all("remove_gone=True" in line for line in warn))
        for obj_id in (spring.id, *self.gone_ids):
            with self.subTest(id=obj_id):
                self.assertTrue(self.exists(obj_id))

    def test_with_the_word_each_is_deleted_and_logged(self):
        spring = self.remember()
        spring_id, spring_dbref = spring.id, spring.dbref

        summary, info, warn = self.seed_logged(remove_gone=True)

        self.assertEqual(summary["gone"], {"nodes": 1, "creatures": 2, "removed": 3})
        self.assertEqual(warn, [])
        self.assertNamed([line for line in info if "removed" in line], spring_dbref)
        for obj_id in (spring_id, *self.gone_ids):
            with self.subTest(id=obj_id):
                self.assertFalse(self.exists(obj_id))

    def test_a_deleted_creature_leaves_no_body(self):
        self.seed_logged(remove_gone=True)

        corpses = [o for o in ObjectDB.objects.all()
                   if o.is_typeclass("typeclasses.corpse.Corpse", exact=False)]
        self.assertEqual(corpses, [])

    def test_a_node_with_a_row_is_never_touched(self):
        tree_id = find_seeded(KEPT_ROW["seed_id"]).id

        _, info, warn = self.seed_logged(remove_gone=True)

        self.assertTrue(self.exists(tree_id))
        self.assertFalse([line for line in info + warn if KEPT_ROW["seed_id"] in line])

    def test_a_creature_its_home_names_is_kept(self):
        ids = [creature.id for creature in self.named]

        self.seed_logged(remove_gone=True)

        for obj_id in ids:
            with self.subTest(id=obj_id):
                self.assertTrue(self.exists(obj_id))

    def test_an_object_with_no_seed_tag_is_never_touched(self):
        by_hand, stray = self.by_hand.id, self.stray.id

        self.seed_logged(remove_gone=True)

        self.assertTrue(self.exists(by_hand))
        self.assertTrue(self.exists(stray))

    def test_the_settlements_nodes_are_not_the_maps(self):
        # Their rows are `seed_data.NODES`, in no map's `GRID_NODES`.
        self.seed_logged(remove_gone=True)

        for spec in seed_data.NODES:
            with self.subTest(node=spec["seed_id"]):
                self.assertIsNotNone(find_seeded(spec["seed_id"]))

    def test_a_second_seed_with_the_word_finds_nothing_more(self):
        self.seed_logged(remove_gone=True)

        summary, info, warn = self.seed_logged(remove_gone=True)

        self.assertEqual(summary["gone"], {"nodes": 0, "creatures": 0, "removed": 0})
        self.assertEqual((info, warn), ([], []))

    def test_the_word_is_said_by_name(self):
        # A bare True must not pass for Limbo, nor for the word.
        with self.assertRaises(TypeError):
            seed_world(self.room1, True)

    def test_the_seeder_reads_the_category_creatures_carry(self):
        self.assertEqual(getattr(seeding, "CREATURE_CATEGORY", None),
                         creature_turn.CREATURE_TAG_CATEGORY)

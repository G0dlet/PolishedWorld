"""
Unit tests for `world/distance.py`. Projectiles Decomposition, Tasks PJ-T7
and PJ-T13 (the Combat Design's §4.19: PJ2, PJ6 (5); the decomposition's
PJD3 (3), PJD4 and PJD5).

WHAT IS WORTH TESTING HERE
--------------------------
1. **The steps are ordered, nearest first** (`TestSteps`). The order is the
   rule a step nearer will follow (PJ-T14), so it is written out by hand.
2. **The reader answers a step's name** (`TestStart`). No room at all, a
   room made by hand, a room whose Attribute was taken off or set to
   nothing: `open`, and nothing logged. A step stored is answered as it
   stands. A word that is no step -- `Close`, a word of no step, a number --
   is `open`, with one warning that names the room and the word (STOPP 0,
   choice 2), and no exception.
3. **The seed: The Den alone is close** (`TestTheSeededRooms`). The reader
   on each of the nine seeded rooms, through `seed_world()` on an empty
   database; the Attribute written on the den alone; every value the seed
   gives is a step.
4. **Skip, never sync** (`TestTheSeededRooms`). On a database whose rooms
   were seeded before the field, a second `seed_world()` leaves the den
   open (PJD5 (4): the runbook's line, not the seeder, gives it the field),
   and a start staff set on a room survives a re-seed.
5. **No other code reads the Attribute** (`TestDistanceCensus`, PJ2 (4)'s
   one reader), in `tests/test_haven.py`'s form: every `<x>.db.start_distance`
   and every string constant `"start_distance"` in the production source,
   allowed in `world/distance.py`, `world/seeding.py` and
   `world/seed_data.py` alone; and the census's own fixtures, a planted line
   of each form found and the reader called or named in prose not.

`tests/test_seeding.py` holds the field beside the room's other data
(`test_rooms_carry_their_data`).

THE PAIR'S TABLE (PJ-T13)
-------------------------
6. **The reader** (`TestBetween`): a pair with no row stands at its room's
   start, open in a room made by hand and close in a den; a pair that does
   not stand in one room, a body and itself, and no body at all have no
   distance, `None`; and the reader writes nothing, with a table and
   without one.
7. **The writers** (`TestNearer`): a step nearer, never past `close`, and
   nothing written where nothing changes; the pair has one value whichever
   body is named first; three bodies, and only the pair that was written
   moves; `set_close`.
8. **A row that is old is never counted** (`TestARowThatIsOld`). The
   room's hook strikes a leaver's rows, read off the table itself; a body
   that went and came back stands at the room's start, by the hook, by a
   move with no hook both ways, and by an assignment; a body moved out with
   no hook has no distance to the one that stayed; a body deleted; a
   reload, by emptying `ndb`; the other pairs' rows stand through each.
9. **The stamp** (`TestTheStamp`): a body's every change of room stamps it,
   an item's none; a save that changes no room stamps nothing; neither the
   stamp nor the strike raises.
10. **One function writes the table** (`TestTableCensus`, PJD4 (3)): in
    `world/distance.py` the table's name is held by `_row` and `_write`
    alone and only `_write` stores; no other production file names the
    table or the stamp. With the census's own fixtures.

WHAT THE CENSUS DOES NOT READ
-----------------------------
The name held in a variable -- `distance.ATTRIBUTE` itself, imported and
passed to `attributes.get` -- or built from pieces; `tests/`; `@set` in the
game. A reach of those kinds is read by eye when it is written.

A patch of `world.distance.logger.log_warn` patches Evennia's logger module,
not this module's (Testing Reference §35.1): each count below is taken with
nothing but the read inside the patch.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_distance
"""

import ast
import pathlib
import tempfile
import textwrap
from unittest import TestCase, mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaTest

from world import distance, seed_data
from world.distance import CLOSE, OPEN, STEPS, start
from world import creature_turn
from world.seeding import find_seeded, seed_world

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRODUCTION = ("commands", "server", "typeclasses", "web", "world")
ATTRIBUTE = "start_distance"
# The reader, the seeder and the seed data (PJ2 (4)); and, since the grid's
# first map (World Grid Foundation XG-T3), the grid's map data, whose
# prototypes state a room's own data (`world.maps.ROOM_OWN_DATA`) for
# `evennia xyzgrid spawn` to write. They never read it; the game still reads
# a room's start through `distance.start` alone.
ALLOWED = frozenset({
    "world/distance.py", "world/seeding.py", "world/seed_data.py",
    "world/maps/__init__.py",
    # Each of the grid's maps, the generated ones too (Large Surfaces LS-T4):
    # a map module is data, and a new map needs no line here.
    *(module.replace(".", "/") + ".py" for module in seed_data.GRID_MAPS.values()),
})
WARN = "world.distance.logger.log_warn"

DEN = "alpha.room.den"
HOLLOW = "alpha.room.hollow"

CHARACTER = "typeclasses.characters.Character"
CREATURE = "typeclasses.creatures.Creature"
ROOM = "typeclasses.rooms.Room"
TABLE = "distance_pairs"
STAMP = "distance_moved"
TRACE = "world.distance.logger.log_trace"


class TestSteps(TestCase):
    """PJ2 (2): two steps, nearest first."""

    def test_the_steps_are_close_then_open(self):
        self.assertEqual(STEPS, ("close", "open"))
        self.assertEqual((CLOSE, OPEN), ("close", "open"))

    def test_the_attribute_is_the_seeds_field(self):
        self.assertEqual(distance.ATTRIBUTE, ATTRIBUTE)


class TestStart(EvenniaTest):
    """The one reader of a room's start (PJ2 (3))."""

    def test_no_room_begins_open(self):
        with mock.patch(WARN) as warn:
            self.assertEqual(start(None), OPEN)
        warn.assert_not_called()

    def test_a_room_made_by_hand_begins_open(self):
        room = create_object("typeclasses.rooms.Room", key="A Shed")
        with mock.patch(WARN) as warn:
            self.assertEqual(start(room), OPEN)
        warn.assert_not_called()

    def test_close_is_close(self):
        self.room1.db.start_distance = "close"
        self.assertEqual(start(self.room1), CLOSE)

    def test_open_is_open(self):
        self.room1.db.start_distance = "open"
        with mock.patch(WARN) as warn:
            self.assertEqual(start(self.room1), OPEN)
        warn.assert_not_called()

    def test_the_start_taken_off_begins_open(self):
        # `@set here/start_distance =` removes the Attribute.
        self.room1.db.start_distance = "close"
        self.room1.attributes.remove(ATTRIBUTE)
        with mock.patch(WARN) as warn:
            self.assertEqual(start(self.room1), OPEN)
        warn.assert_not_called()

    def test_nothing_stored_begins_open_and_logs_nothing(self):
        for value in (None, ""):
            with self.subTest(value=value):
                self.room1.db.start_distance = value
                with mock.patch(WARN) as warn:
                    self.assertEqual(start(self.room1), OPEN)
                warn.assert_not_called()

    def test_a_word_that_is_no_step_begins_open_and_is_logged(self):
        # Compared as it stands (STOPP 0, choice 2): "Close" is no step.
        for value in ("Close", " close", "far", 3):
            with self.subTest(value=value):
                self.room1.db.start_distance = value
                with mock.patch(WARN) as warn:
                    self.assertEqual(start(self.room1), OPEN)
                warn.assert_called_once()
                line = warn.call_args[0][0]
                self.assertIn(f"{self.room1.key}(#{self.room1.id})", line)
                self.assertIn(repr(value), line)

    def test_the_room_is_asked_not_its_neighbour(self):
        self.room1.db.start_distance = "close"
        self.assertEqual(start(self.room1), CLOSE)
        self.assertEqual(start(self.room2), OPEN)


class TestTheSeededRooms(EvenniaTest):
    """PJ6 (5), PJD5: The Den alone is close."""

    def seed(self):
        return seed_world(limbo=self.room1)

    def test_the_den_begins_close(self):
        # PJ-T7's red: before the field, the den is an open room.
        self.seed()
        self.assertEqual(start(find_seeded(DEN)), CLOSE)

    def test_each_seeded_room_begins_where_its_text_says(self):
        self.seed()
        with mock.patch(WARN) as warn:
            for spec in seed_data.ROOMS:
                with self.subTest(room=spec["seed_id"]):
                    expected = CLOSE if spec["seed_id"] == DEN else OPEN
                    self.assertEqual(start(find_seeded(spec["seed_id"])), expected)
        warn.assert_not_called()

    def test_the_attribute_is_written_on_the_den_alone(self):
        self.seed()
        for spec in seed_data.ROOMS:
            with self.subTest(room=spec["seed_id"]):
                room = find_seeded(spec["seed_id"])
                # `has` answers [] for a missing key, not False (Evennia Reference).
                self.assertIs(bool(room.attributes.has(ATTRIBUTE)),
                              spec["seed_id"] == DEN)

    def test_every_start_the_seed_gives_is_a_step(self):
        given = [spec["start_distance"] for spec in seed_data.ROOMS
                 if spec["start_distance"]]
        self.assertEqual(given, [CLOSE])
        for word in given:
            self.assertIn(word, STEPS)

    def test_a_database_seeded_before_the_field_keeps_an_open_den(self):
        # Rooms built from the seed as it stood before PJ-T7: no field.
        older = [dict(spec, start_distance=None) for spec in seed_data.ROOMS]
        with mock.patch.object(seed_data, "ROOMS", tuple(older)):
            self.seed()
        self.assertEqual(start(find_seeded(DEN)), OPEN)

        summary = self.seed()

        # Skip, never sync: the den is found and left as it is (PJD5 (4)).
        self.assertEqual(summary["rooms"], {"created": 0, "skipped": 9})
        self.assertFalse(find_seeded(DEN).attributes.has(ATTRIBUTE))
        self.assertEqual(start(find_seeded(DEN)), OPEN)

    def test_a_reseed_leaves_the_starts_as_staff_left_them(self):
        self.seed()
        find_seeded(DEN).attributes.remove(ATTRIBUTE)
        find_seeded(HOLLOW).db.start_distance = "close"

        self.seed()

        self.assertEqual(start(find_seeded(DEN)), OPEN)
        self.assertEqual(start(find_seeded(HOLLOW)), CLOSE)


def reaches(tree):
    """How many times a module names the Attribute."""
    count = 0
    for node in ast.walk(tree):
        if (isinstance(node, ast.Attribute) and node.attr == ATTRIBUTE
                and isinstance(node.value, ast.Attribute) and node.value.attr == "db"):
            count += 1
        elif isinstance(node, ast.Constant) and node.value == ATTRIBUTE:
            count += 1
    return count


def production_census(root=ROOT):
    """The production files that name the Attribute, as paths from `root`."""
    found = set()
    for top in PRODUCTION:
        for path in sorted((root / top).rglob("*.py")):
            if reaches(ast.parse(path.read_text(encoding="utf-8"))):
                found.add(path.relative_to(root).as_posix())
    return found


def _fixture(source):
    return reaches(ast.parse(textwrap.dedent(source)))


class TestDistanceCensus(TestCase):
    """The Attribute is named in the reader and the world's data only (PJ2 (4), PJD5)."""

    def test_only_the_reader_and_the_seed_name_the_attribute(self):
        self.assertEqual(
            production_census(), ALLOWED,
            "PJ2: a room's start is read through world.distance.start alone; "
            "a module that reads or writes room.db.start_distance itself is a "
            "second reader. Ask start(room), or say why here.",
        )


class TestDistanceCensusFixtures(TestCase):
    """The census counts each form that names the Attribute, and no other."""

    def test_a_read_is_found(self):
        self.assertEqual(_fixture("step = room.db.start_distance"), 1)

    def test_a_write_is_found(self):
        self.assertEqual(_fixture('room.db.start_distance = "close"'), 1)

    def test_an_attributes_call_is_found(self):
        self.assertEqual(_fixture('room.attributes.get("start_distance")'), 1)

    def test_getattr_is_found(self):
        self.assertEqual(_fixture('getattr(room.db, "start_distance")'), 1)

    def test_the_seeders_tuple_and_the_datas_key_are_found(self):
        self.assertEqual(_fixture('''
            attributes.append(("start_distance", "close"))
            row = {"start_distance": None}
        '''), 2)

    def test_the_reader_called_imported_or_named_in_prose_is_not_found(self):
        self.assertEqual(_fixture('''
            """A docstring that names room.db.start_distance."""
            from world.distance import start
            from world import distance
            # a comment on room.db.start_distance
            if distance.start(room) == start(other):
                pass
        '''), 0)

    def test_a_planted_line_in_a_module_is_found(self):
        # The census's walk over files, not only over a fixture: a planted
        # reader beside a module that asks the reader, in a tree of its own
        # (never in the source tree, which the mutation harness shares).
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "world").mkdir()
            (root / "world" / "planted.py").write_text(
                "def f(room):\n    return room.db.start_distance\n", encoding="utf-8")
            (root / "world" / "asks.py").write_text(
                "from world.distance import start\n\n\ndef g(room):\n"
                "    return start(room)\n", encoding="utf-8")
            self.assertEqual(production_census(root), {"world/planted.py"})


# ---------------------------------------------------------------------------
# PJ-T13: the pair's table
# ---------------------------------------------------------------------------

class _Pairs(EvenniaTest):
    """Three bodies in an open room, a den beside it, and a third room."""

    def setUp(self):
        super().setUp()
        # A walk in makes the creatures look about on the next reactor
        # turn; no test here waits for it.
        patcher = mock.patch.object(creature_turn, "look_about_soon")
        patcher.start()
        self.addCleanup(patcher.stop)
        self.field = create_object(ROOM, key="field")
        self.den = create_object(ROOM, key="den")
        self.den.db.start_distance = CLOSE
        self.away = create_object(ROOM, key="away")
        self.ann = create_object(CHARACTER, key="ann", location=self.field)
        self.bo = create_object(CHARACTER, key="bo", location=self.field)
        self.wolf = create_object(CREATURE, key="wolf", location=self.field)

    def table(self, room):
        """The room's table as the module keeps it; None when it has none."""
        return getattr(room.ndb, TABLE, None)

    def rows_of(self, body, room):
        return [key for key in (self.table(room) or {}) if body.id in key]

    def hookless(self, body, room):
        self.assertTrue(body.move_to(room, quiet=True, move_hooks=False))

    def hooked(self, body, room):
        self.assertTrue(body.move_to(room, quiet=True, move_type="teleport"))


class TestBetween(_Pairs):
    """The reader (PJ2 (4), PJD4 (1), (4))."""

    def test_a_pair_with_no_row_stands_open_in_an_open_room(self):
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)

    def test_a_pair_with_no_row_stands_close_in_a_den(self):
        self.hooked(self.ann, self.den)
        self.hooked(self.wolf, self.den)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)

    def test_a_pair_in_two_rooms_has_no_distance(self):
        self.hooked(self.wolf, self.away)
        self.assertIsNone(distance.between(self.ann, self.wolf))
        self.assertIsNone(distance.between(self.wolf, self.ann))

    def test_a_body_in_no_room_has_no_distance(self):
        self.ann.location = None
        self.wolf.location = None
        self.assertIsNone(distance.between(self.ann, self.wolf))

    def test_a_body_and_itself_have_no_distance(self):
        self.assertIsNone(distance.between(self.ann, self.ann))

    def test_no_body_has_no_distance(self):
        self.assertIsNone(distance.between(self.ann, None))
        self.assertIsNone(distance.between(None, self.ann))

    def test_the_reader_makes_no_table(self):
        distance.between(self.ann, self.wolf)
        self.assertIsNone(self.table(self.field))

    def test_the_reader_leaves_a_table_as_it_was(self):
        distance.nearer(self.ann, self.wolf)
        before = dict(self.table(self.field))
        distance.between(self.ann, self.bo)
        distance.between(self.ann, self.wolf)
        self.assertEqual(self.table(self.field), before)


class TestNearer(_Pairs):
    """The writers: a step nearer, and `set_close` (PJD4 (2), (3))."""

    def test_a_step_nearer_is_close(self):
        self.assertEqual(distance.nearer(self.ann, self.wolf), CLOSE)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)

    def test_a_step_is_never_past_close(self):
        distance.nearer(self.ann, self.wolf)
        self.assertEqual(distance.nearer(self.ann, self.wolf), CLOSE)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)

    def test_a_step_nearer_walks_the_steps_one_at_a_time(self):
        # With a third step the walk shows: one place at a time, and the
        # nearest held. Two steps cannot tell a step from a leap.
        far = ("close", "open", "far")
        self.field.db.start_distance = "far"
        with mock.patch.object(distance, "STEPS", far):
            self.assertEqual(distance.nearer(self.ann, self.wolf), "open")
            self.assertEqual(distance.nearer(self.ann, self.wolf), "close")
            self.assertEqual(distance.nearer(self.ann, self.wolf), "close")

    def test_a_step_in_a_den_writes_nothing(self):
        self.hooked(self.ann, self.den)
        self.hooked(self.wolf, self.den)
        self.assertEqual(distance.nearer(self.ann, self.wolf), CLOSE)
        self.assertIsNone(self.table(self.den))

    def test_the_pair_has_one_value_whoever_is_named_first(self):
        distance.nearer(self.ann, self.wolf)
        self.assertEqual(distance.between(self.wolf, self.ann), CLOSE)
        self.assertEqual(len(self.table(self.field)), 1)
        distance.nearer(self.wolf, self.ann)
        self.assertEqual(len(self.table(self.field)), 1)

    def test_three_bodies_and_only_the_pair_written_moves(self):
        distance.nearer(self.wolf, self.bo)
        self.assertEqual(distance.between(self.wolf, self.bo), CLOSE)
        self.assertEqual(distance.between(self.wolf, self.ann), OPEN)
        self.assertEqual(distance.between(self.ann, self.bo), OPEN)

    def test_set_close_sets_the_pair_and_no_other(self):
        self.assertEqual(distance.set_close(self.wolf, self.ann), CLOSE)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)
        self.assertEqual(distance.between(self.wolf, self.bo), OPEN)
        self.assertEqual(distance.between(self.ann, self.bo), OPEN)

    def test_no_pair_is_written_across_two_rooms(self):
        self.hooked(self.wolf, self.away)
        self.assertIsNone(distance.nearer(self.ann, self.wolf))
        self.assertIsNone(distance.set_close(self.ann, self.wolf))
        self.assertIsNone(self.table(self.field))
        self.assertIsNone(self.table(self.away))


class TestARowThatIsOld(_Pairs):
    """A row is counted only while it is the pair's own (PJ2 (4), OQ-PJ9)."""

    def setUp(self):
        super().setUp()
        distance.nearer(self.ann, self.wolf)
        distance.nearer(self.bo, self.wolf)

    def test_the_hook_strikes_a_leavers_rows(self):
        self.hooked(self.ann, self.away)
        self.assertEqual(self.rows_of(self.ann, self.field), [])

    def test_the_hook_leaves_the_other_pairs(self):
        self.hooked(self.ann, self.away)
        self.assertEqual(len(self.rows_of(self.bo, self.field)), 1)
        self.assertEqual(distance.between(self.bo, self.wolf), CLOSE)

    def test_an_item_that_leaves_strikes_nothing(self):
        stone = create_object("typeclasses.objects.Object", key="stone",
                              location=self.field)
        before = dict(self.table(self.field))
        self.hooked(stone, self.away)
        self.assertEqual(self.table(self.field), before)

    def test_back_by_the_hook_stands_at_the_rooms_start(self):
        self.hooked(self.ann, self.away)
        self.hooked(self.ann, self.field)
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)

    def test_gone_with_no_hook_has_no_distance(self):
        self.hookless(self.wolf, self.away)
        self.assertIsNone(distance.between(self.ann, self.wolf))

    def test_back_with_no_hook_stands_at_the_rooms_start(self):
        # No hook ran either way, so the row still lies in the table: the
        # reader itself does not count it.
        self.hookless(self.ann, self.away)
        self.hookless(self.ann, self.field)
        self.assertEqual(len(self.rows_of(self.ann, self.field)), 1)
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)

    def test_back_by_an_assignment_stands_at_the_rooms_start(self):
        self.wolf.location = self.away
        self.wolf.location = self.field
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)
        self.assertEqual(distance.between(self.bo, self.wolf), OPEN)

    def test_the_one_that_stayed_keeps_its_other_pairs(self):
        self.hookless(self.ann, self.away)
        self.hookless(self.ann, self.field)
        self.assertEqual(distance.between(self.bo, self.wolf), CLOSE)

    def test_a_row_written_after_the_return_counts(self):
        self.hookless(self.ann, self.away)
        self.hookless(self.ann, self.field)
        distance.nearer(self.ann, self.wolf)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)
        self.assertEqual(len(self.rows_of(self.ann, self.field)), 1)

    def test_a_body_deleted_has_no_distance_and_the_rest_stands(self):
        self.wolf2 = create_object(CREATURE, key="wolf", location=self.field)
        distance.nearer(self.ann, self.wolf2)
        self.wolf2.delete()
        self.assertIsNone(distance.between(self.ann, self.wolf2))
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)

    def test_a_reload_sets_every_pair_at_its_rooms_start(self):
        # CT7: a reload empties every `ndb`, the room's and the bodies'.
        for obj in (self.field, self.ann, self.bo, self.wolf):
            obj.nattributes.clear()
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)
        self.assertEqual(distance.between(self.bo, self.wolf), OPEN)

    def test_after_a_reload_a_row_is_written_and_goes_old_as_before(self):
        for obj in (self.field, self.ann, self.bo, self.wolf):
            obj.nattributes.clear()
        distance.nearer(self.ann, self.wolf)
        self.assertEqual(distance.between(self.ann, self.wolf), CLOSE)
        self.hookless(self.ann, self.away)
        self.hookless(self.ann, self.field)
        self.assertEqual(distance.between(self.ann, self.wolf), OPEN)


class TestTheStamp(_Pairs):
    """A body's change of room is stamped, however it moved (OQ-PJ9)."""

    def stamp(self, obj):
        return getattr(obj.ndb, STAMP, None)

    def test_a_body_made_in_a_room_is_stamped(self):
        self.assertIsNotNone(self.stamp(self.ann))
        self.assertIsNotNone(self.stamp(self.wolf))

    def test_every_way_out_of_a_room_stamps_anew(self):
        seen = [self.stamp(self.ann)]
        self.hooked(self.ann, self.away)
        seen.append(self.stamp(self.ann))
        self.hookless(self.ann, self.field)
        seen.append(self.stamp(self.ann))
        self.ann.location = self.away
        seen.append(self.stamp(self.ann))
        self.assertEqual(len(set(seen)), 4, seen)

    def test_a_save_that_changes_no_room_stamps_nothing(self):
        before = self.stamp(self.ann)
        distance.moved(self.ann)
        self.ann.at_db_location_postsave(False)
        self.assertEqual(self.stamp(self.ann), before)

    def test_an_item_is_not_stamped(self):
        stone = create_object("typeclasses.objects.Object", key="stone",
                              location=self.field)
        self.hookless(stone, self.away)
        self.assertIsNone(self.stamp(stone))
        self.assertIsNone(self.stamp(self.field))

    def test_the_stamp_never_raises(self):
        class Broken:
            id = 1
            key = "broken"

            @property
            def ndb(self):
                raise RuntimeError("no ndb")

        with mock.patch(TRACE) as trace:
            distance.moved(Broken())
        self.assertEqual(trace.call_count, 1)

    def test_the_strike_never_raises(self):
        with mock.patch.object(distance, "_write", side_effect=RuntimeError("x")), \
                mock.patch(TRACE) as trace:
            distance.strike(self.ann, self.field)
        self.assertEqual(trace.call_count, 1)
        distance.strike(self.ann, None)
        distance.strike(None, self.field)

    def test_a_walk_out_goes_through_though_the_strike_fails(self):
        distance.nearer(self.ann, self.wolf)
        with mock.patch.object(distance, "_write", side_effect=RuntimeError("x")), \
                mock.patch(TRACE):
            self.hooked(self.ann, self.away)
        self.assertEqual(self.ann.location, self.away)


def table_census(source):
    """
    In one module: the functions that name `_TABLE`, and those of them that
    store -- a subscript assigned or deleted, or `setattr`/`delattr` called.
    """
    names, stores = set(), set()
    for func in ast.walk(ast.parse(textwrap.dedent(source))):
        if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        inner = list(ast.walk(func))
        if not any(isinstance(n, ast.Name) and n.id == "_TABLE" for n in inner):
            continue
        names.add(func.name)
        for n in inner:
            if (isinstance(n, ast.Subscript)
                    and isinstance(n.ctx, (ast.Store, ast.Del))):
                stores.add(func.name)
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                    and n.func.id in ("setattr", "delattr")):
                stores.add(func.name)
    return names, stores


def names_in_production(words, root=ROOT):
    """The production files that hold any of `words`, as a constant or an attribute."""
    found = set()
    for top in PRODUCTION:
        for path in sorted((root / top).rglob("*.py")):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if ((isinstance(node, ast.Constant) and node.value in words)
                        or (isinstance(node, ast.Attribute) and node.attr in words)):
                    found.add(path.relative_to(root).as_posix())
                    break
    return found


class TestTableCensus(TestCase):
    """One function writes the table, and one reads a row (PJD4 (3), (4))."""

    def test_one_function_stores_and_one_more_names_the_table(self):
        source = (ROOT / "world" / "distance.py").read_text(encoding="utf-8")
        names, stores = table_census(source)
        self.assertEqual(
            (names, stores), ({"_row", "_write"}, {"_write"}),
            "PJD4: the pair's table has one writer, `_write`, and `_row` "
            "hands out one row and never the table. A third function that "
            "names `_TABLE` is a second road to it.",
        )

    def test_no_other_file_names_the_table_or_the_stamp(self):
        self.assertEqual(names_in_production({TABLE, STAMP}), {"world/distance.py"})

    def test_a_second_writer_is_found(self):
        names, stores = table_census('''
            def _write(room):
                getattr(room.ndb, _TABLE)[1] = 2

            def sneak(room):
                del getattr(room.ndb, _TABLE)[1]

            def reads(room):
                return getattr(room.ndb, _TABLE, None)

            def other(room):
                table = {}
                table[1] = 2
        ''')
        self.assertEqual(names, {"_write", "sneak", "reads"})
        self.assertEqual(stores, {"_write", "sneak"})

    def test_a_setattr_is_a_store(self):
        _, stores = table_census('''
            def make(room):
                setattr(room.ndb, _TABLE, {})
        ''')
        self.assertEqual(stores, {"make"})

    def test_a_planted_name_in_a_module_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "world").mkdir()
            (root / "world" / "planted.py").write_text(
                "def f(room):\n    return room.ndb.distance_pairs\n", encoding="utf-8")
            (root / "world" / "stamped.py").write_text(
                "def g(body):\n    return getattr(body.ndb, 'distance_moved')\n",
                encoding="utf-8")
            (root / "world" / "asks.py").write_text(
                "from world import distance\n\n\ndef h(a, b):\n"
                "    return distance.between(a, b)\n", encoding="utf-8")
            self.assertEqual(names_in_production({TABLE, STAMP}, root),
                             {"world/planted.py", "world/stamped.py"})

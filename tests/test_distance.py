"""
Unit tests for `world/distance.py`. Projectiles Decomposition, Task PJ-T7
(the Combat Design's §4.19: PJ2 (2), (3), PJ6 (5); the decomposition's
PJD3 (3) and PJD5).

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
from world.seeding import find_seeded, seed_world

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRODUCTION = ("commands", "server", "typeclasses", "web", "world")
ATTRIBUTE = "start_distance"
ALLOWED = frozenset({"world/distance.py", "world/seeding.py", "world/seed_data.py"})
WARN = "world.distance.logger.log_warn"

DEN = "alpha.room.den"
HOLLOW = "alpha.room.hollow"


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
    """The Attribute is named in three files only (PJ2 (4), PJD5)."""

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

"""
Tests for world/magic_points.py (Hearth Magic MH-T1; MG3, MG4, MHD1).

Each class presses one bug:

    TestNothingStored     a body that never cast made to need a backfill
    TestReturn            MG4's table: a rate that depends on POW, bedding's
                          rate on the bare ground, full a second too early
    TestTheSum            the part of a point lost each time it is reckoned
    TestReading           a reading that writes
    TestTake              refused at the edge, or taken past it; a refusal
                          that writes
    TestGiveBack          points past the ceiling
    TestSettle            the hours awake counted twice
    TestSlept             the hours slept added to the same hours awake
    TestSecondsToFull     rounded down, so that whoever waits wakes too early
    TestPower             the ceiling stored; a record written over as POW falls
    TestFaultyRecord      a fault that empties a body, or that nobody hears of
    TestClock             a clock that runs backwards taking points
    TestNoPower           a division by nothing; a record lost with the POW
    TestSource            a second writer, and an import of what reads this

Numbers are written out by hand, never read back from the module. The clock is
game seconds, four to a real one; what sleep at the keyboard hands over is
twelve times those.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_magic_points
"""

import ast
import pathlib
from unittest import TestCase, mock

from evennia.utils.test_resources import EvenniaTest

from world import magic_points

ROOT = pathlib.Path(__file__).resolve().parent.parent

HOUR = 3600
START = 1_000_000
POWERS = (8, 12, 18)
# Parts to a point (MHD1).
PARTS = 43200


class _Base(EvenniaTest):
    """char1 with POW 12 and a clock that the test moves."""

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        self.now = START
        patcher = mock.patch(
            "world.gametime_utils.get_absolute_gametime", side_effect=lambda: self.now)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.body = self.char1
        self.power(12)

    def power(self, value):
        self.body.stats.get("pow").base = value

    def record(self):
        stored = self.body.attributes.get("magic_points")
        return None if stored is None else dict(stored)

    def empty(self):
        """Take all there is, from a body that is full."""
        self.body.attributes.remove("magic_points")
        self.assertTrue(magic_points.take(self.body, magic_points.ceiling(self.body)))
        self.assertEqual(magic_points.points(self.body), 0)


class TestNothingStored(_Base):

    def test_no_record_is_full(self):
        self.assertIsNone(self.record())
        self.assertEqual(magic_points.ceiling(self.body), 12)
        self.assertEqual(magic_points.points(self.body), 12)
        self.assertEqual(magic_points.seconds_to_full(self.body), 0)

    def test_whole_numbers_though_the_trait_gives_a_float(self):
        self.assertIsInstance(self.body.stats.get("pow").value, float)
        self.assertIsInstance(magic_points.ceiling(self.body), int)
        self.assertIsInstance(magic_points.points(self.body), int)

    def test_settling_sleeping_and_giving_store_nothing_on_a_full_body(self):
        magic_points.settle(self.body)
        magic_points.slept(self.body, HOUR, True)
        magic_points.give_back(self.body, 3)
        self.assertIsNone(self.record())


class TestReturn(_Base):
    """MG4's table, in real minutes from empty to full, whatever the POW."""

    def asleep(self, real_minutes, speed, bedded):
        for power in POWERS:
            with self.subTest(power=power):
                self.power(power)
                seconds = int(real_minutes * 60 * 4 * speed)
                self.empty()
                magic_points.slept(self.body, seconds - 1, bedded)
                self.assertEqual(magic_points.points(self.body), power - 1)
                magic_points.slept(self.body, 1, bedded)
                self.assertEqual(magic_points.points(self.body), power)
                self.assertIsNone(self.record())

    def test_on_bedding_at_the_keyboard(self):
        self.asleep(7.5, 12, True)

    def test_on_the_ground_at_the_keyboard(self):
        self.asleep(15, 12, False)

    def test_on_bedding_away(self):
        self.asleep(90, 1, True)

    def test_on_the_ground_away(self):
        self.asleep(180, 1, False)

    def test_awake(self):
        for power in POWERS:
            with self.subTest(power=power):
                self.power(power)
                self.empty()
                self.now += 180 * 60 * 4 - 1
                self.assertEqual(magic_points.points(self.body), power - 1)
                self.now += 1
                self.assertEqual(magic_points.points(self.body), power)

    def test_the_first_point_awake_is_an_hour_at_twelve(self):
        self.empty()
        self.now += HOUR - 1
        self.assertEqual(magic_points.points(self.body), 0)
        self.now += 1
        self.assertEqual(magic_points.points(self.body), 1)


class TestTheSum(_Base):

    def test_awake_once_and_a_thousand_times(self):
        self.empty()
        for _ in range(1000):
            self.now += 7
            magic_points.settle(self.body)
        self.assertEqual(self.record(), {"left": 7000 * 12, "at": START + 7000})

    def test_asleep_once_and_a_thousand_times(self):
        self.empty()
        for _ in range(1000):
            magic_points.slept(self.body, 7, True)
        many = self.record()
        self.empty()
        magic_points.slept(self.body, 7000, True)
        self.assertEqual(self.record(), many)
        self.assertEqual(many["left"], 7000 * 2 * 12)


class TestReading(_Base):

    def test_a_reading_writes_nothing(self):
        self.empty()
        before = self.record()
        self.now += 5 * HOUR
        self.assertEqual(magic_points.points(self.body), 5)
        magic_points.ceiling(self.body)
        magic_points.seconds_to_full(self.body, True)
        self.assertEqual(self.record(), before)

    def test_a_reading_leaves_the_record_of_a_body_that_has_filled(self):
        self.empty()
        before = self.record()
        self.now += 100 * HOUR
        self.assertEqual(magic_points.points(self.body), 12)
        self.assertEqual(self.record(), before)


class TestTake(_Base):

    def test_it_is_stored_in_parts_with_the_second(self):
        self.assertTrue(magic_points.take(self.body, 5))
        self.assertEqual(self.record(), {"left": 7 * PARTS, "at": START})
        self.assertEqual(magic_points.points(self.body), 7)

    def test_all_there_is(self):
        self.assertTrue(magic_points.take(self.body, 12))
        self.assertEqual(magic_points.points(self.body), 0)

    def test_one_more_than_there_is_is_refused_and_writes_nothing(self):
        self.assertFalse(magic_points.take(self.body, 13))
        self.assertIsNone(self.record())
        magic_points.take(self.body, 5)
        before = self.record()
        self.now += 60
        self.assertFalse(magic_points.take(self.body, 8))
        self.assertEqual(self.record(), before)

    def test_what_has_come_back_can_be_taken_and_its_part_is_kept(self):
        self.empty()
        self.now += HOUR - 1
        self.assertFalse(magic_points.take(self.body, 1))
        self.now += 2
        self.assertTrue(magic_points.take(self.body, 1))
        self.assertEqual(self.record(), {"left": 12, "at": START + HOUR + 1})

    def test_nothing_taken_is_granted_and_writes_nothing(self):
        self.assertTrue(magic_points.take(self.body, 0))
        self.assertIsNone(self.record())

    def test_less_than_nothing_is_a_fault_in_the_caller(self):
        self.empty()
        with self.assertRaises(ValueError):
            magic_points.take(self.body, -3)
        self.assertEqual(magic_points.points(self.body), 0)


class TestGiveBack(_Base):

    def test_what_was_taken(self):
        magic_points.take(self.body, 5)
        magic_points.give_back(self.body, 2)
        self.assertEqual(magic_points.points(self.body), 9)

    def test_to_the_ceiling_takes_the_record_off(self):
        magic_points.take(self.body, 5)
        magic_points.give_back(self.body, 5)
        self.assertIsNone(self.record())

    def test_never_past_the_ceiling(self):
        magic_points.take(self.body, 2)
        magic_points.give_back(self.body, 50)
        self.assertIsNone(self.record())
        self.assertEqual(magic_points.points(self.body), 12)

    def test_the_hours_since_are_kept(self):
        self.empty()
        self.now += HOUR
        magic_points.give_back(self.body, 1)
        self.assertEqual(self.record(), {"left": 2 * PARTS, "at": START + HOUR})

    def test_less_than_nothing_is_a_fault_in_the_caller(self):
        with self.assertRaises(ValueError):
            magic_points.give_back(self.body, -1)
        self.assertEqual(magic_points.points(self.body), 12)


class TestSettle(_Base):

    def test_twice_in_one_second_is_once(self):
        self.empty()
        self.now += 3 * HOUR
        magic_points.settle(self.body)
        magic_points.settle(self.body)
        self.assertEqual(self.record(), {"left": 3 * PARTS, "at": START + 3 * HOUR})

    def test_a_body_that_has_filled_loses_its_record(self):
        self.empty()
        self.now += 12 * HOUR
        magic_points.settle(self.body)
        self.assertIsNone(self.record())


class TestSlept(_Base):

    def test_the_hours_slept_stand_for_the_hours_passed(self):
        self.empty()
        # Away for two hours on the ground: two points, and not four.
        self.now += 2 * HOUR
        magic_points.slept(self.body, 2 * HOUR, False)
        self.assertEqual(self.record(), {"left": 2 * PARTS, "at": START + 2 * HOUR})

    def test_awake_then_asleep(self):
        self.empty()
        self.now += 2 * HOUR
        magic_points.settle(self.body)
        # Ten real seconds at the keyboard: 40 game seconds, 480 of the book's.
        self.now += 40
        magic_points.slept(self.body, 480, True)
        self.assertEqual(self.record()["left"], 2 * PARTS + 480 * 2 * 12)

    def test_no_time_slept_gives_nothing(self):
        self.empty()
        magic_points.slept(self.body, 0, True)
        magic_points.slept(self.body, -HOUR, True)
        self.assertEqual(self.record(), {"left": 0, "at": START})

    def test_a_part_of_a_second_leaves_a_record_that_can_be_read(self):
        self.empty()
        magic_points.slept(self.body, 1800.5, False)
        self.assertIsInstance(self.record()["left"], int)
        self.assertEqual(magic_points.points(self.body), 0)


class TestSecondsToFull(_Base):

    def test_from_empty_at_either_rate(self):
        for power in POWERS:
            with self.subTest(power=power):
                self.power(power)
                self.empty()
                self.assertEqual(magic_points.seconds_to_full(self.body), 12 * HOUR)
                self.assertEqual(magic_points.seconds_to_full(self.body, True), 6 * HOUR)

    def test_what_has_come_back_is_counted(self):
        self.empty()
        self.now += 4 * HOUR
        self.assertEqual(magic_points.seconds_to_full(self.body), 8 * HOUR)
        self.assertEqual(magic_points.seconds_to_full(self.body, True), 4 * HOUR)

    def test_it_is_rounded_up_and_is_enough(self):
        self.empty()
        self.now += 1
        magic_points.settle(self.body)
        wait = magic_points.seconds_to_full(self.body, True)
        self.assertEqual(wait, 6 * HOUR)
        magic_points.slept(self.body, wait - 1, True)
        self.assertEqual(magic_points.points(self.body), 11)
        magic_points.slept(self.body, 1, True)
        self.assertEqual(magic_points.points(self.body), 12)


class TestPower(_Base):

    def test_the_ceiling_is_read_each_time(self):
        self.assertEqual(magic_points.ceiling(self.body), 12)
        self.power(8)
        self.assertEqual(magic_points.ceiling(self.body), 8)
        self.assertEqual(magic_points.points(self.body), 8)

    def test_a_modifier_counts(self):
        self.body.stats.get("pow").mod = -4
        self.assertEqual(magic_points.ceiling(self.body), 8)

    def test_it_falls_and_rises_and_the_record_stands(self):
        magic_points.take(self.body, 1)
        before = self.record()
        self.power(8)
        self.assertEqual(magic_points.points(self.body), 8)
        self.assertEqual(magic_points.seconds_to_full(self.body), 0)
        self.assertFalse(magic_points.take(self.body, 9))
        self.assertEqual(self.record(), before)
        self.power(12)
        self.assertEqual(magic_points.points(self.body), 11)

    def test_after_a_fall_it_is_taken_from_what_the_ceiling_holds(self):
        magic_points.take(self.body, 1)
        self.power(8)
        self.assertTrue(magic_points.take(self.body, 3))
        self.assertEqual(magic_points.points(self.body), 5)

    def test_the_time_since_is_counted_by_the_power_there_is(self):
        self.empty()
        self.now += 6 * HOUR
        self.power(18)
        self.assertEqual(magic_points.points(self.body), 9)


class TestFaultyRecord(_Base):

    FAULTS = (
        "nonsense", 7, {}, {"left": 0}, {"at": START}, {"left": None, "at": START},
        {"left": 1.5, "at": START}, {"left": -1, "at": START}, {"left": 0, "at": "then"},
    )

    def test_it_reads_as_full_and_is_logged(self):
        for fault in self.FAULTS:
            with self.subTest(fault=fault):
                self.body.attributes.add("magic_points", fault)
                with mock.patch("world.magic_points.logger.log_err") as log:
                    self.assertEqual(magic_points.points(self.body), 12)
                log.assert_called_once()
                self.assertIn(self.body.dbref, log.call_args.args[0])
                # A reading writes nothing, here too.
                self.assertTrue(self.body.attributes.has("magic_points"))

    @mock.patch("world.magic_points.logger.log_err")
    def test_the_next_writing_mends_it(self, _log):
        for fault in self.FAULTS:
            with self.subTest(fault=fault):
                self.body.attributes.add("magic_points", fault)
                magic_points.settle(self.body)
                self.assertFalse(self.body.attributes.has("magic_points"))
                self.body.attributes.add("magic_points", fault)
                magic_points.slept(self.body, 1, True)
                self.assertFalse(self.body.attributes.has("magic_points"))
                self.body.attributes.add("magic_points", fault)
                self.assertTrue(magic_points.take(self.body, 2))
                self.assertEqual(self.record(), {"left": 10 * PARTS, "at": START})

    def test_a_good_record_and_none_are_not_logged(self):
        with mock.patch("world.magic_points.logger.log_err") as log:
            magic_points.points(self.body)
            self.empty()
            magic_points.settle(self.body)
        log.assert_not_called()


class TestClock(_Base):

    def test_backwards_it_gives_nothing_and_takes_nothing(self):
        magic_points.take(self.body, 5)
        self.now -= 240
        self.assertEqual(magic_points.points(self.body), 7)
        self.assertEqual(magic_points.seconds_to_full(self.body), 5 * HOUR)

    def test_the_next_writing_counts_on_from_there(self):
        magic_points.take(self.body, 5)
        self.now -= 240
        magic_points.settle(self.body)
        self.assertEqual(self.record(), {"left": 7 * PARTS, "at": START - 240})
        self.now += HOUR
        self.assertEqual(magic_points.points(self.body), 8)


class TestNoPower(_Base):

    def nothing_to_give(self):
        self.assertEqual(magic_points.ceiling(self.body), 0)
        self.assertEqual(magic_points.points(self.body), 0)
        self.assertEqual(magic_points.seconds_to_full(self.body), 0)
        self.assertEqual(magic_points.seconds_to_full(self.body, True), 0)
        self.assertFalse(magic_points.take(self.body, 1))
        before = self.record()
        magic_points.settle(self.body)
        magic_points.slept(self.body, HOUR, True)
        magic_points.give_back(self.body, 1)
        self.assertEqual(self.record(), before)

    def test_a_body_without_the_trait(self):
        self.body.stats.remove("pow")
        self.nothing_to_give()

    def test_a_power_of_nothing_and_under_it(self):
        for power in (0, -2):
            with self.subTest(power=power):
                self.power(power)
                self.nothing_to_give()

    def test_the_record_stands_until_the_power_is_back(self):
        self.empty()
        self.power(0)
        self.nothing_to_give()
        self.power(12)
        self.assertEqual(magic_points.points(self.body), 0)


class TestSource(TestCase):

    def test_it_imports_nothing_that_reads_it(self):
        tree = ast.parse((ROOT / "world" / "magic_points.py").read_text(encoding="utf-8"))
        taken = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                taken |= {alias.name for alias in node.names}
            elif isinstance(node, ast.ImportFrom):
                taken |= {f"{node.module}.{alias.name}" for alias in node.names}
        self.assertEqual(taken, {
            "collections.abc.Mapping", "evennia.utils.logger", "world.gametime_utils"})

    def test_it_is_the_one_that_touches_the_attribute(self):
        found = set()
        for top in ("commands", "typeclasses", "world", "server", "web"):
            for path in (ROOT / top).rglob("*.py"):
                # Its contents are nobody's to read, a test's neither.
                if path.name != "secret_settings.py" and _touches(path):
                    found.add(path.relative_to(ROOT).as_posix())
        self.assertEqual(found, {"world/magic_points.py"})


def _touches(path):
    """Whether the source asks `.db.magic_points` or `.attributes.x("magic_points")`."""
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if (isinstance(node, ast.Attribute) and node.attr == "magic_points"
                and isinstance(node.value, ast.Attribute) and node.value.attr == "db"):
            return True
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Attribute)
                and node.func.value.attr == "attributes"
                and any(isinstance(arg, ast.Constant) and arg.value == "magic_points"
                        for arg in node.args)):
            return True
    return False

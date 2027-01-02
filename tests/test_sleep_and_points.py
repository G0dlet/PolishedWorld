"""
Tests for what sleep does with Magic Points (Hearth Magic MH-T2, MHD2; MG4,
MG5). `tests/test_magic_points.py` has the points by themselves, and
`tests/test_sleeping.py` and `tests/test_night_away.py` the sleep of a body
that has them all.

Each class presses one bug:

    TestAReason       a body with nothing left that is told it is not tired; a
                      full one that may lie down for nothing
    TestHowLong       a sleep that ends before the points are back, or long
                      after; the twelve times applied twice, or not at all
    TestTheSum        the hours awake lost as the sleep begins, and hours given
                      again at each reckoning
    TestHowItEnds     a way out of a sleep that loses what was slept
    TestAway          the keyboard's rate for one who is away, hours counted
                      twice at the log-out
    TestAfterAReload  points lost with the slot
    TestAFall         a fallen body held down for its points
    TestARest         a rest that gives points as sleep does
    TestWhatIsSaid    a line or a place in the log for the points (OQ-MH1)
    TestFaults        a fault in the points that keeps a body asleep, or from
                      its sleep

Numbers are written out by hand. At POW 12 a point is 37.5 real seconds asleep
on bedding and 75 on the ground; away, a real hour is 8 points on bedding and 4
on the ground, and awake it is 4. The clock and the fixture are
`tests/test_sleeping.py`'s.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleep_and_points
"""

from unittest import mock

from commands.consumption_commands import CmdRest, CmdSleep, CmdWake
from server.conf import at_server_startstop
from tests.test_night_away import LINES, AwayBase
from tests.test_sleeping import HOUR, MINUTE
from tests.test_work_command import captured_messages
from world import magic_points, sleep, timed_actions, wounds

PARTS = 43200           # of a point (MHD1)
RESTED = "You wake, and get to your feet. You are rested."
STIFF = "You wake, and get to your feet. The ground has left you stiff."
GROUND_NO_MORE = ("The bare ground will do no more for you. What weariness is left "
                  "wants bedding under it.")


class PointsBase(AwayBase):
    """char1 with POW 12, all its points, and nothing else to sleep for."""

    def setUp(self):
        super().setUp()
        self.power(12)
        self.body(100)

    def power(self, value):
        self.char1.stats.get("pow").base = value

    def spend(self, points=None):
        """Take `points`, or all there are."""
        if points is None:
            points = magic_points.points(self.char1)
        self.assertTrue(magic_points.take(self.char1, points))

    def points(self):
        return magic_points.points(self.char1)

    def parts(self):
        """What is stored, in parts of a point; None for a full body."""
        stored = self.char1.attributes.get("magic_points")
        return None if stored is None else stored["left"]

    def cut_off(self):
        """What a reload and a crash both do to the slot."""
        self.char1.ndb.timed_action = None
        self.world.queue.clear()


class TestAReason(PointsBase):

    def refused(self, line):
        self.call(CmdSleep(), "", line, caller=self.char1)
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_rested_and_empty_on_bedding(self):
        self.spend()
        said = self.lie_down(100)
        self.assertIn("You lie down and pull the quiet over you.", said)

    def test_rested_and_empty_on_the_ground(self):
        for gauge in (80, 90, 100):
            with self.subTest(gauge=gauge):
                self.char1.attributes.remove("magic_points")
                self.spend()
                said = self.lie_down(gauge, bedded=False)
                self.assertIn("You lie down on the bare ground and wait for sleep.", said)
                sleep.get_up(self.char1)

    def test_one_that_lacks_the_last_of_a_point(self):
        self.spend(1)
        self.world.real += 15 * MINUTE - 1
        self.assertEqual(self.points(), 11)
        self.lie_down(100)

    def test_a_full_body_reads_what_it_did(self):
        self.body(100)
        self.refused("You are not tired.")
        self.body(100, bedded=False)
        self.refused("You are not tired.")
        self.body(90, bedded=False)
        self.refused(GROUND_NO_MORE)

    def test_one_that_is_full_again_has_no_reason(self):
        self.spend()
        self.world.real += 3 * HOUR
        self.refused("You are not tired.")

    def test_a_body_without_power_has_none(self):
        self.spend()
        self.power(0)
        self.refused("You are not tired.")


class TestHowLong(PointsBase):
    """Real minutes until the body wakes by itself."""

    def asleep(self, gauge, hours_awake, bedded, spent=True):
        self.char1.attributes.remove("magic_points")
        if spent:
            self.spend()
        self.lie_down(gauge, hours_awake, bedded)
        minutes = self.minutes_to_waking()
        self.assertIsNone(self.parts())
        self.assertEqual(self.points(), magic_points.ceiling(self.char1))
        return minutes

    def test_from_empty_to_full(self):
        for power in (8, 12, 18):
            with self.subTest(power=power):
                self.power(power)
                self.assertEqual(self.asleep(100, 0, True), 7.5)
                self.assertEqual(self.asleep(100, 0, False), 15)

    def test_until_the_last_of_them_is_mended(self):
        self.assertEqual(self.asleep(90, 0, True), 7.5)         # the points
        self.assertEqual(self.asleep(0, 0, True), 12.5)         # the gauge
        self.assertEqual(self.asleep(100, 20, True), 10)        # the day
        self.assertEqual(self.asleep(40, 0, False), 15)         # the points
        self.assertEqual(self.asleep(0, 0, False), 20)          # the gauge

    def test_one_point_and_not_to_the_next_half_minute(self):
        for bedded, seconds in ((True, 38), (False, 75)):
            with self.subTest(bedded=bedded):
                self.char1.attributes.remove("magic_points")
                self.spend(1)
                self.lie_down(100, bedded=bedded)
                self.assertEqual(round(self.minutes_to_waking() * MINUTE), seconds)

    def test_a_step_is_half_a_minute(self):
        self.spend()
        with mock.patch("world.sleep.reckon", side_effect=sleep.reckon) as reckon:
            self.lie_down(100)
            self.minutes_to_waking()
        self.assertEqual(reckon.call_count, 15 + 1)     # the waking reckons too

    def test_a_full_body_sleeps_as_before(self):
        self.assertEqual(self.asleep(90, 0, True, spent=False), 1.25)
        self.assertEqual(self.asleep(40, 0, False, spent=False), 10)
        self.assertEqual(self.asleep(100, 20, True, spent=False), 10)

    def test_a_body_without_power_sleeps_as_before(self):
        self.spend()
        kept = self.parts()
        self.power(0)
        self.lie_down(90)
        self.assertEqual(self.minutes_to_waking(), 1.25)
        self.assertEqual(self.parts(), kept)


class TestTheSum(PointsBase):

    def test_they_come_by_the_half_minute(self):
        for bedded, parts in ((True, 34560), (False, 17280)):
            with self.subTest(bedded=bedded):
                self.char1.attributes.remove("magic_points")
                self.spend()
                self.lie_down(100, bedded=bedded)
                for step in (1, 2, 3):
                    self.world.run(30)
                    self.assertEqual(self.parts(), step * parts)
                sleep.get_up(self.char1)

    def test_the_hours_awake_before_it_are_kept(self):
        self.spend()
        self.world.real += 1.5 * HOUR           # 6 points
        self.lie_down(100)
        self.assertEqual(self.points(), 6)
        self.world.run(75)                      # 2 more
        sleep.get_up(self.char1)
        self.assertEqual(self.parts(), 8 * PARTS)

    def test_reckoned_once_or_often_it_is_the_same(self):
        self.spend()
        self.lie_down(100)
        for _count in range(75):
            self.world.run(1)
            sleep.reckon(self.char1)
        self.assertEqual(self.parts(), 2 * PARTS)

    def test_a_clock_that_runs_backwards_takes_nothing(self):
        self.spend()
        self.lie_down(100)
        self.world.run(60)
        before = self.parts()
        self.world.moved -= 200
        sleep.reckon(self.char1)
        self.assertEqual(self.parts(), before)
        self.world.run(30)
        self.assertEqual(self.parts(), before + 34560)

    def test_awake_again_they_come_as_to_anyone_awake(self):
        self.spend()
        self.lie_down(100)
        self.world.run(75)
        sleep.get_up(self.char1)
        self.world.run(HOUR)
        self.assertEqual(self.points(), 2 + 4)


class TestHowItEnds(PointsBase):
    """Each way out gives all that was slept: 225 seconds are 6 points."""

    def setUp(self):
        super().setUp()
        self.spend()
        self.lie_down(100)
        self.world.run(200)
        self.world.real += 25                   # what no call has reckoned yet

    def given(self):
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertEqual(self.parts(), 6 * PARTS)

    def test_by_its_own_word(self):
        self.call(CmdWake(), "", caller=self.char1)
        self.given()

    def test_by_danger(self):
        sleep.startle(self.char1)
        self.given()

    def test_by_a_teleport(self):
        self.char1.move_to(self.room2, quiet=True, move_type="teleport")
        self.given()

    def test_by_a_wound(self):
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        self.given()
        self.world.real += 15 * MINUTE          # senseless is not asleep
        self.assertEqual(self.points(), 7)

    def test_by_death_which_gives_and_takes_nothing(self):
        self.char1.at_character_death()
        self.given()


class TestAway(PointsBase):

    def after(self, game_hours, bedded):
        """The points of an empty body that was away so long."""
        self.char1.attributes.remove("magic_points")
        self.body(100, 0, bedded)
        self.spend()
        self.away(game_hours)
        return self.points()

    def test_on_bedding(self):
        self.assertEqual(self.after(1, True), 2)
        self.assertEqual(self.after(5, True), 10)
        self.assertEqual(self.after(6, True), 12)
        self.assertEqual(self.after(168, True), 12)

    def test_on_the_ground(self):
        self.assertEqual(self.after(1, False), 1)
        self.assertEqual(self.after(11, False), 11)
        self.assertEqual(self.after(12, False), 12)

    def test_the_hours_awake_before_it_are_kept(self):
        self.spend()
        self.world.real += 1.5 * HOUR           # 6 points
        self.away(1)
        self.assertEqual(self.points(), 8)

    def test_out_of_a_sleep_for_ten_seconds(self):
        self.spend()
        self.lie_down(100)
        self.world.run(75)                      # 2 points
        self.away(40 / HOUR)
        self.assertEqual(self.parts(), 2 * PARTS + 40 * 24)

    def test_out_of_a_sleep_for_two_hours(self):
        self.spend()
        self.lie_down(100, bedded=False)
        self.world.run(75)                      # 1 point
        self.away(8)
        self.assertEqual(self.parts(), 9 * PARTS)

    def test_what_a_crash_left(self):
        self.spend()
        self.lie_down(100)
        self.world.run(60)
        before = self.parts()
        self.char1.sessions.remove(self.session)
        self.session.puppet = self.session.puid = None
        self.cut_off()
        self.world.run(HOUR)
        self.log_in()
        self.assertEqual(self.parts(), before + 8 * PARTS)

    def test_held_by_a_wound(self):
        """No sleep while it bleeds; one on bedding when the hold ends."""
        self.spend()
        self.char1.db.wound_clocks = {"right leg": wounds._now() + 10 ** 6}
        self.log_out()
        self.world.run(HOUR)
        self.assertEqual(self.points(), 4)
        wounds.stop_clock(self.char1, "right leg")
        self.assertTrue(self.char1.is_statue)
        self.world.run(HOUR / 2)
        self.log_in()
        self.assertEqual(self.parts(), 8 * PARTS)


class TestAfterAReload(PointsBase):

    def test_it_sleeps_on_until_they_are_back(self):
        self.spend()
        self.lie_down(100)
        self.world.run(100)
        self.cut_off()
        at_server_startstop.at_server_reload_start()
        self.assertEqual(timed_actions.is_busy(self.char1).key, "sleep")
        self.world.run(125)
        sleep.reckon(self.char1)
        self.assertEqual(self.parts(), 6 * PARTS)
        left = self.minutes_to_waking() * MINUTE
        self.assertGreaterEqual(left, 225)
        self.assertLessEqual(left, 225 + 30)
        self.assertIsNone(self.parts())


class TestAFall(PointsBase):

    def test_it_is_let_go_as_soon_and_sleeps_on(self):
        for bedded, seconds in ((False, 15), (True, 8)):
            with self.subTest(bedded=bedded):
                self.char1.attributes.remove("magic_points")
                self.spend()
                self.body(0, 20, bedded)
                self.char1.collapse()
                self.world.run(seconds - 1)
                self.assertTrue(self.char1.db.collapsed)
                self.world.run(1)
                self.assertFalse(self.char1.attributes.has("collapsed"))
                self.assertEqual(self.parts(), seconds * 48 * (24 if bedded else 12))
                self.assertTrue(sleep.is_asleep(self.char1))
                sleep.get_up(self.char1)


class TestARest(PointsBase):

    def test_it_gives_as_being_awake(self):
        self.spend()
        self.body(20)
        with mock.patch("typeclasses.characters.delay", side_effect=self.world.delay):
            self.call(CmdRest(), "", caller=self.char1)
            self.world.run(15 * MINUTE)
        self.assertEqual(self.gauge.current, 80)
        self.assertEqual(self.points(), 1)


class TestWhatIsSaid(PointsBase):
    """Nothing of points: the lines are of tiredness (OQ-MH1)."""

    def woken(self, bedded, seconds):
        self.char1.attributes.remove("magic_points")
        self.spend()
        self.lie_down(100, bedded=bedded)
        self.world.run(seconds)
        seen = self.call(CmdWake(), "", caller=self.char1).split("\n")
        self.assertLess(self.points(), 12)
        return [line for line in seen if line.startswith("You ")]

    def test_rested_and_got_up_before_they_are_back(self):
        self.assertEqual(self.woken(True, 60), [RESTED])
        self.assertEqual(self.woken(False, 60), [STIFF])

    def test_a_waking_by_itself(self):
        self.spend()
        self.lie_down(100)
        with captured_messages(self.char1) as seen:
            self.minutes_to_waking()
        self.assertEqual([line for line in seen if line.startswith("You ")], [RESTED])

    def test_time_away_that_gave_nothing_else(self):
        self.spend()
        with captured_messages(self.char1) as seen:
            self.away(2)
        self.assertEqual(self.points(), 4)
        self.assertEqual([line for line in seen if line in LINES], [])
        self.assertEqual(self.log_lines(), [])

    def test_the_log_has_the_line_it_had(self):
        self.spend()
        self.lie_down(100)
        self.minutes_to_waking()
        line, = self.log_lines()
        self.assertEqual((line["hours"], line["before"], line["after"]), (6.0, 100, 100))
        self.assertFalse([key for key in line if "point" in key or "magic" in key])


class TestFaults(PointsBase):

    def faulty(self, *names):
        """Each of these of `world.magic_points` raises; the log's stand-in."""
        for name in names:
            patcher = mock.patch(f"world.magic_points.{name}", side_effect=RuntimeError("no"))
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch("world.sleep.logger.log_trace")
        self.addCleanup(patcher.stop)
        return patcher.start()

    def test_the_sleep_is_as_that_of_a_full_body(self):
        self.spend()
        log_trace = self.faulty("ceiling")
        self.lie_down(90)
        self.assertEqual(self.minutes_to_waking(), 1.25)
        self.assertEqual(self.gauge.current, 100)
        self.assertTrue(log_trace.called)

    def test_it_is_no_reason_to_lie_down(self):
        self.spend()
        log_trace = self.faulty("ceiling")
        self.call(CmdSleep(), "", "You are not tired.", caller=self.char1)
        self.assertTrue(log_trace.called)

    def test_it_keeps_nobody_from_waking(self):
        for name in ("settle", "slept", "seconds_to_full"):
            with self.subTest(name=name):
                self.char1.attributes.remove("magic_points")
                self.spend(1)
                with mock.patch(f"world.magic_points.{name}", side_effect=RuntimeError("no")), \
                        mock.patch("world.sleep.logger.log_trace") as log_trace:
                    self.lie_down(90)
                    self.minutes_to_waking()
                self.assertTrue(log_trace.called)
                self.assertEqual(self.gauge.current, 100)

    def test_it_stops_no_log_out_and_no_log_in(self):
        self.body(40)
        self.spend()
        log_trace = self.faulty("ceiling")      # the hooks log through it too
        self.away(1)
        self.assertEqual({call.args[0] for call in log_trace.call_args_list},
                         {f"sleep: the Magic Points of {self.char1.dbref} are passed over"})
        self.assertEqual(self.gauge.current, 50)

    def test_a_record_that_cannot_be_read_is_mended(self):
        self.char1.attributes.add("magic_points", "twelve")
        with mock.patch("world.magic_points.logger.log_err") as log_err:
            self.lie_down(90)
            self.assertEqual(self.minutes_to_waking(), 1.25)
        self.assertTrue(log_err.called)
        self.assertFalse(self.char1.attributes.has("magic_points"))

"""
Tests for `sleep` and `wake` (Sleep and Bedroll NI-T3, NID2): a player lies
down, sleeps and gets up. `tests/test_sleep.py` has the rates and the bedding.

Each class presses one bug:

    TestLyingDown      a sleep that is no command, leaves no record, or says
                       one thing on bedding and the same on the ground
    TestRefused        a sleep with nothing to gain, or begun on top of
                       something else; a second `sleep` that ends the first
    TestTheSum         points from a count of calls and not from the stamp, a
                       part of a point lost at each reckoning, a sleep that
                       lowers the body, a waking that comes too early or late
    TestTheClock       a nap that buys more than its own length, a night that
                       leaves the day running
    TestWake           `wake` that ends nothing, or ends one's own sleep when
                       it was given somebody else's name
    TestInterrupted    a slot that is emptied under a body that sleeps on
    TestReload         a sleep that stops, or begins again, at a reload
    TestSurvivalTick   the day running on in sleep, an awake test or a fall
    TestLoggingOut     a body that sleeps at the keyboard's rate with nobody
                       at the keyboard
    TestTheRecord      bedding asked about twice, a faulty record that holds a
                       body for good, a second writer of `db.sleep`
    TestTheLog         a sleep that leaves no line, or two

THE CLOCK IS ONE
----------------
`_World` is the reactor and the game's clock at once: `run(seconds)` passes
real seconds, calls what was due in its order, and the game's clock reads four
times as many, in whole seconds, as `world.gametime_utils` gives them. The
figures are written by hand from the decomposition's §4, 3.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleeping
"""

import ast
import json
import os
import pathlib
import tempfile
from unittest import mock

from django.test import SimpleTestCase, override_settings
from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdRest, CmdSleep, CmdWake
from commands.default_cmdsets import CharacterCmdSet
from commands.fight_commands import CmdStop
from server.conf import at_server_startstop
from tests.names_fixture import describe
from tests.test_work_command import captured_messages
from world import activity_log, fatigue, sleep, survival_ticker, timed_actions, wounds

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRODUCTION = ("commands", "server", "typeclasses", "web", "world")
SEEN = "A weathered woman"   # char1 as char2 reads it at the start of a line
MINUTE = 60
HOUR = 3600
BEGAN = 50_000_000           # the game's clock when each test begins


class _World:
    """The reactor and the game's clock, driven by hand."""

    def __init__(self):
        self.real = 0.0
        self.moved = 0
        self.queue = []

    def delay(self, seconds, callback, *args, **kwargs):
        self.queue.append((self.real + seconds, callback, args))

    def game(self):
        return BEGAN + self.moved + int(self.real * 4)

    def run(self, seconds):
        end = self.real + seconds
        while True:
            due = [entry for entry in self.queue if entry[0] <= end]
            if not due:
                break
            entry = min(due, key=lambda item: item[0])
            self.queue.remove(entry)
            self.real = max(self.real, entry[0])
            entry[1](*entry[2])
        self.real = end


class SleepTestBase(EvenniaCommandTest):
    """char1 in room1, which is bedded; char2 listens there. room2 is not."""

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)
        self.world = _World()
        for target, stand_in in (
            ("world.timed_actions.delay", self.world.delay),
            ("world.sleep.delay", self.world.delay),
            ("world.gametime_utils.get_absolute_gametime", self.world.game),
        ):
            patcher = mock.patch(target, side_effect=stand_in)
            patcher.start()
            self.addCleanup(patcher.stop)
        logs = tempfile.TemporaryDirectory()
        self.addCleanup(logs.cleanup)
        self.logs = logs.name
        settings = override_settings(LOG_DIR=self.logs)
        settings.enable()
        self.addCleanup(settings.disable)
        self.room1.db.is_bedded = True
        self.gauge = self.char1.traits.get("fatigue")

    def body(self, gauge, hours_awake=0.0, bedded=True):
        """Set the gauge, the clock and the ground to lie on."""
        self.gauge.current = gauge
        self.char1.db.awake_seconds = hours_awake * HOUR
        self.room1.db.is_bedded = bedded

    def lie_down(self, *args, **kwargs):
        if args or kwargs:
            self.body(*args, **kwargs)
        said = self.call(CmdSleep(), "", caller=self.char1)
        self.assertTrue(sleep.is_asleep(self.char1), said)
        return said

    def hours_awake(self):
        return (self.char1.db.awake_seconds or 0) / HOUR

    def log_lines(self):
        path = os.path.join(self.logs, activity_log.FILENAME)
        if not os.path.exists(path):
            return []
        with open(path, encoding="utf-8") as handle:
            lines = [json.loads(line) for line in handle]
        return [line for line in lines if line["kind"] == "sleep"]

    def minutes_to_waking(self):
        """Sleep until the body wakes by itself; real minutes, to a second."""
        seconds = 0
        while sleep.is_asleep(self.char1):
            self.world.run(1)
            seconds += 1
            self.assertLess(seconds, 2 * HOUR, "the body never wakes")
        return seconds / MINUTE


class TestLyingDown(SleepTestBase):

    def test_both_are_commands_of_a_character(self):
        keys = {cmd.key for cmd in CharacterCmdSet()}
        self.assertLessEqual({"sleep", "wake"}, keys)

    def test_on_bedding(self):
        with captured_messages(self.char2) as room:
            said = self.lie_down(40)
        self.assertIn("You lie down and pull the quiet over you.", said)
        self.assertIn(f"{SEEN} lies down to sleep.", "\n".join(room))

    def test_on_the_bare_ground(self):
        said = self.lie_down(40, bedded=False)
        self.assertIn("You lie down on the bare ground and wait for sleep.", said)

    def test_the_slot_and_the_record(self):
        self.lie_down(40, 5)
        slot = timed_actions.is_busy(self.char1)
        self.assertEqual((slot.key, slot.label), ("sleep", "asleep"))
        self.assertEqual(
            dict(self.char1.db.sleep),
            {"away": False, "at": BEGAN, "seconds": 0, "bedded": True,
             "bedding": self.room1, "before": 40, "collapsed": False})

    def test_the_bare_ground_is_kept_as_no_bedding(self):
        self.lie_down(40, bedded=False)
        self.assertIs(self.char1.db.sleep["bedded"], False)
        self.assertIsNone(self.char1.db.sleep["bedding"])

    def test_awake_is_not_asleep(self):
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(sleep.slept(self.char1))


class TestRefused(SleepTestBase):

    def refused(self, line):
        self.call(CmdSleep(), "", line, caller=self.char1)
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_fresh_and_hardly_awake(self):
        self.body(100, 0.99)
        self.refused("You are not tired.")
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_fresh_and_an_hour_awake_may(self):
        self.lie_down(100, 1)

    def test_tired_and_hardly_awake_may(self):
        self.lie_down(99, 0)

    def test_the_ground_has_no_more_to_give(self):
        line = ("The bare ground will do no more for you. What weariness is left "
                "wants bedding under it.")
        for gauge in (80, 90):
            self.body(gauge, 0.5, bedded=False)
            self.refused(line)

    def test_fresh_on_the_ground_is_not_told_of_weariness(self):
        self.body(100, 0.5, bedded=False)
        self.refused("You are not tired.")

    def test_at_the_grounds_ceiling_the_day_may_be_slept_off(self):
        self.lie_down(80, 1, bedded=False)

    def test_while_resting(self):
        self.body(40)
        self.call(CmdRest(), "", caller=self.char1)
        self.refused("You are already resting.")
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")

    def test_a_second_sleep_ends_nothing(self):
        # Fresh, so that the refusal of one who is not tired would be wrong.
        self.lie_down(100, 5)
        marker = timed_actions.is_busy(self.char1).marker
        self.char1.db.awake_seconds = 0
        self.call(CmdSleep(), "", "You are already asleep.", caller=self.char1)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_rest_while_asleep_ends_nothing(self):
        self.lie_down(40)
        self.call(CmdRest(), "", "You are asleep. wake gets you up.", caller=self.char1)
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_a_collapsed_body(self):
        # The slot is empty, as a reload leaves it.
        self.body(0)
        self.char1.db.collapsed = True
        self.call(CmdSleep(), "", "You are already lying where you fell.",
                  caller=self.char1)
        self.assertTrue(self.char1.db.collapsed)

    def test_a_senseless_body(self):
        self.body(40)
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        self.refused(wounds.OUT_COLD)

    def test_a_body_with_no_gauge(self):
        self.char1.traits.remove("fatigue")
        self.refused("")
        self.assertIsNone(timed_actions.is_busy(self.char1))


class TestTheSum(SleepTestBase):
    """What is gained is worked out from the stamp (§4, 3)."""

    def test_a_level_on_bedding_is_two_and_a_half_minutes(self):
        self.lie_down(40, 20)
        self.world.run(150)
        self.assertEqual(self.gauge.current, 60)

    def test_a_level_on_the_ground_is_five(self):
        self.lie_down(40, 20, bedded=False)
        self.world.run(150)
        self.assertEqual(self.gauge.current, 50)
        self.world.run(150)
        self.assertEqual(self.gauge.current, 60)

    def test_every_half_minute_the_gauge_has_moved(self):
        self.lie_down(40, 20)
        seen = []
        for _ in range(3):
            self.world.run(30)
            seen.append(self.gauge.current)
        self.assertEqual(seen, [44, 48, 52])

    def test_the_panel_hears_of_it(self):
        self.lie_down(40, 20)
        with mock.patch("world.sleep.client_state.push") as push:
            self.world.run(30)
        push.assert_called_once_with(self.char1, "survival")

    def test_when_it_wakes_by_itself_on_bedding(self):
        # Gauge, hours awake, real minutes: its ceiling and its clock, the last.
        for gauge, awake, minutes in ((0, 24, 12.5), (40, 5, 7.5), (40, 0, 7.5),
                                      (100, 21, 10), (100, 3, 3.75), (80, 7, 8.75)):
            self.lie_down(gauge, awake)
            self.assertAlmostEqual(self.minutes_to_waking(), minutes, delta=0.05,
                                   msg=(gauge, awake))
            self.assertEqual(self.gauge.current, 100, (gauge, awake))
            self.assertEqual(self.char1.db.awake_seconds, 0, (gauge, awake))

    def test_when_it_wakes_by_itself_on_the_ground(self):
        for gauge, awake, minutes, after in ((0, 24, 20, 80), (40, 5, 10, 80),
                                             (80, 21, 10, 80), (100, 21, 10, 100)):
            self.lie_down(gauge, awake, bedded=False)
            self.assertAlmostEqual(self.minutes_to_waking(), minutes, delta=0.05,
                                   msg=(gauge, awake))
            self.assertEqual(self.gauge.current, after, (gauge, awake))
            self.assertEqual(self.char1.db.awake_seconds, 0, (gauge, awake))

    def test_it_says_so_and_stands_up(self):
        self.lie_down(99)
        with captured_messages(self.char1) as seen, captured_messages(self.char2) as room:
            self.minutes_to_waking()
        self.assertEqual([line for line in seen if "You" in line],
                         ["You wake, and get to your feet. You are rested."])
        self.assertIn(f"{SEEN} wakes and gets up.", "\n".join(room))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_reckoned_once_or_a_hundred_times_it_is_the_same(self):
        # 3 real seconds are 0.04 hours asleep and 0.4 points: each alone is none.
        self.lie_down(20, 20)
        for _ in range(100):
            self.world.real += 3
            sleep.reckon(self.char1)
        many = (self.gauge.current, self.char1.db.awake_seconds)
        sleep.get_up(self.char1)

        self.lie_down(20, 20)
        self.world.real += 300
        sleep.reckon(self.char1)
        once = (self.gauge.current, self.char1.db.awake_seconds)

        self.assertEqual(many[0], 60)
        self.assertEqual(once[0], 60)
        self.assertAlmostEqual(many[1], once[1], places=3)

    def test_a_clock_that_runs_backwards_takes_nothing_and_goes_on(self):
        self.lie_down(40, 20)
        self.world.run(30)
        self.world.moved = -100_000
        sleep.reckon(self.char1)
        self.assertEqual(self.gauge.current, 44)
        self.assertEqual(self.char1.db.sleep["at"], self.world.game())
        self.assertEqual(self.char1.db.sleep["seconds"], 30 * 48)
        self.world.run(30)
        self.assertEqual(self.gauge.current, 48)

    def test_slept_answers_the_hours_up_to_now_and_writes_nothing(self):
        self.lie_down(40, 20, bedded=False)
        self.world.run(30)
        self.world.real += 20
        before = dict(self.char1.db.sleep)
        self.assertEqual(sleep.slept(self.char1), (50 * 48 / HOUR, False))
        self.assertEqual(dict(self.char1.db.sleep), before)


class TestTheClock(SleepTestBase):

    def test_a_nap_takes_off_its_own_length(self):
        self.lie_down(40, 20)
        self.world.run(5 * MINUTE)          # four hours asleep
        sleep.get_up(self.char1)
        self.assertAlmostEqual(self.hours_awake(), 16, places=3)

    def test_a_night_starts_the_day_again(self):
        self.lie_down(0, 30)
        self.char1.db.awake_tests = 4
        self.world.run(9 * MINUTE + 55)
        self.assertGreater(self.hours_awake(), 22)
        self.world.run(6)
        self.assertEqual(self.char1.db.awake_seconds, 0)
        self.assertEqual(self.char1.db.awake_tests, 0)
        self.assertTrue(sleep.is_asleep(self.char1))   # the gauge is not full yet


class TestWake(SleepTestBase):

    def test_it_ends_the_sleep_and_gives_what_was_slept(self):
        self.lie_down(40, 20)
        self.world.run(75)
        with captured_messages(self.char2) as room:
            said = self.call(CmdWake(), "", caller=self.char1)
        self.assertIn("You wake, and get to your feet.", said)
        self.assertIn(f"{SEEN} wakes and gets up.", "\n".join(room))
        self.assertEqual(self.gauge.current, 50)
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_what_was_due_after_it_does_nothing(self):
        self.lie_down(40, 20)
        self.world.run(30)
        self.call(CmdWake(), "", caller=self.char1)
        self.world.run(300)
        self.assertEqual(self.gauge.current, 44)
        self.assertFalse(self.char1.attributes.has("sleep"))

    def test_awake(self):
        self.call(CmdWake(), "", "You are already awake.", caller=self.char1)

    def test_awake_at_a_chore_keeps_the_chore(self):
        self.body(40)
        self.call(CmdRest(), "", caller=self.char1)
        self.call(CmdWake(), "", "You are already awake.", caller=self.char1)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")

    def test_with_a_name_it_does_not_end_ones_own(self):
        self.lie_down(40)
        # Whom it wakes instead is tests/test_sleeper_and_others.py's (NI-T5).
        said = self.call(CmdWake(), "nobody", caller=self.char1)
        self.assertNotIn("You wake", said)
        self.assertTrue(sleep.is_asleep(self.char1))


class TestInterrupted(SleepTestBase):
    """Whatever empties the slot ends the sleep."""

    def setUp(self):
        super().setUp()
        self.lie_down(40, 20)
        self.world.run(30)
        self.world.real += 7.5      # a point that no call has reckoned yet

    def woken(self, gauge=45):
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.gauge.current, gauge)

    def test_a_teleport(self):
        with captured_messages(self.char1) as seen:
            self.char1.move_to(self.room2, quiet=True, move_type="teleport")
        self.assertIn("You start awake.", seen)
        self.woken()

    def test_stop(self):
        self.assertIn("You wake, and get to your feet.",
                      self.call(CmdStop(), "", caller=self.char1))
        self.woken()

    def test_a_wound_that_knocks_it_out(self):
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        self.woken()

    def test_death_sets_the_gauge_after_it(self):
        self.char1.at_character_death()
        self.woken(gauge=fatigue.RESPAWN_AT)
        self.assertEqual(self.char1.db.awake_seconds, 0)


class TestReload(SleepTestBase):
    """A reload empties `ndb` and what was due, and not the Attribute."""

    def reload(self):
        self.char1.ndb.timed_action = None
        self.world.queue.clear()

    def test_it_sleeps_on_and_wakes_when_it_would_have(self):
        self.lie_down(40, 5)
        self.world.run(100)
        self.reload()
        at_server_startstop.at_server_reload_start()
        self.assertEqual(timed_actions.is_busy(self.char1).key, "sleep")
        self.assertAlmostEqual(self.minutes_to_waking(), 7.5 - 100 / 60, delta=0.05)
        self.assertEqual(self.gauge.current, 100)

    def test_no_line_is_said_at_the_reload(self):
        self.lie_down(40)
        self.reload()
        with captured_messages(self.char1) as seen:
            at_server_startstop.at_server_reload_start()
        self.assertEqual(seen, [])

    def test_the_survival_tick_is_the_net_under_it(self):
        self.lie_down(40, 20)
        self.reload()
        self.world.run(60)
        survival_ticker._deplete_character(self.char1)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "sleep")
        self.world.run(30)
        self.assertEqual(self.gauge.current, 52)

    def test_a_sleep_that_runs_is_not_begun_again(self):
        self.lie_down(40)
        marker = timed_actions.is_busy(self.char1).marker
        sleep.at_reload()
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_one_fault_does_not_keep_the_others_from_sleeping_on(self):
        self.lie_down(40)
        self.reload()
        self.char2.db.sleep = {"at": BEGAN, "seconds": 0, "bedded": False,
                               "bedding": None, "before": 40}
        armed = []

        def arm(body):
            armed.append(body)
            if len(armed) == 1:
                raise RuntimeError("the first")

        with mock.patch("world.sleep.arm", side_effect=arm), \
                mock.patch("world.sleep.logger.log_trace") as log_trace:
            sleep.at_reload()
        self.assertEqual(set(armed), {self.char1, self.char2})
        self.assertEqual(log_trace.call_count, 1)


class TestSurvivalTick(SleepTestBase):

    def tick(self):
        survival_ticker._deplete_character(self.char1)

    def test_the_day_stands_still(self):
        self.lie_down(100, 20)
        self.tick()                 # the first only stamps its time
        self.world.real += 600 - 30 * 4
        self.char1.db.awake_seconds = 20 * HOUR
        self.tick()
        self.assertEqual(self.char1.db.awake_seconds, 20 * HOUR)

    def test_it_runs_for_one_awake(self):
        self.body(100, 20)
        self.tick()
        self.world.real += 600
        self.tick()
        self.assertGreater(self.hours_awake(), 20.5)

    def test_no_awake_test(self):
        self.lie_down(60, 60)       # long past the first test
        with mock.patch("world.fatigue.awake_test") as rolled:
            self.tick()
        rolled.assert_not_called()

    def test_no_fall_at_nothing(self):
        self.lie_down(0, 20)
        with mock.patch("world.fatigue.collapse_test", return_value={"success": False}):
            self.tick()
        self.assertFalse(self.char1.db.collapsed)
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_the_sum_is_the_same_through_it(self):
        self.lie_down(40, 20)
        self.world.run(75)
        self.tick()
        self.world.run(75)
        self.assertEqual(self.gauge.current, 60)


class TestLoggingOut(SleepTestBase):
    """
    The sleep at the keyboard ends with the player's going. The night that
    begins there is `tests/test_night_away.py`'s (NI-T7).
    """

    def log_out(self):
        with mock.patch.object(self.char1.sessions, "count", return_value=0), \
                mock.patch.object(type(self.char1), "has_account",
                                  new_callable=mock.PropertyMock, return_value=False):
            self.char1.at_post_unpuppet()

    def test_it_ends_there_with_what_was_slept(self):
        self.lie_down(40, 20)
        self.world.run(75)
        self.log_out()
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.gauge.current, 50)
        self.world.run(HOUR)
        self.assertEqual(self.gauge.current, 50)

    def test_a_body_a_wound_holds_sleeps_no_longer_either(self):
        self.lie_down(40, 20)
        self.world.run(75)
        with mock.patch("world.wounds.holds_body", return_value=True):
            self.log_out()
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertEqual(self.gauge.current, 50)

    def test_with_another_session_on_the_body_it_sleeps_on(self):
        self.lie_down(40, 20)
        self.char1.at_post_unpuppet()       # the fixture's session is there yet
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_a_fault_stops_no_log_out(self):
        self.lie_down(40, 20)
        with mock.patch("world.sleep._close", side_effect=RuntimeError("no")), \
                mock.patch("typeclasses.characters.logger.log_trace") as log_trace, \
                mock.patch.object(self.char1, "turn_to_stone") as stone:
            self.log_out()
        stone.assert_called_once()
        self.assertEqual(log_trace.call_count, 1)

    def test_what_a_crash_left_goes_on_at_the_books_rate_until_the_login(self):
        self.lie_down(40, 20)
        self.char1.ndb.timed_action = None
        self.world.queue.clear()
        self.world.real += HOUR
        self.char1.at_post_puppet()
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertEqual(self.gauge.current, 80)

    def test_a_second_session_does_not_end_a_sleep_that_runs(self):
        self.lie_down(40, 20)
        self.char1.at_post_puppet()
        self.assertTrue(sleep.is_asleep(self.char1))


class TestTheRecord(SleepTestBase):

    def test_bedding_is_read_once(self):
        self.lie_down(70, 20)
        self.room1.db.is_bedded = False
        self.world.run(150)
        self.assertEqual(self.gauge.current, 90)

    def test_bedding_that_comes_later_gives_nothing(self):
        self.lie_down(70, 20, bedded=False)
        self.room1.db.is_bedded = True
        self.world.run(300)
        self.assertEqual(self.gauge.current, 80)

    def test_a_roll_that_is_deleted_was_bedding_all_the_same(self):
        self.room1.db.is_bedded = False
        roll = create_object("typeclasses.objects.Object", key="roll",
                             location=self.char1)
        with mock.patch("world.sleep.bedding_for", return_value=roll):
            self.body(70, 20, bedded=False)
            self.lie_down()
        self.assertEqual(self.char1.db.sleep["bedding"], roll)
        roll.delete()
        self.world.run(150)
        self.assertEqual(self.gauge.current, 90)
        self.assertIs(self.char1.db.sleep["bedded"], True)
        self.assertIsNone(self.char1.db.sleep["bedding"])

    def test_a_faulty_record_wakes_the_body_and_is_logged(self):
        for faulty in ("asleep", {"at": BEGAN},
                       {"at": None, "seconds": 0, "bedded": True, "bedding": None,
                        "before": 40}):
            self.lie_down(40, 20)
            self.char1.db.sleep = faulty
            with captured_messages(self.char1) as seen, \
                    mock.patch("world.sleep.logger.log_err") as log_err:
                self.world.run(30)
            self.assertFalse(self.char1.attributes.has("sleep"), faulty)
            self.assertIsNone(timed_actions.is_busy(self.char1), faulty)
            self.assertIn("You wake, and get to your feet.", seen, faulty)
            self.assertEqual(log_err.call_count, 1, faulty)
            self.assertEqual(self.gauge.current, 40, faulty)
            self.world.queue.clear()

    def test_a_body_that_lost_its_gauge_stops_no_survival_tick(self):
        # A fault there would stop the tick for everybody after it.
        self.lie_down(40, 0)
        self.char1.traits.remove("fatigue")
        self.char1.ndb.timed_action = None
        self.world.queue.clear()
        survival_ticker._deplete_character(self.char1)
        self.world.run(30)
        self.assertFalse(self.char1.attributes.has("sleep"))

    def test_a_faulty_record_answers_no_hours(self):
        self.char1.db.sleep = "asleep"
        self.assertIsNone(sleep.slept(self.char1))

    def test_a_fault_in_the_reckoning_leaves_no_body_asleep(self):
        self.lie_down(40, 20)
        with mock.patch("world.fatigue.recover", side_effect=RuntimeError("no")):
            with self.assertRaises(RuntimeError):
                sleep.get_up(self.char1)
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.assertIsNone(timed_actions.is_busy(self.char1))


class TestOneWriter(SimpleTestCase):
    """`world/sleep.py` is the one module that names the Attribute."""

    @staticmethod
    def _names_it(tree):
        for node in ast.walk(tree):
            if (isinstance(node, ast.Attribute) and node.attr == "sleep"
                    and isinstance(node.value, ast.Attribute) and node.value.attr == "db"):
                return True
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Attribute)
                    and node.func.value.attr == "attributes"
                    and node.args and isinstance(node.args[0], ast.Constant)
                    and node.args[0].value == "sleep"):
                return True
        return False

    def test_no_other_module_reads_or_writes_it(self):
        found = {
            path.relative_to(ROOT).as_posix()
            for top in PRODUCTION
            for path in (ROOT / top).rglob("*.py")
            if self._names_it(ast.parse(path.read_text(encoding="utf-8")))
        }
        self.assertEqual(found, {"world/sleep.py"})


class TestTheLog(SleepTestBase):
    """OQ-NI1: one line when a sleep ends."""

    def test_a_line(self):
        self.lie_down(40, 20, bedded=False)
        self.world.run(150)
        self.assertEqual(self.log_lines(), [])
        sleep.get_up(self.char1)
        line, = self.log_lines()
        self.assertEqual(
            {key: line[key] for key in ("hours", "bedded", "away", "before", "after")},
            {"hours": 2.0, "bedded": False, "away": False, "before": 40, "after": 50})
        self.assertEqual(line["actor"][0], self.char1.dbref)

    def test_one_that_wakes_by_itself_has_one_too(self):
        self.lie_down(99)
        self.minutes_to_waking()
        self.assertEqual(len(self.log_lines()), 1)

    def test_a_log_out_has_one(self):
        self.lie_down(40, 20)
        sleep.leave(self.char1)
        self.assertEqual(len(self.log_lines()), 1)

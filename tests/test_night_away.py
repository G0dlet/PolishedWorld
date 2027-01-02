"""
Tests for the night away (Sleep and Bedroll NI-T7, NID1): who logs out has
slept when they come back, and is given nothing else for it.
`tests/test_sleeping.py` has the sleep at the keyboard.

Each class presses one bug:

    TestTheGauge        the keyboard's rate given to one who is away, a cap on
                        a nap, no cap on a night
    TestTheClock        a night that leaves the day running, a nap that ends it
    TestTenSeconds      a dropped line that costs something, or is told of
    TestAskedAtTheEnd   bedding asked about at the login and not at the log-out
    TestHowItLeft       a body that left asleep, resting, fallen, held by a
                        wound, dead or half made
    TestOnce            a night given twice, or to one who never left
    TestTheServer       a stamp that a reload takes for a sleep, a shutdown
                        that stamps nobody, what a crash leaves
    TestNothingElse     hunger, thirst, wounds, wet, cold or the pack moved by
                        a week away
    TestNoSleepToOthers a statue, or a body at its login, that is *sleeping*;
                        a stamp left over that refuses its owner everything
    TestWhatIsSaid      the line and the log: one rule for both
    TestFaults          a fault in the reckoning that stops a log-in
    TestLowerTo         `fatigue.lower_to` by itself

The player goes and comes by Evennia's own road, `unpuppet_object` and
`puppet_object`. The clock and the fixture are `tests/test_sleeping.py`'s: a
real hour is four of the game's. The figures are written by hand: a game hour
away is ten points on bedding and five on the ground.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_night_away
"""

import time
from unittest import mock

import evennia
from evennia import create_object
from evennia.server.service import EvenniaServerService

from server.conf import at_server_startstop
from tests.test_sleeping import BEGAN, HOUR, MINUTE, SleepTestBase
from tests.test_work_command import captured_messages
from world import fatigue, sleep, timed_actions, wounds

NIGHT = "You have slept the night through, and slept well."
NIGHT_GROUND = (
    "You have slept on the bare ground, and you are stiff with it. Bedding "
    "would have given you more."
)
NAP = "You have slept a little, and some of the weariness is gone."
LINES = (NIGHT, NIGHT_GROUND, NAP)
WEEK = 7 * 24                # real hours


class AwayBase(SleepTestBase):

    def log_out(self):
        self.account.unpuppet_object(self.session)
        self.assertFalse(self.char1.has_account)

    def log_in(self):
        """The player comes back; what was said of the time away."""
        with captured_messages(self.char1) as seen:
            self.account.puppet_object(self.session, self.char1)
        self.assertTrue(self.char1.has_account)
        return [line for line in seen if line in LINES]

    def away(self, game_hours):
        """Out, that many of the game's hours, and in."""
        self.log_out()
        self.world.run(game_hours * HOUR / 4)
        return self.log_in()


class TestTheGauge(AwayBase):

    def after(self, gauge, game_hours, bedded):
        self.body(gauge, 0, bedded)
        self.away(game_hours)
        return self.gauge.current

    def test_an_hour(self):
        for start, bed, ground in ((0, 10, 5), (40, 50, 45), (100, 100, 100)):
            self.assertEqual(self.after(start, 1, True), bed, start)
            self.assertEqual(self.after(start, 1, False), ground, start)

    def test_a_day(self):
        for start in (0, 40, 100):
            self.assertEqual(self.after(start, 24, True), 100, start)
            self.assertEqual(self.after(start, 24, False), 80, start)

    def test_just_short_of_a_night_lowers_nobody(self):
        self.assertEqual(self.after(100, 7.9, False), 100)
        self.assertEqual(self.after(90, 7.9, False), 90)
        self.assertEqual(self.after(0, 7.9, False), 39)

    def test_a_night_on_the_ground_wakes_winded_at_best(self):
        self.assertEqual(self.after(100, 8, False), 80)
        self.assertEqual(self.after(81, 8, False), 80)
        self.assertEqual(self.after(80, 8, False), 80)
        self.assertEqual(self.after(0, 8, False), 40)

    def test_a_night_on_bedding(self):
        self.assertEqual(self.after(100, 8, True), 100)
        self.assertEqual(self.after(0, 8, True), 80)

    def test_a_night_at_the_keyboard_lowers_nobody(self):
        """In one step too, as after a call that came late."""
        self.lie_down(100, 20, bedded=False)
        self.world.real += 10 * MINUTE
        sleep.reckon(self.char1)
        self.assertEqual(self.gauge.current, 100)


class TestTheClock(AwayBase):

    def test_a_nap_takes_its_length_off(self):
        self.body(100, 20, False)
        self.away(7.9)
        self.assertAlmostEqual(self.hours_awake(), 12.1, places=2)

    def test_a_night_starts_the_day_again(self):
        for bedded in (True, False):
            self.body(100, 40, bedded)
            self.char1.db.awake_tests = 5
            self.away(8)
            self.assertEqual(self.char1.db.awake_seconds, 0)
            self.assertEqual(self.char1.db.awake_tests, 0)

    def test_what_is_asked_for_magic_is_the_books_hours(self):
        self.body(40, 20, False)
        self.log_out()
        self.world.run(HOUR)
        self.assertEqual(sleep.slept(self.char1), (4.0, False))


class TestTenSeconds(AwayBase):

    def test_nothing_is_lost_or_said(self):
        self.body(100, 6, False)
        with captured_messages(self.char2):
            said = self.away(40 / HOUR)
        self.assertEqual(said, [])
        self.assertEqual(self.gauge.current, 100)
        self.assertAlmostEqual(self.hours_awake(), 6, delta=0.02)
        self.assertEqual(self.log_lines(), [])

    def test_what_the_hands_had_begun_goes_on(self):
        done = mock.Mock()
        timed_actions.start(self.char1, "craft", 30, done, label="crafting")
        self.world.run(5)
        self.away(40 / HOUR)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "craft")
        self.world.run(20)
        done.assert_called_once()


class TestAskedAtTheEnd(AwayBase):

    def test_bedding_that_comes_while_away_gives_nothing(self):
        self.body(40, 0, False)
        self.log_out()
        self.room1.db.is_bedded = True
        self.world.run(HOUR)
        self.log_in()
        self.assertEqual(self.gauge.current, 60)

    def test_bedding_that_goes_while_away_was_slept_on(self):
        self.body(40, 0, True)
        self.log_out()
        self.room1.db.is_bedded = False
        self.world.run(HOUR)
        self.log_in()
        self.assertEqual(self.gauge.current, 80)

    def test_the_bedding_itself_is_kept(self):
        self.log_out()
        self.assertEqual(self.char1.db.sleep["bedding"], self.room1)


class TestHowItLeft(AwayBase):

    def test_asleep(self):
        """The keyboard's sleep ends at its own rate, and another begins."""
        self.lie_down(20, 20)
        self.world.run(75)                      # ten points, an hour
        self.log_out()
        self.assertEqual(self.gauge.current, 30)
        self.assertEqual(self.char1.db.sleep["seconds"], 0)
        self.world.run(HOUR)
        self.assertEqual(self.gauge.current, 30)
        self.log_in()
        self.assertEqual(self.gauge.current, 70)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_resting(self):
        self.body(40, 20)
        self.char1.start_resting()
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")
        self.away(1)
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.gauge.current, 50)

    def test_fallen_and_got_up_meanwhile(self):
        self.body(0, 20, False)
        self.char1.collapse()
        self.log_out()
        self.assertTrue(self.char1.db.collapsed)
        self.assertIs(self.char1.db.sleep["collapsed"], True)
        self.world.run(3 * MINUTE)              # a point on the ground
        self.log_in()
        self.assertEqual(self.gauge.current, 1)
        self.assertFalse(self.char1.attributes.has("collapsed"))
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_fallen_and_still_down(self):
        self.body(0, 20, False)
        self.char1.collapse()
        self.log_out()
        self.world.run(3 * MINUTE - 1)
        self.log_in()
        self.assertTrue(self.char1.db.collapsed)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.world.run(15)                      # the keyboard's point
        self.assertFalse(self.char1.attributes.has("collapsed"))

    def test_held_by_a_wound(self):
        """No stamp while it bleeds; one when the hold ends, from then on."""
        self.body(40, 20, False)
        self.char1.db.wound_clocks = {"right leg": wounds._now() + 10 ** 6}
        self.log_out()
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.world.run(HOUR)
        wounds.stop_clock(self.char1, "right leg")
        self.assertTrue(self.char1.is_statue)
        self.world.run(HOUR)
        self.log_in()
        self.assertEqual(self.gauge.current, 60)

    def test_held_by_a_wound_all_the_time(self):
        self.body(40, 20, False)
        self.char1.db.wound_clocks = {"right leg": wounds._now() + 10 ** 6}
        self.away(24)
        self.assertEqual(self.gauge.current, 40)
        self.assertEqual(self.hours_awake(), 20)

    def test_dead_with_no_player(self):
        """It sleeps where it came back, from the gauge that death gave it."""
        self.body(90, 20, False)
        self.room2.db.is_bedded = True
        self.char1.db.respawn_location = self.room2
        self.char1.db.wound_clocks = {"right leg": wounds._now() + 10 ** 6}
        self.log_out()
        self.char1.at_character_death()
        self.assertEqual(self.char1.location, self.room2)
        self.world.run(HOUR / 2)
        self.log_in()
        self.assertEqual(self.gauge.current, 60)

    def test_not_made_yet(self):
        self.char1.traits.remove("fatigue")
        self.log_out()
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.world.run(HOUR)
        self.assertEqual(self.log_in(), [])

    def test_nowhere(self):
        self.body(40)
        self.char1.location = None
        self.log_out()
        self.assertIs(self.char1.db.sleep["bedded"], False)


class TestOnce(AwayBase):

    def test_read_twice_gives_once(self):
        self.body(20, 30, False)
        self.away(4)
        self.assertEqual((self.gauge.current, self.hours_awake()), (40, 26))
        self.assertFalse(self.char1.attributes.has("sleep"))
        self.char1.at_post_puppet()
        self.away(0)
        self.assertEqual((self.gauge.current, self.hours_awake()), (40, 26))

    def test_a_session_that_goes_while_another_stays_begins_no_night(self):
        self.body(40, 20)
        self.char1.at_post_unpuppet()           # the fixture's session is there
        self.assertFalse(self.char1.attributes.has("sleep"))

    def test_a_second_session_gives_nothing_to_one_who_sleeps(self):
        self.lie_down(40, 20)
        self.world.real += 5
        self.char1.at_post_puppet()
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertEqual(self.char1.db.sleep["seconds"], 0)

    def test_a_statue_from_before_has_no_record(self):
        self.body(40, 20)
        self.log_out()
        self.char1.attributes.remove("sleep")
        self.world.run(HOUR)
        self.assertEqual(self.log_in(), [])
        self.assertEqual(self.gauge.current, 40)


class TestTheServer(AwayBase):

    def reload(self):
        self.char1.ndb.timed_action = None
        self.world.queue.clear()
        at_server_startstop.at_server_reload_start()

    def test_a_reload_lets_it_sleep_on(self):
        self.body(40, 20, False)
        self.log_out()
        self.world.run(HOUR / 2)
        self.reload()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.world.run(HOUR / 2)
        self.log_in()
        self.assertEqual(self.gauge.current, 60)

    def test_a_reload_lets_the_fallen_sleep_on(self):
        self.body(0, 20, False)
        self.char1.collapse()
        self.log_out()
        self.world.run(HOUR / 2)
        self.reload()
        self.world.run(HOUR / 2)
        self.log_in()
        self.assertEqual(self.gauge.current, 20)

    def test_a_shutdown_is_a_log_out(self):
        self.body(40, 20)
        with mock.patch.object(type(self.account.sessions), "all",
                               return_value=[self.session]):
            self.account.unpuppet_all()
        self.assertIs(self.char1.db.sleep["away"], True)

    def crash(self):
        """The player is gone, no hook has run, and `ndb` is empty."""
        self.char1.sessions.remove(self.session)
        self.session.puppet = self.session.puid = None
        self.char1.ndb.timed_action = None
        self.world.queue.clear()

    def test_what_a_crash_leaves_is_read_as_away(self):
        self.lie_down(20, 20)
        self.world.run(60)                      # 8 points, 48 minutes
        self.crash()
        self.world.run(HOUR)
        self.assertEqual(self.log_in(), [NAP])
        self.assertEqual(self.gauge.current, 68)
        self.assertFalse(self.char1.attributes.has("sleep"))

    def test_what_a_crash_leaves_lowers_by_the_time_away_alone(self):
        """Eight hours in all, and not eight away: a night, and no cap."""
        self.lie_down(100, 20, bedded=False)
        self.world.run(5 * MINUTE)              # four hours
        self.crash()
        self.world.run(HOUR)                    # and four
        self.log_in()
        self.assertEqual(self.gauge.current, 100)
        self.assertEqual(self.char1.db.awake_seconds, 0)

    def test_evennia_runs_the_log_out_a_crash_left_undone(self):
        """One who was awake is stamped too, a minute after the start."""
        self.log_out()
        self.log_in()                           # Evennia's own mark is on
        self.body(40, 20, False)
        self.crash()
        service = mock.Mock(maintenance_count=1, _last_server_time_snapshot=time.time())
        with mock.patch.object(evennia, "gametime"), \
                mock.patch.object(evennia, "ServerConfig"):
            EvenniaServerService.server_maintenance(service)
        self.assertIs(self.char1.db.sleep["away"], True)
        self.world.run(HOUR)
        self.log_in()
        self.assertEqual(self.gauge.current, 60)


class TestNothingElse(AwayBase):

    def test_a_week(self):
        thing = create_object("typeclasses.objects.Object", key="thing",
                              location=self.char1)
        self.char1.traits.hunger.current = 41
        self.char1.traits.thirst.current = 42
        self.char1.db.body_damage = {"left_arm": 2}
        self.char1.db.heal_progress = 60
        self.char1.db.hunger_remainder = 0.25
        self.char1.db.wet = 50
        self.char1.db.hero_progress = 7

        def rest_of_it():
            return (
                self.char1.traits.hunger.current, self.char1.traits.thirst.current,
                dict(self.char1.db.body_damage), self.char1.db.heal_progress,
                self.char1.db.hunger_remainder, self.char1.db.wet,
                self.char1.db.hero_progress, sorted(self.char1.buffs.buffcache),
                self.char1.contents, self.char1.location,
            )

        self.body(100, 20, False)
        before = rest_of_it()
        self.away(WEEK * 4)
        self.assertEqual(self.gauge.current, 80)        # premise: it was reckoned
        self.assertEqual(rest_of_it(), before)
        self.assertEqual(thing.location, self.char1)


class TestNoSleepToOthers(AwayBase):

    def setUp(self):
        super().setUp()
        self.char1.db.appearance = {"sex": "female", "age": "adult", "feature": "freckled"}
        self.char1.sdesc.forget()

    def test_the_statue_and_the_login(self):
        self.body(40, 20)
        with captured_messages(self.char2) as room:
            self.log_out()
            self.assertFalse(sleep.is_asleep(self.char1))
            self.assertFalse(self.char1.is_helpless())
            self.assertNotIn("sleeping", self.char1.sdesc.get())
            self.world.run(HOUR)
            self.log_in()
        room = "\n".join(room)
        self.assertIn("has entered the game", room)
        self.assertNotIn("sleeping", room)
        self.assertNotIn("sleeping", self.char1.sdesc.get())

    def test_what_a_crash_left_is_not_seen_to_sleep_as_it_comes(self):
        self.lie_down(40, 20)
        self.char1.ndb.timed_action = None
        self.char1.sessions.remove(self.session)
        self.session.puppet = self.session.puid = None
        self.char1.sdesc.forget()
        with captured_messages(self.char2) as room:
            self.log_in()
        room = "\n".join(room)
        self.assertIn("has entered the game", room)
        self.assertNotIn("sleeping", room)

    def test_a_stamp_left_over_refuses_nothing(self):
        self.body(40, 20)
        sleep.stamp(self.char1)
        self.assertFalse(self.char1.refuse_if_collapsed("no"))
        self.lie_down()
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_a_stamp_left_over_holds_no_fallen_body_down(self):
        self.body(0, 20, False)
        self.char1.db.collapsed = True
        sleep.stamp(self.char1)
        sleep.arm(self.char1)
        self.world.run(15)
        self.assertFalse(self.char1.attributes.has("collapsed"))


class TestWhatIsSaid(AwayBase):

    def said(self, gauge, game_hours, bedded, hours_awake=20):
        self.body(gauge, hours_awake, bedded)
        return self.away(game_hours)

    def test_a_night(self):
        self.assertEqual(self.said(40, 8, True), [NIGHT])
        self.assertEqual(self.said(100, 8, True), [NIGHT])
        self.assertEqual(self.said(100, 8, False), [NIGHT_GROUND])
        self.assertEqual(self.said(40, 8, False), [NIGHT_GROUND])

    def test_a_nap_that_gave_something(self):
        self.assertEqual(self.said(40, 1, True), [NAP])
        self.assertEqual(self.said(40, 1, False), [NAP])

    def test_a_nap_that_gave_nothing_is_not_told_or_logged(self):
        self.assertEqual(self.said(100, 7.9, True), [])
        self.assertEqual(self.said(80, 7.9, False), [])
        self.assertEqual(self.log_lines(), [])

    def test_the_log(self):
        self.said(100, 8, False)
        line, = self.log_lines()
        self.assertEqual(
            {key: line[key] for key in
             ("hours", "bedded", "collapsed", "away", "before", "after")},
            {"hours": 8.0, "bedded": False, "collapsed": False, "away": True,
             "before": 100, "after": 80})

    def test_a_sleep_begun_at_the_keyboard_has_two(self):
        self.lie_down(20, 20)
        self.world.run(75)
        self.away(1)
        first, second = self.log_lines()
        self.assertEqual((first["away"], first["before"], first["after"]), (False, 20, 30))
        self.assertEqual((second["away"], second["before"], second["after"]), (True, 30, 40))

    def test_the_fallen(self):
        self.body(0, 20, False)
        self.char1.collapse()
        self.away(1)
        self.assertIs(self.log_lines()[-1]["collapsed"], True)


class TestFaults(AwayBase):

    def test_in_the_stamp(self):
        with mock.patch("world.sleep.stamp", side_effect=RuntimeError("no")), \
                mock.patch("typeclasses.characters.logger.log_trace") as log_trace, \
                captured_messages(self.char2) as room:
            self.log_out()
        self.assertEqual(log_trace.call_count, 1)
        self.assertIn("weathered stone", "\n".join(room))

    def test_in_the_reckoning(self):
        self.body(40, 20)
        self.log_out()
        with mock.patch("world.fatigue.recover", side_effect=RuntimeError("no")), \
                mock.patch("typeclasses.characters.logger.log_trace") as log_trace:
            self.log_in()
        self.assertEqual(log_trace.call_count, 1)
        self.assertFalse(self.char1.attributes.has("sleep"))

    def test_a_faulty_record_is_put_away_and_logged(self):
        for faulty in ("away", {"at": BEGAN, "away": True}):
            self.body(40, 20)
            self.log_out()
            self.char1.db.sleep = faulty
            with mock.patch("world.sleep.logger.log_err") as log_err:
                self.assertEqual(self.log_in(), [])
            self.assertEqual(log_err.call_count, 1, faulty)
            self.assertFalse(self.char1.attributes.has("sleep"), faulty)
            self.assertEqual(self.gauge.current, 40)

    def test_a_clock_that_reads_earlier_gives_nothing(self):
        self.body(40, 20, False)
        self.log_out()
        self.world.moved = -10 * HOUR
        self.log_in()
        self.assertEqual((self.gauge.current, self.hours_awake()), (40, 20))


class TestLowerTo(AwayBase):

    def test_it_never_raises(self):
        for start, after in ((100, 80), (81, 80), (80, 80), (20, 20)):
            self.gauge.current = start
            fatigue.lower_to(self.char1, 80)
            self.assertEqual(self.gauge.current, after)

    def test_a_body_with_no_gauge(self):
        self.char1.traits.remove("fatigue")
        fatigue.lower_to(self.char1, 80)

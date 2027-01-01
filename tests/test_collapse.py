"""
Tests for the collapse as a sleep (Sleep and Bedroll NI-T4, NID2): a body that
falls sleeps where it lies, and may get up once its gauge has left 0.
`tests/test_fatigue.py` has the tick's roll and the refusals.

Each class presses one bug:

    TestTheFall          a fall that begins no sleep, or asks as `sleep` does
                         whether there is anything to gain
    TestItCannotBeEnded  a way out of the collapse while the flag is on
    TestTheFlagGoes      a flag that goes with a whole step or a whole level,
                         takes the sleep with it, or is never said to be gone
    TestLeftAlone        a body held down by the flag, or got up by it
    TestFallsAgain       a body awake at 1 that is safe from the next test
    TestWhatTakesIt      a flag left on a body that no longer sleeps, and a
                         waking told of a body that got up from nothing
    TestReload           a collapse that ends, or is an ordinary sleep, after
                         a reload
    TestLoggingOut       a way out of the collapse by logging out and in
    TestFromBefore       a body with the flag and no record, which fell before
                         NI-T4
    TestTheLog           a collapse the log cannot tell from a sleep chosen
    TestOneWriter        a second writer of `db.collapsed`

The clock and the fixture are `tests/test_sleeping.py`'s. The seconds are
written by hand from the decomposition's §4, 3: a point is 15 on the ground and
7.5 on bedding, and a wait is whole seconds, so 8.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_collapse
"""

import ast
from unittest import mock

from django.test import SimpleTestCase

from commands.consumption_commands import CmdDrink, CmdRest, CmdSleep, CmdWake
from commands.fight_commands import CmdStop
from server.conf import at_server_startstop
from tests.test_sleeping import BEGAN, HOUR, PRODUCTION, ROOT, SEEN, SleepTestBase
from tests.test_work_command import captured_messages
from world import fatigue, sleep, survival_ticker, timed_actions, wounds

FALL = "Your legs fold, and the ground comes up to meet you."
NOT_YET = "Your eyes will not open yet."
LET_GO = (
    "Somewhere under the weight of it you hear your own breath. You can "
    "|wwake|n now, or sleep on."
)
WAKE = "You wake, and get to your feet."


def _lines(seen):
    """What was said: a push to the panel is a message with no text."""
    return [line for line in seen if line]


class CollapseTestBase(SleepTestBase):

    def fall(self, hours_awake=20, bedded=False):
        """char1 falls at 0; the lines it heard."""
        self.body(0, hours_awake, bedded)
        with captured_messages(self.char1) as seen:
            self.char1.collapse()
        self.assertTrue(self.char1.db.collapsed)
        return seen

    def slot(self):
        return timed_actions.is_busy(self.char1)

    def assert_down(self):
        self.assertTrue(self.char1.db.collapsed)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertEqual(self.slot().label, "lying where you fell")

    def assert_up(self):
        self.assertFalse(self.char1.attributes.has("collapsed"))
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(self.slot())

    def run_listening(self, seconds):
        """Pass the time; (char1's lines, char2's as one string)."""
        with captured_messages(self.char1) as mine, captured_messages(self.char2) as theirs:
            self.world.run(seconds)
        return _lines(mine), "\n".join(_lines(theirs))


class TestTheFall(CollapseTestBase):

    def test_it_is_a_sleep(self):
        self.fall()
        self.assert_down()
        self.assertEqual(
            dict(self.char1.db.sleep),
            {"away": False, "at": BEGAN, "seconds": 0, "bedded": False,
             "bedding": None, "before": 0, "collapsed": True})

    def test_it_says_that_it_fell_and_not_that_it_lay_down(self):
        with captured_messages(self.char2) as room:
            self.assertEqual(self.fall(), [FALL])
        self.assertIn(f"{SEEN} sways and goes down where they stand.", "\n".join(room))
        self.assertNotIn("lies down to sleep", "\n".join(room))

    def test_on_bedding_it_lies_on_bedding(self):
        self.fall(bedded=True)
        self.assertEqual(self.char1.db.sleep["bedding"], self.room1)

    def test_a_sleep_chosen_is_none(self):
        self.lie_down(40)
        self.assertIs(self.char1.db.sleep["collapsed"], False)

    def test_a_senseless_body_lies_already(self):
        self.body(0, 20, False)
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        with captured_messages(self.char1) as seen:
            self.char1.collapse()
        self.assertEqual(seen, [])
        self.assert_up()


class TestItCannotBeEnded(CollapseTestBase):

    def setUp(self):
        super().setUp()
        self.fall()
        self.marker = self.slot().marker

    def refused(self, command, line):
        self.call(command, "", line, caller=self.char1)
        self.assert_down()
        self.assertIs(self.slot().marker, self.marker)

    def test_wake(self):
        self.refused(CmdWake(), NOT_YET)

    def test_wake_at_the_last_moment(self):
        self.world.run(14)
        self.refused(CmdWake(), NOT_YET)

    def test_stop(self):
        self.refused(CmdStop(), fatigue.CANNOT_MOVE)

    def test_a_drink(self):
        self.refused(CmdDrink(), fatigue.CANNOT_HANDLE)

    def test_sleep_and_rest(self):
        self.refused(CmdSleep(), "You are already lying where you fell.")
        self.refused(CmdRest(), "You are already lying where you fell.")

    def test_a_walk(self):
        self.exit.at_traverse(self.char1, self.room2)
        self.assertEqual(self.char1.location, self.room1)
        self.assert_down()


class TestTheFlagGoes(CollapseTestBase):

    def test_on_the_ground_after_fifteen_seconds(self):
        self.fall()
        mine, room = self.run_listening(14)
        self.assertEqual(mine, [])
        self.assert_down()
        mine, room = self.run_listening(1)
        self.assertEqual(mine, [LET_GO])
        self.assertEqual(room, "")
        self.assertFalse(self.char1.attributes.has("collapsed"))
        self.assertEqual(self.gauge.current, 1)

    def test_on_bedding_after_eight(self):
        self.fall(bedded=True)
        self.world.run(7)
        self.assert_down()
        self.world.run(1)
        self.assertFalse(self.char1.attributes.has("collapsed"))
        self.assertEqual(self.gauge.current, 1)

    def test_the_sleep_goes_on_as_any_other(self):
        self.fall()
        self.world.run(15)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertEqual(self.slot().label, "asleep")
        self.world.run(30)
        self.assertEqual(self.gauge.current, 3)
        self.call(CmdRest(), "", "You are asleep. wake gets you up.", caller=self.char1)

    def test_wake_ends_it_then(self):
        self.fall()
        self.world.run(15)
        with captured_messages(self.char2) as room:
            said = self.call(CmdWake(), "", caller=self.char1)
        self.assertIn(WAKE, said)
        self.assertIn(f"{SEEN} wakes and gets up.", "\n".join(room))
        self.assert_up()
        self.assertEqual(self.gauge.current, 1)

    def test_the_body_can_walk_then(self):
        self.fall()
        self.world.run(15)
        # The sleep that is left is an ordinary one: `wake` first (NI-T6).
        self.exit.at_traverse(self.char1, self.room2)
        self.assertEqual(self.char1.location, self.room1)
        self.call(CmdWake(), "", caller=self.char1)
        self.exit.at_traverse(self.char1, self.room2)
        self.assertEqual(self.char1.location, self.room2)
        self.assert_up()

    def test_what_empties_the_slot_then_is_told_as_of_any_sleep(self):
        self.fall()
        self.world.run(15)
        self.assertIn(WAKE, self.call(CmdStop(), "", caller=self.char1))
        self.assert_up()

    def test_a_body_that_lost_its_gauge_gets_up(self):
        self.fall()
        self.char1.traits.remove("fatigue")
        mine, _room = self.run_listening(15)
        self.assertEqual(mine, [WAKE])
        self.assert_up()

    def test_a_faulty_record_holds_nobody_down(self):
        self.fall()
        self.char1.db.sleep = "asleep"
        with mock.patch("world.sleep.logger.log_err"):
            self.world.run(15)
        self.assert_up()


class TestLeftAlone(CollapseTestBase):

    def test_it_sleeps_itself_out_on_the_ground(self):
        self.fall(hours_awake=5)
        self.assertAlmostEqual(self.minutes_to_waking(), 20, delta=0.05)
        self.assertEqual(self.gauge.current, 80)
        self.assert_up()

    def test_it_sleeps_itself_out_on_bedding(self):
        self.fall(hours_awake=5, bedded=True)
        self.assertAlmostEqual(self.minutes_to_waking(), 12.5, delta=0.05)
        self.assertEqual(self.gauge.current, 100)


class TestFallsAgain(CollapseTestBase):

    def tick(self, roll):
        with mock.patch("world.fatigue.skill_check", return_value={"success": roll}) as rolled:
            survival_ticker._deplete_character(self.char1)
        return rolled.call_count

    def test_awake_at_one_the_next_failed_test_takes_it_down(self):
        self.fall()
        self.world.run(15)
        sleep.get_up(self.char1)
        self.assertEqual(self.gauge.current, 1)
        self.char1.db.awake_seconds = 60 * HOUR
        self.char1.db.awake_tests = fatigue.tests_due(self.char1) - 1
        self.assertEqual(self.tick(False), 2)       # the awake test, then the fall's
        self.assertEqual(self.gauge.current, 0)
        self.assert_down()

    def test_a_body_that_lies_is_not_rolled_for(self):
        self.fall(hours_awake=60)
        self.assertEqual(self.tick(False), 0)
        self.assert_down()


class TestWhatTakesIt(CollapseTestBase):
    """Whatever ends the sleep of a body with a player takes the flag too."""

    def setUp(self):
        super().setUp()
        self.fall()
        self.world.run(5)

    def test_a_wound_that_knocks_it_out(self):
        with mock.patch("world.wounds.delay"), \
                captured_messages(self.char1) as mine, captured_messages(self.char2) as room:
            wounds.knock_out(self.char1, "head", 10)
        self.assert_up()
        self.assertEqual(_lines(mine), [wounds.KNOCKED_OUT])
        self.assertNotIn("gets up", "\n".join(room))

    def test_a_teleport(self):
        with captured_messages(self.char2) as room:
            self.assertTrue(self.char1.move_to(self.room2, quiet=True, move_type="teleport"))
        self.assert_up()
        self.assertNotIn("gets up", "\n".join(room))

    def test_a_death(self):
        with captured_messages(self.char1) as mine, captured_messages(self.char2) as room:
            self.char1.at_character_death()
        self.assert_up()
        self.assertEqual(self.gauge.current, fatigue.RESPAWN_AT)
        self.assertNotIn("You start awake.", mine)
        room = "\n".join(room)
        self.assertIn("gives a last shudder and is still.", room)
        self.assertNotIn("sinks to the ground", room)
        self.assertNotIn("gets up", room)

    def test_a_death_with_nobody_there(self):
        # No hook runs for a body whose player has gone.
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            sleep.leave(self.char1)
            self.assertTrue(self.char1.db.collapsed)    # premise
            self.char1.at_character_death()
        self.assertFalse(self.char1.attributes.has("collapsed"))

    def test_a_blow_does_not(self):
        # The fight leaves the slot of a helpless body alone.
        from world import fight

        self.assertTrue(self.char1.is_helpless())
        fight._surprise(self.char1, fight.HELPLESS)
        self.assert_down()


class TestReload(CollapseTestBase):

    def reload(self):
        self.char1.ndb.timed_action = None
        self.world.queue.clear()
        at_server_startstop.at_server_reload_start()

    def test_in_the_middle_it_lies_on_and_is_let_go_when_it_would_have_been(self):
        self.fall()
        self.world.run(10)
        self.reload()
        self.assert_down()
        self.world.run(4)
        self.assert_down()
        mine, _room = self.run_listening(1)
        self.assertEqual(mine, [LET_GO])


class TestLoggingOut(CollapseTestBase):

    def log_out(self):
        with mock.patch.object(self.char1.sessions, "count", return_value=0), \
                mock.patch.object(type(self.char1), "has_account",
                                  new_callable=mock.PropertyMock, return_value=False):
            self.char1.at_post_unpuppet()

    def test_the_sleep_ends_and_the_body_is_still_down(self):
        self.fall()
        self.world.run(10)
        self.log_out()
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(self.slot())
        self.assertTrue(self.char1.db.collapsed)

    def test_the_login_lays_it_down_anew(self):
        self.fall()
        self.world.run(10)
        self.log_out()
        self.world.run(150)         # away, a point takes three minutes (NI-T7)
        self.char1.at_post_puppet()
        self.assert_down()
        self.assertEqual(self.gauge.current, 0)
        self.world.run(15)
        self.assertFalse(self.char1.attributes.has("collapsed"))

    def test_the_bedding_is_where_it_lies_at_the_login(self):
        self.fall()
        self.log_out()
        self.room1.db.is_bedded = True
        self.char1.at_post_puppet()
        self.assertIs(self.char1.db.sleep["bedded"], True)

    def test_a_point_slept_at_the_very_end_lets_it_go(self):
        self.fall()
        self.world.real += 15       # the step was due and has not run
        self.log_out()
        self.assertEqual(self.gauge.current, 1)
        self.assertFalse(self.char1.attributes.has("collapsed"))

    def test_after_a_crash_it_lies_down_anew(self):
        self.fall()
        self.char1.ndb.timed_action = None
        self.world.queue.clear()
        self.world.real += 150
        self.char1.at_post_puppet()
        self.assert_down()
        self.assertEqual(self.gauge.current, 0)
        self.assertEqual(self.char1.db.sleep["seconds"], 0)

    def test_a_second_session_changes_nothing(self):
        self.fall()
        marker = self.slot().marker
        self.char1.at_post_puppet()
        self.assertIs(self.slot().marker, marker)


class TestFromBefore(CollapseTestBase):
    """The flag and no record, as a body that fell before NI-T4 has."""

    def setUp(self):
        super().setUp()
        self.body(0, 20, False)
        self.char1.db.collapsed = True

    def tick(self):
        """One survival tick whose roll, if it made one, would not lay the body down."""
        with mock.patch("world.fatigue.collapse_test", return_value={"success": True}) as roll:
            survival_ticker._deplete_character(self.char1)
        roll.assert_not_called()

    def test_a_refused_command_gives_it_its_sleep(self):
        self.call(CmdDrink(), "", fatigue.CANNOT_HANDLE, caller=self.char1)
        self.assert_down()
        self.assertIs(self.char1.db.sleep["collapsed"], True)

    def test_wake_does_too(self):
        self.call(CmdWake(), "", NOT_YET, caller=self.char1)
        self.assert_down()

    def test_the_survival_tick_does(self):
        self.tick()
        self.assert_down()

    def test_what_it_had_begun_is_broken_off(self):
        # As a body could while a reload had left the slot empty.
        timed_actions.start(self.char1, "work", 60, lambda *a: None, label="working",
                            interrupt_msg="You break off what you were doing.")
        with captured_messages(self.char1) as seen:
            self.tick()
        self.assertIn("You break off what you were doing.", seen)
        self.assert_down()

    def test_one_that_had_risen_above_nothing_is_let_go_at_once(self):
        self.gauge.current = 25
        self.tick()
        mine, _room = self.run_listening(1)
        self.assertEqual(mine, [LET_GO])
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_while_a_wound_keeps_it_out_nothing_begins_and_nothing_is_said(self):
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        with captured_messages(self.char1) as seen:
            sleep.arm(self.char1)
        self.assertEqual(seen, [])
        self.assertIsNone(self.slot())
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_a_body_neither_asleep_nor_down_is_left_alone(self):
        self.char1.attributes.remove("collapsed")
        sleep.arm(self.char1)
        self.assert_up()


class TestTheLog(CollapseTestBase):

    def test_a_collapse_says_so_after_the_flag_has_gone(self):
        self.fall()
        self.world.run(15)
        sleep.get_up(self.char1)
        line, = self.log_lines()
        self.assertEqual(
            {key: line[key] for key in ("collapsed", "before", "after")},
            {"collapsed": True, "before": 0, "after": 1})

    def test_a_sleep_chosen_says_so(self):
        self.lie_down(40)
        sleep.get_up(self.char1)
        line, = self.log_lines()
        self.assertIs(line["collapsed"], False)

    def test_a_record_from_before_was_chosen(self):
        self.lie_down(40)
        record = dict(self.char1.db.sleep)
        del record["collapsed"]
        self.char1.db.sleep = record
        sleep.get_up(self.char1)
        line, = self.log_lines()
        self.assertIs(line["collapsed"], False)


class TestOneWriter(SimpleTestCase):
    """`world/sleep.py` is the one module that writes the flag; many read it."""

    @staticmethod
    def _writes_it(tree):
        for node in ast.walk(tree):
            if (isinstance(node, ast.Attribute) and node.attr == "collapsed"
                    and isinstance(node.ctx, (ast.Store, ast.Del))):
                return True
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                    and node.func.attr in ("add", "remove")
                    and node.args and isinstance(node.args[0], ast.Constant)
                    and node.args[0].value == "collapsed"):
                return True
        return False

    def test_no_other_module_writes_it(self):
        found = {
            path.relative_to(ROOT).as_posix()
            for top in PRODUCTION
            for path in (ROOT / top).rglob("*.py")
            if self._writes_it(ast.parse(path.read_text(encoding="utf-8")))
        }
        self.assertEqual(found, {"world/sleep.py"})

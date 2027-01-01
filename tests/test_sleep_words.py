"""
Tests for the words and the help of sleep (Sleep and Bedroll NI-T9, NID1-NID5):
a player knows why the body is tired and what to do.

Each class presses one bug:

    TestHowOneWakes     one line for every waking; *stiff* after a night on
                        bedding, *rested* after one on the ground; a line that
                        reads the gauge before the last of the sleep is given
    TestTheLogin        *slept well* to one that could sleep on
    TestAWornThroughRoll  one that lies down on a roll that gives nothing, and
                        is told only that the ground is bare
    TestTheBodysName    a body on the ground, or a tent, named by what its owner
                        is doing now; a hood or a known name lost with the word
    TestHelpSleep       a topic that no one finds, two texts for one thing, a
                        word of the help that lies down when it is typed
    TestTheFigures      a figure typed by hand
    TestTheOtherHelps   a text that says that `rest` is enough, or leaves sleep
                        or the bedroll out
    TestNoBelongings    a line to the room that names what a sleeper has

The clock and the fixtures are those of `tests/test_sleeping.py`,
`tests/test_night_away.py` and `tests/test_bedroll.py`. The lines and the
figures are written by hand here, and never read from what they test.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleep_words
"""

import re
from unittest import mock

from django.test import override_settings
from evennia import create_object
from evennia.commands.default.help import CmdHelp
from evennia.prototypes.spawner import spawn
from evennia.utils import ansi
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.consumption_commands import CmdRest, CmdSleep, CmdWake
from commands.default_cmdsets import CharacterCmdSet
from commands.fight_commands import CmdStop
from commands.repair_commands import CmdRepair
from tests.test_bedroll import RollBase
from tests.test_night_away import AwayBase
from tests.test_sleeping import HOUR, MINUTE, SleepTestBase
from tests.test_work_command import captured_messages
from typeclasses.corpse import PlayerCorpse
from world import death_contract, fatigue, sleep

WAKE = "You wake, and get to your feet."
RESTED = "You wake, and get to your feet. You are rested."
STIFF = "You wake, and get to your feet. The ground has left you stiff."
NOT_DONE = "You wake, and get to your feet. You have not slept your fill."
NIGHT = "You have slept the night through, and slept well."
NIGHT_MORE = "You have slept the night through, and could sleep longer still."
NIGHT_GROUND = (
    "You have slept on the bare ground, and you are stiff with it. Bedding "
    "would have given you more."
)
LIE_DOWN = "You lie down and pull the quiet over you."
LIE_DOWN_GROUND = "You lie down on the bare ground and wait for sleep."
GROUND_NO_MORE = (
    "The bare ground will do no more for you. What weariness is left wants "
    "bedding under it."
)
ROLL_WORN = "Your bedroll is worn through, and gives no rest until it is mended."
NAMES = ("sleep", "fatigue", "tired", "weariness", "bedroll", "bedding")


def one_line(text):
    return " ".join(ansi.strip_ansi(text).split())


class TestHowOneWakes(SleepTestBase):

    def woken(self, gauge, hours_awake, bedded, seconds=None, command=CmdWake):
        """What char1 reads of its waking: by itself, or by a command."""
        self.lie_down(gauge, hours_awake, bedded)
        if seconds is None:
            with captured_messages(self.char1) as seen:
                self.minutes_to_waking()
        else:
            self.world.run(seconds)
            # `call` catches the lines itself, past `captured_messages`.
            seen = self.call(command(), "", caller=self.char1).split("\n")
        self.assertFalse(sleep.is_asleep(self.char1))
        return [line for line in seen if line.startswith("You ")]

    def test_by_itself_on_bedding(self):
        self.assertEqual(self.woken(40, 20, True), [RESTED])
        self.assertEqual(self.woken(0, 0, True), [RESTED])

    def test_by_itself_on_the_ground(self):
        self.assertEqual(self.woken(40, 20, False), [STIFF])

    def test_one_that_was_fresh_is_stiff_from_the_ground_too(self):
        self.assertEqual(self.woken(100, 20, False), [STIFF])

    def test_got_up_early(self):
        for command in (CmdWake, CmdStop):
            for bedded in (True, False):
                self.assertEqual(self.woken(20, 20, bedded, 30, command), [NOT_DONE],
                                 (command, bedded))

    def test_got_up_with_only_the_clock_left(self):
        """The gauge is at the place's ceiling: bedding can give no more of it."""
        self.assertEqual(self.woken(100, 20, True, 30), [RESTED])
        self.assertEqual(self.woken(80, 20, False, 30), [STIFF])

    def test_the_line_counts_the_last_of_the_sleep(self):
        """One point is left at the last reckoning, and is slept by the waking."""
        self.lie_down(95, 20)
        self.world.real += 38          # five points at 7.5 seconds
        with captured_messages(self.char1) as seen:
            sleep.get_up(self.char1)
        self.assertEqual(self.gauge.current, 100)
        self.assertIn(RESTED, seen)

    def test_danger_and_a_friend_have_their_own(self):
        self.lie_down(40, 20)
        with captured_messages(self.char1) as seen:
            sleep.startle(self.char1)
        self.assertEqual([line for line in seen if line.startswith("You ")],
                         ["You start awake."])

    def test_a_faulty_record_says_no_more_than_it_knows(self):
        self.lie_down(40, 20)
        self.char1.db.sleep = "asleep"
        with captured_messages(self.char1) as seen, mock.patch("world.sleep.logger.log_err"):
            sleep.get_up(self.char1)
        self.assertIn(WAKE, seen)

    def test_a_body_with_no_gauge_is_told_no_more(self):
        self.lie_down(40, 20)
        self.char1.traits.remove("fatigue")
        with captured_messages(self.char1) as seen:
            sleep.get_up(self.char1)
        self.assertIn(WAKE, seen)

    def test_the_panel_is_told_once(self):
        self.lie_down(40, 20)
        self.world.run(75)
        with mock.patch("world.sleep.client_state.push") as push:
            sleep.get_up(self.char1)
        self.assertEqual(push.call_count, 1)

    def test_the_room_is_told_once_and_not_how(self):
        for bedded in (True, False):
            self.lie_down(20, 20, bedded)
            with captured_messages(self.char2) as room:
                sleep.get_up(self.char1)
            line, = (line for line in room if "wakes" in line)
            self.assertIn("A weathered woman wakes and gets up.", line)

    def test_the_sum_is_the_same_whoever_ends_it(self):
        """`wake` reckons before it speaks, and nothing is given twice."""
        self.lie_down(20, 20)
        self.world.run(75)
        sleep.get_up(self.char1)
        self.assertEqual(self.gauge.current, 30)
        self.assertAlmostEqual(self.hours_awake(), 19, places=3)
        line, = self.log_lines()
        self.assertEqual((line["hours"], line["before"], line["after"]), (1.0, 20, 30))


class TestTheLogin(AwayBase):

    def told(self, gauge, game_hours, bedded):
        self.body(gauge, 20, bedded)
        self.log_out()
        self.world.run(game_hours * HOUR / 4)
        with captured_messages(self.char1) as seen:
            self.account.puppet_object(self.session, self.char1)
        return [line for line in seen if line.startswith("You have slept")]

    def test_slept_well_is_for_one_that_has_slept_it_all(self):
        self.assertEqual(self.told(20, 8, True), [NIGHT])
        self.assertEqual(self.told(100, 8, True), [NIGHT])
        self.assertEqual(self.told(0, 10, True), [NIGHT])

    def test_a_night_that_was_not_enough(self):
        self.assertEqual(self.told(0, 8, True), [NIGHT_MORE])
        self.assertEqual(self.gauge.current, 80)
        self.assertEqual(self.told(19, 8, True), [NIGHT_MORE])

    def test_the_ground_is_told_as_the_ground(self):
        for gauge in (0, 40, 100):
            self.assertEqual(self.told(gauge, 8, False), [NIGHT_GROUND], gauge)


class TestAWornThroughRoll(RollBase):

    def typed(self, gauge=40, hours_awake=10):
        self.body(gauge, hours_awake, bedded=False)
        with captured_messages(self.char1) as seen, captured_messages(self.char2) as room:
            sleep.lie_down(self.char1)
        self.assertNotIn("roll", " ".join(room))
        if sleep.is_asleep(self.char1):
            sleep.get_up(self.char1)
        return [line for line in seen if line.startswith(("You", "The bare"))]

    def test_lying_down(self):
        self.roll(0)
        self.assertEqual(self.typed(), [f"{LIE_DOWN_GROUND} {ROLL_WORN}"])

    def test_the_ground_has_no_more_to_give(self):
        self.roll(0)
        self.assertEqual(self.typed(80, 0), [f"{GROUND_NO_MORE} {ROLL_WORN}"])

    def test_in_a_pack(self):
        self.roll(0, self.give("backpack"))
        self.assertEqual(self.typed(), [f"{LIE_DOWN_GROUND} {ROLL_WORN}"])

    def test_a_whole_one_beside_it(self):
        self.roll(0)
        self.roll(50)
        self.assertEqual(self.typed(), [LIE_DOWN])

    def test_no_roll(self):
        self.assertEqual(self.typed(), [LIE_DOWN_GROUND])
        self.assertEqual(self.typed(80, 0), [GROUND_NO_MORE])

    def test_one_on_the_ground_or_with_somebody_else(self):
        self.roll(0, self.room1)
        self.roll(0, self.char2)
        self.assertEqual(self.typed(), [LIE_DOWN_GROUND])

    def test_on_the_pallets(self):
        self.roll(0)
        self.body(40, 10)
        with captured_messages(self.char1) as seen:
            sleep.lie_down(self.char1)
        self.assertIn(LIE_DOWN, seen)

    def test_a_night_away(self):
        self.roll(0)
        self.body(40, 10, bedded=False)
        self.log_out()
        self.world.run(8 * HOUR / 4)
        with captured_messages(self.char1) as seen:
            self.account.puppet_object(self.session, self.char1)
        self.assertIn(f"{NIGHT_GROUND} {ROLL_WORN}", seen)


class TestTheBodysName(SleepTestBase):
    """char1 is the owner, and char2 finds what it left behind."""

    def setUp(self):
        super().setUp()
        self.char1.db.appearance = {"sex": "female", "age": "adult", "feature": "freckled"}
        self.char1.sdesc.forget()
        self.corpse = create_object(PlayerCorpse, key="corpse", location=self.room1)
        self.corpse.db.owner = self.char1.id

    def name(self):
        return self.corpse.get_display_name(self.char2)

    def test_the_owner_sleeps(self):
        awake = self.name()
        self.assertTrue(awake.startswith("the body of a "), awake)
        self.assertIn("freckled woman", awake)
        self.lie_down(20, 20)
        self.assertIn("sleeping", self.char1.get_display_name(self.char2))   # the receipt
        self.assertEqual(self.name(), awake)

    def test_every_state_word(self):
        awake = self.name()
        for word in ("bleeding", "soaked", "haggard", "burdened"):
            with mock.patch("world.sdesc.state_word", return_value=word):
                self.char1.sdesc.forget()
                self.assertIn(word, self.char1.get_display_name(self.char2))
                self.assertEqual(self.name(), awake, word)

    def test_several(self):
        self.lie_down(20, 20)
        _, several = self.corpse.get_numbered_name(2, self.char2)
        self.assertTrue(several.startswith("two bodies of a "), several)
        self.assertNotIn("sleeping", several)

    def test_a_hood_hides_what_it_hid(self):
        with mock.patch("world.sdesc.is_hooded", return_value=True):
            self.char1.sdesc.forget()
            self.assertIn("hooded woman", self.name())
            self.assertNotIn("freckled", self.name())

    def test_a_known_name_and_ones_own(self):
        self.char2.recog.add(self.char1, "Mia")
        self.lie_down(20, 20)
        self.assertEqual(self.name(), "the body of Mia")
        self.assertEqual(self.corpse.get_display_name(self.char1), "your body")

    def test_no_looker(self):
        self.lie_down(20, 20)
        self.assertNotIn("sleeping", self.corpse.get_display_name(None))

    def test_an_owner_with_no_facts(self):
        self.char1.attributes.remove("appearance")
        self.char1.sdesc.forget()
        self.assertEqual(self.name(), "the body of a weathered woman")

    def test_whoever_pitched_a_tent(self):
        tent, = spawn("tent")
        tent.location = self.room1
        self.lie_down(20, 20)
        with mock.patch.object(type(tent), "pitcher",
                               new=property(lambda thing: self.char1)):
            whose = tent._whose(self.char2)
            left = tent._room_left(self.char2, "more")
        for line in (whose, left):
            self.assertIn("freckled woman", line)
            self.assertNotIn("sleeping", line)
        self.assertTrue(whose.startswith("A "), whose)

    def test_one_who_lies_there_is_still_seen_to_sleep(self):
        self.lie_down(20, 20)
        self.assertIn("sleeping", self.char1.living_name(self.char2))


class TestHelpSleep(EvenniaCommandTest):

    def topic(self, name):
        return self.call(CmdHelp(), name, cmdset=CharacterCmdSet())

    def test_each_name_answers(self):
        for name in NAMES:
            with self.subTest(topic=name):
                self.assertIn("A long day awake wears you down", self.topic(name))

    def test_the_commands_shows_how_it_is_typed(self):
        out = self.topic("sleep")
        self.assertIn("Help for sleep", out)
        self.assertIn("Usage:\n  sleep\n", out)

    def test_the_other_commands_keep_theirs(self):
        for name in ("rest", "wake", "stop", "repair"):
            with self.subTest(topic=name):
                out = self.topic(name)
                self.assertIn(f"Help for {name}", out)
                self.assertIn("Usage:", out)

    def test_listed_once_and_no_name_is_a_command(self):
        from world.help_entries import HELP_ENTRY_DICTS

        entry, = (d for d in HELP_ENTRY_DICTS if d["key"] == "fatigue")
        self.assertEqual(entry["aliases"], ["tired", "weariness", "bedroll", "bedding"])
        self.assertEqual(entry["category"], "Survival")
        typed = {name for cmd in CharacterCmdSet() for name in (cmd.key, *cmd.aliases)}
        self.assertIn("sleep", typed)
        self.assertEqual(typed & {"fatigue", *entry["aliases"]}, set())
        others = {name for d in HELP_ENTRY_DICTS if d is not entry
                  for name in (d["key"], *d.get("aliases", ()))}
        self.assertEqual(others & {"fatigue", *entry["aliases"]}, set())


class TestTheFigures(EvenniaTest):

    def text(self):
        from world import sleep_help

        return one_line(sleep_help.help_text())

    def test_as_they_stand(self):
        text = self.text()
        self.assertIn("A whole night takes about 10 real minutes", text)
        self.assertIn("gives back a step in about 5 real minutes", text)
        self.assertIn("A night is then about 2 real hours.", text)
        self.assertEqual(re.findall(r"\d+", text), ["10", "5", "2"])
        for word in ("%", "two", "three", "four", "eight", "twelve", "twice"):
            self.assertNotIn(word, text)

    def test_the_night(self):
        with mock.patch.object(sleep, "NIGHT_HOURS", 4):
            self.assertEqual(re.findall(r"\d+ real \w+", self.text()),
                             ["5 real minutes", "5 real minutes", "1 real hour"])

    def test_the_speed(self):
        with mock.patch.object(sleep, "SLEEP_SPEED", 6):
            self.assertEqual(re.findall(r"\d+", self.text()), ["20", "10", "2"])

    def test_the_rest(self):
        with mock.patch.object(sleep, "REST", sleep.Row(hours=8, ceiling=60)):
            text = self.text()
        self.assertEqual(re.findall(r"\d+", text), ["10", "10", "2"])
        self.assertIn("a step in about 10 real minutes, and no further than tired", text)

    def test_the_games_clock(self):
        with override_settings(TIME_FACTOR=2):
            self.assertEqual(re.findall(r"\d+", self.text()), ["20", "10", "4"])

    def test_the_words_are_the_levels(self):
        text = self.text()
        self.assertIn("fresh, winded, tired, wearied, exhausted, debilitated", text)
        self.assertIn("what it takes to wake fresh", text)
        self.assertIn("brings you no further than winded", text)
        levels = tuple(level._replace(word=level.word[::-1]) for level in fatigue.LEVELS)
        with mock.patch.object(fatigue, "LEVELS", levels):
            text = self.text()
        self.assertIn("hserf, dedniw, derit", text)
        for word in ("fresh", "winded", "exhausted", "debilitated"):
            self.assertNotIn(word, text)


class TestTheOtherHelps(EvenniaTest):

    def shown(self, command):
        return one_line(command().get_help(self.char1, None))

    def test_what_a_sleeper_may(self):
        text = self.shown(CmdSleep)
        for words in ("look and speak", "not use your hands or feet",
                      "Typing a direction does not wake you", "You cannot defend yourself",
                      "wake <someone>", "told that you can wake"):
            self.assertIn(words, text)

    def test_no_text_says_that_rest_is_enough(self):
        rest = self.shown(CmdRest)
        self.assertIn("The last of it only sleep will take", rest)
        self.assertIn("help sleep", rest)
        self.assertNotIn("recover fatigue", rest)
        for text in (rest, one_line(death_contract.help_text()),
                     one_line(death_contract.death_message(self.room1)),
                     one_line(death_contract.death_message(None))):
            self.assertNotRegex(text, r"(?i)\brest (mends|makes|brings)")
            self.assertNotRegex(text, r"(?i)\bfresh\b")

    def test_every_topic_of_the_game(self):
        """Wherever a help names both, it does not say that the one gives the other."""
        from world.help_entries import HELP_ENTRY_DICTS

        texts = {d["key"]: one_line(d["text"]) for d in HELP_ENTRY_DICTS}
        texts.update({cmd.key: one_line(cmd.get_help(self.char1, None) or "")
                      for cmd in CharacterCmdSet()})
        self.assertIn("rest", texts)
        for key, text in texts.items():
            for sentence in re.split(r"(?<=[.:])\s", text):
                if re.search(r"(?i)\brest(s|ing)?\b", sentence):
                    self.assertNotRegex(sentence, r"(?i)\bfresh\b", key)

    def test_a_death_sends_one_to_sleep(self):
        line = "Sleep mends the weariness that comes with it."
        self.assertIn(line, death_contract.help_text())
        self.assertIn(line, death_contract.death_message(self.room1))
        self.assertIn(line, death_contract.death_message(None))

    def test_stop_ends_a_sleep_and_not_a_fall_just_now(self):
        text = self.shown(CmdStop)
        self.assertIn("a rest, a sleep, the tending of a wound", text)
        self.assertIn("what you have slept is not", text)
        self.assertIn("A body that has just fallen from weariness cannot get up at once.", text)
        self.assertNotIn("cannot stop lying", text)

    def test_repair_names_the_bedroll(self):
        text = self.shown(CmdRepair)
        self.assertIn("tents and bedrolls", text)
        self.assertIn("A garment, a tent or a bedroll is patched with cloth and twine", text)
        self.assertIn("what lies in a sack must be taken out of it", text)


class TestNoBelongings(RollBase):

    def test_the_room_is_told_of_no_roll(self):
        for condition in (100, 1, 0):
            self.roll(condition)
            self.body(20, 30, bedded=False)
            with captured_messages(self.char2) as room:
                sleep.lie_down(self.char1)
                self.world.run(5 * MINUTE)
                sleep.get_up(self.char1)
                self.world.run(0)
                sleep.lie_down(self.char1)
                self.log_out()
                self.world.run(8 * HOUR / 4)
                self.log_in()
                self.world.run(0)
            room = " ".join(room)
            self.assertIn("lies down to sleep", room)
            self.assertIn("wakes and gets up", room)
            for word in ("roll", "bedding", "ground", "rested", "stiff", "worn"):
                self.assertNotIn(word, room, condition)
            for thing in self.char1.contents:
                thing.delete()

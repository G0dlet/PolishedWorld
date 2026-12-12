"""
Projectiles PJ-T25 (PJD14): `help shooting`, and the help of the four
commands it sits beside.

Each class names the bug it pressures:

    TestHelpShootingAnswers  the topic not listed, or listed and unreachable:
                             an import in `world/help_entries.py` that fails
                             with ImportError makes Evennia skip EVERY file
                             entry in silence, so `help death`, `help
                             chargen` and `help alpha` are asked here too
    TestShootingText         a word typed into the text that the code owns
                             and later changes -- the steps' names, the
                             bow's want of arrows, the tactics' names -- or
                             a figure in it (PJD14: no figure)
    TestTheCommandsHelp      the four docstrings not pointing at the topic,
                             a figure typed into `help aim`, or the bow's
                             sentence left in `help shoot`, where nothing
                             reads the table

The topic's text is built when `world/help_entries.py` is imported, so a
changed constant reaches `help shooting` at the next reload; the text tests
call `shooting_help.help_text()` directly, as `help death`'s do.
"""

import re
from types import MappingProxyType
from unittest import mock

from evennia.commands.default.help import CmdHelp
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.default_cmdsets import CharacterCmdSet

# Words of each topic that only that topic says; the expected words are
# written out by hand, never read from the code under test (lesson 74).
TOPICS = {
    "shooting": "knows nothing of a sling",
    "death": "Your claim",
    "chargen": "characteristics",
    "alpha": "closed alpha",
}


class TestHelpShootingAnswers(EvenniaCommandTest):
    def test_each_topic_answers(self):
        for name, words in TOPICS.items():
            with self.subTest(topic=name):
                out = self.call(CmdHelp(), name, cmdset=CharacterCmdSet())
                self.assertIn(words, out)

    def test_the_alias_answers(self):
        out = self.call(CmdHelp(), "distance", cmdset=CharacterCmdSet())
        self.assertIn(TOPICS["shooting"], out)

    def test_help_shoot_is_still_the_command(self):
        # A topic whose key begins with *shoot* must not take the command's
        # own help.
        out = self.call(CmdHelp(), "shoot", cmdset=CharacterCmdSet())
        self.assertIn("Usage:", out)
        self.assertIn("shoot <target>", out)

    def test_listed_once_with_its_key_alias_and_category(self):
        from world.help_entries import HELP_ENTRY_DICTS

        entries = [d for d in HELP_ENTRY_DICTS if d["key"] == "shooting"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["aliases"], ["distance"])
        self.assertEqual(entries[0]["category"], "Combat")


class TestShootingText(EvenniaTest):
    def setUp(self):
        super().setUp()
        from world import shooting_help

        self.shooting_help = shooting_help
        self.text = shooting_help.help_text()

    def test_no_figure(self):
        self.assertIsNone(re.search(r"\d", self.text), self.text)

    def test_the_steps_as_shipped(self):
        self.assertIn("stand |wclose|n or |wopen|n", self.text)
        self.assertIn("begins |wopen|n unless", self.text)
        self.assertIn("everything stands |wclose|n", self.text)

    def test_the_steps_follow_the_distance(self):
        from world import distance

        with mock.patch.multiple(
                distance, CLOSE="near", OPEN="far", STEPS=("near", "far")):
            text = self.shooting_help.help_text()
        self.assertIn("stand |wnear|n or |wfar|n", text)
        self.assertIn("begins |wfar|n unless", text)
        self.assertIn("everything stands |wnear|n", text)
        self.assertNotIn("|wclose|n", text)
        self.assertNotIn("|wopen|n", text)

    def test_the_bow_has_no_arrow(self):
        self.assertIn("A bow takes arrows, and none are made yet", self.text)

    def test_the_bows_sentence_goes_with_an_arrows_row(self):
        from world import gear

        arrow = MappingProxyType({"kind": "arrow", "spent": False})
        table = MappingProxyType({**gear.AMMUNITION, "arrow": arrow})
        with mock.patch.object(gear, "AMMUNITION", table):
            text = self.shooting_help.help_text()
        self.assertNotIn("bow", text)
        self.assertNotIn("none are made", text)

    def test_the_sling_takes_bullets_of_clay(self):
        self.assertIn("|wThe sling|n takes bullets of clay", self.text)

    def test_guarded_as_tactics_says_it(self):
        from world import melee

        self.assertEqual((melee.GUARDED, melee.AGGRESSIVE), ("guarded", "aggressive"))
        self.assertIn(
            "|wguarded|n keeps a Combat Action back to defend with, so one "
            "who has few may not shoot once the animal is on them",
            self.text)
        self.assertIn("|waggressive|n", self.text)

    def test_the_den_and_the_animal_that_closes(self):
        self.assertIn("a den under the stone", self.text)
        self.assertIn("An animal with a temper", self.text)

    def test_hunt_and_the_rabbit(self):
        self.assertIn(
            "|whunt|n knows nothing of a sling, and for a rabbit it is the "
            "surer way", self.text)


class TestTheCommandsHelp(EvenniaTest):
    def _doc(self, name):
        from commands import melee_commands

        return getattr(melee_commands, name).__doc__

    def test_each_points_at_the_topic(self):
        for name in ("CmdAttack", "CmdShoot", "CmdLoad", "CmdAim"):
            with self.subTest(command=name):
                self.assertTrue(
                    self._doc(name).rstrip().endswith("See |whelp shooting|n."),
                    self._doc(name))

    def test_no_figure_in_aim(self):
        self.assertIsNone(re.search(r"\d", self._doc("CmdAim")))
        self.assertNotIn("three", self._doc("CmdAim"))

    def test_the_bow_is_the_topics(self):
        self.assertNotIn("bow", self._doc("CmdShoot"))

"""
The line when the cold or the heat changes, and `help warmth`. Cold and Heat,
Task TH-T3 (docs/PolishedWorld_Cold_And_Heat_Decomposition.md, KP1, THD7).

WHY THIS MODULE EXISTS
----------------------
`status` names the state to one who asks. The line is for one who does not: it
comes when it gets worse and when it lets go, and is silent in between, since
the stress is set anew at every tick and a line in the wrong place is one every
ten minutes.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Each of the six words has its line, told once and not at the next tick; a
  jump past a word tells the last one alone.
- An easing to a milder word is silent; *comfortable* has a line for the side
  it came from, and none when nothing was wrong.
- From cold straight to heat is worse, whatever the count on either side.
- Where it is said: at the tick, at `wear` and at `remove`, after the deed's
  own line, and never at a step.
- Who is not told, and is told later instead: a body that is dying, whose
  clothes come off one by one, and a character still in the creation menu.
- A reload and a login start from *comfortable*, so a cold body is told again
  and yesterday's cold does not let go today.
- `help warmth` answers by its key and its aliases, names no figure, and takes
  its words and costs from `thermal`, and those of the wet from `wet` (Wet
  Decomposition WTD8).

The lines are typed here by hand and not read from `thermal`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_comfort_lines
"""

import re
from unittest import mock

from evennia.commands.default.help import CmdHelp
from evennia.contrib.game_systems.clothing.clothing import CmdRemove, CmdWear
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.default_cmdsets import CharacterCmdSet
from typeclasses.clothing import ClothingWithBuffs
from world import survival_ticker, thermal, wet

WORN = "world.thermal.worn_warmth"

CHILLY = "|yGooseflesh rises on your arms.|n"
COLD = "|yThe cold has found its way in, and you hunch against it.|n"
VERY_COLD = "|yYou are shivering, and you cannot stop.|n"
WARM = "|yYou are too warm in what you wear.|n"
HOT = "|ySweat runs down your back.|n"
SWELTERING = "|yThe heat sits on your chest, and every breath is heavy.|n"
COLD_GONE = "|gThe cold lets go of you.|n"
HEAT_GONE = "|gThe heat lets go of you.|n"
LINES = (CHILLY, COLD, VERY_COLD, WARM, HOT, SWELTERING, COLD_GONE, HEAT_GONE)


def _garment(wearer, slot, warmth=1, worn=True):
    piece = create_object(ClothingWithBuffs, key=f"{slot} piece", location=wearer)
    piece.db.clothing_type = slot
    piece.db.warmth = warmth
    piece.db.worn = worn
    return piece


class _Heard:
    """What char1 is told while `deed` runs, in order."""

    def heard(self, deed, *args):
        with mock.patch.object(self.char1, "msg") as msg:
            deed(*args)
        said = []
        for call in msg.call_args_list:
            text = call.args[0] if call.args else call.kwargs.get("text")
            if isinstance(text, tuple):
                text = text[0]
            if text:
                said.append(str(text))
        return said

    def lines(self, deed, *args):
        """Of what is heard, the lines about warmth."""
        return [text for text in self.heard(deed, *args) if text in LINES]

    def at(self, regime, worn):
        """The warmth lines of one recomputation in this climate, so dressed."""
        self.room1.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            return self.lines(thermal.apply_thermal_stress, self.char1)


class TestTheLine(_Heard, EvenniaTest):
    def test_each_word_has_its_line_once(self):
        for regime, worn, line in (
            ("cold", 3, CHILLY), ("cold", 2, COLD), ("cold", 1, VERY_COLD),
            ("hot", 2, WARM), ("hot", 3, HOT), ("hot", 4, SWELTERING),
        ):
            with self.subTest(line=line):
                self.char1.ndb.comfort_told = None
                self.assertEqual(self.at(regime, worn), [line])
                self.assertEqual(self.at(regime, worn), [])

    def test_step_by_step_each_worsening_is_told(self):
        said = [self.at("cold", worn) for worn in (4, 3, 2, 1)]
        self.assertEqual(said, [[], [CHILLY], [COLD], [VERY_COLD]])

    def test_colder_than_the_last_word_is_silent(self):
        self.at("cold", 1)                              # three stacks
        self.assertEqual(self.at("cold", 0), [])        # four, the same word

    def test_an_easing_is_silent_and_a_new_fall_is_told(self):
        self.at("cold", 0)
        self.assertEqual(self.at("cold", 2), [])
        self.assertEqual(self.at("cold", 3), [])
        self.assertEqual(self.at("cold", 2), [COLD])

    def test_comfort_is_told_from_each_side_once(self):
        self.at("cold", 0)
        self.assertEqual(self.at("cold", 5), [COLD_GONE])
        self.assertEqual(self.at("cold", 5), [])
        self.at("hot", 3)
        self.assertEqual(self.at("hot", 1), [HEAT_GONE])

    def test_comfort_from_the_start_is_silent(self):
        self.assertEqual(self.at("temperate", 2), [])

    def test_from_one_side_to_the_other_is_worse(self):
        self.at("cold", 0)
        self.assertEqual(self.at("hot", 2), [WARM])     # one stack, after four
        self.at("hot", 5)
        self.assertEqual(self.at("temperate", 0), [CHILLY])

    def test_after_a_reload_it_is_told_again(self):
        self.at("cold", 0)
        self.char1.ndb.comfort_told = None              # what a reload leaves
        self.assertEqual(self.at("cold", 0), [VERY_COLD])


class TestWhereItIsSaid(_Heard, EvenniaCommandTest):
    def test_the_tick_tells_and_a_step_does_not(self):
        self.room1.db.thermal_regime = "cold"
        self.room2.db.thermal_regime = "temperate"
        self.assertEqual(self.lines(survival_ticker._deplete_character, self.char1),
                         [VERY_COLD])
        _garment(self.char1, "top")
        self.assertEqual(self.lines(lambda: self.char1.move_to(self.room2)), [])
        self.assertEqual(self.lines(survival_ticker._deplete_character, self.char1),
                         [COLD_GONE])

    def test_wear_and_remove_tell_after_the_deed(self):
        self.room1.db.thermal_regime = "temperate"
        thermal.apply_thermal_stress(self.char1)
        hood = _garment(self.char1, "hat", worn=False)

        def run(command, key):
            cmd = command()
            cmd.caller, cmd.args, cmd.rhs = self.char1, hood.key, None
            cmd.lhs, cmd.cmdstring, cmd.session = hood.key, key, None
            cmd.func()

        for command, key, line in ((CmdWear, "wear", COLD_GONE),
                                   (CmdRemove, "remove", CHILLY)):
            with self.subTest(key=key):
                said = self.heard(run, command, key)
                self.assertEqual(said[-1], line)
                self.assertIn(hood.key, said[0])


class TestWhoIsNotTold(_Heard, EvenniaTest):
    def test_a_dying_body_is_not_told_as_its_clothes_come_off(self):
        self.room1.db.thermal_regime = "cold"
        for slot in ("hat", "top", "gloves", "shoes"):
            _garment(self.char1, slot)
        self.assertEqual(self.lines(thermal.apply_thermal_stress, self.char1), [])
        said = self.heard(self.char1.at_character_death)
        self.assertTrue(any("You have died" in text for text in said))      # receipt
        self.assertFalse([c for c in self.char1.contents if c.db.worn])     # receipt
        self.assertEqual([text for text in said if text in LINES], [])
        # Nothing counted as told, so the naked body hears of it at the tick.
        self.assertIn(VERY_COLD, self.heard(survival_ticker._deplete_character, self.char1))

    def test_one_in_the_creation_menu_is_told_when_made(self):
        self.char1.db.chargen_complete = False
        self.assertEqual(self.at("temperate", 0), [])
        self.char1.db.chargen_complete = True
        self.assertEqual(self.at("temperate", 0), [CHILLY])

    def test_a_login_starts_from_comfort(self):
        self.at("cold", 0)
        self.account.unpuppet_object(self.session)
        self.account.puppet_object(self.session, self.char1)
        self.assertEqual(self.at("cold", 5), [])        # yesterday's cold
        self.at("cold", 0)
        self.account.unpuppet_object(self.session)
        self.account.puppet_object(self.session, self.char1)
        self.assertEqual(self.at("cold", 0), [VERY_COLD])


class TestHelpWarmth(EvenniaCommandTest):
    def test_the_key_and_the_aliases_answer(self):
        for name in ("warmth", "cold", "heat", "wet", "rain"):
            with self.subTest(topic=name):
                out = self.call(CmdHelp(), name, cmdset=CharacterCmdSet())
                self.assertIn("decide how warm you are", out)

    def test_listed_once_with_its_category(self):
        from world.help_entries import HELP_ENTRY_DICTS

        entries = [d for d in HELP_ENTRY_DICTS if d["key"] == "warmth"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["aliases"], ["cold", "heat", "wet", "rain"])
        self.assertEqual(entries[0]["category"], "Survival")

    def test_the_words_and_the_costs(self):
        from world import warmth_help

        text = warmth_help.help_text()
        self.assertIn("chilly, cold, very cold", text)
        self.assertIn("warm, hot, sweltering", text)
        self.assertIn("you hunger and tire faster", text)
        self.assertIn("you thirst and tire faster", text)
        self.assertIn("damp, wet, soaked", text)
        self.assertIn("your clothes warm you less", text)
        self.assertIn("it chills your bare skin", text)
        self.assertIsNone(re.search(r"\d", text), text)

    def test_what_wets_and_what_dries(self):
        from world import warmth_help

        text = warmth_help.help_text()
        paragraph, = (part for part in text.split("\n\n") if part.startswith("|wWet|n"))
        for word in ("rain", "snow", "hood", "roof", "clear weather", "fog", "fire"):
            with self.subTest(word=word):
                self.assertIn(word, paragraph)

    def test_the_words_follow_thermal(self):
        from world import warmth_help

        with mock.patch.dict(thermal.WORDS, cold=("nippy", "raw", "bitter")), \
                mock.patch.dict(thermal.COSTS, heat="you wilt"):
            text = warmth_help.help_text()
        self.assertIn("nippy, raw, bitter", text)
        self.assertIn("you wilt", text)
        self.assertNotIn("very cold", text)

    def test_the_words_of_the_wet_follow_wet(self):
        from world import warmth_help

        with mock.patch.object(wet, "WORDS", ("moist", "wringing", "drowned")), \
                mock.patch.object(wet, "CLOTHES_COST", "your wool hangs"), \
                mock.patch.object(wet, "BARE_COST", "you turn blue"):
            text = warmth_help.help_text()
        self.assertIn("moist, wringing, drowned", text)
        self.assertIn("your wool hangs", text)
        self.assertIn("you turn blue", text)
        self.assertNotIn("soaked", text)

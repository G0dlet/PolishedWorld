"""
What is said of an exchange (Close Combat Decomposition ML-T15; ML5, TR3,
TR4, MLD11): `world/melee.py`'s lines, chosen by the exchange's record and
said by `_say`, which the beat calls after `exchange` has answered.

- **TestTheLines** -- each outcome as the attacker, the defender, a stranger
  and one who has recognised the attacker read it: a miss (a stalemate, no
  defence, a parry made against a miss), a dodge and a whole parry, to the
  two alone; a hit opened by `STRIKE` or `THROUGH` and ended by
  `NO_WEIGHT`, `GLANCES`, `HURT` or `WOUNDED`, the last two to the room
  (ML5); and no number in any line (Tone Guide §7).
- **TestArticles** -- a creature's *the* and a statue opening a line with
  its capital (MLD11, through `names.InSentence`).
- **TestSpoken** -- the body's own line is the exchange's: nothing from ML
  at a death, a creature's lost test at 0 or table test, or a character
  knocked out (MLD11's reading of ML18); a table row or a stored state
  wounds, and a creature's plain blow hurts -- read from the door's answer.
- **TestLessons** -- each lesson its learner's own message, after the line:
  the attacker's, the defender's, each wound's Resilience test's (ML20,
  WN8); nothing for None or an empty text.
- **TestThroughTheBeat** -- a real exchange through `_beat`, the dice fixed:
  at a miss the two read one line and the room none (red before green); a
  hurting blow, one line to each receiver.

char2 has no session and is a statue (PV1), so every line naming her shows
a statue's name; char3 is a stranger and char4 has recognised char1. The
expected names are each body's own `name_in_sentence` for the reader, so a
test reads the template and the role keys, not the names' rules, which are
tests/test_names_room_messages.py's.

Red before green: against `d48a12a` every test here fails or errors, since
`world.melee` has no `_say` and its beat says nothing of a blow; only
`test_no_number_in_any_line` errors there for want of the lines.

    evennia test --settings settings.py tests.test_melee_lines
"""

import re
from unittest import mock

from evennia.utils.create import create_object

from world import melee, skillcheck
from tests.test_melee_beat import DIE, _Beat, heard
from tests.test_melee_exchange import CHARACTER, CHEST, D100, DICE, WHERE

RECOG = "mia of the Ford"    # char4's recog of char1
SEEN_BY_RECOG = "Mia of the Ford"   # as `$You()` opens a line with it
LINES = ("MISS", "DODGED", "PARRIED", "STRIKE", "THROUGH",
         "NO_WEIGHT", "GLANCES", "HURT", "WOUNDED")


def record(**fields):
    """An `Exchange` with every field quiet unless the test sets it."""
    base = dict(
        style=None, weapon=None, defence=melee.EVADE, parry=None,
        modifiers=melee.Modifiers(0, 0, False), attack=None, defended=None,
        winner=None, levels=0, hit=False, location=None, rolled=0, parried=0,
        armour=0, through=0, outcome=None, attacker_improved=None,
        defender_improved=None)
    base.update(fields)
    return melee.Exchange(**base)


def hit(**fields):
    """A hit through a lost Evade, with `rolled` and `through` as given."""
    return record(hit=True, winner=skillcheck.ATTACKER, location="chest", **fields)


def parried(rolled, parried, **fields):
    """A hit met by a parry made, taking `parried` of `rolled`."""
    return record(hit=True, defence=melee.PARRY, defended={"success": True},
                  winner=skillcheck.ATTACKER, location="chest", rolled=rolled,
                  parried=parried, **fields)


def creature_answer(**fields):
    """A creature's door answer, its seven keys (CE9)."""
    answer = {"dies": False, "hit_points": 5, "test": None, "state": None,
              "row": None, "effects": (), "row_test": None}
    answer.update(fields)
    return answer


def wound(unconscious=False, test=None):
    """One wound in a character's door answer, as far as the lines read it."""
    return {"location": "chest", "level": "serious", "test": test, "state": None,
            "unconscious": unconscious, "minutes": None, "clock": False,
            "dies": False, "glancing": False}


def cap(text):
    """`$You()`'s capital: the first character only."""
    return text[:1].upper() + text[1:]


class _Lines(_Beat):
    """char1 against char2 or the rabbit; char3 a stranger, char4 a recogniser."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)
        self.char4 = create_object(CHARACTER, key="Char4", location=self.room1,
                                   home=self.room1)
        self.char4.recog.add(self.char1, RECOG)

    def say(self, rec, defender=None):
        """`_say` for one record; each reader's lines, in order."""
        defender = defender or self.char2
        with heard(self.char1, defender, self.char3, self.char4) as seen:
            melee._say(self.char1, defender, rec, self.room1)
        return seen

    def name(self, body, reader):
        return body.name_in_sentence(reader)

    def assertToTheTwo(self, seen, attacker, defender, against=None):
        """The two read their lines; the stranger and the recogniser nothing."""
        against = against or self.char2
        self.assertEqual(seen[self.char1], [attacker])
        self.assertEqual(seen[against], [defender])
        self.assertEqual((seen[self.char3], seen[self.char4]), ([], []))

    def assertToTheRoom(self, seen, ending, opening="strike"):
        """All four read one line: `STRIKE` or `THROUGH`, then `ending`."""
        c1, c2 = self.char1, self.char2
        if opening == "strike":
            def third(reader):
                return f"{cap(self.name(c1, reader))} strikes {self.name(c2, reader)}"
            mine = f"You strike {self.name(c2, c1)}"
            theirs = f"{cap(self.name(c1, c2))} strikes you"
        else:
            def third(reader):
                return (f"{cap(self.name(c1, reader))} beats down "
                        f"{self.name(c2, reader)}'s guard")
            mine = f"You beat down {self.name(c2, c1)}'s guard"
            theirs = f"{cap(self.name(c1, c2))} beats down your guard"
        self.assertEqual(seen[c1], [mine + ending])
        self.assertEqual(seen[c2], [theirs + ending])
        self.assertEqual(seen[self.char3], [third(self.char3) + ending])
        self.assertEqual(seen[self.char4], [third(self.char4) + ending])
        self.assertIn(SEEN_BY_RECOG, seen[self.char4][0])    # the recognised name


class TestTheLines(_Lines):

    def test_a_miss(self):
        c1, c2 = self.char1, self.char2
        cases = {
            "a stalemate": record(),
            "no defence": record(defence=melee.NONE),
            "a parry made against a miss": record(
                defence=melee.PARRY, defended={"success": True},
                winner=skillcheck.DEFENDER),
        }
        for case, rec in cases.items():
            with self.subTest(case=case):
                self.assertToTheTwo(
                    self.say(rec),
                    f"You strike at {self.name(c2, c1)} and miss.",
                    f"{cap(self.name(c1, c2))} strikes at you and misses.")

    def test_a_dodge(self):
        c1, c2 = self.char1, self.char2
        self.assertToTheTwo(
            self.say(record(winner=skillcheck.DEFENDER)),
            f"{cap(self.name(c2, c1))} twists aside from your blow.",
            f"You twist aside from {self.name(c1, c2)}'s blow.")

    def test_a_whole_parry(self):
        c1, c2 = self.char1, self.char2
        self.assertToTheTwo(
            self.say(parried(4, 4)),
            f"{cap(self.name(c2, c1))} catches your blow and turns it aside.",
            f"You catch {self.name(c1, c2)}'s blow and turn it aside.")

    def test_no_weight_behind_it(self):
        c1, c2 = self.char1, self.char2
        self.assertToTheTwo(
            self.say(hit(rolled=0)),
            f"You strike {self.name(c2, c1)}, but there is no weight behind it.",
            f"{cap(self.name(c1, c2))} strikes you, but there is no weight behind it.")

    def test_the_armour_takes_it(self):
        c1, c2 = self.char1, self.char2
        self.assertToTheTwo(
            self.say(hit(rolled=3, armour=3)),
            f"You strike {self.name(c2, c1)}, but the blow glances off.",
            f"{cap(self.name(c1, c2))} strikes you, but the blow glances off.")

    def test_through_a_parry_and_the_armour_takes_the_rest(self):
        c1, c2 = self.char1, self.char2
        self.assertToTheTwo(
            self.say(parried(4, 2, armour=2)),
            f"You beat down {self.name(c2, c1)}'s guard, but the blow glances off.",
            f"{cap(self.name(c1, c2))} beats down your guard, but the blow glances off.")

    def test_a_blow_that_hurts_reaches_the_room(self):
        self.assertToTheRoom(
            self.say(hit(rolled=4, through=4, outcome={"dies": False, "wounds": []})),
            ", and the blow goes home.")

    def test_through_a_parry_a_blow_that_hurts(self):
        self.assertToTheRoom(
            self.say(parried(6, 3, through=3, outcome={"dies": False, "wounds": []})),
            ", and the blow goes home.", opening="through")

    def test_a_blow_that_wounds_reaches_the_room(self):
        self.assertToTheRoom(
            self.say(hit(rolled=8, through=8,
                         outcome={"dies": False, "wounds": [wound()]})),
            ", and the blow goes deep.")

    def test_no_number_in_any_line(self):
        for name in LINES:
            with self.subTest(line=name):
                self.assertIsNone(re.search(r"\d", getattr(melee, name)))


class TestArticles(_Lines):

    def test_a_creature_takes_the(self):
        seen = self.say(hit(rolled=1, through=1, outcome=creature_answer()),
                        defender=self.target)
        self.assertEqual(seen[self.char1], ["You strike the rabbit, and the blow goes home."])
        self.assertEqual(
            seen[self.char3],
            [f"{cap(self.name(self.char1, self.char3))} strikes the rabbit, "
             "and the blow goes home."])

    def test_a_statue_opens_a_line_with_its_capital(self):
        self.assertTrue(self.char2.is_statue)     # premise: no session
        seen = self.say(record(winner=skillcheck.DEFENDER))
        line = seen[self.char1][0]
        self.assertTrue(line.startswith("The "), line)
        self.assertIn("stone statue", line)


class TestSpoken(_Lines):

    def assertSilent(self, rec, defender):
        seen = self.say(rec, defender=defender)
        self.assertEqual(
            [seen[body] for body in (self.char1, defender, self.char3, self.char4)],
            [[], [], [], []])

    def test_a_death(self):
        self.assertSilent(hit(rolled=9, through=9, outcome=creature_answer(dies=True)),
                          self.target)

    def test_a_creatures_test_at_zero_lost(self):
        self.assertSilent(
            hit(rolled=8, through=8, outcome=creature_answer(
                hit_points=0, test={"success": False}, state="dying")),
            self.target)

    def test_a_creatures_table_test_lost(self):
        self.assertSilent(
            hit(rolled=6, through=6, outcome=creature_answer(
                row=7, row_test={"success": False}, state="out")),
            self.target)

    def test_a_character_knocked_out(self):
        self.assertSilent(
            hit(rolled=8, through=8,
                outcome={"dies": False, "wounds": [wound(unconscious=True)]}),
            self.char2)

    def test_a_table_row_or_a_state_wounds(self):
        cases = {
            "a row, its test won": creature_answer(row=3, row_test={"success": True}),
            "a row with no test": creature_answer(row=12),
            "standing at 0": creature_answer(
                hit_points=0, test={"success": True}, state="standing"),
        }
        for case, answer in cases.items():
            with self.subTest(case=case):
                seen = self.say(hit(rolled=6, through=6, outcome=answer),
                                defender=self.target)
                self.assertEqual(seen[self.char1],
                                 ["You strike the rabbit, and the blow goes deep."])

    def test_a_creatures_plain_blow_hurts(self):
        seen = self.say(hit(rolled=2, through=2, outcome=creature_answer()),
                        defender=self.target)
        self.assertEqual(seen[self.char1], ["You strike the rabbit, and the blow goes home."])


class TestLessons(_Lines):

    def feedback(self, body, texts):
        """`_improvement_feedback` answering `texts[result["skill_key"]]`."""
        patcher = mock.patch.object(
            body, "_improvement_feedback",
            side_effect=lambda result: texts[result["skill_key"]])
        spy = patcher.start()
        self.addCleanup(patcher.stop)
        return spy

    def test_the_attackers_lesson_after_the_line(self):
        lesson = {"skill_key": "unarmed", "rolled": True}
        spy = self.feedback(self.char1, {"unarmed": "UNARMED"})
        seen = self.say(hit(rolled=4, through=4, outcome={"dies": False, "wounds": []},
                            attacker_improved=lesson))
        self.assertEqual(seen[self.char1][1:], ["UNARMED"])
        spy.assert_called_once_with(lesson)
        self.assertEqual(len(seen[self.char3]), 1)     # the learner's alone

    def test_the_defenders_lesson_after_the_line(self):
        lesson = {"skill_key": "evade", "rolled": True}
        self.feedback(self.char2, {"evade": "EVADE"})
        seen = self.say(record(winner=skillcheck.DEFENDER, defender_improved=lesson))
        self.assertEqual(seen[self.char2][1:], ["EVADE"])
        self.assertEqual(len(seen[self.char1]), 1)

    def test_a_wounds_resilience_lesson_last(self):
        evade = {"skill_key": "evade", "rolled": True}
        resilience = {"skill_key": "resilience", "rolled": True}
        self.feedback(self.char2, {"evade": "EVADE", "resilience": "RESILIENCE"})
        outcome = {"dies": False, "wounds": [wound(test={"improved": resilience})]}
        seen = self.say(parried(9, 3, through=6, outcome=outcome,
                                defender_improved=evade))
        self.assertEqual(seen[self.char2][1:], ["EVADE", "RESILIENCE"])

    def test_nothing_for_none_or_an_empty_text(self):
        spy = self.feedback(self.char1, {"unarmed": ""})
        seen = self.say(hit(rolled=0))
        spy.assert_not_called()
        self.assertEqual(len(seen[self.char1]), 1)
        seen = self.say(hit(rolled=0, attacker_improved={"skill_key": "unarmed"}))
        self.assertEqual(len(seen[self.char1]), 1)


class TestThroughTheBeat(_Lines):

    def beat_for_real(self, marker, d100, dice=()):
        """One beat with the real exchange and the dice in hand."""
        with mock.patch(D100, side_effect=list(d100)), \
                mock.patch(DICE, side_effect=list(dice)), \
                mock.patch(WHERE, return_value=CHEST), \
                heard(self.char1, self.char3, self.char4) as seen:
            melee._beat(self.char1, marker)
        return seen

    def test_a_miss_is_the_twos_alone(self):
        marker = self.begin()
        seen = self.beat_for_real(marker, d100=(80, 80))
        self.assertEqual(seen[self.char1], ["You strike at the rabbit and miss."])
        self.assertEqual((seen[self.char3], seen[self.char4]), ([], []))

    def test_a_blow_that_hurts_is_one_line_to_each(self):
        marker = self.begin()
        with mock.patch.object(self.char1, "attempt_skill_improvement", return_value=None):
            seen = self.beat_for_real(marker, d100=(10, 80), dice=(1,))
        self.assertEqual(seen[self.char1], ["You strike the rabbit, and the blow goes home."])
        self.assertEqual(len(seen[self.char3]), 1)
        self.assertEqual(len(seen[self.char4]), 1)
        self.assertIn("strikes the rabbit, and the blow goes home.", seen[self.char3][0])

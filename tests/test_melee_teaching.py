"""
tests/test_melee_teaching.py
============================
What the exchange teaches: Close Combat Decomposition §8, ML-T13b (ML20,
WN8, CS4, HB1, MLD8). The blow itself is `tests/test_melee_exchange.py`'s,
whose fixture this module reads through the module, so its classes are not
run twice.

WHAT IT COVERS
--------------
- **TestTheAttack** -- a hit teaches the style with the attack's own dict;
  Unarmed teaches `unarmed`; a miss teaches nothing; a helpless body's
  critical rolls no die and teaches nothing (HB1).
- **TestTheDefence** -- an Evade won teaches `evade` with the defender's
  own dict; an Evade lost, both having succeeded, teaches the loser
  nothing; a stalemate teaches nobody; a parry made teaches its style,
  against a hit (both learn) and against a miss (p. 129); a failed parry
  and no defence teach the defender nothing.
- **TestACreature** -- a rabbit that wins its Evade learns nothing and
  raises nothing (MLD8).
- **TestTheRecord** -- `attacker_improved` and `defender_improved` are the
  engine's answers.
- **TestTheGate** -- a second hit inside 30 seconds is called and gated
  (CS4).
- **TestTheOrder** -- the lessons are written before the door (ML6).
- **TestResilienceThroughTheExchange** -- a blow that wounds, a test won,
  and the lesson in the door's answer (WN8).

The lessons are read through a spy on `Character.attempt_skill_improvement`
that runs the real gate, so each call's body, key and dict are seen -- the
dict by identity -- and its answer is the engine's. The engine's own die is
`world.improvement.randint`, which no test patches: the d100 lists stay
exact for the exchange's rolls, and the engine's roll decides how much is
banked, never whether the call is made.

Red before green: against `fc5b688` every test fails or errors -- the
record has no `attacker_improved` and nothing calls the spy.

    evennia test --settings settings.py tests.test_melee_teaching
"""

from unittest import mock

from tests import test_melee_exchange as fixture
from typeclasses.characters import Character
from world import melee, skillcheck, wounds


class _Teaching(fixture._Exchange):
    """The exchange's fixture, and a spy on the gate that still runs it."""

    def setUp(self):
        super().setUp()
        teach = mock.patch.object(Character, "attempt_skill_improvement", autospec=True,
                                  side_effect=Character.attempt_skill_improvement)
        self.teach = teach.start()
        self.addCleanup(teach.stop)

    def lessons(self):
        """Each call as (body, key, dict)."""
        return [call.args[:3] for call in self.teach.call_args_list]

    def assert_taught(self, *expected):
        """The calls, in order, each dict by identity."""
        got = self.lessons()
        self.assertEqual([(body, key) for body, key, _ in got],
                         [(body, key) for body, key, _ in expected])
        for (_, _, roll), (_, _, want) in zip(got, expected):
            self.assertIs(roll, want)


class TestTheAttack(_Teaching):
    def test_a_hit_teaches_the_style_with_its_own_roll(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertTrue(record.hit)                                   # premise
        self.assert_taught((self.char1, record.style, record.attack))

    def test_unarmed_teaches_unarmed(self):
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(2,))
        self.assertIsNone(record.style)                               # premise
        self.assert_taught((self.char1, "unarmed", record.attack))

    def test_a_miss_teaches_nothing(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(60,))
        self.assertFalse(record.hit)                                  # premise
        self.teach.assert_not_called()

    def test_a_helpless_critical_teaches_nothing(self):
        self.hold(self.char1, "club")
        self.char2.db.collapsed = True
        record = self.strike(dice=(2,))
        self.assertEqual((record.defence, record.hit), (melee.HELPLESS, True))   # premise
        self.teach.assert_not_called()
        self.assertIsNone(record.attacker_improved)


class TestTheDefence(_Teaching):
    def setUp(self):
        super().setUp()
        self.club = self.hold(self.char1, "club")

    def test_an_evade_won_teaches_evade_with_the_defenders_own_roll(self):
        record = self.strike(d100=(60, 30))
        self.assertEqual(record.winner, skillcheck.DEFENDER)          # premise
        self.assert_taught((self.char2, "evade", record.defended))

    def test_an_evade_lost_teaches_the_loser_nothing(self):
        record = self.strike(d100=(30, 20), dice=(4,))
        self.assertTrue(record.defended["success"])                   # premise: both made
        self.assert_taught((self.char1, record.style, record.attack))

    def test_a_stalemate_teaches_nobody(self):
        record = self.strike(d100=(60, 50))
        self.assertIsNone(record.winner)                              # premise
        self.teach.assert_not_called()

    def test_a_parry_made_against_a_hit_teaches_both(self):
        self.hold(self.char2, "club", value=fixture.DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.hit), (melee.PARRY, True))      # premise
        style = melee.fighting_with(self.char2).style
        self.assert_taught((self.char1, record.style, record.attack),
                           (self.char2, style, record.defended))

    def test_a_parry_made_against_a_miss_teaches_its_style(self):
        self.hold(self.char2, "stone_knife", value=fixture.DODGE)
        record = self.strike(d100=(60, 20))
        self.assertEqual((record.hit, record.defended["success"]), (False, True))  # premise
        style = melee.fighting_with(self.char2).style
        self.assert_taught((self.char2, style, record.defended))

    def test_a_failed_parry_teaches_the_defender_nothing(self):
        self.hold(self.char2, "stone_knife", value=fixture.DODGE)
        record = self.strike(d100=(30, 60), dice=(5,))
        self.assertEqual(record.defence, melee.PARRY)                 # premise
        self.assert_taught((self.char1, record.style, record.attack))

    def test_no_defence_teaches_the_defender_nothing(self):
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertEqual(record.defence, melee.NONE)                  # premise
        self.assert_taught((self.char1, record.style, record.attack))
        self.assertIsNone(record.defender_improved)


class TestACreature(_Teaching):
    def test_a_rabbit_that_wins_its_evade_learns_nothing(self):
        self.hold(self.char1, "club")
        rabbit = self.rabbit(evade=50)
        record = self.strike(rabbit, d100=(60, 30))
        self.assertEqual(record.winner, skillcheck.DEFENDER)          # premise
        self.assertIsNone(record.defender_improved)
        self.teach.assert_not_called()


class TestTheRecord(_Teaching):
    def test_the_two_fields_are_the_engines_answers(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertTrue(record.attacker_improved["rolled"])
        self.assertGreater(record.attacker_improved["xp_gained"], 0)
        self.assertIsNone(record.defender_improved)


class TestTheGate(_Teaching):
    def test_a_second_hit_inside_30_seconds_is_called_and_gated(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        # A point each, so the chest stays above 0 and no wound test rolls.
        first = self.strike(d100=(30,), dice=(1,))
        self.now += melee.ROUND_SECONDS
        self.drain(self.char2)
        second = self.strike(d100=(30,), dice=(1,))
        self.assertEqual((first.hit, second.hit), (True, True))       # premise
        self.assertIsNotNone(first.attacker_improved)
        self.assertIsNone(second.attacker_improved)
        self.assertEqual(self.teach.call_count, 2)


class TestTheOrder(_Teaching):
    def test_the_lessons_are_written_before_the_door(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        taught_at_the_door = []
        real = self.char2.apply_health_damage

        def door(*args, **kwargs):
            taught_at_the_door.append(self.teach.call_count)
            return real(*args, **kwargs)

        with mock.patch.object(self.char2, "apply_health_damage", side_effect=door):
            record = self.strike(d100=(30,), dice=(4,))
        self.assertEqual(record.through, 4)                           # premise
        self.assertEqual(taught_at_the_door, [1])


class TestResilienceThroughTheExchange(_Teaching):
    def test_a_test_won_teaches_resilience_in_the_doors_answer(self):
        self.hold(self.char1, "club")
        self.skill(self.char2, "resilience", 60)
        serious = wounds.maxima_of(self.char2)["right_arm"]
        record = self.strike(d100=(30, 60, 45), dice=(serious,), where=fixture.RIGHT_ARM)
        (wound,) = record.outcome["wounds"]
        test = wound["test"]
        self.assertTrue(test["resisted"])                             # premise
        self.assertTrue(test["improved"]["rolled"])
        self.assert_taught((self.char1, record.style, record.attack),
                           (self.char2, "resilience", test["resisting"]))

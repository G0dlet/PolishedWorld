"""
The aim's bonus, and what breaks it (Projectiles Decomposition PJ-T20b;
PJ4 (5), PJD7 (2), (3); core p. 140).

The shot that looses an aim is handed its count, `exchange(..., aimed=n)`,
and `melee.aim_bonus` -- the skill's own critical range, `max(1, ceil(value
/ 10))`, for each beat, before the modifiers -- is added to the value it is
rolled with; the call is as it was when nothing was aimed (PJ-T20b's STOPP
0, val B). An exchange that hits and is not parried, blow or shot, with or
without armour, and a leap that lays the body down, break the defender's
aim: the count to nothing, the aim going on, and `melee.AIM_BROKEN` to the
aimer alone when there was a count to lose (vals 5, C and D). A free
exchange looses an aim's shot as the beat does, with its count; the target
is told only when the free exchanges keep it in the room (val A).

- **TestTheBonus** -- `aim_bonus` at Alaric's 46 and at a skill under 10;
  the exchange at none, one, two and three beats; the critical range rises
  with it.
- **TestTheBeat** -- the task's red: a shot after three beats is rolled at
  the skill and the bonus; one beat; a shot with no aim at the skill; no
  bonus at the second shot.
- **TestWhatBreaksIt** -- a blow that lands, one on armour, a failed parry
  and a shot that lands break it; an Evade that wins and a parried blow do
  not; a count of nothing is no break; an aim ended for its shot loses its
  count; a body that does not aim.
- **TestTheLine** -- `AIM_BROKEN` to the aimer alone, in the blow's noun and
  the shot's; none for a body the door killed, or with nothing broken.
- **TestTheLeap** -- a leap won lays the aimer down and breaks the aim, its
  line after *You go down under it.*; a leap lost does not.
- **TestTheFreeShot** -- the rabbit walks out from under an aim of three:
  the free shot is handed the count, the aim over and the first shot
  marked; the rabbit that walks on is not told, the one the shot lays down
  is told once; with no mark, no shot and the aim untouched.

Red before green: against `634f784` the task's red, a shot after three
beats, is rolled at the skill alone, as a shot with no aim is; the other
tests here fail or error, `aim_bonus` and the record's `aim_broken`
missing.

    evennia test --settings settings.py tests.test_melee_aim_bonus
"""

from math import ceil
from unittest import mock

from tests.test_melee_aim import _Aim
from tests.test_melee_beat import DIE, EXCHANGE, _record, heard
from tests.test_melee_exchange import D100, DICE, DODGE, _Exchange
from tests.test_melee_leap import LOST, WON, _Leap
from tests.test_melee_shot import AIM, _Shot
from world import melee, skill_base, skillcheck, timed_actions
from world import creature_wounds as cw


def _expected(value, aimed):
    """The book's bonus, written out apart from the code (core p. 140)."""
    return value + aimed * max(1, ceil(value / 10))


class TestTheBonus(_Shot):
    """char1's sling at `AIM` (70) shoots char2, who has no Combat Action."""

    def aimed_shot(self, aimed, d100=(97,)):
        self.drain(self.char2)
        with mock.patch(D100, side_effect=list(d100) + [97] * 4), \
                mock.patch(DICE, return_value=1), \
                mock.patch("world.melee.randint", return_value=12):
            if aimed:
                return melee.exchange(self.char1, self.char2, how=cw.HOW_SHOT, aimed=aimed)
            return melee.exchange(self.char1, self.char2, how=cw.HOW_SHOT)

    def rolled_at(self, record):
        """The skill the shot was rolled at, before the modifiers."""
        return record.attack["target"] - record.modifiers.attack

    def test_alarics_sling_gains_five_a_beat(self):
        self.assertEqual([melee.aim_bonus(46, n) for n in (0, 1, 2, 3)], [0, 5, 10, 15])

    def test_a_skill_under_ten_gains_one_a_beat(self):
        self.assertEqual([melee.aim_bonus(7, n) for n in (1, 3)], [1, 3])

    def test_no_beat_is_the_skill(self):
        self.assertEqual(self.rolled_at(self.aimed_shot(0)), AIM)

    def test_one_beat(self):
        self.assertEqual(self.rolled_at(self.aimed_shot(1)), _expected(AIM, 1))

    def test_two_beats(self):
        self.assertEqual(self.rolled_at(self.aimed_shot(2)), _expected(AIM, 2))

    def test_three_beats(self):
        self.assertEqual(self.rolled_at(self.aimed_shot(3)), 91)

    def test_the_critical_range_rises_with_it(self):
        # The fixture's shot has a modifier of its own; with it, 70 is
        # rolled against 65, a range of 7, and 77 against 72, a range of 8:
        # an 8 is a success, then a critical.
        plain = self.aimed_shot(0, d100=(8,))
        self.assertEqual(plain.attack["target"], 65)             # premise
        self.assertEqual(plain.attack["result"], skillcheck.SUCCESS)
        self.again()
        aimed = self.aimed_shot(1, d100=(8,))
        self.assertEqual(aimed.attack["result"], skillcheck.CRITICAL)

    def again(self):
        """A round later, both pools full, and a bullet to loose."""
        self.now += melee.ROUND_SECONDS
        self.bullets(self.char1, 1)


class TestTheBeat(_Aim):
    """char1 aims at the rabbit; the shot is loosed through the real exchange."""

    def sling_value(self):
        return skill_base.value_of(self.char1, melee.shooting_with(self.char1).style)

    def loose(self):
        """One beat through the real exchange, every d100 a 97; the value rolled."""
        marker = self.intent().marker
        with mock.patch(D100, return_value=97), \
                mock.patch("world.skillcheck.opposed_check",
                           wraps=skillcheck.opposed_check) as contest, \
                mock.patch("world.skillcheck.skill_check",
                           wraps=skillcheck.skill_check) as check, \
                mock.patch(DIE, return_value=1), \
                heard(self.char1, self.char2, self.target):
            melee._beat(self.char1, marker)
        self.refill()
        calls = contest.call_args_list or check.call_args_list
        self.assertTrue(calls, "no shot was rolled")             # premise
        return calls[0].args[0]

    def aimed_shot(self, beats):
        """`aim`, a load and `beats` counted, `shoot`; the loosing's value."""
        intent = self.aimed()
        self.beats(1 + beats)
        self.assertEqual(intent.aimed, beats)                     # premise
        self.shoot_at("rabbit")
        return self.loose()

    def test_the_tasks_red_a_shot_after_three_beats_is_surer(self):
        # Against `634f784` it was rolled at the skill, as a shot with none.
        self.assertEqual(self.aimed_shot(3), _expected(self.sling_value(), 3))

    def test_one_beat(self):
        self.assertEqual(self.aimed_shot(1), _expected(self.sling_value(), 1))

    def test_a_shot_with_no_aim_is_the_skill(self):
        self.shoot_at("rabbit")
        self.beats(1)                                             # the load
        self.assertEqual(self.loose(), self.sling_value())

    def test_no_bonus_at_the_second_shot(self):
        # PJM99: the bonus kept after the shot.
        self.aimed_shot(3)
        intent = self.intent()
        self.assertEqual((intent.aimed, intent.opened), (0, True))
        self.beats(1)                                             # the load
        self.assertEqual(self.loose(), self.sling_value())


class _Aimer(_Exchange):
    """char2 aims at char1, a count of two; char1 strikes or shoots."""

    COUNT = 2

    def setUp(self):
        super().setUp()
        with mock.patch(DIE, return_value=5):
            marker = melee.begin(self.char2, self.char1, how=cw.HOW_SHOT, aim=True)
        self.assertIsNotNone(marker)                              # premise
        self.aim = melee.intent_of(self.char2)
        self.aim.aimed = self.COUNT

    def assertBroken(self, record):
        self.assertTrue(record.aim_broken)
        self.assertEqual(self.aim.aimed, 0)
        self.assertTrue(self.aim.aiming)
        self.assertIs(melee.intent_of(self.char2), self.aim)

    def assertKept(self, record):
        self.assertFalse(record.aim_broken)
        self.assertEqual(self.aim.aimed, self.COUNT)


class TestWhatBreaksIt(_Aimer):

    def test_a_blow_that_lands_breaks_it(self):
        # PJM101: a blow that lands not breaking it.
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertTrue(record.hit and record.through > 0)       # premise
        self.assertBroken(record)

    def test_a_blow_on_armour_breaks_it(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        with mock.patch.object(self.char2, "armour_at", return_value=10):
            record = self.strike(d100=(30,), dice=(4,))
        self.assertEqual((record.hit, record.through), (True, 0))  # premise
        self.assertBroken(record)

    def test_an_evade_that_wins_keeps_it(self):
        self.hold(self.char1, "club")
        record = self.strike(d100=(60, 30))
        self.assertEqual((record.defence, record.hit), (melee.EVADE, False))  # premise
        self.assertKept(record)

    def test_a_parried_blow_keeps_it(self):
        # PJM100: a parried blow breaking the aim.
        self.hold(self.char1, "club")
        self.hold(self.char2, "club", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.hit), (melee.PARRY, True))  # premise
        self.assertKept(record)

    def test_a_failed_parry_breaks_it(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 60), dice=(5,))
        self.assertEqual((record.defence, record.parried), (melee.PARRY, 0))  # premise
        self.assertBroken(record)

    def test_a_count_of_nothing_is_no_break(self):
        self.aim.aimed = 0
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertFalse(record.aim_broken)
        self.assertTrue(self.aim.aiming)

    def test_an_aim_ended_for_its_shot_loses_its_count(self):
        self.assertTrue(melee.end_aim(self.char2))                # premise
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        self.assertTrue(record.aim_broken)
        self.assertEqual((self.aim.aiming, self.aim.aimed), (False, 0))

    def test_a_body_that_does_not_aim(self):
        self.hold(self.char2, "club")
        self.drain(self.char1)
        record = self.strike(d100=(30,), dice=(4,), defender=self.char1,
                             attacker=self.char2)
        self.assertTrue(record.hit)                               # premise
        self.assertFalse(record.aim_broken)


class TestAShot(_Shot, _Aimer):
    """char1's sling shoots char2, who aims."""

    def test_a_shot_that_lands_breaks_it(self):
        self.drain(self.char2)
        record = self.shoot(d100=(60,), dice=(4,))
        self.assertTrue(record.hit)                               # premise
        self.assertBroken(record)

    def test_its_line_is_the_shots(self):
        self.drain(self.char2)
        record = self.shoot(d100=(60,), dice=(4,))
        with heard(self.char1, self.char2) as seen:
            melee._say(self.char1, self.char2, record, self.room1)
        self.assertEqual(seen[self.char2][-1], "The shot throws off your aim.")
        self.assertNotIn("The shot throws off your aim.", seen[self.char1])


class TestTheLine(_Aimer):

    def said(self, record):
        with heard(self.char1, self.char2) as seen:
            melee._say(self.char1, self.char2, record, self.room1)
        return seen

    def test_to_the_aimer_alone_in_the_blows_noun(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(30,), dice=(4,))
        noun = melee._words(record.weapon)[1]
        seen = self.said(record)
        line = melee.AIM_BROKEN.format(noun=noun)
        self.assertEqual(seen[self.char2][-1], line)
        self.assertEqual(seen[self.char2].count(line), 1)
        self.assertNotIn(line, seen[self.char1])

    def test_none_for_a_body_the_door_killed(self):
        seen = self.said(_record(dies=True)._replace(aim_broken=True))
        self.assertFalse(any("aim" in line for line in seen[self.char2]), seen[self.char2])

    def test_none_for_a_body_the_door_takes_out_of_the_fight(self):
        # PJ-T20b's in-game check: the bite laid Tester2 out, the door
        # emptied his slot (*You break off the fight.*), and the line still
        # followed *the world goes dark*. The door here is the real one,
        # with the slot's interruption the laying out would bring.
        self.hold(self.char1, "club")
        self.drain(self.char2)
        door = self.char2.apply_health_damage

        def laid_out(*args, **kwargs):
            outcome = door(*args, **kwargs)
            timed_actions.interrupt(self.char2)
            return outcome

        with mock.patch.object(self.char2, "apply_health_damage", side_effect=laid_out):
            record = self.strike(d100=(30,), dice=(4,))
        self.assertTrue(record.aim_broken)                        # premise
        self.assertIsNone(melee.intent_of(self.char2))            # premise
        seen = self.said(record)
        self.assertFalse(any("aim" in line for line in seen[self.char2]), seen[self.char2])

    def test_none_when_nothing_was_broken(self):
        self.hold(self.char1, "club")
        record = self.strike(d100=(60, 30))
        seen = self.said(record)
        self.assertFalse(any("aim" in line for line in seen[self.char2]), seen[self.char2])


class TestTheLeap(_Leap):
    """The wolf leaps at char2, who aims at it, a count of two."""

    def setUp(self):
        super().setUp()
        with mock.patch(DIE, return_value=5):
            self.assertIsNotNone(melee.begin(                    # premise
                self.char2, self.wolf, how=cw.HOW_SHOT, aim=True))
        self.aim = melee.intent_of(self.char2)
        self.aim.aimed = 2

    def test_a_leap_won_breaks_it_and_says_so_after_the_fall(self):
        with heard(self.char2) as seen:
            record = self.leap(WON)
        self.assertTrue(record.fell)                              # premise
        self.assertTrue(record.aim_broken)
        self.assertEqual(self.aim.aimed, 0)
        lines = seen[self.char2]
        self.assertEqual(lines[-2:], [melee.DOWN_UNDER, "The leap throws off your aim."])

    def test_a_leap_lost_keeps_it(self):
        with heard(self.char2) as seen:
            record = self.leap(LOST)
        self.assertFalse(record.fell)                             # premise
        self.assertFalse(record.aim_broken)
        self.assertEqual(self.aim.aimed, 2)
        self.assertFalse(any("aim" in line for line in seen[self.char2]))


class TestTheFreeShot(_Aim):
    """char1 aims at the rabbit, three beats; the rabbit walks out to room2."""

    def setUp(self):
        super().setUp()
        self.aimed()
        self.beats(4)
        self.assertEqual(self.intent().aimed, 3)                 # premise
        self.assertTrue(melee.loaded(self.char1))                 # premise

    def walk(self, effect=None):
        def shot(attacker, defender, how=None, aimed=0):
            if effect is not None:
                effect()
            return _record()
        with mock.patch(EXCHANGE, side_effect=shot) as self.free, \
                mock.patch.object(self.target, "at_attacked") as self.told, \
                mock.patch(DIE, return_value=1):
            return self.target.move_to(self.room2, quiet=True, move_type="traverse")

    def test_the_free_shot_is_handed_the_count(self):
        intent = self.intent()
        self.assertTrue(self.walk())
        self.free.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT, aimed=3)
        self.assertEqual((intent.aiming, intent.aimed, intent.opened), (False, 0, True))
        self.assertFalse(melee.loaded(self.char1))

    def test_a_rabbit_that_walks_on_is_not_told(self):
        self.assertTrue(self.walk())
        self.assertEqual(self.target.location, self.room2)
        self.told.assert_not_called()

    def test_a_rabbit_the_shot_lays_down_is_told_once(self):
        moved = self.walk(lambda: melee.fall(self.target, quiet=True))
        self.assertFalse(moved)
        self.assertEqual(self.target.location, self.room1)
        self.told.assert_called_once_with(self.char1)
        self.assertTrue(self.intent().told)

    def test_with_no_mark_there_is_no_shot(self):
        melee._load(self.char1, None)
        intent = self.intent()
        self.assertTrue(self.walk())
        self.free.assert_not_called()
        self.assertEqual((intent.aiming, intent.aimed, intent.opened), (True, 3, False))

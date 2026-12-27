"""
First Aid's rule. Healing, Task HL-T9 (docs/PolishedWorld_Healing_Decomposition.md
§10; Combat Design §4.4, HL1, HL5, HL6, HL7, HL8 (1, 5); *Legend* core
pp. 50-51), Close Combat, Task ML-T1 (ML7), and Character Panel, Task CL-T1
(docs/PolishedWorld_Character_Panel_Decomposition.md, CLD9).

The fixture is tests/test_wound_clocks.py's `_Clock`: char1 (the patient)
and char2 are CON 10, SIZ 10, POW 11 -- head 4, chest 6, abdomen 5, arms 3,
legs 4; a limb's clock of 1260 s, a head's of 52.5 s -- with
`world.wounds._now` and both `delay`s patched, Fresh, and Glancing Blow off.
The healer is char2 unless the test treats oneself. Both have First Aid at
50 (set here, read back as a receipt), so the rolls mean, at +0:
`CRIT` 4 (10 % of 50 is 5), `WIN` 30, `LOSE` 80, `FUMBLE` 99. The test's
die is `world.skillcheck.randint`; the row's 1D3 is `world.treatment.randint`
(2 unless said); `world.wounds.randint` is fixed at 1 -- the hit location
table's right leg -- so a fumble sent anywhere but the treated location lands
somewhere a test can see. `client_state.push` and
`Character.attempt_skill_improvement` are spies.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
- `TestTheRows`: each row won -- 1D3 to an injured location and 1D3 + 1 on a
  critical (HLM31); one point, the limb's use and the mark on a Serious
  Wound; **the Major row: the clock stopped, the damage as it was, no
  points** (red against a rule that mends; HLM32); a vital Serious Wound
  wakes the body it knocked out, and one that did not knock it out wakes
  nothing; the unconsciousness row wakes and marks nothing.
- `TestTheOutcomes`: a lost test writes nothing and may be made again
  (HLM30); a fumble's point lands on the treated location and nowhere else
  (HLM36), with no mark; a fumble that brings a limb to a Serious Wound sets
  no state, and one that brings it to a Major Wound gives what a Major
  Wound gives whatever the test (Wounds WN-T8, choice B).
- `TestTheModifier`: +0 for another; −10 on oneself, for no one else
  (HLM34); −20 with cloth; both; an overloaded, Wearied healer's whole
  `physical_modifier()` (HLM33).
- `TestRefusals`: unhurt; marked with no clock running (HL7, 2; p. 50), a
  marked location struck to a Serious Wound again included; *maimed* or
  *severed* with no clock; a refusal rolls nothing, writes nothing and
  pushes nothing; one location or None, else `ValueError`.
- `TestATendedLocationBleeding` (ML7; Close Combat ML-T1): a marked
  location with a running clock takes the Major row -- the clock stopped, no
  points, the mark kept (red against the mark read first; MLM1, MLM2); a
  stabilised location struck again has a new clock, which may be stopped
  too.
- `TestAStarvingBody` (HL7, 5; choice 2a): no points on either Hit Point
  row (HLM35); a disabled limb gets its use; a vital Serious Wound that
  knocked the body out wakes it; starvation's own Serious Wound is refused;
  the clock is still stopped; Dehydrated as Starving.
- `TestTheMajorRowWakes` (choice 2b): a head held past its deadline and won
  comes to at once; won before its deadline, it stays out until its time.
- `TestTheUrgency`: two clocks, a clock and a Serious Wound, a Serious and
  an injured location, two injured ones; a marked location passed over,
  and one with a running clock taken first (ML7); nothing to treat.
- `TestWhatTeachesAndPushes` (HL6): a won test teaches with its own check,
  `first_aid` by name; a lost, a fumbled and a refused one teach nothing
  (HLM37); a won row pushes `char` once, a lost one nothing.
- `TestThePushFollowsTheLastWrite` (Character Panel CL-T1, CLD9 (2)): the
  one push, to the patient, reads what the row wrote -- the mark with the
  points, the clock stopped, the limb's use, the waking (red against the
  push in `_mend`, before the mark: CLM1, CLM4); a lost test pushes nothing
  and a fumble only the writer's push, after its own writes.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_treatment
"""

from unittest import mock

from tests.test_wound_clocks import NOW, _Clock, _said, _spy_stone
from typeclasses.characters import Character
from world import encumbrance, skill_base, skillcheck, treatment, wounds
from world.survival_buffs import Dehydrated, Starving

TEST_DIE = "world.skillcheck.randint"
ROW_DIE = "world.treatment.randint"
HIT_DIE = "world.wounds.randint"

SKILL = 50
CRIT, WIN, LOSE, FUMBLE = 4, 30, 80, 99


class _Treat(_Clock):
    def setUp(self):
        super().setUp()
        for char in (self.char1, self.char2):
            char.skills.get("first_aid").current = SKILL
        self.assertEqual(skill_base.value_of(self.char2, "first_aid"), SKILL)
        self.assertEqual(self.char2.physical_modifier(), 0)
        push = mock.patch("world.client_state.push")
        self.push = push.start()
        teach = mock.patch.object(Character, "attempt_skill_improvement",
                                  autospec=True, return_value=None)
        self.teach = teach.start()
        self.addCleanup(push.stop)
        self.addCleanup(teach.stop)

    def hurt(self, **damage):
        self.char1.db.body_damage = dict(damage)

    def aid(self, location, roll, *, healer=None, cloth=False, die=2):
        """The rule with the dice fixed; returns its outcome."""
        healer = healer or self.char2
        with mock.patch(TEST_DIE, return_value=roll), \
                mock.patch(ROW_DIE, return_value=die), \
                mock.patch(HIT_DIE, return_value=1):
            return treatment.first_aid(healer, self.char1, location, cloth=cloth)

    def checked(self):
        """Patch the test with a spy that keeps every call and its result."""
        real = skillcheck.skill_check
        seen = []

        def spy(*args, **kwargs):
            result = real(*args, **kwargs)
            seen.append((args, result))
            return result

        return mock.patch("world.skillcheck.skill_check", side_effect=spy), seen

    def modifier(self, *, healer=None, cloth=False):
        """The modifier a won test on a fresh injured leg was made at."""
        self.hurt(left_leg=3)
        self.char1.attributes.remove("wound_tended")
        patcher, seen = self.checked()
        with patcher:
            self.aid("left_leg", WIN, healer=healer, cloth=cloth)
        ((skill, modifier), _result), = seen
        self.assertEqual(skill, SKILL)
        return modifier

    def damage(self):
        return wounds.damage_of(self.char1)

    def marks(self):
        return set(wounds.tended_of(self.char1))


class TestTheRows(_Treat):
    def test_an_injured_location_won_gets_1d3_and_its_mark(self):
        self.hurt(left_leg=3)
        outcome = self.aid("left_leg", WIN, die=2)
        self.assertEqual((outcome["row"], outcome["refusal"], outcome["result"],
                          outcome["points"]),
                         (treatment.INJURED, None, skillcheck.SUCCESS, 2))
        self.assertEqual(self.damage(), {"left_leg": 1})
        self.assertEqual(self.marks(), {"left_leg"})

    def test_a_critical_on_an_injured_location_gets_1d3_plus_1(self):
        self.hurt(left_leg=3, head=1)
        outcome = self.aid("left_leg", CRIT, die=2)
        self.assertEqual((outcome["result"], outcome["points"]), (skillcheck.CRITICAL, 3))
        self.assertEqual(self.damage(), {"head": 1})
        self.assertEqual(self.marks(), set())   # whole: no mark

    def test_a_serious_wound_won_gets_one_point_its_use_and_its_mark(self):
        self.hurt(left_arm=4)   # arm 3: -1
        self.char1.db.wound_states = {"left_arm": wounds.DISABLED}
        outcome = self.aid("left_arm", WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.SERIOUS, 1))
        self.assertEqual(self.damage(), {"left_arm": 3})   # 0 Hit Points: still Serious
        self.assertEqual(wounds.states_of(self.char1), {})
        self.assertEqual(self.marks(), {"left_arm"})

    def test_the_major_row_stops_the_clock_and_gives_no_points(self):
        self.blow(6, "left_arm")   # won: a clock, maimed, awake
        before = self.damage()
        outcome = self.aid("left_arm", WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.MAJOR, 0))
        self.assertIsNone(self.clocks())
        self.assertEqual(self.damage(), before)
        self.assertEqual(wounds.states_of(self.char1), {"left_arm": wounds.MAIMED})
        self.assertEqual(self.marks(), {"left_arm"})

    def test_a_vital_serious_wound_wakes_the_body_it_knocked_out(self):
        self.hurt(head=4)   # head 4: 0
        wounds.knock_out(self.char1, "head", 4)
        with mock.patch.object(self.char1, "msg") as mine:
            outcome = self.aid("head", WIN)
        self.assertEqual(outcome["row"], treatment.SERIOUS)
        self.assertIn(wounds.COME_TO, _said(mine))
        self.assertFalse(wounds.unconscious(self.char1))

    def test_a_vital_serious_wound_that_did_not_knock_it_out_wakes_nothing(self):
        self.hurt(head=4, chest=6)
        wounds.knock_out(self.char1, "head", 4)
        self.aid("chest", WIN)
        self.assertTrue(wounds.unconscious(self.char1))

    def test_the_unconsciousness_row_wakes_and_marks_nothing(self):
        self.hurt(head=4)
        wounds.knock_out(self.char1, "head", 4)
        self.char1.db.wound_tended = {"head"}
        self.assertEqual(treatment.row_for(self.char1, None), (treatment.UNCONSCIOUS, None))
        outcome = self.aid(None, WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.UNCONSCIOUS, 0))
        self.assertFalse(wounds.unconscious(self.char1))
        self.assertEqual(self.marks(), {"head"})
        self.assertEqual(self.damage(), {"head": 4})

    def test_a_body_not_out_has_no_unconsciousness_to_treat(self):
        self.assertEqual(treatment.row_for(self.char1, None), (None, treatment.UNHURT))


class TestTheOutcomes(_Treat):
    def test_a_lost_test_writes_nothing_and_may_be_made_again(self):
        self.hurt(left_leg=3)
        outcome = self.aid("left_leg", LOSE)
        self.assertEqual((outcome["row"], outcome["result"], outcome["points"]),
                         (treatment.INJURED, skillcheck.FAILURE, 0))
        self.assertEqual(self.damage(), {"left_leg": 3})
        self.assertEqual(self.marks(), set())
        self.assertEqual(treatment.row_for(self.char1, "left_leg"), (treatment.INJURED, None))
        self.assertEqual(self.aid("left_leg", WIN)["points"], 2)

    def test_a_lost_major_row_leaves_the_clock(self):
        self.blow(6, "left_arm")
        self.aid("left_arm", LOSE)
        self.assertEqual(self.clocks(), {"left_arm": NOW + 1260})
        self.assertEqual(self.marks(), set())

    def test_a_fumble_is_one_point_on_the_treated_location_and_nowhere_else(self):
        self.hurt(left_leg=2, head=1)
        outcome = self.aid("left_leg", FUMBLE)
        self.assertEqual((outcome["result"], outcome["points"]), (skillcheck.FUMBLE, 0))
        self.assertEqual(self.damage(), {"left_leg": 3, "head": 1})
        self.assertEqual(self.marks(), set())

    def test_a_fumble_to_a_serious_wound_sets_no_state(self):
        self.hurt(left_arm=2)   # arm 3: 1
        self.aid("left_arm", FUMBLE)
        self.assertEqual(self.damage(), {"left_arm": 3})
        self.assertEqual(wounds.states_of(self.char1), {})
        self.assertFalse(wounds.unconscious(self.char1))

    def test_a_fumble_to_a_major_wound_gives_what_a_major_wound_gives(self):
        self.hurt(left_arm=5)   # arm 3: -2, Serious; one more is -3, Major
        self.aid("left_arm", FUMBLE)
        self.assertEqual(self.damage(), {"left_arm": 6})
        self.assertEqual(wounds.states_of(self.char1), {"left_arm": wounds.MAIMED})
        self.assertEqual(self.clocks(), {"left_arm": NOW + 1260})
        self.assertFalse(wounds.unconscious(self.char1))


class TestTheModifier(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=3)

    def test_another_is_treated_at_plus_0(self):
        self.assertEqual(self.modifier(), 0)

    def test_oneself_at_minus_10(self):
        self.assertEqual(self.modifier(healer=self.char1), -10)

    def test_cloth_at_minus_20(self):
        self.assertEqual(self.modifier(cloth=True), -20)

    def test_oneself_with_cloth_at_minus_30(self):
        self.assertEqual(self.modifier(healer=self.char1, cloth=True), -30)

    def test_an_overloaded_wearied_healer_takes_the_whole_physical_modifier(self):
        self.char2.traits.fatigue.current = 30   # Wearied: -30
        with mock.patch.object(Character, "encumbrance_state", new_callable=mock.PropertyMock,
                               return_value=encumbrance.OVERLOADED):
            self.assertEqual(self.modifier(), -50)
            self.assertEqual(self.modifier(cloth=True), -70)


class TestRefusals(_Treat):
    def refused(self, location, reason):
        self.assertEqual(treatment.row_for(self.char1, location), (None, reason))
        before = (self.damage(), self.marks(), self.clocks(), wounds.states_of(self.char1))
        with mock.patch(TEST_DIE) as die:
            outcome = treatment.first_aid(self.char2, self.char1, location, cloth=False)
        die.assert_not_called()
        self.assertEqual(outcome, {"row": None, "refusal": reason, "result": None,
                                   "points": 0, "improved": None})
        self.assertEqual(before, (self.damage(), self.marks(), self.clocks(),
                                  wounds.states_of(self.char1)))
        self.push.assert_not_called()

    def test_an_unhurt_location(self):
        self.hurt(head=1)
        self.refused("left_leg", treatment.UNHURT)

    def test_a_marked_location(self):
        self.hurt(left_leg=3)
        self.aid("left_leg", WIN)
        self.push.reset_mock()
        self.refused("left_leg", treatment.TENDED)

    def test_a_marked_location_struck_to_a_serious_wound_is_still_refused(self):
        # ML7 excepts the Major row alone: a tended location struck to a
        # Serious Wound again has no clock, and p. 50 refuses it.
        self.hurt(left_arm=2)
        self.aid("left_arm", WIN, die=1)   # arm 3: 1 left, marked
        self.blow(3, "left_arm")           # 4: -1, a Serious Wound
        self.push.reset_mock()             # the writer's push
        self.assertIsNone(self.clocks())
        self.refused("left_arm", treatment.TENDED)

    def test_maimed_or_severed_with_no_clock_is_surgerys(self):
        for state in (wounds.MAIMED, wounds.SEVERED):
            self.hurt(left_arm=6)
            self.char1.db.wound_states = {"left_arm": state}
            self.refused("left_arm", treatment.MAIMED)
        self.hurt(left_arm=1)
        self.char1.db.wound_states = {"left_arm": wounds.MAIMED}
        self.refused("left_arm", treatment.MAIMED)

    def test_a_stabilised_limb_is_refused_as_maimed_not_as_tended(self):
        # The won Major row marks the arm and leaves it maimed. The mark says
        # *time*, which mends a wound and never a maimed limb.
        self.hurt(left_arm=1)
        self.blow(5, "left_arm")           # 6: -3, a Major Wound
        self.aid("left_arm", WIN)
        self.assertEqual((self.clocks(), self.marks()), (None, {"left_arm"}))
        self.assertEqual(wounds.states_of(self.char1), {"left_arm": wounds.MAIMED})
        self.push.reset_mock()
        self.refused("left_arm", treatment.MAIMED)

    def test_a_marked_severed_limb_is_refused_as_maimed(self):
        self.hurt(left_arm=6)
        self.char1.db.wound_states = {"left_arm": wounds.SEVERED}
        wounds.mark_tended(self.char1, "left_arm")
        self.push.reset_mock()
        self.refused("left_arm", treatment.MAIMED)

    def test_one_location_or_none(self):
        for word in (wounds.ALL, wounds.RANDOM, "tail"):
            with self.assertRaises(ValueError):
                treatment.row_for(self.char1, word)
            with self.assertRaises(ValueError), mock.patch(TEST_DIE) as die:
                treatment.first_aid(self.char2, self.char1, word, cloth=False)
            die.assert_not_called()


class TestATendedLocationBleeding(_Treat):
    def test_a_marked_location_with_a_running_clock(self):
        # ML7: p. 50's *until it has fully healed* measures the benefit in
        # Hit Points, and the Major row gives none. A location won on its
        # injured row, then struck to a Major Wound, keeps its mark (Healing
        # HL-T7: a new blow leaves it) and may be stabilised.
        self.hurt(left_arm=2)
        self.aid("left_arm", WIN, die=1)   # arm 3: 1 left, marked
        self.blow(5, "left_arm")           # 6: -3, a Major Wound
        self.assertEqual(self.marks(), {"left_arm"})
        self.assertEqual(self.clocks(), {"left_arm": NOW + 1260})
        self.assertEqual(treatment.row_for(self.char1, "left_arm"), (treatment.MAJOR, None))
        before = self.damage()
        outcome = self.aid("left_arm", WIN)
        self.assertEqual((outcome["row"], outcome["refusal"], outcome["points"]),
                         (treatment.MAJOR, None, 0))
        self.assertIsNone(self.clocks())
        self.assertEqual(self.damage(), before)
        self.assertEqual(wounds.states_of(self.char1), {"left_arm": wounds.MAIMED})
        self.assertEqual(self.marks(), {"left_arm"})

    def test_a_stabilised_location_struck_again_bleeds_and_may_be_stabilised_again(self):
        # A stopped clock is gone from the store (`wounds.stop_clock`), so a
        # new Major blow starts a new one (`wounds.start_clock`), with a
        # deadline of its own; ML7 lets a healer stop that one too.
        self.blow(6, "left_arm")
        self.aid("left_arm", WIN)          # stopped, marked
        self.assertIsNone(self.clocks())
        self.assertEqual(self.marks(), {"left_arm"})
        self.at(10)
        self.blow(1, "left_arm")           # 7: still a Major Wound
        self.assertEqual(self.clocks(), {"left_arm": NOW + 10 + 1260})
        self.assertEqual(treatment.row_for(self.char1, "left_arm"), (treatment.MAJOR, None))
        outcome = self.aid("left_arm", WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.MAJOR, 0))
        self.assertIsNone(self.clocks())
        self.assertEqual(self.damage(), {"left_arm": 7})
        self.assertEqual(self.marks(), {"left_arm"})


class TestAStarvingBody(_Treat):
    def setUp(self):
        super().setUp()
        self.char1.buffs.add(Starving)

    def test_an_injured_location_is_refused(self):
        self.hurt(left_leg=3)
        self.assertEqual(treatment.row_for(self.char1, "left_leg"), (None, treatment.STARVING))

    def test_a_disabled_limb_gets_its_use_and_no_point(self):
        self.hurt(left_arm=4)
        self.char1.db.wound_states = {"left_arm": wounds.DISABLED}
        outcome = self.aid("left_arm", WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.SERIOUS, 0))
        self.assertEqual(self.damage(), {"left_arm": 4})
        self.assertEqual(wounds.states_of(self.char1), {})
        self.assertEqual(self.marks(), {"left_arm"})

    def test_a_vital_serious_wound_that_knocked_it_out_wakes_it_with_no_point(self):
        self.hurt(head=4)
        wounds.knock_out(self.char1, "head", 4)
        outcome = self.aid("head", WIN)
        self.assertEqual((outcome["row"], outcome["points"]), (treatment.SERIOUS, 0))
        self.assertFalse(wounds.unconscious(self.char1))
        self.assertEqual(self.damage(), {"head": 4})

    def test_starvations_own_serious_wound_is_refused(self):
        # WN5: an ALL source sets no state; the row would give nothing and
        # mark the location (choice 2a).
        self.hurt(left_arm=3)
        self.assertEqual(treatment.row_for(self.char1, "left_arm"), (None, treatment.STARVING))

    def test_the_clock_is_still_stopped(self):
        self.blow(6, "left_arm")
        outcome = self.aid("left_arm", WIN)
        self.assertEqual(outcome["row"], treatment.MAJOR)
        self.assertIsNone(self.clocks())

    def test_dehydrated_as_starving(self):
        self.char1.buffs.remove("starving")
        self.char1.buffs.add(Dehydrated)
        self.hurt(left_leg=3)
        self.assertEqual(treatment.row_for(self.char1, "left_leg"), (None, treatment.STARVING))


class TestTheMajorRowWakes(_Treat):
    def test_a_head_held_past_its_deadline_and_won_comes_to_at_once(self):
        self.blow(8, "head")        # out until its deadline, NOW + 52.5
        self.at(52.5)
        wounds._wake_due(self.char1, NOW + 52.5)   # the clock is due: no waking
        self.at(120)
        with mock.patch.object(self.char1, "msg") as mine:
            self.aid("head", WIN)
        self.assertIn(wounds.COME_TO, _said(mine))
        self.assertFalse(self.char1.attributes.has("wound_unconscious"))

    def test_won_before_its_deadline_it_stays_out_until_its_time(self):
        self.blow(8, "head")
        self.at(30)
        self.aid("head", WIN)
        self.assertIsNone(self.clocks())
        self.assertTrue(wounds.unconscious(self.char1))
        self.at(52.5)
        wounds._wake_due(self.char1, NOW + 52.5)
        self.assertFalse(self.char1.attributes.has("wound_unconscious"))

    def test_a_body_with_no_player_won_past_its_deadline_is_stone_and_awake(self):
        self.blow(8, "head", char=self.char2)
        self.at(52.5)
        wounds._wake_due(self.char2, NOW + 52.5)
        self.at(120)
        with mock.patch(TEST_DIE, return_value=WIN), _spy_stone(self.char2) as stone:
            treatment.first_aid(self.char1, self.char2, "head", cloth=False)
        self.assertTrue(self.char2.is_statue)
        self.assertFalse(self.char2.attributes.has("wound_unconscious"))
        stone.assert_called_once_with()


class TestTheUrgency(_Treat):
    def urgent(self):
        return treatment.most_urgent(self.char1)

    def test_the_clock_with_the_least_time_left(self):
        self.blow(6, "left_arm")
        self.at(10)
        self.blow(6, "right_arm")
        self.assertEqual(self.urgent(), "left_arm")

    def test_a_clock_before_a_serious_wound(self):
        self.blow(6, "left_arm")
        self.char1.db.body_damage = {**self.damage(), "head": 4}
        self.assertEqual(self.urgent(), "left_arm")

    def test_a_serious_wound_before_more_damage(self):
        self.hurt(left_arm=3, chest=5)   # arm at 0; chest at 1, more damage
        self.assertEqual(self.urgent(), "left_arm")

    def test_two_injured_locations_the_most_damage(self):
        self.hurt(left_leg=2, chest=4)
        self.assertEqual(self.urgent(), "chest")

    def test_a_marked_location_is_passed_over(self):
        self.hurt(left_leg=1, chest=4)
        self.char1.db.wound_tended = {"chest"}
        self.assertEqual(self.urgent(), "left_leg")

    def test_a_marked_location_with_a_running_clock_comes_first(self):
        # ML7: `most_urgent` asks `row_for`, so a tended arm that bleeds is
        # taken before a leg with more to mend.
        self.hurt(left_arm=2)
        self.aid("left_arm", WIN, die=1)   # arm 3: 1 left, marked
        self.blow(5, "left_arm")           # a Major Wound
        self.char1.db.body_damage = {**self.damage(), "left_leg": 3}
        self.assertEqual(self.urgent(), "left_arm")

    def test_nothing_to_treat(self):
        self.assertIsNone(self.urgent())
        self.hurt(chest=4)
        self.char1.db.wound_tended = {"chest"}
        self.assertIsNone(self.urgent())


class TestWhatTeachesAndPushes(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=3)

    def test_a_won_test_teaches_first_aid_with_its_own_check(self):
        patcher, seen = self.checked()
        self.teach.return_value = {"rolled": True}
        with patcher, mock.patch(TEST_DIE, return_value=WIN), \
                mock.patch(ROW_DIE, return_value=2):
            outcome = treatment.first_aid(self.char2, self.char1, "left_leg", cloth=False)
        ((_args, check),) = seen
        self.teach.assert_called_once_with(self.char2, "first_aid", check)
        self.assertEqual(outcome["improved"], {"rolled": True})

    def test_a_lost_a_fumbled_and_a_refused_test_teach_nothing(self):
        self.aid("left_leg", LOSE)
        self.aid("left_leg", FUMBLE)
        self.aid("head", WIN)   # unhurt
        self.teach.assert_not_called()

    def test_a_won_row_pushes_char_once_and_a_lost_one_nothing(self):
        self.aid("left_leg", LOSE)
        self.push.assert_not_called()
        self.aid("left_leg", WIN)
        self.push.assert_called_once_with(self.char1, "char")


class TestThePushFollowsTheLastWrite(_Treat):
    """
    Character Panel CL-T1 (CLD9 (2), OQ-CL2): `char` is pushed after the
    rule's last write, so the snapshot built at the push shows the mark, the
    stopped clock and the limb's use with the points.
    """

    def setUp(self):
        super().setUp()
        self.seen = []

        def read(char, *domains):
            self.seen.append({
                "char": char,
                "domains": domains,
                "marks": set(wounds.tended_of(char)),
                "damage": wounds.damage_of(char),
                "states": wounds.states_of(char),
                "clocks": self.clocks(char),
                "out": wounds.unconscious(char),
            })

        self.push.side_effect = read

    def only_push(self):
        """The one push the rule made: to the patient, of `char` alone."""
        (seen,) = self.seen
        self.assertIs(seen["char"], self.char1)
        self.assertEqual(seen["domains"], ("char",))
        return seen

    def test_a_won_injured_row_pushes_after_the_mark(self):
        self.hurt(left_leg=3)
        self.aid("left_leg", WIN, die=2)
        seen = self.only_push()
        self.assertEqual(seen["damage"], {"left_leg": 1})
        self.assertEqual(seen["marks"], {"left_leg"})

    def test_a_won_major_row_pushes_after_the_clock_and_the_mark(self):
        self.blow(6, "left_arm")
        self.seen.clear()            # the writer's push
        self.aid("left_arm", WIN)
        seen = self.only_push()
        self.assertIsNone(seen["clocks"])
        self.assertEqual(seen["marks"], {"left_arm"})

    def test_a_won_serious_row_pushes_after_the_use_and_the_mark(self):
        self.hurt(left_arm=4)
        self.char1.db.wound_states = {"left_arm": wounds.DISABLED}
        self.aid("left_arm", WIN)
        seen = self.only_push()
        self.assertEqual(seen["states"], {})
        self.assertEqual(seen["damage"], {"left_arm": 3})
        self.assertEqual(seen["marks"], {"left_arm"})

    def test_a_won_unconsciousness_row_pushes_after_the_waking(self):
        self.hurt(head=4)
        wounds.knock_out(self.char1, "head", 4)
        self.aid(None, WIN)
        self.assertFalse(self.only_push()["out"])

    def test_a_lost_test_pushes_nothing_and_a_fumble_only_the_writers(self):
        self.hurt(left_leg=3)
        self.aid("left_leg", LOSE)
        self.assertEqual(self.seen, [])
        self.aid("left_leg", FUMBLE)
        seen = self.only_push()      # the writer's, after its own writes
        self.assertEqual(seen["damage"], {"left_leg": 3 + treatment.FUMBLE_DAMAGE})
        self.assertEqual(seen["marks"], set())

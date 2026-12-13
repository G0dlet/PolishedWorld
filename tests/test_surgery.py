"""
Surgery's rule. Healing, Task HL-T12a (docs/PolishedWorld_Healing_Decomposition.md
§11; Combat Design §4.4, HL3, HL6, HL9; *Legend* core p. 60), and Character
Panel, Task CL-T1 (docs/PolishedWorld_Character_Panel_Decomposition.md, CLD9).

The fixture is tests/test_wound_clocks.py's `_Clock`: char1 (the patient)
and char2 (the surgeon) are CON 10, SIZ 10, POW 11 -- an arm of 3, a chest of
6 -- with `world.wounds._now` and both `delay`s patched. char1's right arm is
maimed at a Major Wound, 6 of damage (-3/3), its clock stopped: the arm as
the operation finds it, nearly always (STOPP 0's fifth choice, the finding).
char2 knows the healer's kit's recipe, carries a kit at 100 and has Healing
at 50 (set here, read back as a receipt), so the rolls mean, at +0: `CRIT` 4,
`WIN` 30, `LOSE` 80, `FUMBLE` 99 (tests/test_treatment.py's numbers). The
test's die is `world.skillcheck.randint`. `client_state.push` and
`Character.attempt_skill_improvement` are spies.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
- `TestTheOutcomes`: won, *maimed* is taken and the damage stays; a critical
  gives one point to a hurt location and none to an unhurt one; lost,
  *maimed* stays and the operation may be made again (HLM48); **a fumble is
  a lost test: no point, the state as it was, and no clock started again**
  (red first, against the point through the writer, which starts the arm's
  clock again; STOPP 0's fifth choice, D).
- `TestTheKit` (HL9, 4 and 6): worn once by a won, a lost and a fumbled
  operation (HLM49); a broken kit, none, and one the surgeon does not carry
  are refused; a kit that breaks on this operation still gives it.
- `TestRefusals` (HL9, 2, 3 and 7): oneself (HLM47); the recipe not known
  (HLM51); a running clock (HLM50); *severed*; not *maimed*; the order of
  the reasons; a refusal rolls nothing, wears nothing, writes nothing and
  pushes nothing; one location, else `ValueError`.
- `TestTheTest`: Healing at +0 with the surgeon's `physical_modifier()`
  whole; a surgeon who knows the recipe and has never operated gets the
  trait at INT + POW (OQ-HL7).
- `TestWhatTeachesAndPushes` (HL6): a won operation teaches `healing` with
  its own check; a lost, a fumbled and a refused one teach nothing; a won
  one pushes `char` once, a lost one nothing.
- `TestTheHand` (GR22): after a won operation the hand holds again.
- `TestThePushFollowsTheLastWrite` (Character Panel CL-T1, CLD9): the one
  push, to the patient, reads *maimed* taken and the critical's point
  landed (CLM2, CLM4).

No `subTest` (Testing Reference §28.1): a loop carries its case in the
message.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_surgery
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from tests.test_wound_clocks import NOW, _Clock
from typeclasses.characters import KNOWN_RECIPE_CATEGORY, Character
from world import gear, skill_base, skillcheck, treatment, wounds

TEST_DIE = "world.skillcheck.randint"
HIT_DIE = "world.wounds.randint"

RECIPE = "healer's kit"
SKILL = 50
CRIT, WIN, LOSE, FUMBLE = 4, 30, 80, 99
WEAR = 10            # typeclasses.healers_kit.HealersKit.OPERATION_WEAR, transcribed
MAJOR_ARM = 6        # -3/3: a Major Wound on an arm of 3


class _Surgery(_Clock):
    def setUp(self):
        super().setUp()
        self.char2.learn_recipe(RECIPE)
        skill_base.ensure_healing(self.char2).current = SKILL
        self.assertEqual(skill_base.value_of(self.char2, "healing"), SKILL)
        self.assertEqual(self.char2.physical_modifier(), 0)
        self.kit = self.make_kit(self.char2)
        self.assertEqual(wounds.maxima_of(self.char1)["right_arm"], 3)
        self.maim("right_arm", MAJOR_ARM)
        push = mock.patch("world.client_state.push")
        self.push = push.start()
        teach = mock.patch.object(Character, "attempt_skill_improvement",
                                  autospec=True, return_value=None)
        self.teach = teach.start()
        self.addCleanup(push.stop)
        self.addCleanup(teach.stop)

    @staticmethod
    def make_kit(holder):
        (kit,) = spawn("healers_kit")
        kit.move_to(holder, quiet=True)
        return kit

    def maim(self, location, damage, char=None):
        char = char or self.char1
        if damage:
            char.db.body_damage = {location: damage}
        char.db.wound_states = {location: wounds.MAIMED}

    def operate(self, roll, *, healer=None, patient=None, location="right_arm",
                kit="own"):
        """The rule with the die fixed; returns its outcome."""
        healer = healer or self.char2
        patient = patient or self.char1
        kit = self.kit if kit == "own" else kit
        with mock.patch(TEST_DIE, return_value=roll), \
                mock.patch(HIT_DIE, return_value=1):
            return treatment.surgery(healer, patient, location, kit)

    def checked(self):
        """Patch the test with a spy that keeps every call and its result."""
        real = skillcheck.skill_check
        seen = []

        def spy(*args, **kwargs):
            result = real(*args, **kwargs)
            seen.append((args, result))
            return result

        return mock.patch("world.skillcheck.skill_check", side_effect=spy), seen

    def states(self, char=None):
        return wounds.states_of(char or self.char1)

    def damage(self, char=None):
        return wounds.damage_of(char or self.char1)


class TestTheOutcomes(_Surgery):
    def test_a_won_operation_takes_maimed_and_leaves_the_damage(self):
        outcome = self.operate(WIN)
        self.assertEqual((outcome["refusal"], outcome["result"], outcome["points"]),
                         (None, skillcheck.SUCCESS, 0))
        self.assertEqual(self.states(), {})
        self.assertEqual(self.damage(), {"right_arm": MAJOR_ARM})

    def test_a_critical_gives_one_point_to_a_hurt_location(self):
        outcome = self.operate(CRIT)
        self.assertEqual((outcome["result"], outcome["points"]), (skillcheck.CRITICAL, 1))
        self.assertEqual(self.states(), {})
        self.assertEqual(self.damage(), {"right_arm": MAJOR_ARM - 1})

    def test_a_critical_on_a_maimed_location_with_no_damage_gives_nothing(self):
        # A death empties the damage and keeps the state (WN9).
        self.char1.attributes.remove("body_damage")
        self.maim("left_leg", 0)
        outcome = self.operate(CRIT, location="left_leg")
        self.assertEqual((outcome["refusal"], outcome["points"]), (None, 0))
        self.assertEqual(self.states(), {})
        self.assertEqual(self.damage(), {})

    def test_a_lost_operation_leaves_maimed_and_may_be_made_again(self):
        outcome = self.operate(LOSE)
        self.assertEqual((outcome["refusal"], outcome["result"], outcome["points"]),
                         (None, skillcheck.FAILURE, 0))
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})
        self.assertEqual(self.damage(), {"right_arm": MAJOR_ARM})
        self.assertEqual(self.operate(WIN)["result"], skillcheck.SUCCESS)
        self.assertEqual(self.states(), {})

    def test_a_fumble_is_a_lost_test_and_starts_no_clock(self):
        # STOPP 0's fifth choice, D: the lock's point through the writer
        # would start the arm's clock again at a Major Wound, and a vital
        # location's at 52.5 seconds with the body out (HL9, 4: surgery is
        # never dangerous, only dear).
        outcome = self.operate(FUMBLE)
        self.assertEqual((outcome["refusal"], outcome["result"], outcome["points"]),
                         (None, skillcheck.FUMBLE, 0))
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})
        self.assertEqual(self.damage(), {"right_arm": MAJOR_ARM})
        self.assertEqual(wounds.clocks_of(self.char1), {})

    def test_a_fumble_on_a_maimed_chest_leaves_the_body_awake(self):
        self.char1.attributes.remove("wound_states")
        self.char1.attributes.remove("body_damage")
        self.maim("chest", 12)    # -6/6
        self.operate(FUMBLE, location="chest")
        self.assertEqual(self.damage(), {"chest": 12})
        self.assertEqual(wounds.clocks_of(self.char1), {})
        self.assertFalse(wounds.unconscious(self.char1))


class TestTheKit(_Surgery):
    def test_a_lost_and_a_fumbled_operation_each_wear_the_kit_once(self):
        for roll, left in ((LOSE, 100 - WEAR), (FUMBLE, 100 - 2 * WEAR)):
            outcome = self.operate(roll)
            self.assertEqual((self.kit.condition, outcome["condition"]), (left, left),
                             f"roll {roll}")

    def test_a_won_operation_wears_the_kit_once(self):
        outcome = self.operate(WIN)
        self.assertEqual((self.kit.condition, outcome["condition"]),
                         (100 - WEAR, 100 - WEAR))

    def test_a_broken_kit_is_refused_and_nothing_is_rolled(self):
        self.kit.condition = 0
        patcher, seen = self.checked()
        with patcher:
            outcome = self.operate(WIN)
        self.assertEqual((outcome["refusal"], outcome["result"], outcome["condition"]),
                         (treatment.KIT_BROKEN, None, None))
        self.assertEqual(seen, [])
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_no_kit_or_one_not_carried_is_refused(self):
        self.assertEqual(self.operate(WIN, kit=None)["refusal"], treatment.NO_KIT)
        self.kit.move_to(self.room1, quiet=True)
        self.assertEqual(self.operate(WIN)["refusal"], treatment.NO_KIT)
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_a_kit_that_breaks_on_this_operation_still_gives_it(self):
        self.kit.condition = WEAR
        outcome = self.operate(WIN)
        self.assertEqual((outcome["condition"], self.kit.is_broken), (0, True))
        self.assertEqual(self.states(), {})
        self.maim("right_arm", MAJOR_ARM)
        self.assertEqual(self.operate(WIN)["refusal"], treatment.KIT_BROKEN)


class TestRefusals(_Surgery):
    def refused(self, reason, **kwargs):
        """The operation refused for `reason`: nothing rolled, worn or pushed."""
        before = (self.states(kwargs.get("patient")), self.damage(kwargs.get("patient")))
        patcher, seen = self.checked()
        with patcher:
            outcome = self.operate(WIN, **kwargs)
        self.assertEqual(outcome, {"refusal": reason, "result": None, "points": 0,
                                   "improved": None, "condition": None})
        self.assertEqual(seen, [])
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual((self.states(kwargs.get("patient")),
                          self.damage(kwargs.get("patient"))), before)
        self.push.assert_not_called()
        self.teach.assert_not_called()

    def test_oneself_is_refused(self):
        self.maim("left_arm", MAJOR_ARM, char=self.char2)
        self.refused(treatment.ONESELF, patient=self.char2, location="left_arm")

    def test_a_surgeon_who_does_not_know_the_recipe_is_refused(self):
        self.kit.move_to(self.char1, quiet=True)
        self.maim("left_arm", MAJOR_ARM, char=self.char2)
        self.refused(treatment.UNTAUGHT, healer=self.char1, patient=self.char2,
                     location="left_arm")
        self.assertIsNone(self.char1.skills.get("healing"))

    def test_a_running_clock_is_refused(self):
        self.char1.db.wound_clocks = {"right_arm": NOW + 600}
        self.refused(treatment.BLEEDING)
        self.assertEqual(wounds.clocks_of(self.char1), {"right_arm": NOW + 600})

    def test_severed_is_refused(self):
        self.char1.db.wound_states = {"right_arm": wounds.SEVERED}
        self.refused(treatment.SEVERED)

    def test_a_location_not_maimed_is_refused(self):
        for location, state in (("right_arm", wounds.DISABLED), ("left_leg", None)):
            if state:
                self.char1.db.wound_states = {location: state}
            outcome = self.operate(WIN, location=location)
            self.assertEqual(outcome["refusal"], treatment.NOT_MAIMED, location)
        self.assertEqual(self.kit.condition, 100)

    def test_the_reasons_come_in_their_order(self):
        # Oneself before the recipe; severed before a clock; a clock before
        # the kit; a location before the kit.
        self.char2.tags.remove(RECIPE, category=KNOWN_RECIPE_CATEGORY)
        self.assertFalse(skill_base.knows_healing(self.char2))   # receipt
        self.maim("left_arm", MAJOR_ARM, char=self.char2)
        self.assertEqual(self.operate(WIN, patient=self.char2, location="left_arm")
                         ["refusal"], treatment.ONESELF)
        self.char2.learn_recipe(RECIPE)
        self.char1.db.wound_states = {"right_arm": wounds.SEVERED}
        self.char1.db.wound_clocks = {"right_arm": NOW + 600}
        self.assertEqual(self.operate(WIN)["refusal"], treatment.SEVERED)
        self.char1.db.wound_states = {"right_arm": wounds.MAIMED}
        self.assertEqual(self.operate(WIN, kit=None)["refusal"], treatment.BLEEDING)
        self.assertEqual(self.operate(WIN, location="left_leg", kit=None)["refusal"],
                         treatment.NOT_MAIMED)

    def test_one_location_only(self):
        for location in (None, wounds.ALL, "arm"):
            with self.assertRaises(ValueError, msg=repr(location)):
                treatment.surgery_refusal(self.char2, self.char1, location, self.kit)
            with self.assertRaises(ValueError, msg=repr(location)):
                self.operate(WIN, location=location)
        self.assertEqual(self.kit.condition, 100)


class TestTheTest(_Surgery):
    def test_healing_at_plus_0_with_the_whole_physical_modifier(self):
        for modifier in (0, -25):
            with mock.patch.object(Character, "physical_modifier", return_value=modifier):
                patcher, seen = self.checked()
                with patcher:
                    self.operate(LOSE)
            ((skill, used), _result), = seen
            self.assertEqual((skill, used), (SKILL, modifier), f"modifier {modifier}")

    def test_a_surgeon_who_has_never_operated_gets_the_trait_at_int_plus_pow(self):
        self.char2.skills.remove("healing")
        self.assertIsNone(self.char2.skills.get("healing"))
        base = (int(self.char2.stats.int.base) + int(self.char2.stats.pow.base))
        patcher, seen = self.checked()
        with patcher:
            self.operate(LOSE)
        self.assertEqual(self.char2.skills.get("healing").value, base)
        ((skill, _modifier), _result), = seen
        self.assertEqual(skill, base)


class TestWhatTeachesAndPushes(_Surgery):
    def test_a_won_operation_teaches_healing_with_its_own_check(self):
        patcher, seen = self.checked()
        with patcher:
            self.operate(WIN)
        ((_args, check),) = seen
        self.teach.assert_called_once_with(self.char2, "healing", check)

    def test_a_lost_a_fumbled_and_a_refused_operation_teach_nothing(self):
        for roll in (LOSE, FUMBLE):
            self.operate(roll)
        self.kit.condition = 0
        self.operate(WIN)
        self.teach.assert_not_called()

    def test_a_won_operation_pushes_char_once_and_a_lost_one_nothing(self):
        self.operate(LOSE)
        self.push.assert_not_called()
        self.operate(WIN)
        self.push.assert_called_once_with(self.char1, "char")


class TestTheHand(_Surgery):
    def test_after_a_won_operation_the_hand_holds_again(self):
        self.char1.attributes.remove("wound_states")
        stick = create_object("typeclasses.objects.Object", key="hlt12stick",
                              location=self.char1)
        self.assertEqual(gear.hold(self.char1, stick, gear.RIGHT), ((gear.RIGHT,), None))
        self.maim("right_arm", MAJOR_ARM)
        self.assertIsNone(gear.held(self.char1)[gear.RIGHT])
        self.assertEqual(gear.hand_state(self.char1, gear.RIGHT), gear.USELESS)
        self.operate(WIN)
        self.assertEqual(gear.held(self.char1)[gear.RIGHT], stick)


class TestThePushFollowsTheLastWrite(_Surgery):
    """
    Character Panel CL-T1 (CLD9 (2)): `char` is pushed once, to the patient,
    after *maimed* is taken and the critical's point has landed.
    """

    def setUp(self):
        super().setUp()
        self.seen = []
        self.push.side_effect = lambda char, *domains: self.seen.append(
            (char, domains, wounds.states_of(char), wounds.damage_of(char)))

    def test_a_won_operation_pushes_after_maimed_is_taken(self):
        self.operate(WIN)
        self.assertEqual(self.seen, [(self.char1, ("char",), {}, {"right_arm": MAJOR_ARM})])

    def test_a_critical_pushes_after_its_point(self):
        self.operate(CRIT)
        self.assertEqual(self.seen,
                         [(self.char1, ("char",), {}, {"right_arm": MAJOR_ARM - 1})])

"""
`operate` (Healing Decomposition §11, Task HL-T12b; Combat Design §4.4, HL9,
HL12, HL13; TR2, TR3, TR5).

The command around surgery's rule: the search, the location, the kit, the
time and the lines. The rule's outcomes are `test_surgery`'s; here the rule
is called through the command, with its die fixed, and what is checked is
what the command decides.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- `TestTheForm`: `operate` in the character's cmdset; `operate` alone, and a
  location with nobody before it, ask on whom; a bare `arm` asks which.
- `TestTheLocation` (the second choice): `treatment.maimed_of`, in
  `body.LOCATIONS` order, with neither a clock nor *severed* nor *disabled*;
  with no location named, one maimed location is taken, two are asked
  about, and a body with none is told why for its most telling location --
  maimed and bleeding, then severed -- or that there is nothing there.
- `TestRefusals` (HL9, HL12; a line apiece, nothing started and nothing
  worn): a thing, a creature, a statue, oneself, a healer who does not know
  the recipe, a clock running, not maimed, no kit, only a spent kit; a whole
  kit taken before a spent one; a busy healer; a patient in another room,
  at the start (ML17; Close Combat ML-T16). No refusal holds a figure,
  and every reason of the rule has a line.
- `TestTheTime` (HL9, 5; HL8, 2; TR2): 150, 300 or 450 seconds in the
  HEALER's slot (**HLM52**, **HLM52b**) and no note on the patient; nothing
  worn at the start; a step by the healer, a patient who walks out, dies or
  turns to stone each end it with nothing worn; the kit looked for again at
  the end -- one that has left the hands is the rule's `no_kit`, another
  carried does the work; a location another surgeon has mended in between
  is refused at the end with nothing worn (the fifth choice).
- `TestTheLines` (HL12, TR3, NM): the three lines at the start with no figure
  and no stranger's key, the room's through `$You()` with role keys and no
  location; the won lines on a limb and on the body; a lost and a fumbled
  operation have the lost lines (choice D); a kit spent by this operation
  still gives it and is said; the improvement through
  `_improvement_feedback`; no line holds a figure.
- `TestTheLog` (HL13, the first choice): each of the four results writes one
  `treat` line with `skill` `healing`, `row` `maimed` and `material`
  `healers_kit`; written before the outcome's lines, so a fault in them
  keeps it; a refusal at the end, a patient who walked out and a healer who
  walked away write nothing.

Every class has `ActivityLogMixin`, so no test here writes to the checkout's
own `server/logs/activity.jsonl`. No `subTest` (Testing Reference §28.1): a
loop with the message as the third argument.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_operate_command
"""

import re
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTestMixin

from commands import healing_commands as heal
from commands.default_cmdsets import CharacterCmdSet
from commands.healing_commands import CmdOperate
from tests.test_activity_log import ActivityLogMixin
from tests.test_currency_commands import SecondSessionMixin
from tests.test_wound_clocks import _Clock, _said
from typeclasses.characters import Character
from world import names, skill_base, skillcheck, timed_actions, treatment, wounds

TEST_DIE = "world.skillcheck.randint"
TIME_DIE = "commands.healing_commands.randint"

RECIPE = "healer's kit"
SKILL = 50
CRIT, WIN, LOSE, FUMBLE = 4, 30, 80, 99
WEAR = 10            # typeclasses.healers_kit.HealersKit.OPERATION_WEAR, transcribed
MAJOR_ARM = 6        # -3/3: a Major Wound on an arm of 3
FIGURE = re.compile(r"\d")


def _lines(msg_mock):
    """What a patched `msg` received as text; a snapshot push carries none."""
    return [line for line, call in zip(_said(msg_mock), msg_mock.call_args_list)
            if call.args or call.kwargs.get("text") is not None]


def _never(char, marker):
    """Another action's callback; the patched `delay` never fires it."""


class _Operate(ActivityLogMixin, SecondSessionMixin, EvenniaCommandTestMixin, _Clock):
    """`char1` operates on `char2`, who has a session; the right arm maimed."""

    def setUp(self):
        super().setUp()
        self.char1.learn_recipe(RECIPE)
        skill_base.ensure_healing(self.char1).current = SKILL
        self.assertEqual(skill_base.value_of(self.char1, "healing"), SKILL)
        self.assertEqual(self.char1.physical_modifier(), 0)
        slot = mock.patch("world.timed_actions.delay")
        self.slot = slot.start()
        teach = mock.patch.object(Character, "attempt_skill_improvement",
                                  autospec=True, return_value=None)
        self.teach = teach.start()
        for patcher in (slot, teach):
            self.addCleanup(patcher.stop)
        self.who = f"#{self.char2.id}"
        self.kit = self.make_kit(self.char1)
        self.maim("right_arm", MAJOR_ARM)

    @staticmethod
    def make_kit(holder, condition=None):
        """A healer's kit in `holder`'s hands, by prototype."""
        (kit,) = spawn("healers_kit")
        kit.location = holder
        if condition is not None:
            kit.condition = condition
        return kit

    def maim(self, location, damage=0, char=None, keep=False):
        char = char or self.char2
        if damage:
            body = dict(char.db.body_damage or {}) if keep else {}
            body[location] = damage
            char.db.body_damage = body
        states = dict(char.db.wound_states or {}) if keep else {}
        states[location] = wounds.MAIMED
        char.db.wound_states = states

    def begin(self, args=None, die=2, caller=None):
        """`operate` typed, the time's die fixed; (caller's text, patient's lines)."""
        args = self.who if args is None else args
        with mock.patch(TIME_DIE, return_value=die), \
                mock.patch.object(self.char2, "msg") as patient:
            out = self.call(CmdOperate(), f" {args}", caller=caller or self.char1)
        return out, _lines(patient)

    def fire(self, roll=WIN):
        """The time is out: the scheduled callback, by hand, with the die fixed."""
        (_seconds, callback, *args), _kwargs = self.slot.call_args
        with mock.patch(TEST_DIE, return_value=roll), \
                mock.patch.object(self.char1, "msg") as healer, \
                mock.patch.object(self.char2, "msg") as patient:
            callback(*args)
        return _lines(healer), _lines(patient)

    def started(self):
        return self.char1.ndb.timed_action is not None

    def states(self):
        return wounds.states_of(self.char2)


class TestTheForm(_Operate):
    def test_operate_is_the_command(self):
        commands = {}
        for cmd in CharacterCmdSet().commands:
            for name in [cmd.key, *cmd.aliases]:
                commands[name] = type(cmd)
        self.assertIn("treat", commands)   # receipt: the cmdset was built
        self.assertIs(commands["operate"], CmdOperate)

    def test_operate_alone_and_a_location_alone_ask_on_whom(self):
        for args in ("", "right arm"):
            out, _ = self.begin(args)
            self.assertEqual(out, heal.OPERATE_WHOM, args)
            self.assertFalse(self.started(), args)
        self.slot.assert_not_called()

    def test_a_bare_arm_asks_which(self):
        out, _ = self.begin(f"{self.who} arm")
        self.assertEqual(out, "Which arm, left or right?")
        self.assertFalse(self.started())

    def test_a_named_location_is_the_one_operated_on(self):
        self.maim("left_leg", keep=True)
        self.begin(f"{self.who} left leg")
        (_seconds, _callback, *args), _ = self.slot.call_args
        self.assertEqual(args[2], "left_leg")


class TestTheLocation(_Operate):
    def test_maimed_of_reads_the_maimed_locations_in_body_order(self):
        self.char2.db.wound_states = {"left_leg": wounds.MAIMED, "head": wounds.MAIMED,
                                      "right_arm": wounds.MAIMED,
                                      "left_arm": wounds.DISABLED,
                                      "right_leg": wounds.SEVERED}
        self.assertEqual(treatment.maimed_of(self.char2), ["head", "right_arm", "left_leg"])

    def test_maimed_of_passes_over_a_clock(self):
        self.blow(MAJOR_ARM, "left_arm", char=self.char2)
        self.maim("left_arm", keep=True)
        self.assertIn("left_arm", wounds.clocks_of(self.char2))
        self.assertEqual(treatment.maimed_of(self.char2), ["right_arm"])

    def test_one_maimed_location_is_taken(self):
        out, _ = self.begin()
        self.assertTrue(self.started())
        (_seconds, _callback, *args), _ = self.slot.call_args
        self.assertEqual(args[2], "right_arm")
        self.assertIn("the maimed right arm", out)

    def test_two_maimed_locations_are_asked_about(self):
        self.maim("left_leg", keep=True)
        out, _ = self.begin()
        self.assertEqual(out, "Which: the right arm or the left leg?")
        self.assertFalse(self.started())

    def test_three_are_asked_about_in_body_order(self):
        self.maim("left_leg", keep=True)
        self.maim("head", keep=True)
        out, _ = self.begin()
        self.assertEqual(out, "Which: the head, the right arm or the left leg?")

    def test_a_body_with_nothing_maimed_has_nothing_for_a_surgeon(self):
        self.char2.attributes.remove("wound_states")
        out, _ = self.begin()
        self.assertEqual(out, heal.OPERATE_NOTHING)
        self.assertFalse(self.started())

    def test_a_maimed_location_still_bleeding_is_told_why(self):
        self.char2.attributes.remove("wound_states")
        self.char2.attributes.remove("body_damage")
        self.blow(MAJOR_ARM, "left_arm", char=self.char2)
        self.maim("left_arm", keep=True)
        out, _ = self.begin()
        self.assertEqual(out, "The left arm is still bleeding; it must be bound before a "
                              "surgeon can work on it.")
        self.assertFalse(self.started())

    def test_a_severed_location_is_told_why(self):
        self.char2.db.wound_states = {"left_leg": wounds.SEVERED}
        out, _ = self.begin()
        self.assertEqual(out, "The left leg is gone; no surgeon can give it back.")

    def test_bleeding_is_told_before_severed(self):
        self.char2.db.wound_states = {"head": wounds.SEVERED}
        self.blow(MAJOR_ARM, "left_arm", char=self.char2)
        self.maim("left_arm", keep=True)
        out, _ = self.begin()
        self.assertIn("The left arm is still bleeding", out)


class TestRefusals(_Operate):
    def refused(self, args, line, caller=None):
        out, _ = self.begin(args, caller=caller)
        self.assertIn(line, out)
        self.assertFalse((caller or self.char1).ndb.timed_action is not None)
        self.slot.assert_not_called()
        self.assertEqual(self.kit.condition, 100)
        return out

    def test_a_thing_is_refused(self):
        self.refused(f"#{self.obj1.id}", "You cannot operate on ")

    def test_a_patient_in_another_room_is_refused_at_the_start(self):
        # ML17 (Close Combat ML-T16). Red before green: against `d4e14fe` a
        # Builder's #dbref began a treatment across rooms (BACKLOG).
        self.char2.location = self.room2
        self.refused(self.who, names.NOT_HERE)

    def test_a_creature_is_refused(self):
        rabbit = create_object("typeclasses.creatures.Creature", key="rabbit",
                               location=self.room1)
        self.refused(f"#{rabbit.id}", heal.CREATURE)

    def test_a_statue_is_refused(self):
        self._disconnect_second_session()
        self.assertTrue(self.char2.is_statue)
        self.refused(self.who, heal.STONE)

    def test_oneself_is_refused(self):
        self.maim("right_arm", MAJOR_ARM, char=self.char1)
        self.refused("me", heal.OPERATE_REFUSALS[treatment.ONESELF])

    def test_a_healer_who_does_not_know_the_recipe_is_refused(self):
        self.maim("right_arm", MAJOR_ARM, char=self.char1)
        self.kit.location = self.char2
        self.refused(f"#{self.char1.id}", heal.OPERATE_REFUSALS[treatment.UNTAUGHT],
                     caller=self.char2)

    def test_a_clock_running_is_refused_when_named(self):
        self.blow(MAJOR_ARM, "left_arm", char=self.char2)
        self.maim("left_arm", keep=True)
        self.refused(f"{self.who} left arm", "The left arm is still bleeding;")

    def test_a_location_not_maimed_is_refused_when_named(self):
        self.refused(f"{self.who} left leg",
                     "The left leg is not maimed; there is nothing there for a surgeon.")

    def test_no_kit_is_refused(self):
        self.kit.location = self.room1
        self.refused(self.who, heal.OPERATE_REFUSALS[treatment.NO_KIT])

    def test_only_a_spent_kit_is_refused_as_spent(self):
        self.kit.condition = 0
        out, _ = self.begin()
        self.assertIn(heal.OPERATE_REFUSALS[treatment.KIT_BROKEN], out)
        self.assertFalse(self.started())

    def test_a_whole_kit_is_taken_before_a_spent_one(self):
        self.kit.location = self.room1
        spent = self.make_kit(self.char1, condition=0)
        whole = self.make_kit(self.char1)
        self.assertEqual(heal.find_kit(self.char1), whole)
        self.begin()
        self.assertTrue(self.started())
        self.fire(LOSE)
        self.assertEqual((spent.condition, whole.condition), (0, 100 - WEAR))

    def test_a_busy_healer_is_told_by_the_slot(self):
        timed_actions.start(self.char1, "work", 60, _never, label="working")
        out, _ = self.begin()
        self.assertIn("You are already working.", out)
        self.assertEqual(self.char1.ndb.timed_action.key, "work")

    def test_every_reason_of_the_rule_has_a_line_with_no_figure(self):
        reasons = (treatment.ONESELF, treatment.UNTAUGHT, treatment.SEVERED,
                   treatment.BLEEDING, treatment.NOT_MAIMED, treatment.NO_KIT,
                   treatment.KIT_BROKEN)
        self.assertEqual(set(heal.OPERATE_REFUSALS), set(reasons))
        lines = [heal.OPERATE_WHOM, heal.OPERATE_NOT_A_BODY, heal.OPERATE_NOTHING,
                 heal.OPERATE_WHICH, *heal.OPERATE_REFUSALS.values()]
        for line in lines:
            self.assertNotRegex(line, FIGURE, line)


class TestTheTime(_Operate):
    def test_one_to_three_times_150_seconds_in_the_healers_slot(self):
        for die, seconds in ((1, 150), (2, 300), (3, 450)):
            self.slot.reset_mock()
            self.begin(die=die)
            (got, callback, *args), _ = self.slot.call_args
            marker = self.char1.ndb.timed_action.marker
            self.assertEqual(got, seconds, die)
            self.assertIs(callback, heal._finish_operation, die)
            self.assertEqual(args, [self.char1, self.char2, "right_arm", marker], die)
            self.assertEqual(self.char1.ndb.timed_action.key, "operate", die)
            self.assertEqual(self.char1.ndb.timed_action.label, "operating", die)
            self.assertIsNone(self.char2.ndb.timed_action, die)
            self.assertIsNone(self.char2.ndb.wound_treatment, die)
            timed_actions.interrupt(self.char1)

    def test_a_shared_word_finds_the_other(self):
        # Close Combat ML-T16 (MLD11). Red before green: against `d4e14fe`
        # the healer is among the candidates and `youth` is a multimatch.
        self.char1.sdesc.add("a lean, grey-eyed youth")
        self.char2.sdesc.add("a lean, grey-eyed youth")
        self.begin("youth")
        (_seconds, _callback, *args), _ = self.slot.call_args
        self.assertEqual(args[:3], [self.char1, self.char2, "right_arm"])
        timed_actions.interrupt(self.char1)

    def test_nothing_is_worn_at_the_start(self):
        self.begin()
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_a_step_by_the_healer_ends_it_and_nothing_is_worn(self):
        self.begin()
        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.move_to(self.room2, quiet=True)
        self.assertIn(heal.OPERATE_INTERRUPTED, _said(msg))
        healer, _ = self.fire()
        self.assertEqual(healer, [])
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_a_patient_who_walks_out_ends_it_and_nothing_is_worn(self):
        self.begin()
        self.char2.move_to(self.room2, quiet=True)
        healer, patient = self.fire()
        self.assertEqual(healer, [heal.OPERATE_GONE])
        self.assertEqual(patient, [])
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_a_patient_who_dies_in_between_ends_it(self):
        self.begin()
        self.char2.at_character_death(killer="wound")
        healer, _ = self.fire()
        self.assertEqual(healer, [heal.OPERATE_GONE])
        self.assertEqual(self.kit.condition, 100)

    def test_a_patient_turned_to_stone_ends_it(self):
        self.begin()
        self._disconnect_second_session()
        healer, _ = self.fire()
        self.assertEqual(healer, [heal.OPERATE_GONE])
        self.assertEqual(self.kit.condition, 100)

    def test_a_kit_that_has_left_the_hands_is_the_rules_no_kit(self):
        self.begin()
        self.kit.location = self.room1
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.OPERATE_REFUSALS[treatment.NO_KIT]])
        self.assertEqual(self.kit.condition, 100)
        self.assertEqual(self.states(), {"right_arm": wounds.MAIMED})

    def test_the_kit_is_looked_for_again(self):
        self.begin()
        self.kit.location = self.room1
        other = self.make_kit(self.char1)
        self.fire(WIN)
        self.assertEqual((self.kit.condition, other.condition), (100, 100 - WEAR))
        self.assertEqual(self.states(), {})

    def test_a_location_another_surgeon_mended_is_refused_at_the_end(self):
        self.begin()
        self.assertTrue(wounds.cure_maimed(self.char2, "right_arm"))   # the other's win
        healer, patient = self.fire(WIN)
        self.assertEqual(healer, ["The right arm is not maimed; there is nothing there "
                                  "for a surgeon."])
        self.assertEqual(patient, [])
        self.assertEqual(self.kit.condition, 100)
        self.teach.assert_not_called()


class TestTheLines(_Operate):
    def test_three_lines_at_the_start_with_no_figure_and_no_strangers_key(self):
        with mock.patch.object(self.room1, "msg_contents") as room:
            out, patient = self.begin()
        name = self.char2.get_display_name(self.char1)
        self.assertEqual(out, f"You kneel beside {name}, open your healer's kit and begin "
                              "work on the maimed right arm.")
        self.assertEqual(patient, [names.line_start(self.char1, self.char2)
                                   + " kneels beside you, opens a healer's kit and begins "
                                     "work on your right arm."])
        for line in (out, *patient):
            self.assertNotRegex(line, FIGURE)
        self.assertNotIn(self.char1.key, patient[0])
        self.assertNotIn(self.char2.key, out)
        ((text,), kwargs), = room.call_args_list
        self.assertEqual(text, heal.OPERATE_BEGIN_ROOM)
        self.assertNotIn("arm", text)
        self.assertEqual(kwargs["mapping"], {"healer": self.char1, "patient": self.char2})
        self.assertEqual(set(kwargs["exclude"]), {self.char1, self.char2})

    def test_a_won_operation_on_a_limb_has_its_lines(self):
        self.begin()
        with mock.patch.object(self.room1, "msg_contents") as room:
            healer, patient = self.fire(WIN)
        self.assertEqual(healer, ["You close the last stitch; the right arm will bear "
                                  "use again."])
        self.assertEqual(patient, [names.line_start(self.char1, self.char2)
                                   + " finishes work on your right arm; it feels whole "
                                     "again."])
        ((text,), kwargs), = room.call_args_list
        self.assertEqual(text, heal.OPERATE_END_ROOM)
        self.assertEqual(kwargs["mapping"], {"healer": self.char1, "patient": self.char2})

    def test_a_critical_has_the_won_line(self):
        self.begin()
        healer, _ = self.fire(CRIT)
        self.assertEqual(healer, ["You close the last stitch; the right arm will bear "
                                  "use again."])

    def test_a_won_operation_on_the_body_has_its_line(self):
        self.char2.db.wound_states = {"chest": wounds.MAIMED}
        self.begin()
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, ["You close the last stitch in the chest; the worst of "
                                  "it is mended."])

    def test_a_lost_and_a_fumbled_operation_have_the_lost_lines(self):
        for roll in (LOSE, FUMBLE):
            self.begin()
            healer, patient = self.fire(roll)
            self.assertEqual(healer, ["You work long over the right arm, but cannot set "
                                      "it right."], roll)
            self.assertEqual(patient, [names.line_start(self.char1, self.char2)
                                       + " finishes work on your right arm, but it is no "
                                         "better."], roll)
            self.assertEqual(self.states(), {"right_arm": wounds.MAIMED}, roll)

    def test_a_kit_spent_by_this_operation_still_gives_it_and_is_said(self):
        self.kit.condition = WEAR
        self.begin()
        healer, _ = self.fire(WIN)
        self.assertEqual(healer[-1], heal.KIT_SPENT)
        self.assertEqual(self.kit.condition, 0)
        self.assertEqual(self.states(), {})

    def test_a_kit_with_wear_left_is_not_said_to_be_spent(self):
        self.begin()
        healer, _ = self.fire(LOSE)
        self.assertNotIn(heal.KIT_SPENT, healer)

    def test_the_improvement_is_told_through_its_one_renderer(self):
        self.begin()
        self.teach.return_value = {"rolled": True}
        with mock.patch.object(Character, "_improvement_feedback", autospec=True,
                               return_value="Your Healing grows.") as feedback:
            healer, _ = self.fire(WIN)
        feedback.assert_called_once_with(self.char1, {"rolled": True})
        self.assertEqual(healer[-1], "Your Healing grows.")

    def test_no_line_of_the_command_holds_a_figure(self):
        lines = [heal.OPERATE_BEGIN, heal.OPERATE_BEGIN_PATIENT, heal.OPERATE_BEGIN_ROOM,
                 heal.OPERATE_INTERRUPTED, heal.OPERATE_GONE, heal.OPERATE_WON,
                 heal.OPERATE_WON_LIMB, heal.OPERATE_WON_PATIENT, heal.OPERATE_LOST,
                 heal.OPERATE_LOST_PATIENT, heal.OPERATE_END_ROOM, heal.KIT_SPENT]
        for line in lines:
            self.assertNotRegex(line, FIGURE, line)
            self.assertNotIn(".key", line, line)


class TestTheLog(_Operate):
    def logged(self):
        """The `treat` lines, without the clock's two fields."""
        return [{key: value for key, value in entry.items() if key not in ("ts", "gt")}
                for entry in self.activity_records("treat")]

    def line(self, result):
        return {"kind": "treat", "actor": [self.char1.dbref, self.char1.key],
                "room": self.room1.dbref,
                "counterpart": [self.char2.dbref, self.char2.key],
                "skill": "healing", "row": "maimed", "result": result,
                "material": "healers_kit"}

    def test_each_result_writes_one_line_with_the_five_fields(self):
        results = ((CRIT, "critical"), (WIN, "success"), (LOSE, "failure"),
                   (FUMBLE, "fumble"))
        for count, (roll, result) in enumerate(results, start=1):
            self.maim("right_arm", MAJOR_ARM)
            self.begin()
            self.fire(roll)
            lines = self.logged()
            self.assertEqual(len(lines), count, result)
            self.assertEqual(lines[-1], self.line(result), result)

    def test_a_fault_in_the_outcomes_lines_keeps_the_line(self):
        self.begin()
        with mock.patch.object(heal, "_tell_operation", side_effect=RuntimeError), \
                mock.patch.object(heal.logger, "log_trace"):
            healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.BROKEN])
        self.assertEqual(self.logged(), [self.line("success")])

    def test_a_refusal_at_the_end_writes_nothing(self):
        self.begin()
        self.kit.location = self.room1
        self.fire(WIN)
        self.assertEqual(self.logged(), [])

    def test_a_patient_who_walked_out_writes_nothing(self):
        self.begin()
        self.char2.move_to(self.room2, quiet=True)
        self.fire(WIN)
        self.assertEqual(self.logged(), [])

    def test_a_healer_who_walked_away_writes_nothing(self):
        self.begin()
        self.char1.move_to(self.room2, quiet=True)
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [])
        self.assertEqual(self.logged(), [])

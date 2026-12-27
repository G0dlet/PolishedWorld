"""
`treat`, with `tend` (Healing Decomposition §10, Task HL-T10; Combat Design
§4.4, HL4, HL5, HL8, HL12; TR2, TR3, TR5).

The command around First Aid's rule: the search, the location, the
material, the time and the lines. The rule's rows are `test_treatment`'s;
here the rule is called through the command, with its dice fixed, and what
is checked is what the command decides.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- `TestTheForm`: `treat` and `tend` in the character's cmdset; the location
  read from the end of the arguments; `treat` alone asks whom, a bare
  `arm` which.
- `TestRefusals` (HL12, a line apiece, nothing started and nothing used): a
  thing, a creature, a statue (**HLM42**), an unhurt body, an unhurt
  location, a body hurt only where it is marked (told why, not "nothing"),
  *maimed*, Starving, no material, a busy healer, and a second healer on
  the same location -- and not on another (HL4); a patient in another
  room, at the start (ML17; Close Combat ML-T16). No refusal holds a
  figure.
- `TestTheTime` (HL5, HL8, TR2): 60, 120 or 180 seconds in the HEALER's slot
  (**HLM41**), the note on the patient; nothing used at the start
  (**HLM38**); a step by the healer, a patient who walks out (**red before
  green**), dies or turns to stone each end it with nothing used; the row
  that applies is the row then (**HLM40**); the material looked for again
  (**HLM43**); a refusal at the end uses nothing; the unconsciousness.
- `TestTheMaterial` (HL5): a bandage before cloth (**HLM39**) at +0; cloth
  alone at -20 and said; a lost test and a fumble spend the bandage;
  oneself at -10.
- `TestTheLines` (HL12, TR3, NM): the three lines at the start with no
  figure and no stranger's key, the room's through `$You()` with role keys
  and no location; Serious and Major in words; the outcome's lines; the
  improvement through `_improvement_feedback`; oneself.
- `TestThePushes` (choice 6): the material's deletion pushes the healer's
  `char`, the rule the patient's; a refusal at the end pushes nothing.
- `TestTheLog` (Healing HL-T11; HL13): each of the test's four results
  writes one `treat` line with the five fields; `counterpart` is the
  patient's pair (**HLM46**), the healer's own on oneself; the row is the
  one that applied when the time was out (**HLM45**); cloth is written as
  cloth; the unconsciousness's row; the line is written before the
  outcome's lines, so a fault in them keeps it. A healer who walked away, a
  patient who walked out (**HLM44b**), the material gone and a refusal at
  the end (**HLM44**) write nothing.

Every class has `ActivityLogMixin` (from HL-T11), so no test here writes to
the checkout's own `server/logs/activity.jsonl`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_treat_command
"""

import re
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTestMixin

from commands import healing_commands as heal
from commands.default_cmdsets import CharacterCmdSet
from commands.healing_commands import CmdTreat
from tests.test_activity_log import ActivityLogMixin
from tests.test_currency_commands import SecondSessionMixin
from tests.test_wound_clocks import _Clock, _said
from typeclasses.characters import Character
from world import names, skill_base, skillcheck, timed_actions, treatment, wounds
from world.survival_buffs import Starving

TEST_DIE = "world.skillcheck.randint"
ROW_DIE = "world.treatment.randint"
TIME_DIE = "commands.healing_commands.randint"

SKILL = 50
CRIT, WIN, LOSE, FUMBLE = 4, 30, 80, 99
FIGURE = re.compile(r"\d")


def _lines(msg_mock):
    """What a patched `msg` received as text; a snapshot push carries none."""
    return [line for line, call in zip(_said(msg_mock), msg_mock.call_args_list)
            if call.args or call.kwargs.get("text") is not None]


def _never(char, marker):
    """Another action's callback; the patched `delay` never fires it."""


class _Treat(ActivityLogMixin, SecondSessionMixin, EvenniaCommandTestMixin, _Clock):
    """`char1` treats `char2`, who has a session; arms 3, legs 4, head 4."""

    def setUp(self):
        super().setUp()
        self.char1.skills.get("first_aid").current = SKILL
        self.assertEqual(skill_base.value_of(self.char1, "first_aid"), SKILL)
        self.assertEqual(self.char1.physical_modifier(), 0)
        slot = mock.patch("world.timed_actions.delay")
        self.slot = slot.start()
        teach = mock.patch.object(Character, "attempt_skill_improvement",
                                  autospec=True, return_value=None)
        self.teach = teach.start()
        for patcher in (slot, teach):
            self.addCleanup(patcher.stop)
        self.who = f"#{self.char2.id}"

    def give(self, *keys, char=None):
        """Material in the hands, by prototype."""
        objs = [spawn(key)[0] for key in keys]
        for obj in objs:
            obj.location = char or self.char1
        return objs

    def carried(self, tag, char=None):
        return [obj for obj in (char or self.char1).contents
                if obj.tags.has(tag, category=heal.MATERIAL_CATEGORY)]

    def hurt(self, char=None, **damage):
        (char or self.char2).db.body_damage = dict(damage)

    def begin(self, args=None, die=2, caller=None, cmdstring="treat"):
        """`treat` typed, the time's die fixed; (caller's text, patient's lines)."""
        args = self.who if args is None else args
        with mock.patch(TIME_DIE, return_value=die), \
                mock.patch.object(self.char2, "msg") as patient:
            out = self.call(CmdTreat(), f" {args}", caller=caller or self.char1,
                            cmdstring=cmdstring)
        return out, _lines(patient)

    def fire(self, roll=WIN, die=2):
        """The time is out: the scheduled callback, by hand, with the dice fixed."""
        (_seconds, callback, *args), _kwargs = self.slot.call_args
        with mock.patch(TEST_DIE, return_value=roll), \
                mock.patch(ROW_DIE, return_value=die), \
                mock.patch.object(self.char1, "msg") as healer, \
                mock.patch.object(self.char2, "msg") as patient:
            callback(*args)
        return _lines(healer), _lines(patient)

    def started(self):
        return self.char1.ndb.timed_action is not None

    def checked(self):
        """A spy on the test that keeps every call's modifier."""
        real = skillcheck.skill_check
        seen = []

        def spy(skill, modifier=0, *args, **kwargs):
            seen.append(modifier)
            return real(skill, modifier, *args, **kwargs)

        return mock.patch("world.skillcheck.skill_check", side_effect=spy), seen


class TestTheForm(_Treat):
    def test_treat_and_tend_are_the_command(self):
        commands = {}
        for cmd in CharacterCmdSet().commands:
            for name in [cmd.key, *cmd.aliases]:
                commands[name] = type(cmd)
        self.assertIs(commands["treat"], CmdTreat)
        self.assertIs(commands["tend"], CmdTreat)

    def test_the_location_is_read_from_the_end(self):
        for args, expected in (
                ("youth", ("youth", None, None)),
                ("youth left arm", ("youth", "left_arm", None)),
                ("lean grey youth Left Arm", ("lean grey youth", "left_arm", None)),
                ("youth left_leg", ("youth", "left_leg", None)),
                ("youth head", ("youth", "head", None)),
                ("head", ("head", None, None)),
                ("left arm", ("", "left_arm", heal.WHOM)),
                ("youth arm", ("", None, "Which arm, left or right?")),
                ("youth leg", ("", None, "Which leg, left or right?")),
                ("", ("", None, None))):
            with self.subTest(args=args):
                self.assertEqual(heal.parse_target(args), expected)

    def test_treat_alone_asks_whom(self):
        out, _ = self.begin("")
        self.assertEqual(out, heal.WHOM)
        self.slot.assert_not_called()

    def test_a_bare_arm_asks_which(self):
        self.hurt(left_arm=1)
        self.give("bandage")
        out, _ = self.begin(f"{self.who} arm")
        self.assertEqual(out, "Which arm, left or right?")
        self.assertFalse(self.started())

    def test_tend_begins_as_treat_does(self):
        self.hurt(left_leg=2)
        self.give("bandage")
        out, _ = self.begin(cmdstring="tend")
        self.assertIn("begin to bind the hurt left leg", out)
        self.assertTrue(self.started())


class TestRefusals(_Treat):
    def refused(self, args, line, material=True):
        if material:
            self.give("bandage")
        out, _ = self.begin(args)
        self.assertIn(line, out)
        self.assertFalse(self.started())
        self.slot.assert_not_called()
        if material:
            self.assertEqual(len(self.carried("bandage")), 1)
        return out

    def test_a_thing_is_refused(self):
        self.refused(f"#{self.obj1.id}", "You cannot treat ")

    def test_a_patient_in_another_room_is_refused_at_the_start(self):
        # ML17 (Close Combat ML-T16). Red before green: against `d4e14fe` a
        # Builder's #dbref began a treatment across rooms (BACKLOG).
        self.hurt(left_leg=2)
        self.char2.location = self.room2
        self.refused(self.who, names.NOT_HERE)

    def test_a_creature_is_refused(self):
        rabbit = create_object("typeclasses.creatures.Creature", key="rabbit",
                               location=self.room1)
        self.refused(f"#{rabbit.id}", heal.CREATURE)

    def test_a_statue_is_refused(self):
        self.hurt(left_leg=2)
        self._disconnect_second_session()
        self.assertTrue(self.char2.is_statue)
        self.refused(self.who, heal.STONE)

    def test_an_unhurt_body_has_nothing_to_treat(self):
        self.refused(self.who, heal.NOTHING_THERE)

    def test_oneself_unhurt_has_nothing_to_treat(self):
        self.refused("me", heal.NOTHING_ON_YOU)

    def test_an_unhurt_location_named_is_refused_by_name(self):
        self.hurt(left_leg=2)
        self.refused(f"{self.who} left arm", "The left arm is not hurt.")

    def test_a_body_hurt_only_where_it_is_marked_is_told_why(self):
        self.hurt(left_arm=1)
        wounds.mark_tended(self.char2, "left_arm")
        self.refused(self.who, "The left arm has been tended already; it needs "
                               "time now, not another bandage.")

    def test_a_maimed_location_wants_a_surgeon(self):
        self.hurt(left_arm=6)
        self.char2.db.wound_states = {"left_arm": wounds.MAIMED}
        self.refused(self.who, "The left arm is maimed; that is past bandages, "
                               "and wants a surgeon.")

    def test_a_maimed_location_tended_already_still_wants_a_surgeon(self):
        self.hurt(left_arm=6)
        self.char2.db.wound_states = {"left_arm": wounds.MAIMED}
        wounds.mark_tended(self.char2, "left_arm")
        self.refused(f"{self.who} left arm", "The left arm is maimed; that is past "
                                             "bandages, and wants a surgeon.")

    def test_a_body_with_only_that_location_is_told_the_same(self):
        # No location named: `why_not` gives the worst one's reason.
        self.hurt(left_arm=6)
        self.char2.db.wound_states = {"left_arm": wounds.MAIMED}
        wounds.mark_tended(self.char2, "left_arm")
        self.refused(self.who, "The left arm is maimed; that is past bandages, "
                               "and wants a surgeon.")

    def test_a_starving_body_is_refused_for_its_hit_points(self):
        self.hurt(left_leg=2)
        self.char2.buffs.add(Starving)
        self.refused(self.who, "Hunger and thirst have hold of that body;")

    def test_no_material_is_refused_and_nothing_starts(self):
        self.hurt(left_leg=2)
        self.refused(self.who, heal.NO_MATERIAL, material=False)

    def test_a_busy_healer_is_told_by_the_slot_and_nothing_is_noted(self):
        self.hurt(left_leg=2)
        self.give("bandage")
        timed_actions.start(self.char1, "work", 60, _never, label="working")
        out, _ = self.begin()
        self.assertIn("You are already working.", out)
        self.assertEqual(self.char1.ndb.timed_action.key, "work")
        self.assertIsNone(wounds.treated_by(self.char2, "left_leg"))

    def test_a_second_healer_on_the_same_location_is_refused_not_on_another(self):
        self.hurt(left_arm=1, left_leg=2)
        self.give("bandage", char=self.char2)
        self.begin("me left arm", caller=self.char2)
        self.assertIs(wounds.treated_by(self.char2, "left_arm"), self.char2)
        self.give("bandage")
        out, _ = self.begin(f"{self.who} left arm")
        self.assertIn(names.line_start(self.char2, self.char1)
                      + " is already tending the left arm.", out)
        self.assertFalse(self.started())
        out, _ = self.begin(f"{self.who} left leg")
        self.assertTrue(self.started())
        self.assertIs(wounds.treated_by(self.char2, "left_leg"), self.char1)

    def test_no_refusal_holds_a_figure(self):
        lines = [heal.WHOM, heal.WHICH, heal.NOT_A_BODY, heal.CREATURE, heal.STONE,
                 heal.NOTHING_THERE, heal.NOTHING_ON_YOU, heal.NO_MATERIAL, heal.ALREADY,
                 *heal.REFUSALS.values()]
        for line in lines:
            with self.subTest(line=line):
                self.assertNotRegex(line, FIGURE)


class TestTheTime(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=2)
        (self.bandage,) = self.give("bandage")

    def test_one_to_three_minutes_in_the_healers_slot_and_noted_on_the_patient(self):
        for die in (1, 2, 3):
            with self.subTest(die=die):
                self.slot.reset_mock()
                self.begin(die=die)
                (seconds, callback, *args), _ = self.slot.call_args
                marker = self.char1.ndb.timed_action.marker
                self.assertEqual(seconds, die * heal.TREAT_SECONDS)
                self.assertIs(callback, heal._finish_treatment)
                self.assertEqual(args, [self.char1, self.char2, "left_leg", marker])
                self.assertEqual(self.char1.ndb.timed_action.label, "treating")
                self.assertIsNone(self.char2.ndb.timed_action)
                self.assertIs(wounds.treated_by(self.char2, "left_leg"), self.char1)
                timed_actions.interrupt(self.char1)

    def test_a_shared_word_finds_the_other(self):
        # Close Combat ML-T16 (MLD11). Red before green: against `d4e14fe`
        # the healer is among the candidates and `youth` is a multimatch.
        self.char1.sdesc.add("a lean, grey-eyed youth")
        self.char2.sdesc.add("a lean, grey-eyed youth")
        self.begin("youth")
        (_seconds, _callback, *args), _ = self.slot.call_args
        self.assertEqual(args[:3], [self.char1, self.char2, "left_leg"])
        timed_actions.interrupt(self.char1)

    def test_nothing_is_used_at_the_start(self):
        self.begin()
        self.assertEqual(self.carried("bandage"), [self.bandage])

    def test_a_step_by_the_healer_ends_it_and_nothing_is_used(self):
        self.begin()
        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.move_to(self.room2, quiet=True)
        self.assertIn(heal.INTERRUPTED, _said(msg))
        healer, _ = self.fire()
        self.assertEqual(healer, [])
        self.assertEqual(self.carried("bandage"), [self.bandage])
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 2})

    def test_a_patient_who_walks_out_ends_it_and_nothing_is_used(self):
        self.begin()
        self.char2.move_to(self.room2, quiet=True)
        healer, patient = self.fire()
        self.assertEqual(healer, [heal.GONE])
        self.assertEqual(patient, [])
        self.assertEqual(self.carried("bandage"), [self.bandage])
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 2})

    def test_a_patient_who_dies_in_between_ends_it(self):
        self.begin()
        self.char2.at_character_death(killer="wound")
        healer, _ = self.fire()
        self.assertEqual(healer, [heal.GONE])
        self.assertEqual(self.carried("bandage"), [self.bandage])

    def test_a_patient_turned_to_stone_ends_it(self):
        self.begin()
        self._disconnect_second_session()
        healer, _ = self.fire()
        self.assertEqual(healer, [heal.GONE])
        self.assertEqual(self.carried("bandage"), [self.bandage])

    def test_the_row_is_the_row_that_applies_when_the_time_is_out(self):
        self.begin()
        self.hurt(left_leg=4)   # leg 4: 0, a Serious Wound now
        healer, _ = self.fire(WIN)
        self.assertIn("You bind the left leg's wound closed; it will bear use again.", healer)
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 3})
        self.assertEqual(set(wounds.tended_of(self.char2)), {"left_leg"})

    def test_the_material_is_looked_for_again(self):
        self.begin()
        self.bandage.delete()
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.NOTHING_LEFT])
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 2})
        self.assertEqual(set(wounds.tended_of(self.char2)), set())

    def test_a_refusal_at_the_end_uses_nothing(self):
        self.begin()
        wounds.mark_tended(self.char2, "left_leg")
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, ["The left leg has been tended already; it needs "
                                  "time now, not another bandage."])
        self.assertEqual(self.carried("bandage"), [self.bandage])

    def test_a_senseless_body_with_nothing_else_is_roused(self):
        self.hurt()
        self.char2.db.wound_unconscious = {"until": self.now.return_value + 600,
                                           "location": "head"}
        out, _ = self.begin()
        self.assertIn(heal.BEGIN_ROUSE.format(
            patient=self.char2.get_display_name(self.char1)), out)
        (_seconds, _callback, *args), _ = self.slot.call_args
        self.assertIsNone(args[2])
        self.assertIsNone(self.char2.ndb.wound_treatment)
        healer, _ = self.fire(WIN)
        self.assertFalse(wounds.unconscious(self.char2))
        self.assertIn(heal.WON[treatment.UNCONSCIOUS], healer)
        self.assertEqual(self.carried("bandage"), [])


class TestTheMaterial(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=2)

    def test_a_bandage_is_taken_before_cloth_at_no_penalty(self):
        self.give("cloth", "bandage")
        out, _ = self.begin()
        self.assertIn(heal.WITH[heal.BANDAGE], out)
        patcher, seen = self.checked()
        with patcher:
            self.fire(WIN)
        self.assertEqual(seen, [0])
        self.assertEqual(self.carried("bandage"), [])
        self.assertEqual(len(self.carried("cloth")), 1)

    def test_cloth_alone_is_used_at_minus_twenty_and_said(self):
        self.give("cloth")
        out, _ = self.begin()
        self.assertIn("with strips torn from your cloth", out)
        patcher, seen = self.checked()
        with patcher:
            healer, _ = self.fire(WIN)
        self.assertEqual(seen, [treatment.CLOTH_PENALTY])
        self.assertEqual(self.carried("cloth"), [])
        self.assertIn("You tie off the cloth on the left leg; it will mend the better "
                      "for it.", healer)

    def test_a_lost_test_spends_the_bandage_and_may_be_made_again(self):
        self.give("bandage", "bandage")
        self.begin()
        healer, patient = self.fire(LOSE)
        self.assertIn("You do what you can for the left leg, but it does no good; "
                      "the bandage is spent.", healer)
        self.assertEqual(len(self.carried("bandage")), 1)
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 2})
        self.begin()
        self.assertTrue(self.started())

    def test_a_fumble_spends_the_bandage_and_hurts_the_treated_location(self):
        self.give("bandage")
        self.begin()
        healer, patient = self.fire(FUMBLE)
        self.assertIn("Your hands slip, and you make the left leg worse.", healer)
        self.assertIn(names.line_start(self.char1, self.char2)
                      + " fumbles, and your left leg hurts worse.", patient)
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 3})
        self.assertEqual(self.carried("bandage"), [])

    def test_oneself_at_minus_ten(self):
        self.hurt(char=self.char1, left_leg=2)
        self.give("bandage")
        out, bystander = self.begin("me")
        self.assertIn("You begin to bind your hurt left leg, with a bandage.", out)
        self.assertEqual(len(bystander), 1)   # char2 stands by: the room's line alone
        self.assertIn("sits down to tend a wound", bystander[0])
        patcher, seen = self.checked()
        with patcher:
            healer, _ = self.fire(WIN)
        self.assertEqual(seen, [treatment.SELF_PENALTY])
        self.assertIn("You tie off the bandage on your left leg; it will mend the better "
                      "for it.", healer)
        self.assertEqual(wounds.damage_of(self.char1), {})   # whole: 2 - 2


class TestTheLines(_Treat):
    def setUp(self):
        super().setUp()
        self.give("bandage")

    def test_three_lines_at_the_start_with_no_figure_and_no_strangers_key(self):
        self.hurt(left_leg=2)
        with mock.patch.object(self.room1, "msg_contents") as room:
            out, patient = self.begin()
        name = self.char2.get_display_name(self.char1)
        self.assertEqual(out, f"You kneel beside {name} and begin to bind the hurt "
                              "left leg, with a bandage.")
        self.assertEqual(patient, [names.line_start(self.char1, self.char2)
                                   + " kneels beside you and begins to tend your left leg."])
        for line in (out, *patient):
            self.assertNotRegex(line, FIGURE)
        self.assertNotIn(self.char1.key, patient[0])
        self.assertNotIn(self.char2.key, out)
        ((text,), kwargs), = room.call_args_list
        self.assertEqual(text, heal.BEGIN_ROOM)
        self.assertEqual(kwargs["mapping"], {"healer": self.char1, "patient": self.char2})
        self.assertEqual(set(kwargs["exclude"]), {self.char1, self.char2})

    def test_a_serious_and_a_major_wound_in_words(self):
        self.hurt(left_leg=4)
        out, _ = self.begin()
        self.assertIn("begin to bind the left leg's serious wound", out)
        timed_actions.interrupt(self.char1)
        self.blow(6, "left_arm", char=self.char2)   # arm 3: -3, a clock
        out, _ = self.begin()
        self.assertIn("press hard on the left arm, which is bleeding out", out)

    def test_a_won_injured_row_has_its_lines(self):
        self.hurt(left_leg=2)
        self.begin()
        with mock.patch.object(self.room1, "msg_contents") as room:
            healer, patient = self.fire(WIN)
        self.assertEqual(healer, ["You tie off the bandage on the left leg; it will mend "
                                  "the better for it."])
        self.assertEqual(patient, [names.line_start(self.char1, self.char2)
                                   + " finishes binding your left leg."])
        ((text,), _kwargs), = room.call_args_list
        self.assertEqual(text, heal.END_ROOM)

    def test_a_won_major_row_stops_the_bleeding(self):
        self.blow(6, "left_arm", char=self.char2)
        self.begin()
        healer, patient = self.fire(WIN)
        self.assertIn("The bleeding from the left arm slows, and stops.", healer)
        self.assertNotIn("left_arm", wounds.clocks_of(self.char2))
        self.assertIn(names.line_start(self.char1, self.char2)
                      + " stops the bleeding from your left arm.", patient)

    def test_the_improvement_is_told_through_its_one_renderer(self):
        self.hurt(left_leg=2)
        self.begin()
        self.teach.return_value = {"rolled": True}
        with mock.patch.object(Character, "_improvement_feedback", autospec=True,
                               return_value="Your First Aid grows.") as feedback:
            healer, _ = self.fire(WIN)
        feedback.assert_called_once_with(self.char1, {"rolled": True})
        self.assertEqual(healer[-1], "Your First Aid grows.")

    def test_oneself_tells_the_room_and_no_patient(self):
        self.hurt(char=self.char1, left_leg=2)
        with mock.patch.object(self.room1, "msg_contents") as room:
            self.begin("me")
        ((text,), kwargs), = room.call_args_list
        self.assertEqual(text, heal.BEGIN_ROOM_SELF)
        self.assertEqual(kwargs["mapping"], {"healer": self.char1})

    def test_no_line_of_the_command_holds_a_figure(self):
        lines = [heal.BEGIN_OTHER, heal.BEGIN_SELF, *heal.BEGIN.values(), heal.BEGIN_ROUSE,
                 heal.BEGIN_PATIENT, heal.BEGIN_ROOM, heal.BEGIN_ROOM_SELF, heal.INTERRUPTED,
                 heal.GONE, heal.NOTHING_LEFT, *heal.WON.values(), heal.WON_LIMB, heal.LOST,
                 heal.LOST_ROUSE, heal.FUMBLED, *heal.WON_PATIENT.values(),
                 heal.LOST_PATIENT, heal.FUMBLED_PATIENT, heal.END_ROOM, heal.END_ROOM_SELF]
        for line in lines:
            with self.subTest(line=line):
                self.assertNotRegex(line, FIGURE)
                self.assertNotIn(".key", line)


class TestThePushes(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=2)
        self.give("bandage")
        self.begin()
        push = mock.patch("world.client_state.push")
        soon = mock.patch("world.client_state.push_soon")
        self.push, self.soon = push.start(), soon.start()
        for patcher in (push, soon):
            self.addCleanup(patcher.stop)

    def test_a_won_treatment_pushes_the_healers_hands_and_the_patients_body(self):
        self.fire(WIN)
        self.assertIn(mock.call(self.char1, "char"), self.soon.call_args_list)
        self.assertIn(mock.call(self.char2, "char"), self.push.call_args_list)

    def test_a_refusal_at_the_end_pushes_nothing(self):
        wounds.mark_tended(self.char2, "left_leg")
        self.fire(WIN)
        self.assertNotIn(mock.call(self.char1, "char"), self.soon.call_args_list)
        self.push.assert_not_called()


class TestTheLog(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=2)

    def logged(self):
        """The `treat` lines, without the clock's two fields."""
        return [{key: value for key, value in entry.items() if key not in ("ts", "gt")}
                for entry in self.activity_records("treat")]

    def line(self, row, result, material="bandage"):
        return {"kind": "treat", "actor": [self.char1.dbref, self.char1.key],
                "room": self.room1.dbref,
                "counterpart": [self.char2.dbref, self.char2.key],
                "skill": "first_aid", "row": row, "result": result, "material": material}

    def test_each_result_writes_one_line_with_the_five_fields(self):
        results = ((CRIT, "critical"), (WIN, "success"), (LOSE, "failure"),
                   (FUMBLE, "fumble"))
        # A loop and not subTest: a failing subTest cannot be sent back from a
        # parallel worker (Testing Reference §28.1).
        for count, (roll, result) in enumerate(results, start=1):
            self.hurt(left_leg=2)
            self.char2.attributes.remove("wound_tended")
            self.give("bandage")
            self.begin()
            self.fire(roll)
            lines = self.logged()
            self.assertEqual(len(lines), count, result)
            self.assertEqual(lines[-1], self.line("injured", result))

    def test_the_row_is_the_row_that_applied_when_the_time_was_out(self):
        self.give("bandage")
        self.begin()
        self.hurt(left_leg=4)   # leg 4: 0, a Serious Wound now
        self.fire(WIN)
        self.assertEqual(self.logged(), [self.line("serious", "success")])

    def test_cloth_is_written_as_cloth(self):
        self.give("cloth")
        self.begin()
        self.fire(LOSE)
        self.assertEqual(self.logged(), [self.line("injured", "failure", "cloth")])

    def test_oneself_is_the_healers_own_pair(self):
        self.hurt(char=self.char1, left_leg=2)
        self.give("bandage")
        self.begin("me")
        self.fire(WIN)
        (entry,) = self.logged()
        self.assertEqual(entry["counterpart"], [self.char1.dbref, self.char1.key])
        self.assertEqual(entry["counterpart"], entry["actor"])

    def test_the_unconsciousness_has_its_row(self):
        self.hurt()
        self.char2.db.wound_unconscious = {"until": self.now.return_value + 600,
                                           "location": "head"}
        self.give("bandage")
        self.begin()
        self.fire(WIN)
        self.assertEqual(self.logged(), [self.line("unconscious", "success")])

    def test_a_fault_in_the_outcomes_lines_keeps_the_line(self):
        self.give("bandage")
        self.begin()
        with mock.patch.object(heal, "_tell_outcome", side_effect=RuntimeError), \
                mock.patch.object(heal.logger, "log_trace"):
            healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.BROKEN])
        self.assertEqual(self.logged(), [self.line("injured", "success")])

    def test_a_healer_who_walked_away_writes_nothing(self):
        self.give("bandage")
        self.begin()
        self.char1.move_to(self.room2, quiet=True)
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [])
        self.assertEqual(self.logged(), [])

    def test_a_patient_who_walked_out_writes_nothing(self):
        self.give("bandage")
        self.begin()
        self.char2.move_to(self.room2, quiet=True)
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.GONE])
        self.assertEqual(self.logged(), [])

    def test_the_material_gone_writes_nothing(self):
        (bandage,) = self.give("bandage")
        self.begin()
        bandage.delete()
        healer, _ = self.fire(WIN)
        self.assertEqual(healer, [heal.NOTHING_LEFT])
        self.assertEqual(self.logged(), [])

    def test_a_refusal_at_the_end_writes_nothing(self):
        self.give("bandage")
        self.begin()
        wounds.mark_tended(self.char2, "left_leg")
        healer, _ = self.fire(WIN)
        self.assertEqual(len(healer), 1)
        self.assertIn("has been tended already", healer[0])
        self.assertEqual(self.logged(), [])

"""
`stop` (Close Combat Decomposition ML-T5; Combat Design ML19, an addition to
Timed Actions D7).

`stop` interrupts whatever the timed-action slot holds with no reason handed
in, so each action speaks with the line it recorded at `start()`. Each class
names what it pressures:

- **TestStopAChore / ACraft / ARest / ATreatment** -- the action's own line,
  started through its own command so the line is the real one, and D7's
  promise: the callback that fires afterwards with the old marker pays,
  uses and changes nothing. A rest reads its recorded *You get up,
  interrupting your rest.*, not `rest`'s *You stop resting.* (OQ-ML8).
- **TestStopWithNothing** -- an empty slot is told so and nothing is called.
- **TestStopACollapsedBody** -- the refusal comes first, as in `at_pre_move`:
  a collapse's recovery carries no line, and interrupted it would leave
  `db.collapsed` with no clock to clear it.
- **TestStopIsEveryones** -- the cmdset answers to `stop`, and to `attack`
  (ML-T14b), and the help that lists how an action ends names it, `attack`'s
  among them.

`delay` is patched where `start()` consumes it, or the callback is fired by
hand, as in `tests/test_rest.py`.

Red before green: against `68df0a4` the module does not import --
`commands.melee_commands` does not exist, which is *no such command*. One
import error, not sixteen red tests.
"""

from unittest import mock

from django.test import override_settings
from evennia.utils.test_resources import EvenniaCommandTest

from commands import healing_commands as heal
from commands.consumption_commands import CmdRest
from commands.default_cmdsets import CharacterCmdSet
from commands.healing_commands import CmdOperate, CmdTreat
from commands.melee_commands import NOTHING_TO_STOP, CmdAttack, CmdStop
from commands.work_commands import CmdWork, _finish_task
from typeclasses.characters import _rest_tick
from world import fatigue, timed_actions, wounds

from tests.test_craft_command import CraftTestBase
from tests.test_rest import SEEN, TIRED, RestTestBase
from tests.test_treat_command import _Treat
from tests.test_work_command import WorkTestBase, _marker_of, captured_messages
from tests.test_wound_clocks import _said

CHORE = "You break off what you were doing."
CRAFT = "You set your crafting aside; your materials are untouched."
REST = "You get up, interrupting your rest."


def _never(char, marker):
    """Another action's callback; the patched `delay` never fires it."""


class TestStopAChore(WorkTestBase):
    def setUp(self):
        super().setUp()
        override = override_settings(TREASURY_DBREF=self.treasury.dbref)
        override.enable()
        self.addCleanup(override.disable)

    def test_the_chore_says_its_own_line(self):
        self.call(CmdWork(), "sweep", caller=self.char1)
        self.call(CmdStop(), "", CHORE, caller=self.char1)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_chore_pays_nothing(self):
        before = self.char1.currency.value
        self.call(CmdWork(), "sweep", caller=self.char1)
        chore = _marker_of(self.char1)
        self.call(CmdStop(), "", caller=self.char1)
        _finish_task(self.char1, "sweep", chore)
        self.assertEqual(self.char1.currency.value, before)


class TestStopACraft(CraftTestBase):
    def test_the_craft_says_its_own_line(self):
        self.start_craft()
        self.call(CmdStop(), "", CRAFT, caller=self.char1)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_craft_uses_nothing(self):
        scheduled = self.start_craft()
        self.call(CmdStop(), "", caller=self.char1)
        self.finish(scheduled)
        for obj in self.fibres:
            self.assertIsNotNone(obj.pk)
        self.assertEqual(self.twine_in(self.char1), [])


class TestStopARest(RestTestBase):
    def test_the_rest_says_its_recorded_line(self):
        self.start_rest()
        returned = self.call(CmdStop(), "", REST, caller=self.char1)
        self.assertNotIn("You stop resting.", returned)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_room_sees_the_rester_get_up(self):
        self.start_rest()
        with captured_messages(self.char2) as room:
            self.call(CmdStop(), "", caller=self.char1)
        self.assertIn(f"{SEEN} gets up.", "\n".join(room))

    def test_the_tick_after_changes_nothing(self):
        marker = self.start_rest()
        self.call(CmdStop(), "", caller=self.char1)
        with mock.patch("typeclasses.characters.delay") as rescheduled:
            _rest_tick(self.char1, marker)
        self.assertEqual(self.fatigue.current, TIRED)
        rescheduled.assert_not_called()


class TestStopATreatment(_Treat):
    def setUp(self):
        super().setUp()
        self.hurt(left_leg=2)
        (self.bandage,) = self.give("bandage")
        self.begin()

    def test_the_treatment_says_its_own_line(self):
        self.call(CmdStop(), "", heal.INTERRUPTED, caller=self.char1)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_note_on_the_patient_is_no_longer_believed(self):
        self.assertIs(wounds.treated_by(self.char2, "left_leg"), self.char1)
        self.call(CmdStop(), "", caller=self.char1)
        self.assertIsNone(wounds.treated_by(self.char2, "left_leg"))

    def test_the_bandage_is_kept_and_the_wound_left_as_it_was(self):
        self.call(CmdStop(), "", caller=self.char1)
        healer, patient = self.fire()
        self.assertEqual((healer, patient), ([], []))
        self.assertEqual(self.carried("bandage"), [self.bandage])
        self.assertEqual(wounds.damage_of(self.char2), {"left_leg": 2})


class TestStopWithNothing(EvenniaCommandTest):
    character_typeclass = "typeclasses.characters.Character"

    def test_an_empty_slot_is_told_so_and_nothing_is_interrupted(self):
        with mock.patch("world.timed_actions.interrupt") as interrupt:
            self.call(CmdStop(), "", NOTHING_TO_STOP, caller=self.char1)
        interrupt.assert_not_called()


class TestStopACollapsedBody(EvenniaCommandTest):
    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        slot = mock.patch("world.timed_actions.delay")
        slot.start()
        self.addCleanup(slot.stop)

    def test_a_collapsed_body_is_refused_and_its_recovery_runs_on(self):
        self.char1.collapse()
        recovery = timed_actions.is_busy(self.char1)
        self.assertEqual(recovery.key, fatigue.COLLAPSE_KEY)
        self.call(CmdStop(), "", fatigue.CANNOT_MOVE, caller=self.char1)
        self.assertIs(timed_actions.is_busy(self.char1), recovery)
        self.assertTrue(self.char1.db.collapsed)

    def test_a_recovery_a_reload_emptied_is_armed_again(self):
        self.char1.db.collapsed = True   # the flag in db; ndb gone, as at a reload
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.call(CmdStop(), "", fatigue.CANNOT_MOVE, caller=self.char1)
        self.assertEqual(timed_actions.is_busy(self.char1).key, fatigue.COLLAPSE_KEY)

    def test_a_body_knocked_out_is_told_out_cold_and_its_slot_left(self):
        # The wound's own path to unconsciousness is WN's (test_wound_unconscious);
        # here only `refuse_if_collapsed`'s first question is answered yes.
        timed_actions.start(self.char1, "work", 60, _never, label="working")
        held = timed_actions.is_busy(self.char1)
        with mock.patch("world.wounds.unconscious", return_value=True):
            self.call(CmdStop(), "", wounds.OUT_COLD, caller=self.char1)
        self.assertIs(timed_actions.is_busy(self.char1), held)


class TestStopIsEveryones(EvenniaCommandTest):
    def test_the_cmdset_answers_to_stop(self):
        commands = {}
        for cmd in CharacterCmdSet().commands:
            for name in [cmd.key, *cmd.aliases]:
                commands[name] = type(cmd)
        self.assertIn("inventory", commands)   # receipt: the cmdset was built
        self.assertIs(commands["stop"], CmdStop)
        self.assertEqual(CmdStop.locks, "cmd:all()")

    def test_the_cmdset_answers_to_attack(self):
        # ML-T14b: `attack` beside `stop`, for everyone.
        commands = {}
        for cmd in CharacterCmdSet().commands:
            for name in [cmd.key, *cmd.aliases]:
                commands[name] = type(cmd)
        self.assertIn("inventory", commands)   # receipt: the cmdset was built
        self.assertIs(commands["attack"], CmdAttack)
        self.assertEqual(CmdAttack.locks, "cmd:all()")

    def test_the_help_that_lists_how_an_action_ends_names_it(self):
        # Evennia lowers the category when the class is made (6.1.0
        # `commands/command.py:104`, `_init_command`): "General" reads "general".
        self.assertEqual(CmdStop.help_category, "general")
        for cmd in (CmdRest, CmdTreat, CmdOperate, CmdAttack):
            with self.subTest(cmd=cmd.key):
                self.assertIn("|wstop|n", cmd.__doc__)

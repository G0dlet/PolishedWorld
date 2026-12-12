"""
`aim`: a fight that aims before its opening shot (Projectiles Decomposition
PJ-T20a; PJ4 (5), PJD7 (2), (3), PJD13 (4)).

An aim is a fight whose act is a shot and whose intent is `aiming`.
`aim <target>` asks `shoot`'s questions and refuses a running fight of the
body's own; `melee.begin(..., aim=True)` tells the room once and not the
target. Each loaded beat that may act counts one, a Combat Action, to
`melee.AIM_CEILING`, a line to the aimer alone; a beat at the ceiling
spends and says nothing; the beat never looses while it aims. `shoot` at
the target aimed at ends the aim (`melee.end_aim`), and the next loaded
beat looses: the count is emptied, the fight's first shot marked, and the
target told after the shot's lines. The fields die with the slot.

- **TestRefusals** -- `shoot`'s questions, each spending nothing.
- **TestInAFight** -- a fight of one's own refuses: after its first shot,
  at the same target while aiming, anything else; a fight against the body
  that it has not begun does not.
- **TestBegins** -- the intent, the room's line once, the target not told,
  a rabbit that does not flee, nothing spent.
- **TestTheCount** -- one, two, three and a fourth beat; a load first; the
  lines; the room hears nothing; nothing loosed.
- **TestTheShot** -- `shoot` ends the aim and the next beat looses, handed
  the count (PJ-T20b; its bonus is tests/test_melee_aim_bonus.py's); the
  count emptied, the first shot marked, the target told once, after the
  shot; a rabbit that flees the shot; `shoot` at another and `attack`.
- **TestAnAttacker** -- the aimer is an attacker from its first beat: a wolf
  that looks about goes for it with no warning; it is not surprised.
- **TestTheWalk** and **TestStop** -- the count gone with the slot.
- **TestTheCmdset**.

The command is run by hand under `heard`, as `shoot` is in
tests/test_melee_shoot.py; `world.melee.delay` and
`world.timed_actions.delay` are patched, so no beat runs but by hand, the
exchange replaced except where the shot's end is read.

Red before green: against `06bf94d` this module does not import, `CmdAim`
not existing; the task's red is run apart, `aim rabbit` through the command
handler, and Evennia's *Command 'aim rabbit' is not available.*

    evennia test --settings settings.py tests.test_melee_aim
"""

from unittest import mock

from commands import melee_commands as cmds
from commands.default_cmdsets import CharacterCmdSet
from commands.melee_commands import CmdAim, CmdAttack, CmdLoad, CmdShoot, CmdStop
from tests.test_melee_beat import DIE, EXCHANGE, _record, heard
from tests.test_melee_shoot import _Shoot
from world import creature_turn, fatigue, melee, timed_actions, wounds
from world import creature_wounds as cw


class _Aim(_Shoot):
    """char1 with a sling and three bullets, a rabbit, char2 looking on."""

    def aim(self, text="rabbit"):
        return self.run_cmd(CmdAim, text)

    def intent(self):
        return melee.intent_of(self.char1)

    def aimed(self, text="rabbit"):
        """`aim`, and the premise that it began."""
        self.aim(text)
        intent = self.intent()
        self.assertIsNotNone(intent)                              # premise
        self.assertTrue(intent.aiming)                            # premise
        return intent

    def beats(self, n, result=None):
        """`n` beats by hand, a round apart; the lines heard by each."""
        marker = self.intent().marker
        seen = {self.char1: [], self.char2: [], self.target: []}
        self.loosed = 0
        for _ in range(n):
            with heard(self.char1, self.char2, self.target) as one:
                self.beat(marker, result)
            self.loosed += self.exchange.call_count
            for body, lines in one.items():
                seen[body] += lines
            self.refill()
        return seen

    def refused_aim(self, text, line):
        """The aimer hears `line`, and nothing is spent or said."""
        left = melee.actions_left(self.char1)
        carried = len(self.carried())
        seen = self.aim(text)
        self.assertEqual(seen[self.char1], [line])
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])
        self.die.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertEqual(len(self.carried()), carried)
        return seen


class TestRefusals(_Aim):
    def refused(self, text, line):
        self.refused_aim(text, line)
        self.assertIsNone(self.intent())
        self.assertIsNone(self.char1.db.fought_at)

    def test_a_collapsed_body(self):
        self.char1.db.collapsed = True
        self.refused("rabbit", fatigue.CANNOT_HANDLE)

    def test_a_body_knocked_out(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": 2_000_000.0}
        self.refused("rabbit", wounds.OUT_COLD)

    def test_nothing_named(self):
        self.refused("", cmds.AIM_WHAT)

    def test_oneself(self):
        self.refused("me", cmds.ONESELF)

    def test_no_launcher(self):
        self.sling.location = self.room1
        self.refused("rabbit", melee.NOTHING_TO_SHOOT)

    def test_a_broken_sling_says_so(self):
        self.sling.db.condition = 0
        self.refused("rabbit", cmds.BROKEN_LAUNCHER.format(item=self.name(self.sling)))

    def test_no_bullet_at_hand(self):
        for bullet in self.carried():
            bullet.delete()
        self.refused("rabbit", cmds.NONE_AT_HAND.format(kind="bullets"))


class TestInAFight(_Aim):
    def test_after_the_first_shot(self):
        # PJM103.
        intent = self.aimed()
        intent.opened = True
        self.refused_aim("rabbit", cmds.AIM_AFTER_THE_SHOT)

    def test_after_the_first_shot_of_a_fight_begun_by_shoot(self):
        # PJM103.
        self.shoot_at("rabbit")
        self.beats(2)
        self.assertEqual(self.loosed, 1)                          # premise
        self.refused_aim("rabbit", cmds.AIM_AFTER_THE_SHOT)

    def test_the_same_target_while_aiming(self):
        self.aimed()
        self.refused_aim("rabbit", cmds.ALREADY_AIMING.format(
            target=self.target.name_in_sentence(self.char1)))

    def test_a_fight_of_shots_before_its_shot(self):
        self.shoot_at("rabbit")
        self.refused_aim("rabbit", cmds.AIM_IN_A_FIGHT)
        self.assertFalse(self.intent().aiming)

    def test_a_fight_of_blows(self):
        self.begin(how=cw.HOW_BLOW)
        self.refused_aim("rabbit", cmds.AIM_IN_A_FIGHT)

    def test_another_target_while_aiming(self):
        self.aimed()
        wolf = self.wolf()
        self.refused_aim("wolf", cmds.AIM_IN_A_FIGHT)
        self.assertIs(self.intent().target, self.target)

    def test_a_wolf_at_a_body_that_does_not_fight_is_no_bar(self):
        wolf = self.wolf()
        with mock.patch(DIE, return_value=5):
            melee.begin(wolf, self.char1)
        self.aim("wolf")
        self.assertTrue(self.intent().aiming)


class TestBegins(_Aim):
    def test_the_intent(self):
        intent = self.aimed()
        self.assertIs(intent.target, self.target)
        self.assertEqual(intent.how, cw.HOW_SHOT)
        self.assertEqual(intent.aimed, 0)
        self.assertFalse(intent.opened)
        self.assertFalse(intent.told)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "attack")
        self.assertIsNotNone(self.char1.db.fought_at)

    def test_the_room_hears_it_once(self):
        seen = self.aim()
        self.assertEqual(seen[self.char1], ["You take aim at the rabbit."])
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertIn("takes aim at the rabbit.", seen[self.char2][0])

    def test_the_target_is_not_told(self):
        # PJM97.
        with mock.patch.object(type(self.target), "at_attacked") as told:
            self.aim()
        told.assert_not_called()

    def test_a_rabbit_does_not_flee_the_aim(self):
        # PJM97.
        self.aimed()
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_nothing_is_spent(self):
        self.aimed()
        self.assertEqual(melee.actions_left(self.char1), self.full())
        self.assertEqual(len(self.carried()), self.BULLETS)
        self.assertFalse(melee.loaded(self.char1))

    def test_an_aim_is_a_shots(self):
        with self.assertRaises(ValueError):
            with mock.patch(DIE, return_value=5):
                melee.begin(self.char1, self.target, how=cw.HOW_BLOW, aim=True)
        self.assertIsNone(self.intent())

    def test_begin_does_not_aim_when_not_asked(self):
        marker = self.begin()
        self.assertIsNotNone(marker)
        self.assertFalse(self.intent().aiming)
        self.assertTrue(self.intent().told)


class TestTheCount(_Aim):
    def test_not_loaded_the_first_beat_loads(self):
        self.aimed()
        seen = self.beats(1)
        self.assertTrue(melee.loaded(self.char1))
        self.assertEqual(self.intent().aimed, 0)
        self.assertEqual(seen[self.char1], [melee.LOADS])

    def test_loaded_the_first_beat_counts(self):
        self.run_cmd(CmdLoad, "")
        self.aimed()
        self.beats(1)
        self.assertEqual(self.intent().aimed, 1)

    def test_one_two_three(self):
        self.aimed()
        self.beats(1)                                             # the load
        counts = []
        for _ in range(3):
            self.beats(1)
            counts.append(self.intent().aimed)
        self.assertEqual(counts, [1, 2, 3])

    def test_each_beat_counted_spends_a_combat_action(self):
        self.aimed()
        self.beats(1)
        before = melee.actions_left(self.char1)
        self.beat(self.intent().marker)
        self.assertEqual(melee.actions_left(self.char1), before - 1)

    def test_a_fourth_beat_is_not_counted_and_spends_nothing(self):
        # PJM98.
        self.aimed()
        self.beats(4)
        self.assertEqual(self.intent().aimed, melee.AIM_CEILING)
        left = melee.actions_left(self.char1)
        seen = self.beats(1)
        self.assertEqual(self.intent().aimed, melee.AIM_CEILING)
        self.assertEqual(melee.actions_left(self.char1), left + 0)
        self.assertEqual(seen[self.char1], [])

    def test_the_lines(self):
        self.aimed()
        seen = self.beats(5)
        self.assertEqual(seen[self.char1], [
            melee.LOADS, melee.AIM_STEADIER, melee.AIM_STEADIER, melee.AIM_STEADIEST])

    def test_the_room_hears_nothing_of_the_beats(self):
        # PJM102.
        self.aimed()
        seen = self.beats(5)
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])

    def test_nothing_is_loosed_while_it_aims(self):
        self.aimed()
        self.beats(6)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))
        self.assertEqual(len(self.carried()), self.BULLETS)

    def test_the_beat_goes_on_at_the_ceiling(self):
        self.aimed()
        self.beats(5)
        self.assertIsNotNone(self.intent())
        self.delay.assert_called()


class TestTheShot(_Aim):
    def aimed_three(self):
        intent = self.aimed()
        self.beats(4)
        self.assertEqual(intent.aimed, 3)                         # premise
        return intent

    def test_shoot_ends_the_aim_and_keeps_the_count(self):
        intent = self.aimed_three()
        seen = self.shoot_at("rabbit")
        self.assertEqual(seen[self.char1], [cmds.NOW_SHOOTING.format(
            target=self.target.name_in_sentence(self.char1))])
        self.assertEqual(seen[self.char2], [])
        self.assertFalse(intent.aiming)
        self.assertEqual(intent.aimed, 3)

    def test_the_next_beat_looses(self):
        intent = self.aimed_three()
        self.shoot_at("rabbit")
        self.beats(1)
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT,
                                              aimed=3)
        self.assertEqual(intent.aimed, 0)
        self.assertTrue(intent.opened)
        self.assertFalse(melee.loaded(self.char1))

    def test_the_target_is_told_once_after_the_shot(self):
        self.aimed_three()
        self.shoot_at("rabbit")
        order = []
        with mock.patch.object(type(self.target), "at_attacked",
                               side_effect=lambda *a: order.append("told")) as told, \
                mock.patch("world.melee._say", side_effect=lambda *a: order.append("lines")):
            self.beats(4)
        told.assert_called_once_with(self.char1)
        self.assertEqual(order[:2], ["lines", "told"])
        self.assertEqual(self.loosed, 2)                          # two shots, told once

    def test_a_rabbit_flees_the_shot(self):
        self.aimed_three()
        self.shoot_at("rabbit")
        self.assertIsNone(timed_actions.is_busy(self.target))     # premise
        self.beats(1)
        self.assertIsNotNone(timed_actions.is_busy(self.target))
        self.assertIsNone(melee.intent_of(self.target))

    def test_a_target_the_shot_killed_is_not_told(self):
        self.aimed_three()
        self.shoot_at("rabbit")
        with mock.patch.object(type(self.target), "at_attacked") as told:
            self.beats(1, _record(dies=True))
        told.assert_not_called()

    def test_shoot_before_a_beat_looses_at_the_load(self):
        self.aimed()
        self.shoot_at("rabbit")
        self.beats(2)
        self.assertEqual(self.loosed, 1)

    def test_shoot_at_another_turns_and_the_aim_is_gone(self):
        intent = self.aimed_three()
        wolf = self.wolf()
        with mock.patch.object(type(wolf), "at_attacked") as told:
            self.shoot_at("wolf")
        told.assert_called_once_with(self.char1)
        self.assertIs(intent.target, wolf)
        self.assertFalse(intent.aiming)
        self.assertEqual(intent.aimed, 0)
        self.assertTrue(intent.told)

    def test_attack_ends_the_aim_and_the_blow_tells(self):
        intent = self.aimed_three()
        self.attack("rabbit")
        self.assertEqual(intent.how, cw.HOW_BLOW)
        self.assertFalse(intent.aiming)
        self.assertEqual(intent.aimed, 0)
        with mock.patch.object(type(self.target), "at_attacked") as told:
            self.beats(2)
        told.assert_called_once_with(self.char1)

    def test_end_aim_without_an_aim(self):
        self.assertFalse(melee.end_aim(self.char1))
        self.begin()
        self.assertFalse(melee.end_aim(self.char1))


class TestAnAttacker(_Aim):
    def test_the_aimer_is_an_attacker_of_its_target(self):
        self.aimed()
        self.assertEqual(melee.attackers_of(self.target), [self.char1])

    def test_a_wolf_that_looks_about_goes_for_the_aimer_with_no_warning(self):
        wolf = self.wolf()
        self.aimed("wolf")
        self.assertIsNone(timed_actions.is_busy(wolf))            # not told
        with mock.patch("world.creature_turn.delay", create=True), \
                mock.patch(DIE, return_value=5):
            creature_turn._look_about(self.room1)
        intent = melee.intent_of(wolf)
        self.assertIsNotNone(intent)
        self.assertIs(intent.target, self.char1)

    def test_the_aimer_is_not_surprised(self):
        self.aimed()
        melee._surprise(self.char1, melee.EVADE)
        self.assertIsNone(getattr(self.char1.ndb, melee._SURPRISED, None))
        self.assertTrue(self.intent().aiming)


class TestTheWalk(_Aim):
    def test_a_walk_takes_the_count(self):
        # PJM104.
        self.aimed()
        self.beats(3)
        self.assertEqual(self.intent().aimed, 2)                  # premise
        self.char1.move_to(self.room2)
        self.assertIsNone(self.intent())
        self.char1.move_to(self.room1)
        self.aimed()
        self.assertEqual(self.intent().aimed, 0)


class TestStop(_Aim):
    def test_stop_ends_the_aim(self):
        self.aimed()
        self.beats(2)
        seen = self.run_cmd(CmdStop, "")
        self.assertEqual(seen[self.char1], [melee.BROKEN_OFF])
        self.assertIsNone(self.intent())
        self.assertIn("stops fighting.", seen[self.char2][0])

    def test_after_stop_an_aim_begins_again_from_nothing(self):
        intent = self.aimed()
        self.beats(3)
        intent.opened = True
        self.run_cmd(CmdStop, "")
        self.assertEqual(self.aimed().aimed, 0)


class TestTheCmdset(_Aim):
    def test_the_character_cmdset_has_aim(self):
        keys = [cmd.key for cmd in CharacterCmdSet().commands]
        self.assertEqual(keys.count("aim"), 1)

    def test_its_help_is_its_docstring(self):
        self.assertEqual(CmdAim.help_category, CmdShoot.help_category)
        self.assertIn("aim <target>", CmdAim.__doc__)

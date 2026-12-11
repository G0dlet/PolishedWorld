"""
`shoot`: MLD2's order with what the body shoots with before the slot, and
the act of a running fight (Projectiles Decomposition PJ-T12; PJ3 (1), PJ4,
PJ8, PJD8 (3), CS3, MLD2).

- **TestRefusals** -- `attack`'s questions by the same helpers, each
  refusal spending nothing: no slot, no stamp, no die, no Combat Action, no
  line to the room.
- **TestWhatItShootsWith** -- after the guard and before the slot: no
  launcher; a broken one, which says so; the bow, whose kind no item is
  of; a sling and no bullet carried, a bullet in a sack being none.
- **TestTheOrder** -- where two refusals hold, the earlier speaks: the
  guard before the launcher, the launcher before the slot.
- **TestBegins** -- the fight begun, its act a shot, the room told; a
  rabbit flees it and a wolf turns on the shooter (`at_attacked`).
- **TestTheAct** -- a running fight: the verb says the act. `shoot` in a
  fight of blows and `attack` in a fight of shots write the act and
  nothing else, a line to the one who typed; on another target the fight
  turns as well; the mark is not touched; `change_act` alone.
- **TestTheBeat** -- the beat's ends through the same reader: the bow's
  line, where it said *no arrows left*.
- **TestStop** and **TestTheCmdset**.

The command is run by hand under `heard`, as `attack` is in
tests/test_melee_attack.py; `world.melee.delay` and
`world.timed_actions.delay` are patched, so no beat runs but by hand.

Red before green: against `6a3c50b` the module does not import, `CmdShoot`
not existing; the task's red is run apart, `shoot wolf` through the
command handler, and Evennia's *Command 'shoot wolf' is not available.*
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from commands import melee_commands as cmds
from commands.default_cmdsets import CharacterCmdSet
from commands.melee_commands import CmdAttack, CmdShoot, CmdStop
from tests.test_melee_beat import DIE, heard
from tests.test_melee_load import _Load
from world import creature_wounds as cw
from world import fatigue, gear, haven, melee, timed_actions, wounds


class _Shoot(_Load):
    """char1 with a sling and three bullets, a rabbit, char2 looking on."""

    def run_cmd(self, cls, text):
        cmd = cls()
        cmd.caller = self.char1
        cmd.args = f" {text}" if text else ""
        with heard(self.char1, self.target, self.char2) as seen, \
                mock.patch(DIE, return_value=5) as self.die:
            cmd.func()
        return seen

    def shoot_at(self, text):
        return self.run_cmd(CmdShoot, text)

    def attack(self, text):
        return self.run_cmd(CmdAttack, text)

    def refused(self, text, line):
        """The shooter hears `line`, and nothing is spent or said."""
        left = melee.actions_left(self.char1)
        seen = self.shoot_at(text)
        self.assertEqual(seen[self.char1], [line])
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.die.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertEqual(len(self.carried()), self.BULLETS)
        record = timed_actions.is_busy(self.char1)
        self.assertTrue(record is None or record.key != "attack")

    def wolf(self):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room1
        return wolf

    def name(self, obj):
        return obj.get_display_name(self.char1)


class TestRefusals(_Shoot):
    def test_a_collapsed_body(self):
        self.char1.db.collapsed = True
        self.refused("rabbit", fatigue.CANNOT_HANDLE)

    def test_a_body_knocked_out(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": 2_000_000.0}
        self.refused("rabbit", wounds.OUT_COLD)

    def test_nothing_named(self):
        self.refused("", cmds.SHOOT_WHAT)

    def test_nothing_found(self):
        seen = self.shoot_at("wolf")
        self.assertEqual(len(seen[self.char1]), 1)                # Evennia's own line
        self.assertIn("wolf", seen[self.char1][0])
        self.assertIsNone(melee.intent_of(self.char1))
        self.die.assert_not_called()

    def test_oneself(self):
        self.refused("me", cmds.ONESELF)

    def test_an_item(self):
        torch = create_object("typeclasses.objects.Object", key="torch",
                              location=self.room1)
        self.addCleanup(lambda: torch.pk and torch.delete())
        self.refused("torch", cmds.NOT_A_BODY.format(target=self.name(torch)))

    def test_a_dbref_in_another_room(self):
        self.target.location = self.room2
        self.char1.permissions.add("Builder")
        seen = self.shoot_at(self.target.dbref)
        self.assertEqual(len(seen[self.char1]), 1)
        self.assertIsNone(melee.intent_of(self.char1))
        self.die.assert_not_called()

    def test_a_haven(self):
        self.room1.db.is_haven = True
        self.refused("rabbit", haven.HAVEN_REFUSAL)

    def test_another_player_character(self):
        self.refused(self.char2.key, haven.PVP_REFUSAL.format(
            name=self.char2.name_in_sentence(self.char1)))

    def test_a_busy_slot_has_its_own_line(self):
        timed_actions.start(self.char1, "rest", 60, lambda *a: None, label="resting")
        seen = self.shoot_at("rabbit")
        self.assertEqual(len(seen[self.char1]), 1)
        self.assertIn("already", seen[self.char1][0])
        self.assertEqual(seen[self.char2], [])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)


class TestWhatItShootsWith(_Shoot):
    def test_no_launcher(self):
        gear.release(self.char1, self.sling)
        self.refused("rabbit", melee.NOTHING_TO_SHOOT)

    def test_a_launcher_carried_and_not_held(self):
        gear.release(self.char1, self.sling)
        self.assertIs(self.sling.location, self.char1)           # premise
        self.refused("rabbit", melee.NOTHING_TO_SHOOT)

    def test_a_broken_sling_says_so(self):
        self.sling.condition = 0
        self.assertFalse(gear.usable(self.sling))                # premise
        self.refused("rabbit", cmds.BROKEN_LAUNCHER.format(item=self.name(self.sling)))

    def test_a_broken_club_is_no_launcher(self):
        gear.release(self.char1, self.sling)
        club = spawn("club")[0]
        self.addCleanup(lambda: club.pk and club.delete())
        club.location = self.char1
        gear.hold(self.char1, club, "right")
        club.condition = 0
        self.refused("rabbit", melee.NOTHING_TO_SHOOT)

    def test_the_bow(self):
        gear.release(self.char1, self.sling)
        bow = spawn("bow")[0]
        self.addCleanup(lambda: bow.pk and bow.delete())
        bow.location = self.char1
        taken, reason = gear.hold(self.char1, bow)
        self.assertTrue(taken, reason)                           # premise
        line = melee.NOTHING_MADE.format(kind="arrows", item=self.name(bow))
        self.assertEqual(line, "No arrows are made yet for your bow to loose.")
        self.refused("rabbit", line)

    def test_no_bullet(self):
        for bullet in self.carried():
            bullet.delete()
        self.BULLETS = 0
        line = cmds.NONE_AT_HAND.format(kind="bullets")
        self.assertEqual(line, "You have no bullets at hand.")
        self.refused("rabbit", line)

    def test_a_bullet_in_a_sack_is_none(self):
        sack = create_object("typeclasses.objects.Object", key="sack",
                             location=self.char1)
        self.addCleanup(lambda: sack.pk and sack.delete())
        for bullet in self.carried():
            bullet.location = sack
        self.BULLETS = 0
        self.refused("rabbit", cmds.NONE_AT_HAND.format(kind="bullets"))


class TestTheOrder(_Shoot):
    def test_the_guard_before_the_launcher(self):
        gear.release(self.char1, self.sling)
        self.room1.db.is_haven = True
        self.refused("rabbit", haven.HAVEN_REFUSAL)

    def test_a_body_before_the_launcher(self):
        gear.release(self.char1, self.sling)
        self.refused("me", cmds.ONESELF)

    def test_the_launcher_before_the_slot(self):
        # PJM62: a resting body with no sling hears of the sling, and its
        # rest is not asked.
        gear.release(self.char1, self.sling)
        timed_actions.start(self.char1, "rest", 60, lambda *a: None, label="resting")
        with mock.patch("world.melee.begin") as begin:
            seen = self.shoot_at("rabbit")
        self.assertEqual(seen[self.char1], [melee.NOTHING_TO_SHOOT])
        begin.assert_not_called()

    def test_the_launcher_before_a_fight_already_running(self):
        marker = self.begin(how=cw.HOW_BLOW)
        gear.release(self.char1, self.sling)
        seen = self.shoot_at("rabbit")
        self.assertEqual(seen[self.char1], [melee.NOTHING_TO_SHOOT])
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.marker, marker)
        self.assertEqual(intent.how, cw.HOW_BLOW)


class TestBegins(_Shoot):
    def test_the_fight_begins_and_its_act_is_a_shot(self):
        seen = self.shoot_at("rabbit")
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, self.target)
        self.assertEqual(intent.how, cw.HOW_SHOT)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "attack")
        self.assertIsNotNone(self.char1.db.fought_at)
        self.assertEqual(seen[self.char1], ["You go for the rabbit."])
        # Nothing is spent at the start: the first beat loads.
        self.assertEqual(melee.actions_left(self.char1), self.full())
        self.assertEqual(len(self.carried()), self.BULLETS)
        self.assertFalse(melee.loaded(self.char1))

    def test_a_bystander_hears_it(self):
        seen = self.shoot_at("rabbit")
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertIn("goes for the rabbit.", seen[self.char2][0])

    def test_the_target_is_told(self):
        # PJM64.
        with mock.patch.object(type(self.target), "at_attacked") as told:
            self.shoot_at("rabbit")
        told.assert_called_once_with(self.char1)

    def test_a_rabbit_flees_the_shot(self):
        self.shoot_at("rabbit")
        record = timed_actions.is_busy(self.target)
        self.assertIsNotNone(record)
        self.assertIsNone(melee.intent_of(self.target))

    def test_a_wolf_turns_on_the_shooter(self):
        wolf = self.wolf()
        self.shoot_at("wolf")
        intent = melee.intent_of(wolf)
        self.assertIsNotNone(intent)
        self.assertIs(intent.target, self.char1)
        self.assertEqual(intent.how, cw.HOW_BLOW)

    def test_the_first_beat_loads_and_the_second_looses(self):
        self.shoot_at("rabbit")
        marker = melee.intent_of(self.char1).marker
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))
        self.refill()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)


class TestTheAct(_Shoot):
    def hare(self):
        other = self.rabbit()
        other.key = "hare"
        return other

    def test_shoot_in_a_fight_of_blows_changes_the_act(self):
        marker = self.begin(how=cw.HOW_BLOW)
        with mock.patch("world.timed_actions.delay") as slot:
            seen = self.shoot_at("rabbit")
        intent = melee.intent_of(self.char1)
        self.assertEqual(intent.how, cw.HOW_SHOT)
        self.assertIs(intent.marker, marker)
        self.assertIs(intent.target, self.target)
        self.assertEqual(seen[self.char1], ["You will shoot at the rabbit now."])
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])
        # No Initiative, no new call, and the target is not told again.
        self.die.assert_not_called()
        slot.assert_not_called()
        self.delay.assert_not_called()

    def test_the_next_beat_loads(self):
        marker = self.begin(how=cw.HOW_BLOW)
        self.shoot_at("rabbit")
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))

    def test_attack_in_a_fight_of_shots_changes_the_act(self):
        # PJM66.
        marker = self.begin()
        seen = self.attack("rabbit")
        intent = melee.intent_of(self.char1)
        self.assertEqual(intent.how, cw.HOW_BLOW)
        self.assertIs(intent.marker, marker)
        # PJ-T23's STOPP 0, val 2: a sling alone, so the hand strikes.
        self.assertEqual(seen[self.char1], [
            "You will strike at the rabbit now.",
            cmds.UP_CLOSE.format(item=self.sling.get_display_name(self.char1))])
        self.assertEqual(seen[self.char2], [])
        self.die.assert_not_called()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target)

    def test_the_same_act_changes_nothing_and_says_so(self):
        marker = self.begin()
        seen = self.shoot_at("rabbit")
        self.assertEqual(seen[self.char1], [cmds.ALREADY.format(
            target=self.target.name_in_sentence(self.char1))])
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_SHOT)
        self.assertIs(melee.intent_of(self.char1).marker, marker)

    def test_attack_on_the_same_target_in_a_fight_of_blows_is_as_before(self):
        self.begin(how=cw.HOW_BLOW)
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [cmds.ALREADY.format(
            target=self.target.name_in_sentence(self.char1))])

    def test_the_mark_outlives_a_change_and_back(self):
        # PJD7 (1): never cleaned but by the shot.
        marker = self.begin()
        self.beat(marker)
        self.assertTrue(melee.loaded(self.char1))                # premise
        self.attack("rabbit")
        self.assertTrue(melee.loaded(self.char1))
        self.shoot_at("rabbit")
        self.assertTrue(melee.loaded(self.char1))
        self.refill()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)

    def test_shoot_at_another_turns_the_fight_and_keeps_a_shot(self):
        marker = self.begin()
        other = self.hare()
        seen = self.shoot_at("hare")
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, other)
        self.assertIs(intent.marker, marker)
        self.assertEqual(intent.how, cw.HOW_SHOT)
        self.assertEqual(seen[self.char1], ["You leave the rabbit and go for the hare."])

    def test_shoot_at_another_in_a_fight_of_blows_turns_and_shoots(self):
        self.begin(how=cw.HOW_BLOW)
        other = self.hare()
        seen = self.shoot_at("hare")
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, other)
        self.assertEqual(intent.how, cw.HOW_SHOT)
        self.assertEqual(seen[self.char1], ["You leave the rabbit and go for the hare."])

    def test_attack_on_another_in_a_fight_of_shots_turns_and_strikes(self):
        self.begin()
        other = self.hare()
        self.attack("hare")
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, other)
        self.assertEqual(intent.how, cw.HOW_BLOW)

    def test_turn_to_alone_keeps_the_act(self):
        self.begin()
        melee.turn_to(self.char1, self.hare())
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_SHOT)

    def test_a_change_the_guard_refuses_leaves_the_act(self):
        self.begin(how=cw.HOW_BLOW)
        seen = self.shoot_at(self.char2.key)
        self.assertEqual(seen[self.char1], [haven.PVP_REFUSAL.format(
            name=self.char2.name_in_sentence(self.char1))])
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, self.target)
        self.assertEqual(intent.how, cw.HOW_BLOW)

    def test_change_act_without_a_fight_writes_nothing(self):
        self.assertFalse(melee.change_act(self.char1, cw.HOW_SHOT))
        self.assertIsNone(melee.intent_of(self.char1))

    def test_change_act_to_the_same_act_answers_false(self):
        self.begin()
        self.assertFalse(melee.change_act(self.char1, cw.HOW_SHOT))
        self.assertTrue(melee.change_act(self.char1, cw.HOW_BLOW))
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_BLOW)

    def test_change_act_raises_for_a_word_the_door_does_not_take(self):
        self.begin()
        with self.assertRaises(ValueError):
            melee.change_act(self.char1, "throw")
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_SHOT)


class TestTheBeat(_Shoot):
    def test_a_bow_ends_the_fight_with_its_own_line(self):
        marker = self.begin()
        gear.release(self.char1, self.sling)
        bow = spawn("bow")[0]
        self.addCleanup(lambda: bow.pk and bow.delete())
        bow.location = self.char1
        gear.hold(self.char1, bow)
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assertEqual(seen[self.char1], [
            melee.NOTHING_MADE.format(kind="arrows", item=self.name(bow))])
        self.assertIsNone(melee.intent_of(self.char1))

    def test_no_bullet_at_a_beat_keeps_its_line(self):
        marker = self.begin()
        for bullet in self.carried():
            bullet.delete()
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assertEqual(seen[self.char1], ["You have no bullets left."])


class TestStop(_Shoot):
    def test_stop_ends_a_fight_begun_by_shoot(self):
        self.shoot_at("rabbit")
        self.assertIsNotNone(melee.intent_of(self.char1))        # premise
        seen = self.run_cmd(CmdStop, "")
        self.assertEqual(seen[self.char1], [melee.BROKEN_OFF])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertIn("stops fighting.", seen[self.char2][0])


class TestTheCmdset(_Shoot):
    def test_the_character_cmdset_has_shoot(self):
        keys = [cmd.key for cmd in CharacterCmdSet().commands]
        self.assertEqual(keys.count("shoot"), 1)

    def test_its_help_is_its_docstring(self):
        self.assertEqual(CmdShoot.help_category, CmdAttack.help_category)
        self.assertIn("shoot <target>", CmdShoot.__doc__)

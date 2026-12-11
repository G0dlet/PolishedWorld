"""
`load`: the loaded mark outside a fight (Projectiles Decomposition PJ-T19;
PJ4 (3), PJD7 (1), PJD13 (2)).

`load` asks `shoot`'s questions of the body and of what it shoots with,
then whether the shot is ready already, then whether a fight is running --
the body's own intent, or an intent against it in the room -- and writes
the loaded mark through its one writer, `melee._load`: no slot, no time, no
bullet taken, and `melee.LOADS` to the loader alone (PJ-T19's STOPP 0,
val 1 to 3). A haven refuses nothing: there is no target.

- **TestLoads** -- the mark written, the line to the loader alone, nothing
  spent: no slot, no intent, no Combat Action, no die, no bullet; a busy
  slot left as it was; a haven.
- **TestThenShoot** -- loaded and then `shoot`: the first beat is a shot,
  the mark cleared; not loaded, the first beat loads, as before.
- **TestRefusals** -- each refusal writes no mark and spends nothing: a
  collapsed body, a body knocked out, a running Major Wound; no launcher; a
  broken sling; the bow; no bullet at hand; loaded twice.
- **TestTheOrder** -- the sling's line before the fight's.
- **TestInAFight** -- a fight of shots, a fight of blows, a wolf that
  attacks a body that does not fight, and a `stop` with the wolf still at
  it: the fight's line and no mark; the beat loads, a Combat Action spent.
  A wolf in the room that attacks nobody is no fight.
- **TestTheMarkAfter** -- a reload, a `drop`, a `give`, through the game's
  own commands: a reload empties the mark; a sling dropped, or given away,
  is not ready in the hand that has it, and taken up again it is (PJD7 (1)).
- **TestTheCmdset** -- `load` once in the character cmdset; its help its
  docstring, in *Combat*, shorter than `help shoot`.

The commands are run by hand under `heard`, as `shoot` is in
tests/test_melee_shoot.py, and the inventory's through the command handler;
`world.melee.delay` is patched, so no beat runs but by hand.

Red before green: against `acf59de` the module does not import, `CmdLoad`
not existing; the task's red is run apart, `load` through the command
handler, and Evennia's *Command 'load' is not available.*

    evennia test --settings settings.py tests.test_melee_load_command
"""

from unittest import mock

from commands import melee_commands as cmds
from commands.default_cmdsets import CharacterCmdSet
from commands.melee_commands import CmdLoad, CmdShoot, CmdStop
from tests.test_melee_beat import DIE, heard
from tests.test_melee_shoot import _Shoot
from world import creature_wounds as cw
from world import fatigue, gear, melee, timed_actions, wounds


class _LoadCmd(_Shoot):
    """char1 with a sling and three bullets, a rabbit, char2 looking on."""

    def load(self):
        return self.run_cmd(CmdLoad, "")

    def loaded_quietly(self):
        """`load`, and the premise that it loaded."""
        seen = self.load()
        self.assertEqual(seen[self.char1], [melee.LOADS])         # premise
        return seen

    def no_mark(self):
        self.assertIsNone(getattr(self.char1.ndb, melee._LOADED, None))

    def refused_load(self, line):
        """The loader hears `line`; no mark, and nothing spent or said."""
        left = melee.actions_left(self.char1)
        seen = self.load()
        self.assertEqual(seen[self.char1], [line])
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])
        self.no_mark()
        self.die.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertEqual(len(self.carried()), self.BULLETS)
        return seen

    def first_beat(self):
        """`shoot rabbit`, and its first beat by hand; the exchange's mock kept."""
        self.shoot_at("rabbit")
        intent = melee.intent_of(self.char1)
        self.assertIsNotNone(intent)                              # premise
        self.beat(intent.marker)

    def do(self, char, line):
        """A line through the command handler, as a player types it."""
        with mock.patch.object(char, "msg") as msg:
            char.execute_cmd(line)
        return msg


class TestLoads(_LoadCmd):
    def test_the_mark_names_the_sling(self):
        self.loaded_quietly()
        self.assertIs(getattr(self.char1.ndb, melee._LOADED), self.sling)
        self.assertTrue(melee.loaded(self.char1))

    def test_heard_by_the_loader_alone(self):
        seen = self.loaded_quietly()
        self.assertEqual(seen[self.char2], [])
        self.assertEqual(seen[self.target], [])

    def test_nothing_is_spent(self):
        left = melee.actions_left(self.char1)
        self.loaded_quietly()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertEqual(len(self.carried()), self.BULLETS)
        self.die.assert_not_called()
        self.delay.assert_not_called()

    def test_a_busy_slot_is_left_as_it_was(self):
        timed_actions.start(self.char1, "rest", 60, lambda *a: None, label="resting")
        self.loaded_quietly()
        record = timed_actions.is_busy(self.char1)
        self.assertIsNotNone(record)
        self.assertEqual(record.key, "rest")

    def test_a_haven_refuses_nothing(self):
        self.room1.db.is_haven = True
        self.loaded_quietly()
        self.assertTrue(melee.loaded(self.char1))


class TestThenShoot(_LoadCmd):
    def test_loaded_the_first_beat_is_a_shot(self):
        self.loaded_quietly()
        self.first_beat()
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)
        self.assertFalse(melee.loaded(self.char1))

    def test_not_loaded_the_first_beat_loads(self):
        self.first_beat()
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))


class TestRefusals(_LoadCmd):
    def test_a_collapsed_body(self):
        self.char1.db.collapsed = True
        self.refused_load(fatigue.CANNOT_HANDLE)

    def test_a_body_knocked_out(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": 2_000_000.0}
        self.refused_load(wounds.OUT_COLD)

    def test_a_running_major_wound(self):
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.refused_load(wounds.BLEEDING_TOO_FAST)

    def test_no_launcher(self):
        gear.release(self.char1, self.sling)
        self.refused_load(melee.NOTHING_TO_SHOOT)

    def test_a_broken_sling_says_so(self):
        self.sling.condition = 0
        self.refused_load(cmds.BROKEN_LAUNCHER.format(item=self.name(self.sling)))

    def test_the_bow(self):
        gear.release(self.char1, self.sling)
        bow = self.launcher(self.char1, "bow")
        line = melee.NOTHING_MADE.format(kind="arrows", item=self.name(bow))
        self.assertEqual(line, "No arrows are made yet for your bow to loose.")
        self.refused_load(line)

    def test_no_bullet_at_hand(self):
        for bullet in self.carried():
            bullet.delete()
        self.BULLETS = 0
        self.refused_load(cmds.NONE_AT_HAND.format(kind="bullets"))

    def test_loaded_twice(self):
        self.loaded_quietly()
        seen = self.load()
        self.assertEqual(seen[self.char1], [cmds.LOADED_ALREADY])
        self.assertIs(getattr(self.char1.ndb, melee._LOADED), self.sling)

    def test_a_mark_for_another_sling_is_written_again(self):
        other = self.launcher(self.char2)
        melee._load(self.char1, other)
        self.loaded_quietly()
        self.assertIs(getattr(self.char1.ndb, melee._LOADED), self.sling)


class TestTheOrder(_LoadCmd):
    def test_the_sling_before_the_fight(self):
        self.begin(how=cw.HOW_BLOW)
        for bullet in self.carried():
            bullet.delete()
        self.BULLETS = 0
        self.refused_load(cmds.NONE_AT_HAND.format(kind="bullets"))

    def test_ready_already_before_the_fight(self):
        marker = self.begin()
        self.beat(marker)                                         # the beat loads
        seen = self.load()
        self.assertEqual(seen[self.char1], [cmds.LOADED_ALREADY])


class TestInAFight(_LoadCmd):
    def test_a_fight_of_shots(self):
        marker = self.begin()
        self.refused_load(cmds.LOAD_IN_A_FIGHT)
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), self.full() - 1)

    def test_a_fight_of_blows(self):
        self.begin(how=cw.HOW_BLOW)
        self.refused_load(cmds.LOAD_IN_A_FIGHT)

    def test_a_wolf_that_attacks_a_body_that_does_not_fight(self):
        wolf = self.wolf()
        with mock.patch(DIE, return_value=5):
            melee.begin(wolf, self.char1)
        self.assertIsNone(melee.intent_of(self.char1))           # premise
        self.refused_load(cmds.LOAD_IN_A_FIGHT)

    def test_stop_with_the_wolf_still_at_it(self):
        wolf = self.wolf()
        with mock.patch(DIE, return_value=5):
            melee.begin(wolf, self.char1)
        self.shoot_at("wolf")
        self.run_cmd(CmdStop, "")
        self.assertIsNone(melee.intent_of(self.char1))           # premise
        self.refused_load(cmds.LOAD_IN_A_FIGHT)

    def test_a_wolf_that_attacks_nobody_is_no_fight(self):
        self.wolf()
        self.loaded_quietly()

    def test_stop_with_nobody_at_it_loads(self):
        self.shoot_at("rabbit")
        self.run_cmd(CmdStop, "")
        self.loaded_quietly()


class TestTheMarkAfter(_LoadCmd):
    def test_a_reload(self):
        self.loaded_quietly()
        self.char1.nattributes.clear()                          # what a reload leaves
        self.assertFalse(melee.loaded(self.char1))
        self.first_beat()
        self.exchange.assert_not_called()

    def test_a_drop_and_the_sling_taken_up(self):
        self.loaded_quietly()
        self.do(self.char1, "drop sling")
        self.assertEqual(self.sling.location, self.room1)        # premise
        self.assertFalse(melee.loaded(self.char1))
        self.do(self.char1, "get sling")
        self.do(self.char1, "wield sling")
        self.assertIs(gear.held(self.char1)["right"], self.sling)  # premise
        self.first_beat()
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)

    def test_a_give_and_the_sling_given_back(self):
        self.loaded_quietly()
        self.do(self.char1, f"give sling to {self.char2.key}")
        self.assertEqual(self.sling.location, self.char2)        # premise
        self.do(self.char2, "wield sling")
        self.assertIs(gear.held(self.char2)["right"], self.sling)  # premise
        self.assertFalse(melee.loaded(self.char2))
        self.assertFalse(melee.loaded(self.char1))
        # Back by hand: char2 is a statue here, and its description and the
        # stranger's are one, so `give ... to quiet traveller` lists both.
        gear.release(self.char2, self.sling)
        self.sling.move_to(self.char1, quiet=True)
        self.assertEqual(self.sling.location, self.char1)        # premise
        self.do(self.char1, "wield sling")
        self.assertTrue(melee.loaded(self.char1))


class TestTheCmdset(_LoadCmd):
    def test_the_character_cmdset_has_load(self):
        keys = [cmd.key for cmd in CharacterCmdSet().commands]
        self.assertEqual(keys.count("load"), 1)

    def test_its_help_is_its_docstring(self):
        self.assertEqual(CmdLoad.help_category, CmdShoot.help_category)
        self.assertIn("load", CmdLoad.__doc__)

    def test_its_help_is_shorter_than_shoots(self):
        lines = CmdLoad.__doc__.strip().splitlines()
        self.assertLess(len(lines), len(CmdShoot.__doc__.strip().splitlines()))
        self.assertLessEqual(max(len(line.strip()) for line in lines), 70)

"""
`attack`: MLD2's order, and what the attacker is told once the fight has
begun (Close Combat Decomposition ML-T14b; CT1, ML8, ML13, ML17, HB2, MLD2,
MLD6, MLD11).

- **TestRefusals** -- one test for each of MLD2's steps, each refusal
  spending nothing: no slot, no stamp, no die, no line to the room.
- **TestTheOrder** -- where two refusals hold at once, the earlier speaks;
  a resting body in a haven hears the haven, not the slot (MLD2's
  rejected order).
- **TestAlreadyFighting** -- `attack` on the same target changes nothing
  and says so (ML8); on another it is refused the same way until ML-T16.
- **TestBegins** -- the fight begun: the slot, the intent, the stamp and
  `BEGUN`; the guard read and not assumed.
- **TestWhatIsHeld** -- after `BEGUN`, a line for each thing held outside
  the style: a broken weapon (ML13), a shield beside a knife (MLD6), a
  torch; none when nothing is.
- **TestIsBody** -- `is_body()`: a character and a creature are bodies, an
  item and an exit are not.

The command is run by hand under `heard`, so the attacker's, the target's
and a bystander's lines are each read; `world.melee.delay` and
`world.timed_actions.delay` are patched by `_Beat`, so no beat runs.

Red before green: against `009074a` the module does not import --
`CmdAttack` does not exist -- so it is one import error, not red tests.
"""

from unittest import mock

from evennia.utils.create import create_object
from evennia.prototypes.spawner import spawn

from commands import melee_commands as cmds
from commands.melee_commands import CmdAttack
from world import fatigue, gear, haven, melee, timed_actions, wounds
from tests.test_melee_beat import DIE, _Beat, heard


class _Attack(_Beat):
    """char1 and a rabbit in room1, char2 looking on."""

    def attack(self, text):
        """Run `attack <text>` as char1, and answer what each body heard."""
        cmd = CmdAttack()
        cmd.caller = self.char1
        cmd.args = f" {text}" if text else ""
        with heard(self.char1, self.target, self.char2) as seen, \
                mock.patch(DIE, return_value=5) as self.die:
            cmd.func()
        return seen

    def refused(self, text, line):
        """The attacker hears `line`, and nothing is spent or said."""
        seen = self.attack(text)
        self.assertEqual(seen[self.char1], [line])
        self.assertEqual(seen[self.char2], [])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.die.assert_not_called()
        record = timed_actions.is_busy(self.char1)
        self.assertTrue(record is None or record.key != "attack")

    def carried(self, prototype_key):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = self.char1
        return obj

    def wield(self, obj, hand="right"):
        taken, reason = gear.hold(self.char1, obj, hand)
        self.assertTrue(taken, reason)                          # premise
        return obj

    def item(self, key, location):
        obj = create_object("typeclasses.objects.Object", key=key, location=location)
        self.addCleanup(lambda: obj.pk and obj.delete())
        return obj


class TestRefusals(_Attack):
    def test_a_collapsed_body(self):
        self.char1.db.collapsed = True
        self.refused("rabbit", fatigue.CANNOT_HANDLE)

    def test_a_body_knocked_out(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": 2_000_000.0}
        self.refused("rabbit", wounds.OUT_COLD)

    def test_nothing_named(self):
        self.refused("", cmds.WHAT)

    def test_nothing_found(self):
        seen = self.attack("wolf")
        self.assertEqual(len(seen[self.char1]), 1)                # Evennia's own line
        self.assertIn("wolf", seen[self.char1][0])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.die.assert_not_called()

    def test_me(self):
        self.refused("me", cmds.ONESELF)

    def test_ones_own_name(self):
        self.refused(self.char1.key, cmds.ONESELF)

    def test_an_item(self):
        stone = self.item("stone", self.room1)
        self.refused("stone", cmds.NOT_A_BODY.format(
            target=stone.get_display_name(self.char1)))

    def test_an_exit(self):
        self.refused(self.exit.key, cmds.NOT_A_BODY.format(
            target=self.exit.get_display_name(self.char1)))

    def test_a_dbref_in_another_room(self):
        # char1 is a Developer, and Evennia searches a #dbref globally
        # (6.1.0 objects.py:585): only the room check stands in the way.
        self.target.location = self.room2
        self.refused(self.target.dbref, cmds.NOT_HERE)

    def test_a_haven(self):
        # Red before green (ML-T14's line): no `fought_at` in the Old Temple.
        self.room1.db.is_haven = True
        self.refused("rabbit", haven.HAVEN_REFUSAL)

    def test_another_player_character(self):
        self.refused(self.char2.key, haven.PVP_REFUSAL.format(
            name=self.char2.name_in_sentence(self.char1)))

    def test_a_busy_slot_has_its_own_line(self):
        # The die is rolled before `start` and thrown away (Rev 16): nothing
        # is written.
        timed_actions.start(self.char1, "rest", 60, lambda *args: None, label="resting")
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], ["You are already resting."])
        self.assertEqual(seen[self.char2], [])
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")


class TestTheOrder(_Attack):
    def test_a_collapse_before_the_text(self):
        self.char1.db.collapsed = True
        self.refused("", fatigue.CANNOT_HANDLE)

    def test_oneself_before_the_guard(self):
        # MLD11: whatever the guard would say.
        self.room1.db.is_haven = True
        self.refused("me", cmds.ONESELF)

    def test_a_body_before_the_guard(self):
        self.room1.db.is_haven = True
        stone = self.item("stone", self.room1)
        self.refused("stone", cmds.NOT_A_BODY.format(
            target=stone.get_display_name(self.char1)))

    def test_the_guard_before_the_slot(self):
        # MLD2's rejected order: a resting body in a haven would hear
        # *You are already resting.*
        self.room1.db.is_haven = True
        timed_actions.start(self.char1, "rest", 60, lambda *args: None, label="resting")
        self.refused("rabbit", haven.HAVEN_REFUSAL)

    def test_the_guard_before_a_fight_already_running(self):
        marker = self.begin()
        self.room1.db.is_haven = True
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [haven.HAVEN_REFUSAL])
        self.assertIs(melee.intent_of(self.char1).marker, marker)


class TestAlreadyFighting(_Attack):
    def test_the_same_target_changes_nothing_and_says_so(self):
        marker = self.begin()
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [cmds.ALREADY.format(
            target=self.target.name_in_sentence(self.char1))])
        self.assertEqual(seen[self.char2], [])
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)
        self.die.assert_not_called()

    def test_another_target_is_refused_and_named_the_first(self):
        self.begin()
        other = self.rabbit()
        other.key = "hare"
        seen = self.attack("hare")
        self.assertEqual(seen[self.char1], [cmds.ALREADY.format(
            target=self.target.name_in_sentence(self.char1))])
        self.assertIs(melee.intent_of(self.char1).target, self.target)
        self.die.assert_not_called()


class TestBegins(_Attack):
    def test_the_fight_begins(self):
        seen = self.attack("rabbit")
        record = timed_actions.is_busy(self.char1)
        self.assertEqual((record.key, record.label), ("attack", "attacking"))
        self.assertIs(melee.intent_of(self.char1).target, self.target)
        self.assertIsNotNone(self.char1.db.fought_at)
        self.die.assert_called_once_with(1, 10)
        self.assertEqual(seen[self.char1], ["You go for the rabbit."])

    def test_a_bystander_hears_it(self):
        seen = self.attack("rabbit")
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertIn("goes for the rabbit.", seen[self.char2][0])

    def test_the_guard_is_read_not_assumed(self):
        with mock.patch.object(haven, "PVP_ENABLED", True):
            self.attack(self.char2.key)
        self.assertIs(melee.intent_of(self.char1).target, self.char2)


class TestWhatIsHeld(_Attack):
    def lines_after(self, *held):
        for hand, obj in zip(("right", "left"), held):
            self.wield(obj, hand)
        seen = self.attack("rabbit")
        self.assertIsNotNone(melee.intent_of(self.char1))     # premise: begun
        return seen[self.char1][1:]

    def test_nothing_outside_says_nothing(self):
        self.assertEqual(self.lines_after(self.carried("club")), [])

    def test_a_shield_beside_a_knife(self):
        # MLD6's trap: the stone knife is the first weapon made.
        shield = self.carried("target_shield")
        lines = self.lines_after(self.carried("stone_knife"), shield)
        self.assertEqual(lines, [cmds.NO_PART.format(
            item=shield.get_display_name(self.char1))])

    def test_a_broken_club_alone(self):
        club = self.carried("club")
        club.condition = 0
        self.assertFalse(gear.usable(club))                      # premise
        self.assertEqual(self.lines_after(club), [cmds.BROKEN.format(
            item=club.get_display_name(self.char1))])

    def test_a_torch(self):
        torch = self.item("torch", self.char1)
        self.assertEqual(self.lines_after(torch), [cmds.NO_PART.format(
            item=torch.get_display_name(self.char1))])


class TestIsBody(_Attack):
    def test_a_character(self):
        self.assertIs(self.char2.is_body(), True)

    def test_a_creature(self):
        self.assertIs(self.target.is_body(), True)

    def test_an_item(self):
        self.assertIs(self.obj1.is_body(), False)

    def test_an_exit(self):
        self.assertIs(self.exit.is_body(), False)

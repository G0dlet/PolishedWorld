"""
`attack`: MLD2's order, and what the attacker is told once the fight has
begun (Close Combat Decomposition ML-T14b, ML-T16; CT1, ML8, ML13, ML17,
HB2, MLD2, MLD6, MLD7, MLD11).

- **TestRefusals** -- one test for each of MLD2's steps, each refusal
  spending nothing: no slot, no stamp, no die, no line to the room.
- **TestTheOrder** -- where two refusals hold at once, the earlier speaks;
  a resting body in a haven hears the haven, not the slot (MLD2's
  rejected order).
- **TestAlreadyFighting** -- `attack` on the same target changes nothing
  and says so (ML8).
- **TestTheChange** (ML-T16) -- `attack` on another turns the fight: the
  intent's target and nothing else, so the beat already called falls on
  the new target with no Initiative rolled; `TURNED` to the room, or
  `BEGUN` when the old target is gone; a change the guard or the room
  refuses leaves the old fight as it was.
- **TestBegins** -- the fight begun: the slot, the intent, the stamp and
  `BEGUN`; the guard read and not assumed.
- **TestWhatIsHeld** -- after `BEGUN`, a line for each thing held outside
  the style: a broken weapon (ML13), a torch; none when nothing is, nor
  for a shield beside a knife, its second hand (DRD11).
- **TestALauncherAlone** (PJ-T23) -- a sling or a bow, with nothing held
  that is fought with, strikes Unarmed, and the attacker alone hears
  `UP_CLOSE` in place of `NO_PART` for it: when the fight begins, and when
  `attack` turns a running shot into blows. A shield or a club beside the
  sling strikes, and the sling plays no part; a broken sling keeps `BROKEN`.
- **TestIsBody** -- `is_body()`: a character and a creature are bodies, an
  item and an exit are not.

The command is run by hand under `heard`, so the attacker's, the target's
and a bystander's lines are each read; `world.melee.delay` and
`world.timed_actions.delay` are patched by `_Beat`, so no beat runs.

Red before green: against `009074a` the module does not import --
`CmdAttack` does not exist -- so it is one import error, not red tests.
Against `d4e14fe` (ML-T16) `test_a_shared_word_finds_the_other` is red: the
caller is among the candidates and `youth` is a multimatch. Against
`13c1966` (DR-T7) a shield beside a knife plays no part. Against `ba853f2`
(PJ-T23), with `UP_CLOSE` alone added, six of `TestALauncherAlone`'s
twelve are red: a sling or a bow alone hears `NO_PART`, and a shot turned
into blows hears nothing of the hand.
"""

from unittest import mock

from evennia.utils.create import create_object
from evennia.prototypes.spawner import spawn

from commands import melee_commands as cmds
from commands.melee_commands import CmdAttack
from world import fatigue, gear, haven, melee, names, timed_actions, wounds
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

    def test_a_shared_word_finds_the_other(self):
        # ML-T16 (MLD11): the caller is not among the candidates, so a word
        # both share is char2's, and PV1 answers, not ONESELF. One's own key
        # is not read here: a Builder's search falls back to the key
        # (rpsystem.py:1346), and `Char` begins `Char2`.
        self.char1.sdesc.add("a lean, grey-eyed youth")
        self.char2.sdesc.add("a lean, grey-eyed youth")
        self.refused("youth", haven.PVP_REFUSAL.format(
            name=self.char2.name_in_sentence(self.char1)))

    def test_an_item(self):
        stone = self.item("stone", self.room1)
        self.refused("stone", cmds.NOT_A_BODY.format(
            target=stone.get_display_name(self.char1)))

    def test_here(self):
        # ML-T16: against `d4e14fe` a TypeError -- Evennia hands the room on
        # as the search's text, which rpsystem cannot read.
        self.refused("here", cmds.NOT_A_BODY.format(
            target=self.room1.get_display_name(self.char1)))

    def test_an_exit(self):
        self.refused(self.exit.key, cmds.NOT_A_BODY.format(
            target=self.exit.get_display_name(self.char1)))

    def test_a_dbref_in_another_room(self):
        # char1 is a Developer, and Evennia searches a #dbref globally
        # (6.1.0 objects.py:585): only the room check stands in the way.
        self.target.location = self.room2
        self.refused(self.target.dbref, names.NOT_HERE)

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


class TestTheChange(_Attack):
    """A change of target between two beats (ML8, MLD7; ML-T16)."""

    def hare(self):
        other = self.rabbit()
        other.key = "hare"
        return other

    def unchanged(self, marker):
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, self.target)
        self.assertIs(intent.marker, marker)

    def test_another_target_turns_the_fight(self):
        marker = self.begin()
        other = self.hare()
        with mock.patch("world.timed_actions.delay") as slot:
            seen = self.attack("hare")
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.target, other)
        self.assertIs(intent.marker, marker)
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)
        # No new Initiative and no new call for char1; the one die and the
        # one call are the hare's, which flees the attack begun on it (DR-T13).
        self.die.assert_called_once_with(1, 10)
        self.assertEqual([c.args[2] for c in slot.call_args_list], [other])
        self.delay.assert_not_called()
        self.assertEqual(seen[self.char1], ["You leave the rabbit and go for the hare."])
        self.assertEqual(len(seen[self.target]), 1)
        self.assertIn("leaves you and goes for the hare.", seen[self.target][0])
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertIn("leaves the rabbit and goes for the hare.", seen[self.char2][0])

    def test_the_beat_already_called_strikes_the_new_target(self):
        with mock.patch("world.timed_actions.delay") as slot:
            marker = self.begin()
            other = self.hare()
            self.attack("hare")
        # begin's call for char1, and no other for it; the rest are the
        # rabbit's flight and the hare's (DR-T13).
        self.assertEqual([c.args[2] for c in slot.call_args_list],
                         [self.char1, self.target, other])
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, other)

    def test_a_change_the_guard_refuses_leaves_the_old_fight(self):
        marker = self.begin()
        seen = self.attack(self.char2.key)
        self.assertEqual(seen[self.char1], [haven.PVP_REFUSAL.format(
            name=self.char2.name_in_sentence(self.char1))])
        self.assertEqual(seen[self.char2], [])
        self.unchanged(marker)

    def test_a_change_to_another_room_leaves_the_old_fight(self):
        marker = self.begin()
        other = self.hare()
        other.location = self.room2
        seen = self.attack(other.dbref)
        self.assertEqual(seen[self.char1], [names.NOT_HERE])
        self.assertEqual(seen[self.char2], [])
        self.unchanged(marker)

    def test_an_old_target_gone_reads_begun(self):
        self.begin()
        self.target.location = self.room2
        other = self.hare()
        seen = self.attack("hare")
        self.assertEqual(seen[self.char1], ["You go for the hare."])
        self.assertIs(melee.intent_of(self.char1).target, other)

    def test_turn_to_without_a_fight_writes_nothing(self):
        other = self.hare()
        with heard(self.char1, self.char2) as seen:
            self.assertFalse(melee.turn_to(self.char1, other))
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertEqual(seen, {self.char1: [], self.char2: []})


class TestBegins(_Attack):
    def test_the_fight_begins(self):
        seen = self.attack("rabbit")
        record = timed_actions.is_busy(self.char1)
        self.assertEqual((record.key, record.label), ("attack", "attacking"))
        self.assertIs(melee.intent_of(self.char1).target, self.target)
        self.assertIsNotNone(self.char1.db.fought_at)
        # char1's Initiative, then the rabbit's for its flight (DR-T13).
        self.assertEqual(self.die.call_args_list, [mock.call(1, 10)] * 2)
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

    def test_a_shield_beside_a_knife_says_nothing(self):
        # DRD11: the shield is the knife's second hand, so MLD6's trap is gone.
        self.assertEqual(self.lines_after(
            self.carried("stone_knife"), self.carried("target_shield")), [])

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


class TestALauncherAlone(_Attack):
    """
    PJ-T23 (PJ10 (4), PJD13 (5)): a launcher, and nothing that is fought
    with, strikes Unarmed; the attacker alone is told that the hand strikes,
    in place of `NO_PART` for the launcher, when `attack` begins a fight and
    when it turns a shot into blows (STOPP 0, val 1 and 2).
    """

    def held(self, *held):
        for hand, obj in zip(("right", "left"), held):
            if obj is not None:
                self.wield(obj, hand)

    def lines_after(self, *held):
        self.held(*held)
        seen = self.attack("rabbit")
        self.assertIsNotNone(melee.intent_of(self.char1))     # premise: begun
        return seen

    def up_close(self, item):
        return cmds.UP_CLOSE.format(item=item.get_display_name(self.char1))

    def no_part(self, item):
        return cmds.NO_PART.format(item=item.get_display_name(self.char1))

    def test_a_sling_alone(self):
        sling = self.carried("sling")
        seen = self.lines_after(sling)
        self.assertEqual(seen[self.char1][1:], [self.up_close(sling)])

    def test_the_room_and_the_target_hear_nothing_of_it(self):
        seen = self.lines_after(self.carried("sling"))
        self.assertEqual(len(seen[self.char2]), 1)              # BEGUN alone
        self.assertNotIn("hand that strikes", " ".join(
            str(line) for line in seen[self.char2] + seen[self.target]))

    def test_a_bow(self):
        bow = self.carried("bow")
        seen = self.lines_after(bow)
        self.assertEqual(seen[self.char1][1:], [self.up_close(bow)])

    def test_a_sling_and_a_shield(self):
        # PJD11: the shield strikes, so the hand is not what strikes.
        sling, shield = self.carried("sling"), self.carried("target_shield")
        seen = self.lines_after(sling, shield)
        self.assertIs(melee.fighting_with(self.char1).main, shield)   # premise
        self.assertEqual(seen[self.char1][1:], [self.no_part(sling)])

    def test_a_sling_and_a_club(self):
        sling, club = self.carried("sling"), self.carried("club")
        seen = self.lines_after(sling, club)
        self.assertEqual(seen[self.char1][1:], [self.no_part(sling)])

    def test_a_sling_and_a_torch(self):
        sling, torch = self.carried("sling"), self.item("torch", self.char1)
        seen = self.lines_after(sling, torch)
        self.assertEqual(seen[self.char1][1:],
                         [self.up_close(sling), self.no_part(torch)])

    def test_a_broken_sling_keeps_its_own_line(self):
        sling = self.carried("sling")
        sling.condition = 0
        seen = self.lines_after(sling)
        self.assertEqual(seen[self.char1][1:], [cmds.BROKEN.format(
            item=sling.get_display_name(self.char1))])

    def test_once_in_a_fight_and_again_in_the_next(self):
        sling = self.carried("sling")
        seen = self.lines_after(sling)
        self.assertEqual(seen[self.char1].count(self.up_close(sling)), 1)
        again = self.attack("rabbit")                        # the same fight
        self.assertNotIn(self.up_close(sling), again[self.char1])
        timed_actions.interrupt(self.char1)
        self.assertIsNone(melee.intent_of(self.char1))          # premise: ended
        nxt = self.attack("rabbit")
        self.assertIsNotNone(melee.intent_of(self.char1))       # premise: begun
        self.assertEqual(nxt[self.char1][1:], [self.up_close(sling)])

    def shooting(self, *held):
        self.held(*held)
        self.carried("sling_bullet")
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.target, how=melee.HOW_SHOT)
        self.assertEqual(melee.intent_of(self.char1).how, melee.HOW_SHOT)  # premise

    def test_a_shot_turned_to_blows(self):
        # STOPP 0, val 2: the slinger who shoots and then types `attack`.
        sling = self.carried("sling")
        self.shooting(sling)
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [
            cmds.NOW_STRIKING.format(target=self.target.name_in_sentence(self.char1)),
            self.up_close(sling)])
        self.assertEqual(seen[self.char2], [])

    def test_a_shot_turned_to_blows_on_another(self):
        sling = self.carried("sling")
        self.shooting(sling)
        other = self.rabbit()
        other.key = "hare"
        with mock.patch("world.timed_actions.delay"):
            seen = self.attack("hare")
        self.assertIs(melee.intent_of(self.char1).target, other)
        self.assertEqual(seen[self.char1], [
            "You leave the rabbit and go for the hare.", self.up_close(sling)])

    def test_a_shot_turned_to_blows_with_a_shield_says_nothing_of_it(self):
        sling, shield = self.carried("sling"), self.carried("target_shield")
        self.shooting(sling, shield)
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [
            cmds.NOW_STRIKING.format(target=self.target.name_in_sentence(self.char1))])

    def test_blows_already_say_nothing_more(self):
        sling = self.carried("sling")
        self.lines_after(sling)
        seen = self.attack("rabbit")
        self.assertEqual(seen[self.char1], [cmds.ALREADY.format(
            target=self.target.name_in_sentence(self.char1))])


class TestIsBody(_Attack):
    def test_a_character(self):
        self.assertIs(self.char2.is_body(), True)

    def test_a_creature(self):
        self.assertIs(self.target.is_body(), True)

    def test_an_item(self):
        self.assertIs(self.obj1.is_body(), False)

    def test_an_exit(self):
        self.assertIs(self.exit.is_body(), False)

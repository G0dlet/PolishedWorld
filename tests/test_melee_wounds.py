"""
tests/test_melee_wounds.py

What a wound does to a fight (Close Combat Decomposition §9, ML-T23; ML14,
ML18, OQ-HL3, HB2): a creature's *Stunned* forfeits 1D3 Combat Actions, a
Serious Wound puts its bearer's next blow off 1D3 beats, and a body whose
Major Wound's clock runs may not attack, hunt, work or craft.

- **TestStunned** -- the creature's door patched to answer a row: *Stunned*
  takes the wound's die from the pool; *Dazed* takes no Combat Action
  (DR-T23 puts its next attack off); a blow that kills writes nothing;
  the attacker's pool stands.
- **TestTheWoundsBeats** -- the character's own door: a Serious Wound's
  beats on the hold; the pool untouched; a Major Wound none; a Serious
  Wound from a blow on oneself; `_shaken` itself for a body moved, a body
  with no pool, and two wounds.
- **TestOutOfTheFight** -- `wounds.out_of_the_fight`: the clock, not the
  state; the clock stopped and the maimed location's own rule (ML15, GR22).
- **TestTheRefusals** and the classes beside it -- each of the four
  commands refused with `wounds.BLEEDING_TOO_FAST`, nothing spent; `treat
  me` begun and the walk taken; a senseless body told it lies senseless;
  `hunt` refused for a collapsed body, the recovery left running (HB2).
- **TestTheBeat** -- a clock ends a fight at the next beat; a blow on
  oneself that starts one ends the fumbler's own fight.

The wound's die is its own, `world.melee._wound_die`, given here as a list;
a list too short fails the test. A clock is a deadline in `db.wound_clocks`
after the patched `wounds._now` (1 000 000).

Red before green: against `12d8826`'s code the module does not import --
`wounds.BLEEDING_TOO_FAST` is missing. The task's own red is `work` with a
running clock.

    evennia test --settings settings.py tests.test_melee_wounds
"""

from unittest import mock

from django.test import override_settings
from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaCommandTestMixin

from commands.crafting_commands import CmdCraftGated
from commands.hunting_commands import CmdHunt
from commands.melee_commands import CmdAttack
from commands.work_commands import CmdWork
from world import creature_wounds, fatigue, gear, melee, timed_actions, wounds
from tests.test_craft_command import TWINE, CraftTestBase
from tests.test_hunt_resolution import CREATURE, QUARRY, _HuntFixture
from tests.test_melee_beat import DIE, EXCHANGE, _Beat, heard
from tests.test_melee_exchange import D100, DICE, RIGHT_ARM, START, _Exchange
from tests.test_melee_fumbles import _SelfBlows
from tests.test_treat_command import _Treat
from tests.test_work_command import WorkTestBase

WOUND_DIE = "world.melee._wound_die"
LATER = 2_000_000.0     # a deadline after the patched wounds._now


def _answer(dies=False, effects=()):
    """A creature's door's answer, all seven keys (CE9)."""
    return {"dies": dies, "hit_points": 1, "test": None, "state": None,
            "row": 9 if effects else None, "effects": effects, "row_test": None}


def _serious(location="right_arm"):
    """A character's wound at a Serious Wound, as `_wound` gives it."""
    return {"location": location, "level": wounds.SERIOUS, "test": None,
            "state": None, "unconscious": False, "minutes": None, "clock": False,
            "dies": False, "glancing": False}


def _bleed(char, location="left_arm"):
    """A running Major Wound's clock on `location`."""
    char.db.wound_clocks = {location: LATER}


class TestStunned(_Exchange):

    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")
        self.target = self.rabbit()
        self.size = melee.pool_size(self.target)

    def struck(self, answer, die=()):
        """A hit on the rabbit, its door answering `answer`."""
        with mock.patch.object(self.target, "apply_health_damage", return_value=answer), \
                mock.patch(WOUND_DIE, side_effect=list(die)) as self.die:
            return self.strike(self.target, d100=(30, 50), dice=(3,))

    def test_stunned_forfeits_the_wounds_die(self):
        record = self.struck(_answer(effects=(creature_wounds.STUNNED,)), die=(2,))
        self.assertTrue(record.hit)                                      # premise
        self.die.assert_called_once_with(3)
        # One spent on the Evade, two forfeited.
        self.assertEqual(melee.actions_left(self.target), self.size - 3)

    def test_dazed_takes_no_combat_action(self):
        # DR-T23: *Dazed* rolls the wound's die for the beats it puts the
        # next attack off; the pool loses only the Evade's one.
        self.struck(_answer(effects=(creature_wounds.DAZED,)), die=(2,))
        self.die.assert_called_once_with(3)
        self.assertEqual(melee.actions_left(self.target), self.size - 1)

    def test_a_blow_that_kills_writes_nothing(self):
        self.struck(_answer(dies=True, effects=(creature_wounds.STUNNED,)))
        self.die.assert_not_called()

    def test_the_attackers_pool_stands(self):
        # MLM103: Stunned on the attacker.
        own = melee.pool_size(self.char1)
        self.struck(_answer(effects=(creature_wounds.STUNNED,)), die=(2,))
        self.assertEqual(melee.actions_left(self.char1), own - 1)
        self.assertEqual(melee.actions_left(self.target), self.size - 3)


class TestTheWoundsBeats(_SelfBlows):

    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")
        self.arm = wounds.maxima_of(self.char2)["right_arm"]

    def hold_of(self, body):
        return getattr(body.ndb, "melee_hold_until", None)

    def wounded(self, d100, damage, die=()):
        """A hit on char2's right arm through her own door."""
        with mock.patch(WOUND_DIE, side_effect=list(die)) as self.die:
            return self.strike(d100=d100, dice=(damage,), where=RIGHT_ARM)

    def test_a_serious_wound_puts_the_next_blow_off(self):
        # MLM108: a fixed 1 for the 1D3.
        self.drain(self.char2)
        record = self.wounded((30, 10), self.arm, die=(3,))
        (wound,) = record.outcome["wounds"]
        self.assertEqual(wound["level"], wounds.SERIOUS)                 # premise
        self.die.assert_called_once_with(3)
        self.assertEqual(self.hold_of(self.char2), START + 3 * melee.beat_seconds(self.char2))

    def test_the_pool_and_the_defence_are_untouched(self):
        # MLM104: the 1D3 from the pool for a character.
        size = melee.pool_size(self.char2)
        record = self.wounded((30, 60, 10), self.arm, die=(3,))
        self.assertEqual((record.defence, record.hit), (melee.EVADE, True))  # premise
        self.assertEqual(melee.actions_left(self.char2), size - 1)
        # The wound's three beats, later than the Evade's one.
        self.assertEqual(self.hold_of(self.char2), START + 3 * melee.beat_seconds(self.char2))

    def test_a_major_wound_gives_no_hold(self):
        self.char2.db.hero_glancing_off = True
        self.drain(self.char2)
        record = self.wounded((30, 10), 2 * self.arm)
        (wound,) = record.outcome["wounds"]
        self.assertEqual((wound["level"], wound["clock"]), (wounds.MAJOR, True))  # premise
        self.die.assert_not_called()
        self.assertIsNone(self.hold_of(self.char2))

    def test_a_serious_wound_on_oneself_puts_the_fumbler_off(self):
        self.hurt("right_arm", 3)
        self.drain(self.char2)
        with mock.patch(WOUND_DIE, side_effect=[2]):
            record = self.strike(d100=(99,), fumble=(17, RIGHT_ARM), dice=(1,))
        (wound,) = record.attacker_blows[0].outcome["wounds"]
        self.assertEqual(wound["level"], wounds.SERIOUS)                 # premise
        self.assertEqual(self.hold_of(self.char1), START + 2 * melee.beat_seconds(self.char1))
        self.assertIsNone(self.hold_of(self.char2))

    def test_a_body_gone_from_the_room_is_not_put_off(self):
        with mock.patch(WOUND_DIE, side_effect=[3]) as die:
            melee._shaken(self.char2, self.room2, {"dies": False, "wounds": [_serious()]})
        die.assert_not_called()
        self.assertIsNone(self.hold_of(self.char2))

    def test_a_body_with_no_pool_has_no_hold(self):
        with mock.patch.object(self.char2, "combat_actions_max", return_value=0), \
                mock.patch(WOUND_DIE, side_effect=[3]):
            melee._shaken(self.char2, self.room1, {"dies": False, "wounds": [_serious()]})
        self.assertIsNone(self.hold_of(self.char2))

    def test_two_wounds_two_dice_the_later_time(self):
        answer = {"dies": False, "wounds": [_serious(), _serious("left_arm")]}
        with mock.patch(WOUND_DIE, side_effect=[3, 1]) as die:
            melee._shaken(self.char2, self.room1, answer)
        self.assertEqual(die.call_count, 2)
        self.assertEqual(self.hold_of(self.char2), START + 3 * melee.beat_seconds(self.char2))


class TestOutOfTheFight(_Exchange):

    def test_a_clock_puts_the_body_out(self):
        _bleed(self.char1)
        self.assertTrue(wounds.out_of_the_fight(self.char1))

    def test_a_maimed_location_with_no_clock_does_not(self):
        # MLM105: the ban read from the state and not the clock.
        self.char1.db.wound_states = {"head": wounds.MAIMED}
        self.assertFalse(wounds.out_of_the_fight(self.char1))

    def test_a_vital_clock_stopped_leaves_ml15s_penalty(self):
        self.char1.db.wound_states = {"head": wounds.MAIMED}
        _bleed(self.char1, "head")
        self.assertTrue(wounds.out_of_the_fight(self.char1))
        wounds.stop_clock(self.char1, "head")
        self.assertFalse(wounds.out_of_the_fight(self.char1))
        self.assertEqual(self.char1.physical_modifier(), wounds.VITAL_MAIMED_PENALTY)

    def test_an_arms_clock_stopped_leaves_its_hand_empty(self):
        club = self.hold(self.char1, "club")
        self.char1.db.wound_states = {"right_arm": wounds.MAIMED}
        _bleed(self.char1, "right_arm")
        wounds.stop_clock(self.char1, "right_arm")
        self.assertFalse(wounds.out_of_the_fight(self.char1))
        self.assertIsNone(melee.fighting_with(self.char1).main)
        self.assertEqual(club.location, self.char1)


class TestTheRefusals(_Beat, EvenniaCommandTestMixin):
    """`attack`, the walk and a senseless body."""

    def test_attack_is_refused(self):
        _bleed(self.char1)
        with mock.patch(DIE) as die:
            self.call(CmdAttack(), "rabbit", wounds.BLEEDING_TOO_FAST, caller=self.char1)
        die.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertIsNone(melee.intent_of(self.char1))

    def test_the_walk_is_taken(self):
        # MLM107: the walk banned.
        _bleed(self.char1)
        self.assertTrue(self.char1.move_to(self.room2, move_type="traverse"))
        self.assertEqual(self.char1.location, self.room2)

    def test_a_senseless_body_is_told_it_lies_senseless(self):
        _bleed(self.char1, "head")
        self.char1.db.wound_unconscious = {"location": "head", "until": LATER}
        self.call(CmdAttack(), "rabbit", wounds.OUT_COLD, caller=self.char1)


class TestHuntRefused(_HuntFixture, EvenniaCommandTest):

    def setUp(self):
        super().setUp()
        self.quarry = create_object(CREATURE, key=QUARRY, location=self.room1)
        self.quarry.db.flee_skill = 30
        slot = mock.patch("world.timed_actions.delay")
        slot.start()
        self.addCleanup(slot.stop)

    def test_hunt_is_refused(self):
        _bleed(self.char1)
        with mock.patch("commands.hunting_commands.opposed_check") as roll:
            self.call(CmdHunt(), QUARRY, wounds.BLEEDING_TOO_FAST, caller=self.char1)
        roll.assert_not_called()
        self.assertTrue(self.char1.cooldowns.ready("hunt"))
        self.assertIsNone(self.quarry.ndb.hunted_by)

    def test_a_collapsed_body_is_refused_and_its_recovery_runs_on(self):
        self.char1.collapse()
        recovery = timed_actions.is_busy(self.char1)
        self.assertEqual(recovery.key, fatigue.COLLAPSE_KEY)                # premise
        with mock.patch("commands.hunting_commands.opposed_check") as roll:
            self.call(CmdHunt(), QUARRY, fatigue.CANNOT_MOVE, caller=self.char1)
        roll.assert_not_called()
        self.assertIs(timed_actions.is_busy(self.char1), recovery)


class TestWorkRefused(WorkTestBase):

    def setUp(self):
        super().setUp()
        override = override_settings(TREASURY_DBREF=self.treasury.dbref)
        override.enable()
        self.addCleanup(override.disable)

    def test_work_is_refused(self):
        _bleed(self.char1)
        with mock.patch("world.timed_actions.delay") as scheduled:
            self.call(CmdWork(), "sweep", wounds.BLEEDING_TOO_FAST, caller=self.char1)
        scheduled.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))


class TestCraftRefused(CraftTestBase):

    def test_craft_is_refused(self):
        _bleed(self.char1)
        with mock.patch("world.timed_actions.delay") as scheduled:
            self.call(CmdCraftGated(), TWINE, wounds.BLEEDING_TOO_FAST, caller=self.char1)
        scheduled.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        for obj in self.fibres:
            self.assertEqual(obj.location, self.char1)


class TestTreatIsAllowed(_Treat):

    def test_treat_me_begins(self):
        # MLM106: treat banned.
        self.hurt(char=self.char1, left_leg=2)
        _bleed(self.char1)
        self.give("bandage")
        out, _ = self.begin("me")
        self.assertIn("You begin to bind your hurt left leg, with a bandage.", out)
        self.assertIsNotNone(timed_actions.is_busy(self.char1))


class TestTheBeat(_Beat):

    def test_a_clock_ends_the_fight_at_the_next_beat(self):
        marker = self.begin()
        _bleed(self.char1)
        with heard(self.char1, self.char2) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.delay.assert_not_called()
        self.assertEqual(seen[self.char1], [wounds.BLEEDING_TOO_FAST])
        self.assertTrue(seen[self.char2][0].endswith(" stops fighting."), seen[self.char2])

    def test_a_blow_on_oneself_that_starts_a_clock_ends_the_fumblers_fight(self):
        self.char1.db.hero_glancing_off = True
        arm = wounds.maxima_of(self.char1)["right_arm"]
        self.char1.db.body_damage = {"right_arm": 2 * arm - 1}
        self.drain(self.target)
        marker = self.begin()
        with mock.patch(D100, side_effect=[99]), mock.patch(DICE, side_effect=[1]), \
                mock.patch("world.melee._fumble_die", side_effect=[17, RIGHT_ARM]), \
                mock.patch(DIE, return_value=1):
            melee._beat(self.char1, marker)
        self.assertEqual(list(wounds.clocks_of(self.char1)), ["right_arm"])  # premise
        self.assertFalse(self.char1.is_helpless())                            # premise
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)
        with heard(self.char1) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(seen[self.char1], [wounds.BLEEDING_TOO_FAST])

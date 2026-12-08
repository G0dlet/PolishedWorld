"""
The Combat Action pool (Close Combat Decomposition ML-T11; CT4, ML8 (3),
ML11, MLD7). A body's Combat Actions are `ndb.melee_pool`, a count and a
stamp, refilled one a beat at the read; a full pool has no record. The
size is the body's own and one more for a style's second hand.
- **TestTheRefill** -- no record is a full pool; a part of a beat gives
  nothing and writes nothing; one beat gives one; many stop at the ceiling
  and take the record away; the part of a beat is kept across two reads.
- **TestARoundIsWhole** -- three beats of 5/3 seconds are three, not two.
- **TestSpend** -- from a full pool the stamp is now; at 0 it is refused.
- **TestForfeit** -- *Lose Balance* and *Stunned*: never below 0.
- **TestTheSecondHand** -- a club and a shield give one more, a stone knife
  and a shield one more (DRD11), a stone knife alone none, a shield alone
  none; the size follows the hands (ML6).
- **TestNoPool** -- a creature without the field, and a body of no pool
  holding a shield, have none.
Only `world.melee._now` is patched; the rabbit is spawned from its
prototype (4 Combat Actions, a beat of 1.25 s), char1 is fresh (2;
DEX and INT 13 give it 3, as in tests/test_melee_body.py).
Red before green: against `574c522` the module cannot be imported;
a pool spent and read one beat later is the first test written. Against
`13c1966` (DR-T7) a stone knife and a shield give none. The test there
before it held `knife`, the metal tool, which has no weapon row: it held
a shield alone, whatever its name said.

    evennia test --settings settings.py tests.test_melee_pool
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from typeclasses.creatures import Creature
from world import gear
from world.melee import (
    ROUND_SECONDS, actions_left, beat_seconds, forfeit, pool_size, spend)

CHARACTER = "typeclasses.characters.Character"
START = 1000.0


class _Pool(EvenniaCommandTest):
    """A clock the test moves, and a rabbit and char1 to read."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.now = START
        clock = mock.patch("world.melee._now", side_effect=lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)

    def after(self, seconds):
        self.now += seconds

    def spawned(self, prototype_key, location=None):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = location
        return obj

    def rabbit(self):
        rabbit = self.spawned("rabbit", self.room1)
        self.assertEqual(pool_size(rabbit), 4)          # premise
        return rabbit

    def hold(self, prototype_key, hand):
        obj = self.spawned(prototype_key, self.char1)
        taken, reason = gear.hold(self.char1, obj, hand)
        self.assertIsNone(reason, reason)                # premise
        return obj


class TestTheRefill(_Pool):
    def test_no_record_is_a_full_pool(self):
        rabbit = self.rabbit()
        self.after(60)
        self.assertEqual((actions_left(rabbit), rabbit.ndb.melee_pool), (4, None))

    def test_a_spent_action_is_gone_at_once(self):
        rabbit = self.rabbit()
        spend(rabbit)
        self.assertEqual(actions_left(rabbit), 3)

    def test_a_part_of_a_beat_gives_nothing_and_writes_nothing(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 4)
        self.after(1.0)
        self.assertEqual((actions_left(rabbit), rabbit.ndb.melee_pool), (0, (0, START)))

    def test_one_beat_gives_one(self):
        rabbit = self.rabbit()
        spend(rabbit)
        spend(rabbit)
        self.after(1.25)
        self.assertEqual((actions_left(rabbit), rabbit.ndb.melee_pool),
                         (3, (3, START + 1.25)))

    def test_many_beats_stop_at_the_ceiling(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 4)
        self.after(60)
        self.assertEqual((actions_left(rabbit), rabbit.ndb.melee_pool), (4, None))

    def test_the_part_of_a_beat_is_kept(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 4)
        self.after(1.875)                               # a beat and a half
        first = actions_left(rabbit)
        self.after(1.25)                                # two and a half
        self.assertEqual((first, actions_left(rabbit)), (1, 2))


class TestARoundIsWhole(_Pool):
    def test_three_beats_of_a_third_are_three(self):
        self.char1.stats.dex.base = 13
        self.char1.stats.int.base = 13
        self.assertEqual(pool_size(self.char1), 3)      # premise
        forfeit(self.char1, 3)
        self.after(ROUND_SECONDS)
        self.assertEqual(actions_left(self.char1), 3)


class TestSpend(_Pool):
    def test_a_spend_from_a_full_pool_stamps_now(self):
        rabbit = self.rabbit()
        self.after(10)
        self.assertEqual((spend(rabbit), rabbit.ndb.melee_pool),
                         (True, (3, START + 10)))

    def test_a_spend_at_zero_is_refused(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 4)
        self.assertEqual((spend(rabbit), rabbit.ndb.melee_pool), (False, (0, START)))


class TestForfeit(_Pool):
    def test_two_of_four_leave_two(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 2)
        self.assertEqual(actions_left(rabbit), 2)

    def test_a_forfeit_stops_at_zero(self):
        rabbit = self.rabbit()
        forfeit(rabbit, 3)
        forfeit(rabbit, 3)
        self.assertEqual((actions_left(rabbit), rabbit.ndb.melee_pool), (0, (0, START)))


class TestTheSecondHand(_Pool):
    def test_a_club_and_a_shield_give_one_more(self):
        self.hold("club", "right")
        self.hold("target_shield", "left")
        self.assertEqual((pool_size(self.char1), beat_seconds(self.char1)),
                         (3, ROUND_SECONDS / 3))

    def test_a_stone_knife_and_a_shield_give_one_more(self):
        self.hold("stone_knife", "right")
        self.hold("target_shield", "left")
        self.assertEqual((pool_size(self.char1), beat_seconds(self.char1)),
                         (3, ROUND_SECONDS / 3))

    def test_a_stone_knife_alone_gives_none(self):
        self.hold("stone_knife", "right")
        self.assertEqual(pool_size(self.char1), 2)

    def test_a_shield_alone_gives_none(self):
        self.hold("target_shield", "left")
        self.assertEqual(pool_size(self.char1), 2)

    def test_the_size_follows_the_hands(self):
        self.hold("club", "right")
        before = pool_size(self.char1)
        shield = self.hold("target_shield", "left")
        taken_up = pool_size(self.char1)
        gear.release(self.char1, shield)
        self.assertEqual((before, taken_up, pool_size(self.char1)), (2, 3, 2))


class TestNoPool(_Pool):
    def test_a_creature_without_the_field_has_none(self):
        beast = create_object(Creature, key="testbeast", location=self.room1)
        self.addCleanup(lambda: beast.pk and beast.delete())
        self.assertEqual(
            (pool_size(beast), actions_left(beast), beat_seconds(beast), spend(beast),
             beast.ndb.melee_pool),
            (0, 0, None, False, None))

    def test_a_shield_on_a_body_of_no_pool_gives_none(self):
        self.hold("club", "right")
        self.hold("target_shield", "left")
        with mock.patch.object(self.char1, "combat_actions_max", return_value=0):
            self.assertEqual((pool_size(self.char1), beat_seconds(self.char1)),
                             (0, None))

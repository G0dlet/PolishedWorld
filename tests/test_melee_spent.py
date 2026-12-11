"""
A bullet spent, a launcher worn (Projectiles Decomposition PJ-T10; PJ9,
PJ10 (1), PJ4 (4); ML6, ML13).

Every shot loosed takes its projectile, where the projectile's row says it
is spent, and wears the launcher one use, hit or miss. Both are written
inside `world.melee.exchange`, among its writes and before the door (ML6).
The projectile is read again by the exchange itself (`shooting_with`), so a
shot with none is no shot: None, no Combat Action and nothing written
(PJ-T10's STOPP 0, val 1). A blow wears its weapon as ML13 has it.

- **TestEveryShot** -- a hit, a miss, an Evade won and a fumble each spend
  one bullet and one use; a hit is not worn twice; a parried shot is one
  use of the sling and one of the shield; ten shots, ten bullets.
- **TestTheLastBullet** -- the last bullet is spent, and the next shot is
  none; a bullet dropped after it was read is not the one taken.
- **TestTheRow** -- a row that is not spent, planted, keeps its bullet and
  still wears the sling.
- **TestTheSling** -- a sling worn to 0 in the shot says so, is held and is
  not usable.
- **TestTheOrder** -- the bullet is gone and the sling worn when the door is
  knocked.
- **TestTheClub** -- a blow's wear is unchanged: a miss wears nothing, a hit
  one use.

Red before green: against `31c4d0b` ten shots leave ten bullets carried.

    evennia test --settings settings.py tests.test_melee_spent
"""

from types import MappingProxyType
from unittest import mock

from tests.test_melee_shot import AIM, _Shot
from world import gear, melee, skillcheck

HIT = 30            # under the sling's AIM, not a critical
MISS = 80           # over AIM, not a fumble
FUMBLE = 99


class _Spent(_Shot):
    """char1 carries ten bullets; char2 has no Combat Action left."""

    BULLETS = 10

    def setUp(self):
        super().setUp()
        self.assertEqual(self.sling.condition, 100)             # premise
        self.assertEqual(len(self.carried()), 10)               # premise
        self.drain(self.char2)

    def next_beat(self):
        """A round later: char1's pool full again, char2's drained again."""
        self.now += melee.ROUND_SECONDS
        self.drain(self.char2)


class TestEveryShot(_Spent):

    def test_a_hit(self):
        record = self.shoot(d100=(HIT,), dice=(4,))
        self.assertTrue(record.hit)                             # premise
        self.assertEqual((len(self.carried()), self.sling.condition), (9, 99))

    def test_a_miss(self):
        record = self.shoot(d100=(MISS,))
        self.assertFalse(record.hit)                            # premise
        self.assertEqual((len(self.carried()), self.sling.condition), (9, 99))

    def test_an_evade_won(self):
        record = self.shoot(self.rabbit(evade=30), d100=(MISS, 20))
        self.assertEqual((record.defence, record.winner),
                         (melee.EVADE, skillcheck.DEFENDER))    # premise
        self.assertEqual((len(self.carried()), self.sling.condition), (9, 99))

    def test_a_fumble(self):
        # PJ-T22: the fumble rolls the Ranged Weapon Fumbles; *Disoriented*
        # (face 2) touches neither the bullets nor the sling.
        record = self.shoot(d100=(FUMBLE,), fumble=(2,))
        self.assertEqual(record.attack["result"], skillcheck.FUMBLE)    # premise
        self.assertEqual((len(self.carried()), self.sling.condition), (9, 99))

    def test_a_parried_shot_is_one_use_of_each(self):
        self.now += melee.ROUND_SECONDS                         # char2 may parry
        shield = self.hold(self.char2, "target_shield", value=AIM)
        record = self.shoot(d100=(HIT, 20), dice=(5,))
        self.assertEqual((record.defence, record.hit), (melee.PARRY, True))  # premise
        self.assertEqual((len(self.carried()), self.sling.condition, shield.condition),
                         (9, 99, 99))

    def test_ten_shots_ten_bullets(self):
        for _ in range(10):
            self.assertIsNotNone(self.shoot(d100=(MISS,)))
            self.next_beat()
        self.assertEqual((len(self.carried()), self.sling.condition), (0, 90))


class TestTheLastBullet(_Spent):

    BULLETS = 1

    def setUp(self):
        _Shot.setUp(self)
        self.drain(self.char2)

    def test_the_last_bullet_is_spent_and_the_next_shot_is_none(self):
        self.assertIsNotNone(self.shoot(d100=(MISS,)))
        self.assertEqual(self.carried(), ())
        self.next_beat()
        self.assertIsNone(self.shoot())
        self.d100.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1))
        self.assertEqual(self.sling.condition, 99)

    def test_a_bullet_dropped_after_the_read_is_none(self):
        (bullet,) = self.carried()
        self.assertIs(melee.shooting_with(self.char1).projectile, bullet)   # premise
        bullet.location = self.room1
        self.assertIsNone(self.shoot())
        self.assertEqual((bool(bullet.pk), bullet.location), (True, self.room1))
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1))
        self.assertIsNone(self.char1.db.fought_at)
        self.assertEqual(self.sling.condition, 100)

    def test_a_bullet_dropped_after_the_read_leaves_the_next_one(self):
        (first,) = self.carried()
        (second,) = self.bullets(self.char1, 1)
        self.assertIs(melee.shooting_with(self.char1).projectile, first)    # premise
        first.location = self.room1
        self.assertIsNotNone(self.shoot(d100=(MISS,)))
        self.assertTrue(first.pk)
        self.assertEqual(first.location, self.room1)
        self.assertFalse(second.pk)


def _bullet_not_spent():
    """`gear.AMMUNITION` with the sling bullet's row planted not spent."""
    rows = dict(gear.AMMUNITION)
    rows["sling_bullet"] = MappingProxyType({"kind": "bullet", "spent": False})
    return MappingProxyType(rows)


class TestTheRow(_Spent):

    def test_a_row_not_spent_keeps_its_bullet_and_wears_the_sling(self):
        self.assertTrue(gear.ammunition(self.carried()[0])["spent"])   # premise
        with mock.patch.object(gear, "AMMUNITION", _bullet_not_spent()):
            self.assertIsNotNone(self.shoot(d100=(MISS,)))
        self.assertEqual((len(self.carried()), self.sling.condition), (10, 99))


class TestTheSling(_Spent):

    def test_worn_to_0_in_the_shot(self):
        self.sling.condition = 1
        record = self.shoot(d100=(MISS,))
        self.assertFalse(record.hit)                            # premise
        self.assertEqual((self.sling.condition, gear.usable(self.sling)), (0, False))
        self.assertIs(gear.held(self.char1)["right"], self.sling)
        with mock.patch.object(self.room1, "msg_contents") as told:
            melee._say(self.char1, self.char2, record, self.room1)
        self.assertIn(melee.GIVES_WAY, [c.args[0] for c in told.call_args_list])
        self.next_beat()
        self.assertIsNone(self.shoot())
        self.assertEqual(len(self.carried()), 9)


class TestTheOrder(_Spent):

    def test_the_bullet_is_gone_and_the_sling_worn_at_the_door(self):
        bullet = self.carried()[0]
        seen = []

        def door(*args, **kwargs):
            seen.append((bool(bullet.pk), self.sling.condition))
            return {"dies": False, "wounds": ()}

        with mock.patch.object(self.char2, "apply_health_damage", side_effect=door):
            self.shoot(d100=(HIT,), dice=(4,))
        self.assertEqual(seen, [(False, 99)])


class TestTheClub(_Shot):

    def setUp(self):
        super().setUp()
        self.sling.delete()
        self.club = self.hold(self.char1, "club")
        self.drain(self.char2)

    def test_a_missed_blow_wears_nothing(self):
        self.strike(d100=(80,))
        self.assertEqual((self.club.condition, len(self.carried())), (100, 1))

    def test_a_blow_that_hits_wears_one_use(self):
        self.strike(d100=(30,), dice=(4,))
        self.assertEqual((self.club.condition, len(self.carried())), (99, 1))

"""
tests/test_melee_reach.py

The free attack needs reach (Projectiles Decomposition PJ-T15; PJ6 (4), SR3,
ML12, PJD7 (1)): a body that walks out under attack is struck free only by
an attacker that reaches it, and the attacker's act decides. A blow needs
the pair close, as the beat's step reads it (`melee._stands_off`); a shot
needs the loaded mark, close or not, and is a shot -- the bullet spent by
the exchange and the mark cleared once it is loosed. A no says nothing and
ends nothing; the hold still refuses; the tactics and `cannot_shoot` are
not asked (PJ-T15's STOPP 0, vals 1 and 2).

- **TestThePlayer** -- the task's red: char1 attacks the rabbit from a step
  away in an open room, and the rabbit walks out unstruck; close, it is
  struck as before.
- **TestTheWolf** -- char2 walks out of an open room from under the wolf: a
  step away, nothing; close, by `set_close` or by its own step, the bite;
  the hold refuses.
- **TestTheSlinger** -- the rabbit walks out from under char1's sling: an
  unloaded slinger has nothing, close or not; a loaded one shoots, in an
  open room and close, through `exchange(..., how=HOW_SHOT)`, and her mark
  is cleared; the bullet spent through the real exchange, and its line
  said; loaded with nothing to loose, nothing spent and the mark kept; a
  blow for act with the mark still on her, nothing from a step away and a
  blow close; the hold refuses and keeps the mark.
- **TestTheFelledLeaver** -- char2 walks out from under char1's loaded sling,
  PvP open, and the free shot fells him: the walk is refused.

The aim's row (PJD7) is PJ-T20's, whose tests have it already: `aim` is not
built (PJ-T15's STOPP 0, val 3).

Red before green: against `ae8b206` the rabbit is struck from a step away,
an unloaded slinger strikes with her hand, a loaded one strikes a blow and
keeps her mark, and the wolf bites from a step away.

    evennia test --settings settings.py tests.test_melee_reach
"""

from unittest import mock

from evennia.utils.create import create_object

from tests.test_melee_beat import DIE, EXCHANGE, _Beat, _record, heard
from tests.test_melee_exchange import CHARACTER, D100, START
from tests.test_melee_leap import WOLF_BEAT, _Leap
from tests.test_melee_leave import PVP, _accounts
from tests.test_melee_load import MISS, _Load
from tests.test_melee_step import _open
from world import distance, melee
from world import creature_wounds as cw


# The walks are quiet, as the flight's is (`creature_turn._flee`), so what
# is heard is the fight's alone and not Evennia's departure line.


def _spy():
    """The exchange replaced by one that answers a miss, whatever the act."""
    return mock.patch(EXCHANGE, side_effect=lambda attacker, defender, how=None: _record())


class TestThePlayer(_Beat):
    """char1 attacks the rabbit in room1; the rabbit walks out to room2."""

    def setUp(self):
        super().setUp()
        self.begin()

    def leave(self):
        with _spy() as self.exchange:
            return self.target.move_to(self.room2, quiet=True, move_type="traverse")

    def test_the_tasks_red_a_step_away_the_rabbit_goes_unstruck(self):
        # The task's red, and PJM82: a blow struck free from a step away.
        _open(self.room1)
        self.assertEqual(distance.between(self.char1, self.target), distance.OPEN)  # premise
        left = melee.actions_left(self.char1)
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()
        self.assertEqual(self.target.location, self.room2)
        self.assertEqual(melee.actions_left(self.char1), left)

    def test_a_step_away_nothing_is_said(self):
        _open(self.room1)
        with heard(self.char1) as seen:
            self.leave()
        self.assertEqual(seen[self.char1], [])

    def test_a_step_away_the_fight_stands(self):
        _open(self.room1)
        self.leave()
        self.assertIsNotNone(melee.intent_of(self.char1))

    def test_close_the_rabbit_is_struck_with_a_blow(self):
        self.assertEqual(distance.between(self.char1, self.target), distance.CLOSE)  # premise
        self.assertTrue(self.leave())
        self.exchange.assert_called_once_with(self.char1, self.target)


class TestTheWolf(_Leap):
    """The wolf fights char2 in an open room1; char2 walks out to room2."""

    def setUp(self):
        super().setUp()
        _open(self.room1, self.room2)
        self.marker = self.fight(leap=False)

    def leave(self):
        with _spy() as self.exchange:
            return self.char2.move_to(self.room2, quiet=True, move_type="traverse")

    def test_a_step_away_the_wolf_has_none(self):
        left = melee.actions_left(self.wolf)
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()
        self.assertEqual(self.char2.location, self.room2)
        self.assertEqual(melee.actions_left(self.wolf), left)

    def test_close_the_wolf_bites(self):
        distance.set_close(self.wolf, self.char2)
        self.assertTrue(self.leave())
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_after_its_own_step_the_wolf_bites(self):
        self.act(self.marker)                                   # the step
        self.assertEqual(distance.between(self.wolf, self.char2), distance.CLOSE)  # premise
        self.now += WOLF_BEAT
        self.leave()
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_close_and_held_the_wolf_does_not_bite(self):
        distance.set_close(self.wolf, self.char2)
        self.wolf.ndb.melee_hold_until = START + 10
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()


class TestTheSlinger(_Load):
    """char1 shoots at the rabbit; the rabbit walks out to room2."""

    def setUp(self):
        super().setUp()
        self.marker = self.begin()

    def load(self):
        self.beat(self.marker)
        self.assertTrue(melee.loaded(self.char1))               # premise
        self.refill()

    def leave(self):
        with _spy() as self.exchange:
            return self.target.move_to(self.room2, quiet=True, move_type="traverse")

    def real_leave(self):
        """The walk through the real exchange, the shot a miss, no defence."""
        self.drain(self.target)
        with mock.patch(D100, side_effect=[MISS]), mock.patch(DIE, return_value=1), \
                heard(self.char1) as seen:
            moved = self.target.move_to(self.room2, quiet=True, move_type="traverse")
        return moved, seen[self.char1]

    def test_unloaded_close_she_has_none(self):
        # PJM83: an unloaded shooter shooting. Against `ae8b206` she struck
        # a blow with whatever her hand held.
        self.assertEqual(distance.between(self.char1, self.target), distance.CLOSE)  # premise
        left = melee.actions_left(self.char1)
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), left)

    def test_unloaded_a_step_away_she_has_none(self):
        _open(self.room1)
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()

    def test_loaded_close_she_shoots(self):
        self.load()
        self.assertTrue(self.leave())
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)

    def test_loaded_a_step_away_she_shoots(self):
        _open(self.room1)
        self.load()
        self.assertEqual(distance.between(self.char1, self.target), distance.OPEN)  # premise
        self.assertTrue(self.leave())
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)

    def test_the_mark_is_cleared_after_the_free_shot(self):
        # PJM85: the mark kept after the free shot.
        self.load()
        self.leave()
        self.assertFalse(melee.loaded(self.char1))

    def test_the_free_shot_spends_its_bullet(self):
        # PJM84: the free shot keeping its bullet. A clay bullet breaks
        # where it strikes, hit or miss (PJ9 (1)).
        self.load()
        self.assertEqual(len(self.carried()), 3)                # premise
        moved, _ = self.real_leave()
        self.assertTrue(moved)
        self.assertEqual(len(self.carried()), 2)
        self.assertFalse(melee.loaded(self.char1))

    def test_the_free_shot_spends_a_combat_action(self):
        self.load()
        left = melee.actions_left(self.char1)
        self.real_leave()
        self.assertEqual(melee.actions_left(self.char1), left - 1)

    def test_the_free_shots_line_is_the_shots(self):
        self.load()
        _, lines = self.real_leave()
        self.assertTrue(any("shoot" in line for line in lines), lines)

    def test_loaded_with_nothing_to_loose_nothing_is_spent(self):
        self.load()
        for bullet in self.carried():
            bullet.delete()
        left = melee.actions_left(self.char1)
        moved, lines = self.real_leave()
        self.assertTrue(moved)
        self.assertEqual(lines, [])
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertTrue(melee.loaded(self.char1))

    def test_a_blow_for_act_with_the_mark_a_step_away_has_none(self):
        # The act decides, not the mark (PJ-T15's STOPP 0, val 1).
        _open(self.room1)
        self.load()
        self.assertTrue(melee.change_act(self.char1, cw.HOW_BLOW))   # premise
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))

    def test_a_blow_for_act_with_the_mark_close_is_a_blow(self):
        self.load()
        melee.change_act(self.char1, cw.HOW_BLOW)
        self.leave()
        self.exchange.assert_called_once_with(self.char1, self.target)
        self.assertTrue(melee.loaded(self.char1))

    def test_loaded_and_held_she_does_not_shoot(self):
        self.load()
        self.char1.ndb.melee_hold_until = self.now + 10
        self.assertTrue(self.leave())
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))


class TestTheFelledLeaver(_Load):
    """char2 walks out from under char1's loaded sling, PvP open."""

    def setUp(self):
        super().setUp()
        pvp = mock.patch(PVP, True)
        pvp.start()
        self.addCleanup(pvp.stop)
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)
        _open(self.room1)
        self.marker = self.begin(target=self.char2)
        self.beat(self.marker)
        self.assertTrue(melee.loaded(self.char1))               # premise
        self.refill()

    def test_felled_by_the_free_shot_he_does_not_go(self):
        def felled(attacker, defender, how=None):
            melee.fall(self.char2, quiet=True)
            return _record()
        with mock.patch(EXCHANGE, side_effect=felled) as exchange:
            moved = self.char2.move_to(self.room2, quiet=True, move_type="traverse")
        self.assertFalse(moved)
        self.assertEqual(self.char2.location, self.room1)
        exchange.assert_called_once_with(self.char1, self.char2, how=cw.HOW_SHOT)
        self.assertFalse(melee.loaded(self.char1))

    def test_killed_by_the_free_shot_he_does_not_go(self):
        def killed(attacker, defender, how=None):
            self.char2.move_to(self.room2, quiet=True, move_hooks=False)   # death's form
            return _record()
        with mock.patch(EXCHANGE, side_effect=killed):
            moved = self.char2.move_to(self.room2, quiet=True, move_type="traverse")
        self.assertFalse(moved)


class TestAThirdBody(_Beat):
    """char3, close to char1 but not attacked, has no say in the free exchange."""

    def setUp(self):
        super().setUp()
        _open(self.room1)
        self.char3 = create_object(CHARACTER, key="Third", location=self.room1,
                                   home=self.room1)
        self.addCleanup(lambda: self.char3.pk and self.char3.delete())
        self.begin()

    def test_another_pair_close_gives_no_reach(self):
        distance.set_close(self.char1, self.char3)
        with _spy() as exchange:
            self.target.move_to(self.room2, quiet=True, move_type="traverse")
        exchange.assert_not_called()

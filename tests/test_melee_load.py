"""
Loaded, and the beat that loads or looses (Projectiles Decomposition PJ-T11;
PJ4 (1)-(4), PJD7 (1), PJD13 (2)).

A fight whose act is a shot does one thing a beat: not loaded, it loads --
a Combat Action spent, the mark written and a line to the shooter alone --
and loaded, it looses, and the mark is cleared. The act is the `Intent`'s
`how`, the door's own word, `blow` when not given, which `begin` writes.
The mark stands on the body and names the launcher (`ndb.melee_loaded`):
`loaded` counts it only while the launcher is the one `shooting_with` would
loose, held and usable, and nothing ever cleans it but the shot (PJD7 (1)).
A fight with nothing to shoot with, or nothing to loose, ends at its next
beat with its line, as `GONE` ends one (PJ-T11's STOPP 0, val 3).

- **TestTheAct** -- `begin` writes the act, `blow` when not given; a word
  the door does not take raises before anything is written.
- **TestTwoBeats** -- the first beat loads and looses nothing; the second
  looses and clears the mark; four beats, two shots; the loading heard by
  the shooter alone.
- **TestTheGate** -- the tactics asked at the load and at the shot; under
  AGGRESSIVE the load comes at the last Combat Action; the hold loads
  nothing.
- **TestTheMark** -- the reader: a mark written; none; the launcher moved to
  the other hand; dropped and taken up; broken; given away and taken back;
  in the other body's hand; another launcher in front of it; deleted; a
  creature.
- **TestTheEnd** -- no bullet at the load, no bullet at the loosing (the
  mark kept), the last bullet loosed through the real exchange, and no
  launcher: each ends the fight with its line and spends nothing.
- **TestTheBlow** -- a fight whose act is a blow beats as before: an
  exchange at every beat, no mark.

The census, `tests/test_melee_census.py`, reads the new lines with the
rest of `world/melee.py`. `world.melee.delay` is patched and the beat is
called by hand, as in tests/test_melee_beat.py; the exchange is patched
except where the bullet's end is read.

Red before green: against `171e323` `begin` takes no `how`, so every test
that begins a shot raises `TypeError`, red for the wrong reason; the task's
red, run apart, is a sling-holder's fight whose four beats are four
exchanges.

    evennia test --settings settings.py tests.test_melee_load
"""

from unittest import mock

from tests.test_melee_beat import DIE, EXCHANGE, _record, heard
from tests.test_melee_shot import _Shot
from world import creature_wounds as cw
from world import gear, melee

MISS = 80           # over the sling's AIM, not a fumble


class _Load(_Shot):
    """char1 holds a sling and carries `BULLETS`; the delays in hand."""

    BULLETS = 3

    def setUp(self):
        super().setUp()
        patcher = mock.patch("world.melee.delay")
        self.delay = patcher.start()
        self.addCleanup(patcher.stop)
        self.target = self.rabbit()

    def begin(self, how=cw.HOW_SHOT, target=None):
        with mock.patch(DIE, return_value=5):
            return melee.begin(self.char1, target or self.target, how=how)

    def beat(self, marker, result=None):
        """One beat with the exchange replaced; the mock is kept."""
        with mock.patch(EXCHANGE, return_value=result or _record()) as self.exchange, \
                mock.patch(DIE, return_value=1):
            melee._beat(self.char1, marker)

    def refill(self):
        """A round later: char1's pool full again."""
        self.now += melee.ROUND_SECONDS

    def full(self):
        return melee.pool_size(self.char1)


class TestTheAct(_Load):

    def test_begin_writes_the_act(self):
        self.begin()
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_SHOT)

    def test_the_act_is_a_blow_when_not_given(self):
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.target)
        self.assertEqual(melee.intent_of(self.char1).how, cw.HOW_BLOW)

    def test_a_word_the_door_does_not_take_raises_and_writes_nothing(self):
        with self.assertRaises(ValueError):
            self.begin(how="throw")
        self.assertIsNone(melee.intent_of(self.char1))
        self.assertIsNone(self.char1.db.fought_at)


class TestTwoBeats(_Load):

    def test_the_first_beat_loads_and_looses_nothing(self):
        marker = self.begin()
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), self.full() - 1)
        self.assertEqual(len(self.carried()), 3)
        self.delay.assert_called_once()

    def test_the_second_beat_looses_and_clears_the_mark(self):
        marker = self.begin()
        self.beat(marker)
        self.refill()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)
        self.assertFalse(melee.loaded(self.char1))

    def test_four_beats_two_shots(self):
        marker = self.begin()
        shots = 0
        for _ in range(4):
            self.beat(marker)
            shots += self.exchange.call_count
            self.refill()
        self.assertEqual(shots, 2)

    def test_the_loading_is_heard_by_the_shooter_alone(self):
        marker = self.begin()
        with heard(self.char1, self.char2) as seen:
            self.beat(marker)
        self.assertEqual(seen[self.char1], [melee.LOADS])
        self.assertEqual(seen[self.char2], [])


class TestTheGate(_Load):

    def test_the_load_waits_for_the_gate(self):
        self.assertGreaterEqual(self.full(), 2)                 # premise: GUARDED asks 2
        marker = self.begin()
        while melee.actions_left(self.char1) > 1:
            melee.spend(self.char1)
        self.beat(marker)
        self.assertFalse(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), 1)
        self.delay.assert_called_once()

    def test_the_shot_waits_for_the_gate(self):
        marker = self.begin()
        self.beat(marker)
        self.assertTrue(melee.loaded(self.char1))               # premise
        self.assertEqual(melee.actions_left(self.char1), self.full() - 1)
        if self.full() - 1 >= 2:
            while melee.actions_left(self.char1) > 1:
                melee.spend(self.char1)
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))

    def test_aggressive_loads_at_the_last_combat_action(self):
        melee.set_tactics(self.char1, melee.AGGRESSIVE)
        marker = self.begin()
        while melee.actions_left(self.char1) > 1:
            melee.spend(self.char1)
        self.beat(marker)
        self.assertTrue(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), 0)

    def test_the_hold_loads_nothing(self):
        marker = self.begin()
        self.char1.ndb.melee_hold_until = self.now + 3
        self.beat(marker)
        self.assertFalse(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), self.full())


class TestTheMark(_Load):

    def load(self):
        melee._load(self.char1, self.sling)
        self.assertTrue(melee.loaded(self.char1))               # premise

    def test_no_mark_is_not_loaded(self):
        self.assertFalse(melee.loaded(self.char1))

    def test_the_other_hand(self):
        self.load()
        gear.release(self.char1, self.sling)
        taken, reason = gear.hold(self.char1, self.sling, "left")
        self.assertTrue(taken, reason)                          # premise
        self.assertTrue(melee.loaded(self.char1))

    def test_dropped_and_taken_up(self):
        self.load()
        gear.release(self.char1, self.sling)
        self.sling.location = self.room1
        self.assertFalse(melee.loaded(self.char1))
        self.sling.location = self.char1
        gear.hold(self.char1, self.sling, "right")
        self.assertTrue(melee.loaded(self.char1))

    def test_held_no_longer(self):
        self.load()
        gear.release(self.char1, self.sling)
        self.assertEqual(self.sling.location, self.char1)       # premise
        self.assertFalse(melee.loaded(self.char1))

    def test_broken(self):
        self.load()
        self.sling.condition = 0
        self.assertFalse(melee.loaded(self.char1))

    def test_given_away_and_taken_back(self):
        self.load()
        gear.release(self.char1, self.sling)
        self.sling.location = self.char2
        gear.hold(self.char2, self.sling, "right")
        self.assertFalse(melee.loaded(self.char1))
        self.assertFalse(melee.loaded(self.char2))
        gear.release(self.char2, self.sling)
        self.sling.location = self.char1
        gear.hold(self.char1, self.sling, "right")
        self.assertTrue(melee.loaded(self.char1))

    def test_the_mark_in_the_other_bodys_hand(self):
        melee._load(self.char2, self.sling)
        self.assertFalse(melee.loaded(self.char2))
        self.assertFalse(melee.loaded(self.char1))

    def test_another_launcher_in_front_of_it(self):
        gear.release(self.char1, self.sling)
        gear.hold(self.char1, self.sling, "left")
        self.load()
        self.launcher(self.char1)                               # a second, right
        self.assertIsNot(melee.shooting_with(self.char1).launcher, self.sling)  # premise
        self.assertFalse(melee.loaded(self.char1))

    def test_deleted(self):
        self.load()
        self.sling.delete()
        self.assertFalse(melee.loaded(self.char1))

    def test_a_creature_is_never_loaded(self):
        melee._load(self.target, self.sling)
        self.assertFalse(melee.loaded(self.target))


class TestTheEnd(_Load):

    def drop_bullets(self):
        for obj in self.carried():
            obj.location = self.room1

    def assert_ended(self, marker, line, seen):
        self.assertEqual(seen[self.char1][-1], line)
        self.assertFalse(melee.timed_actions.is_current(self.char1, marker))
        self.assertIsNone(melee.intent_of(self.char1))
        self.delay.assert_not_called()

    def test_no_bullet_at_the_load(self):
        marker = self.begin()
        self.drop_bullets()
        with heard(self.char1, self.char2) as seen:
            self.beat(marker)
        self.assert_ended(marker, melee.OUT_OF.format(kind="bullets"), seen)
        self.assertEqual(seen[self.char1], ["You have no bullets left."])
        self.assertEqual(len(seen[self.char2]), 1)              # the room's STOPPED
        self.assertNotIn("bullets", seen[self.char2][0])
        self.exchange.assert_not_called()
        self.assertFalse(melee.loaded(self.char1))
        self.assertEqual(melee.actions_left(self.char1), self.full())

    def test_no_bullet_at_the_loosing_keeps_the_mark(self):
        marker = self.begin()
        self.beat(marker)
        self.assertTrue(melee.loaded(self.char1))               # premise
        self.refill()
        self.delay.reset_mock()
        self.drop_bullets()
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assert_ended(marker, melee.OUT_OF.format(kind="bullets"), seen)
        self.exchange.assert_not_called()
        self.assertTrue(melee.loaded(self.char1))

    def test_the_last_bullet_is_loosed_and_the_next_beat_ends(self):
        self.carried()[0].delete()
        self.carried()[0].delete()
        self.assertEqual(len(self.carried()), 1)                # premise
        marker = self.begin()
        self.beat(marker)                                       # the load
        self.assertTrue(melee.loaded(self.char1))               # premise
        self.refill()
        self.drain(self.target)                                 # no defence
        with mock.patch("world.skillcheck.randint", side_effect=[MISS]), \
                mock.patch(DIE, return_value=1):
            melee._beat(self.char1, marker)                     # the real shot
        self.assertEqual(self.carried(), ())
        self.assertFalse(melee.loaded(self.char1))
        self.refill()
        self.delay.reset_mock()
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assert_ended(marker, "You have no bullets left.", seen)
        self.exchange.assert_not_called()

    def test_no_launcher(self):
        marker = self.begin()
        gear.release(self.char1, self.sling)
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assert_ended(marker, melee.NOTHING_TO_SHOOT, seen)
        self.assertEqual(melee.NOTHING_TO_SHOOT, "You have nothing to shoot with.")
        self.exchange.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), self.full())


class TestTheBlow(_Load):

    def test_a_blow_beats_as_before(self):
        marker = self.begin(how=cw.HOW_BLOW)
        calls = 0
        for _ in range(3):
            self.beat(marker)
            calls += self.exchange.call_count
            self.exchange.assert_called_with(self.char1, self.target)
            self.refill()
        self.assertEqual(calls, 3)
        self.assertFalse(melee.loaded(self.char1))

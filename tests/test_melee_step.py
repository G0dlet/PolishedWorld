"""
The step, and the leap that waits (Projectiles Decomposition §8, PJ-T14;
PJ3 (2)-(5), PJD6, PJD13 (3), PJD14 (3)): a body whose act is a blow, at a
beat that may attack, closes a step where the pair does not stand close --
one Combat Action, the distance's writer, a line to the two, no exchange --
and a creature's leap is read on the first beat at which the pair stands
close.

- **TestTheWolfCloses** -- the task's red; a step for one Combat Action,
  with no exchange and no leap; the pair close after it; the leap at the
  next beat, and the bite after that.
- **TestTheDen** -- a room that begins close: no step, the leap first.
- **TestTheShot** -- a shot asks for no step: it loads and looses across
  an open room, and the pair stays open.
- **TestThePlayer** -- `attack` across an open room: the step, its line,
  then the blow.
- **TestTheLines** -- the step said to the two alone.
- **TestTheTactics** -- *guarded* with a pool of two closes only on a
  full pool.
- **TestTheHold** -- a wolf put off by Evade's price closes when the hold
  is over.
- **TestWhoLies** -- a wolf that lies does not step, spends nothing and
  says nothing, and steps once it stands (STOPP 0, val 1); a target that
  lies is closed on as one that stands.
- **TestNoDistance** -- a pair the reader has no distance for takes no
  step (STOPP 0, val 2).
- **TestTheThirdBody** -- a step gives a third body no blow and moves no
  other pair.
- **TestTheRabbit** -- the rabbit's flight, unchanged in an open room.
- **TestTheHelp** -- `help attack` says that a target that stands off is
  reached first, and still fits a page.

A wolf (a pool of 2, *aggressive*) fights char2 in room1, which has no
`start_distance` and stands open (PJ2 (3)); `_Exchange` makes the rooms of
every other fight test close (STOPP 0, val 3), and this module opens them
again. char1 waits in room2 unless a test brings it in.

Red before green: against `acc9c3b`'s code a wolf engaged in an open room
leaps at its first beat, and `melee.CLOSES` does not exist.

    evennia test --settings settings.py tests.test_melee_step
"""

from unittest import mock

from commands.melee_commands import CmdAttack
from tests.test_creature_turn_flight import _Flight
from tests.test_melee_attack import _Attack
from tests.test_melee_beat import DIE, heard
from tests.test_melee_leap import WOLF_BEAT, WON, _Leap
from tests.test_melee_load import _Load
from world import creature_turn, distance, melee
from world import creature_wounds as cw

# `help shoot` fell on two pages at fifteen lines in the tester's client
# (PJ-T12); `help attack` stays under it.
HELP_PAGE = 14


def _open(*rooms):
    """The rooms stand open again: no `start_distance` (PJ2 (3))."""
    for room in rooms:
        room.attributes.remove(distance.ATTRIBUTE)


class _Step(_Leap):
    """A wolf in an open room1 that fights char2; char1 in room2."""

    def setUp(self):
        super().setUp()
        _open(self.room1, self.room2)

    def engage(self):
        """The wolf's fight begun as the turn begins it; its marker."""
        with mock.patch(DIE, return_value=5):
            marker = creature_turn._engage(self.wolf, self.char2)
        self.assertIsNotNone(marker)                            # premise
        return marker

    def next_beat(self):
        self.now += WOLF_BEAT

    def stands(self):
        return distance.between(self.wolf, self.char2)


class TestTheWolfCloses(_Step):

    def test_the_tasks_red_the_first_beat_is_a_step(self):
        # The task's red: against `acc9c3b` the wolf leaps at its first beat.
        self.act(self.engage(), WON)
        self.leapt.assert_not_called()
        self.exchange.assert_not_called()
        self.assertEqual(self.stands(), distance.CLOSE)

    def test_the_step_spends_one_combat_action(self):
        # PJM75: the step free of a Combat Action.
        self.act(self.engage())
        self.assertEqual(melee.actions_left(self.wolf), 1)

    def test_the_pair_stands_open_before_it(self):
        self.engage()
        self.assertEqual(self.stands(), distance.OPEN)            # premise

    def test_no_exchange_in_the_steps_beat(self):
        # PJM76: an exchange in the step's beat.
        marker = self.fight(leap=False)
        self.act(marker)
        self.exchange.assert_not_called()

    def test_the_leap_waits_for_the_beat_that_is_close(self):
        # PJM77: the leap spent on the step.
        marker = self.engage()
        self.act(marker)
        self.assertTrue(melee.intent_of(self.wolf).leap)
        self.next_beat()
        record = self.act(marker, WON)
        self.assertIsNotNone(record)
        self.leapt.assert_called_once_with(self.wolf, self.char2)
        self.assertFalse(melee.intent_of(self.wolf).leap)

    def test_the_bite_comes_after_the_leap(self):
        marker = self.engage()
        self.act(marker)
        self.next_beat()
        self.act(marker, WON)
        self.now += 2 * WOLF_BEAT
        self.act(marker)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_one_step_is_enough(self):
        marker = self.fight(leap=False)
        self.act(marker)
        self.next_beat()
        self.act(marker)
        self.exchange.assert_called_once_with(self.wolf, self.char2)


class TestTheDen(_Leap):
    """`_Exchange`'s rooms begin close, as the den does."""

    def test_no_step_and_the_leap_first(self):
        # PJM78: a step taken in the den.
        self.assertEqual(distance.between(self.wolf, self.char2), distance.CLOSE)   # premise
        with mock.patch(DIE, return_value=5):
            marker = creature_turn._engage(self.wolf, self.char2)
        self.act(marker, WON)
        self.leapt.assert_called_once_with(self.wolf, self.char2)


class TestTheShot(_Load):

    def setUp(self):
        super().setUp()
        _open(self.room1, self.room2)

    def test_a_shot_loads_and_looses_across_an_open_room(self):
        # PJM79: a shot made to close first.
        marker = self.begin()
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assertEqual(seen[self.char1], [melee.LOADS])
        self.assertTrue(melee.loaded(self.char1))
        self.refill()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target, how=cw.HOW_SHOT)
        self.assertEqual(distance.between(self.char1, self.target), distance.OPEN)


class TestThePlayer(_Attack):

    def setUp(self):
        super().setUp()
        _open(self.room1, self.room2)

    def test_attack_across_an_open_room_steps_first(self):
        self.attack("rabbit")
        marker = melee.intent_of(self.char1).marker
        full = melee.pool_size(self.char1)
        with heard(self.char1) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEqual(seen[self.char1], ["You close in on the rabbit."])
        self.assertEqual(melee.actions_left(self.char1), full - 1)
        self.assertEqual(distance.between(self.char1, self.target), distance.CLOSE)
        self.now += melee.ROUND_SECONDS
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target)


class TestTheLines(_Step):

    def setUp(self):
        super().setUp()
        self.char1.location = self.room1

    def test_the_step_is_said_to_the_two_alone(self):
        # PJM80: the step said to the room.
        marker = self.fight(leap=False)
        with heard(self.char1, self.char2) as seen:
            self.act(marker)
        self.assertEqual(seen[self.char2], ["The wolf closes in on you."])
        self.assertEqual(seen[self.char1], [])

    def test_the_line(self):
        self.assertEqual(melee.CLOSES, "$You(attacker) $conj(close) in on $you(target).")


class TestTheTactics(_Step):

    def setUp(self):
        super().setUp()
        self.wolf.db.tactics = melee.GUARDED

    def test_guarded_with_a_pool_of_two_closes_only_when_full(self):
        # PJM81: the tactics not asked.
        marker = self.fight(leap=False)
        melee.spend(self.wolf)
        self.act(marker)
        self.assertEqual(self.stands(), distance.OPEN)
        self.assertEqual(melee.actions_left(self.wolf), 1)
        self.next_beat()
        self.act(marker)
        self.assertEqual(self.stands(), distance.CLOSE)
        self.exchange.assert_not_called()


class TestTheHold(_Step):

    def test_a_wolf_put_off_closes_when_the_hold_is_over(self):
        marker = self.engage()
        self.wolf.ndb.melee_hold_until = self.now + 1.0      # Evade's price (ML12)
        self.act(marker)
        self.assertEqual(self.stands(), distance.OPEN)
        self.assertEqual(melee.actions_left(self.wolf), 2)
        self.now += 1.0
        self.act(marker)
        self.assertEqual(self.stands(), distance.CLOSE)
        self.leapt.assert_not_called()


class TestWhoLies(_Step):

    def test_a_wolf_that_lies_does_not_step(self):
        marker = self.engage()
        melee.fall(self.wolf, quiet=True)                   # one Combat Action, one beat
        with heard(self.char2) as seen:
            self.act(marker)
        self.assertEqual(self.stands(), distance.OPEN)
        self.assertEqual(melee.actions_left(self.wolf), 1)
        self.assertEqual(seen[self.char2], [])
        self.exchange.assert_not_called()
        self.leapt.assert_not_called()

    def test_it_steps_once_it_stands(self):
        marker = self.engage()
        melee.fall(self.wolf, quiet=True)
        self.act(marker)
        self.next_beat()
        self.assertFalse(melee.lies(self.wolf))                 # premise
        self.act(marker)
        self.assertEqual(self.stands(), distance.CLOSE)
        self.assertTrue(melee.intent_of(self.wolf).leap)

    def test_a_target_that_lies_is_closed_on(self):
        marker = self.engage()
        melee.fall(self.char2, quiet=True)
        self.act(marker)
        self.assertEqual(self.stands(), distance.CLOSE)


class TestNoDistance(_Step):

    def test_no_distance_is_no_step(self):
        marker = self.engage()
        with mock.patch("world.distance.between", return_value=None):
            self.act(marker, WON)
        self.leapt.assert_called_once_with(self.wolf, self.char2)


class TestTheThirdBody(_Step):

    def setUp(self):
        super().setUp()
        self.char1.location = self.room1

    def test_a_step_gives_a_third_body_no_blow(self):
        marker = self.fight(leap=False)
        full = melee.actions_left(self.char1)
        self.act(marker)
        self.exchange.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), full)
        self.assertEqual(distance.between(self.wolf, self.char1), distance.OPEN)
        self.assertEqual(distance.between(self.char1, self.char2), distance.OPEN)


class TestTheRabbit(_Flight):

    def setUp(self):
        super().setUp()
        _open(self.room1, self.room2)

    def test_the_flight_is_unchanged_in_an_open_room(self):
        self.begin()
        self.char2.location = self.room2
        self.fire()
        self.assertEqual(self.target.location, self.room2)


class TestTheHelp(_Step):

    def test_help_attack_says_a_target_is_reached_first(self):
        text = " ".join(CmdAttack.__doc__.split())
        self.assertIn("must be reached first", text)

    def test_it_fits_a_page(self):
        doc = CmdAttack.__doc__.strip("\n")
        lines = [line for line in doc.split("\n")]
        self.assertLessEqual(len(lines), HELP_PAGE)

"""
tests/test_creature_turn_flight.py

A creature with no temper flees when an attack on it begins (Dangerous Rooms
Decomposition DR-T13; Combat Design DR9, SR3, HB3; DRD3, DRD5).

- **TestTheFlightBegins** -- `fight.begin` tells the target's body: a
  rabbit takes the slot with a flight whose wait is its own Initiative; a
  rabbit with no Strike Rank, one with a temper and a character take
  nothing; a second attacker starts no second flight; `turn_to` is an
  attack begun too; a fault in the creature leaves the attacker's fight.
- **TestTheFlight** -- the delayed call: the slot emptied first, an exit
  the rabbit may pass chosen at random, the walk a traverse through
  `Creature.at_pre_move`, so each attacker strikes once (SR3); a rabbit the
  free blow fells or kills does not go; no exit, a locked exit, a helpless
  rabbit and an old marker leave it standing; the room left is told, and
  so is the room entered; a fault is logged and the slot stays empty.
- **TestNoSurprise** -- HB3 is not read for a creature (DR9 (3)): a blow on
  a fleeing rabbit breaks nothing off and writes no stamp; a character
  is still surprised at a chore.

`world.timed_actions.delay` is patched, and the flight's call is taken from
it and fired by hand (§3: nothing is driven through the reactor).
`world.creature_turn.choice` is the exit's die. The rabbit is the
prototype's (Strike Rank 19, DR-T10), in `room1`, whose exit `out` leads
to `room2`.

Red before green: against `9ba7c8f` the module does not import --
`world.creature_turn` is missing. The task's own red is `attack rabbit`,
and the rabbit still in the room a round later.

    evennia test --settings settings.py tests.test_creature_turn_flight
"""

from unittest import mock

from evennia.utils.create import create_object

from typeclasses.characters import Character
from typeclasses.creatures import Creature
from world import creature_turn, fight, timed_actions
from tests.test_fight_beat import DIE, EXCHANGE, _Beat, heard
from tests.test_fight_exchange import CHARACTER, D100, START
from tests.test_fight_leave import _accounts, _chore

TRACE = "world.creature_turn.logger.log_trace"
CHOICE = "world.creature_turn.choice"
FLED = "The rabbit bolts out."
ARRIVED = "The rabbit bolts in."


class _Flight(_Beat):
    """char1 attacks a rabbit; the slot's delays are kept for reading."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch("world.timed_actions.delay")
        self.slot_delay = patcher.start()
        self.addCleanup(patcher.stop)
        self.exit = self.room1.exits[0]                         # `out`, to room2

    def flight_calls(self, body=None):
        """Every call the slot set for `body`: (seconds, callback, body, marker)."""
        body = body or self.target
        return [c.args for c in self.slot_delay.call_args_list if c.args[2] is body]

    def fire(self, d100=(60,), marker=None):
        """Fire the rabbit's flight, the free blow's die fixed."""
        seconds, callback, body, flight = self.flight_calls()[-1]
        with mock.patch(D100, side_effect=list(d100)) as self.d100, \
                heard(self.char1, self.char2) as self.seen:
            callback(body, marker or flight)


class TestTheFlightBegins(_Flight):

    def test_the_slot_is_taken_at_begin(self):
        # The task's red, in the slot: before DR-T13 an attack leaves it empty.
        self.begin()
        record = timed_actions.is_busy(self.target)
        self.assertIsNotNone(record)
        self.assertEqual((record.key, record.label), (creature_turn.FLEE, "fleeing"))

    def test_the_wait_is_its_own_initiative(self):
        # 1D10 at 5 + Strike Rank 19 = 24: 5 x (30 - 24) / 30 = 1.0 s (ML3).
        self.begin(die=5)
        [(seconds, callback, body, marker)] = self.flight_calls()
        self.assertAlmostEqual(seconds, 1.0)
        self.assertIs(callback, creature_turn._flee)
        self.assertIs(marker, timed_actions.is_busy(self.target).marker)

    def test_a_creature_with_no_strike_rank_stands(self):
        self.target.strike_rank = None
        self.begin()
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.flight_calls(), [])

    def test_a_creature_with_a_temper_does_not_flee(self):
        # DR-T17: it fights back at once (DR9 (2)), and no flight is set.
        self.target.temper = "aggressive"
        self.begin()
        self.assertIs(fight.intent_of(self.target).target, self.char1)
        self.assertEqual([c for c in self.flight_calls()
                          if c[1] is creature_turn._flee], [])

    def test_a_character_attacked_takes_nothing(self):
        self.begin(self.char2)
        self.assertIsNone(timed_actions.is_busy(self.char2))
        self.assertIsNone(self.char2.at_attacked(self.char1))

    def test_a_second_attacker_starts_no_second_flight(self):
        self.begin()
        marker = timed_actions.is_busy(self.target).marker
        self.skill(self.char2, "unarmed", 50)
        with _accounts(self.char2), mock.patch(DIE, return_value=5):
            fight.begin(self.char2, self.target)
        self.assertEqual(len(self.flight_calls()), 1)
        self.assertIs(timed_actions.is_busy(self.target).marker, marker)

    def test_turning_to_the_rabbit_is_an_attack_begun(self):
        self.begin(self.char2)
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertTrue(fight.turn_to(self.char1, self.target))
        self.assertEqual(timed_actions.is_busy(self.target).key, creature_turn.FLEE)

    def test_a_fault_in_the_creature_leaves_the_fight(self):
        with mock.patch.object(Creature, "has_temper", side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            marker = self.begin()
        self.assertIsNotNone(marker)
        self.assertIsNotNone(fight.intent_of(self.char1))
        trace.assert_called_once()


class TestTheFlight(_Flight):

    def setUp(self):
        super().setUp()
        self.begin()
        self.char2.location = self.room2

    def test_the_rabbit_walks_out(self):
        # The task's red: before DR-T13 the rabbit is still in room1.
        self.fire()
        self.assertEqual(self.target.location, self.room2)

    def test_the_slot_is_empty_after(self):
        self.fire()
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_the_walk_is_a_traverse_through_at_pre_move(self):
        with mock.patch.object(Creature, "at_pre_move", autospec=True,
                               side_effect=Creature.at_pre_move) as hook:
            self.fire()
        hook.assert_called_once()
        self.assertEqual(hook.call_args.kwargs["move_type"], "traverse")

    def test_each_attacker_strikes_once(self):
        left = fight.actions_left(self.char1)
        with mock.patch(EXCHANGE, wraps=fight.exchange) as spy:
            self.fire()
        self.assertEqual([c.args for c in spy.call_args_list], [(self.char1, self.target)])
        self.assertEqual(fight.actions_left(self.char1), left - 1)
        self.assertEqual(self.target.location, self.room2)

    def test_a_rabbit_the_free_blow_fells_does_not_go(self):
        with mock.patch.object(Creature, "is_helpless", side_effect=[False, True]), \
                mock.patch(EXCHANGE, return_value=None):
            self.fire(d100=())
        self.assertEqual(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertNotIn(FLED, self.seen[self.char1])

    def test_a_rabbit_the_free_blow_kills_does_not_go(self):
        def kill(attacker, defender):
            defender.delete()
        with mock.patch(EXCHANGE, side_effect=kill), mock.patch(TRACE) as trace:
            self.fire(d100=())
        self.assertFalse(self.target.pk)
        self.assertNotIn(self.target, self.room2.contents)
        self.assertNotIn(FLED, self.seen[self.char1])
        trace.assert_not_called()

    def test_no_exit_and_it_stands(self):
        self.exit.delete()
        with mock.patch(CHOICE) as choice:
            self.fire(d100=())
        choice.assert_not_called()
        self.assertEqual(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.seen[self.char1], [])

    def test_a_locked_exit_is_never_chosen(self):
        locked = create_object("typeclasses.exits.Exit", key="west",
                               location=self.room1, destination=self.room2)
        self.addCleanup(lambda: locked.pk and locked.delete())
        locked.locks.add("traverse:false()")
        with mock.patch(CHOICE, side_effect=lambda exits: exits[-1]) as choice:
            self.fire()
        self.assertEqual(choice.call_args.args[0], [self.exit])
        self.assertEqual(self.target.location, self.room2)

    def test_only_a_locked_exit_and_it_stands(self):
        self.exit.locks.add("traverse:false()")
        self.fire(d100=())
        self.assertEqual(self.target.location, self.room1)

    def test_a_helpless_rabbit_stays(self):
        with mock.patch.object(Creature, "is_helpless", return_value=True):
            self.fire(d100=())
        self.assertEqual(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_an_old_marker_does_nothing(self):
        self.fire(d100=(), marker=object())
        self.assertEqual(self.target.location, self.room1)
        self.assertIsNotNone(timed_actions.is_busy(self.target))

    def test_the_room_left_and_the_room_entered_are_each_told(self):
        self.fire()
        self.assertIn(FLED, self.seen[self.char1])
        self.assertNotIn(ARRIVED, self.seen[self.char1])
        self.assertEqual(self.seen[self.char2], [ARRIVED])

    def test_a_fault_in_the_flight_is_logged_and_the_slot_empty(self):
        with mock.patch.object(Creature, "move_to", side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            self.fire(d100=())
        trace.assert_called_once()
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_the_attacker_finds_nothing_at_its_beat(self):
        self.fire()
        marker = timed_actions.is_busy(self.char1).marker
        with heard(self.char1) as seen:
            self.beat(marker)
        self.assertIn(fight.GONE, seen[self.char1])
        self.assertIsNone(fight.intent_of(self.char1))


class TestNoSurprise(_Flight):

    def test_the_bodies_answer(self):
        self.assertTrue(Character.may_be_surprised(self.char1))
        self.assertFalse(Creature.may_be_surprised(self.target))

    def test_a_blow_on_a_fleeing_rabbit_breaks_nothing_off(self):
        self.begin()
        marker = timed_actions.is_busy(self.target).marker
        self.strike(self.target, d100=(90, 95))
        self.assertIs(timed_actions.is_busy(self.target).marker, marker)
        self.assertIsNone(getattr(self.target.ndb, fight._SURPRISED, None))

    def test_a_character_at_a_chore_is_still_surprised(self):
        _chore(self.char2)
        self.strike(self.char2, d100=(90, 95))  # +20 would hit at 60
        self.assertIsNone(timed_actions.is_busy(self.char2))
        self.assertEqual(getattr(self.char2.ndb, fight._SURPRISED), START + fight.ROUND_SECONDS)

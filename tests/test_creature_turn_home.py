"""
tests/test_creature_turn_home.py

A creature that is not at home and has nothing else in the slot goes home,
after a wait, in one move (Dangerous Rooms Decomposition DR-T14; Combat
Design DR7 (4), DR9 (4); DRD3, DRD5).

- **TestTheWalkBegins** -- a creature's arrival starts the walk:
  `Creature.at_post_move` calls `creature_turn.arrived`, which takes the
  slot for `HOME_WAIT` seconds; a fled rabbit takes it, and so does one the
  hunt's flight moves, whose move runs no hook; a creature at home, one
  whose slot holds something, and one whose home is no room that counts it
  -- none, a thing, a room without the spawn flag, Limbo's case -- start
  nothing (the flag alone decides; the seeder puts it on rooms only); a fault is logged and the move stands.
- **TestTheWalk** -- the delayed call: the slot emptied first, the creature
  read again, and one quiet `move_to` home as a teleport, with its hooks and
  no free blow; nobody is told; a home gone meanwhile, a helpless body, one
  already home and an old marker leave it where it is; the room it belongs
  to counts it all the while (DR7 (5), OQ-HV2).
- **TestAnAttackOnTheWay** -- the walk takes the slot, so an attack on the
  creature ends it: one with no temper flees, one with a temper or with no
  Strike Rank stands; `going_home` reads the walk's marker beside the slot.

`world.timed_actions.delay` is patched, as in tests/test_creature_turn_flight.py,
and each delayed call is fired by hand (§3: nothing is driven through the
reactor). The rabbit is the prototype's, at home in `room1`, which carries
the spawn flag; `room1`'s exit `out` leads to `room2`.

Red before green: against `281df4b` the fled rabbit sets no walk and stays
in `room2` -- the task's own red, the rabbit and the room it stands in an
hour later -- and `HOME_WAIT`, `arrived`, `going_home` and `_go_home` are
missing.

    evennia test --settings settings.py tests.test_creature_turn_home
"""

from unittest import mock

from evennia.utils.create import create_object

from commands.hunting_commands import CmdHunt
from typeclasses.creatures import Creature
from typeclasses.scripts import CreatureSpawnScript
from world import creature_turn, melee, timed_actions
from tests.test_creature_turn_flight import TRACE, _Flight
from tests.test_melee_beat import DIE, heard
from tests.test_melee_leave import _accounts

SPAWN_FLAG = ("creature_spawn", "room_flag")


def _walk():
    """The walk's callback, or None where the module has none (red)."""
    return getattr(creature_turn, "_go_home", None)


class _Home(_Flight):
    """A rabbit at home in room1; char1's attack on it begins its flight."""

    def setUp(self):
        super().setUp()
        self.room1.tags.add(*SPAWN_FLAG)
        self.target.home = self.room1
        self.char2.location = self.room2

    def walk_calls(self):
        """Every walk the slot set for the rabbit: (seconds, callback, body, marker)."""
        return [args for args in self.flight_calls() if args[1] is _walk()]

    def flee(self):
        """char1 attacks, and the rabbit's flight is fired: it stands in room2."""
        self.begin()
        self.fire()
        self.assertEqual(self.target.location, self.room2)

    def go_home(self, marker=None):
        """Fire the rabbit's last walk home; heard in both rooms."""
        calls = self.walk_calls()
        self.assertTrue(calls, "no walk home was set")
        seconds, callback, body, walk = calls[-1]
        with heard(self.char1, self.char2) as self.seen:
            callback(body, marker or walk)


class TestTheWalkBegins(_Home):

    def test_a_fled_rabbit_takes_the_slot_with_the_walk(self):
        self.flee()
        record = timed_actions.is_busy(self.target)
        self.assertIsNotNone(record)
        self.assertEqual((record.key, record.label),
                         (creature_turn.HOME, creature_turn.GOING_HOME))

    def test_the_wait_is_the_constant(self):
        self.flee()
        [(seconds, callback, body, marker)] = self.walk_calls()
        self.assertEqual(seconds, creature_turn.HOME_WAIT)
        self.assertEqual(creature_turn.HOME_WAIT, 300)
        self.assertIs(body, self.target)
        self.assertIs(marker, timed_actions.is_busy(self.target).marker)

    def test_the_walk_begins_at_the_arrival(self):
        with mock.patch.object(creature_turn, "arrived",
                               wraps=creature_turn.arrived) as arrived:
            self.flee()
        arrived.assert_called_once_with(self.target)

    def test_the_hunts_flight_starts_it_too(self):
        # The hunt moves with `move_hooks=False`: `at_post_move` never runs,
        # so the flight calls `arrived` itself (DR-T14's approach).
        CmdHunt._flee(self.char1, self.target)
        self.assertEqual(self.target.location, self.room2)
        self.assertEqual(timed_actions.is_busy(self.target).key, creature_turn.HOME)
        self.assertEqual(len(self.walk_calls()), 1)

    def test_a_creature_at_home_starts_nothing(self):
        self.assertIsNone(creature_turn.arrived(self.target))
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.flight_calls(), [])

    def test_a_busy_slot_starts_nothing(self):
        self.begin()
        flight = timed_actions.is_busy(self.target).marker
        self.target.location = self.room2
        self.assertIsNone(creature_turn.arrived(self.target))
        self.assertIs(timed_actions.is_busy(self.target).marker, flight)
        self.assertEqual(self.walk_calls(), [])

    def test_a_home_that_is_no_room_that_counts_it(self):
        thing = create_object("typeclasses.objects.Object", key="stone",
                              location=self.room1)
        self.addCleanup(lambda: thing.pk and thing.delete())
        self.target.location = self.room2
        limbo = create_object("typeclasses.rooms.Room", key="Limbo")   # no flag
        self.addCleanup(lambda: limbo.pk and limbo.delete())
        homes = {"none": None, "a thing": thing, "a room without the flag": limbo}
        for case, home in homes.items():
            with self.subTest(home=case):
                self.target.home = home
                self.assertIsNone(creature_turn.arrived(self.target))
                self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.flight_calls(), [])

    def test_a_fault_is_logged_and_the_move_stands(self):
        with mock.patch.object(timed_actions, "start", side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            moved = self.target.move_to(self.room2, quiet=True, move_type="teleport")
        self.assertTrue(moved)
        self.assertEqual(self.target.location, self.room2)
        trace.assert_called_once()


class TestTheWalk(_Home):

    def setUp(self):
        super().setUp()
        self.flee()

    def test_the_rabbit_is_home_after_the_wait(self):
        # The task's red: before DR-T14 the rabbit is still in room2.
        self.go_home()
        self.assertEqual(self.target.location, self.room1)

    def test_the_slot_is_empty_after_and_no_walk_follows(self):
        self.go_home()
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(len(self.walk_calls()), 1)

    def test_one_quiet_move_with_hooks_as_a_teleport(self):
        with mock.patch.object(Creature, "move_to", autospec=True,
                               side_effect=Creature.move_to) as move, \
                mock.patch.object(Creature, "at_pre_move", autospec=True,
                                  side_effect=Creature.at_pre_move) as hook, \
                mock.patch.object(melee, "disengage") as disengage:
            self.go_home()
        move.assert_called_once_with(self.target, self.room1, quiet=True,
                                     move_type="teleport")
        hook.assert_called_once()
        self.assertEqual(hook.call_args.kwargs["move_type"], "teleport")
        disengage.assert_not_called()

    def test_nobody_is_told(self):
        self.go_home()
        self.assertEqual(self.seen[self.char1], [])
        self.assertEqual(self.seen[self.char2], [])

    def test_a_home_gone_meanwhile_and_it_stays(self):
        self.target.home = None
        self.go_home()
        self.assertEqual(self.target.location, self.room2)
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_a_home_no_longer_flagged_and_it_stays(self):
        self.room1.tags.remove(*SPAWN_FLAG)
        self.go_home()
        self.assertEqual(self.target.location, self.room2)
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_a_helpless_creature_stays(self):
        with mock.patch.object(Creature, "is_helpless", return_value=True):
            self.go_home()
        self.assertEqual(self.target.location, self.room2)
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_one_already_home_does_not_move(self):
        self.target.location = self.room1
        with mock.patch.object(Creature, "move_to") as move:
            self.go_home()
        move.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_an_old_marker_does_nothing(self):
        self.go_home(marker=object())
        self.assertEqual(self.target.location, self.room2)
        self.assertEqual(timed_actions.is_busy(self.target).key, creature_turn.HOME)

    def test_a_fault_is_logged_and_the_slot_empty(self):
        with mock.patch.object(Creature, "move_to", side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            self.go_home()
        trace.assert_called_once()
        self.assertIsNone(timed_actions.is_busy(self.target))

    def test_its_room_counts_it_while_it_is_out(self):
        # DR7 (5), OQ-HV2: the room is not filled again while its rabbit is
        # away, and the walk home changes nothing in the count.
        count = CreatureSpawnScript._count_species
        self.assertEqual(count(self.room1, "rabbit"), 1)
        self.assertEqual(count(self.room2, "rabbit"), 0)
        self.go_home()
        self.assertEqual(count(self.room1, "rabbit"), 1)


class TestAnAttackOnTheWay(_Home):

    def setUp(self):
        super().setUp()
        self.flee()
        self.walk = timed_actions.is_busy(self.target).marker
        self.skill(self.char2, "unarmed", 50)

    def attack(self):
        """char2, in room2, attacks the rabbit that waits to go home."""
        with _accounts(self.char2), mock.patch(DIE, return_value=5):
            return melee.begin(self.char2, self.target)

    def test_going_home_reads_the_walks_marker(self):
        self.assertTrue(creature_turn.going_home(self.target))
        timed_actions.interrupt(self.target)
        self.assertFalse(creature_turn.going_home(self.target))

    def test_a_flight_is_not_the_walk(self):
        timed_actions.interrupt(self.target)
        self.attack()
        self.assertEqual(timed_actions.is_busy(self.target).key, creature_turn.FLEE)
        self.assertFalse(creature_turn.going_home(self.target))

    def test_an_attack_turns_the_walk_to_flight(self):
        self.attack()
        record = timed_actions.is_busy(self.target)
        self.assertEqual(record.key, creature_turn.FLEE)
        self.assertIsNot(record.marker, self.walk)
        self.go_home()                                      # the old walk
        self.assertEqual(self.target.location, self.room2)

    def test_a_creature_with_a_temper_stands(self):
        # DR-T17: its walk ended, it fights back (DR9 (2)) and stays.
        self.target.temper = "aggressive"
        self.attack()
        self.assertIs(melee.intent_of(self.target).target, self.char2)
        self.go_home()
        self.assertEqual(self.target.location, self.room2)

    def test_a_creature_with_no_strike_rank_stands(self):
        self.target.strike_rank = None
        self.attack()
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.go_home()
        self.assertEqual(self.target.location, self.room2)

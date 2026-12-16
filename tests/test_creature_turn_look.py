"""
tests/test_creature_turn_look.py

One function is called at every event that can put prey and a creature in
one room; it only sets a delayed call, and the delayed call finds the
creatures there with a temper and an empty slot (Dangerous Rooms
Decomposition DR-T15; Combat Design DR3; DRD3, DRD5, DRD6; OQ-DR9).

- **TestTheLook** -- `creature_turn.look_about_soon(room)` sets one call on
  the next reactor turn, `delay(0, _look_about, room)`, and no more until
  it falls due: ten arrivals are one call. The call reads the room once and
  finds the creatures with a temper and an empty slot; a room gone
  meanwhile finds nothing; None or a deleted room sets nothing; a fault is
  logged and the flag cleared.
- **TestTheEvents** -- each hooked event: a character and a creature that
  walk in (`Room.at_object_receive`, for what answers `is_body`), an item
  that does not; a statue that wakes (`Character.at_post_puppet`); a
  creature's fight that ends (`Creature.at_fight_ended`), a character's
  answering nothing; the hunt's flight, through `Room.at_object_receive`
  since HR-T2, and the spawn script, one of the places that move a body
  with no hook (the census holds them).
- **TestEachEndOfTheBeatTellsTheBody** -- `tests/test_fight_beat.py`'s
  `TestTheEnds` run again with the body's `at_fight_ended` watched: each
  end of `_beat` tells it once, the slot already empty; three more ends
  (no intent, out of the fight, no beat); a fight broken off by the slot,
  or a body the slot refuses, is no end of the beat's, and tells nothing.
- **TestTheServersStart** -- `at_start`, which `at_server_start` calls:
  every room holding a creature with a temper looks, found by the species
  whose prototype has one, and nothing else is asked; a creature away
  from a flagged home sets its walk again (OQ-DR9), one at home or with
  no flagged home does not; a fault is logged.

`world.creature_turn.delay` is patched and each look fired by hand (§3:
nothing is driven through the reactor); `world.timed_actions.delay` and
`world.fight.delay` are patched as in tests/test_creature_turn_flight.py.
The rabbit is the prototype's, in `room1`, whose exit `out` leads to
`room2`.

Red before green: against `0fdf8e4` the module has no `look_about_soon`,
`_look_about` or `at_start`, and no body has `at_fight_ended`.

    evennia test --settings settings.py tests.test_creature_turn_look
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from commands.hunting_commands import CmdHunt
from typeclasses.characters import Character
from typeclasses.creatures import Creature
from typeclasses.scripts import CreatureSpawnScript
from world import creature_turn, fight, timed_actions
from tests import test_fight_beat as beat
from tests.test_creature_turn_flight import TRACE, _Flight

SPAWN_FLAG = ("creature_spawn", "room_flag")
OBJECT = "typeclasses.objects.Object"


def _look():
    """The look's callback, or None where the module has none (red)."""
    return getattr(creature_turn, "_look_about", None)


class _Look(_Flight):
    """A rabbit in room1; the look's delay in hand."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch("world.creature_turn.delay", create=True)
        self.look_delay = patcher.start()
        self.addCleanup(patcher.stop)
        # The bodies EvenniaTest made in the rooms set a look with the real
        # `delay`, which the test's reactor never runs: its flag is cleared.
        for room in (self.room1, self.room2):
            room.ndb.creature_look_pending = None

    def look_calls(self, room=None):
        """Every look set: (seconds, callback, room), for `room` when given."""
        return [c.args for c in self.look_delay.call_args_list
                if room is None or c.args[2] is room]

    def fire_look(self, room):
        """Fire the last look set for `room`; its result."""
        seconds, callback, where = self.look_calls(room)[-1]
        return callback(where)

    def rabbit_in(self, room, temper=False):
        rabbit = self.rabbit()
        rabbit.location = room
        if temper:
            rabbit.temper = True
        return rabbit


class TestTheLook(_Look):

    def test_one_call_on_the_next_turn(self):
        creature_turn.look_about_soon(self.room1)
        self.assertEqual(self.look_calls(), [(0, _look(), self.room1)])

    def test_ten_arrivals_are_one_call(self):
        bodies = [self.rabbit_in(self.room2) for _ in range(10)]
        for body in bodies:
            body.move_to(self.room1, quiet=True)
        self.assertEqual([body.location for body in bodies], [self.room1] * 10)
        self.assertEqual(len(self.look_calls(self.room1)), 1)

    def test_a_call_fallen_due_lets_the_next_one_be_set(self):
        creature_turn.look_about_soon(self.room1)
        self.fire_look(self.room1)
        creature_turn.look_about_soon(self.room1)
        self.assertEqual(len(self.look_calls(self.room1)), 2)

    def test_each_room_has_its_own_call(self):
        creature_turn.look_about_soon(self.room1)
        creature_turn.look_about_soon(self.room2)
        self.assertEqual([where for _s, _c, where in self.look_calls()],
                         [self.room1, self.room2])

    def test_the_look_finds_the_creatures_with_a_temper_and_an_empty_slot(self):
        self.target.temper = True
        busy = self.rabbit_in(self.room1, temper=True)
        timed_actions.start(busy, "chore", 5.0, lambda body, marker: None)
        self.rabbit_in(self.room1)                              # no temper
        creature_turn.look_about_soon(self.room1)
        self.assertEqual(self.fire_look(self.room1), [self.target])

    def test_a_room_gone_finds_nothing(self):
        room = create_object("typeclasses.rooms.Room", key="gone")
        creature_turn.look_about_soon(room)
        room.delete()
        self.assertEqual(self.fire_look(room), [])

    def test_no_room_and_a_deleted_room_set_nothing(self):
        room = create_object("typeclasses.rooms.Room", key="gone")
        room.delete()
        creature_turn.look_about_soon(None)
        creature_turn.look_about_soon(room)
        self.assertEqual(self.look_calls(), [])

    def test_a_fault_is_logged_and_the_flag_cleared(self):
        self.look_delay.side_effect = RuntimeError("boom")
        with mock.patch(TRACE) as trace:
            creature_turn.look_about_soon(self.room1)
        trace.assert_called_once()
        self.look_delay.side_effect = None
        creature_turn.look_about_soon(self.room1)
        self.assertEqual(len(self.look_calls(self.room1)), 2)


class TestTheEvents(_Look):

    def test_a_character_walking_in(self):
        self.char2.location = self.room2
        self.char2.move_to(self.room1, quiet=True)
        self.assertEqual(self.look_calls(self.room1), [(0, _look(), self.room1)])

    def test_a_creature_walking_in(self):
        rabbit = self.rabbit_in(self.room2)
        rabbit.move_to(self.room1, quiet=True)
        self.assertEqual(self.look_calls(self.room1), [(0, _look(), self.room1)])

    def test_an_item_dropped_sets_nothing(self):
        item = create_object(OBJECT, key="pebble", location=self.char1)
        self.addCleanup(lambda: item.pk and item.delete())
        item.move_to(self.room1, quiet=True)                    # `drop`'s move
        self.assertEqual(item.location, self.room1)             # premise
        self.assertEqual(self.look_calls(self.room1), [])

    def test_a_statue_waking(self):
        self.char1.at_post_puppet()
        self.assertEqual(self.look_calls(self.room1), [(0, _look(), self.room1)])

    def test_a_creatures_fight_ending(self):
        self.target.at_fight_ended()
        self.assertEqual(self.look_calls(self.room1), [(0, _look(), self.room1)])

    def test_a_characters_fight_ending_answers_nothing(self):
        self.assertIsNone(self.char1.at_fight_ended())
        self.assertEqual(self.look_calls(), [])

    def test_the_hunts_flight(self):
        # HR-T2 (HRD7): the flight is a traverse, and the room reached looks
        # about through `Room.at_object_receive`.
        CmdHunt._flee(self.char1, self.target)
        self.assertEqual(self.target.location, self.room2)
        self.assertEqual(self.look_calls(self.room2), [(0, _look(), self.room2)])

    def test_the_spawn_script(self):
        CreatureSpawnScript._spawn_one("rabbit", self.room2)
        self.addCleanup(lambda: [o.delete() for o in self.room2.contents
                                 if o.tags.has("rabbit", category="creature")])
        self.assertEqual(self.look_calls(self.room2), [(0, _look(), self.room2)])


class TestEachEndOfTheBeatTellsTheBody(beat.TestTheEnds):
    """`TestTheEnds` again, the body's `at_fight_ended` watched."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch.object(Character, "at_fight_ended", autospec=True,
                                    create=True)
        self.told = patcher.start()
        self.addCleanup(patcher.stop)

    def assertEnded(self, marker):
        super().assertEnded(marker)
        self.told.assert_called_once_with(self.char1)

    def test_no_intent(self):
        marker = self.begin()
        setattr(self.char1.ndb, fight._INTENT, None)
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)

    def test_out_of_the_fight(self):
        marker = self.begin()
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)

    def test_no_beat(self):
        marker = self.begin()
        with mock.patch("world.fight.beat_seconds", return_value=None):
            self.beat(marker)
        self.exchange.assert_called_once()
        self.assertEnded(marker)

    def test_the_body_is_told_with_the_slot_empty(self):
        marker = self.begin()
        slots = []
        self.told.side_effect = lambda body: slots.append(timed_actions.is_busy(body))
        self.target.delete()
        self.beat(marker)
        self.assertEqual(slots, [None])

    def test_the_attacker_logged_out(self):
        # The slot refuses a body that may not hold it, and empties itself
        # (`timed_actions.is_current`): no end of the beat's, nothing told.
        marker = self.begin()
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.told.assert_not_called()

    def test_a_fight_ended_during_the_exchange_calls_no_more(self):
        # Broken off by the slot (a walk, `stop`): no end of the beat's.
        marker = self.begin()

        def walk_off(attacker, defender):
            timed_actions.interrupt(attacker)
            return beat._record()

        with mock.patch(beat.EXCHANGE, side_effect=walk_off):
            fight._beat(self.char1, marker)
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.told.assert_not_called()


class TestTheServersStart(_Look):

    def wolf_in(self, room):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = room
        return wolf

    def start(self):
        return creature_turn.at_start()

    def test_the_server_start_calls_it(self):
        from server.conf import at_server_startstop
        with mock.patch.object(at_server_startstop, "TICKER_HANDLER"), \
                mock.patch("world.creature_turn.at_start") as at_start:
            at_server_startstop.at_server_start()
        at_start.assert_called_once_with()

    def test_a_room_with_a_creature_with_a_temper_looks(self):
        self.wolf_in(self.room2)
        self.start()
        self.assertEqual(self.look_calls(), [(0, _look(), self.room2)])

    def test_two_wolves_in_one_room_are_one_look(self):
        self.wolf_in(self.room2)
        self.wolf_in(self.room2)
        self.start()
        self.assertEqual(self.look_calls(), [(0, _look(), self.room2)])

    def test_a_wolf_without_its_temper_looks_at_nothing(self):
        self.wolf_in(self.room2).temper = False
        self.start()
        self.assertEqual(self.look_calls(), [])

    def test_only_the_creatures_of_a_species_with_a_temper_are_asked(self):
        wolf = self.wolf_in(self.room2)
        self.rabbit_in(self.room1)
        with mock.patch.object(Creature, "has_temper", autospec=True,
                               side_effect=lambda body: bool(body.temper)) as asked:
            self.start()
        self.assertEqual([c.args[0] for c in asked.call_args_list], [wolf])

    def test_a_creature_away_from_its_flagged_home_walks_again(self):
        # OQ-DR9: the walk was a delayed call, lost with the server.
        self.room1.tags.add(*SPAWN_FLAG)
        self.target.home = self.room1
        self.target.location = self.room2
        self.start()
        self.assertTrue(creature_turn.going_home(self.target))
        [(seconds, callback, body, marker)] = self.flight_calls()
        self.assertEqual((seconds, callback), (creature_turn.HOME_WAIT,
                                               creature_turn._go_home))

    def test_a_creature_at_home_or_with_no_flagged_home_stays(self):
        self.room1.tags.add(*SPAWN_FLAG)
        self.target.home = self.room1                           # at home
        stray = self.rabbit_in(self.room1)
        stray.home = self.room2                                 # no flag
        self.start()
        self.assertEqual(self.flight_calls(self.target), [])
        self.assertEqual(self.flight_calls(stray), [])

    def test_a_character_whose_home_is_flagged_is_not_walked(self):
        self.room1.tags.add(*SPAWN_FLAG)
        self.char2.home = self.room1
        self.char2.location = self.room2
        self.start()
        self.assertIsNone(timed_actions.is_busy(self.char2))

    def test_a_fault_is_logged_and_the_other_part_runs(self):
        self.room1.tags.add(*SPAWN_FLAG)
        self.target.home = self.room1
        self.target.location = self.room2
        with mock.patch("world.creature_turn._temper_species",
                        side_effect=RuntimeError("boom"), create=True), \
                mock.patch(TRACE) as trace:
            self.start()
        trace.assert_called_once()
        self.assertTrue(creature_turn.going_home(self.target))

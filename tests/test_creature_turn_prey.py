"""
tests/test_creature_turn_prey.py

A creature with a temper chooses its prey, tells it alone that it has been
seen, and one round later reads everything again (Dangerous Rooms
Decomposition DR-T16; Combat Design DR4, DR5, DR6 (3), HV7, ML6 (3);
DRD7 (2)).

- **TestTheArrival** -- `Room.at_object_receive` stamps a body that walks
  in with its room and a number that only grows; an item is not stamped;
  a stamp counts only in the room it names.
- **TestTheChoice** -- `choose_prey`: whoever attacks the creature, then
  prey that stands, the last in first, then a body that lies; a body with
  no stamp counts as first in; a statue, a creature and a body in a haven
  are never chosen; the guard is asked with the creature and the body
  (HV7); a kept body keeps its place within its step.
- **TestTheWarning** -- the look warns: the slot holds the wait, one round
  of `WARNING_WAIT`; the line goes to the prey alone; two prey are one
  warning; a creature whose slot is taken warns nobody; a fallen body is
  warned too.
- **TestTheSecondRead** -- `_after_warning` (and, from DR-T17, the attack
  it begins on the prey kept): the slot emptied first, then
  the prey kept while it is prey here, an attacker before it; a prey gone,
  in a haven or fallen while another stands makes the room look again; an
  old marker and a helpless creature do nothing; a fault is logged.

The creature is the prototype's wolf, put in `room1` with no hook, so its
own arrival sets no look. Every character counts as puppeted
(`_accounts`), so each is prey; a statue's test takes it back for one.
`world.creature_turn.delay` (the look) and `world.timed_actions.delay`
(the slot) are patched, and each call is fired by hand.

Red before green: against `178c451` a wolf and a character in one room
look, and nothing is said -- the task's red; the module's new names are
missing.

    evennia test --settings settings.py tests.test_creature_turn_prey
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from world import creature_turn, haven, melee, timed_actions
from tests.test_creature_turn_flight import TRACE
from tests.test_creature_turn_look import OBJECT, _Look
from tests.test_melee_beat import DIE, heard
from tests.test_melee_leave import _accounts

LINE = "The wolf's head comes up. It has seen you, and it does not look away."


class _Prey(_Look):
    """A wolf in room1, put there with no hook; char1 and char2 are prey."""

    def setUp(self):
        super().setUp()
        patcher = _accounts(self.char1)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.wolf = spawn("wolf")[0]
        self.addCleanup(lambda: self.wolf.pk and self.wolf.delete())
        self.wolf.location = self.room1
        self.wolf.home = self.room1

    def walk_in(self, *bodies):
        """Each body walks into room1 from room2, in this order, with hooks."""
        for body in bodies:
            body.location = self.room2
            body.move_to(self.room1, quiet=True)
        self.assertEqual([b.location for b in bodies], [self.room1] * len(bodies))

    def choose(self, kept=None):
        return creature_turn.choose_prey(self.wolf, kept=kept)

    def look(self):
        """The room1 look fired, both characters heard."""
        creature_turn.look_about_soon(self.room1)
        with heard(self.char1, self.char2) as self.seen:
            return self.fire_look(self.room1)

    def warning_calls(self):
        return self.flight_calls(self.wolf)

    def fire_warning(self, marker=None):
        """The wait's call fired by hand, both characters heard."""
        seconds, callback, wolf, prey, warning = self.warning_calls()[-1]
        with heard(self.char1, self.char2) as self.seen:
            return callback(wolf, prey, marker or warning)

    def statue(self, body):
        """`body` with no player, every other character puppeted."""
        return mock.patch.object(type(body), "has_account",
                                 new=property(lambda char: char is not body))


class TestTheArrival(_Prey):

    def test_a_body_walking_in_is_stamped_with_its_room(self):
        self.walk_in(self.char1)
        room, number = self.char1.ndb.creature_came_in
        self.assertIs(room, self.room1)
        self.assertGreater(number, 0)

    def test_a_later_arrival_has_the_greater_number(self):
        self.walk_in(self.char1, self.char2)
        self.assertGreater(self.char2.ndb.creature_came_in[1],
                           self.char1.ndb.creature_came_in[1])

    def test_an_item_is_not_stamped(self):
        item = create_object(OBJECT, key="pebble", location=self.char1)
        self.addCleanup(lambda: item.pk and item.delete())
        item.move_to(self.room1, quiet=True)
        self.assertIsNone(item.ndb.creature_came_in)

    def test_a_stamp_counts_only_in_its_room(self):
        self.walk_in(self.char2)
        self.char1.move_to(self.room2, quiet=True)              # stamped there
        self.char1.location = self.room1                        # no hook
        self.assertIs(self.choose(), self.char2)


class TestTheChoice(_Prey):

    def test_prey_that_stands_the_last_in_first(self):
        self.walk_in(self.char1, self.char2)
        self.assertIs(self.choose(), self.char2)
        self.walk_in(self.char1)
        self.assertIs(self.choose(), self.char1)

    def test_a_body_with_no_stamp_counts_as_first_in(self):
        self.walk_in(self.char2, self.char1)
        self.char1.ndb.creature_came_in = None
        self.assertIs(self.choose(), self.char2)

    def test_whoever_attacks_the_creature_comes_first(self):
        self.walk_in(self.char2, self.char1)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char2, self.wolf)
        self.assertEqual(melee.attackers_of(self.wolf), [self.char2])  # premise
        self.assertIs(self.choose(), self.char2)

    def test_a_body_that_lies_comes_last(self):
        self.walk_in(self.char1, self.char2)
        self.char2.db.collapsed = True
        self.assertIs(self.choose(), self.char1)

    def test_a_body_that_lies_alone_is_chosen(self):
        self.walk_in(self.char1, self.char2)
        self.char1.db.collapsed = True
        self.char2.db.collapsed = True
        self.assertIs(self.choose(), self.char2)

    def test_a_statue_is_never_chosen(self):
        self.walk_in(self.char1, self.char2)
        with self.statue(self.char2):
            self.assertTrue(self.char2.is_statue)               # premise
            self.assertIs(self.choose(), self.char1)

    def test_a_creature_is_never_chosen(self):
        for char in (self.char1, self.char2):
            char.location = self.room2
        rabbit = self.rabbit_in(self.room2)
        rabbit.move_to(self.room1, quiet=True)
        self.assertIsNone(self.choose())

    def test_a_haven_refuses_every_body(self):
        self.walk_in(self.char1, self.char2)
        self.room1.db.is_haven = True
        self.assertIsNone(self.choose())

    def test_the_guard_is_asked_with_the_creature_and_the_body(self):
        self.walk_in(self.char1, self.char2)
        with mock.patch("world.creature_turn.haven.attack_refusal",
                        wraps=haven.attack_refusal) as guard:
            self.choose()
        self.assertEqual({c.args for c in guard.call_args_list},
                         {(self.wolf, self.char1), (self.wolf, self.char2)})

    def test_a_kept_body_keeps_its_place_within_its_step(self):
        self.walk_in(self.char1, self.char2)
        self.assertIs(self.choose(kept=self.char1), self.char1)
        self.char1.db.collapsed = True
        self.assertIs(self.choose(kept=self.char1), self.char2)


class TestTheWarning(_Prey):

    def test_a_wolf_and_a_character_in_one_room_and_the_line_is_said(self):
        # The task's red: before DR-T16 the look finds the wolf and says nothing.
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.assertEqual(self.look(), [self.wolf])
        self.assertEqual(self.seen[self.char1], [LINE])

    def test_the_slot_holds_one_round(self):
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.look()
        [(seconds, callback, wolf, prey, marker)] = self.warning_calls()
        self.assertEqual((seconds, callback, wolf, prey),
                         (creature_turn.WARNING_WAIT, creature_turn._after_warning,
                          self.wolf, self.char1))
        record = timed_actions.is_busy(self.wolf)
        self.assertEqual((record.key, record.label, record.marker),
                         (creature_turn.WARN, creature_turn.WATCHING, marker))

    def test_the_wait_is_one_round(self):
        self.assertEqual(creature_turn.WARNING_WAIT, 5)

    def test_the_line_goes_to_the_prey_alone(self):
        self.walk_in(self.char1, self.char2)
        self.look()
        self.assertEqual(self.seen, {self.char1: [], self.char2: [LINE]})

    def test_two_prey_are_one_warning(self):
        self.walk_in(self.char1, self.char2)
        self.look()
        self.walk_in(self.char1)                                # a second look
        self.look()
        self.assertEqual(len(self.warning_calls()), 1)
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})

    def test_a_creature_whose_slot_is_taken_warns_nobody(self):
        self.char2.location = self.room2
        self.walk_in(self.char1)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.wolf, self.char1)
        with heard(self.char1) as seen:
            self.assertIsNone(creature_turn.warn(self.wolf, self.char1))
        self.assertEqual(seen[self.char1], [])

    def test_a_fallen_body_is_warned_too(self):
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.char1.db.collapsed = True
        self.look()
        self.assertEqual(self.seen[self.char1], [LINE])

    def test_nobody_to_choose_starts_nothing(self):
        for char in (self.char1, self.char2):
            char.location = self.room2
        self.assertEqual(self.look(), [self.wolf])
        self.assertEqual(self.warning_calls(), [])
        self.assertIsNone(timed_actions.is_busy(self.wolf))


class TestTheSecondRead(_Prey):

    def setUp(self):
        super().setUp()
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.look()

    def test_the_prey_still_here_is_kept(self):
        # DR-T17: kept, and attacked -- the slot holds the fight, and the
        # prey hears it begin (`BEGUN`).
        with mock.patch(DIE, return_value=5):
            self.assertIs(self.fire_warning(), self.char1)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertEqual(self.look_calls(self.room1)[1:], [])
        self.assertEqual(self.seen[self.char1], ["The wolf goes for you."])

    def test_a_later_arrival_takes_nothing_from_the_prey(self):
        self.walk_in(self.char2)
        self.assertIs(self.fire_warning(), self.char1)

    def test_an_attacker_comes_before_the_prey(self):
        self.walk_in(self.char2)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char2, self.wolf)
        self.assertIs(self.fire_warning(), self.char2)

    def test_a_prey_gone_and_the_creature_looks_again(self):
        self.char1.move_to(self.room2, quiet=True)
        self.assertIsNone(self.fire_warning())
        self.assertEqual(len(self.look_calls(self.room1)), 2)
        self.assertEqual(self.look(), [self.wolf])
        self.assertEqual(len(self.warning_calls()), 1)          # nobody left

    def test_a_prey_in_a_haven_and_the_creature_looks_again(self):
        self.room1.db.is_haven = True
        self.assertIsNone(self.fire_warning())
        self.assertEqual(len(self.look_calls(self.room1)), 2)

    def test_a_prey_fallen_while_another_stands(self):
        self.walk_in(self.char2)
        self.char1.db.collapsed = True
        self.assertIsNone(self.fire_warning())
        self.look()
        self.assertEqual(self.seen, {self.char1: [], self.char2: [LINE]})

    def test_a_prey_fallen_alone_is_kept(self):
        self.char1.db.collapsed = True
        self.assertIs(self.fire_warning(), self.char1)

    def test_an_old_marker_does_nothing(self):
        self.assertIsNone(self.fire_warning(marker=object()))
        self.assertIsNotNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(len(self.look_calls(self.room1)), 1)

    def test_a_helpless_creature_does_nothing(self):
        self.char1.move_to(self.room2, quiet=True)
        with mock.patch.object(type(self.wolf), "is_helpless", return_value=True):
            self.assertIsNone(self.fire_warning())
        self.assertIsNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(len(self.look_calls(self.room1)), 1)

    def test_a_fault_is_logged_and_the_slot_stays_empty(self):
        with mock.patch("world.creature_turn.choose_prey",
                        side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            self.assertIsNone(self.fire_warning())
        trace.assert_called_once()
        self.assertIsNone(timed_actions.is_busy(self.wolf))

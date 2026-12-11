"""
tests/test_creature_turn_back.py

A prey that comes back, and a shooter in the warning (Projectiles
Decomposition PJ-T18b; Combat Design PJ6 (2), (3), OQ-PJ4; DR6 (3), DR7
(1), (3), DR11 (3)). PJ-T18's probe found both gaps inside a range
(`tools/sim/probe_pj_edge.py`, its second question).

- **TestThePreyComesBack** -- char1 walks out of the wolf's room and back
  through an exit before the pursuit's call falls due: the pursuit is
  given up as she comes in, the pair stands close, and the room's look has
  the wolf go for her at once, with no warning; the pursuit's call then
  does nothing (PJ-T18b's STOPP 0, val 1). A second body that comes in
  takes nothing from the pursuit, and one that stood in the room stays at
  the room's start; a mark beside a slot that no longer holds the pursuit
  counts for nothing; a lame wolf follows nobody, so its fight goes on and
  the pair stands where the room says (DR11 (3)).
- **TestTheShooterInTheWarning** -- the wolf warns char1 in room2; char1
  attacks it in the warning and walks on inside the range: the wolf
  follows her as it follows a fight, arrives close and goes for her at
  once, no second warning (val 2); she steps back before the call, and it
  goes for her at once. A warning with no attack is still not followed
  (DR6 (3)), nor by a lame wolf; a second body left in the room is left.

The fixtures: `_Pursuit`'s and `_Edge`'s, with rooms 1-3 open as
`TestTheDistanceOnArrival` opens them, and an exit `back` from room2 to
room1, inside the range.

Red before green: against `13c8004` with the tests alone, the wolf's slot
still holds its pursuit when char1 is back, and no pursuit is set for the
shooter in the warning.

    evennia test --settings settings.py tests.test_creature_turn_back
"""

from unittest import mock

from evennia.utils.create import create_object

from world import creature_turn, distance, melee, timed_actions
from tests.test_creature_turn_edge import LAME, _Edge
from tests.test_creature_turn_prey import LINE
from tests.test_creature_turn_pursuit import _Pursuit
from tests.test_melee_beat import DIE, heard


class _Back:
    """Rooms 1-3 open, and `back` from room2 to room1, inside the range."""

    def open_and_back(self):
        # `tests.test_melee_step._open`'s two lines, as
        # `TestTheDistanceOnArrival` writes them, for the same reason.
        for room in (self.room1, self.room2, self.room3):
            room.attributes.remove(distance.ATTRIBUTE)
        self.back = create_object(type(self.exit), key="back", location=self.room2,
                                  destination=self.room1)
        self.addCleanup(lambda: self.back.pk and self.back.delete())

    def looked(self, room):
        """`room`'s look fired, the Initiative's die at 5, both heard."""
        with heard(self.char1, self.char2) as self.seen, \
                mock.patch(DIE, return_value=5):
            return self.fire_look(room)


class TestThePreyComesBack(_Back, _Pursuit):

    def setUp(self):
        super().setUp()
        self.open_and_back()

    def out_and_back(self):
        self.walk_out()
        self.pursuit = timed_actions.is_busy(self.wolf).marker
        self.assertEqual(len(self.pursuits()), 1)               # premise
        self.walk_out(exit_=self.back)
        self.assertIs(self.char1.location, self.room1)          # premise

    def test_the_tasks_red_the_prey_back_is_met_close_and_at_once(self):
        self.out_and_back()
        self.assertIsNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(distance.between(self.wolf, self.char1), distance.CLOSE)
        self.looked(self.room1)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertNotIn(LINE, self.seen[self.char1])

    def test_and_the_pursuits_call_then_does_nothing(self):
        self.out_and_back()
        self.looked(self.room1)
        fight = timed_actions.is_busy(self.wolf).marker
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, fight)

    def test_a_second_body_that_comes_in_takes_nothing(self):
        self.walk_out()
        pursuit = timed_actions.is_busy(self.wolf).marker
        with self.quiet():
            self.char2.move_to(self.room1, quiet=True)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, pursuit)
        self.assertEqual(distance.between(self.wolf, self.char2), distance.OPEN)

    def test_a_second_body_in_the_room_stays_at_the_rooms_start(self):
        self.char2.location = self.room1
        self.out_and_back()
        self.assertEqual(distance.between(self.wolf, self.char2), distance.OPEN)
        self.looked(self.room1)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertEqual(distance.between(self.wolf, self.char2), distance.OPEN)

    def test_a_mark_beside_another_slot_counts_for_nothing(self):
        self.walk_out()
        timed_actions.claim(self.wolf, timed_actions.is_busy(self.wolf).marker)
        walk = creature_turn._walk_home(self.wolf, creature_turn.HOME_WAIT)
        self.assertIsNotNone(walk)                              # premise
        self.walk_out(exit_=self.back)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, walk)
        self.assertEqual(distance.between(self.wolf, self.char1), distance.OPEN)

    def test_a_lame_wolf_follows_nobody_and_its_fight_goes_on(self):
        # DR11 (3): no pursuit, so nothing to give up; the pair stands at
        # the room's start, as today.
        with mock.patch(LAME, return_value=True):
            self.walk_out()
            self.assertEqual(self.pursuits(), [])               # premise
            self.walk_out(exit_=self.back)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.marker)
        self.assertEqual(distance.between(self.wolf, self.char1), distance.OPEN)


class TestTheShooterInTheWarning(_Back, _Edge):
    """The wolf followed char1 into room2; its fight claimed, it warns her."""

    def setUp(self):
        super().setUp()
        self.open_and_back()
        timed_actions.claim(self.wolf, self.fight)
        self.warning = creature_turn.warn(self.wolf, self.char1)
        self.assertIsNotNone(self.warning)                      # premise
        # A wolf that has never fought her: what it does with her at once
        # is the follow's, not an old fight's (`_met`).
        setattr(self.wolf.ndb, creature_turn._MET, None)

    def attack_the_wolf(self):
        with mock.patch(DIE, return_value=5):
            self.assertIsNotNone(melee.begin(self.char1, self.wolf))
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.warning)

    def test_the_tasks_red_the_shooter_who_walks_on_inside_is_followed(self):
        self.attack_the_wolf()
        self.walk_out(exit_=self.back)
        self.assertEqual(len(self.pursuits()), 2)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.pursuits()[-1][-1])

    def test_and_arrives_close_and_goes_for_her_at_once(self):
        self.attack_the_wolf()
        self.walk_out(exit_=self.back)
        self.fire_pursuit()
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(distance.between(self.wolf, self.char1), distance.CLOSE)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertNotIn(LINE, self.seen[self.char1])

    def test_she_steps_back_before_the_call_and_is_gone_for_at_once(self):
        self.attack_the_wolf()
        self.walk_out(exit_=self.back)
        self.walk_out(exit_=self.exit)                          # room1 to room2
        self.assertIsNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(distance.between(self.wolf, self.char1), distance.CLOSE)
        self.looked(self.room2)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertNotIn(LINE, self.seen[self.char1])

    def test_a_warning_with_no_attack_is_not_followed(self):
        self.walk_out(exit_=self.back)
        self.assertEqual(len(self.pursuits()), 1)               # setUp's alone
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.warning)

    def test_a_lame_wolf_does_not_follow(self):
        self.attack_the_wolf()
        with mock.patch(LAME, return_value=True):
            self.walk_out(exit_=self.back)
        self.assertEqual(len(self.pursuits()), 1)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.warning)

    def test_a_second_body_left_in_the_room_is_left(self):
        self.char2.location = self.room2
        self.attack_the_wolf()
        self.walk_out(exit_=self.back)
        self.assertEqual(len(self.pursuits()), 2)
        # char1's own lines as she walks reach char2; the wolf's do not.
        self.assertEqual([line for line in self.seen[self.char2] if "wolf" in line], [])
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.pursuits()[-1][-1])

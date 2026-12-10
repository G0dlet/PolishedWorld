"""
tests/test_creature_turn_edge.py

A creature that cannot reach its attacker goes home (Projectiles
Decomposition PJ-T17; Combat Design PJ6 (3), an addition to DR7 (4); DR6
(3), DR11 (3), DRD3). The task's first row is
tests/test_creature_turn_pursuit.py's `TestTheEdge`; the others are here.

- **TestTheWalk** -- the fight is given up with no line of its end, and
  the walk home at once is one quiet move, a teleport, of which no room
  hears a line.
- **TestWhoStays** -- a wolf with a second player in the room keeps its
  fight and turns to her at the beat's end, as before; a wolf at home, a
  lame wolf and a wolf with no temper keep their fight; an exit inside the
  range is followed, not walked home from; a wolf that only lost its prey
  to a death sets its walk with `HOME_WAIT`, as before.
- **TestTheWarning** -- a body that attacks the wolf while it warns, then
  steps out of the range, sends it home at once, though the body's own
  slot is interrupted by its walk before `left` is asked (PJ-T17's STOPP,
  val 1b); a body warned that attacked nothing leaves the warning standing.
- **TestThePursuitStands** -- a wolf that follows one body inside the range
  keeps its pursuit when another, which attacked it, steps out of the range
  (PJ-T17's STOPP 0, val 4): a pursuit's slot holds neither a fight nor a
  warning.

`_Edge`'s fixture: `_Pursuit`'s, the wolf followed char1 into room2 -- the
Game Trail of the game, inside the range -- whose exit `on` leads to room3,
outside it.

Red before green: against `3714add` with the tests alone, the walk's one
move and the warning's row fall -- the wolf stays in room2 with its fight
or its warning.

    evennia test --settings settings.py tests.test_creature_turn_edge
"""

from unittest import mock

from evennia.utils.create import create_object

from world import creature_turn, melee, timed_actions
from tests.test_creature_turn_pursuit import _Pursuit
from tests.test_melee_beat import DIE

LAME = "world.creature_wounds.is_lame"


class _Edge(_Pursuit):
    """The wolf followed char1 into room2 and fights her there."""

    def setUp(self):
        super().setUp()
        self.walk_out()
        self.fire_pursuit()
        self.fight = timed_actions.is_busy(self.wolf).marker
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)   # premise

    def exit_to(self, key, location, destination):
        exit_ = create_object(type(self.exit), key=key, location=location,
                              destination=destination)
        self.addCleanup(lambda: exit_.pk and exit_.delete())
        return exit_

    def beat_and_look(self):
        """The wolf's beat finds its target gone; room2's look fired."""
        with self.quiet():
            melee._beat(self.wolf, self.fight)
        self.assertIsNone(melee.intent_of(self.wolf))           # GONE
        self.fire_look(self.room2)

    def keeps_its_fight(self):
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertFalse(creature_turn.going_home(self.wolf))


class TestTheWalk(_Edge):

    def test_one_quiet_move_home_and_nothing_said(self):
        rooms = type(self.room2)
        with mock.patch.object(rooms, "msg_contents", autospec=True) as said:
            self.walk_out(exit_=self.on)
        self.assertNotIn(melee.STOPPED, [c.args[1] for c in said.call_args_list])
        with mock.patch.object(rooms, "msg_contents", autospec=True) as said, \
                mock.patch.object(self.wolf, "move_to",
                                  wraps=self.wolf.move_to) as moved:
            self.fire_latest()
        moved.assert_called_once_with(self.room1, quiet=True, move_type="teleport")
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual([c for c in said.call_args_list
                          if c.kwargs.get("from_obj") is self.wolf], [])


class TestWhoStays(_Edge):

    def test_a_second_player_in_the_room_is_turned_to(self):
        self.char2.location = self.room2
        self.walk_out(exit_=self.on)
        self.keeps_its_fight()
        self.beat_and_look()
        self.assertFalse(creature_turn.going_home(self.wolf))
        seconds, callback, wolf, prey, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback, prey),
                         (creature_turn.WARNING_WAIT, creature_turn._after_warning,
                          self.char2))

    def test_a_wolf_at_home_keeps_its_fight(self):
        away = self.exit_to("away", self.room1, self.room3)
        self.wolf.location = self.room1
        self.char1.location = self.room1
        self.walk_out(exit_=away)
        self.keeps_its_fight()

    def test_a_lame_wolf_keeps_its_fight_and_waits_as_before(self):
        with mock.patch(LAME, return_value=True):
            self.walk_out(exit_=self.on)
        self.keeps_its_fight()
        self.beat_and_look()
        seconds, callback, wolf, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback),
                         (creature_turn.HOME_WAIT, creature_turn._go_home))

    def test_a_wolf_with_no_temper_keeps_its_fight(self):
        self.wolf.temper = False
        self.walk_out(exit_=self.on)
        self.keeps_its_fight()

    def test_an_exit_inside_the_range_is_followed(self):
        back = self.exit_to("back", self.room2, self.room1)
        self.walk_out(exit_=back)
        self.assertEqual(len(self.pursuits()), 2)
        self.assertFalse(creature_turn.going_home(self.wolf))
        self.assertIs(timed_actions.is_busy(self.wolf).marker,
                      self.pursuits()[-1][-1])

    def test_a_prey_lost_to_a_death_leaves_the_wait_as_it_was(self):
        self.char1.move_to(self.room3, quiet=True, move_hooks=False)
        self.beat_and_look()
        self.assertTrue(creature_turn.going_home(self.wolf))
        seconds, callback, wolf, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback),
                         (creature_turn.HOME_WAIT, creature_turn._go_home))


class TestTheWarning(_Edge):
    """The wolf's fight claimed; it warns char1 in room2."""

    def setUp(self):
        super().setUp()
        timed_actions.claim(self.wolf, self.fight)
        self.warning = creature_turn.warn(self.wolf, self.char1)
        self.assertIsNotNone(self.warning)                      # premise

    def attack_the_wolf(self):
        with mock.patch(DIE, return_value=5):
            self.assertIsNotNone(melee.begin(self.char1, self.wolf))
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.warning)

    def test_an_attacker_in_the_warning_sends_it_home_at_once(self):
        self.attack_the_wolf()
        self.walk_out(exit_=self.on)
        self.assertTrue(creature_turn.going_home(self.wolf))
        seconds, callback, wolf, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback), (0, creature_turn._go_home))

    def test_a_body_warned_that_attacked_nothing_leaves_the_warning(self):
        self.walk_out(exit_=self.on)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, self.warning)
        self.assertFalse(creature_turn.going_home(self.wolf))


class TestThePursuitStands(_Edge):

    def test_a_pursuit_is_kept_when_another_attacker_steps_out(self):
        back = self.exit_to("back", self.room2, self.room1)
        self.char2.location = self.room2
        self.walk_out(exit_=back)                               # char1, inside
        pursuit = self.pursuits()[-1][-1]
        self.assertIs(timed_actions.is_busy(self.wolf).marker, pursuit)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char2, self.wolf)
        self.walk_out(body=self.char2, exit_=self.on)
        self.assertIs(timed_actions.is_busy(self.wolf).marker, pursuit)
        self.assertFalse(creature_turn.going_home(self.wolf))

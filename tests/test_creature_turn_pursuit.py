"""
tests/test_creature_turn_pursuit.py

Pursuit inside the range (Dangerous Rooms Decomposition DR-T18; Combat
Design DR3, DR6 (3), DR7 (1)-(4), SR3, HV7, ML6 (3), DRD3, DRD8 (2)):

- **TestThePursuitBegins** -- the prey walks out through an exit and the
  wolf whose fight names it gives the fight up with nothing said and takes
  the slot with a pursuit one of its beats long; two wolves each take one;
  a warning, a teleport, a destination outside the range or in a haven, a
  creature whose home has no range, and an item ask for none.
- **TestTheArrival** -- one beat later the wolf walks through the same exit
  as a traverse (SR3's free blows), the room left told; it goes for its
  prey at once with a new Initiative and no warning, the walk home its
  arrival set ended; two wolves arrive and fight.
- **TestTheSecondRead** -- at the call everything is read again: the prey
  gone on, or back, the room beyond become a haven, the wolf fallen, or
  felled by a free blow on its way out, each leaves it where it was.
- **TestTheEdge** -- past the range the wolf stops: its fight ends at the
  next beat, the room told, and the look sets its walk home, which takes it
  home after its wait.
- **TestTheHook** -- `Room.at_object_leave` asks for a body and hands the
  exit; a fault is logged and the walk is made.

`_Pursuit`'s fixture: DR-T17's -- the wolf the prototype's in room1, its
home, flagged; char1 walked in, warned and fought -- with room1 and room2
carrying the range `woods`, and room3 beyond room2 by `on`, outside it.
char2 waits in room3. The slot's, the beat's and the look's `delay`
patched and each call fired by hand; the free blows' exchange a quiet
miss.

Red before green: against `d13e93b` the prey walks out, the wolf's call
falls due, and it is still in room1 -- the task's red; the module's new
names are missing.

    evennia test --settings settings.py tests.test_creature_turn_pursuit
"""

from contextlib import contextmanager
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from world import creature_turn, melee, timed_actions
from tests.test_creature_turn_attack import _Attack, _quiet
from tests.test_creature_turn_flight import TRACE
from tests.test_creature_turn_look import OBJECT, SPAWN_FLAG
from tests.test_creature_turn_prey import LINE
from tests.test_melee_beat import DIE, heard

RANGE = ("woods", "creature_range")
STOPPED = "The wolf stops fighting."
BEGUN = "The wolf goes for you."


class _Pursuit(_Attack):
    """The wolf fights char1 in room1; room1 and room2 in its range."""

    def setUp(self):
        super().setUp()
        self.room1.tags.add(*SPAWN_FLAG)
        for room in (self.room1, self.room2):
            room.tags.add(*RANGE)
        # Room3 is left to the test's rollback: a character in it would be
        # saved on its deletion, after its account is gone.
        self.room3 = create_object(type(self.room1), key="Room3")
        self.on = create_object(type(self.exit), key="on", location=self.room2,
                                destination=self.room3)
        self.addCleanup(lambda: self.on.pk and self.on.delete())
        self.char2.location = self.room3
        self.marker = self.fighting()

    @contextmanager
    def quiet(self):
        """Every free blow a quiet miss, the Initiative's die at 5."""
        with mock.patch("world.melee.exchange",
                        return_value=melee.Exchange(**_quiet())), \
                mock.patch(DIE, return_value=5), \
                heard(self.char1, self.char2) as self.seen:
            yield

    def walk_out(self, body=None, exit_=None):
        """`body` walks through `exit_` (room1's `out`), as an exit moves it."""
        body = body or self.char1
        exit_ = exit_ or self.exit
        with self.quiet():
            moved = body.move_to(exit_.destination, move_type="traverse",
                                 exit_obj=exit_)
        self.assertTrue(moved)                                  # premise

    def pursuits(self, wolf=None):
        """The pursuits set: (seconds, _pursue, wolf, prey, exit, marker)."""
        return [c for c in self.flight_calls(wolf or self.wolf)
                if c[1] is getattr(creature_turn, "_pursue", None)]

    def fire_latest(self, wolf=None):
        """The last call the slot set for the wolf, fired as it falls due."""
        seconds, callback, *args = self.flight_calls(wolf or self.wolf)[-1]
        with self.quiet():
            return callback(*args)

    def looks(self, room):
        return len(self.look_calls(room))

    def fire_pursuit(self, wolf=None):
        seconds, callback, *args = self.pursuits(wolf)[-1]
        with self.quiet():
            return callback(*args)

    def another_wolf(self):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room1
        wolf.home = self.room1
        with mock.patch(DIE, return_value=5):
            self.assertIsNotNone(creature_turn._engage(wolf, self.char1))
        return wolf


class TestThePursuitBegins(_Pursuit):

    def test_the_prey_walks_out_and_the_wolf_follows_a_beat_later(self):
        # The task's red: before DR-T18 the wolf's call falls due in room1.
        self.walk_out()
        self.fire_latest()
        self.assertIs(self.wolf.location, self.room2)

    def test_the_slot_holds_a_pursuit_one_beat_long(self):
        self.walk_out()
        record = timed_actions.is_busy(self.wolf)
        self.assertEqual((record.key, record.label),
                         (creature_turn.PURSUE, creature_turn.FOLLOWING))
        [(seconds, callback, wolf, prey, exit_, marker)] = self.pursuits()
        self.assertEqual(seconds, melee.beat_seconds(self.wolf))
        self.assertEqual(seconds, 2.5)                          # the wolf's pool of 2
        self.assertEqual((prey, exit_, marker), (self.char1, self.exit, record.marker))

    def test_the_fight_is_given_up_with_nothing_said(self):
        self.walk_out()
        self.assertIsNone(melee.intent_of(self.wolf))
        self.assertNotIn(STOPPED, self.seen[self.char1])
        looks = self.looks(self.room1)
        with heard(self.char1) as seen:
            melee._beat(self.wolf, self.marker)                 # the old call
        self.assertEqual(seen[self.char1], [])
        self.assertEqual(self.looks(self.room1), looks)

    def test_two_wolves_each_follow_and_fight(self):
        other = self.another_wolf()
        self.walk_out()
        self.assertEqual(len(self.pursuits()), 1)
        self.assertEqual(len(self.pursuits(other)), 1)
        self.fire_pursuit()
        self.fire_pursuit(other)
        for wolf in (self.wolf, other):
            with self.subTest(wolf=wolf.dbref):
                self.assertIs(wolf.location, self.room2)
                self.assertIs(melee.intent_of(wolf).target, self.char1)

    def test_a_warning_is_not_followed(self):
        timed_actions.claim(self.wolf, self.marker)
        self.char1.location = self.room3
        self.walk_in(self.char2)                                # never met
        self.look()
        self.assertEqual(timed_actions.is_busy(self.wolf).label,
                         creature_turn.WATCHING)                # premise
        self.walk_out(self.char2)
        self.assertEqual(self.pursuits(), [])
        self.assertEqual(timed_actions.is_busy(self.wolf).label, creature_turn.WATCHING)

    def test_a_teleport_is_not_followed(self):
        with self.quiet():
            self.char1.move_to(self.room2, move_type="teleport")
        self.assertEqual(self.pursuits(), [])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_a_destination_outside_the_range_is_not_followed(self):
        self.room2.tags.remove(*RANGE)
        self.walk_out()
        self.assertEqual(self.pursuits(), [])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_a_haven_is_never_followed_into(self):
        self.room2.db.is_haven = True
        self.walk_out()
        self.assertEqual(self.pursuits(), [])

    def test_a_creature_whose_home_has_no_range_does_not_follow(self):
        self.wolf.home = self.room3
        self.walk_out()
        self.assertEqual(self.pursuits(), [])
        self.assertEqual(creature_turn.range_of(self.wolf), set())

    def test_the_range_is_read_from_the_home(self):
        self.assertEqual(creature_turn.range_of(self.wolf), {"woods"})
        self.wolf.home = None
        self.assertEqual(creature_turn.range_of(self.wolf), set())


class TestTheArrival(_Pursuit):

    def setUp(self):
        super().setUp()
        self.walk_out()

    def test_the_wolf_goes_for_its_prey_at_once(self):
        self.assertIsNotNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room2)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertIn(BEGUN, self.seen[self.char1])

    def test_with_a_new_initiative(self):
        self.fire_pursuit()
        seconds, callback, wolf, marker = [c for c in self.flight_calls(self.wolf)
                                           if c[1] is melee._beat][-1]
        with mock.patch(DIE, return_value=5):
            self.assertEqual(seconds, melee.opening_wait(self.wolf))
        self.assertIsNot(marker, self.marker)

    def test_and_no_second_warning(self):
        self.fire_pursuit()
        self.assertNotIn(LINE, self.seen[self.char1])
        with heard(self.char1) as seen:
            self.fire_look(self.room2)                          # the arrival's look
        self.assertNotIn(LINE, seen[self.char1])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_the_walk_home_its_arrival_set_is_ended(self):
        self.fire_pursuit()
        self.assertFalse(creature_turn.going_home(self.wolf))
        self.assertIn(creature_turn._go_home,
                      [c[1] for c in self.flight_calls(self.wolf)])  # premise: it was set

    def test_through_the_same_exit_as_a_traverse(self):
        with mock.patch("world.melee.disengage", return_value=True) as disengage:
            self.fire_pursuit()
        disengage.assert_called_once_with(self.wolf)

    def test_the_room_left_is_told(self):
        self.char2.location = self.room1
        self.fire_pursuit()
        self.assertEqual(self.seen[self.char2], [
            f"The wolf goes out after {self.char1.name_in_sentence(self.char2)}."])


class TestTheSecondRead(_Pursuit):

    def setUp(self):
        super().setUp()
        self.walk_out()

    def stays(self):
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)
        self.assertIsNone(melee.intent_of(self.wolf))

    def test_the_prey_gone_on_before_the_wolf_arrives(self):
        self.char1.location = self.room3
        looks = self.looks(self.room1)
        self.stays()
        self.assertEqual(self.looks(self.room1), looks + 1)

    def test_the_prey_back_in_the_room_is_attacked_at_once(self):
        self.char1.location = self.room1
        self.stays()
        with heard(self.char1) as seen, mock.patch(DIE, return_value=5):
            self.fire_look(self.room1)
        self.assertNotIn(LINE, seen[self.char1])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_the_room_beyond_now_a_haven(self):
        self.room2.db.is_haven = True
        self.stays()

    def test_a_fallen_wolf_stays(self):
        with mock.patch.object(type(self.wolf), "is_helpless", return_value=True):
            self.stays()

    def test_a_wolf_felled_by_a_free_blow_stays(self):
        with mock.patch("world.melee.disengage", return_value=False):
            self.stays()

    def test_a_stale_call_does_nothing(self):
        seconds, callback, *args = self.pursuits()[-1]
        timed_actions.claim(self.wolf, args[-1])
        looks = self.looks(self.room1)
        with self.quiet():
            self.assertIsNone(callback(*args))
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(self.looks(self.room1), looks)


class TestTheEdge(_Pursuit):
    """The wolf followed into room2; char1 walks on to room3, outside."""

    def setUp(self):
        super().setUp()
        self.walk_out()
        self.fire_pursuit()
        self.fight = timed_actions.is_busy(self.wolf).marker
        self.walk_out(exit_=self.on)

    def test_the_wolf_stops_at_the_edge(self):
        self.assertEqual(len(self.pursuits()), 1)               # the first alone
        self.assertIs(self.wolf.location, self.room2)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        with self.quiet():
            melee._beat(self.wolf, self.fight)
        self.assertIsNone(melee.intent_of(self.wolf))           # GONE

    def test_the_look_sets_its_walk_home(self):
        with self.quiet():
            melee._beat(self.wolf, self.fight)
        self.fire_look(self.room2)
        self.assertTrue(creature_turn.going_home(self.wolf))
        seconds, callback, wolf, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback),
                         (creature_turn.HOME_WAIT, creature_turn._go_home))

    def test_and_after_its_wait_it_is_home(self):
        with self.quiet():
            melee._beat(self.wolf, self.fight)
        self.fire_look(self.room2)
        self.fire_latest()
        self.assertIs(self.wolf.location, self.room1)

    def test_a_wolf_at_home_that_finds_nobody_sets_no_walk(self):
        self.wolf.location = self.room1
        timed_actions.claim(self.wolf, self.fight)
        creature_turn.look_about_soon(self.room1)
        self.fire_look(self.room1)
        self.assertIsNone(timed_actions.is_busy(self.wolf))


class TestTheHook(_Pursuit):

    def test_a_body_leaving_hands_its_exit(self):
        with mock.patch("world.creature_turn.left") as left:
            self.walk_out()
        left.assert_called_once_with(self.char1, self.room1, self.exit)

    def test_an_item_asks_nothing(self):
        item = create_object(OBJECT, key="pebble", location=self.room1)
        self.addCleanup(lambda: item.pk and item.delete())
        with mock.patch("world.creature_turn.left") as left:
            item.move_to(self.char1, quiet=True)
        left.assert_not_called()

    def test_a_fault_is_logged_and_the_walk_is_made(self):
        with mock.patch("world.creature_turn._inside", side_effect=RuntimeError("boom"),
                        create=True), \
                mock.patch(TRACE) as trace:
            self.walk_out()
        trace.assert_called()
        self.assertIs(self.char1.location, self.room2)

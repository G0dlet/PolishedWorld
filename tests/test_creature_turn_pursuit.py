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
  as a traverse (SR3's free blows), the room left told and the room it
  comes to; it goes for its
  prey at once with a new Initiative and no warning, the walk home its
  arrival set ended; two wolves arrive and fight.
- **TestTheSecondRead** -- at the call everything is read again: the prey
  gone on, or back, the room beyond become a haven, the wolf fallen, or
  felled by a free blow on its way out, each leaves it where it was.
- **TestTheDistanceOnArrival** -- the rooms open (Projectiles PJ-T16,
  PJ6 (2)): the wolf that arrives stands close to the prey it followed and
  at the room's start to a second body waiting there; a wolf that stays --
  felled on its way out, or the prey gone on or back -- has no row
  written; and the prey that walks on from the wolf arrived close is bitten
  free (PJ6 (4), PJ-T15).
- **TestTheEdge** -- past the range the wolf goes home at once
  (Projectiles PJ-T17, PJ6 (3)): as char1 steps on out of the range its
  fight is given up, nothing said, and its slot holds the walk home with no
  wait, which takes it home in one move; a wolf at home that finds nobody
  sets no walk. Until PJ-T17 its fight ended at the next beat and the look
  set the walk with `HOME_WAIT`. The task's other rows are in
  tests/test_creature_turn_edge.py.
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
names are missing. PJ-T16's, against `4615103` with the tests alone: the
wolf follows char1 into an open room2 and stands open to her. PJ-T17's,
against `3714add` with the tests alone: char1 steps on out of the range
and the wolf's slot still holds its fight.

    evennia test --settings settings.py tests.test_creature_turn_pursuit
"""

from contextlib import contextmanager
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from world import creature_turn, distance, fight, timed_actions
from tests.test_creature_turn_attack import _Attack, _quiet
from tests.test_creature_turn_flight import TRACE
from tests.test_creature_turn_look import OBJECT, SPAWN_FLAG
from tests.test_creature_turn_prey import LINE
from tests.test_fight_beat import DIE, heard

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
        with mock.patch("world.fight.exchange",
                        return_value=fight.Exchange(**_quiet())), \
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
        self.assertEqual(seconds, fight.beat_seconds(self.wolf))
        self.assertEqual(seconds, 2.5)                          # the wolf's pool of 2
        self.assertEqual((prey, exit_, marker), (self.char1, self.exit, record.marker))

    def test_the_fight_is_given_up_with_nothing_said(self):
        self.walk_out()
        self.assertIsNone(fight.intent_of(self.wolf))
        self.assertNotIn(STOPPED, self.seen[self.char1])
        looks = self.looks(self.room1)
        with heard(self.char1) as seen:
            fight._beat(self.wolf, self.marker)                 # the old call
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
                self.assertIs(fight.intent_of(wolf).target, self.char1)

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
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)

    def test_a_destination_outside_the_range_is_not_followed(self):
        self.room2.tags.remove(*RANGE)
        self.walk_out()
        self.assertEqual(self.pursuits(), [])
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)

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
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)
        self.assertIn(BEGUN, self.seen[self.char1])

    def test_with_a_new_initiative(self):
        self.fire_pursuit()
        seconds, callback, wolf, marker = [c for c in self.flight_calls(self.wolf)
                                           if c[1] is fight._beat][-1]
        with mock.patch(DIE, return_value=5):
            self.assertEqual(seconds, fight.opening_wait(self.wolf))
        self.assertIsNot(marker, self.marker)

    def test_and_no_second_warning(self):
        self.fire_pursuit()
        self.assertNotIn(LINE, self.seen[self.char1])
        with heard(self.char1) as seen:
            self.fire_look(self.room2)                          # the arrival's look
        self.assertNotIn(LINE, seen[self.char1])
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)

    def test_the_walk_home_its_arrival_set_is_ended(self):
        self.fire_pursuit()
        self.assertFalse(creature_turn.going_home(self.wolf))
        self.assertIn(creature_turn._go_home,
                      [c[1] for c in self.flight_calls(self.wolf)])  # premise: it was set

    def test_through_the_same_exit_as_a_traverse(self):
        with mock.patch("world.fight.disengage", return_value=True) as disengage:
            self.fire_pursuit()
        disengage.assert_called_once_with(self.wolf)

    def test_the_room_left_is_told(self):
        self.char2.location = self.room1
        self.fire_pursuit()
        self.assertEqual(self.seen[self.char2], [
            f"The wolf goes out after {self.char1.name_in_sentence(self.char2)}."])

    def test_its_prey_reads_it_come_in_before_it_goes_for_them(self):
        self.fire_pursuit()
        lines = [line for line in self.seen[self.char1] if "wolf" in line]
        self.assertEqual(lines, ["The wolf comes in after you.", BEGUN])

    def test_who_waits_in_the_room_reads_whom_it_follows(self):
        # Projectiles PJ-T26a, P3: an archer waiting in the room beyond read
        # nothing of the wolf until it went for someone.
        self.char2.location = self.room2
        self.fire_pursuit()
        prey = self.char1.name_in_sentence(self.char2)
        self.assertEqual(self.seen[self.char2], [
            f"The wolf comes in after {prey}.", f"The wolf goes for {prey}."])


class TestTheSecondRead(_Pursuit):

    def setUp(self):
        super().setUp()
        self.walk_out()

    def stays(self):
        self.assertIsNone(self.fire_pursuit())
        for body in (self.char1, self.char2):
            self.assertEqual([line for line in self.seen[body] if "comes in" in line], [])
        self.assertIs(self.wolf.location, self.room1)
        self.assertIsNone(fight.intent_of(self.wolf))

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
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)

    def test_the_room_beyond_now_a_haven(self):
        self.room2.db.is_haven = True
        self.stays()

    def test_a_fallen_wolf_stays(self):
        with mock.patch.object(type(self.wolf), "is_helpless", return_value=True):
            self.stays()

    def test_a_wolf_felled_by_a_free_blow_stays(self):
        with mock.patch("world.fight.disengage", return_value=False):
            self.stays()

    def test_a_stale_call_does_nothing(self):
        seconds, callback, *args = self.pursuits()[-1]
        timed_actions.claim(self.wolf, args[-1])
        looks = self.looks(self.room1)
        with self.quiet():
            self.assertIsNone(callback(*args))
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(self.looks(self.room1), looks)


class TestTheDistanceOnArrival(_Pursuit):
    """
    Rooms 1-3 open; char1 has walked out into room2, and char2 waits there
    (PJ-T16, PJ6 (2)).
    """

    def setUp(self):
        super().setUp()
        # `tests.test_fight_step._open`'s two lines: that module reaches this
        # one through `tests.test_fight_prone`, so it cannot be imported here.
        for room in (self.room1, self.room2, self.room3):
            room.attributes.remove(distance.ATTRIBUTE)
        self.char2.location = self.room2
        self.walk_out()

    def no_row(self, *rooms):
        """No room holds a row for the wolf and char1."""
        key = frozenset((self.wolf.id, self.char1.id))
        for room in rooms:
            table = getattr(room.ndb, distance._TABLE, None) or {}
            self.assertNotIn(key, table)

    def test_the_tasks_red_the_wolf_arrives_close_to_its_prey(self):
        self.assertEqual(distance.between(self.wolf, self.char1),
                         None)                                  # premise: two rooms
        self.fire_pursuit()
        self.assertIs(self.wolf.location, self.room2)           # premise
        self.assertEqual(distance.start(self.room2), distance.OPEN)  # premise
        self.assertEqual(distance.between(self.wolf, self.char1), distance.CLOSE)

    def test_and_at_the_rooms_start_to_a_second_body(self):
        self.fire_pursuit()
        self.assertEqual(distance.between(self.wolf, self.char2), distance.OPEN)
        self.assertEqual(distance.between(self.char1, self.char2), distance.OPEN)

    def test_close_to_the_prey_it_followed_though_another_is_chosen(self):
        # Whom the wolf goes for is chosen after the row (DR5); the row is
        # the prey's it followed, and the other stands where the room says.
        with mock.patch("world.creature_turn.choose_prey",
                        return_value=self.char2) as choose:
            self.fire_pursuit()
        choose.assert_called_once_with(self.wolf, kept=self.char1)  # premise
        self.assertEqual(distance.between(self.wolf, self.char1), distance.CLOSE)
        self.assertEqual(distance.between(self.wolf, self.char2), distance.OPEN)

    def test_a_pursuit_that_does_not_arrive_writes_nothing(self):
        with mock.patch("world.fight.disengage", return_value=False):
            self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)           # premise
        self.no_row(self.room1, self.room2)

    def test_a_prey_gone_on_writes_nothing(self):
        self.char1.location = self.room3
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)           # premise
        self.no_row(self.room1, self.room2, self.room3)

    def test_a_prey_come_back_stands_at_the_rooms_start(self):
        # A return with no hook, as a `py` move makes it: `came_in` is not
        # asked, so the call finds her back and writes nothing. A return
        # through an exit is met close as she comes in (Projectiles
        # PJ-T18b; tests/test_creature_turn_back.py).
        self.char1.location = self.room1
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)           # premise
        self.assertEqual(distance.between(self.wolf, self.char1), distance.OPEN)

    def test_the_prey_that_walks_on_is_bitten_free(self):
        # PJ6 (2) with (4): no shot for whoever runs inside the range.
        self.fire_pursuit()
        with mock.patch("world.fight.exchange",
                        return_value=fight.Exchange(**_quiet())) as exchange, \
                mock.patch(DIE, return_value=5):
            moved = self.char1.move_to(self.room3, move_type="traverse",
                                       exit_obj=self.on)
        self.assertTrue(moved)                                  # premise
        exchange.assert_called_once_with(self.wolf, self.char1)


class TestTheEdge(_Pursuit):
    """The wolf followed into room2; char1 steps on to room3, outside."""

    def setUp(self):
        super().setUp()
        self.walk_out()
        self.fire_pursuit()
        self.fight = timed_actions.is_busy(self.wolf).marker

    def test_the_wolf_gives_its_fight_up_and_walks_home_with_no_wait(self):
        self.walk_out(exit_=self.on)
        self.assertEqual(len(self.pursuits()), 1)               # the first alone
        self.assertIs(self.wolf.location, self.room2)
        self.assertIsNone(fight.intent_of(self.wolf))
        self.assertTrue(creature_turn.going_home(self.wolf))
        seconds, callback, wolf, marker = self.flight_calls(self.wolf)[-1]
        self.assertEqual((seconds, callback), (0, creature_turn._go_home))

    def test_and_at_the_call_it_is_home(self):
        self.walk_out(exit_=self.on)
        self.fire_latest()
        self.assertIs(self.wolf.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.wolf))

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

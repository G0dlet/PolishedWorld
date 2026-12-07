"""
The prone state (Dangerous Rooms Decomposition §9, DR-T20; DR10 (1)-(4),
DRD7 (3)): a body can lie -- a stamp that expires by being read, the book's
three effects, and getting up by itself for a Combat Action.

- **TestTheStamp** -- `fall` writes `ndb.melee_prone_until`, nothing in
  `db`; `lies` before the time and not at it, and nothing cleaned after;
  one beat of the body's own, a source's `extra` beats more, a round for a
  body with no pool; the later time wins.
- **TestTheCombatAction** -- one taken at the fall, `extra` more, never
  below 0, and again at a fall while lying.
- **TestTheRows** -- +20 to whoever strikes a body that lies and -20 to its
  defence, -20 to its own attack; both lying; a rabbit on either side; the
  rows gone at the stamp's time.
- **TestTheDefence** -- no Evade for a body that lies: unarmed it is NONE
  and spends nothing, a rabbit too; with an item it parries, at -20.
- **TestTheWalk** -- a character that lies does not walk out, is told
  `STILL_DOWN` once and takes no free blow; a teleport and a death move it;
  after its time it walks. A creature that lies does not walk out, and a
  teleport moves it.
- **TestThePursuit** -- a wolf that lies does not follow, and its room
  looks about (DR-T17's fixture).
- **TestTheWalkHome** -- a rabbit that lies when its walk falls due stays,
  and takes the slot again with a whole walk (DR-T14's fixture).
- **TestTheLines** -- the fall to the whole room, once while lying; getting
  up at the stamp's time, not for a later fall's earlier call, a helpless
  body or a deleted one; a read says nothing.
- **TestTheLook** -- one line for a character that lies, and none for one
  that lies senseless; a rabbit's line after its hurt line, none beside
  OUT, and STANDING's giving way.

Only `world.melee._now` moves the clock; `world.melee.delay` keeps the
getting up's call for the test to fire, and `world.creature_turn.delay` the
rooms' looks. char1 and char2 have a pool of 2 (a beat of 2.5 s), the
rabbit of 4 (1.25 s).

Red before green: against `08c3a42`'s code the module cannot be imported
-- `melee.fall` is missing. The task's own red is `modifiers` for a body
the stamp says lies, written first.

    evennia test --settings settings.py tests.test_melee_prone
"""

from unittest import mock

from typeclasses.characters import capital
from world import creature_turn, creature_wounds, melee, timed_actions
from world.melee import (
    NONE, PARRY, PRONE_BONUS, PRONE_PENALTY, ROUND_SECONDS, Modifiers, modifiers)
from tests.test_creature_turn_home import _Home
from tests.test_creature_turn_pursuit import _Pursuit
from tests.test_melee_beat import _Beat, heard
from tests.test_melee_exchange import START

CHAR_BEAT = ROUND_SECONDS / 2       # a fresh character's pool of 2
RABBIT_BEAT = ROUND_SECONDS / 4     # the rabbit's pool of 4


class _Prone(_Beat):
    """char1, char2 and a rabbit in room1; the getting up's calls kept."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch("world.creature_turn.delay")
        self.look_delay = patcher.start()
        self.addCleanup(patcher.stop)
        for room in (self.room1, self.room2):
            room.nattributes.remove("creature_look_pending")

    def risings(self, body):
        """The calls `fall` set for `body`: (seconds, _got_up, body, until)."""
        return [c.args for c in self.delay.call_args_list
                if len(c.args) > 2 and c.args[1] is melee._got_up and c.args[2] is body]

    def stamp(self, body):
        return body.ndb.melee_prone_until


class TestTheStamp(_Prone):

    def test_it_is_in_ndb_and_nothing_in_db(self):
        melee.fall(self.char2)
        self.assertEqual(self.stamp(self.char2), START + CHAR_BEAT)
        self.assertFalse(self.char2.attributes.has("melee_prone_until"))
        self.assertTrue(melee.lies(self.char2))

    def test_it_lies_before_its_time_and_not_at_it(self):
        melee.fall(self.char2)
        self.now = START + CHAR_BEAT - 0.01
        self.assertTrue(melee.lies(self.char2))
        self.now = START + CHAR_BEAT
        self.assertFalse(melee.lies(self.char2))

    def test_nothing_is_cleaned_when_it_is_read_after(self):
        melee.fall(self.char2)
        self.now = START + 60
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual(self.stamp(self.char2), START + CHAR_BEAT)

    def test_a_body_never_laid_down_does_not_lie(self):
        self.assertFalse(melee.lies(self.char2))
        self.assertFalse(melee.lies(self.target))

    def test_one_beat_of_its_own(self):
        self.assertEqual(melee.fall(self.target), START + RABBIT_BEAT)
        self.assertEqual(self.stamp(self.target), START + RABBIT_BEAT)

    def test_a_source_that_forfeits_adds_as_many_beats(self):
        melee.fall(self.char2, extra=2)
        self.assertEqual(self.stamp(self.char2), START + 3 * CHAR_BEAT)

    def test_a_body_with_no_pool_lies_a_round_and_gets_up(self):
        with mock.patch.object(self.char2, "combat_actions_max", return_value=0):
            self.assertIsNone(melee.beat_seconds(self.char2))      # premise
            melee.fall(self.char2, extra=1)
            self.assertEqual(self.stamp(self.char2), START + 2 * ROUND_SECONDS)
            self.now = START + 2 * ROUND_SECONDS
            self.assertFalse(melee.lies(self.char2))

    def test_the_later_time_wins(self):
        melee.fall(self.char2, extra=2)
        self.assertEqual(melee.fall(self.char2), START + 3 * CHAR_BEAT)
        self.assertEqual(self.stamp(self.char2), START + 3 * CHAR_BEAT)

    def test_a_later_fall_moves_it(self):
        melee.fall(self.char2)
        self.now = START + 1
        melee.fall(self.char2)
        self.assertEqual(self.stamp(self.char2), START + 1 + CHAR_BEAT)


class TestTheCombatAction(_Prone):

    def test_one_is_taken_at_the_fall(self):
        melee.fall(self.char2)
        self.assertEqual(melee.actions_left(self.char2), 1)

    def test_a_source_that_forfeits_takes_as_many_more(self):
        melee.fall(self.target, extra=2)
        self.assertEqual(melee.actions_left(self.target), 1)

    def test_never_below_nothing(self):
        self.drain(self.char2)
        melee.fall(self.char2, extra=3)
        self.assertEqual(melee.actions_left(self.char2), 0)
        self.assertTrue(melee.lies(self.char2))

    def test_a_fall_while_lying_takes_another(self):
        melee.fall(self.char2)
        melee.fall(self.char2)
        self.assertEqual(melee.actions_left(self.char2), 0)


class TestTheRows(_Prone):

    def test_a_body_that_lies_is_struck_at_plus_twenty_and_defends_at_minus(self):
        # The task's red: before DR-T20 nothing lies, and the rows are three.
        melee.fall(self.char2)
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(PRONE_BONUS, PRONE_PENALTY, False))
        self.assertEqual((PRONE_BONUS, PRONE_PENALTY), (20, -20))

    def test_a_body_that_lies_attacks_at_minus_twenty(self):
        melee.fall(self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, None), Modifiers(-20, 0, False))

    def test_both_lying(self):
        melee.fall(self.char1)
        melee.fall(self.char2)
        self.assertEqual(modifiers(self.char1, self.char2, None), Modifiers(0, -20, False))

    def test_a_rabbit_that_lies_on_either_side(self):
        melee.fall(self.target)
        self.assertEqual(modifiers(self.char1, self.target, None), Modifiers(20, -20, False))
        self.assertEqual(modifiers(self.target, self.char1, None), Modifiers(-20, 0, False))

    def test_the_rows_are_gone_at_its_time(self):
        melee.fall(self.char1)
        melee.fall(self.char2)
        self.now = START + CHAR_BEAT
        self.assertEqual(modifiers(self.char1, self.char2, None), Modifiers(0, 0, False))


class TestTheDefence(_Prone):

    def test_no_evade_for_a_body_that_lies_and_nothing_spent(self):
        self.hold(self.char1, "club")
        melee.fall(self.char2)
        left = melee.actions_left(self.char2)
        record = self.strike(d100=(95,))
        self.assertEqual(record.defence, NONE)
        self.assertEqual(self.d100.call_count, 1)
        self.assertEqual(melee.actions_left(self.char2), left)

    def test_a_rabbit_that_lies_is_undefended(self):
        self.target.evade = 60
        melee.fall(self.target)
        record = self.strike(defender=self.target, d100=(95,))
        self.assertEqual(record.defence, NONE)

    def test_with_an_item_it_parries_at_minus_twenty(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "club")
        melee.fall(self.char2)
        record = self.strike(d100=(95, 95))
        self.assertEqual(record.defence, PARRY)
        self.assertEqual(record.modifiers, Modifiers(20, -20, False))
        self.assertEqual(melee.actions_left(self.char2), 0)

    def test_after_its_time_it_evades_again(self):
        self.hold(self.char1, "club")
        melee.fall(self.char2)
        self.now = START + CHAR_BEAT
        record = self.strike(d100=(95, 95))
        self.assertEqual(record.defence, melee.EVADE)


class TestTheWalk(_Prone):

    def setUp(self):
        super().setUp()
        self.exit = self.room1.exits[0]                         # `out`, to room2

    def traverse(self, body):
        with heard(body) as self.seen, \
                mock.patch("world.melee.disengage", wraps=melee.disengage) as self.free:
            self.exit.at_traverse(body, self.exit.destination)

    def test_a_character_that_lies_does_not_walk_out(self):
        melee.fall(self.char1)
        self.traverse(self.char1)
        self.assertIs(self.char1.location, self.room1)

    def test_it_is_told_once_and_takes_no_free_blow(self):
        melee.fall(self.char1)
        self.traverse(self.char1)
        self.assertEqual(self.seen[self.char1], [melee.STILL_DOWN])
        self.free.assert_not_called()

    def test_a_teleport_moves_it(self):
        melee.fall(self.char1)
        self.assertTrue(self.char1.move_to(self.room2, move_type="teleport"))
        self.assertIs(self.char1.location, self.room2)

    def test_a_death_moves_it(self):
        melee.fall(self.char1)
        self.char1.at_character_death()
        self.assertIs(self.char1.location, self.room2)

    def test_after_its_time_it_walks(self):
        melee.fall(self.char1)
        self.now = START + CHAR_BEAT
        self.traverse(self.char1)
        self.assertIs(self.char1.location, self.room2)

    def test_a_creature_that_lies_does_not_walk_out(self):
        melee.fall(self.target)
        self.assertFalse(self.target.move_to(self.room2, move_type="traverse",
                                             exit_obj=self.exit))
        self.assertIs(self.target.location, self.room1)

    def test_a_teleport_moves_a_creature_that_lies(self):
        melee.fall(self.target)
        self.assertTrue(self.target.move_to(self.room2, move_type="teleport"))
        self.assertIs(self.target.location, self.room2)


class TestThePursuit(_Pursuit):
    """DR-T17's fixture: char1 walked out of room1, and the wolf would follow."""

    def setUp(self):
        super().setUp()
        self.walk_out()

    def test_a_wolf_that_lies_does_not_follow_and_its_room_looks(self):
        melee.fall(self.wolf)
        looks = self.looks(self.room1)
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(self.looks(self.room1), looks + 1)


class TestTheWalkHome(_Home):
    """DR-T14's fixture: the rabbit fled to room2, home in room1."""

    def setUp(self):
        super().setUp()
        self.flee()

    def test_a_creature_that_lies_stays_and_walks_again(self):
        melee.fall(self.target)
        self.go_home()
        self.assertIs(self.target.location, self.room2)
        self.assertEqual(len(self.walk_calls()), 2)
        self.assertTrue(creature_turn.going_home(self.target))
        seconds, callback, body, marker = self.walk_calls()[-1]
        self.assertEqual(seconds, creature_turn.HOME_WAIT)

    def test_and_after_its_time_it_is_home(self):
        melee.fall(self.target)
        self.go_home()
        self.now = START + RABBIT_BEAT
        self.go_home()
        self.assertIs(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))


class TestTheLines(_Prone):

    def fall(self, body, **kwargs):
        with heard(self.char1, self.char2) as self.seen:
            return melee.fall(body, **kwargs)

    def get_up(self, body, index=-1):
        seconds, callback, who, until = self.risings(body)[index]
        with heard(self.char1, self.char2) as self.seen:
            callback(who, until)
        return seconds

    def test_the_room_is_told_the_fall(self):
        self.fall(self.char2)
        self.assertEqual(self.seen[self.char2], ["You go down."])
        self.assertEqual(self.seen[self.char1], [
            f"{capital(self.char2.name_in_sentence(self.char1))} goes down."])

    def test_a_creature_falls_by_its_name(self):
        self.fall(self.target)
        self.assertEqual(self.seen[self.char1], ["The rabbit goes down."])

    def test_no_second_fall_while_it_lies(self):
        melee.fall(self.char2)
        self.fall(self.char2)
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})

    def test_it_gets_up_at_the_stamps_time(self):
        melee.fall(self.char2)
        self.assertEqual(self.get_up(self.char2), CHAR_BEAT)
        self.assertEqual(self.seen[self.char2], ["You scramble up."])
        self.assertEqual(self.seen[self.char1], [
            f"{capital(self.char2.name_in_sentence(self.char1))} scrambles up."])

    def test_a_later_fall_silences_the_earlier_call(self):
        melee.fall(self.char2)
        self.now = START + 1
        melee.fall(self.char2)
        self.get_up(self.char2, index=0)
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})
        self.get_up(self.char2, index=1)
        self.assertEqual(self.seen[self.char2], ["You scramble up."])

    def test_a_shorter_fall_sets_no_call(self):
        melee.fall(self.char2, extra=2)
        melee.fall(self.char2)
        self.assertEqual(len(self.risings(self.char2)), 1)

    def test_a_helpless_body_does_not_get_up(self):
        melee.fall(self.char2)
        with mock.patch.object(type(self.char2), "is_helpless", return_value=True):
            self.get_up(self.char2)
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})

    def test_a_deleted_body_says_nothing(self):
        melee.fall(self.target)
        self.target.delete()
        self.get_up(self.target)
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})

    def test_a_read_says_nothing(self):
        melee.fall(self.char2)
        with heard(self.char1, self.char2) as seen:
            melee.lies(self.char2)
            self.now = START + 60
            melee.lies(self.char2)
            modifiers(self.char1, self.char2, None)
        self.assertEqual(seen, {self.char1: [], self.char2: []})


class TestTheLook(_Prone):

    def desc(self, body):
        return body.get_display_desc(self.char1)

    def test_a_character_that_lies_shows_one_line(self):
        melee.fall(self.char2)
        self.assertEqual(self.desc(self.char2).splitlines()[-1], melee.LIES.format(
            name=capital(self.char2.get_display_name(self.char1))))

    def test_one_that_stands_shows_none(self):
        self.assertNotIn("lies on the ground", self.desc(self.char2))
        melee.fall(self.char2)
        self.now = START + CHAR_BEAT
        self.assertNotIn("lies on the ground", self.desc(self.char2))

    def test_one_that_lies_and_is_senseless_shows_no_second_line(self):
        melee.fall(self.char2)
        with mock.patch("world.wounds.lies_senseless", return_value=True):
            self.assertNotIn("lies on the ground", self.desc(self.char2))

    def test_a_rabbit_that_lies(self):
        melee.fall(self.target)
        self.assertTrue(self.desc(self.target).endswith(melee.LIES_IT))

    def hurt(self, kind):
        return mock.patch("world.creature_wounds.hurt_of", return_value=kind)

    def test_after_its_hurt_line(self):
        melee.fall(self.target)
        with self.hurt(creature_wounds.HURT):
            self.assertTrue(self.desc(self.target).endswith(
                f"{creature_wounds.LOOK_LINES[creature_wounds.HURT]} {melee.LIES_IT}"))

    def test_out_and_dying_already_lie(self):
        melee.fall(self.target)
        for kind in (creature_wounds.OUT, creature_wounds.DYING):
            with self.subTest(kind=kind), self.hurt(kind):
                desc = self.desc(self.target)
                self.assertTrue(desc.endswith(creature_wounds.LOOK_LINES[kind]))
                self.assertNotIn(melee.LIES_IT, desc)

    def test_standing_gives_way(self):
        melee.fall(self.target)
        with self.hurt(creature_wounds.STANDING):
            desc = self.desc(self.target)
        self.assertTrue(desc.endswith(melee.LIES_IT))
        self.assertNotIn(creature_wounds.LOOK_LINES[creature_wounds.STANDING], desc)

"""
tests/test_fight_creature_rows.py

The rest of a creature's Critical Wound table (Dangerous Rooms
Decomposition §9, DR-T23; Combat Design DR11 (2), (3), ML18, CE8, CE11;
closes OQ-CE3 in code): `dazed`, `prone` and a lame leg carried out for a
creature, `knocked_back` and `drops_held` read and left.

- **TestTheKeys** -- the rabbit's door patched to answer one key: `dazed`
  puts its next attack off the wound's die in beats and takes no Combat
  Action; `prone` lays it down, first among the bodies that fall; both leg
  keys write the lame row; `knocked_back` and `drops_held` do nothing; a
  blow that kills writes nothing.
- **TestTheRows** -- the rabbit's own door, the table's die fixed: row 15
  leaves it lame and standing, row 16 lame and lying, the room told after
  the blow's line.
- **TestTheState** -- `make_lame` and `is_lame`: lame while hurt, whole when
  the damage has healed whole with nothing written; a blow on a creature
  healed whole takes the row away, one still hurt keeps it; no CON, no row.
- **TestTheFlight** -- a lame rabbit attacked does not flee, nor one lamed
  while its flight waits; nothing is said and no free blow is taken.
- **TestThePursuit** -- a lame wolf does not follow, and its fight goes
  on; one lamed after the prey walked out stays, its room looking about.
- **TestTheWalkHome** -- a lame rabbit away from home stays and walks
  again, and goes home once its damage has healed whole.
- **TestTheLeap** -- a lame wolf's fight opens with a bite; one lamed
  before its first beat does not leap either.
- **TestTheHuntsFlight** -- a lame rabbit the hunt loses breaks away and
  stays, told to both; with no exit it is not despawned.

The rabbit (SIZ 4, CON 4: 4 General Hit Points, a Critical Wound rating of
2, a pool of 4) is struck by char1's Unarmed, 1D3 at 3: one above the
rating, so the table is rolled, and 1 Hit Point left. The table's die is
`world.creature_wounds.randint`, the wound's `world.fight._wound_die`. A
lame body in a fixture from another module is made by its rows, written by
key -- one point of damage anchored now and the row -- so the red runs the
old code and shows the walk.

Red before green: against `9f0bcf4`'s code the task's two reds fail -- a
table roll of 16 leaves the rabbit standing, and a lame wolf follows its
prey out -- and the module's new names are missing.

    evennia test --settings settings.py tests.test_fight_creature_rows
"""

from unittest import mock

from commands.hunting_commands import CmdHunt
from typeclasses.characters import capital
from world import creature_turn, creature_wounds, gametime_utils, fight, timed_actions
from world.fight import ROUND_SECONDS
from tests.test_creature_turn_flight import _Flight
from tests.test_creature_turn_home import _Home
from tests.test_creature_turn_pursuit import _Pursuit
from tests.test_fight_beat import DIE, heard
from tests.test_fight_exchange import START, _Exchange
from tests.test_fight_leap import LOST, _Leap

WOUND_DIE = "world.fight._wound_die"
TABLE = "world.creature_wounds.randint"
GAME = "world.gametime_utils.get_absolute_gametime"
RABBIT_BEAT = ROUND_SECONDS / 4     # the rabbit's pool of 4
LAME_ROW = "lame_leg"               # `creature_wounds.LAME`, by key for the red


def _answer(*effects, dies=False):
    """A creature's door's answer, all seven keys (CE9), with a row's `effects`."""
    return {"dies": dies, "hit_points": 1, "test": None, "state": None,
            "row": 9 if effects else None, "effects": effects, "row_test": None}


def lame(creature):
    """
    Make `creature` lame by its rows, as DR-T23's door and `make_lame` leave
    it: one point of damage anchored now, and the row.
    """
    creature.attributes.add("general_damage", 1)
    creature.attributes.add("heal_anchor", gametime_utils.get_absolute_gametime())
    creature.attributes.add(LAME_ROW, True)


def _healed_whole(creature):
    """A game clock past the creature's damage healed whole (CE11)."""
    anchor = creature.attributes.get("heal_anchor")
    return anchor + 10 * creature_wounds._interval(creature)


class _Rows(_Exchange):
    """char1 strikes a rabbit in room1, char2 watching."""

    def setUp(self):
        super().setUp()
        self.target = self.rabbit()
        self.size = fight.pool_size(self.target)

    def hold_of(self, body):
        return getattr(body.ndb, "melee_hold_until", None)

    def struck(self, *effects, dies=False, die=()):
        """A hit on the rabbit, its door answering `effects`; heard by both."""
        with mock.patch.object(self.target, "apply_health_damage",
                               return_value=_answer(*effects, dies=dies)), \
                mock.patch(WOUND_DIE, side_effect=list(die)) as self.die, \
                heard(self.char1, self.char2) as self.seen:
            return self.strike(self.target, d100=(30, 50), dice=(3,))

    def row(self, number, die=(2,)):
        """A hit on the rabbit through its own door, the table at `number`."""
        with mock.patch(TABLE, return_value=number), \
                mock.patch(WOUND_DIE, side_effect=list(die)) as self.die, \
                heard(self.char1, self.char2) as self.seen:
            return self.strike(self.target, d100=(30, 50), dice=(3,))


class TestTheKeys(_Rows):

    def test_dazed_puts_the_next_attack_off_the_wounds_die(self):
        # DRM121: *Falter*'s form, 1D3 beats on the hold, Evade's one beneath.
        record = self.struck(creature_wounds.DAZED, die=(3,))
        self.assertTrue(record.hit)                                      # premise
        self.die.assert_called_once_with(3)
        self.assertEqual(self.hold_of(self.target), START + 3 * RABBIT_BEAT)

    def test_dazed_takes_no_combat_action(self):
        # DRM121: one spent on the Evade, and nothing more.
        self.struck(creature_wounds.DAZED, die=(3,))
        self.assertEqual(fight.actions_left(self.target), self.size - 1)

    def test_prone_lays_it_down_for_a_beat(self):
        record = self.struck(creature_wounds.PRONE)
        self.assertTrue(fight.lies(self.target))
        self.assertEqual(self.target.ndb.melee_prone_until, START + RABBIT_BEAT)
        self.assertEqual(record.fell, (self.target,))
        # The Evade's one and the getting up's one; no die rolled.
        self.assertEqual(fight.actions_left(self.target), self.size - 2)
        self.die.assert_not_called()

    def test_prone_on_a_body_that_lies_is_no_second_fall(self):
        fight.fall(self.target)
        record = self.struck(creature_wounds.PRONE)
        self.assertEqual(record.fell, ())

    def test_prone_on_a_helpless_body_lays_nothing_down(self):
        with mock.patch.object(type(self.target), "is_helpless", return_value=True):
            record = self.struck(creature_wounds.PRONE)
        self.assertFalse(fight.lies(self.target))
        self.assertEqual(record.fell, ())

    def test_each_leg_key_writes_the_lame_row(self):
        for key in (creature_wounds.LEG_DISABLED, creature_wounds.ARM_DISABLED):
            with self.subTest(key=key):
                self.target.attributes.remove(LAME_ROW)
                record = self.struck(key)
                self.assertIs(self.target.attributes.get(LAME_ROW), True)
                self.assertEqual(record.fell, ())

    def test_knocked_back_and_drops_held_do_nothing(self):
        # DRM126: read and left; a room has no distance, a creature holds nothing.
        for key in (creature_wounds.KNOCKED_BACK, creature_wounds.DROPS_HELD):
            with self.subTest(key=key):
                self.target.nattributes.remove("melee_pool")
                self.target.nattributes.remove("melee_hold_until")
                record = self.struck(key)
                self.assertEqual(self.hold_of(self.target), START + RABBIT_BEAT)
                self.assertEqual(fight.actions_left(self.target), self.size - 1)
                self.assertFalse(fight.lies(self.target))
                self.assertFalse(self.target.attributes.has(LAME_ROW))
                self.assertEqual(record.fell, ())

    def test_a_blow_that_kills_writes_nothing(self):
        record = self.struck(creature_wounds.LEG_DISABLED, creature_wounds.DAZED,
                             creature_wounds.PRONE, dies=True)
        self.die.assert_not_called()
        self.assertFalse(self.target.attributes.has(LAME_ROW))
        self.assertFalse(fight.lies(self.target))
        self.assertEqual(record.fell, ())


class TestTheRows(_Rows):

    def test_row_16_lame_and_lying(self):
        # The task's red: a table roll of 16 leaves the rabbit standing.
        record = self.row(16)
        self.assertEqual(record.outcome["row"], 16)                     # premise
        self.assertTrue(fight.lies(self.target))
        self.assertEqual(record.fell, (self.target,))
        self.assertTrue(creature_wounds.is_lame(self.target))

    def test_row_15_lame_and_standing(self):
        # DRM125: row 15 felling; DRM126: drops_held raising.
        record = self.row(15)
        self.assertEqual(record.outcome["row"], 15)                     # premise
        self.assertTrue(creature_wounds.is_lame(self.target))
        self.assertFalse(fight.lies(self.target))
        self.assertEqual(record.fell, ())

    def test_both_rows_daze(self):
        for number in (15, 16):
            with self.subTest(row=number):
                self.target = self.rabbit()             # the first row's rabbit is at 1
                self.row(number, die=(3,))
                self.die.assert_called_once_with(3)
                self.assertEqual(self.hold_of(self.target), START + 3 * RABBIT_BEAT)

    def test_row_16_the_room_is_told_after_the_blow(self):
        record = self.row(16)
        with heard(self.char1, self.char2) as self.seen:
            fight._say(self.char1, self.target, record, self.room1)
        self.assertEqual(self.seen[self.char2][-1], "The rabbit goes down.")
        self.assertEqual(sum("goes down" in line for line in self.seen[self.char2]), 1)


class TestTheState(_Rows):

    def setUp(self):
        super().setUp()
        patcher = mock.patch(GAME, return_value=0)
        self.game = patcher.start()
        self.addCleanup(patcher.stop)

    def hit(self, amount=1):
        """A blow at or under the rating: no table, the anchor written."""
        return self.target.apply_health_damage(amount, location="chest")

    def test_lame_while_hurt(self):
        self.hit()
        creature_wounds.make_lame(self.target)
        self.assertTrue(creature_wounds.is_lame(self.target))

    def test_whole_when_the_damage_has_healed_whole_and_nothing_written(self):
        # DRM124: the state kept after healing.
        self.hit()
        creature_wounds.make_lame(self.target)
        self.game.return_value = _healed_whole(self.target)
        before = {a.key: a.value for a in self.target.attributes.all()}
        self.assertFalse(creature_wounds.is_lame(self.target))
        self.assertEqual({a.key: a.value for a in self.target.attributes.all()}, before)

    def test_a_blow_on_a_creature_healed_whole_takes_the_row_away(self):
        # DRM124: an old row would lame a creature hurt again.
        self.hit()
        creature_wounds.make_lame(self.target)
        self.game.return_value = _healed_whole(self.target)
        self.hit()
        self.assertFalse(self.target.attributes.has(creature_wounds.LAME))
        self.assertFalse(creature_wounds.is_lame(self.target))

    def test_a_blow_on_a_creature_still_hurt_keeps_it(self):
        self.hit()
        creature_wounds.make_lame(self.target)
        self.hit()
        self.assertTrue(creature_wounds.is_lame(self.target))

    def test_no_row_and_no_damage_are_not_lame(self):
        self.hit()
        self.assertFalse(creature_wounds.is_lame(self.target))
        other = self.rabbit()
        creature_wounds.make_lame(other)
        self.assertFalse(creature_wounds.is_lame(other))

    def test_no_con_no_row(self):
        self.target.con = None
        creature_wounds.make_lame(self.target)
        self.assertFalse(self.target.attributes.has(creature_wounds.LAME))
        self.assertFalse(creature_wounds.is_lame(self.target))


class TestTheFlight(_Flight):

    def test_a_lame_rabbit_attacked_does_not_flee(self):
        lame(self.target)
        self.begin()
        self.fire(d100=())                       # a free blow would roll
        self.assertIs(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.seen, {self.char1: [], self.char2: []})

    def test_one_lamed_while_its_flight_waits_stays(self):
        self.begin()
        lame(self.target)
        self.fire(d100=())
        self.assertIs(self.target.location, self.room1)


class TestThePursuit(_Pursuit):

    def test_a_lame_wolf_does_not_follow_and_fights_on(self):
        # The task's red: a wolf that walks. DRM122.
        lame(self.wolf)
        self.walk_out()
        pursuits = self.pursuits()
        for seconds, callback, *args in pursuits:
            with self.quiet():
                callback(*args)
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(pursuits, [])
        self.assertIs(fight.intent_of(self.wolf).target, self.char1)

    def test_one_lamed_after_the_prey_walked_out_stays_and_its_room_looks(self):
        self.walk_out()
        lame(self.wolf)
        looks = self.looks(self.room1)
        self.assertIsNone(self.fire_pursuit())
        self.assertIs(self.wolf.location, self.room1)
        self.assertEqual(self.looks(self.room1), looks + 1)


class TestTheWalkHome(_Home):
    """DR-T14's fixture: the rabbit fled to room2, home in room1, then lamed."""

    def setUp(self):
        super().setUp()
        self.flee()
        lame(self.target)

    def test_a_lame_rabbit_stays_and_walks_again(self):
        self.go_home()
        self.assertIs(self.target.location, self.room2)
        self.assertEqual(len(self.walk_calls()), 2)
        self.assertTrue(creature_turn.going_home(self.target))

    def test_healed_whole_it_is_home(self):
        # DRM124 again, through the walk.
        with mock.patch(GAME, return_value=_healed_whole(self.target)):
            self.go_home()
        self.assertIs(self.target.location, self.room1)


class TestTheLeap(_Leap):

    def engage(self):
        with mock.patch(DIE, return_value=5):
            marker = creature_turn._engage(self.wolf, self.char2)
        self.assertIsNotNone(marker)                            # premise
        return marker

    def test_a_lame_wolf_bites_at_the_opening(self):
        # DRM123.
        lame(self.wolf)
        self.act(self.engage(), LOST)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_a_whole_wolf_leaps(self):
        # The premise of the one above: the fixture leaps through `_engage`.
        self.act(self.engage(), LOST)
        self.leapt.assert_called_once()

    def test_one_lamed_before_its_first_beat_does_not_leap(self):
        marker = self.fight()
        fight._shaken(self.wolf, self.room1, _answer(creature_wounds.LEG_DISABLED))
        self.act(marker, LOST)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)


class TestTheHuntsFlight(_Flight):

    def flee(self):
        with heard(self.char1, self.char2) as self.seen:
            CmdHunt._flee(self.char1, self.target)

    def test_a_lame_rabbit_breaks_away_and_stays(self):
        lame(self.target)
        # HR-T2's STOPP 0, question 3: named as a sentence names it.
        name = capital(self.target.name_in_sentence(self.char1))
        self.flee()
        self.assertIs(self.target.location, self.room1)
        self.assertIsNone(timed_actions.is_busy(self.target))
        self.assertEqual(self.seen[self.char1],
                         [f"{name} breaks away from you, but it cannot run."])
        self.assertEqual(self.seen[self.char2], [f"{name} breaks away, but it cannot run."])

    def test_with_no_exit_it_is_not_despawned(self):
        lame(self.target)
        self.exit.delete()
        self.flee()
        self.assertIsNotNone(self.target.pk)
        self.assertIs(self.target.location, self.room1)

    def test_a_rabbit_that_is_whole_still_bolts(self):
        self.flee()
        self.assertIs(self.target.location, self.room2)

"""
A creature's fumble table (Dangerous Rooms Decomposition DR-T25; Combat
Design DR8 (4), ML9, DR10 (5)): the book's *Natural Weapon Fumbles*
(core p. 130), rolled by ML9's rule.

- **TestTheReaders** -- a character answers the close combat table, a
  creature the natural weapons table, and both roll one.
- **TestTheTable** -- the nine rows as printed; every face falls on one
  row; which rows are built.
- **TestTheRoll** -- *Hesitate* puts the next bite off a beat; *Entangle
  Self* takes 1D3 from the pool; *Sprawl* is taken with its die; the three
  rows that speak of a limb are rolled again; *Fated* gives two rows and
  *Cursed* three, a 19 inside rolled again; a wolf with no pool rolls
  *Hesitate* and *Entangle Self* again; a die that only finds a limb ends
  at the guard.
- **TestTheBite** -- the task's red: a wolf's fumbled bite rolls the
  table; a rabbit's fumbled Evade does; a body whose reader answers False
  rolls nothing.
- **TestHitAlly** -- the wolf wrenches itself: the bite's dice, no armour,
  the door's arguments, the prey untouched; whether player against player
  is open or not; a rabbit wrenches itself with Unarmed's 1D3.
- **TestSprawl** -- the wolf goes down, and its prey does not.
- **TestTheLines** -- *Hesitate* and *Entangle Self* to the two, *Hit
  Ally* to the room, *Sprawl* none of its own.

The words are written out, as `BOOK` writes the close combat table's, so
the red runs against the old code. The table's die is the fumble's own,
`world.fight._fumble_die`; a list too short for the dice rolled fails the
test. The wolf is the prototype's: bite 60 % for 1D8, 2 Armour Points,
12 Hit Points, Evade 55 %, a pool of 2.
Red before green: against `375824b`'s code the readers and the table are
missing, and the task's red -- a wolf's fumbled bite -- reads `()`, a
plain miss.

    evennia test --settings settings.py tests.test_fight_creature_fumbles
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from world import creature_wounds, fight
from tests.test_fight_beat import heard
from tests.test_fight_exchange import START
from tests.test_fight_fumbles import CHEST, LOGGER, _Lines

FUMBLE_DIE = "world.fight._fumble_die"
FUMBLE = 100        # 00: a fumble at any skill

# Core p. 130, *Natural Weapon Fumbles*, read in the book.
BOOK = [
    ("hesitate", 1, 3),
    ("numb limb", 4, 6),
    ("entangle self", 7, 9),
    ("damage limb", 10, 12),
    ("sprawl", 13, 14),
    ("injure limb", 15, 16),
    ("hit ally", 17, 18),
    ("fated", 19, 19),
    ("cursed", 20, 20),
]
LIMBS = (4, 10, 15)          # one face of each row that speaks of a limb


def cap(text):
    return text[0].upper() + text[1:]


class _Creatures(_Lines):
    """char1, char2 and char3 in room1; the wolf there, the rabbit on demand."""

    def setUp(self):
        super().setUp()
        self.wolf = spawn("wolf")[0]
        self.addCleanup(lambda: self.wolf.pk and self.wolf.delete())
        self.wolf.location = self.room1

    def natural(self, *faces, body=None):
        """One fumble of `body` (the wolf) on its table, its blows in `self.blows`."""
        with mock.patch(FUMBLE_DIE, side_effect=list(faces)) as self.die:
            words, self.blows = fight._roll_fumble(fight._Fumbled(
                body or self.wolf, self.char2, fight.ATTACK, None))
        return words

    def bite(self, fumble=(), dice=()):
        """The wolf's bite at 00 on char2, who has nothing left to defend with."""
        self.drain(self.char2)
        return self.strike(attacker=self.wolf, d100=(FUMBLE,), fumble=fumble, dice=dice)

    def lines(self, record, attacker=None, defender=None):
        """What char2 and char3 read: char2's after the exchange's own line."""
        with heard(self.char2, self.char3) as seen:
            fight._say(attacker or self.wolf, defender or self.char2, record, self.room1)
        return seen[self.char2][1:], seen[self.char3]


class TestTheReaders(_Creatures):

    def test_a_character_answers_the_close_combat_table(self):
        self.assertEqual(self.char1.fumble_table(), fight.CLOSE)

    def test_a_creature_answers_the_natural_weapons_table(self):
        # DRM131: a character's table rolled for a creature.
        self.assertEqual(self.wolf.fumble_table(), fight.NATURAL)

    def test_both_roll_one(self):
        # DRM136: the reader left False.
        self.assertEqual((self.char1.rolls_fumble_table(), self.wolf.rolls_fumble_table()),
                         (True, True))


class TestTheTable(_Creatures):

    def test_the_rows_as_printed(self):
        self.assertEqual([(row.word, row.low, row.high) for row in fight.NATURAL_FUMBLES],
                         BOOK)

    def test_every_face_falls_on_one_row(self):
        found = {}
        for face in range(1, 21):
            covering = [row.word for row in fight.NATURAL_FUMBLES
                        if row.low <= face <= row.high]
            if covering != [fight._fumble_row(face, fight.NATURAL_FUMBLES).word]:
                found[face] = covering
        self.assertEqual(found, {})

    def test_what_is_built(self):
        built = {row.word: (row.again, row.apply is not None)
                 for row in fight.NATURAL_FUMBLES}
        self.assertEqual(built, {
            "hesitate": (0, True), "numb limb": (0, False), "entangle self": (0, True),
            "damage limb": (0, False), "sprawl": (0, True), "injure limb": (0, False),
            "hit ally": (0, True), "fated": (2, False), "cursed": (3, False)})


class TestTheRoll(_Creatures):

    def test_hesitate_puts_the_next_bite_off_a_beat(self):
        self.assertEqual(self.natural(2), ("hesitate",))
        self.assertEqual(
            (self.wolf.ndb.melee_hold_until, fight.actions_left(self.wolf)),
            (START + fight.beat_seconds(self.wolf), fight.pool_size(self.wolf)))

    def test_entangle_self_takes_one_d_three_from_the_pool(self):
        self.assertEqual(self.natural(8, 1), ("entangle self",))
        self.assertEqual(fight.actions_left(self.wolf), fight.pool_size(self.wolf) - 1)

    def test_sprawl_is_taken_with_its_die(self):
        self.assertEqual(self.natural(13, 3), ("sprawl",))
        self.assertEqual((self.die.call_count, self.blows), (2, (3,)))

    def test_each_row_that_speaks_of_a_limb_is_rolled_again(self):
        # DRM132: a limb row carried out.
        found = {face: (self.natural(face, 2), self.die.call_count) for face in LIMBS}
        self.assertEqual(found, {face: (("hesitate",), 2) for face in LIMBS})

    def test_fated_gives_two_rows(self):
        self.assertEqual(self.natural(19, 2, 8, 1), ("fated", "hesitate", "entangle self"))

    def test_cursed_gives_three_and_a_nineteen_inside_is_rolled_again(self):
        self.assertEqual(self.natural(20, 19, 1, 2, 3),
                         ("cursed", "hesitate", "hesitate", "hesitate"))

    def test_a_wolf_with_no_pool_rolls_hesitate_and_entangle_self_again(self):
        with mock.patch.object(self.wolf, "combat_actions_max", return_value=0):
            self.assertEqual(self.natural(2, 8, 13, 1), ("sprawl",))
        self.assertEqual(self.blows, (1,))

    def test_a_die_that_only_finds_a_limb_ends_at_the_guard(self):
        # DRM134: the re-roll without end. One face more than the guard
        # would be the list's end, an error.
        with mock.patch(LOGGER) as logger:
            taken = self.natural(*[LIMBS[0]] * fight.FUMBLE_ROLLS)
        self.assertEqual((taken, self.die.call_count, logger.log_err.call_count),
                         ((), fight.FUMBLE_ROLLS, 1))


class TestTheBite(_Creatures):

    def test_a_wolfs_fumbled_bite_rolls_the_table(self):
        # The task's red: a plain miss before DR-T25.
        record = self.bite(fumble=(2,))
        self.assertEqual((record.attack["result"], record.attacker_fumbles),
                         ("fumble", ("hesitate",)))

    def test_a_rabbits_fumbled_evade_rolls_it(self):
        rabbit = self.rabbit(evade=50)
        record = self.strike(defender=rabbit, d100=(80, FUMBLE), fumble=(8, 2))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (fight.EVADE, ("entangle self",)))
        # The Evade spends one, the row its 2.
        self.assertEqual(fight.actions_left(rabbit), fight.pool_size(rabbit) - 3)

    def test_a_body_whose_reader_answers_false_rolls_nothing(self):
        # ML9's gate, planted: no face is given.
        with mock.patch.object(self.wolf, "rolls_fumble_table", return_value=False):
            record = self.bite()
        self.assertEqual((record.attack["result"], record.attacker_fumbles), ("fumble", ()))


class TestHitAlly(_Creatures):

    def test_the_wolf_wrenches_itself_with_its_bite(self):
        # DRM135: Hit Ally on prey.
        own, theirs = self.door(self.wolf), self.door(self.char2)
        record = self.bite(fumble=(17, CHEST), dice=(5,))
        self.assertEqual(record.attacker_fumbles, ("hit ally",))
        own.assert_called_once_with(5, location="chest", source=self.wolf, made=None,
                                    quiet_clock=True)
        theirs.assert_not_called()
        (blow,) = record.attacker_blows
        self.assertEqual((blow.location, blow.rolled, blow.armour, blow.through),
                         ("chest", 5, 0, 5))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])

    def test_its_armour_takes_nothing(self):
        self.assertEqual(self.wolf.armour_at("chest"), 2)                  # premise
        self.bite(fumble=(17, CHEST), dice=(1,))
        self.assertEqual(creature_wounds.damage_of(self.wolf), 1)

    def test_whether_player_against_player_is_open_or_not(self):
        found = {}
        for open_ in (False, True):
            with mock.patch("world.haven.pvp_open", return_value=open_):
                with mock.patch(FUMBLE_DIE, side_effect=[17, CHEST]), \
                        mock.patch("world.fight._weapon_damage", return_value=1):
                    words, blows = fight._roll_fumble(fight._Fumbled(
                        self.wolf, self.char2, fight.ATTACK, None))
            found[open_] = (words, len(blows))
        self.assertEqual(found, {False: (("hit ally",), 1), True: (("hit ally",), 1)})

    def test_a_rabbit_wrenches_itself_with_unarmed_one_d_three(self):
        rabbit = self.rabbit(evade=50)
        own = self.door(rabbit)
        self.strike(defender=rabbit, d100=(80, FUMBLE), fumble=(17, CHEST), dice=(1,))
        own.assert_called_once_with(1, location="chest", source=rabbit, made=None,
                                    quiet_clock=True)
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 3)])


class TestSprawl(_Creatures):

    def test_the_wolf_goes_down_and_its_prey_does_not(self):
        # DRM133: Sprawl felling the target.
        record = self.bite(fumble=(13, 2))
        self.assertEqual((record.attacker_fumbles, record.fell),
                         (("sprawl",), (self.wolf,)))
        self.assertEqual((fight.lies(self.wolf), fight.lies(self.char2)), (True, False))

    def test_a_rabbit_that_sprawls_lies(self):
        rabbit = self.rabbit(evade=50)
        record = self.strike(defender=rabbit, d100=(80, FUMBLE), fumble=(14, 1))
        self.assertEqual((record.defender_fumbles, record.fell), (("sprawl",), (rabbit,)))


class TestTheLines(_Creatures):

    def wolf_name(self, reader):
        return cap(self.wolf.name_in_sentence(reader))

    def test_hesitate_to_the_two(self):
        two, room = self.lines(self.bite(fumble=(2,)))
        self.assertEqual((two, room),
                         ([f"{self.wolf_name(self.char2)} hesitates and loses the moment."], []))

    def test_entangle_self_to_the_two(self):
        two, room = self.lines(self.bite(fumble=(8, 1)))
        self.assertEqual((two, room),
                         ([f"{self.wolf_name(self.char2)} trips over itself."], []))

    def test_hit_ally_to_the_room(self):
        two, room = self.lines(self.bite(fumble=(17, CHEST), dice=(1,)))
        self.assertEqual((two, room), (
            [f"{self.wolf_name(self.char2)} wrenches itself with a wild twist."],
            [f"{self.wolf_name(self.char3)} wrenches itself with a wild twist."]))

    def test_sprawl_has_no_line_of_its_own(self):
        two, room = self.lines(self.bite(fumble=(13, 1)))
        self.assertEqual((two, room), (
            [f"{self.wolf_name(self.char2)} goes down."],
            [f"{self.wolf_name(self.char3)} goes down."]))

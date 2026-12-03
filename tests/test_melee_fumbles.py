"""
The fumble table, and what a fumble costs in time (Close Combat
Decomposition ML-T20; ML9, MLD7, ML5).

- **TestTheTable** -- the nine rows of core p. 130, row for row; every face
  of the 1D20 falls on one row; which rows are built.
- **TestTheRoll** -- a row not built is rolled again, *Stumble* among them;
  *Unlucky* gives two rows and *Doomed* three, a 19 or a 20 inside them
  rolled again; a body with no pool rolls both built rows again; the
  guard keeps what was done and logs.
- **TestFalter** -- the next attack put off a beat, the pool untouched,
  and the body still defends (MLD7).
- **TestLoseBalance** -- 1D3 from the pool, never below 0, and the defence
  goes with it (MLD7).
- **TestWhoRolls** -- a fumbled attack, parry and Evade roll it, the
  attacker's first; a creature's and a plain failure roll nothing (ML9).
- **TestTheLines** -- a row's line to the two after the exchange's own, not
  to the room; *Doomed* has none of its own (ML5).

The table's die is the fumble's own, `world.melee._fumble_die`, given by
the test through `strike`'s `fumble` or `roll`'s faces; a list too short
for the dice rolled fails the test. char1's pool is 2.
Red before green: against `803cb5a` every test errors, since the module
has no `FUMBLES`, `_fumble_die` or `_roll_fumble`.

    evennia test --settings settings.py tests.test_melee_fumbles
"""

from unittest import mock

from evennia.utils.create import create_object

from world import melee
from tests.test_melee_beat import heard
from tests.test_melee_exchange import CHARACTER, DODGE, START, _Exchange

FUMBLE_DIE = "world.melee._fumble_die"
ROLL = "world.melee._roll_fumble"
LOGGER = "world.melee.logger"

# Core p. 130, *Close Combat Fumble Table*, read in the book.
BOOK = [
    ("falter", 1, 3),
    ("drop weapon", 4, 6),
    ("lose balance", 7, 9),
    ("damage weapon", 10, 12),
    ("stumble", 13, 14),
    ("lose armour", 15, 16),
    ("hit ally", 17, 18),
    ("unlucky", 19, 19),
    ("doomed", 20, 20),
]
NOT_BUILT = (4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18)


def cap(text):
    return text[0].upper() + text[1:]


class _Fumbles(_Exchange):
    """char1 and char2 Fresh; char3 a stranger in the room."""

    def roll(self, *faces, body=None):
        """One fumble of `body` (char1) on the table, with the faces given."""
        with mock.patch(FUMBLE_DIE, side_effect=list(faces)) as self.die:
            return melee._roll_fumble(
                melee._Fumbled(body or self.char1, self.char2, melee.ATTACK, None))


class TestTheTable(_Fumbles):

    def test_the_rows_as_printed(self):
        self.assertEqual([(row.word, row.low, row.high) for row in melee.FUMBLES], BOOK)

    def test_every_face_falls_on_one_row(self):
        for face in range(1, 21):
            covering = [row.word for row in melee.FUMBLES if row.low <= face <= row.high]
            self.assertEqual(covering, [melee._fumble_row(face).word], face)

    def test_what_is_built(self):
        built = {row.word: (row.again, row.apply is not None) for row in melee.FUMBLES}
        self.assertEqual(built, {
            "falter": (0, True), "drop weapon": (0, False), "lose balance": (0, True),
            "damage weapon": (0, False), "stumble": (0, False), "lose armour": (0, False),
            "hit ally": (0, False), "unlucky": (2, False), "doomed": (3, False)})


class TestTheRoll(_Fumbles):

    def test_stumble_is_rolled_again(self):
        self.assertEqual(self.roll(13, 2), (melee.FALTER,))
        self.assertEqual(self.die.call_count, 2)

    def test_every_row_not_built_is_rolled_again(self):
        # MLM89: a row not built carried out as nothing.
        self.assertEqual(self.roll(*NOT_BUILT, 1), (melee.FALTER,))
        self.assertEqual(self.die.call_count, len(NOT_BUILT) + 1)

    def test_unlucky_gives_two_rows(self):
        self.assertEqual(self.roll(19, 1, 8, 2),
                         (melee.UNLUCKY, melee.FALTER, melee.LOSE_BALANCE))

    def test_doomed_gives_three_rows(self):
        # MLM92: Doomed rolling twice.
        self.assertEqual(self.roll(20, 1, 2, 7, 1),
                         (melee.DOOMED, melee.FALTER, melee.FALTER, melee.LOSE_BALANCE))

    def test_a_nineteen_inside_doomed_is_rolled_again(self):
        self.assertEqual(self.roll(20, 19, 1, 2, 3),
                         (melee.DOOMED, melee.FALTER, melee.FALTER, melee.FALTER))

    def test_a_twenty_inside_unlucky_is_rolled_again(self):
        # MLM93: a 20 inside Unlucky carried out.
        self.assertEqual(self.roll(19, 20, 1, 2),
                         (melee.UNLUCKY, melee.FALTER, melee.FALTER))

    def test_a_body_with_no_pool_rolls_both_built_rows_again(self):
        with mock.patch.object(self.char1, "combat_actions_max", return_value=0), \
                mock.patch(LOGGER) as logger:
            self.assertEqual(self.roll(*[1, 8] * 50), ())
        self.assertEqual(logger.log_err.call_count, 1)

    def test_the_guard_keeps_what_was_done(self):
        with mock.patch(LOGGER) as logger:
            taken = self.roll(19, 1, *[12] * (melee.FUMBLE_ROLLS - 2))
        self.assertEqual((taken, self.die.call_count, logger.log_err.call_count),
                         ((melee.UNLUCKY, melee.FALTER), melee.FUMBLE_ROLLS, 1))


class TestFalter(_Fumbles):

    def test_the_next_attack_is_put_off_a_beat(self):
        self.roll(2)
        self.assertEqual(self.char1.ndb.melee_hold_until,
                         START + melee.beat_seconds(self.char1))

    def test_the_pool_is_untouched(self):
        # MLM90: Falter taken from the pool.
        self.roll(2)
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1))

    def test_the_body_still_defends(self):
        self.roll(2, body=self.char2)
        record = self.strike(d100=(80, 50))
        self.assertEqual(record.defence, melee.EVADE)


class TestLoseBalance(_Fumbles):

    def test_one_d_three_from_the_pool(self):
        # MLM91: a fixed 1.
        self.roll(8, 2)
        self.assertEqual(melee.actions_left(self.char1), 0)

    def test_never_below_nought(self):
        self.roll(8, 3)
        self.assertEqual(melee.actions_left(self.char1), 0)
        self.assertIsNone(self.char1.ndb.melee_hold_until)

    def test_the_defence_goes_with_it(self):
        self.roll(8, 2, body=self.char2)
        record = self.strike(d100=(80,))
        self.assertEqual(record.defence, melee.NONE)


class TestWhoRolls(_Fumbles):

    def rolled(self, **strike):
        """The exchange and every `_Fumbled` the table was rolled for."""
        with mock.patch(ROLL, wraps=melee._roll_fumble) as table:
            record = self.strike(**strike)
        return record, [call.args[0] for call in table.call_args_list]

    def test_a_fumbled_attack(self):
        self.drain(self.char2)
        record, fumbled = self.rolled(d100=(99,), fumble=(2,))
        self.assertEqual((record.attacker_fumbles, record.defender_fumbles),
                         ((melee.FALTER,), ()))
        self.assertEqual(fumbled, [melee._Fumbled(self.char1, self.char2, melee.ATTACK, None)])

    def test_a_fumbled_parry(self):
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        record, fumbled = self.rolled(d100=(80, 99), fumble=(2,))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (melee.PARRY, (melee.FALTER,)))
        self.assertEqual(fumbled, [melee._Fumbled(self.char2, self.char1, melee.PARRY, knife)])

    def test_a_fumbled_evade(self):
        record, fumbled = self.rolled(d100=(80, 99), fumble=(2,))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (melee.EVADE, (melee.FALTER,)))
        self.assertEqual(fumbled, [melee._Fumbled(self.char2, self.char1, melee.EVADE, None)])

    def test_both_the_attackers_first(self):
        record = self.strike(d100=(99, 99), fumble=(2, 8, 1))
        self.assertEqual((record.attacker_fumbles, record.defender_fumbles),
                         ((melee.FALTER,), (melee.LOSE_BALANCE,)))

    def test_a_creature_rolls_nothing(self):
        # MLM94: a creature rolling the table. No face is given.
        rabbit = self.rabbit(evade=50)
        record = self.strike(defender=rabbit, d100=(80, 99))
        self.assertEqual((record.defence, record.defended["result"], record.defender_fumbles),
                         (melee.EVADE, "fumble", ()))

    def test_a_plain_failure_rolls_nothing(self):
        self.drain(self.char2)
        record = self.strike(d100=(98,))
        self.assertEqual((record.attack["result"], record.attacker_fumbles), ("failure", ()))


class TestTheLines(_Fumbles):

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)

    def say(self, record):
        with heard(self.char1, self.char2, self.char3) as seen:
            melee._say(self.char1, self.char2, record)
        return seen

    def name(self, body, reader):
        return body.name_in_sentence(reader)

    def test_falter_to_the_two_after_the_exchange(self):
        c1, c2 = self.char1, self.char2
        self.drain(c2)
        seen = self.say(self.strike(d100=(99,), fumble=(2,)))
        self.assertEqual(seen[c1], [f"You strike at {self.name(c2, c1)} and miss.",
                                    "You falter and lose the moment."])
        self.assertEqual(seen[c2], [f"{cap(self.name(c1, c2))} strikes at you and misses.",
                                    f"{cap(self.name(c1, c2))} falters and loses the moment."])
        self.assertEqual(seen[self.char3], [])

    def test_lose_balance_to_the_two(self):
        c1, c2 = self.char1, self.char2
        seen = self.say(self.strike(d100=(80, 99), fumble=(8, 1)))
        self.assertEqual(seen[c1][1:], [f"{cap(self.name(c2, c1))} stumbles, off balance."])
        self.assertEqual(seen[c2][1:], ["You stumble, off balance."])
        self.assertEqual(seen[self.char3], [])

    def test_doomed_has_no_line_of_its_own(self):
        self.drain(self.char2)
        seen = self.say(self.strike(d100=(99,), fumble=(20, 1, 2, 3)))
        self.assertEqual(seen[self.char1][1:], ["You falter and lose the moment."] * 3)

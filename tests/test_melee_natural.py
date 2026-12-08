"""
What a creature strikes with (Dangerous Rooms Decomposition DR-T9; Combat
Design DR8 (2), Dangerous Rooms DRD5, DRD7 (1); OQ-DR8).

- **TestTheRow** -- a natural weapon is a weapon row with no item, made by
  `gear.natural_weapon`: the row's fields, the name as its verb and noun
  unless the row gives them, and `gear` answering for it -- `weapon` is
  the row, it is usable, and neither a use nor a blow wears it.
- **TestTheMinimum** -- `gear.short_of`, the one reader of a characteristic
  against a minimum (BACKLOG *Close combat's small remnants* (3)).
- **TestWhatABodyFightsWith** -- `fighting_with` asks the body: a creature
  answers the row of its highest skill, ties to the first in its own
  order, and no row with none; a character answers what it holds.
- **TestACreatureStrikes** -- the exchange with a creature as the attacker
  (red before green): the skill, the dice and the size are the row's,
  nothing is worn, and a creature with no row strikes nothing and writes
  nothing.
- **TestTheWords** -- a bite's lines, to the defender and the room, named
  through `names.InSentence` as every line is; a weapon in hand keeps
  *strike* and *blow* (tests/test_melee_lines.py).

The wolf is the rabbit given the wolf's row (Monsters of Legend p. 122):
Evade 55 %, 2 Combat Actions, a bite at 60 % for 1D8 and a claw at 30 %
for 1D3, both size M, as tests/test_creature_species.py gives them and the
prototype `wolf` has them (DR-T12).

Red before green: against `e6179d5` the exchange with the wolf as the
attacker rolls with no value -- a creature has no Unarmed -- and every test
naming `gear.natural_weapon` or `gear.short_of` errors.

    evennia test --settings settings.py tests.test_melee_natural
"""

from unittest import TestCase, mock

from world import gear, melee, skillcheck
from tests.test_melee_exchange import _Exchange
from tests.test_melee_beat import heard
from tests.test_melee_lines import _Lines, cap, hit, parried, record

BITE = {"skill": 60, "damage": "1D8", "size": "M"}
CLAW = {"skill": 30, "damage": "1D3", "size": "M"}
ROWS = {"claw": CLAW, "bite": BITE}      # the bite second: the order is no rule


def _wolf(test, rows=ROWS):
    """The rabbit given the wolf's fight (DR8 (1)), in char1's room."""
    wolf = test.rabbit(evade=55)
    wolf.combat_actions = 2
    wolf.natural_weapons = rows
    return wolf


class TestTheRow(TestCase):

    def test_the_rows_fields(self):
        row = gear.natural_weapon("bite", BITE)
        self.assertEqual(
            (row["weapon_type"], row["skill"], row["damage"], row["size"],
             row["str_min"], row["dex_min"], row["manoeuvres"], row["hand"]),
            (gear.NATURAL, 60, "1D8", "M", None, None, (), None))

    def test_the_name_is_the_verb_and_the_noun(self):
        row = gear.natural_weapon("bite", BITE)
        self.assertEqual((row["verb"], row["noun"]), ("bite", "bite"))

    def test_a_row_may_give_its_own_words(self):
        row = gear.natural_weapon("horn", {**BITE, "verb": "gore", "noun": "horn"})
        self.assertEqual((row["verb"], row["noun"]), ("gore", "horn"))

    def test_nothing_writes_the_row(self):
        with self.assertRaises(TypeError):
            gear.natural_weapon("bite", BITE)["skill"] = 99

    def test_gear_answers_for_the_row(self):
        row = gear.natural_weapon("bite", BITE)
        self.assertIs(gear.weapon(row), row)
        self.assertTrue(gear.usable(row))

    def test_neither_a_use_nor_a_blow_wears_it(self):
        row = gear.natural_weapon("bite", BITE)
        self.assertIsNone(gear.wear_weapon(row))
        self.assertIsNone(gear.damage_weapon(row, 9))


class TestTheMinimum(TestCase):

    def body(self, **values):
        stats = {key: mock.Mock(value=value) for key, value in values.items()}
        return mock.Mock(stats=mock.Mock(get=stats.get))

    def test_the_points_short(self):
        self.assertEqual(gear.short_of(self.body(str=7), "str", 10), 3)

    def test_met_exactly_is_nothing(self):
        self.assertEqual(gear.short_of(self.body(str=10), "str", 10), 0)

    def test_nothing_to_compare_is_nothing(self):
        self.assertEqual(gear.short_of(mock.Mock(stats=None), "str", 10), 0)
        self.assertEqual(gear.short_of(self.body(dex=3), "str", 10), 0)


class TestWhatABodyFightsWith(_Exchange):

    def test_the_bite_over_the_claw(self):
        held = melee.fighting_with(_wolf(self))
        self.assertEqual(
            (held.style, held.main["skill"], held.main["damage"], held.main["size"],
             held.main["verb"], held.second, held.outside),
            (None, 60, "1D8", "M", "bite", None, ()))

    def test_a_tie_goes_to_the_first_row(self):
        rows = {"claw": {**CLAW, "skill": 60}, "bite": BITE}
        self.assertEqual(melee.fighting_with(_wolf(self, rows)).main["verb"], "claw")

    def test_no_row_is_nothing(self):
        self.assertEqual(melee.fighting_with(self.rabbit()),
                         melee.FightingWith(None, None, None, ()))

    def test_a_character_answers_what_it_holds(self):
        club = self.hold(self.char1, "club")
        held = self.char1.fighting_with()
        self.assertEqual(held, melee.from_hands(self.char1))
        self.assertIs(held.main, club)


class TestACreatureStrikes(_Exchange):

    def setUp(self):
        super().setUp()
        self.wolf = _wolf(self)

    def bite(self, d100, dice=()):
        return self.strike(attacker=self.wolf, d100=d100, dice=dice)

    def test_the_skill_is_the_rows(self):
        rec = self.bite(d100=(95, 50))
        self.assertEqual((rec.style, rec.attack["target"]), (None, 60))

    def test_the_dice_are_the_rows(self):
        rec = self.bite(d100=(30, 80, 1), dice=(7,))     # 1: the wound's test
        self.assertTrue(rec.hit)
        self.assertEqual(rec.rolled, 7)
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])

    def test_the_parry_reads_the_rows_size(self):
        knife = self.hold(self.char2, "stone_knife")
        rec = self.bite(d100=(30, 20), dice=(6,))
        self.assertEqual((rec.defence, rec.parry), (melee.PARRY, knife))
        self.assertEqual(rec.parried, 3)       # S under M: half, rounded up

    def test_nothing_is_worn(self):
        rec = self.bite(d100=(30, 80), dice=(4,))
        self.assertTrue(rec.hit)
        self.assertEqual(rec.weapon["verb"], "bite")
        self.assertEqual(rec.attacker_improved, None)

    def test_a_creature_with_no_row_strikes_nothing_and_writes_nothing(self):
        rabbit = self.rabbit()
        self.assertIsNone(self.strike(attacker=rabbit))
        self.d100.assert_not_called()
        self.assertEqual(melee.actions_left(rabbit), melee.pool_size(rabbit))
        self.assertEqual(melee.actions_left(self.char2), melee.pool_size(self.char2))
        self.assertIsNone(self.char2.db.fought_at)


class TestTheWords(_Lines):
    """The rabbit, given the bite, strikes char2; char3 is a stranger."""

    def setUp(self):
        super().setUp()
        self.bite = gear.natural_weapon("bite", BITE)

    def say(self, rec):
        with heard(self.target, self.char2, self.char3) as seen:
            melee._say(self.target, self.char2, rec, self.room1)
        return seen

    def assertToTheTwo(self, seen, line):
        self.assertEqual((seen[self.char2], seen[self.char3]), ([line], []))

    def mine(self, rest):
        return f"{cap(self.name(self.target, self.char2))} {rest}"

    def test_a_miss(self):
        self.assertToTheTwo(self.say(record(weapon=self.bite)),
                            self.mine("bites at you and misses."))

    def test_a_dodge(self):
        rabbit = self.name(self.target, self.char2)
        self.assertToTheTwo(
            self.say(record(weapon=self.bite, winner=skillcheck.DEFENDER)),
            f"You twist aside from {rabbit}'s bite.")

    def test_a_whole_parry(self):
        rabbit = self.name(self.target, self.char2)
        self.assertToTheTwo(self.say(parried(4, 4, weapon=self.bite)),
                            f"You catch {rabbit}'s bite and turn it aside.")

    def test_the_armour_takes_it(self):
        self.assertToTheTwo(self.say(hit(weapon=self.bite, rolled=3, armour=3)),
                            self.mine("bites you, but the bite glances off."))

    def test_a_bite_that_hurts_reaches_the_room(self):
        seen = self.say(hit(weapon=self.bite, rolled=4, through=4,
                            outcome={"dies": False, "wounds": []}))
        self.assertEqual(seen[self.char2], [self.mine("bites you, and the bite goes home.")])
        self.assertEqual(
            seen[self.char3],
            [f"{cap(self.name(self.target, self.char3))} bites "
             f"{self.name(self.char2, self.char3)}, and the bite goes home."])

    def test_a_bite_that_wounds(self):
        seen = self.say(hit(weapon=self.bite, rolled=8, through=8,
                            outcome={"dies": False, "wounds": [{
                                "location": "chest", "level": "serious", "test": None,
                                "state": None, "unconscious": False, "minutes": None,
                                "clock": False, "dies": False, "glancing": False}]}))
        self.assertEqual(seen[self.char2], [self.mine("bites you, and the bite goes deep.")])

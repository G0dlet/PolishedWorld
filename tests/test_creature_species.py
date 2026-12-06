"""
A species' fields, and two questions for anything in a room (Dangerous
Rooms Decomposition DR-T8; Combat Design DR4, DR6, DR8; DRD5).

`Creature` gains five fields in `evade`'s form -- on the class, not
autocreated, set by a prototype: `temper` and `leaps` False, `strike_rank`,
`athletics` and `natural_weapons` None. A read must not write a row (MLM24's
reason): a creature's answer is the class's until its prototype writes one.
The rabbit's prototype writes one, the hawk's Strike Rank (DR-T10).

Two questions are asked of anything in a room, False on `ObjectParent` as
`is_body` is (DRD5 (2)): `is_prey()` -- a character that is no statue,
which `Character` answers by `is_statue`, so a logged-out body whose clock
runs is prey (WN4) -- and `has_temper()`, which `Creature` answers by its
field. A creature is never prey; the guard is asked apart (DR4 (2)).

- **TestTheFields** -- a bare creature answers False or None to the five
  and holds none of their rows; a creature given all five reads them back;
  a spawned rabbit holds one row, `strike_rank` +19, and answers the other
  four as the bare creature (DR-T8's STOPP 0, choice 4; DR-T10).
- **TestPrey** -- a puppeted character is prey; a body with no player is a
  statue and not prey; the same body with a running clock, started through
  `wounds.start_clock`, is no statue and is prey; a creature and a stone are
  not.
- **TestTemper** -- a creature given a temper has one; a bare creature, the
  rabbit, a character and a stone have none; asking writes no row.
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaTest

from typeclasses.creatures import Creature
from typeclasses.objects import Object
from world import wounds

FIELDS = ("temper", "strike_rank", "athletics", "natural_weapons", "leaps")
BARE = (False, None, None, None, False)

# The wolf's row (Monsters of Legend p. 122), as DR-T12's prototype will
# give it; any values different from the class's would do.
WOLF = {
    "temper": True,
    "strike_rank": 12,
    "athletics": 80,
    "natural_weapons": {
        "bite": {"skill": 60, "damage": "1D8", "size": "M"},
        "claw": {"skill": 30, "damage": "1D3", "size": "S"},
    },
    "leaps": True,
}


def _answers(beast):
    """The five fields as the class reads them."""
    return tuple(getattr(beast, name) for name in FIELDS)


def _rows(beast):
    """Which of the five a row is stored for (`attributes.has` answers `[]`)."""
    return tuple(bool(beast.attributes.has(name)) for name in FIELDS)


class TestTheFields(EvenniaTest):
    """The five fields on the class, on a creature given them, on the rabbit."""

    def test_the_class_answers_and_a_read_writes_no_row(self):
        # DRM34 (a temper on the class) and DRM35 (a read that writes).
        beast = create_object(Creature, key="testbeast")
        self.assertEqual(_answers(beast), BARE)
        self.assertEqual(_rows(beast), (False,) * 5)

    def test_a_creature_given_them_reads_them_back(self):
        beast = create_object(Creature, key="testbeast")
        for name, value in WOLF.items():
            beast.attributes.add(name, value)
        self.assertEqual(
            (beast.temper, beast.strike_rank, beast.athletics,
             beast.natural_weapons["bite"]["skill"],
             beast.natural_weapons["claw"]["damage"], beast.leaps),
            (True, 12, 80, 60, "1D3", True),
        )

    def test_the_rabbit_holds_its_strike_rank_alone(self):
        # The prototype writes one of the five, the hawk's +19 (DR-T10); the
        # rest are the class's (DR-T8's choice 4).
        rabbit = spawn("rabbit")[0]
        self.assertEqual(_answers(rabbit), (False, 19, None, None, False))
        self.assertEqual(_rows(rabbit), (False, True, False, False, False))


class TestPrey(EvenniaTest):
    """`is_prey()`: a character that is no statue (DR4 (2); WN4)."""

    def test_a_puppeted_character_is_prey(self):
        self.assertTrue(self.char1.has_account)
        self.assertFalse(self.char1.is_statue)
        self.assertIs(self.char1.is_prey(), True)

    def test_a_statue_is_not_prey(self):
        # DRM32. char2 has no session (EvenniaTest puppets char1 alone).
        self.assertFalse(self.char2.has_account)
        self.assertTrue(self.char2.is_statue)
        self.assertIs(self.char2.is_prey(), False)

    def test_a_body_with_no_player_whose_clock_runs_is_prey(self):
        # DRM36. The clock is started through its door, the alarm not set.
        with mock.patch("world.wounds._now", return_value=1_000_000.0), \
                mock.patch("world.wounds.delay"), \
                mock.patch.object(self.char2, "msg"):
            wounds.start_clock(self.char2, "left_arm")
            self.assertFalse(self.char2.has_account)
            self.assertTrue(wounds.holds_body(self.char2))
            self.assertFalse(self.char2.is_statue)
            self.assertIs(self.char2.is_prey(), True)

    def test_a_creature_is_not_prey(self):
        # DRM33: a creature is a body, and no body but a character is prey.
        beast = create_object(Creature, key="testbeast")
        self.assertTrue(beast.is_body())
        self.assertIs(beast.is_prey(), False)

    def test_a_stone_is_not_prey(self):
        stone = create_object(Object, key="stone", location=self.room1)
        self.assertIs(stone.is_prey(), False)


class TestTemper(EvenniaTest):
    """`has_temper()`: a creature by its field, everything else no (DR4 (1))."""

    def test_a_creature_given_a_temper_has_one(self):
        beast = create_object(Creature, key="testbeast")
        beast.attributes.add("temper", True)
        self.assertIs(beast.has_temper(), True)

    def test_a_bare_creature_has_none_and_asking_writes_no_row(self):
        # DRM34 and DRM35, through the question rather than the field.
        beast = create_object(Creature, key="testbeast")
        self.assertIs(beast.has_temper(), False)
        self.assertFalse(beast.attributes.has("temper"))

    def test_the_rabbit_has_none(self):
        rabbit = spawn("rabbit")[0]
        self.assertIs(rabbit.has_temper(), False)

    def test_a_character_and_a_stone_have_none(self):
        stone = create_object(Object, key="stone", location=self.room1)
        self.assertEqual(
            (self.char1.has_temper(), self.char2.has_temper(), stone.has_temper()),
            (False, False, False),
        )

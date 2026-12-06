"""
The body's Strike Rank, read for the opening beat (Dangerous Rooms
Decomposition DR-T10; Combat Design DR6 (2), DR9 (1), ML3; MLD8).

`opening_wait` asks the body, by one name on both kinds:
`strike_rank_value()`. A character answers `body.derived(self)["strike_rank"]`,
None without the five characteristics; a creature answers its field,
`strike_rank`, None on the class and set by the prototype. The rabbit's
prototype gives the hawk's +19 (Monsters of Legend p. 113). A body with no
Strike Rank has no opening: `opening_wait` answers None, and `begin`
answers None before the slot is asked, writing and saying nothing.

- **TestTheReader** -- a character reads `derived`, and None without the
  characteristics; a bare creature None, with no row written by the read;
  a creature given +12 reads it; a spawned rabbit reads +19 and holds the
  row.
- **TestTheWait** -- ML3's scale for a creature: +12 waits 2.83 to 1.33
  seconds, the rabbit's +19 1.67 to the floor; a creature's hold is still
  read (MLD7); a bare creature has no wait. A character's wait is
  tests/test_melee_beat.py's `TestOpeningWait`, through `derived` as before.
- **TestNoOpening** -- `begin` for a creature with no Strike Rank answers
  None: no slot, no intent, no line.

Red before green: against `8482f14` `opening_wait` on a creature raises
`TypeError`, `derived` answering None for it; the reader does not exist;
the rabbit reads None.

    evennia test --settings settings.py tests.test_melee_strike_rank
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from typeclasses.creatures import Creature
from world import melee, timed_actions
from tests.test_melee_beat import DIE, heard, _Beat
from tests.test_melee_exchange import START

DERIVED = "world.body.derived"


class _Bodies(_Beat):
    """char1, a bare creature and the creature `beast(strike_rank)` makes."""

    def beast(self, strike_rank=None):
        beast = create_object(Creature, key="beast", location=self.room1)
        self.addCleanup(lambda: beast.pk and beast.delete())
        if strike_rank is not None:
            beast.strike_rank = strike_rank
        return beast

    def wait(self, body, die):
        with mock.patch(DIE, return_value=die):
            return melee.opening_wait(body)


class TestTheReader(_Bodies):

    def test_a_character_reads_derived(self):
        with mock.patch(DERIVED, return_value={"strike_rank": 7}):
            self.assertEqual(self.char1.strike_rank_value(), 7)

    def test_a_character_without_the_characteristics_has_none(self):
        with mock.patch(DERIVED, return_value=None):
            self.assertIsNone(self.char1.strike_rank_value())

    def test_a_bare_creature_has_none_and_the_read_writes_no_row(self):
        beast = self.beast()
        self.assertIsNone(beast.strike_rank_value())
        self.assertFalse(beast.attributes.has("strike_rank"))

    def test_a_creature_reads_its_field(self):
        self.assertEqual(self.beast(12).strike_rank_value(), 12)

    def test_the_rabbit_has_the_hawks(self):
        rabbit = self.rabbit()
        self.assertEqual(rabbit.strike_rank_value(), 19)
        self.assertTrue(rabbit.attributes.has("strike_rank"))


class TestTheWait(_Bodies):

    def test_plus_12(self):
        beast = self.beast(12)
        for die, seconds in ((1, 17 / 6), (10, 4 / 3)):
            with self.subTest(die=die):
                self.assertAlmostEqual(self.wait(beast, die), seconds)

    def test_the_rabbit(self):
        rabbit = self.rabbit()
        for die, seconds in ((1, 5 / 3), (10, melee.OPENING_FLOOR)):
            with self.subTest(die=die):
                self.assertAlmostEqual(self.wait(rabbit, die), seconds)

    def test_a_creatures_hold_puts_the_first_blow_later(self):
        rabbit = self.rabbit()
        rabbit.ndb.melee_hold_until = START + 4.0
        self.assertAlmostEqual(self.wait(rabbit, 10), 4.0)

    def test_no_strike_rank_no_wait(self):
        self.assertIsNone(self.wait(self.beast(), 10))


class TestNoOpening(_Bodies):

    def test_begin_writes_and_says_nothing(self):
        beast = self.beast()
        with heard(self.char1) as seen, mock.patch(DIE, return_value=5):
            self.assertIsNone(melee.begin(beast, self.char1))
        self.assertFalse(timed_actions.is_busy(beast))
        self.assertIsNone(melee.intent_of(beast))
        self.assertEqual(seen[self.char1], [])

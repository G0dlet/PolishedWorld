"""
A body that shivers or swelters is seen. Cold and Heat, Task TH-T5
(docs/PolishedWorld_Cold_And_Heat_Decomposition.md, KP2, THD6).

WHY THIS MODULE EXISTS
----------------------
A cloak handed over is the obvious answer to someone else's cold, and nobody
can hand one to a body that shows nothing. A look has one more line, at the two
ends alone: at every word it would stand under most people one looks at.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The line at *very cold* and at *sweltering*, and at none of the five words
  between them.
- The name as the looker knows it: a stranger's short description with a
  capital, a recognised name, and one's own.
- Where it stands: after the clothes, before what the hands hold and the
  ground the body lies on.
- It is read live: a body that has stepped in from the snow no longer
  shivers, whatever the last tick set.
- A statue shows nothing; a body a wound keeps senseless still shivers.

The lines are typed here by hand and not read from `thermal`. Both characters
count as puppeted (`_accounts`), but in the statue's test.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_comfort_seen
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaTest

from tests.names_fixture import describe, shown
from tests.test_fight_leave import _accounts
from world import fight, gear, thermal

WORN = "world.thermal.worn_warmth"
SHIVERS = " is shivering, blue about the lips."
SWEATS = " is flushed and running with sweat."


def _capital(name):
    return name[:1].upper() + name[1:]


class _Seen(EvenniaTest):
    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)

    def look(self, body, looker, regime="cold", worn=0):
        body.location.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            return strip_ansi(body.return_appearance(looker)).splitlines()

    def seen(self, *args, **kwargs):
        """The lines of the look that speak of the cold or the heat."""
        return [line for line in self.look(*args, **kwargs)
                if line.endswith((SHIVERS, SWEATS))]


class TestALivingBody(_Seen):
    def setUp(self):
        super().setUp()
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)

    def test_the_two_ends(self):
        name = _capital(shown(self.char2))
        self.assertEqual(self.seen(self.char2, self.char1), [name + SHIVERS])
        self.assertEqual(self.seen(self.char2, self.char1, "hot", 4), [name + SWEATS])

    def test_at_no_other_word(self):
        for regime, worn, word in (
            ("cold", 2, "cold"), ("cold", 3, "chilly"), ("cold", 5, "comfortable"),
            ("hot", 2, "warm"), ("hot", 3, "hot"),
        ):
            with self.subTest(word=word):
                self.assertEqual(self.seen(self.char2, self.char1, regime, worn), [])
                with mock.patch(WORN, return_value=worn):       # receipt
                    self.assertEqual(thermal.comfort_of(self.char2).word, word)

    def test_a_looker_who_knows_the_body_reads_the_name(self):
        self.char1.recog.add(self.char2, "Mia")
        self.assertEqual(self.seen(self.char2, self.char1), ["Mia" + SHIVERS])

    def test_ones_own_look(self):
        self.assertEqual(self.seen(self.char1, self.char1), [self.char1.key + SHIVERS])

    def test_after_the_clothes_and_before_the_rest(self):
        club = spawn("club")[0]
        club.location = self.char2
        gear.hold(self.char2, club)
        with mock.patch.object(fight, "lies", return_value=True):
            lines = self.look(self.char2, self.char1)
        order = [next(i for i, line in enumerate(lines) if words in line)
                 for words in (" is wearing ", SHIVERS, " is holding ", "lies on the ground")]
        self.assertEqual(order, sorted(order))

    def test_it_is_read_and_not_remembered(self):
        self.room1.db.thermal_regime = "cold"
        thermal.apply_thermal_stress(self.char2)
        self.char2.location = self.room2
        self.assertTrue(self.char2.buffs.has("cold_stress"))    # receipt
        self.assertEqual(self.seen(self.char2, self.char1, "temperate"), [])

    def test_a_senseless_body_still_shivers(self):
        with mock.patch("world.wounds.lies_senseless", return_value=True):
            self.assertEqual(len(self.seen(self.char2, self.char1)), 1)


class TestAStatue(_Seen):
    def test_a_statue_shows_nothing(self):
        self.assertTrue(self.char2.is_statue)                   # receipt
        self.assertEqual(self.seen(self.char2, self.char1), [])
        self.assertIn("statue", self.look(self.char2, self.char1)[0])

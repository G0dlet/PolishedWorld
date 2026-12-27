"""
A body that shivers or swelters is seen. Cold and Heat, Task TH-T5
(docs/PolishedWorld_Cold_And_Heat_Decomposition.md, KP2, THD6).

WHY THIS MODULE EXISTS
----------------------
A cloak handed over is the obvious answer to someone else's cold, and nobody
can hand one to a body that shows nothing. A look says one thing more, at the
two ends alone: at every word it would stand under most people one looks at.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The sentence at *very cold* and at *sweltering*, and at none of the five words
  between them.
- *They are* to another and *you are* to oneself; the name is the title's
  (tests/test_look_one_text.py).
- Where it stands: after the clothes and what the hands hold, before the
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

import re
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaTest

from tests.names_fixture import describe
from tests.test_fight_leave import _accounts
from world import fight, gear, thermal

WORN = "world.thermal.worn_warmth"
SHIVERS = " are shivering, blue about the lips."
SWEATS = " are flushed and running with sweat."


class _Seen(EvenniaTest):
    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)

    def look(self, body, looker, regime="cold", worn=0):
        body.location.db.thermal_regime = regime
        with mock.patch(WORN, return_value=worn):
            return strip_ansi(body.return_appearance(looker)).splitlines()

    def seen(self, *args, **kwargs):
        """The sentences of the look that speak of the cold or the heat."""
        return re.findall(rf"\w+(?:{SHIVERS}|{SWEATS})", " ".join(self.look(*args, **kwargs)))


class TestALivingBody(_Seen):
    def setUp(self):
        super().setUp()
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)

    def test_the_two_ends(self):
        self.assertEqual(self.seen(self.char2, self.char1), ["They" + SHIVERS])
        self.assertEqual(self.seen(self.char2, self.char1, "hot", 4), ["They" + SWEATS])

    def test_at_no_other_word(self):
        for regime, worn, word in (
            ("cold", 2, "cold"), ("cold", 3, "chilly"), ("cold", 5, "comfortable"),
            ("hot", 2, "warm"), ("hot", 3, "hot"),
        ):
            with self.subTest(word=word):
                self.assertEqual(self.seen(self.char2, self.char1, regime, worn), [])
                with mock.patch(WORN, return_value=worn):       # receipt
                    self.assertEqual(thermal.comfort_of(self.char2).word, word)

    def test_ones_own_look(self):
        self.assertEqual(self.seen(self.char1, self.char1), ["You" + SHIVERS])

    def test_after_the_clothes_and_the_hands_and_before_the_rest(self):
        club = spawn("club")[0]
        club.location = self.char2
        gear.hold(self.char2, club)
        with mock.patch.object(fight, "lies", return_value=True):
            text = " ".join(self.look(self.char2, self.char1))
        order = [text.index(words)
                 for words in (" wearing ", " holding ", SHIVERS, " lying on the ground")]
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

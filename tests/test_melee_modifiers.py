"""
The blow's situational modifiers (Close Combat Decomposition ML-T12; ML10,
ML13, HB1, HB3). One function sums the rows that apply to a blow and says
when it is a critical with no roll.
- **TestThePhysicalRow** -- each body's own `physical_modifier()`, on its
  own side.
- **TestTheMinimum** -- -5 a point of STR and of DEX under the item's row
  (core p. 101): the attacker's for the weapon, the defender's for the
  parry; one point, three points, both, at the minimum, None, unarmed.
- **TestSurprised** -- +20 while the defender's stamp runs (HB3); not at
  its end, not when the attacker carries it.
- **TestHelpless** -- a critical with no roll (HB1), not +20.
- **TestACreature** -- the rabbit's 0, as defender and as attacker.
- **TestTogether** -- the three rows summed.
Every answer is compared whole with a `Modifiers`. Only `world.melee._now`
is patched; char1 and char2 have STR and DEX 10, set lower where a test
needs it. The items are spawned and carried, not held: the hands are
`fighting_with`'s.
Red before green: against `110bd4f` the module cannot be imported; three
points under STR is the first test written.

    evennia test --settings settings.py tests.test_melee_modifiers
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from world import creature_wounds
from world.melee import (
    MINIMUM_PENALTY, SURPRISED_BONUS, Modifiers, ROUND_SECONDS, modifiers)

CHARACTER = "typeclasses.characters.Character"
START = 1000.0


class _Blow(EvenniaCommandTest):
    """A clock the test moves, items to strike with, and a rabbit."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.now = START
        clock = mock.patch("world.melee._now", side_effect=lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)

    def item(self, prototype_key, owner):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = owner
        return obj

    def rabbit(self):
        rabbit = spawn("rabbit")[0]
        self.addCleanup(lambda: rabbit.pk and rabbit.delete())
        rabbit.location = self.room1
        return rabbit

    def set_stats(self, char, strength=10, dex=10):
        char.stats.str.base = strength
        char.stats.dex.base = dex

    def debilitated(self, char):
        char.traits.fatigue.current = 0
        modifier = char.physical_modifier()
        self.assertLess(modifier, 0)                    # premise
        return modifier


class TestThePhysicalRow(_Blow):
    def test_the_attackers_own_is_on_the_attack(self):
        own = self.debilitated(self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(own, 0, False))

    def test_the_defenders_own_is_on_the_defence(self):
        own = self.debilitated(self.char2)
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, own, False))


class TestTheMinimum(_Blow):
    def test_three_points_under_str_is_three_penalties(self):
        # Red before green; MLM42: one penalty however far under.
        self.set_stats(self.char1, strength=4)
        club = self.item("club", self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, club),
                         Modifiers(3 * MINIMUM_PENALTY, 0, False))

    def test_one_point_under_is_one_penalty(self):
        self.set_stats(self.char1, strength=6)
        club = self.item("club", self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, club),
                         Modifiers(MINIMUM_PENALTY, 0, False))

    def test_str_and_dex_under_add(self):
        # The quarterstaff needs 7 and 7: one under STR, three under DEX.
        self.set_stats(self.char1, strength=6, dex=4)
        staff = self.item("quarterstaff", self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, staff),
                         Modifiers(4 * MINIMUM_PENALTY, 0, False))

    def test_at_the_minimum_is_nothing(self):
        self.set_stats(self.char1, strength=7, dex=7)
        staff = self.item("quarterstaff", self.char1)
        self.assertEqual(modifiers(self.char1, self.char2, staff),
                         Modifiers(0, 0, False))

    def test_a_minimum_of_none_is_nothing(self):
        # The stone knife needs neither; the club's DEX is None.
        self.set_stats(self.char1, strength=7, dex=1)
        knife = self.item("stone_knife", self.char1)
        club = self.item("club", self.char1)
        self.assertEqual(
            (modifiers(self.char1, self.char2, knife),
             modifiers(self.char1, self.char2, club)),
            (Modifiers(0, 0, False), Modifiers(0, 0, False)))

    def test_unarmed_is_nothing(self):
        self.set_stats(self.char1, strength=1, dex=1)
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, 0, False))

    def test_the_parry_is_the_defenders_own(self):
        # MLM41: the attacker's penalty on the defender.
        self.set_stats(self.char1, strength=4)
        self.set_stats(self.char2, strength=6)
        club = self.item("club", self.char1)
        other = self.item("club", self.char2)
        self.assertEqual(modifiers(self.char1, self.char2, club, other),
                         Modifiers(3 * MINIMUM_PENALTY, MINIMUM_PENALTY, False))


class TestSurprised(_Blow):
    def test_a_surprised_target_gives_the_attack_twenty(self):
        self.char2.ndb.melee_surprised_until = START + ROUND_SECONDS
        self.now = START + ROUND_SECONDS - 0.01
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(SURPRISED_BONUS, 0, False))

    def test_the_stamp_is_over_at_its_time(self):
        self.char2.ndb.melee_surprised_until = START + ROUND_SECONDS
        self.now = START + ROUND_SECONDS
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, 0, False))

    def test_the_attackers_stamp_gives_nothing(self):
        # MLM44: the surprise read from the attacker.
        self.char1.ndb.melee_surprised_until = START + ROUND_SECONDS
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, 0, False))


class TestHelpless(_Blow):
    def test_a_collapsed_target_is_helpless_and_adds_nothing(self):
        # MLM43: helpless returned as +20.
        self.char2.db.collapsed = True
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, 0, True))

    def test_a_standing_target_is_not(self):
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(0, 0, False))

    def test_a_rabbit_out_is_helpless(self):
        rabbit = self.rabbit()
        rabbit.attributes.add(
            creature_wounds.STATE, {"kind": creature_wounds.OUT, "due": START + 60})
        self.assertEqual(modifiers(self.char1, rabbit, None),
                         Modifiers(0, 0, True))


class TestACreature(_Blow):
    def test_a_rabbit_defending_gives_nothing(self):
        self.set_stats(self.char1, strength=6)
        club = self.item("club", self.char1)
        self.assertEqual(modifiers(self.char1, self.rabbit(), club),
                         Modifiers(MINIMUM_PENALTY, 0, False))

    def test_a_rabbit_attacking_unarmed_gives_nothing(self):
        self.assertEqual(modifiers(self.rabbit(), self.char1, None),
                         Modifiers(0, 0, False))


class TestTogether(_Blow):
    def test_the_rows_add(self):
        own = self.debilitated(self.char1)
        self.set_stats(self.char1, strength=4)
        self.set_stats(self.char2, dex=6)
        club = self.item("club", self.char1)
        staff = self.item("quarterstaff", self.char2)
        self.char2.ndb.melee_surprised_until = START + ROUND_SECONDS
        self.assertEqual(
            modifiers(self.char1, self.char2, club, staff),
            Modifiers(own + 3 * MINIMUM_PENALTY + SURPRISED_BONUS,
                      MINIMUM_PENALTY, False))

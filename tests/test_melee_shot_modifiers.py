"""
A shot's situational modifiers (Projectiles Decomposition PJ-T21; PJ5 (3),
Projectile RWP-L6, core p. 141).

`world.melee.modifiers(..., shot=True)` sums a shot's rows and not a
blow's: each body's `physical_modifier()` and the launcher's STR and DEX
minimum as for a blow, then three of p. 141's groups, each on the attack:

- **TestTheSize** -- a rabbit's SIZ 4 is -10 and a wolf's SIZ 10 nothing;
  -10 a point under 5; +10 for every whole 10 above 20, so 29 is nothing;
  the red: a shot at a rabbit is rolled 10 under a shot at a wolf.
- **TestTheTargetsCondition** -- helpless +10, lying -20, and both the
  worst of the two, -20 (RWP-L6).
- **TestTheShootersCondition** -- a shooter that lies is -20, read from
  the shooter and not from the target.
- **TestTheRowsOfABlow** -- a blow's modifiers unchanged: no size, the
  prone rows of p. 135, and the surprised target's +20; none of these
  three is a shot's.
- **TestTheHelplessBody** -- an automatic critical to a blow (HB1), no
  die; to a shot a die, which can miss, with +10; `helpless` False.

char1's DEX is 11, the sling's minimum, so `_minimum` is 0 where a test
does not lower it; char2 has SIZ 12, so her size is nothing. Red before
green: against `bd1ba2a` `modifiers` takes no `shot`, and a shot at a
rabbit is rolled at the chance a shot at a wolf is.

    evennia test --settings settings.py tests.test_melee_shot_modifiers
"""

from evennia.prototypes.spawner import spawn

from tests.test_melee_shot import AIM, _Shot
from world import melee, skillcheck
from world.melee import MINIMUM_PENALTY, Modifiers, ROUND_SECONDS, modifiers


class _ShotModifiers(_Shot):
    """char1's DEX at the sling's minimum, two bullets, a wolf at hand."""

    BULLETS = 2

    def setUp(self):
        super().setUp()
        self.char1.stats.dex.base = 11

    def wolf(self):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room1
        return wolf

    def shot(self, defender=None):
        """The shot's modifiers, char1 at `defender` (char2 when not given)."""
        return modifiers(self.char1, defender or self.char2, self.sling, shot=True)

    def again(self):
        """A round later, both pools full."""
        self.now += ROUND_SECONDS


class TestTheSize(_ShotModifiers):

    def test_a_rabbit_is_ten_under(self):
        rabbit = self.rabbit()
        self.assertEqual(rabbit.size_value(), 4)                # premise
        self.assertEqual(self.shot(rabbit), Modifiers(-10, 0, False))

    def test_a_wolf_is_nothing(self):
        wolf = self.wolf()
        self.assertEqual(wolf.size_value(), 10)                 # premise
        self.assertEqual(self.shot(wolf), Modifiers(0, 0, False))

    def test_ten_a_point_under_five(self):
        rabbit = self.rabbit()
        rabbit.siz = 1
        self.assertEqual(self.shot(rabbit).attack, -40)

    def test_ten_for_every_whole_ten_above_twenty(self):
        for siz, expected in ((20, 0), (29, 0), (30, 10), (40, 20)):
            with self.subTest(siz=siz):
                self.char2.stats.siz.base = siz
                self.assertEqual(self.shot().attack, expected)

    def test_a_shot_at_a_rabbit_is_rolled_under_one_at_a_wolf(self):
        rabbit, wolf = self.rabbit(), self.wolf()
        self.drain(rabbit)
        at_rabbit = self.shoot(rabbit, d100=(95,))
        self.again()
        self.drain(wolf)
        at_wolf = self.shoot(wolf, d100=(95,))
        self.assertEqual((at_rabbit.defence, at_wolf.defence),
                         (melee.NONE, melee.NONE))               # premise
        self.assertEqual((at_rabbit.attack["target"], at_wolf.attack["target"]),
                         (AIM - 10, AIM))


class TestTheTargetsCondition(_ShotModifiers):

    def test_helpless_is_ten_over(self):
        self.char2.db.collapsed = True
        self.assertEqual(self.shot(), Modifiers(10, 0, False))

    def test_lying_is_twenty_under(self):
        melee.fall(self.char2, quiet=True)
        self.assertEqual(self.shot(), Modifiers(-20, 0, False))

    def test_both_is_the_worst_of_the_two(self):
        self.char2.db.collapsed = True
        melee.fall(self.char2, quiet=True)
        self.assertEqual(self.shot(), Modifiers(-20, 0, False))


class TestTheShootersCondition(_ShotModifiers):

    def test_a_shooter_that_lies_is_twenty_under(self):
        melee.fall(self.char1, quiet=True)
        self.assertEqual(self.shot(), Modifiers(-20, 0, False))

    def test_both_lying_is_both_terms(self):
        melee.fall(self.char1, quiet=True)
        melee.fall(self.char2, quiet=True)
        self.assertEqual(self.shot(), Modifiers(-40, 0, False))


class TestTheRowsOfABlow(_ShotModifiers):

    def test_the_minimum_is_a_shots_too(self):
        self.char1.stats.dex.base = 10
        self.assertEqual(self.shot(), Modifiers(MINIMUM_PENALTY, 0, False))

    def test_a_blow_has_no_size(self):
        rabbit = self.rabbit()
        self.assertEqual(modifiers(self.char1, rabbit, None), Modifiers(0, 0, False))

    def test_a_blow_at_a_body_that_lies(self):
        melee.fall(self.char2, quiet=True)
        self.assertEqual(modifiers(self.char1, self.char2, None),
                         Modifiers(melee.PRONE_BONUS, melee.PRONE_PENALTY, False))

    def test_a_surprised_target_is_a_blows_alone(self):
        setattr(self.char2.ndb, melee._SURPRISED, self.now + ROUND_SECONDS)
        self.assertEqual(modifiers(self.char1, self.char2, None).attack,
                         melee.SURPRISED_BONUS)                  # premise
        self.assertEqual(self.shot(), Modifiers(0, 0, False))


class TestTheHelplessBody(_ShotModifiers):

    def setUp(self):
        super().setUp()
        self.char2.db.collapsed = True

    def test_a_blow_is_a_critical_with_no_die(self):
        record = self.strike(dice=(2,))
        self.assertEqual((record.defence, record.hit, record.attack, record.levels),
                         (melee.HELPLESS, True, None, 2))
        self.assertEqual(self.d100.call_count, 0)
        self.assertTrue(modifiers(self.char1, self.char2, None).helpless)

    def test_a_shot_rolls_with_ten_over(self):
        record = self.shoot(d100=(60,), dice=(4,))
        self.assertEqual((record.defence, record.hit, record.attack["target"]),
                         (melee.HELPLESS, True, AIM + 10))
        self.assertEqual(record.attack["result"], skillcheck.SUCCESS)
        self.assertFalse(self.shot().helpless)

    def test_a_shot_can_miss(self):
        record = self.shoot(d100=(95,))
        self.assertEqual((record.defence, record.hit), (melee.HELPLESS, False))

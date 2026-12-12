"""
What a body shoots with (Projectiles Decomposition PJ-T8; PJD11 (3), PJ10 (5)).

`world.melee.shooting_with(body)` asks the body, `body.shooting_with()`,
as `fighting_with` does (MLD8). A character answers
`melee.launcher_from_hands(self)`: the first usable launcher it holds, the
right hand before the left, its ranged style, and the first item of its
kind the body carries itself (`gear.carried_of_kind`); None for a body
that holds no usable launcher. A creature answers None: a creature never
shoots (PJ10 (5)). Every answer is compared whole with a `ShootingWith`,
so a field in the wrong place fails. One class per case:

- **TestASling** -- alone, with no bullet and with bullets; a bullet in a
  sack is not carried itself; with a shield in either hand; two slings.
- **TestNoLauncher** -- a broken sling, beside a whole one; a useless arm;
  empty hands; a club; a shield alone.
- **TestABow** -- its style, and no item, its kind having none.
- **TestACreature** -- a wolf, whose bite `fighting_with` still answers.
- **TestFromHandsUnchanged** -- every hold above answers `from_hands` as
  it did before this reader (a sling is held outside the style).
- No trait is made.

Red before green: against `c61f1dd` `ShootingWith` and `shooting_with`
do not exist, and the module fails to import.

    evennia test --settings settings.py tests.test_melee_shooting_with
"""

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from world import gear
from world.melee import (
    FightingWith,
    ShootingWith,
    fighting_with,
    from_hands,
    launcher_from_hands,
    shooting_with,
)

CHARACTER = "typeclasses.characters.Character"

SLING = "style_sling"
BOW = "style_bow"
MACE = "style_mace_shield"
KNIFE = "style_knife"


class _Holding(EvenniaCommandTest):
    """char1 holds what each test puts in its hands."""

    character_typeclass = CHARACTER

    def carried(self, prototype_key, location=None):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = location or self.char1
        return obj

    def holding(self, right=None, left=None):
        """Put `right` and `left` in those hands, by `gear.hold`."""
        for hand, key in (("right", right), ("left", left)):
            if key is None:
                continue
            obj = key if not isinstance(key, str) else self.carried(key)
            taken, reason = gear.hold(self.char1, obj, hand)
            self.assertIsNone(reason, reason)     # premise
            setattr(self, hand, obj)
        return shooting_with(self.char1)

    def broken(self, prototype_key):
        obj = self.carried(prototype_key)
        obj.condition = 0
        self.assertFalse(gear.usable(obj))         # premise
        return obj


class TestASling(_Holding):
    def test_a_sling_alone_and_no_bullet(self):
        self.assertEqual(self.holding(right="sling"),
                         ShootingWith(SLING, self.right, None))

    def test_the_first_bullet_carried(self):
        first, second = self.carried("sling_bullet"), self.carried("sling_bullet")
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), (first, second))
        self.assertEqual(self.holding(right="sling"),
                         ShootingWith(SLING, self.right, first))

    def test_a_bullet_in_a_sack_is_not_carried_itself(self):
        sack = self.carried("sack")
        self.carried("sling_bullet", location=sack)
        self.assertEqual(self.holding(left="sling"),
                         ShootingWith(SLING, self.left, None))

    def test_a_sling_and_a_shield(self):
        self.assertEqual(self.holding(right="sling", left="target_shield"),
                         ShootingWith(SLING, self.right, None))

    def test_a_shield_and_a_sling(self):
        self.assertEqual(self.holding(right="target_shield", left="sling"),
                         ShootingWith(SLING, self.left, None))

    def test_two_slings_the_right_before_the_left(self):
        self.assertEqual(self.holding(right="sling", left="sling"),
                         ShootingWith(SLING, self.right, None))

    def test_the_same_name_on_the_body(self):
        self.holding(right="sling")
        self.assertEqual(self.char1.shooting_with(), launcher_from_hands(self.char1))


class TestNoLauncher(_Holding):
    def test_a_broken_sling(self):
        self.assertIsNone(self.holding(right=self.broken("sling")))

    def test_a_broken_sling_beside_a_whole_one(self):
        self.assertEqual(self.holding(right=self.broken("sling"), left="sling"),
                         ShootingWith(SLING, self.left, None))

    def test_a_useless_arm(self):
        self.holding(right="sling")
        self.char1.db.wound_states = {"right_arm": "maimed"}
        self.assertIsNone(shooting_with(self.char1))

    def test_empty_hands(self):
        self.assertIsNone(shooting_with(self.char1))

    def test_a_club(self):
        self.assertIsNone(self.holding(right="club"))

    def test_a_shield_alone(self):
        self.assertIsNone(self.holding(left="target_shield"))


class TestABow(_Holding):
    def test_a_bow_and_no_item_of_its_kind(self):
        self.assertFalse(gear.any_of_kind("arrow"))  # premise
        bow = self.carried("bow")
        gear.hold(self.char1, bow)
        self.assertEqual(shooting_with(self.char1), ShootingWith(BOW, bow, None))


class TestACreature(_Holding):
    def test_a_wolf_shoots_with_nothing(self):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room1
        self.assertIsNotNone(fighting_with(wolf).main)  # premise: its bite
        self.assertIsNone(shooting_with(wolf))

    def test_a_creature_with_no_natural_weapon(self):
        from typeclasses.creatures import Creature

        beast = create_object(Creature, key="testbeast", location=self.room1)
        self.assertIsNone(shooting_with(beast))


class TestFromHandsUnchanged(_Holding):
    """What `attack` reads is what it read before this reader."""

    def test_a_sling_alone(self):
        self.holding(right="sling")
        self.assertEqual(from_hands(self.char1),
                         FightingWith(None, None, None, (self.right,)))

    def test_a_sling_and_a_shield(self):
        self.holding(right="sling", left="target_shield")
        self.assertEqual(from_hands(self.char1),
                         FightingWith(KNIFE, self.left, None, (self.right,)))

    def test_a_shield_and_a_sling(self):
        self.holding(right="target_shield", left="sling")
        self.assertEqual(from_hands(self.char1),
                         FightingWith(KNIFE, self.right, None, (self.left,)))

    def test_a_broken_sling(self):
        self.holding(right=self.broken("sling"))
        self.assertEqual(from_hands(self.char1),
                         FightingWith(None, None, None, (self.right,)))

    def test_a_bow(self):
        bow = self.carried("bow")
        gear.hold(self.char1, bow)
        self.assertEqual(from_hands(self.char1), FightingWith(None, None, None, (bow,)))

    def test_a_sling_and_a_club(self):
        self.holding(right="sling", left="club")
        self.assertEqual(from_hands(self.char1),
                         FightingWith(MACE, self.left, None, (self.right,)))

    def test_a_useless_arm(self):
        self.holding(right="sling")
        self.char1.db.wound_states = {"right_arm": "maimed"}
        self.assertEqual(from_hands(self.char1), FightingWith(None, None, None, ()))


class TestNoTrait(_Holding):
    def test_no_trait_is_made(self):
        self.carried("sling_bullet")
        self.holding(right="sling")
        bow = self.carried("bow")
        gear.hold(self.char1, bow)
        shooting_with(self.char1)
        self.assertEqual(
            [key for key in self.char1.skills.all() if key.startswith("style_")], [])

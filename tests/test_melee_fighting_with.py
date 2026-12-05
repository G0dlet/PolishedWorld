"""
What is fought with (Close Combat Decomposition ML-T10; MLD6, ML11, ML13).

`world.melee.fighting_with(body)` answers the style, the main item, the
second hand and what is held outside them, from `gear.held` alone. Every
answer is compared whole with a `FightingWith`, so a field in the wrong
place fails. One class per rule:

- **TestTheMainWeapon** -- the first usable weapon that is not a shield
  and has a close-combat style, the right hand before the left; a broken
  weapon, a shield beside a weapon and a bow or a sling are passed over.
- **TestTheSecondHand** -- counted only for the style's `second` type,
  usable: a club and a shield, a knife and a shield (DRD11).
- **TestAShieldAlone** -- the best of the styles that name a shield, ties
  in the table's order, so *Knife* when none is trained; *Knife* the
  highest; another shield held outside; a useless arm.
- **TestUnarmed** -- nothing usable is Unarmed; a creature holds nothing;
  no trait is made.
- **TestTheNameLinesUp** -- a style's row in `sheet`, `skills` and
  `progress` has its number in Athletics' column (BACKLOG *`sheet` and
  `skills` give a skill's name 14 characters*).

The weapons are spawned from their prototypes, so their rows are the real
ones; a broken one has condition 0.

Red before green: against `a4f7466` `fighting_with` does not exist; the
knife and the shield are the first test written. Against `13c1966`
(DR-T7) a knife and a shield have no second hand, a shield alone that
nothing has trained is *Mace and Shield*, and a trained *Knife* is not a
shield's style.

    evennia test --settings settings.py tests.test_melee_fighting_with
"""

import re

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from commands.character_commands import CmdProgress, CmdSheet, CmdSkills
from typeclasses.creatures import Creature
from world import gear, skill_base
from world.melee import FightingWith, fighting_with

CHARACTER = "typeclasses.characters.Character"

KNIFE = "style_knife"
MACE = "style_mace_shield"
SPEAR = "style_spear_shield"


class _Holding(EvenniaCommandTest):
    """char1 holds what each test puts in its hands."""

    character_typeclass = CHARACTER

    def carried(self, prototype_key):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = self.char1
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
        return fighting_with(self.char1)

    def broken(self, prototype_key):
        obj = self.carried(prototype_key)
        obj.condition = 0
        self.assertFalse(gear.usable(obj))         # premise
        return obj


class TestTheMainWeapon(_Holding):
    def test_a_club_is_mace_and_shield(self):
        self.assertEqual(self.holding(right="club"),
                         FightingWith(MACE, self.right, None, ()))

    def test_a_quarterstaff_is_one_item_in_both_hands(self):
        staff = self.carried("quarterstaff")
        gear.hold(self.char1, staff)
        self.assertEqual(gear.held(self.char1), {"right": staff, "left": staff})
        self.assertEqual(fighting_with(self.char1),
                         FightingWith("style_staff", staff, None, ()))

    def test_the_right_hand_before_the_left(self):
        self.assertEqual(self.holding(right="club", left="spear"),
                         FightingWith(MACE, self.right, None, (self.left,)))

    def test_a_shield_is_not_the_main_weapon_beside_a_club(self):
        self.assertEqual(self.holding(right="target_shield", left="club"),
                         FightingWith(MACE, self.left, self.right, ()))

    def test_a_broken_weapon_is_passed_over(self):
        self.assertEqual(self.holding(right=self.broken("club"), left="stone_knife"),
                         FightingWith("style_knife", self.left, None, (self.right,)))

    def test_a_bow_has_no_close_style(self):
        bow = self.carried("bow")
        gear.hold(self.char1, bow)
        self.assertEqual(fighting_with(self.char1),
                         FightingWith(None, None, None, (bow,)))

    def test_a_sling_in_the_right_hand_leaves_the_club_in_the_left(self):
        self.assertEqual(self.holding(right="sling", left="club"),
                         FightingWith(MACE, self.left, None, (self.right,)))


class TestTheSecondHand(_Holding):
    def test_a_club_and_a_shield(self):
        self.assertEqual(self.holding(right="club", left="target_shield"),
                         FightingWith(MACE, self.right, self.left, ()))

    def test_a_knife_and_a_shield(self):
        self.assertEqual(self.holding(right="stone_knife", left="target_shield"),
                         FightingWith(KNIFE, self.right, self.left, ()))

    def test_a_knife_beside_a_club_is_held_outside(self):
        self.assertEqual(self.holding(right="club", left="stone_knife"),
                         FightingWith(MACE, self.right, None, (self.left,)))

    def test_a_broken_shield_is_not_the_second_hand(self):
        self.assertEqual(self.holding(right="club", left=self.broken("target_shield")),
                         FightingWith(MACE, self.right, None, (self.left,)))


class TestAShieldAlone(_Holding):
    def test_the_best_style_that_names_a_shield(self):
        skill_base.ensure_style(self.char1, SPEAR).mod = 20
        self.assertEqual(self.holding(left="target_shield"),
                         FightingWith(SPEAR, self.left, None, ()))

    def test_knife_the_highest(self):
        skill_base.ensure_style(self.char1, SPEAR).mod = 10
        skill_base.ensure_style(self.char1, KNIFE).mod = 20
        self.assertEqual(self.holding(left="target_shield"),
                         FightingWith(KNIFE, self.left, None, ()))

    def test_none_trained_is_the_table_order(self):
        self.assertEqual(self.holding(left="target_shield"),
                         FightingWith(KNIFE, self.left, None, ()))

    def test_two_shields_have_no_second_hand(self):
        self.assertEqual(self.holding(right="target_shield", left="target_shield"),
                         FightingWith(KNIFE, self.right, None, (self.left,)))

    def test_a_useless_right_arm_leaves_the_shield(self):
        club, shield = self.carried("club"), self.carried("target_shield")
        gear.hold(self.char1, club, "right")
        gear.hold(self.char1, shield, "left")
        self.char1.db.wound_states = {"right_arm": "maimed"}
        self.assertEqual(fighting_with(self.char1),
                         FightingWith(KNIFE, shield, None, ()))


class TestUnarmed(_Holding):
    def test_empty_hands(self):
        self.assertEqual(fighting_with(self.char1), FightingWith(None, None, None, ()))

    def test_a_torch_is_held_outside(self):
        torch = create_object("typeclasses.objects.Object", key="torch",
                              location=self.char1)
        self.addCleanup(lambda: torch.pk and torch.delete())
        self.assertEqual(self.holding(right=torch),
                         FightingWith(None, None, None, (torch,)))

    def test_a_creature_holds_nothing(self):
        beast = create_object(Creature, key="testbeast", location=self.room1)
        self.assertEqual(fighting_with(beast), FightingWith(None, None, None, ()))

    def test_no_trait_is_made(self):
        self.holding(left="target_shield")
        self.holding(right="club")
        self.assertEqual(
            [key for key in self.char1.skills.all() if key.startswith("style_")], [])


class TestTheNameLinesUp(_Holding):
    """The longest style's number stands under Athletics'."""

    def assert_lined_up(self, out):
        columns = {}
        for name in ("Athletics", "Spear and Shield"):
            rows = [line for line in out.splitlines()
                    if re.match(rf"\s+{name}\s+\d+%", line)]
            self.assertEqual(len(rows), 1, out)
            columns[name] = rows[0].index("%")
        self.assertEqual(columns["Spear and Shield"], columns["Athletics"], out)

    def setUp(self):
        super().setUp()
        skill_base.ensure_style(self.char1, SPEAR)

    def test_sheet(self):
        self.assert_lined_up(self.call(CmdSheet(), "", caller=self.char1))

    def test_skills(self):
        self.assert_lined_up(self.call(CmdSkills(), "", caller=self.char1))

    def test_progress(self):
        self.assert_lined_up(self.call(CmdProgress(), "", caller=self.char1))

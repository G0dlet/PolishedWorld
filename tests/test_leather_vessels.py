"""
The leather vessels (Water Vessels Decomposition VC2; VSD4, VSD5).

VS-T2: a tanner's leather and a length of twine become a skin of eight
draughts, learned from a scroll. Each class names the mistake it presses on:

    TestTheRecipe        the recipe asks for the wrong things, is open to
                         anyone, or leaves its ingredients behind.
    TestTheBands         the make does not decide how much the skin holds and
                         how many fills it lasts, or the skin borrows the
                         gourd's numbers.
    TestWhichSkin        two skins in one pack and the wrong one is chosen
                         for the player, or neither can be named.
    TestTheSkinInUse     the skin is made full, or is not drunk from.

The numbers are written by hand from VSD5's table, not read from the recipe
(lesson 74). The scroll and the count of recipes are held by
tests/test_seeding.py, test_recipe_sources.py and test_min_skill_ladder.py.

    evennia test --settings settings.py tests.test_leather_vessels
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import craft
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdDrink
from commands.foraging_commands import CmdRefill
from typeclasses.consumables import Drink
from world.crafting_quality import POOR_FLOOR
from world.knowledge import render_recipe_detail_by_name

SKIN = "leather waterskin"


class _VesselBase(EvenniaCommandTest):
    character_typeclass = "typeclasses.characters.Character"

    def carry(self, *prototypes):
        things = [spawn(name)[0] for name in prototypes]
        for thing in things:
            thing.location = self.char1
        return things

    def make(self, recipe, *things, face=1):
        """Craft at the recipe's floor with the d100 held on `face`."""
        self.char1.skills.get("craft").current = 40
        with mock.patch("world.skillcheck.randint", return_value=face):
            return craft(self.char1, recipe, *things)


class TestTheRecipe(_VesselBase):

    def test_what_the_recipe_asks_for(self):
        detail = render_recipe_detail_by_name(SKIN)
        for part in ("1x leather", "1x twine", "needle (optional", "40 seconds",
                     "Craft 40% minimum"):
            with self.subTest(part=part):
                self.assertIn(part, detail)

    def test_one_who_has_not_learned_it_keeps_the_ingredients(self):
        things = self.carry("leather", "twine", "bone_needle")
        self.assertFalse(self.char1.knows_recipe(SKIN))
        self.assertFalse(self.make(SKIN, *things))
        self.assertTrue(all(thing.pk for thing in things))

    def test_one_who_has_learned_it_makes_a_skin(self):
        self.char1.learn_recipe(SKIN)
        leather, twine, needle = self.carry("leather", "twine", "bone_needle")
        (skin,) = self.make(SKIN, leather, twine, needle)
        self.assertIs(type(skin), Drink)
        self.assertEqual((skin.key, skin.db.enc, skin.location), (SKIN, 1, self.char1))
        self.assertIsNone(leather.pk)
        self.assertIsNone(twine.pk)
        self.assertTrue(needle.pk)


class TestTheBands(_VesselBase):
    """VSD5's table: draughts, start condition, and the fills that gives."""

    def finished(self, recipe_class, prototype, quality):
        (vessel,) = self.carry(prototype)
        vessel.db.quality = quality
        recipe_class._finalize_item(mock.Mock(), vessel, None)
        return vessel

    def test_the_make_decides_draughts_condition_and_fills(self):
        from world.recipes import LeatherWaterskinRecipe
        for quality, draughts, start, fills in (
                (105, 10, 96, 12), (100, 8, 80, 10), (POOR_FLOOR, 6, 48, 6), (0, 5, 24, 3)):
            with self.subTest(quality=quality):
                skin = self.finished(LeatherWaterskinRecipe, "leather_waterskin", quality)
                self.assertEqual((skin.max_charges, skin.condition), (draughts, start))
                self.assertEqual(skin.condition // Drink.REFILL_WEAR, fills)
                self.assertEqual(skin.charges, 0)

    def test_only_a_superior_make_is_named_so(self):
        from world.recipes import LeatherWaterskinRecipe
        for quality, named in ((105, True), (100, False), (0, False)):
            with self.subTest(quality=quality):
                skin = self.finished(LeatherWaterskinRecipe, "leather_waterskin", quality)
                self.assertEqual("superior leather waterskin" in skin.aliases.all(), named)

    def test_a_craft_goes_through_the_table(self):
        # The two above call the hook; a fumble at the bench shows that the
        # craft does. The prototype alone is a serviceable skin at 100.
        self.char1.learn_recipe(SKIN)
        (skin,) = self.make(SKIN, *self.carry("leather", "twine", "bone_needle"), face=100)
        self.assertEqual((skin.max_charges, skin.condition, skin.charges), (5, 24, 0))


class TestWhichSkin(_VesselBase):
    """VSD4: a vessel is never chosen for a player (SL2)."""

    def setUp(self):
        super().setUp()
        self.gourd, self.skin = self.carry("waterskin", "leather_waterskin")

    def found(self, words):
        return self.char1.search(words, candidates=self.char1.contents, quiet=True)

    def test_each_is_found_by_its_own_name(self):
        for words, vessel in (("waterskin", self.gourd), ("leather waterskin", self.skin),
                              ("leather skin", self.skin)):
            with self.subTest(words=words):
                self.assertEqual(list(self.found(words)), [vessel])

    def test_skin_is_both_and_the_player_is_asked(self):
        self.assertCountEqual(self.found("skin"), [self.gourd, self.skin])
        self.gourd.charges = self.skin.charges = 3
        self.char1.traits.thirst.current = 10
        out = self.call(CmdDrink(), "skin", caller=self.char1)
        self.assertIn("More than one match for 'skin'", out)
        self.assertEqual((self.gourd.charges, self.skin.charges), (3, 3))

    def test_skin_alone_is_enough_with_one_carried(self):
        self.gourd.delete()
        self.assertEqual(list(self.found("skin")), [self.skin])


class TestTheSkinInUse(_VesselBase):

    def test_made_empty_filled_and_drunk_from(self):
        spring = spawn("spring")[0]
        spring.location = self.room1
        (skin,) = self.carry("leather_waterskin")
        self.assertEqual((skin.charges, skin.max_charges), (0, 8))
        self.call(CmdRefill(), "leather skin", "You fill the leather waterskin",
                  caller=self.char1)
        self.assertEqual((skin.charges, skin.condition), (8, 92))
        self.char1.traits.thirst.current = 10
        self.call(CmdDrink(), "leather skin", "You drink from leather waterskin.",
                  caller=self.char1)
        self.assertEqual((skin.charges, self.char1.traits.thirst.current), (7, 25))

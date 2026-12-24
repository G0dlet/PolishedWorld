"""
The leather vessels (Water Vessels Decomposition VC2; VSD4, VSD5).

VS-T2: a tanner's leather and a length of twine become a skin of eight
draughts, learned from a scroll. VS-T3: two pieces of leather, two sticks and
twine become a bucket of twenty. VS-T3b: drunk from straight, the bucket spills
three draughts for each one swallowed (VSD2, amended). Each class names the
mistake it presses on:

    TestTheRecipe        the recipe asks for the wrong things, is open to
                         anyone, or leaves its ingredients behind.
    TestTheBands         the make does not decide how much the skin holds and
                         how many fills it lasts, or the skin borrows the
                         gourd's numbers.
    TestWhichSkin        two skins in one pack and the wrong one is chosen
                         for the player, or neither can be named.
    TestTheSkinInUse     the skin is made full, or is not drunk from.
    TestTheBucketsRecipe the bucket asks for the wrong things, is open to
                         anyone, or is made as a thing one drinks from.
    TestTheBucketsBands  the bucket borrows the skin's numbers.
    TestTheBucketInUse   the bucket does not carry water.
    TestDrinkingFromTheBucket
                         the spill is not taken, is taken from someone who
                         does not drink, or is not told; or the bucket is a
                         better thing to drink from than the gourd.

The numbers are written by hand from VSD5's table, not read from the recipe
(lesson 74). The scroll and the count of recipes are held by
tests/test_seeding.py, test_recipe_sources.py and test_min_skill_ladder.py.

    evennia test --settings settings.py tests.test_leather_vessels
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import craft
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdDrink, CmdEmpty
from commands.foraging_commands import CmdRefill
from tests.test_activity_log import ActivityLogMixin
from typeclasses.consumables import Drink, WaterVessel
from world.crafting_quality import POOR_FLOOR
from world.knowledge import render_recipe_detail_by_name

SKIN = "leather waterskin"
BUCKET = "leather bucket"
BUCKET_THINGS = ("leather", "leather", "stick", "stick", "twine", "bone_needle")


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

    def finished(self, recipe_class, prototype, quality):
        """A spawned vessel put through its recipe's finish at `quality`."""
        (vessel,) = self.carry(prototype)
        vessel.db.quality = quality
        recipe_class._finalize_item(mock.Mock(), vessel, None)
        return vessel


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


class TestTheBucketsRecipe(_VesselBase):

    def test_what_the_recipe_asks_for(self):
        detail = render_recipe_detail_by_name(BUCKET)
        for part in ("2x leather", "2x stick", "1x twine", "needle (optional", "40 seconds",
                     "Craft 40% minimum"):
            with self.subTest(part=part):
                self.assertIn(part, detail)

    def test_one_who_has_not_learned_it_keeps_the_ingredients(self):
        things = self.carry(*BUCKET_THINGS)
        self.assertFalse(self.char1.knows_recipe(BUCKET))
        self.assertFalse(self.make(BUCKET, *things))
        self.assertTrue(all(thing.pk for thing in things))

    def test_one_who_has_learned_it_makes_a_plain_vessel(self):
        self.char1.learn_recipe(BUCKET)
        *materials, needle = self.carry(*BUCKET_THINGS)
        (bucket,) = self.make(BUCKET, *materials, needle)
        self.assertIs(type(bucket), WaterVessel)
        self.assertEqual((bucket.key, bucket.db.enc, bucket.location), (BUCKET, 2, self.char1))
        self.assertFalse(bucket.attributes.has("restore_amount"))
        self.assertTrue(all(thing.pk is None for thing in materials))
        self.assertTrue(needle.pk)


class TestTheBucketsBands(_VesselBase):

    def test_the_make_decides_draughts_condition_and_fills(self):
        from world.recipes import LeatherBucketRecipe
        for quality, draughts, start, fills in (
                (105, 24, 96, 12), (100, 20, 80, 10), (POOR_FLOOR, 16, 48, 6), (0, 12, 24, 3)):
            with self.subTest(quality=quality):
                bucket = self.finished(LeatherBucketRecipe, "leather_bucket", quality)
                self.assertEqual((bucket.max_charges, bucket.condition), (draughts, start))
                self.assertEqual(bucket.condition // WaterVessel.REFILL_WEAR, fills)
                self.assertEqual(bucket.charges, 0)
                self.assertEqual("superior leather bucket" in bucket.aliases.all(),
                                 quality == 105)

    def test_a_craft_goes_through_the_table(self):
        self.char1.learn_recipe(BUCKET)
        (bucket,) = self.make(BUCKET, *self.carry(*BUCKET_THINGS), face=100)
        self.assertEqual((bucket.max_charges, bucket.condition, bucket.charges), (12, 24, 0))


class TestTheBucketInUse(_VesselBase):

    def test_filled_at_the_spring_and_emptied(self):
        spawn("spring")[0].location = self.room1
        (bucket,) = self.carry("leather_bucket")
        self.assertEqual((bucket.charges, bucket.max_charges), (0, 20))
        self.call(CmdRefill(), "bucket", "You fill the leather bucket", caller=self.char1)
        self.assertEqual((bucket.charges, bucket.condition), (20, 92))
        self.call(CmdEmpty(), "bucket", "You upend the leather bucket", caller=self.char1)
        self.assertEqual((bucket.charges, bucket.condition), (0, 92))


class TestDrinkingFromTheBucket(ActivityLogMixin, _VesselBase):
    """VS-T3b: one draught swallowed, three over the side, and it is said."""

    ADVICE = "Pour it into something smaller and you would lose none."

    def setUp(self):
        super().setUp()
        (self.bucket,) = self.carry("leather_bucket")
        self.bucket.water_kind = "fresh"
        self.thirst = self.char1.traits.thirst
        self.thirst.current = 10

    def drink(self):
        """What the drinker reads, the panel's push left out of it."""
        with mock.patch("commands.consumption_commands.client_state.push"):
            return self.call(CmdDrink(), "bucket", caller=self.char1)

    def test_one_draught_is_drunk_three_are_spilled_and_the_line_says_so(self):
        self.bucket.charges = 20
        self.assertEqual(self.drink(), "You tip the leather bucket and drink. Most of it goes "
                                       "down your front. " + self.ADVICE)
        self.assertEqual((self.bucket.charges, self.thirst.current), (16, 25))
        self.assertEqual(self.bucket.condition, 100)   # drinking wears nothing
        (entry,) = self.activity_records("consume")
        self.assertEqual((entry["item"], entry["delta"], entry["charges_left"]),
                         ("leather bucket", 15, 16))

    def test_drunk_from_straight_it_lasts_as_long_as_a_gourd_of_its_make(self):
        # The gourd's draughts by band, written by hand (SL4): what the price
        # was set by, and what a new capacity or a new spill would upset.
        for holds, gourd in ((24, 6), (20, 5), (16, 4), (12, 3)):
            with self.subTest(holds=holds):
                self.bucket.max_charges = self.bucket.charges = holds
                drunk = 0
                # Bounded: a `drink` that takes nothing must fail, not hang.
                while not self.bucket.is_empty() and drunk <= holds:
                    self.thirst.current = 10
                    self.drink()
                    drunk += 1
                self.assertEqual(drunk, gourd)
                self.assertIsNone(self.bucket.held_kind())

    def test_no_more_is_spilled_than_there_is(self):
        dry = "\nThe leather bucket runs dry."
        for held, line in (
                (2, "You tip the leather bucket and drink. Half of it goes down your front. "
                    + self.ADVICE + dry),
                (1, "You tip the leather bucket and drink." + dry)):
            with self.subTest(held=held):
                self.bucket.charges, self.thirst.current = held, 10
                self.assertEqual(self.drink(), line)
                self.assertEqual((self.bucket.charges, self.thirst.current), (0, 25))

    def test_one_who_is_not_thirsty_spills_nothing(self):
        self.bucket.charges = 20
        self.thirst.current = self.thirst.max
        self.assertEqual(self.drink(), "You aren't thirsty.")
        self.assertEqual(self.bucket.charges, 20)

    def test_an_empty_bucket_is_only_empty(self):
        self.assertEqual(self.drink(), "The leather bucket is empty.")

    def test_a_thing_that_holds_no_water_is_refused(self):
        self.carry("leather")
        self.call(CmdDrink(), "piece of leather", "You can't drink from piece of leather.",
                  caller=self.char1)

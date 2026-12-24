"""
Tests for the `recipes` command's mastery views (Recipe Mastery M4.2).

Covered:
* the discipline summary on bare `recipes` -- known = visible (common +
  learned), "N you can teach" through _can_transmit, the title from the highest
  single-recipe count (never the sum), highest tier only
* `recipes <discipline>` -- exact match, resolved before a recipe name, lists
  only visible recipes with "made N (+M)"
* `recipes <name>` -- the Made line after Skill and before Time, the next step
  until the cap, "you can teach this" only for a learned recipe at the
  threshold; the scroll path never shows any of it
* routine work (Trivial Work T3.1) -- the `(routine)` tag on the bare list and
  the "Teaches you:" line in `recipes <name>`, both read on `.current` through
  routine_for; per viewer, and never on a scroll
* the visibility gate -- a recipe not learned is hidden by the list and
  refused by the detail, and one that is learned is shown by both (BACKLOG
  *The recipe visibility gate has no test*)

Counts are seeded with recipe_mastery.add, not driven crafts: the command only
reads the count, and crafts driven through self.call are slow and have their
own gaps (Testing Ref).

Output from self.call has colour codes stripped; the regexes allow any run of
spaces where the renderer pads a label, so the tests pin words, not columns.
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import (
    _load_recipes,
    _RECIPE_CLASSES,
)
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.crafting_commands import CmdRecipes
from typeclasses.characters import KNOWN_RECIPE_CATEGORY
from world.crafting_base import MongooseCraftRecipe
from world.recipes import (
    BackpackRecipe,
    ClothRecipe,
    LeatherBootsRecipe,
    LeatherRecipe,
    TentRecipe,
    TwineRecipe,
    WaterskinRecipe,
)

LEATHER = LeatherRecipe.name
BOOTS = LeatherBootsRecipe.name
WATERSKIN = WaterskinRecipe.name
BACKPACK = BackpackRecipe.name


class _RecipesTestBase(EvenniaCommandTest):
    character_typeclass = "typeclasses.characters.Character"

    def recipes(self, args=""):
        return self.call(CmdRecipes(), args, caller=self.char1)

    def made(self, name, count):
        self.char1.recipe_mastery.add(name, count)


class TestRecipesSummary(_RecipesTestBase):
    """Bare `recipes`: one line per discipline after the list."""

    def test_fresh_character_counts_visible_recipes_in_order(self):
        out = self.recipes()
        # leatherwork: sling + waterskin are common; the seven learnable ones
        # are hidden and must not be counted.
        self.assertRegex(out, r"Leatherwork: 2 known\n")
        self.assertRegex(out, r"Stonework: 4 known\n")
        self.assertNotIn("you can teach", out)
        order = [out.index(f"{d}:") for d in
                 ("Weaving", "Leatherwork", "Stonework", "Bonework", "Woodwork")]
        self.assertEqual(order, sorted(order))

    def test_two_learned_recipes_add_to_known(self):
        self.char1.learn_recipe(LEATHER)
        self.char1.learn_recipe(BOOTS)
        self.assertRegex(self.recipes(), r"Leatherwork: 4 known\n")

    def test_teach_count_is_learned_recipes_at_threshold(self):
        self.char1.learn_recipe(LEATHER)
        self.char1.learn_recipe(BOOTS)
        self.made(LEATHER, 5)
        self.made(BOOTS, 4)
        self.made(WATERSKIN, 5)  # common: nothing to transmit, never counted
        self.assertIn("Leatherwork: 4 known, 1 you can teach.", self.recipes())

    def test_apprentice_at_five_on_one_recipe(self):
        self.made(WATERSKIN, 5)
        self.assertIn("Leatherwork: 2 known. Apprentice Leatherworker", self.recipes())

    def test_title_is_not_the_sum(self):
        # 3 + 3 = 6 would be Apprentice if counts were summed (RM21).
        self.char1.learn_recipe(LEATHER)
        self.char1.learn_recipe(BOOTS)
        self.made(LEATHER, 3)
        self.made(BOOTS, 3)
        out = self.recipes()
        self.assertRegex(out, r"Leatherwork: 4 known\n")
        self.assertNotIn("Apprentice", out)

    def test_highest_tier_only(self):
        for total, rank in ((10, "Journeyman"), (19, "Journeyman"), (20, "Master")):
            with self.subTest(total=total):
                self.char1.attributes.remove("recipe_mastery")
                self.made(WATERSKIN, total)
                out = self.recipes()
                self.assertIn(f"{rank} Leatherworker", out)
                for other in {"Apprentice", "Journeyman", "Master"} - {rank}:
                    self.assertNotIn(other, out)


class TestTheVisibilityGate(_RecipesTestBase):
    """
    One rule, *common, or learned by this caller*, is written twice: in the
    list (`_visible_recipes`) and in the detail (`_show_detail`). Two
    characters ask both of one recipe, one who has learned it and one who has
    not, so either copy moving alone is seen. What the gate keeps is the
    recipe's ingredients, which the learn, buy and teach economy trades in.
    """

    WHISPER = "Whispers speak of crafts beyond your knowing."

    def setUp(self):
        super().setUp()
        self.char1.learn_recipe(BACKPACK)
        self.assertFalse(self.char2.knows_recipe(BACKPACK))  # the premise

    def asked_by(self, caller, args=""):
        return self.call(CmdRecipes(), args, caller=caller)

    def test_who_has_not_learned_it_is_told_of_it_by_neither(self):
        self.assertNotIn(BACKPACK, self.asked_by(self.char2))
        detail = self.asked_by(self.char2, BACKPACK)
        self.assertIn("You don't know the recipe for 'backpack'. Seek someone who does.",
                      detail)
        self.assertNotIn("leather", detail)

    def test_who_has_learned_it_is_shown_it_by_both(self):
        self.assertIn(BACKPACK, self.asked_by(self.char1))
        detail = self.asked_by(self.char1, BACKPACK)
        self.assertIn("2x leather", detail)
        self.assertNotIn("You don't know", detail)

    def test_a_common_recipe_is_shown_to_anyone_by_both(self):
        self.assertFalse(self.char2.knows_recipe(WATERSKIN))
        self.assertIn(WATERSKIN, self.asked_by(self.char2))
        self.assertIn("1x gourd", self.asked_by(self.char2, WATERSKIN))

    def test_the_hint_stands_while_something_is_hidden_and_no_longer(self):
        self.assertIn(self.WHISPER, self.asked_by(self.char2))
        _load_recipes()
        for name, cls in _RECIPE_CLASSES.items():
            if getattr(cls, "requires_knowledge", False):
                self.char2.learn_recipe(name)
        self.assertNotIn("Whispers", self.asked_by(self.char2))


class TestRecipesDiscipline(_RecipesTestBase):
    """`recipes <discipline>`."""

    def test_lists_visible_recipes_with_count(self):
        out = self.recipes("leatherwork")
        self.assertIn("Leatherwork recipes you know:", out)
        self.assertRegex(out, rf"{WATERSKIN}\s+made 0 \(\+0\)")
        self.assertNotIn(BACKPACK, out)
        self.assertNotIn(LEATHER + " ", out)

    def test_count_and_modifier_after_crafts(self):
        self.char1.learn_recipe(LEATHER)
        self.made(LEATHER, 5)
        out = self.recipes("leatherwork")
        self.assertRegex(out, rf"\n\s*{LEATHER}\s+made 5 \(\+5\)")
        self.assertIn("Apprentice Leatherworker", out)

    def test_recipe_prefix_of_a_discipline_is_the_recipe(self):
        # "leather" is a recipe and a prefix of "leatherwork": the discipline
        # match is exact, so this is the recipe's detail (RM23a).
        self.char1.learn_recipe(LEATHER)
        out = self.recipes("leather")
        self.assertIn("Needs:", out)
        self.assertNotIn("recipes you know:", out)

    def test_discipline_resolves_before_a_recipe_of_the_same_name(self):
        # No real recipe is named after a discipline, so make one (RM23b).
        _load_recipes()  # loads only while the registry is empty

        class FakeWeaving(MongooseCraftRecipe):
            name = "weaving"
            requires_knowledge = False
            discipline = "weaving"
            consumable_tags = ["fiber"]
            output_prototypes = ["cloth"]

        with mock.patch.dict(_RECIPE_CLASSES, {"weaving": FakeWeaving}):
            out = self.recipes("weaving")
        self.assertIn("Weaving recipes you know:", out)
        self.assertNotIn("Needs:", out)

    def test_unknown_word_falls_through(self):
        self.assertIn("No recipe matches 'zzz'.", self.recipes("zzz"))


class TestRecipesDetail(_RecipesTestBase):
    """`recipes <name>`: the viewer's own lines inside the detail block."""

    def test_made_line_and_teach_at_threshold(self):
        self.char1.learn_recipe(LEATHER)
        self.made(LEATHER, 5)
        out = self.recipes(LEATHER)
        self.assertRegex(out, r"Made:\s+5, roll \+5, next step at 10")
        self.assertIn("you can teach this", out)
        self.assertLess(out.index("Skill:"), out.index("Made:"))
        self.assertLess(out.index("Made:"), out.index("Time:"))

    def test_below_threshold_no_teach(self):
        # RM24: a display that compared the count to 4 itself would say yes.
        self.char1.learn_recipe(LEATHER)
        self.made(LEATHER, 4)
        out = self.recipes(LEATHER)
        self.assertRegex(out, r"Made:\s+4, roll \+0, next step at 5")
        self.assertNotIn("you can teach this", out)

    def test_cap_has_no_next_step(self):
        self.char1.learn_recipe(LEATHER)
        self.made(LEATHER, 20)
        out = self.recipes(LEATHER)
        self.assertRegex(out, r"Made:\s+20, roll \+20\n")
        self.assertNotIn("next step", out)

    def test_common_recipe_is_never_teachable(self):
        # Force the known tag so _can_transmit alone would say yes: the
        # requires_knowledge check is what keeps it off (RM24b), the same
        # "Everyone already knows this" the teach command answers.
        self.char1.tags.add(WATERSKIN, category=KNOWN_RECIPE_CATEGORY)
        self.made(WATERSKIN, 5)
        out = self.recipes(WATERSKIN)
        self.assertRegex(out, r"Made:\s+5, roll \+5")
        self.assertNotIn("you can teach this", out)

    def test_scroll_shows_no_reader_counts(self):
        # The renderer is shared with the scroll; the count is the viewer's,
        # not the scroll's (RM24d).
        self.char1.learn_recipe(LEATHER)
        self.made(LEATHER, 5)
        scroll = spawn("scroll")[0]
        scroll.stamp(LEATHER)
        scroll.move_to(self.char1, quiet=True)
        desc = scroll.get_display_desc(self.char1)
        self.assertIn("Skill:", desc)
        self.assertNotIn("Made:", desc)
        self.assertNotIn("you can teach this", desc)


class TestRecipesRoutine(_RecipesTestBase):
    """
    T3.1 (E.2, TD6): the player can see which recipes still teach before
    crafting. Twine (floor 0) is the edge case at Craft 30 vs 31, leather
    (floor 20, learned) at 50 vs 51; with the band at 30 the first of each pair
    teaches and the second is routine.

    The bugs this presses on: the tag read on `.value` (TW12, from both sides),
    the verdict drawn inside the shared renderer, where a scroll would carry it
    to every reader (TW13; lesson 188), and the line computed for the wrong
    viewer. Every negative check sits beside a positive receipt that the thing
    it looks inside was drawn (the twine line, the Skill line).
    """

    TAGGED = r"(?m)^\s+twine \(routine\)$"
    PLAIN = r"(?m)^\s+twine$"

    def at(self, current, mod=0, char=None):
        """Set Craft to `current` + `mod`: base first (lesson 199)."""
        trait = (char or self.char1).skills.get("craft")
        trait.base = current
        trait.current = current
        trait.mod = mod
        self.assertEqual(trait.value, current + mod)

    def test_the_list_tags_twine_at_31_and_not_at_30(self):
        self.at(30)
        out = self.recipes()
        self.assertRegex(out, self.PLAIN)
        self.assertNotRegex(out, self.TAGGED)
        self.at(31)
        self.assertRegex(self.recipes(), self.TAGGED)

    def test_a_bonus_on_value_does_not_tag(self):
        self.at(30, mod=40)                    # .value 70 would be routine
        out = self.recipes()
        self.assertRegex(out, self.PLAIN)
        self.assertNotRegex(out, self.TAGGED)

    def test_a_penalty_on_value_does_not_untag(self):
        self.at(31, mod=-1)                    # .value 30 would teach
        self.assertRegex(self.recipes(), self.TAGGED)

    def test_the_tag_follows_the_floor_note(self):
        # Since L3.2 a recipe you can craft carries no floor note, so the tag
        # stands alone after the name.
        self.char1.learn_recipe(LEATHER)
        self.at(51)
        self.assertRegex(self.recipes(), r"(?m)^\s+leather \(routine\)$")

    def test_detail_says_yes_at_50_and_no_at_51_beside_skill(self):
        self.char1.learn_recipe(LEATHER)
        self.at(50)
        out = self.recipes(LEATHER)
        self.assertRegex(out, r"Teaches you:\s+yes\n")
        self.assertLess(out.index("Skill:"), out.index("Teaches you:"))
        self.assertLess(out.index("Teaches you:"), out.index("Made:"))
        self.assertLess(out.index("Made:"), out.index("Time:"))
        self.at(51)
        self.assertRegex(
            self.recipes(LEATHER), r"Teaches you:\s+no -- this is routine work for you\n"
        )

    def test_the_verdict_is_the_viewers_own(self):
        # One recipe, two crafters a point apart: each sees their own answer.
        for char in (self.char1, self.char2):
            char.learn_recipe(LEATHER)
        self.at(51)
        self.at(50, char=self.char2)
        mine = self.recipes(LEATHER)
        theirs = self.call(CmdRecipes(), LEATHER, caller=self.char2)
        self.assertRegex(mine, r"Teaches you:\s+no")
        self.assertRegex(theirs, r"Teaches you:\s+yes")

    def test_a_scroll_carries_no_verdict(self):
        # The renderer is shared with the scroll (lesson 188): the reader at 51
        # sees "no" in `recipes`, and the scroll says nothing either way.
        self.char1.learn_recipe(LEATHER)
        self.at(51)
        self.assertRegex(self.recipes(LEATHER), r"Teaches you:\s+no")
        scroll = spawn("scroll")[0]
        scroll.stamp(LEATHER)
        scroll.move_to(self.char1, quiet=True)
        desc = scroll.get_display_desc(self.char1)
        self.assertIn("Skill:", desc)
        self.assertNotIn("Teaches", desc)
        self.assertNotIn("routine", desc)



class TestRecipesCanCraft(_RecipesTestBase):
    """
    L3.2: the bare list is split by the floor rule the craft gate enforces
    (`meets_floor`, `.value >= min_skill`), and the floor note appears only
    where the floor is above the viewer.

    The bugs this presses on: the boundary drawn as `>` (cloth at exactly 20),
    the note left on recipes you are past, the split read on `.current` while
    the gate reads `.value`, and `(routine)` on a recipe the gate refuses.
    Every negative check sits beside a positive receipt that the group it
    looks inside was drawn.
    """

    CAN = "Recipes you can craft:"
    CANNOT = "Recipes you know but cannot craft yet:"

    def setUp(self):
        super().setUp()
        self.char1.learn_recipe(ClothRecipe.name)
        self.char1.learn_recipe(TentRecipe.name)

    def at(self, current, mod=0):
        """Set Craft to `current` + `mod`: base first (lesson 199)."""
        trait = self.char1.skills.get("craft")
        trait.base = current
        trait.current = current
        trait.mod = mod
        self.assertEqual(trait.value, current + mod)

    def groups(self):
        """(can, cannot): the text under each heading, '' for a heading not drawn."""
        out = self.recipes().split("Disciplines", 1)[0]
        can = out.split(self.CAN, 1)[1].split(self.CANNOT, 1)[0] if self.CAN in out else ""
        cannot = out.split(self.CANNOT, 1)[1] if self.CANNOT in out else ""
        return can, cannot

    def test_at_20_cloth_is_craftable_and_the_tent_is_not(self):
        self.at(20)
        can, cannot = self.groups()
        self.assertRegex(can, rf"(?m)^\s+{TwineRecipe.name}")
        self.assertRegex(can, r"(?m)^\s+cloth$")
        self.assertRegex(cannot, r"(?m)^\s+tent \(needs Craft 60%\)$")
        self.assertNotIn("tent", can)
        self.assertNotIn("cloth", cannot)

    def test_at_19_cloth_waits_with_its_floor(self):
        self.at(19)
        can, cannot = self.groups()
        self.assertRegex(can, rf"(?m)^\s+{TwineRecipe.name}")
        self.assertRegex(cannot, r"(?m)^\s+cloth \(needs Craft 20%\)$")

    def test_at_100_one_heading_no_notes(self):
        self.at(100)
        out = self.recipes()
        self.assertIn(self.CAN, out)
        self.assertNotIn(self.CANNOT, out)
        self.assertNotIn("needs Craft", out)
        self.assertRegex(out, r"(?m)^\s+tent$")                # top rung: never routine (TD3)
        self.assertRegex(out, rf"(?m)^\s+{TwineRecipe.name} \(routine\)$")

    def test_a_penalty_on_value_moves_cloth_down(self):
        self.at(25, mod=-10)                    # .current 25 would pass the floor
        can, cannot = self.groups()
        self.assertRegex(can, rf"(?m)^\s+{TwineRecipe.name}")
        self.assertRegex(cannot, r"(?m)^\s+cloth \(needs Craft 20%\)$")

    def test_a_bonus_on_value_moves_the_tent_up(self):
        self.at(40, mod=25)                     # .current 40 would not
        can, cannot = self.groups()
        self.assertRegex(can, r"(?m)^\s+tent$")
        self.assertNotIn("tent", cannot)

    def test_a_recipe_you_cannot_craft_is_never_routine(self):
        # .current 60 is 40 above leather's floor (routine past the band of
        # 30); .value 10 is below it, so the gate refuses it.
        self.char1.learn_recipe(LEATHER)
        self.at(60, mod=-50)
        can, cannot = self.groups()
        self.assertRegex(cannot, r"(?m)^\s+leather \(needs Craft 20%\)$")
        self.assertNotIn("routine", cannot)

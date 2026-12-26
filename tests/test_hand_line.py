"""
The hand line: a bone hook on twine, the first tackle (Fishing Decomposition,
Task FI-T11; FID8).

A plain `Tool`, made by anyone from one bone and one twine. It carries what it
can hold as `holds_siz`, which `reel` reads at FI-T16, and which is how `fish`
finds a line at FI-T14: nothing uses it before then.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestTheRecipe -- everyone knows it, it takes one bone and one twine, and no
  tool shifts the roll (FIM29); each tier's quality is a start condition
  (FIM59).
* TestTheLine -- what is made is a `Tool` (FIM30) that wears by
  `fishing.LINE_WEAR` until it is broken; it holds SIZ 4, where a fish stops
  being a fair size and is a large one (FIM60); it is no tool at the bench.
* TestMending -- one twine and bare hands (FIM61), and a broken line comes
  back.
* TestTheName -- Evennia's search matches the start of any word in a name, so
  without the alias `line` a linen shirt would answer too (FIM58). And no word
  of the line's may take a search from the fish, the bone or the twine.

Expected numbers and words are typed by hand, never imported. No `subTest`: a
loop gathers its faults in a list (see tests/test_fishing_draw.py).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_hand_line
"""

from unittest import mock

from evennia.commands.default.general import CmdLook
from evennia.contrib.game_systems.crafting.crafting import craft
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdEat
from commands.crafting_commands import _resolve_recipe
from commands.repair_commands import CmdRepair
from typeclasses.tools import Tool
from world import fishing
from world.knowledge import render_recipe_detail_by_name
from world.recipes import MongooseCraftRecipe

ROLL = "world.skillcheck.randint"
RECIPE = "hand line"

# d100 faces for each tier at Craft 20, the start condition each tier's
# quality gives the line, and how many fish that is at 10 a fish.
FACES = (
    ("critical", 1, 100, 10),
    ("success", 15, 90, 9),
    ("failure", 50, 70, 7),
    ("fumble", 100, 50, 5),
)
SUCCESS, FAILURE = 15, 50


class LineBase(EvenniaCommandTest):
    """char1 at Craft 20; helpers spawn the shipped prototypes."""

    character_typeclass = "typeclasses.characters.Character"
    room_typeclass = "typeclasses.rooms.Room"

    def setUp(self):
        super().setUp()
        craft_skill = self.char1.skills.get("craft")
        craft_skill.base = 20
        craft_skill.mod = 0
        self.assertEqual(craft_skill.value, 20)   # receipt: FACES stand on it

    def give(self, *prototype_keys):
        objs = []
        for key in prototype_keys:
            obj = spawn(key)[0]
            obj.location = self.char1
            objs.append(obj)
        return objs

    def make(self, face, *extra):
        """One line crafted from a new bone and twine at this d100 face."""
        bone, twine = self.give("bone", "twine")
        # No improvement from the craft: the next one rolls at 20 as well.
        with mock.patch(ROLL, return_value=face), mock.patch.object(
            type(self.char1), "attempt_skill_improvement", return_value=None
        ):
            made = craft(self.char1, RECIPE, bone, twine, *extra)
        return made, bone, twine

    def say(self, command, args=""):
        return self.call(command, args, caller=self.char1)


class TestTheRecipe(LineBase):
    def test_everyone_can_make_one_from_a_bone_and_a_twine(self):
        self.assertFalse(self.char1.knows_recipe(RECIPE))
        self.char1.skills.get("craft").base = 0
        made, bone, twine = self.make(SUCCESS)
        self.assertEqual([obj.key for obj in made], ["hand line"])
        self.assertIs(made[0].location, self.char1)
        self.assertIsNone(bone.pk)
        self.assertIsNone(twine.pk)

    def test_a_second_bone_and_twine_are_left(self):
        spare = self.give("bone", "twine")
        self.assertTrue(self.make(SUCCESS)[0])
        self.assertEqual([obj.pk is not None for obj in spare], [True, True])

    def test_one_of_the_two_alone_makes_nothing(self):
        faults = []
        for key in ("bone", "twine"):
            (part,) = self.give(key)
            if craft(self.char1, RECIPE, part) or part.pk is None:
                faults.append(key)
        self.assertEqual(faults, [])

    def test_no_tool_shifts_the_roll(self):
        seen = []

        def note(recipe):
            seen.append(self.modifier(recipe))
            return seen[-1]

        self.modifier = MongooseCraftRecipe._tool_modifier
        with mock.patch.object(MongooseCraftRecipe, "_tool_modifier", note):
            self.make(SUCCESS)
            self.make(SUCCESS, *self.give("stone_knife"))
        self.assertEqual(seen, [0, 0])

    def test_the_card(self):
        card = render_recipe_detail_by_name(RECIPE)
        self.assertIsNotNone(card)
        for line in ("1x bone", "1x twine", "20 seconds"):
            self.assertIn(line, card)

    def test_the_quality_is_the_start_condition(self):
        faults = []
        for tier, face, condition, _fish in FACES:
            (line,), _bone, _twine = self.make(face)
            if line.condition != condition:
                faults.append((tier, line.condition))
        self.assertEqual(faults, [])


class TestTheLine(LineBase):
    def test_it_is_a_tool(self):
        (line,), _bone, _twine = self.make(SUCCESS)
        self.assertIs(type(line), Tool)
        self.assertEqual(line.db.enc, 0)

    def test_it_lasts_so_many_fish(self):
        faults = []
        for tier, face, _condition, fish in FACES:
            (line,), _bone, _twine = self.make(face)
            count = 0
            while not line.is_broken and count < 20:
                line.apply_wear(fishing.LINE_WEAR)
                count += 1
            if count != fish:
                faults.append((tier, count))
        self.assertEqual(faults, [])

    def test_it_holds_a_fair_size_and_not_a_large_one(self):
        (line,) = self.give("hand_line")
        self.assertEqual(line.db.holds_siz, 4)
        self.assertEqual(fishing.band_of(line.db.holds_siz), "middling")
        self.assertEqual(fishing.band_of(line.db.holds_siz + 1), "large")

    def test_the_look_says_so_in_words(self):
        self.give("hand_line")
        out = self.say(CmdLook(), "hand line")
        self.assertIn("It should hold a fish of a fair size; a large one could part it.", out)
        self.assertIn("Condition: 100%", out)
        said = out.split("ending in")[1].split("Condition")[0]
        self.assertFalse(any(char.isdigit() for char in said))

    def test_it_is_no_tool_at_the_bench_and_no_material(self):
        (line,) = self.give("hand_line")
        faults = [
            category
            for category in ("crafting_tool", "crafting_material")
            if line.tags.get(category=category, return_list=True)
        ]
        self.assertEqual(faults, [])


class TestMending(LineBase):
    def mend(self, face):
        self.char1.cooldowns.clear()
        with mock.patch(ROLL, return_value=face):
            return self.say(CmdRepair(), "line")

    def test_a_twine_and_bare_hands_mend_it(self):
        line, twine = self.give("hand_line", "twine")
        line.condition = 40
        # 15 is under Craft 20 and over the 0 that a missing needle would leave.
        self.assertIn("You mend your hand line", self.mend(SUCCESS))
        self.assertEqual(line.condition, 70)
        self.assertIsNone(twine.pk)

    def test_without_twine_it_is_asked_for_alone(self):
        (line, _bone) = self.give("hand_line", "bone")
        line.condition = 40
        self.assertIn("You need twine to mend your hand line.", self.mend(SUCCESS))
        self.assertEqual(line.condition, 40)

    def test_a_broken_one_comes_back(self):
        line, _twine = self.give("hand_line", "twine")
        line.condition = 0
        self.assertTrue(line.is_broken)
        self.mend(SUCCESS)
        self.assertEqual(line.condition, 30)
        self.assertFalse(line.is_broken)


class TestTheName(LineBase):
    def test_line_finds_it_beside_the_linen(self):
        self.give("linen_shirt", "linen_cuirass", "hand_line")
        out = self.say(CmdLook(), "line")
        self.assertIn("a splinter of bone", out)
        self.assertNotIn("More than one match", out)

    def test_the_others_are_still_found_by_their_words(self):
        line, *others = self.give(
            "hand_line", "linen_shirt", "bone", "twine", "bone_needle", "needle"
        )
        shirt, bone, twine, pin, needle = others
        wanted = {
            "linen": shirt, "bone": bone, "twine": twine, "cord": twine,
            "bone needle": pin, "needle": needle,
        }
        faults = []
        for word, obj in wanted.items():
            found = self.char1.search(word, candidates=self.char1.contents, quiet=True)
            if list(found) != [obj]:
                faults.append((word, found))
        self.assertEqual(faults, [])

    def test_eat_fish_finds_the_fish(self):
        self.char1.traits.hunger.current = 10
        self.give("hand_line", "dried_fish")
        self.assertIn("You eat dried fish.", self.say(CmdEat(), "fish"))

    def test_the_recipe_is_found_by_its_first_word(self):
        self.assertEqual(getattr(_resolve_recipe("hand"), "name", None), "hand line")

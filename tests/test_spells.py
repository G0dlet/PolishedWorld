"""
Spells known and counted, and the skill they bring (Hearth Magic MH-T3; MHD5,
MHD6, MG7, MG9, MG10, OQ-MH2, OQ-MH3).

The numbers and words are typed here and not imported, so that a change to
them has to change this file too:

  * Common Magic is POW + CHA (Legend core p. 48), from a table in
    world/skill_base.py and NOT from chargen.SKILL_BASE_PAIRS; the trait is
    made when a skill list is shown, for a body that knows a spell only;
  * the highest Magnitude is one for each whole 20 % of the skill, at least 1
    and at most INT / 3 rounded up, and nothing temporary moves it;
  * what is known is a tag in a category of its own, and what has succeeded
    stands in an Attribute of its own, neither of them the recipes'.

The fixture's POW 17, CHA 13 and INT 12 give 30 by POW + CHA, 29 by POW + INT
and 25 by INT + CHA, so the wrong pair cannot pass.

`progress` says *(not yet trainable)* of the skill until `cast` teaches it
(MH-T7): the label and the call move together (Character.improvable_skills).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_spells
"""

from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest, EvenniaTestCase

from commands.character_commands import CmdProgress, CmdSheet, CmdSkills
from world import chargen, chargen_menu, skill_base, spells
from world.completion_counter import CompletionCounter
from world.knowledge import recipe_names
from world.recipe_mastery import RecipeMasteryHandler

IGNITE, WARMTH, CAUTERISE = "ignite", "warmth", "cauterise"

# tests/test_chargen.py's legal allocation.
VALID = {"str": 7, "dex": 9, "con": 14, "siz": 8, "int": 12, "pow": 17, "cha": 13}
POW_CHA = 30

WORDS = ("unheard", "faltering", "heard", "answered", "heeded", "obeyed")

ROW = r"Common Magic\s+\d+%"
LISTS = (CmdSkills, CmdProgress, CmdSheet)


def _with_stats(*characters):
    for character in characters:
        for stat, value in VALID.items():
            character.stats.get(stat).base = value


class TestTheThree(EvenniaTestCase):
    def test_there_are_three_and_which_can_be_cast_stronger(self):
        # Progressive in the book, or not: core pp. 161, 166 and 170.
        self.assertEqual(
            {name: row["progressive"] for name, row in spells.SPELLS.items()},
            {IGNITE: False, WARMTH: True, CAUTERISE: True},
        )

    def test_each_says_what_it_does_without_a_number(self):
        for name, row in spells.SPELLS.items():
            with self.subTest(spell=name):
                self.assertRegex(row["does"], r"^[A-Z][^0-9%|]+\.$")

    def test_a_name_is_as_the_tag_keeps_it(self):
        for name in spells.SPELLS:
            self.assertEqual(name, name.strip().lower())

    def test_none_is_called_what_a_recipe_is(self):
        names = {name.lower() for name in recipe_names()}
        self.assertTrue(names)                                    # receipt
        self.assertEqual(names & set(spells.SPELLS), set())       # MHD5


class TestKnowing(EvenniaTest):
    character_typeclass = "typeclasses.characters.Character"

    def test_nobody_is_born_with_one(self):
        self.assertFalse(self.char1.knows_spell(IGNITE))
        self.assertEqual(self.char1.known_spells(), [])

    def test_learned_once_and_known_already_the_second_time(self):
        self.assertTrue(self.char1.learn_spell(IGNITE))
        self.assertFalse(self.char1.learn_spell(IGNITE))
        self.assertTrue(self.char1.knows_spell(IGNITE))
        self.assertEqual(self.char1.known_spells(), [IGNITE])

    def test_whatever_the_case(self):
        self.assertTrue(self.char1.learn_spell("Ignite"))
        self.assertFalse(self.char1.learn_spell("IGNITE"))
        self.assertTrue(self.char1.knows_spell("iGnItE"))
        self.assertEqual(self.char1.known_spells(), [IGNITE])

    def test_one_is_not_another_and_one_body_not_another(self):
        self.char1.learn_spell(IGNITE)
        self.assertFalse(self.char1.knows_spell(WARMTH))
        self.assertFalse(self.char2.knows_spell(IGNITE))

    def test_a_spell_is_no_recipe_and_a_recipe_no_spell(self):
        self.char1.learn_spell(IGNITE)
        self.char1.learn_recipe("cloth")
        self.assertFalse(self.char1.knows_recipe(IGNITE))
        self.assertFalse(self.char1.knows_spell("cloth"))
        self.assertEqual(self.char1.known_recipes(), ["cloth"])
        self.assertEqual(self.char1.known_spells(), [IGNITE])


class TestTheCount(EvenniaTest):
    character_typeclass = "typeclasses.characters.Character"

    def test_a_body_that_never_cast_has_nothing_stored(self):
        self.assertEqual(self.char1.spell_mastery.count(IGNITE), 0)
        self.assertFalse(self.char1.attributes.has("spell_mastery"))

    def test_each_spell_is_counted_for_itself(self):
        self.assertEqual(self.char1.spell_mastery.add(IGNITE), 1)
        self.assertEqual(self.char1.spell_mastery.add(IGNITE), 2)
        self.assertEqual(self.char1.spell_mastery.add(WARMTH, 3), 3)
        self.assertEqual(self.char1.spell_mastery.count(IGNITE), 2)
        self.assertEqual(self.char2.spell_mastery.count(IGNITE), 0)

    def test_it_is_not_the_recipes_count(self):
        self.char1.recipe_mastery.add("twine", 4)
        self.char1.spell_mastery.add(IGNITE, 2)
        self.assertEqual(dict(self.char1.attributes.get("spell_mastery")), {IGNITE: 2})
        self.assertEqual(dict(self.char1.attributes.get("recipe_mastery")), {"twine": 4})
        self.assertNotIn(IGNITE, self.char1.recipe_mastery.all())

    def test_what_is_no_count_is_refused_and_nothing_written(self):
        for amount, error in ((0, ValueError), (-1, ValueError), (True, TypeError),
                              ("one", TypeError), (1.0, TypeError)):
            with self.subTest(amount=amount), self.assertRaises(error):
                self.char1.spell_mastery.add(IGNITE, amount)
        self.assertFalse(self.char1.attributes.has("spell_mastery"))

    def test_a_spells_count_gives_no_bonus_to_a_roll(self):
        # MHD6: the counter is shared, and not the recipes' handler whole.
        self.assertIs(type(self.char1.spell_mastery), CompletionCounter)
        self.assertIsInstance(self.char1.recipe_mastery, RecipeMasteryHandler)
        self.assertIsInstance(self.char1.recipe_mastery, CompletionCounter)
        self.assertFalse(hasattr(self.char1.spell_mastery, "modifier"))


class TestTheSkill(EvenniaCommandTest):
    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        _with_stats(self.char1, self.char2)

    def test_creation_neither_makes_it_nor_asks_for_it(self):
        derived = chargen.apply_allocation(self.char1, VALID)
        self.assertNotIn("common_magic", derived)
        self.assertNotIn("common_magic", chargen.SKILL_BASE_PAIRS)
        self.assertIsNone(self.char1.skills.get("common_magic"))

    def test_who_knows_no_spell_has_none(self):
        self.char1.learn_recipe("cloth")
        self.assertIsNone(skill_base.ensure_common_magic(self.char1))
        self.assertIsNone(self.char1.skills.get("common_magic"))

    def test_any_of_the_three_brings_it_at_pow_plus_cha(self):
        for name in (IGNITE, WARMTH, CAUTERISE):
            with self.subTest(spell=name):
                self.char1.tags.clear(category="known_spell")
                self.char1.skills.remove("common_magic") if self.char1.skills.get(
                    "common_magic") else None
                self.char1.learn_spell(name)
                trait = skill_base.ensure_common_magic(self.char1)
                self.assertEqual(
                    (trait.name, trait.trait_type, trait.base, trait.current, trait.mod),
                    ("Common Magic", "counter", POW_CHA, POW_CHA, 0),
                )

    def test_a_trained_value_is_never_written_over(self):
        self.char1.learn_spell(IGNITE)
        skill_base.ensure_common_magic(self.char1).current = 44
        self.char1.learn_spell(WARMTH)
        again = skill_base.ensure_common_magic(self.char1)
        self.assertEqual((again.base, again.current), (POW_CHA, 44))

    def test_a_body_without_the_characteristic_gets_nothing(self):
        self.char1.learn_spell(IGNITE)
        self.char1.stats.remove("cha")
        self.assertIsNone(skill_base.ensure_common_magic(self.char1))
        self.assertIsNone(self.char1.skills.get("common_magic"))

    def test_an_object_that_can_know_nothing_gets_nothing(self):
        self.assertIsNone(skill_base.ensure_common_magic(self.obj1))

    def test_its_value_is_known_before_it_is_made(self):
        self.assertEqual(skill_base.value_of(self.char1, "common_magic"), POW_CHA)

    def test_its_six_words(self):
        self.char1.learn_spell(IGNITE)
        trait = skill_base.ensure_common_magic(self.char1)
        self.assertEqual(tuple(trait.descs.values()), WORDS)
        for value, word in ((19, "unheard"), (20, "faltering"), (95, "obeyed")):
            trait.current = value
            self.assertEqual(trait.desc(), word)

    def test_every_skill_list_makes_it_for_one_who_knows(self):
        self.char1.learn_spell(WARMTH)
        for cmd in LISTS:
            with self.subTest(command=cmd.key):
                if self.char1.skills.get("common_magic") is not None:
                    self.char1.skills.remove("common_magic")
                self.assertRegex(self.call(cmd(), ""), ROW)
                self.assertEqual(self.char1.skills.get("common_magic").base, POW_CHA)

    def test_no_skill_list_hints_at_it_to_one_who_does_not(self):
        # MG7. The healer's kit is known, so that only the spell is missing.
        self.char1.learn_recipe("healer's kit")
        for cmd in LISTS:
            with self.subTest(command=cmd.key):
                shown = self.call(cmd(), "")
                self.assertIn("Healing", shown)                   # receipt
                self.assertNotIn("magic", shown.lower())
                self.assertIsNone(self.char1.skills.get("common_magic"))

    def test_progress_says_that_nothing_teaches_it_yet(self):
        self.char1.learn_spell(IGNITE)
        (row,) = [line for line in self.call(CmdProgress(), "").splitlines()
                  if "Common Magic" in line]
        self.assertIn("(not yet trainable)", row)

    def test_creation_says_what_is_true_of_charisma_and_no_more(self):
        self.assertEqual(chargen_menu._feeds("cha"), "No skill you start with reads it.")
        for stat in chargen.STAT_KEYS:
            with self.subTest(stat=stat):
                self.assertNotIn("magic", chargen_menu._feeds(stat).lower())


class TestTheHighestMagnitude(EvenniaTest):
    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        _with_stats(self.char1)
        self.char1.learn_spell(WARMTH)

    def test_the_table(self):
        for skill, highest in ((0, 1), (19, 1), (20, 1), (39, 1), (40, 2), (59, 2),
                               (60, 3), (79, 3), (80, 4), (99, 4), (100, 5), (120, 6)):
            with self.subTest(skill=skill):
                self.assertEqual(spells.highest_magnitude(skill, 18), highest)

    def test_int_is_the_ceiling_and_a_third_is_rounded_up(self):
        for intelligence, highest in ((8, 3), (9, 3), (10, 4), (18, 6)):
            with self.subTest(intelligence=intelligence):
                self.assertEqual(spells.highest_magnitude(200, intelligence), highest)

    def test_it_is_never_less_than_one(self):
        self.assertEqual(spells.highest_magnitude(0, 0), 1)

    def test_a_body_is_read_by_its_skill_and_its_int(self):
        skill_base.ensure_common_magic(self.char1).current = 65
        self.assertEqual(spells.highest_for(self.char1), 3)
        self.char1.stats.get("int").base = 6
        self.assertEqual(spells.highest_for(self.char1), 2)

    def test_a_passing_change_moves_nothing(self):
        # OQ-MH3.
        trait = skill_base.ensure_common_magic(self.char1)
        trait.current = 55
        trait.mod = 30
        self.assertEqual(trait.value, 85)                         # receipt
        self.assertEqual(spells.highest_for(self.char1), 2)
        trait.mod = -30
        self.assertEqual(spells.highest_for(self.char1), 2)
        trait.mod, trait.current = 0, 100
        self.char1.stats.get("int").mod = 6
        self.assertEqual(spells.highest_for(self.char1), 4)

    def test_it_is_read_at_the_base_before_the_skill_is_made(self):
        self.char1.stats.get("pow").base = 25
        self.char1.stats.get("cha").base = 18
        self.assertEqual(spells.highest_for(self.char1), 2)
        self.assertIsNone(self.char1.skills.get("common_magic"))

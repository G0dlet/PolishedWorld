"""
The batch: a craft's products follow its outcome (Projectiles PJ-T4; PJ7 (3), PJD9).

`MongooseCraftRecipe._products_for(outcome)` answers which prototypes a craft
spawns. Its default is the recipe's `output_prototypes` as written, so every
recipe but one is unchanged; `SlingBulletRecipe` answers one bullet for every
ten points of the quality the outcome stamps (`_quality_for`), rounded down and
never under one. Under QUALITY_BY_TIER that is a fumble 2, a failure 5, a
success 10, and a critical 10 and one more for every hundred of the modified
skill (a critical adds `crit_score`, target // 10).

The numbers are transcribed here, not imported, so a change to the rule has to
change this file too:

  * core p. 110 counts *Sling bullets (10)*: ten at a success (PJD9 (1));
  * Adam's proposal of 2026-12-09: the number follows the quality (PJD9 (2));
  * the hook answers after the policy's gate, so the bandage still gives two
    on every tier (tests.test_bandage holds the craft; this file the hook);
  * the bullet's plurals are aliases on the prototype (PJD10 (3)).

The craft is pinned to each tier with the d100. A batch is always at least two
bullets, so the recipe's failure and fumble lines are in the plural, as the
bandage's are (PJ-T4's STOPP 0).
The recipe card shows the recipe's `card_output`, what a success gives, where
counting `output_prototypes` would show one bullet (PJ-T4's STOPP 1).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_craft_batch
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import (
    _RECIPE_CLASSES,
    _load_recipes,
    craft,
)
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from tests.test_set_down import CEILING, SET_DOWN, _CeilingFixture
from world.knowledge import render_recipe_detail_by_name
from world.recipes import SlingBulletRecipe

RNG = "world.skillcheck.randint"
RECORD = "world.crafting_base.activity_log.record"

# Each tier at Craft 50 with no modifier: critical at or below 5, success at or
# below 50, failure above it, fumble on the "00" face. The count, the quality
# stamped and the line the crafter reads.
AT_FIFTY = (
    ("critical", 1, 10, 105,
     "Your hands move with rare sureness. You craft ten sling bullets of superior quality!"),
    ("success", 30, 10, 100, "You work the materials into ten sling bullets."),
    ("failure", 70, 5, 50, "The work fights you; five sling bullets come out poorly made."),
    ("fumble", 100, 2, 25,
     "You botch the work badly — two sling bullets are shoddy, barely usable."),
)


def lines(msg):
    """The crafting lines sent through a mocked char.msg."""
    return [
        str(c.kwargs["text"][0]) for c in msg.call_args_list
        if isinstance(c.kwargs.get("text"), tuple)
    ]


class _BulletFixture:
    character_typeclass = "typeclasses.characters.Character"

    def clay(self):
        (lump,) = spawn("clay")
        lump.location = self.char1
        return lump

    def craft_at(self, skill, face):
        """One lump crafted at `skill` with the d100 pinned; (result, lines, record)."""
        lump = self.clay()
        self.char1.skills.get("craft").current = skill
        with mock.patch(RNG, return_value=face), \
                mock.patch(RECORD) as record, \
                mock.patch.object(self.char1, "msg") as msg:
            result = craft(self.char1, "sling bullet", lump)
        # A refusal returns None: fail on that, not on a TypeError.
        self.assertIsNotNone(result)
        self.assertIsNone(lump.pk)          # the lump is spent on every tier
        return result, lines(msg), record

    @staticmethod
    def product(record):
        crafts = [c for c in record.call_args_list if c.args[0] == "craft"]
        return crafts[-1].kwargs["product"]


class TestBulletBatch(_BulletFixture, EvenniaTest):
    """The four outcomes, the counts, the lines and the craft line."""

    def test_each_tier_at_fifty(self):
        self.assertEqual(len(AT_FIFTY), 4)  # guard against a vacuous loop
        for tier, face, count, quality, line in AT_FIFTY:
            with self.subTest(tier=tier):
                result, said, record = self.craft_at(50, face)
                self.assertEqual(len(result), count)
                self.assertIn(line, said)
                for bullet in result:
                    self.assertEqual(bullet.location, self.char1)
                    self.assertEqual(bullet.db.quality, quality)
                    self.assertEqual(bullet.db.recipe, "sling bullet")
                    self.assertTrue(
                        bullet.tags.has("sling_bullet", category="from_prototype")
                    )
                # The craft line's product is the batch, one key a bullet.
                self.assertEqual(self.product(record), ["sling bullet"] * count)
                for bullet in result:
                    bullet.delete()

    def test_a_critical_at_a_hundred_gives_one_more(self):
        # crit_score = 100 // 10 = 10: quality 110, eleven bullets.
        result, said, record = self.craft_at(100, 1)
        self.assertEqual(len(result), 11)
        self.assertEqual({b.db.quality for b in result}, {110})
        self.assertIn(
            "Your hands move with rare sureness. "
            "You craft eleven sling bullets of superior quality!",
            said,
        )
        self.assertEqual(self.product(record), ["sling bullet"] * 11)


class TestProductsFor(EvenniaTest):
    """The hook itself, on every recipe in the registry."""

    character_typeclass = "typeclasses.characters.Character"

    OUTCOMES = (
        {"result": "critical", "crit_score": 9},
        {"result": "success", "crit_score": 5},
        {"result": "failure", "crit_score": 5},
        {"result": "fumble", "crit_score": 5},
    )

    def test_every_other_recipe_answers_its_list_as_written(self):
        _load_recipes()
        others = {
            name: cls for name, cls in _RECIPE_CLASSES.items()
            if cls is not SlingBulletRecipe
        }
        self.assertGreater(len(others), 20)            # the registry, not a stub
        self.assertEqual(others["bandage"].output_prototypes, ["bandage", "bandage"])
        for name, cls in others.items():
            recipe = cls(self.char1)
            for outcome in self.OUTCOMES:
                with self.subTest(recipe=name, tier=outcome["result"]):
                    self.assertEqual(
                        recipe._products_for(outcome), list(cls.output_prototypes)
                    )

    def test_the_bullet_rounds_down(self):
        recipe = SlingBulletRecipe(self.char1)
        # 100 + 19 // 10 = 101 -> ten; 100 + 9 = 109 -> ten, never eleven.
        for crit_score, count in ((1, 10), (9, 10), (10, 11), (19, 11)):
            with self.subTest(crit_score=crit_score):
                outcome = {"result": "critical", "crit_score": crit_score}
                self.assertEqual(recipe._products_for(outcome), ["sling_bullet"] * count)

    def test_the_bullet_is_never_under_one(self):
        recipe = SlingBulletRecipe(self.char1)
        with mock.patch.object(recipe, "_quality_for", return_value=9):
            self.assertEqual(recipe._products_for({"result": "fumble"}), ["sling_bullet"])


class TestBulletCard(EvenniaTest):
    """The recipe card says what a success gives (PJ-T4's STOPP 1)."""

    def test_the_card_counts_a_success(self):
        detail = render_recipe_detail_by_name("sling bullet")
        self.assertIn(
            "Output:|n  10x sling bullet at a success; fewer on a poor roll\n", detail
        )

    def test_only_the_bullet_sets_a_card_output(self):
        # The bandage's card is held by tests.test_bandage; this holds the rest.
        _load_recipes()
        self.assertEqual(
            [name for name, cls in _RECIPE_CLASSES.items() if cls.card_output],
            ["sling bullet"],
        )


class TestBulletAliases(EvenniaTest):
    """PJD10 (3): the bullet answers to its plurals."""

    def test_the_prototype_carries_the_plurals(self):
        (bullet,) = spawn("sling_bullet")
        self.assertEqual(bullet.key, "sling bullet")
        self.assertEqual(
            sorted(bullet.aliases.all()), ["bullet", "bullets", "sling bullets"]
        )

    def test_a_search_by_a_plural_finds_it(self):
        (bullet,) = spawn("sling_bullet")
        bullet.location = self.char1
        for word in ("bullet", "bullets", "sling bullets"):
            with self.subTest(word=word):
                self.assertEqual(self.char1.search(word, location=self.char1, quiet=True),
                                 [bullet])


class TestBatchSetDown(_BulletFixture, _CeilingFixture, EvenniaCommandTest):
    """An overloaded crafter: the first bullets held, the rest set down."""

    character_typeclass = "typeclasses.characters.Character"

    def test_the_rest_of_the_batch_is_set_down(self):
        # At the ceiling with fifteen things at ENC 0: the 20th makes one ENC
        # more, so bullets one to four are held and five to ten set down.
        self.load_to(CEILING, zeros=15)
        result, said, record = self.craft_at(50, 30)
        # post_craft returns only what is held (W5.1 Q3): the contrib's
        # CmdCraft would carry a returned product back past the ceiling.
        def is_bullet(obj):
            return obj.db.recipe == "sling bullet"
        held, down = self.held(is_bullet), self.on_floor(is_bullet)
        self.assertEqual((len(held), len(down)), (4, 6))
        self.assertEqual(list(result), held)
        self.assertIn("You work the materials into ten sling bullets.", said)
        self.assertEqual([s for s in said if SET_DOWN in s],
                         ["You cannot carry 6 of them; you set them down."])
        # The craft line counts what was made, held or not.
        self.assertEqual(self.product(record), ["sling bullet"] * 10)

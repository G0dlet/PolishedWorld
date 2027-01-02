"""
world/recipe_mastery.py

Per-recipe mastery for PolishedWorld: how many of each recipe a character has
completed. Alpha prerequisite 2, Component M1 (docs/
PolishedWorld_Recipe_Mastery_Decomposition.md, MD1).

`do_craft` (`world/crafting_base.py`) is the one writer. The count is read as a
bonus to the recipe's roll (MD3), as the right to pass the recipe on
(`world.knowledge._can_transmit`, MD5) and as the titles `recipes` prints (MD6).

THE STORE
---------
One Attribute, `recipe_mastery`: a mapping from canonical recipe name
(`MongooseCraftRecipe.name`, the key `knows_recipe` uses) to an int count. How
it is read and written stands in `world/completion_counter.py`, whose class this
handler is, with the bonus and the registry added (Hearth Magic MH-T3).

No backfill (MD1): every character starts at 0 in every recipe, including
characters who crafted for months before this shipped.

Names are taken as given. The handler does not resolve user-typed names
(callers already do, via `_resolve_recipe`) and does not refuse a name the
registry does not know: such an entry is kept, and `all()` shows it.

THE FORMULA (MD3)
-----------------
`modifier(name) = min(MASTERY_CAP, MASTERY_STEP * (count // MASTERY_STEP_SIZE))`
-- +5 per five completed crafts, +20 from the twentieth, which exactly cancels
`improvised_penalty = -20`. It lives here once; the recipe's
`_mastery_modifier()` (M2.2) calls this handler rather than restating it.

THE REGISTRY
------------
`all()` unions stored names with every recipe the registry knows. It reaches
the registry through `world.knowledge.recipe_names()`, not by importing the
crafting contrib's private `_RECIPE_CLASSES` here: BACKLOG *`CmdCraftGated`
recipe-resolver duplication* (Rev 24) requires every new reader of that
registry to live in a module that already reads it. The import is local to
`all()` so this module stays free of Evennia imports at load time, and so
`world/knowledge.py` can import `MASTERY_TRANSMIT_THRESHOLD` from here (M3.1)
without an import cycle.

DISCIPLINES (MD6)
-----------------
Every recipe class names one discipline (`MongooseCraftRecipe.discipline`).
`DISCIPLINES` is the closed set, in display order, with the label `recipes`
titles are built from (M4.2). Display only: nothing mechanical reads a
discipline, and no count is ever summed or averaged across one.
"""

from collections.abc import Mapping

from world.completion_counter import CompletionCounter

MASTERY_STEP = 5
"""Roll modifier gained per completed step."""

MASTERY_STEP_SIZE = 5
"""Completed crafts per step."""

MASTERY_CAP = 20
"""Largest modifier mastery can give (reached at the 20th craft)."""

MASTERY_TRANSMIT_THRESHOLD = 5
"""Completed crafts needed to inscribe, scribe or teach a recipe (MD5, M3.1)."""

DISCIPLINES = (
    ("weaving", "Weaver"),
    ("leatherwork", "Leatherworker"),
    ("stonework", "Stoneworker"),
    ("bonework", "Boneworker"),
    ("woodwork", "Woodworker"),
    ("cooking", "Cook"),            # Food FO-T11
)
"""The craft disciplines as (name, label), in display order (MD6, OQ1)."""

MASTERY_TITLES = (
    (20, "Master"),
    (10, "Journeyman"),
    (5, "Apprentice"),
)
"""
Title tiers as (count, rank), highest first (MD6, M4.2). A discipline's title
comes from the highest count on any ONE of its recipes, never the sum: twenty
different crafts made once each are breadth, not mastery. `recipes` walks this
tuple in order and takes the first tier met, so only the highest shows; it
prints the rank before the discipline's label ("Apprentice Leatherworker").
"""


class RecipeMasteryHandler(CompletionCounter):
    """
    Per-character completed-craft counter, one int per recipe name.

    Wired onto Character as `@lazy_property` `recipe_mastery`. The handler and
    the Attribute share the name, as `skill_xp` does: `char.recipe_mastery` is
    this handler, `char.attributes.get("recipe_mastery")` is the stored mapping.
    """

    def __init__(self, obj, db_attribute="recipe_mastery"):
        """
        Args:
            obj (Object): the object whose counts these are.
            db_attribute (str): Attribute key for the mapping.
        """
        super().__init__(obj, db_attribute)

    def step(self, recipe_name):
        """
        Returns:
            int: completed steps, `count // MASTERY_STEP_SIZE`. M2.1 compares
                this before and after a write to decide whether to speak.
        """
        return self.count(recipe_name) // MASTERY_STEP_SIZE

    def modifier(self, recipe_name):
        """
        Returns:
            int: the roll modifier mastery gives this recipe (MD3), 0..MASTERY_CAP.
        """
        return min(MASTERY_CAP, MASTERY_STEP * self.step(recipe_name))

    def all(self):
        """
        Every recipe this character has a count for, or could have.

        Returns:
            dict: `{recipe_name: count}` as a plain dict, sorted by name, over
                the union of stored names and the recipe registry. The union
                keeps an orphan (a stored name the registry no longer knows)
                visible instead of silent.
        """
        # Local import: see the module docstring, THE REGISTRY.
        from world.knowledge import recipe_names

        names = set(recipe_names())
        store = self._store()
        if isinstance(store, Mapping):
            names.update(store.keys())
        return {name: self.count(name) for name in sorted(names)}

"""
Cooking over a fire (Food Decomposition FO-T11; FOD6, Cooking CP5).

`RoastRecipe` is the base of the four roasts in `world/recipes.py`: one
portion of raw meat, or one fish, becomes one roast, over a lit fire in the
cook's room. It lives here and not there because the crafting contrib
registers every recipe class defined in a recipe module, and a base is no
recipe.

What a roast is worth does not follow the roll (FO-T11 STOPP 0, point 2;
Adam, 2026-12-24). A new character stands near 20 in Craft: if a failure ate
the meat, roasting would give six hunger a portion against raw meat's
fifteen, and would not pay before Craft 50. So every act gives a roast, and
the lines below may say it looks bad but never that it feeds less. Quality in
the restore is Cooking's slice 2 (CP16).

The typeclasses are imported where they are used: they import `world`.
"""

from evennia.contrib.game_systems.crafting import CraftingError

from world import decay
from world.crafting_base import MongooseCraftRecipe


class RoastRecipe(MongooseCraftRecipe):
    """
    One raw portion over a lit fire. A concrete roast names its meat, by one
    tag, and its product; one of something that is not called meat says what
    it is called (`raw_word`).

    The fire and the meat are asked for in `pre_craft`, which `craft` runs
    twice: at the start, where it is a courtesy, and at the end, where it
    counts. A fire that has gone out in between therefore ends the act with
    the meat as it was: nothing is rolled and nothing consumed.
    """

    name = "roast base"
    skill_name = "craft"
    tool_tag = None
    card_needs = "a lit fire in the room"

    raw_word = "meat"
    NO_FIRE = "You need a fire here to roast {raw} over."
    COLD_FIRE = "The fire here is cold. The {raw} is as raw as it was."
    OFF_MEAT = "It stinks. No fire will mend it."

    tier_messages = {
        "critical": "You turn it at just the right moments. The {outputs} is "
                    "browned evenly all over.",
        "success": "You turn it over the fire until the {outputs} is done.",
        "failure": "The {outputs} is charred on one side, but it is cooked through.",
        "fumble": "It drops in the ashes and you rake it out. The {outputs} is "
                  "gritty, but it will fill you.",
    }

    @classmethod
    def choose_inputs(cls, crafter):
        """
        The oldest portion carried loose that is not off, as `eat` picks: a
        name does not tell an age. With nothing but meat that is off, one of
        those, so that the refusal says what is wrong with it.
        """
        from typeclasses.consumables import Food

        meats = [
            obj for obj in crafter.contents
            if obj.tags.has(cls.consumable_tags[0], category=cls.consumable_tag_category)
        ]
        good = [meat for meat in meats if meat.stage != Food.OFF]
        if not good:
            return meats[:1]
        return [max(good, key=lambda meat: meat.age_hours)]

    def pre_craft(self, **kwargs):
        """The base's gates, then the meat, then the fire."""
        super().pre_craft(**kwargs)
        from typeclasses.consumables import Food
        from typeclasses.fire import fire_in

        (meat,) = self.validated_consumables
        if meat.stage == Food.OFF:
            self._refuse(self.OFF_MEAT)
        room = self.crafter.location
        fire = fire_in(room) if room else None
        if fire is None:
            self._refuse(self.NO_FIRE)
        if not fire.is_lit:
            self._refuse(self.COLD_FIRE)

    def _refuse(self, line):
        """Say why and stop: before the roll, so nothing is consumed."""
        line = line.format(raw=self.raw_word)
        self.msg(line)
        raise CraftingError(f"{self.name}: {line}")

    def _finalize_item(self, obj, outcome):
        """
        Born as far gone as its meat was: the share of its life the meat had
        used is the share the roast has (FOD6, §3). It keeps what the meat
        hands down (`Food.hand_down`: a fish's size). The meat is still there
        to be read; `post_craft` deletes it after.
        """
        (meat,) = self.validated_consumables
        meat.hand_down(obj)
        decay.age_by(obj, meat.age_hours * float(obj.shelf_life) / float(meat.shelf_life))

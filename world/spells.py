"""
world/spells.py
===============
The spells there are, and how strongly one can be cast (Magic Design MG8,
MG10, MG14; Hearth Magic MH-T3, MHD4, MHD5).

    SPELLS                                name -> its row
    highest_magnitude(skill, intelligence)   the table of MG10
    highest_for(char)                        the same, read from a body

A spell is a kind of knowledge of its own and no recipe, so that nothing that
reads the recipe registry ever shows one (MG8). Its name is its key here, in
lower case as the tag keeps it, and no spell may be called what a recipe is
(MHD5). A row:

    does          what it does, in the words a scroll carries. A number that
                  a caster should know is told where it is used, not here.
    progressive   whether it can be cast stronger than Magnitude 1, the
                  book's trait *Progressive* (Legend core p. 159)

What a body knows is on `Character` (`knows_spell`, `learn_spell`,
`known_spells`), what it has cast is counted in `Character.spell_mastery`, and
the skill is `world.skill_base.ensure_common_magic`.

THE HIGHEST MAGNITUDE
---------------------
A point for each whole 20 % of Common Magic, at least 1 and at most INT / 3
rounded up (MG10). `highest_for` reads what is permanent, the skill's
`.current` and INT's `.base`, so that no passing bonus or penalty moves it
(OQ-MH3), as `world.knowledge.routine_for` reads Craft; the roll is another
thing and reads what the skill is worth now. It asks neither whether the body
knows a spell nor whether the spell is progressive: both are the caller's.
"""

from world import skill_base

# The pages are the core book's.
SPELLS = {
    "ignite": {       # p. 166
        "does": "Lights wood laid for a fire, with no flint.",
        "progressive": False,
    },
    "warmth": {       # p. 170
        "does": "Keeps some of the cold off whoever casts it, for a quarter of an hour.",
        "progressive": True,
    },
    "cauterise": {    # p. 161
        "does": "Steadies the caster's hands for the next wound they treat.",
        "progressive": True,
    },
}

# Percent of Common Magic to a point of Magnitude, and INT to a point of its
# ceiling (MG10).
SKILL_PER_MAGNITUDE = 20
INT_PER_MAGNITUDE = 3


def highest_magnitude(skill, intelligence):
    """
    The strongest a progressive spell can be cast (MG10).

    Args:
        skill (int): Common Magic, the permanent value.
        intelligence (int): INT.

    Returns:
        int: 1 or more.
    """
    ceiling = -(-int(intelligence) // INT_PER_MAGNITUDE)
    return max(1, min(int(skill) // SKILL_PER_MAGNITUDE, ceiling))


def highest_for(char):
    """
    The strongest `char` can cast a progressive spell. Only reads.

    Args:
        char (Character): the caster. One whose skill is not made yet is read
            at its base; one without a characteristic stands at 0 in it.

    Returns:
        int: 1 or more.
    """
    trait = char.skills.get("common_magic")
    skill = trait.current if trait is not None else skill_base.base_for(char, "common_magic")
    intelligence = char.stats.get("int")
    return highest_magnitude(
        skill or 0, intelligence.base if intelligence is not None else 0)

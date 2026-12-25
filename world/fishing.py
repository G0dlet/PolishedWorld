"""
Fishing: which fish is there, how willing it is, and how large (Fishing
Decomposition FID7, FI-T7). The table is `world/fish_data.py`.

This module is the one that makes a catch. So far it makes the numbers alone:
the fish as an item is FI-T8's, and the wait and the strike are FI-T14's and
FI-T15's. Nothing here rolls the bite or reads the world; a caller hands in
the season, the time and the weather, so each function can be tested without
a running game.

HOW A FISH IS CHOSEN
--------------------
1. `eligible`: two gates, the water with its season and the angler's skill
   against the species' floor.
2. `draw`: one of those, by abundance.
3. `bite_modifier`: what the time, the weather and the bait add to one
   `skill_check` on Fishing. The right hour or weather is worth +20, the
   core book's *Simple* (page 40 of the PDF, *Difficulty and Haste
   Modifiers*); the wrong one is *Routine*, 0, and never a penalty. At -20 a
   new angler on a clear autumn day would land one bite in twelve, which is
   the gate FID7 chose not to have.

SIZ
---
The core book makes a point of SIZ *roughly* 3.5 kilograms, a straight line
(Brawn, page 48 of the PDF). This ladder departs from it: the weight doubles
at each step. On the book's line most fish of the shore are SIZ 1, and a
tackle that holds one SIZ and not the next (FP2) has nearly nothing to read.
The ladder stands on the project's own rabbit (SIZ 4, about 2 kg), and at
SIZ 8, a roe deer, 16 to 32 kg meets the book's 28. It is for fish; a
person's SIZ is the book's. Arms of Legend's kit, for fish of *SIZ 2 or
less*, then holds half a kilo where the book's line gives it seven, which
the kit's own task has to weigh.
"""

import random
from bisect import bisect_left

from world.fish_data import SPECIES

# What the hour, or the weather, that a species likes adds to the bite test.
LIKED = 20

# The heaviest fish in kilograms at SIZ 1, 2, 3 ... 7; anything above is 8.
SIZ_LADDER = (0.25, 0.5, 1, 2, 4, 8, 16)


def eligible(water, season, skill):
    """
    The species an angler can meet here and now.

    Args:
        water (str): what the ground's water is, `salt` for the sea.
        season (str): `gametime_utils.get_season()`.
        skill (int): the angler's Fishing, per cent.

    Returns:
        tuple of str: keys of `fish_data.SPECIES`, in the table's order;
            empty when nothing here can be met.
    """
    return tuple(
        key
        for key, row in SPECIES.items()
        if row["water"] == water
        and season in row["seasons"]
        and skill >= row["floor"]
    )


def draw(water, season, skill):
    """
    One of the eligible species, by abundance, or None when there is none.
    """
    pool = eligible(water, season, skill)
    if not pool:
        return None
    weights = [SPECIES[key]["abundance"] for key in pool]
    return random.choices(pool, weights=weights)[0]


def bite_modifier(species, time_of_day, weather, bait):
    """
    What the hour, the weather and the bait add to the bite test.

    Args:
        species (str): a key of `fish_data.SPECIES`.
        time_of_day (str): `gametime_utils.get_time_of_day()`.
        weather (str): `weather.get_current_weather()`.
        bait (str or None): the bait's prototype key; one the species'
            row does not name adds nothing.

    Returns:
        int: the modifier for `skillcheck.skill_check`.
    """
    row = SPECIES[species]
    modifier = row["bait"].get(bait, 0)
    if time_of_day in row["times"]:
        modifier += LIKED
    if weather in row["weathers"]:
        modifier += LIKED
    return modifier


def draw_length(species):
    """
    A length in whole centimetres within the species' range, leaning small:
    the shortest is the likeliest and the longest the rarest.
    """
    low, high = SPECIES[species]["length_cm"]
    return round(random.triangular(low, high, low))


def weight_kg(species, length_cm):
    """The weight of a fish of this length, in kilograms to two decimals."""
    grams = SPECIES[species]["factor"] * length_cm**3
    return round(grams / 1000, 2)


def siz_of(kilograms):
    """A fish's SIZ from its weight, 1 to 8 (the ladder above)."""
    return bisect_left(SIZ_LADDER, kilograms) + 1


def measure(species):
    """
    The numbers of one fish of this species, drawn anew at each call.

    Returns:
        dict: `species`, `length_cm`, `weight_kg` and `siz`.
    """
    length = draw_length(species)
    weight = weight_kg(species, length)
    return {
        "species": species,
        "length_cm": length,
        "weight_kg": weight,
        "siz": siz_of(weight),
    }

"""
Fishing: which fish is there, how willing it is, how large, and the fish
itself (Fishing Decomposition FID7, FID11; FI-T7 to FI-T9). The table is
`world/fish_data.py`.

This module is the one that makes a catch: `measure` its numbers, and `land`
the item. The wait and the strike are FI-T14's and FI-T15's. Nothing here
rolls the bite or reads the world; a caller hands in the season, the time and
the weather, so each function can be tested without a running game.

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

WHAT A FISH IS WORTH
--------------------
Its fill is one of three, by SIZ (`FILL`; FID11, FI-T8's STOPP 0): a small
one feeds as a handful of berries, a middling one a little more than a
portion of raw meat (15), and a large one, above SIZ 4, as the two portions
of a rabbit.

Dried or roast it keeps its size and is worth more (`MADE_FILL`; FI-T9's
STOPP 0), by the steps meat takes, 15 raw, 20 dried and 30 roast, rounded to
fives: a large one is still a rabbit's two portions.

Its harm is time (Fishing Design FD3). `HARM` is the share of the fresh span
used up at the catch, and does nothing else: a torn fish feeds as a whole one
does while it is fresh.
"""

import random
from bisect import bisect_left

from evennia.prototypes.spawner import spawn

from world import decay
from world.fish_data import SPECIES

# What the hour, or the weather, that a species likes adds to the bite test.
LIKED = 20

# The heaviest fish in kilograms at SIZ 1, 2, 3 ... 7; anything above is 8.
SIZ_LADDER = (0.25, 0.5, 1, 2, 4, 8, 16)

# The three bands of size, the largest SIZ in the first two, and how much
# hunger a fish of each restores.
SMALL, MIDDLING, LARGE = "small", "middling", "large"
SMALL_TO, MIDDLING_TO = 2, 4
FILL = {SMALL: 10, MIDDLING: 20, LARGE: 30}

# The same for what is made of a fish, by the prototype it is made as. The
# middling fill is the prototype's own `restore_amount` too, for a fish that
# was spawned and never landed.
MADE_FILL = {
    "dried_fish": {SMALL: 15, MIDDLING: 25, LARGE: 40},
    "roast_fish": {SMALL: 20, MIDDLING: 40, LARGE: 60},
}

# What one hooked fish takes from a line's `condition`, landed or lost with the
# line whole (FID8, FI-T11's STOPP 0). A cast and a nibble take nothing: the
# worm pays for those. FI-T16 is what applies it.
LINE_WEAR = 10

# How hard the catch was on the fish, and the share of its fresh span
# (`shelf_life`) that has gone when it is landed.
HARM = {"whole": 0.0, "bruised": 0.25, "torn": 0.5}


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


def band_of(siz):
    """SMALL, MIDDLING or LARGE, by a fish's SIZ."""
    if siz <= SMALL_TO:
        return SMALL
    if siz <= MIDDLING_TO:
        return MIDDLING
    return LARGE


def land(angler, catch, damage):
    """
    Make the fish of a catch and put it in the angler's hands.

    The species' key is its prototype's. The clock starts with the hours the
    harm has used, before the move, as meat's does with its body's
    (`commands/hunting_commands.py`), so the move settles it where it lands.

    A fault before the move deletes the half-made fish and is raised again:
    what the caller has claimed for it is the caller's to give back. A
    `damage` that `HARM` does not name is a KeyError, and nothing is spawned.

    Args:
        angler (Character): who gets it, or whose feet it lies at.
        catch (dict): what `measure` returned.
        damage (str): a key of `HARM`.

    Returns:
        tuple: the fish, and what `Character.receive_or_set_down` set down --
            the fish in a list, or an empty list when it is in the hands. The
            caller says so after its own line.
    """
    used = HARM[damage]
    fish = spawn(catch["species"])[0]
    try:
        fish.species = catch["species"]
        fish.length_cm = catch["length_cm"]
        fish.weight_kg = catch["weight_kg"]
        fish.siz = catch["siz"]
        fish.damage = damage
        fish.restore_amount = FILL[band_of(catch["siz"])]
        decay.start(fish, used=used * fish.shelf_life)
    except Exception:
        fish.delete()
        raise
    return fish, angler.receive_or_set_down([fish])


def hand_down(fish, made):
    """
    Give what is made of a fish that fish's size, and the fill that goes with
    it (`MADE_FILL`). The harm is not handed down: it is hours, and they are
    in the raw fish's age. A fish that was never landed has no size to give,
    and what is made of it keeps its prototype's fill.

    Args:
        fish (Fish): the raw one.
        made (Fish): the dried or the roast one, just spawned.
    """
    if fish.siz is None:
        return
    kind = made.tags.get(category="from_prototype")
    fill = MADE_FILL[kind][band_of(fish.siz)]
    made.siz = fish.siz
    made.restore_amount = fill

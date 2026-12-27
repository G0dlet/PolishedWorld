# world/wet.py
"""
How wet a body is (Temperature Design KP7; Wet Decomposition WTD1, WTD2, WTD4).

This module is the one writer of `db.wet`, a whole number from 0 to MOST. Four
points are a word: 1-4 *damp*, 5-8 *wet*, 9-12 *soaked*. A dry body has no
Attribute, so nothing is stored for one who keeps under a roof.

    step_of(char)   -> 0 to 3, 0 for dry
    word_of(char)   -> "damp", "wet", "soaked", or None
    advance(char)   -> one survival tick; True if the word moved
    clear(char)     -> dry at once; a death

There is no ticker of its own: `world/survival_ticker.py` calls `advance` once
a tick, after the drains, so what `status` says is what the next tick will
charge (WTD7). The number is the memory between the ticks that a roof, a fire
and the turns of the weather ask for (WTD1). One who logs out keeps it, since a
statue does not tick (WTD11).
"""

from world import weather

# A word for every POINTS_A_WORD points, the mildest first.
WORDS = ("damp", "wet", "soaked")
POINTS_A_WORD = 4
MOST = POINTS_A_WORD * len(WORDS)

# Points a tick (WTD2). Every weather is named; one with no row would neither
# wet nor dry. BACKLOG *Survival loop tuning* owns the numbers.
OUTDOORS = {
    "raining": 4,
    "snowing": 2,
    "clear": -4,
    "foggy": -2,
}
UNDER_A_ROOF = -4
# By a fire that burns, in place of the roof's rate and not on top of it.
BY_A_FIRE = -8

# What a garment's `rain_protection` is counted against (WTD4): 1 lets half of
# the rain and snow through, and this much would let none. Nothing worn has more
# than 1 (`world/prototypes.py`); 2 is kept for rainwear.
FULL_PROTECTION = 2


def step_of(char):
    """Which of WORDS `char` has come to, from 1; 0 when dry."""
    return -(-(char.db.wet or 0) // POINTS_A_WORD)      # rounded up


def word_of(char):
    """How wet `char` is, one of WORDS; None when dry."""
    step = step_of(char)
    return WORDS[step - 1] if step else None


def advance(char):
    """
    Let `char` be wetted or dried by one survival tick where it stands.

    A character that is nowhere, or still in the creation menu, is left as it
    is (WTD11).

    Returns:
        bool: True if the word is another than before.
    """
    room = char.location
    if room is None or char.db.chargen_complete is False:
        return False
    points, before = char.db.wet or 0, step_of(char)
    now = min(MOST, max(0, points + _rate(char, room)))
    if now == points:
        return False
    if now:
        char.db.wet = now
    else:
        clear(char)
    return step_of(char) != before


def clear(char):
    """Leave `char` dry."""
    char.attributes.remove("wet")


def _rate(char, room):
    """
    The points a tick in `room` gives `char` or takes (WTD2). What `char` wears
    takes from what falls and never from what dries (WTD4).

    The rain is asked for before the fire: what falls, falls on one who stands
    by a hearth in the open too, and a fire that is asked under rain goes out
    in silence (`Fire.read`).
    """
    # Imported at the call: `typeclasses.fire` reaches most of `world` as it
    # loads, and what shows the word is to import this module at its top.
    from typeclasses import fire
    from world import thermal

    falls = fire.wet_over(room)
    if falls:
        through = max(0, FULL_PROTECTION - _protection(char))
        return OUTDOORS[falls] * through // FULL_PROTECTION
    if thermal.radiant_warmth(room):
        return BY_A_FIRE
    if room.db.is_indoor:
        return UNDER_A_ROOF
    return OUTDOORS.get(weather.get_current_weather(), 0)


def _protection(char):
    """
    The greatest `rain_protection` of what `char` wears, 0 for none (WTD4).

    The greatest and not the sum: two hats keep no more off than one. A garment
    worn to nothing keeps nothing off, as it warms nobody, and one with no
    condition counts as whole (`thermal.worn_warmth`).
    """
    from evennia.contrib.game_systems.clothing.clothing import get_worn_clothes

    return max((garment.db.rain_protection or 0 for garment in get_worn_clothes(char)
                if garment.db.condition != 0), default=0)

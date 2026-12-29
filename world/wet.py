# world/wet.py
"""
How wet a body is (Temperature Design KP7; Wet Decomposition WTD1-WTD4,
WTD6 and WTD9).

This module is the one writer of `db.wet`, a whole number from 0 to MOST. Four
points are a word: 1-4 *damp*, 5-8 *wet*, 9-12 *soaked*. A dry body has no
Attribute, so nothing is stored for one who keeps under a roof.

    step_of(char)     -> 0 to 3, 0 for dry
    word_of(char)     -> "damp", "wet", "soaked", or None
    seen_of(char)     -> what others read after *She is*, or ""
    warmth_left(char) -> the share of their warmth that the clothes keep
    cost_of(char)     -> what the wet does to it, in words; "" for nothing
    advance(char)     -> one survival tick, and its line; True if the word moved
    clear(char)       -> dry at once and in silence; a death

There is no ticker of its own: `world/survival_ticker.py` calls `advance` once
a tick, after the drains, so what `status` says is what the next tick will
charge (WTD7). The number is the memory between the ticks that a roof, a fire
and the turns of the weather ask for (WTD1). One who logs out keeps it, since a
statue does not tick (WTD11).

`world/thermal.py` imports this module at its top, so what is wanted from there
is imported here at the call.
"""

from world import weather

# A word for every POINTS_A_WORD points, the mildest first.
WORDS = ("damp", "wet", "soaked")
POINTS_A_WORD = 4
MOST = POINTS_A_WORD * len(WORDS)

# The share of the clothes' warmth that is left, dry first and then for each of
# WORDS: a word takes a quarter (WTD3). `thermal.worn_warmth` multiplies by it.
WARMTH_LEFT = (1, 0.75, 0.5, 0.25)

# What the wet costs, as `status` says it: in words, never a number (KQ6).
CLOTHES_COST = "your clothes warm you less"
BARE_COST = "it chills your bare skin"

# The line for each of WORDS, told when it gets worse, and the one when it is
# over (WTD6). They hold in rain and in snow, dressed and naked.
WORSE = (
    "Water trickles down the back of your neck.",
    "The wet has got through at your shoulders and your knees.",
    "You are soaked to the skin.",
)
DRY = "You are dry again."

# What others see (WTD9): the words that show, each with what a look says after
# *She is*. The short description reads which they are (`world/sdesc.py`). A
# word with no row is not seen: *damp* would stand under nearly everyone after
# a shower.
SEEN = {
    "wet": "wet",
    "soaked": "soaked to the skin",
}

# Points a tick (WTD2). Every weather is named; one with no row would neither
# wet nor dry. BACKLOG *Survival loop tuning* owns the numbers.
OUTDOORS = {
    "raining": 4,
    "snowing": 2,
    "clear": -4,
    "foggy": -2,
}
UNDER_A_ROOF = -4
# In rain and snow, for one who has a place under a shelter that is no roof:
# what falls is taken away, and the air is as damp as it is (Shelter ROD7).
UNDER_COVER = -2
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


def seen_of(char):
    """What others read of it after *She is*; "" for a body dry or damp."""
    return SEEN.get(word_of(char), "")


def warmth_left(char):
    """The share of their warmth that `char`'s clothes keep as wet as it is."""
    return WARMTH_LEFT[step_of(char)]


def cost_of(char):
    """
    What the wet takes from `char`'s warmth, in words; "" when it takes nothing
    (WTD8).

    By the rounded sums that `status`'s *Warmth* is read from: a quarter off a
    single shirt is rounded away, and then nothing is said to be lost.
    """
    from world import thermal

    now = thermal.worn_warmth(char)
    if now < 0:
        return BARE_COST
    return CLOTHES_COST if now < thermal.worn_warmth(char, dry=True) else ""


def advance(char):
    """
    Let `char` be wetted or dried by one survival tick where it stands, and
    tell it (`_tell_change`): here, so that the wet's line comes before that of
    the cold it brings, which the tick reckons next.

    When what others see has moved, the short description is composed anew and
    the room's panels are sent it, as when a garment goes on (WTD9): on the
    next reactor turn, so ten who get wet in one room cost it one push.

    A character that is nowhere, or still in the creation menu, is left as it
    is (WTD11) and told nothing.

    Returns:
        bool: True if the word is another than before.
    """
    room = char.location
    if room is None or char.db.chargen_complete is False:
        return False
    # Imported at the call: it imports `thermal`, which imports this module.
    from world import client_state

    points, before = char.db.wet or 0, step_of(char)
    seen = seen_of(char)
    now = min(MOST, max(0, points + _rate(char, room)))
    if now != points:
        if now:
            char.db.wet = now
        else:
            char.attributes.remove("wet")
    _tell_change(char, drying=now < points)
    if seen_of(char) != seen:
        char.sdesc.forget()
        client_state.push_room_soon(room)
    return step_of(char) != before


def clear(char):
    """
    Leave `char` dry, and say nothing of it: what was told is forgotten, or the
    next tick would tell one who has just died that it is dry again. Others are
    shown it by the death, which pushes both rooms when all is restored.
    """
    char.attributes.remove("wet")
    char.ndb.wet_told = None


def _tell_change(char, drying):
    """
    One line when the word is worse than what was told last, and one when
    `char` is dry again (WTD6). A milder word on the way back is silent.

    What was told last is `ndb.wet_told`, a step. Empty reads as dry, and
    `Character.at_post_puppet` empties it, so one who comes back wet is told
    once more, also when the number stands still at its end. But not while it
    dries: the lines say that the wet gets in. The word is noted then all the
    same, so that *dry again* comes.
    """
    step, last = step_of(char), char.ndb.wet_told or 0
    char.ndb.wet_told = step
    if step > last and not drying:
        char.msg(f"|y{WORSE[step - 1]}|n")
    elif last and not step:
        char.msg(f"|g{DRY}|n")


def _rate(char, room):
    """
    The points a tick in `room` gives `char` or takes (WTD2). What `char` wears
    takes from what falls and never from what dries (WTD4). Under a shelter
    nothing falls on it; one is asked for only when something does (ROD1), and
    one who finds no place there is told why, before the wet's own line.

    The rain is asked for before the fire: what falls, falls on one who stands
    by a hearth in the open too, and a fire that is asked under rain goes out
    in silence (`Fire.read`).
    """
    # Imported at the call: `typeclasses.fire` and `typeclasses.shelter` reach
    # most of `world` as they load, and what shows the word is to import this
    # module at its top.
    from typeclasses import fire, shelter
    from world import thermal

    falls = fire.wet_over(room)
    if falls and not shelter.seek(char):
        through = max(0, FULL_PROTECTION - _protection(char))
        return OUTDOORS[falls] * through // FULL_PROTECTION
    if thermal.radiant_warmth(room):
        return BY_A_FIRE
    if room.db.is_indoor:
        return UNDER_A_ROOF
    if falls:
        return UNDER_COVER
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

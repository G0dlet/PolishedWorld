"""
Water in the world: where a character can drink or fill a vessel.

Survival Loop S1.1 (decomposition SL2). `drink` and `refill` both ask this
module whether a room has water, so the answer lives in one place; when
Stage 6 gives terrain its own water (Water design VP8), `source_in` is the
one function that learns about it.

A source is a `ResourceNode` with `is_water_source` set: the seeded spring
(`world/prototypes.py`, `SPRING`). It never runs dry.

The sea is not a source. A room beside it states `coast`, and `salt_line`
says why its water is no use (Coast SH6; Fishing Decomposition FID5).
"""

# One draught from a vessel: `Drink.restore_amount`'s default. It is written
# out here because an AttributeProperty cannot be read off the class (its
# __get__ needs an instance); tests/test_water.py pins the two together. It is
# also what a draught drunk straight from a bucket is worth.
DRAUGHT = 15

# Drinking at the source is three draughts at once (SL2, Water VQ8). Tuned by
# play, not yet: OQ-S3.
SOURCE_DRAUGHTS = 3
SOURCE_RESTORE = SOURCE_DRAUGHTS * DRAUGHT

# What `drink` and `refill` say at the sea (Coast SH6): one line for both.
SALT_LINE = "The sea is salt; it would only make the thirst worse."

# The words `drink` takes for the sea (FID5), in lower case. `drink` looks for
# a thing by the name first, since `water` is also how a waterskin is found.
SEA_WORDS = ("sea", "water", "seawater", "ocean", "brine")

_NODE = "typeclasses.resources.ResourceNode"

# What a kind is called in a line (SL3). Only "fresh" exists in the world;
# a kind without an entry is named by its stored word ("brine").
_KIND_WORDS = {"fresh": "fresh water"}


def kind_word(kind):
    """
    The words for a kind of water in a message.

    Args:
        kind (str): A `water_kind`.

    Returns:
        str: "fresh water" for "fresh"; otherwise the kind itself.
    """
    return _KIND_WORDS.get(kind, kind)


def fullness_line(held, capacity, kind):
    """
    How full a vessel is, in words and with its water named (VS-T4b).

    Words, not draughts: a number belongs in `status`, not in a description
    (Tone Guide section 7). The kind is named because water of unlike kinds
    is not mixed (SL3), so it is what a player must know before pouring.

    Args:
        held (int): the draughts in it.
        capacity (int): the draughts it takes.
        kind (str or None): the water's kind; not read when `held` is 0.

    Returns:
        str: one sentence.
    """
    if held <= 0:
        return "It is empty."
    what = kind_word(kind)
    if held >= capacity:
        return f"It is full of {what}."
    if held * 4 <= capacity:
        return f"It holds a little {what}."
    if held * 4 >= capacity * 3:
        return f"It is nearly full of {what}."
    if held * 2 == capacity:
        return f"It is half full of {what}."
    share = "more" if held * 2 > capacity else "less"
    return f"It is {share} than half full of {what}."


def is_source(obj):
    """
    Whether `obj` is somewhere a character can drink and fill a vessel.

    Args:
        obj (Object or None): Anything; `None` is not a source.

    Returns:
        bool: True for a `ResourceNode` with `is_water_source` set.
    """
    if obj is None:
        return False
    return bool(obj.is_typeclass(_NODE, exact=False) and obj.is_water_source)


def source_in(room):
    """
    The first water source in a room.

    Args:
        room (Object or None): The room to look in; `None` (a character in
            no location) has no water.

    Returns:
        Object or None: The source, or `None` if the room has none.
    """
    if room is None:
        return None
    for obj in room.contents:
        if is_source(obj):
            return obj
    return None


def salt_line(room):
    """
    Why the water in a room is no use, when the sea is all there is (FID5).

    A source goes first: a spring on the shore is fresh water, and beside one
    there is nothing to explain.

    Args:
        room (Object or None): The room to ask about.

    Returns:
        str or None: `SALT_LINE` for a room that states `coast` and has no
            source, otherwise None.
    """
    if room is None or not room.attributes.get("coast"):
        return None
    if source_in(room) is not None:
        return None
    return SALT_LINE

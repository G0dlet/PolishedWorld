"""
world/room_layers.py
====================

The fragment library's composition: which variant a place reads (Biome
Fragments Design BF7; Biome Fragments Decomposition BF-T3).

Why this exists
---------------
A layer of a key's words holds several variants for each state
(`world/room_fragments.py`). A room must read the same one at every look,
for every player and after every restart, and nothing is stored on the
room for it (BF1, Atlas QP7). And when a variant is written into a layer,
only the rooms the new variant wins may change text; the rest of the
forest reads as before (BF7).

Ownership
---------
This module owns how the words are chosen and laid, and no words
(Biome Fragments Decomposition BFD8): the words are `world/room_fragments.py`'s.
Pure functions, standard library only, no import of the game, so the rules
are tested with no database and nothing is shared between players.

How a variant is chosen
-----------------------
Every variant gets a score, and the highest score wins. The score is a
`hashlib.blake2b` digest of the key's parts, in this order:

    the place      a grid room's `xyz` as Evennia gives it, (x, y, map's name);
                   a room with no map, its dbref alone, ("#123",)
    the layer      "base", "facts", "season", "time" or "weather"
    the state      the layer's state ("winter", "dawn", "coast", ...);
                   None for "base", which has no states
    the text       the variant's own text

Each part is written as `str(part)` in UTF-8 with its length before it,
`<length>:<bytes>`, so no part's content can be read as a border between
two parts ("a|b", "c" against "a", "b|c"), and a place of one part (a
dbref) can never give a grid room's key. `1` and `"1"` give the same key:
Evennia reads a coordinate's tag as an int, and a place read as strings
must not move a room. None is written as an empty part. (STOPP 0,
2026-12-18; the trial is the decomposition's appendix.)

Why the highest score, and why blake2b (BF7, Biome Fragments Design
Appendix A; lessons 813, 814):
- A hash modulo the count would move most rooms when one variant is added;
  the highest score moves only the rooms the new variant wins.
- Python's `hash()` is salted anew in every process: a room would read
  otherwise after every restart.
- `zlib.crc32` is linear: two variants' scores in one room are tied to each
  other, and a new variant won 63 rooms of 576 where a fair share is 115.

A consequence (BF7): the text is part of the score, so a mended word is one
variant taken away and one added, and the rooms that read it may read
another afterwards. The order of the variants in the module moves nothing.
"""
import hashlib

# Bytes of the digest a score is compared by. Eight make a tie between two
# different texts a one-in-2**64 event; 16 and 64 spread 576 rooms no
# better (STOPP 0, 2026-12-18). Changing it moves every room.
DIGEST_SIZE = 8


def variant_for(place, layer, state, variants):
    """The variant a place reads in one layer and state, or None.

    Args:
        place (tuple): a grid room's `xyz`, (x, y, map's name), or a room
            with no map as its dbref alone, ("#123",).
        layer (str): the layer's name in `world.room_fragments.FRAGMENTS`.
        state (str or None): the layer's state; None for "base".
        variants (tuple of str or None): the layer's variants for the state.

    Returns:
        str or None: the variant with the highest score; None when there
        are no variants, so a layer with no words lays no line and a look
        never raises for it.
    """
    if not variants:
        return None
    head = (*place, layer, state)
    return max(variants, key=lambda text: _score(head, text))


def _score(head, text):
    """A variant's score: the digest of the key's parts, compared as bytes."""
    return hashlib.blake2b(_key((*head, text)), digest_size=DIGEST_SIZE).digest()


def _key(parts):
    """The parts as one byte string, each as `<length>:<utf-8 bytes>`."""
    out = bytearray()
    for part in parts:
        data = ("" if part is None else str(part)).encode("utf-8")
        out += b"%d:" % len(data) + data
    return bytes(out)

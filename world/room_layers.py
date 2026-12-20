"""
world/room_layers.py
====================

The fragment library's composition: which variant a place reads, and the
layers laid in order (Biome Fragments Design BF6, BF7; Biome Fragments
Decomposition BF-T3, BF-T4).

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

How the layers are laid
-----------------------
`lines_for` gives a room's lines in the order base, facts, season, time,
weather (BF6), each one sentence (BF8), as a tuple; the hook (BF-T6) joins
them to the text the contrib's chain shows with one space, one paragraph
as Tone Guide §5 writes a room. The rules (STOPP 0, 2026-12-18):

- A room's own words stand in the base's place, and its own description
  for the season in the season line's place. They come as the texts the
  room shows, "" when there are none, so the cap can count them.
- At most one fact line: a river's when the room has one, else a coast's.
  The river runs through the room and is followed from room to room; the
  coast's lines speak of a shore nearby.
- Indoors there are no lines at all (BF-T7, 2026-12-18): the words tell
  of trunks, banks and a canopy, and read as a lie under a roof, so an
  indoor room's own words tell its place alone. `clear` has no line.
- A key with no words, a layer missing and a state with no line give no
  line for it, and a look never raises for it.
- At most MAX_SENTENCES in all (OQ-BF7's leaning). The room's own words are
  never cut; the lines give way in GIVE_WAY's order. A generated room's
  base is one sentence, so it reads at most five and the cap never bites;
  it bites on a room with own words of two sentences or more, as each of
  `alpha_north`'s twelve rooms has three in its `desc` and in its
  `desc_winter`.
"""
import hashlib
import re

# Bytes of the digest a score is compared by. Eight make a tie between two
# different texts a one-in-2**64 event; 16 and 64 spread 576 rooms no
# better (STOPP 0, 2026-12-18). Changing it moves every room.
DIGEST_SIZE = 8

# The layers in the order a room reads them (BF6).
LAYERS = ("base", "facts", "season", "time", "weather")

# Tone Guide §5: three to five sentences for a room (OQ-BF7's leaning).
MAX_SENTENCES = 5

# The order the lines give way in when a text would pass the cap. The season
# first: the layer a player has read longest (OQ-BF7). The fact next: where
# the cap bites, the room's own words already tell its place. The weather
# last: it changes most, and it is what a player needs to know.
GIVE_WAY = ("season", "facts", "time", "weather")

# A sentence ends at `.`, `!` or `?` before a space or the end of the text;
# a run of them (`...`, `?!`) is one end.
_SENTENCE_END = re.compile(r"[.!?]+(?=\s|$)")


def place_of(room):
    """A room's place, as `variant_for` takes it.

    One rule for every reader that chooses a variant -- a look's lines
    (`Room.fragment_lines`) and a refused step's words
    (`commands/direction_commands.py`) -- so a room is the same place to
    both.

    Args:
        room (Object): a grid room, whose `xyz` is (x, y, map's name), or
            any other room.

    Returns:
        tuple: the room's `xyz`, or its dbref alone, ("#123",), when it has
            no whole coordinate.
    """
    xyz = getattr(room, "xyz", None)
    return xyz if xyz and None not in xyz else (room.dbref,)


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


def lines_for(place, words, *, coast, river, season, time, weather,
              indoors, own_words="", own_season=""):
    """A room's lines, in order and within the cap, or ().

    Args:
        place (tuple): as `variant_for` takes it, passed to every layer.
        words (dict or None): the key's words, `FRAGMENTS.get(biome)`; None
            for a key with no words.
        coast (bool): whether the room lies on a coast.
        river (str or None): the river's grade, or None.
        season (str or None): the season the room reads.
        time (str or None): the time of day the room reads.
        weather (str or None): the weather the room reads; `clear` and None
            lay no line.
        indoors (bool): whether the room is indoors; an indoor room gets
            no lines (BF-T7).
        own_words (str or None): the room's own `desc` as shown, "" or None
            when it has none (BFD3).
        own_season (str or None): the room's own description for the
            season as shown, "" or None when it has none.

    Returns:
        tuple of str: the lines, to be laid after the room's own text.
    """
    if not words or indoors:
        return ()
    own_words = (own_words or "").strip()
    own_season = (own_season or "").strip()
    states = {"base": None, "facts": river or ("coast" if coast else None),
              "season": season, "time": time, "weather": weather}
    if own_words:
        del states["base"]
    if not states["facts"]:
        del states["facts"]
    if own_season or not season:
        del states["season"]
    if not time:
        del states["time"]
    if not weather or weather == "clear":
        del states["weather"]
    laid = {}
    for layer, state in states.items():
        held = words.get(layer) or {}
        line = variant_for(place, layer, state,
                           held if layer == "base" else held.get(state))
        if line:
            laid[layer] = line
    room = _sentences(own_season or own_words)
    for layer in GIVE_WAY:
        if room + len(laid) <= MAX_SENTENCES:
            break
        laid.pop(layer, None)
    return tuple(laid[layer] for layer in LAYERS if layer in laid)


def _sentences(text):
    """How many sentences a text holds, as the cap counts them."""
    return len(_SENTENCE_END.findall((text or "").strip()))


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

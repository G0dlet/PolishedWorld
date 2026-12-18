"""
world/room_fragments.py
=======================

The biome fragment library's words: what a room with a `biome` key reads,
layer by layer, when someone looks (Biome Fragments Design BF1, BF5).

Why this exists
---------------
A generated room states a few facts about its place -- a biome key, whether
it lies on a coast, a river's grade -- and nothing else (BF9). The words
for those facts live here, once, and are looked up at each look, so a
changed word is a `reload` and not a spawn of thousands of rooms (BF1).
The same shape as `world/material_registry.py`: one module owns the
vocabulary, and the generators read it and never write it.

Ownership
---------
This module owns words and nothing else (BF5, BF11). Which variant a place
reads and how the layers are laid in order is `world/room_layers.py`'s
(Biome Fragments Decomposition BFD8); what grows where is a module of its
own (BF11). Pure data: no import of the game, no side effects.

The form of a key's words
-------------------------
`FRAGMENTS` maps a key of `BIOME_KEYS` to five layers:

    "base":    (variant, ...)                      the biome's own text
    "season":  {season: (variant, ...), ...}       Room.seasons_per_year
    "time":    {time_of_day: (variant, ...), ...}  gametime_utils.TIMES_OF_DAY
    "weather": {state: (variant, ...), ...}        weather.WEATHER_STATES but clear
    "facts":   {fact: (variant, ...), ...}         "coast" and each of RIVER_GRADES

Every layer but `base` is one level deep, state to variants; `facts` too,
keyed by "coast" and by the river's grade itself (STOPP 0, 2026-12-18), so
the chooser and the composition read every layer the same way. Variants are
tuples, since the module is shared by every player in the process and a
tuple cannot be changed by mistake.

A key that has any words has all of them (BFD9): a key is added here only
when its whole form is written. `tests/test_room_fragments.py` holds the
form, and that every key a room states on a map in
`world.seed_data.GRID_MAPS` is written (BF3).

Rules for whoever writes the words
----------------------------------
- Every variant is one sentence (BF8): a capital first, one `.`, `!` or `?`
  at the end and none before it. A semicolon is allowed.
- A time-of-day line never names the sun, the moon, the stars or the sky
  (BF8): the layers are chosen apart, and a night line with stars would
  shine through the fog. The weather line owns the sky.
- No `$`, `|` or `{`: a line is sent as written, never through the
  funcparser (BF6), and those are markup to the game.
- `docs/PolishedWorld_Tone_Guide.md` §5: what a cold, tired person would
  notice, the senses before sight, few adjectives.
- A variant's text is part of its score (BF7): mending a typo moves the
  rooms that read it as if one variant were taken away and one added.
"""

# The ten keys, from the generator's twelve land biomes (BF2). A
# hand-drawn room may need one the atlas never gives (`meadow`); it is
# added here when a map needs it, not before.
BIOME_KEYS = (
    "forest",
    "jungle",
    "taiga",
    "grassland",
    "savanna",
    "wetland",
    "tundra",
    "ice",
    "desert",
    "barrens",
)

# A room's `river` fact: None, or one of these (BF9). Where the generator's
# flux divides them is OQ-BF2.
RIVER_GRADES = ("brook", "stream", "river")

# key -> its five layers (the form above). Words are written when land of
# the key's kind is to be opened (BF3): `forest` first (BF-T2).
FRAGMENTS = {}

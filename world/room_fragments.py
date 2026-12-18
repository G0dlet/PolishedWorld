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
#
# Within a key the layers stand in the order a room reads them -- base,
# facts, season, time, weather (BF6) -- and the states in their source's
# order. Each variant is one line with no string split across lines, so a
# mended word is one line of diff (and moves its rooms, BF7).
FRAGMENTS = {
    # The peninsula's temperate deciduous and rain forest, on low ground by
    # the sea (Atlas QQ4). Five variants to a layer to start (BF-T2's
    # STOPP 0; OQ-BF8). Each layer keeps to words of its own -- the base
    # the trunks and the moss, the facts the water, the season the ground
    # and the smell, the time the light and the birds, the weather the
    # branches -- so no two lines of one text share a word that carries
    # meaning.
    "forest": {
        "base": (
            "Old oaks keep far apart, moss furring their trunks to the height of a man.",
            "Holly crowds between the ash trunks, stiff and prickly.",
            "A toppled trunk sprawls sunk in moss, its heart rotted to red powder.",
            "An axe-cut stump squats among the oaks, its face split and silvered with age.",
            "Ivy wraps the ash trunks in hairy cables as stout as a wrist.",
        ),
        "facts": {
            "coast": (
                "A tang of salt and kelp drifts in from the shore nearby.",
                "The slow wash of the sea on shingle is never out of hearing.",
                "The soil is sandy here, and every bush leans inland from the sea.",
                "Driftwood lies bleached among the roots, carried up by some winter gale.",
                "A weathered mooring post marks the shore's edge, grooved by ropes.",
            ),
            "brook": (
                "A brook runs over stones between ferny banks, narrow enough to step across.",
                "Water trickles close by, a brook hidden under tangled roots.",
                "A brook chatters over its stony bed.",
                "A brook spreads out among the roots here into a sodden patch.",
                "A slab of stone laid across a brook serves as a footbridge, green with slime.",
            ),
            "stream": (
                "A stream runs between steep banks, loud over its stones.",
                "Stepping stones cross a stream here, set by hand and worn smooth on top.",
                "A stream cuts through here, quick and stained with peat.",
                "Alder leans over a stream, its roots in the water.",
                "A stream spills over a rock ledge into a churning basin.",
            ),
            "river": (
                "A river glides past below the bank, broad and slow.",
                "The river's steady rush runs under every other sound.",
                "The bank is undercut here, and a river tugs at its crumbling edge.",
                "A river runs wide and fast below the bank, its eddies curling.",
                "A punt lies hauled up on the river bank, its planks sprung.",
            ),
        },
        "season": {
            "spring": (
                "The air smells of wild garlic and wet earth.",
                "New bracken stands knee-high, tender and springy.",
                "The scent of bluebells is sweet on the air.",
                "Last year's leaves lie matted and damp underfoot, new shoots pushing through.",
                "Frogs croak from a wet hollow within earshot.",
            ),
            "summer": (
                "The canopy is thick overhead, and the air beneath it smells of sap.",
                "Bracken stands waist-high, thick and rank-smelling.",
                "Midges dance in clouds wherever the air is still.",
                "Nettles fill every open place, ready to sting.",
                "Honeysuckle climbs through the hazel, its scent sweet on the air.",
            ),
            "autumn": (
                "Fallen leaves lie deep and loose, and the air smells of rot and fungus.",
                "Acorns crack underfoot among the fallen leaves.",
                "The bracken has turned brown and brittle and rattles when brushed.",
                "Bracket fungus juts in shelves from the dead limbs, cold and damp.",
                "What leaves still hang overhead have turned and rattle at every gust.",
            ),
            "winter": (
                "Frozen leaf litter crunches underfoot, and the cold stings the nose.",
                "Bare boughs knock together overhead at every breath of wind.",
                "Frost has stiffened every dead stem, and they break at a touch.",
                "The air is bitter, and every breath smokes in it.",
                "Ice crusts the puddles like glass and cracks underfoot.",
            ),
        },
        "time": {
            "night": (
                "Night has come, and only the nearest shapes can be made out.",
                "Somewhere an owl calls, and something small stirs in the undergrowth.",
                "A fox barks once, somewhere off in the dark.",
                "It is fully dark now, and each small rustle seems nearer than it is.",
                "It is pitch black, with no shape left to make out.",
            ),
            "dawn": (
                "A thin grey light seeps in, and the first bird starts up.",
                "The dark thins to grey, and shapes come out of it one by one.",
                "A robin sings in the half-light, early and alone.",
                "The first light comes on without colour.",
                "A wood pigeon starts up its five-note call, over and over.",
            ),
            "morning": (
                "Birds call back and forth in the undergrowth as the light strengthens.",
                "The light is still weak, and a wren ticks from somewhere low.",
                "A woodpecker drums somewhere, patient and unhurried.",
                "The morning light is pale and still gathering.",
                "A jay screeches an alarm, and the smaller birds go quiet.",
            ),
            "day": (
                "It is full day, and the light is as good as it gets in here.",
                "The birds that sang in the morning are mostly quiet now.",
                "A buzzard mews somewhere up above, out of sight.",
                "It is the middle of the day, and little stirs.",
                "The day is well on, and the light no longer changes.",
            ),
            "afternoon": (
                "Now and then a stick snaps somewhere off in the undergrowth.",
                "The light holds, flat and even.",
                "A squirrel scolds from somewhere above.",
                "The light has begun, very slightly, to tire.",
                "A pigeon claps up out of cover somewhere.",
            ),
            "evening": (
                "Evening comes on, and a blackbird scolds from low in the undergrowth.",
                "It cools toward evening, and the birds settle.",
                "The light is softer now, and the birdsong thins.",
                "A tawny owl tries an early call and goes silent.",
                "Rooks can be heard passing over, on their way to roost.",
            ),
            "dusk": (
                "The light is nearly gone, and every shape blurs into the next.",
                "Something rustles in the undergrowth as the light fails.",
                "The birds go quiet one by one.",
                "Grey fades toward black, and colour has already drained away.",
                "Something heavy moves off, unhurried, into the half-dark.",
            ),
        },
        "weather": {
            "raining": (
                "Rain patters through the branches and drips from every twig.",
                "Rain falls steadily, and the ground grows soft and slick.",
                "A fine rain sifts down, barely more than a mist.",
                "Rain hisses down hard and sheets off every surface.",
                "Rain has soaked the litter through, and it gives like a sponge.",
            ),
            "snowing": (
                "Snow sifts down between the branches and fills the hollows.",
                "Wet snow catches on the branches and slides off in clumps.",
                "Snow falls thick and straight down, settling on every surface.",
                "Fine, dry snow hisses down through the branches.",
                "Snow drives in sideways and piles against one side of everything.",
            ),
            "foggy": (
                "Fog creeps in, and everything beyond a few paces is lost in it.",
                "Fog drips from the branches and dulls each noise to a murmur.",
                "Fog beads on every cobweb and strings them with drops.",
                "Fog pools in the dips and lifts from them by degrees.",
                "The fog clings clammy to every surface.",
            ),
        },
    },
}

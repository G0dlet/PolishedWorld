"""
The fish: one row a species (Fishing Design FD4; Fishing Decomposition FID7,
FI-T7). The eight of the sea's shore, which is the only water the game has.

This module is pure data: no Evennia imports, no logic. `world/fishing.py`
reads it. A new species is a new row here and a prototype of the same key in
`world/prototypes.py` (FI-T8).

THE FIELDS
----------
Two gates, which decide whether a species can be drawn at all:

    water      what it lives in; `salt` is the sea
    seasons    the seasons it is there (`world/gametime_utils.py`)
    floor      the lowest Fishing skill that meets it

What draws it, among those that pass:

    abundance  its weight in the draw, against the others' in the pool

What it likes, which moves the bite test and is never a gate: as gates, the
autumn would have no fish by clear day. An empty tuple is *does not mind*.

    times      times of day (`world/gametime_utils.py`)
    weathers   ROUGH or CALM (`world/weather.py`)
    bait       what each bait adds to the test; one not named adds nothing

The fish itself:

    length_cm  the shortest and the longest
    factor     grams to a cubic centimetre of length: weight is factor x L^3
    fight      how hard it pulls, in per cent, on `flee_skill`'s scale (a
               rabbit 30, a roe deer 50)
    stamina    the rounds it lasts on the line, one to three

Lengths, factors, seasons and likes are FD4's. Abundance, floor, fight,
stamina and bait are starting values (Adam, FI-T7's STOPP 0, 2026-12-25), to
be balanced again when fishing is played.
"""

DAYTIME = ("morning", "day", "afternoon", "evening")

# Every state of `weather.WEATHER_STATES` is one or the other. Snow is rough:
# it is what an autumn storm brings, and the bass is out in it (FID7).
ROUGH = ("raining", "snowing")
CALM = ("clear", "foggy")

ALL_YEAR = ("spring", "summer", "autumn", "winter")

SPECIES = {
    # A shoal fish, the beginner's catch.
    "mackerel": {
        "water": "salt",
        "seasons": ("summer",),
        "floor": 0,
        "abundance": 6,
        "times": DAYTIME,
        "weathers": (),
        "bait": {},
        "length_cm": (25, 45),
        "factor": 0.0075,
        "fight": 20,
        "stamina": 1,
    },
    # The year's first fish; it takes at the surface.
    "garfish": {
        "water": "salt",
        "seasons": ("spring",),
        "floor": 0,
        "abundance": 5,
        "times": DAYTIME,
        "weathers": (),
        "bait": {},
        "length_cm": (45, 85),
        "factor": 0.0010,
        "fight": 20,
        "stamina": 1,
    },
    # A bottom fish on a worm, and always there: the one species of autumn
    # that a new angler meets.
    "flounder": {
        "water": "salt",
        "seasons": ALL_YEAR,
        "floor": 0,
        "abundance": 4,
        "times": ("dusk", "night"),
        "weathers": (),
        "bait": {"worms": 10},
        "length_cm": (20, 45),
        "factor": 0.0100,
        "fight": 10,
        "stamina": 1,
    },
    # Middling, and it fights hard.
    "pollack": {
        "water": "salt",
        "seasons": ALL_YEAR,
        "floor": 20,
        "abundance": 3,
        "times": ("dawn", "dusk"),
        "weathers": (),
        "bait": {},
        "length_cm": (30, 80),
        "factor": 0.0090,
        "fight": 50,
        "stamina": 2,
    },
    # The prized one, which rewards going out in bad weather.
    "sea_bass": {
        "water": "salt",
        "seasons": ("summer", "autumn"),
        "floor": 40,
        "abundance": 2,
        "times": (),
        "weathers": ROUGH,
        "bait": {"worms": 10},
        "length_cm": (30, 80),
        "factor": 0.0110,
        "fight": 40,
        "stamina": 3,
    },
    # Wary: the highest floor, and a worm does not tempt it.
    "grey_mullet": {
        "water": "salt",
        "seasons": ("summer",),
        "floor": 50,
        "abundance": 2,
        "times": (),
        "weathers": CALM,
        "bait": {"worms": -10},
        "length_cm": (30, 65),
        "factor": 0.0110,
        "fight": 40,
        "stamina": 2,
    },
    # The winter's food.
    "cod": {
        "water": "salt",
        "seasons": ("winter",),
        "floor": 0,
        "abundance": 5,
        "times": (),
        "weathers": (),
        "bait": {"worms": 10},
        "length_cm": (30, 100),
        "factor": 0.0100,
        "fight": 30,
        "stamina": 2,
    },
    # Too large for the first tackle: the one that parts the line.
    "conger": {
        "water": "salt",
        "seasons": ALL_YEAR,
        "floor": 30,
        "abundance": 1,
        "times": ("night",),
        "weathers": (),
        "bait": {},
        "length_cm": (80, 180),
        "factor": 0.0030,
        "fight": 70,
        "stamina": 3,
    },
}

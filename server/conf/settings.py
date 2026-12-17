r"""
Evennia settings file.

The available options are found in the default settings file found
here:

https://www.evennia.com/docs/latest/Setup/Settings-Default.html

Remember:

Don't copy more from the default file than you actually intend to
change; this will make sure that you don't overload upstream updates
unnecessarily.

When changing a setting requiring a file system path (like
path/to/actual/file.py), use GAME_DIR and EVENNIA_DIR to reference
your game folder and the Evennia library folders respectively. Python
paths (path.to.module) should be given relative to the game's root
folder (typeclasses.foo) whereas paths within the Evennia library
needs to be given explicitly (evennia.foo).

If you want to share your game dir, including its settings, you can
put secret game- or server-specific settings in secret_settings.py.

"""

# Use the defaults from Evennia unless explicitly overridden
from evennia.settings_default import *

######################################################################
# Evennia base server config
######################################################################

# This is the name of your game. Make it catchy!
SERVERNAME = "PolishedWorld"
CMDSET_UNLOGGEDIN = "evennia.contrib.base_systems.menu_login.UnloggedinCmdSet"
# Registration is closed: staff create every account (Launch Minimum LM4, LM7).
# This one setting closes every player door: the menu login above
# (menu_login.py:93), Evennia's `create` (unloggedin.py:178; not installed here)
# and the website's auth/register, which Evennia leaves ungated and
# web/website/views/accounts.py gates on this same setting.
NEW_ACCOUNT_REGISTRATION_ENABLED = False
# CONNECTION_SCREEN_MODULE = "evennia.contrib.base_systems.menu_login.connection_screens"

# ============================================================
# GAME TIME SYSTEM - 13 Month Fantasy Calendar
# ============================================================
# Time progression: 4x real time (1 real hour = 4 game hours)
# Calendar structure: 13 months × 28 days = 364 days/year
# Real world equivalents:
#   - 6 real hours = 1 game day
#   - 7 real days = 1 game month
#   - 91 real days = 1 game year

TIME_FACTOR = 4

TIME_UNITS = {
    "sec": 1,
    "min": 60,
    "hour": 60 * 60,                          # 3600 seconds
    "day": 60 * 60 * 24,                      # 86400 seconds (24 hours)
    "week": 60 * 60 * 24 * 7,                 # 604800 seconds (7 days)
    "month": 60 * 60 * 24 * 7 * 4,            # 2419200 seconds (28 days = 4 weeks)
    "year": 60 * 60 * 24 * 7 * 4 * 13         # 31449600 seconds (364 days = 13 months)
}

# Starting game time: Year 1, Month 1, Day 1
TIME_GAME_EPOCH = 1

# Fantasy month names for immersive calendar display
MONTH_NAMES = {
    1: "Frostmelt",      # Early Spring
    2: "Greenrise",      # Mid Spring
    3: "Bloomtide",      # Late Spring
    4: "Brightdawn",     # Early Summer
    5: "Sunpeak",        # High Summer
    6: "Harvestwarm",    # Mid Summer
    7: "Goldendays",     # Late Summer
    8: "Leaffall",       # Early Autumn
    9: "Emberwind",      # Mid Autumn
    10: "Darkening",     # Late Autumn
    11: "Frosthold",     # Early Winter
    12: "Deepsnow",      # Deep Winter
    13: "Icewane",       # Late Winter (transitions to Frostmelt)
}

# Season definitions (month numbers for each season)
# Extended summer (4 months) provides more gameplay time
SEASON_MONTHS = {
    "spring": [1, 2, 3],           # 84 days, 12 weeks
    "summer": [4, 5, 6, 7],        # 112 days, 16 weeks
    "autumn": [8, 9, 10],          # 84 days, 12 weeks
    "winter": [11, 12, 13],        # 84 days, 12 weeks
}

# Global weather system.
# interval 1800s = 30 real-min = 2 game-hours @ TIME_FACTOR 4.
# Bump interval if weather feels too twitchy (3600 = 4 game-hours is calmer).
# start_delay=True: keep the seeded 'clear' for the first cycle instead of
# rolling the instant the script is first created.
GLOBAL_SCRIPTS = {
    "weather": {
        "typeclass": "typeclasses.scripts.WeatherScript",
        "interval": 1800,
        "repeats": -1,
        "persistent": True,
        "start_delay": True,
        "desc": "Global weather system",
    },
    # Creature respawn ticker. interval 300s = 5 real-min = 20 game-min @ TIME_FACTOR 4.
    # Sparse spawn (1/species/tick): a depleted 3-rabbit room refills over ~15 real-min.
    # start_delay=False: begin topping up populations right after a restart.
    "creature_spawn": {
        "typeclass": "typeclasses.scripts.CreatureSpawnScript",
        "interval": 300,
        "repeats": -1,
        "persistent": True,
        "start_delay": False,
        "desc": "Maintains creature populations in spawn-flagged rooms",
    },
    # Currency mint/burn ledger (Stage 4). Deliberately has NO interval: this is
    # persistent world-level storage, not a ticker. Registered here so it is
    # auto-created on first start and re-created after any database reset.
    "economy_ledger": {
        "typeclass": "typeclasses.scripts.EconomyLedgerScript",
        "persistent": True,
        "desc": "Mint/burn ledger for the currency economy",
    },
}

# ============================================================
# CURRENCY (Stage 4)
# ============================================================
# The canonical Treasury, named by dbref (typeclasses/treasury.py).
#
# DELIBERATELY LEFT UNSET. There is no sensible default: the Treasury is an
# in-world object an admin creates and places, and a fresh database has none.
# `get_treasury()` returns None while this is unset and every consumer handles
# that -- the faucet simply has no funds, which is the honest state of a temple
# nobody has endowed yet. Unset is also what keeps the test suite deterministic:
# a real dbref here could resolve to an unrelated fixture object in the test
# database and make the audit report the wrong object's balance.
#
# To configure:
#   @create/drop temple treasury:typeclasses.treasury.Treasury
#   (note the #dbref it prints, then uncomment and set the line below)
#   @reload
#
# A dbref, not a key: keys are not unique in Evennia, and an ambiguous lookup is
# not acceptable for the one object money is minted into.
#
# TREASURY_DBREF = "#42"

# Crafting contrib: where to look for CraftingRecipe subclasses.
# Verified settings key (singular RECIPE), read in crafting.py.
CRAFT_RECIPE_MODULES = ["world.recipes"]

# ============================================================
# SKILL PROGRESSION / XP (Stage 4.5)
# ============================================================
# Shape of the skill-progression curve, read by world/progression.py on every
# call (not captured at import) so a change takes effect on @reload.
#
# The cost of the n-th skill point is BASE * 2**((n-1)/SPAN): the per-point
# cost doubles every SPAN points.
#
# THESE VALUES ARE PROVISIONAL (decision P-5). Generous now, tightened never --
# lowering the curve later is free, raising it de-levels characters who already
# earned their number.
#
# To recompute after a play-rate measurement:
#   1. Measure the mean XP banked per successful improvement roll at the skill
#      level you care about (2-5 on a beat, 1 on the floor; the beat rate is
#      1D100 + INT > current, so it falls as the skill rises).
#   2. Decide the target: "how many successful uses should point N cost?"
#   3. BASE  = target uses for point 1 x mean XP per use.
#      SPAN  = the number of points over which you want that to double.
#   4. Sanity-check against world/progression.py's xp_threshold() before
#      committing; at BASE=6/SPAN=20 the thresholds are
#      level 1 = 6, 20 = 170, 50 = 792, 100 = 5 274, 150 = 30 628.
#
# There is no hard cap at 100 (P-7); Legend's >100% band stays reachable.
SKILL_XP_BASE = 6            # XP cost of the very first point (0 -> 1)
SKILL_XP_DOUBLING_SPAN = 20  # points over which the per-point cost doubles

# E.2 trivial-work gate, read by world/knowledge.py's routine_for() on every
# call: a recipe below the top rung stops teaching once the crafter's permanent
# skill (.current) stands MORE than this many points above its min_skill.
# 20 is the rung spacing, the smallest band that leaves no gap in the ladder.
SKILL_TRIVIAL_BAND = 30      # points above a recipe's floor before it is routine

# ============================================================
# CLOTHING CONTRIB
# evennia/contrib/game_systems/clothing/clothing.py
# ============================================================
# NOTE (verified against source): the contrib reads CLOTHING_TYPE_ORDER from
# the *misspelled* key CLOTHING_TYPE_ORDERED (extra D, clothing.py:104-106).
# This list is the contrib default plus the three armour layers (Gear GR6);
# we pin it because B.3's prototypes hardcode these clothing_type strings and
# we don't want an upstream reorder to silently shift our display order. The
# order is only the display order (`is wearing`, `inventory`, what the short
# description reads): the layers stand just before `top`, outermost first, so
# the body reads from the outside in -- bone armour, a linen cuirass, a tunic.
# The three strings are world/gear.py's LAYERS; settings may not import game
# modules, so tests/test_gear.py holds the two together.
CLOTHING_TYPE_ORDERED = [
    "hat", "jewelry",
    "armour_rigid", "armour_flexible", "armour_padding",
    "top", "undershirt", "gloves",
    "fullbody", "bottom", "underpants", "socks", "shoes", "accessory",
]

# One garment per physical body region. Prevents warmth-stacking exploits:
# worn_warmth() sums ALL worn pieces (covered ones included), so without a
# per-slot cap a player could wear many fullbody cloaks for runaway warmth.
# jewelry/accessory are intentionally omitted -> unlimited (decorative, warmth 0).
# The armour layers are omitted too (GR6): the contrib counts per type, and
# armour's rule is one piece per layer *and* Hit Location -- a helm and a
# breastplate share a layer -- so the project's `wear` checks it (GR-T4).
CLOTHING_TYPE_LIMIT = {
    "hat": 1, "top": 1, "undershirt": 1, "gloves": 1,
    "fullbody": 1, "bottom": 1, "underpants": 1, "socks": 1, "shoes": 1,
}

# Deliberately NOT overriding CLOTHING_TYPE_AUTOCOVER: the contrib reads BOTH
# autocover AND cant-cover-with from this single key (clothing.py:131-142), so
# overriding it would clobber cant-cover-with. The default autocover dict
# (top->undershirt, bottom->underpants, fullbody->undershirt+underpants,
# shoes->socks) is already what we want. CLOTHING_OVERALL_LIMIT stays at its default (20).
# Armour covers nothing by itself (GR7): autocover goes by type, so a helm
# would cover a tunic. A cloak hides armour only by order -- `fullbody` shows
# before the layers in world/sdesc.py SHOWING_TYPES.

# ============================================================
# MULTIMATCH FORM (Names, NM9)
# ============================================================
# `1-fiber`, `2-fiber`: the number goes FIRST. Evennia's default is the suffix
# `fiber-1` (settings_default.py:417, :425); the rpsystem contrib's emote parser
# reads `/2-tall` itself (rpsystem.py:207, :423-428), and these two lines are
# its README's (README.md:80-81), so the game has one form everywhere.
#
# The pair must change together (settings_default.py:415-416): the REGEX is
# what the search reads, the TEMPLATE is what the multimatch error prints, and
# a template that disagrees teaches players a form the search ignores.
# tests/test_multimatch.py holds the pair to each other.
#
# Read elsewhere: world/barter.py's `offer` asks this regex whether a
# digit-led segment is a numbered item before it reads it as coin.
#
# Known limit: the name group stops at the first hyphen, so `1-half-cloak`
# is found through the fuzzy fallback on `half`, not by its full key.
SEARCH_MULTIMATCH_REGEX = r"(?P<number>[0-9]+)-(?P<name>[^-]*)(?P<args>.*)"
SEARCH_MULTIMATCH_TEMPLATE = " {number}-{name}{aliases}{info}\n"

# ============================================================
# XYZGRID (World Grid Design XG7, XG8; Foundation Decomposition XG-T1)
# ============================================================
# The grid is built outside the game with `evennia xyzgrid spawn` (XG4), so
# the contrib's launcher command is added to `evennia` itself. No setting
# names the maps: each is added once with `evennia xyzgrid add <module>`
# (the first, `world.maps.alpha_north`, XG-T3), and the grid's script keeps
# the list in its own Attribute.
EXTRA_LAUNCHER_COMMANDS["xyzgrid"] = "evennia.contrib.grid.xyzgrid.launchcmd.xyzcommand"

# The two prototypes every map room and map exit is built from: `xyz_room`
# and `xyz_exit` (evennia/contrib/grid/xyzgrid/prototypes.py).
PROTOTYPE_MODULES += ["evennia.contrib.grid.xyzgrid.prototypes"]

# Out of the box those prototypes name the contrib's XYZRoom and XYZExit,
# which sit straight on DefaultRoom and DefaultExit. These make every grid
# room the project's Room (Extended Room, the panel pushes, the creatures'
# turn) and every grid exit the project's Exit (at_failed_traverse, XGD9).
# The prototype module reads both at import (prototypes.py), so they must
# stand in this file, not be set later. The minimap is off on GridRoom (XG8).
XYZROOM_PROTOTYPE_OVERRIDE = {"typeclass": "typeclasses.gridrooms.GridRoom"}
XYZEXIT_PROTOTYPE_OVERRIDE = {"typeclass": "typeclasses.gridrooms.GridExit"}

######################################################################
# Settings given in secret_settings.py override those in this file.
######################################################################
try:
    from server.conf.secret_settings import *
except ImportError:
    print("secret_settings.py file not found or failed to import.")

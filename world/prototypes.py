"""
Prototypes

A prototype is a simple way to create individualized instances of a
given typeclass. It is dictionary with specific key names.

For example, you might have a Sword typeclass that implements everything a
Sword would need to do. The only difference between different individual Swords
would be their key, description and some Attributes. The Prototype system
allows to create a range of such Swords with only minor variations. Prototypes
can also inherit and combine together to form entire hierarchies (such as
giving all Sabres and all Broadswords some common properties). Note that bigger
variations, such as custom commands or functionality belong in a hierarchy of
typeclasses instead.

A prototype can either be a dictionary placed into a global variable in a
python module (a 'module-prototype') or stored in the database as a dict on a
special Script (a db-prototype). The former can be created just by adding dicts
to modules Evennia looks at for prototypes, the latter is easiest created
in-game via the `olc` command/menu.

Prototypes are read and used to create new objects with the `spawn` command
or directly via `evennia.spawn` or the full path `evennia.prototypes.spawner.spawn`.

A prototype dictionary have the following keywords:

Possible keywords are:
- `prototype_key` - the name of the prototype. This is required for db-prototypes,
  for module-prototypes, the global variable name of the dict is used instead
- `prototype_parent` - string pointing to parent prototype if any. Prototype inherits
  in a similar way as classes, with children overriding values in their parents.
- `key` - string, the main object identifier.
- `typeclass` - string, if not set, will use `settings.BASE_OBJECT_TYPECLASS`.
- `location` - this should be a valid object or #dbref.
- `home` - valid object or #dbref.
- `destination` - only valid for exits (object or #dbref).
- `permissions` - string or list of permission strings.
- `locks` - a lock-string to use for the spawned object.
- `aliases` - string or list of strings.
- `attrs` - Attributes, expressed as a list of tuples on the form `(attrname, value)`,
  `(attrname, value, category)`, or `(attrname, value, category, locks)`. If using one
   of the shorter forms, defaults are used for the rest.
- `tags` - Tags, as a list of tuples `(tag,)`, `(tag, category)` or `(tag, category, data)`.
-  Any other keywords are interpreted as Attributes with no category or lock.
   These will internally be added to `attrs` (equivalent to `(attrname, value)`.

See the `spawn` command and `evennia.prototypes.spawner.spawn` for more info.

"""

## example of module-based prototypes using
## the variable name as `prototype_key` and
## simple Attributes

# from random import randint
#
# GOBLIN = {
# "key": "goblin grunt",
# "health": lambda: randint(20,30),
# "resists": ["cold", "poison"],
# "attacks": ["fists"],
# "weaknesses": ["fire", "light"],
# "tags": = [("greenskin", "monster"), ("humanoid", "monster")]
# }
#
# GOBLIN_WIZARD = {
# "prototype_parent": "GOBLIN",
# "key": "goblin wizard",
# "spells": ["fire ball", "lighting bolt"]
# }
#
# GOBLIN_ARCHER = {
# "prototype_parent": "GOBLIN",
# "key": "goblin archer",
# "attacks": ["short bow"]
# }
#
# This is an example of a prototype without a prototype
# (nor key) of its own, so it should normally only be
# used as a mix-in, as in the example of the goblin
# archwizard below.
# ARCHWIZARD_MIXIN = {
# "attacks": ["archwizard staff"],
# "spells": ["greater fire ball", "greater lighting"]
# }
#
# GOBLIN_ARCHWIZARD = {
# "key": "goblin archwizard",
# "prototype_parent" : ("GOBLIN_WIZARD", "ARCHWIZARD_MIXIN")
# }

# --- Foraging: berries & berry bush ---

# Food on the decay clock (Food Decomposition FO-T2, §3): `shelf_life` is the
# effective game hours a food is fresh; it turns from 1x, is off from 2x and
# has ended at 3x. One line per stage, shown at a look and never a number.
MEAT_STAGE_LINES = (
    "The flesh is firm.",
    "It has begun to turn; the smell is sweetish.",
    "It has gone off and stinks.",
)
BERRY_STAGE_LINES = (
    "They are plump and firm.",
    "They are soft and bruised.",
    "They have gone to mould.",
)
DRIED_STAGE_LINES = (
    "It is hard and dry.",
    "It has gone soft and smells stale.",
    "It is furred with mould.",
)
ROAST_STAGE_LINES = (
    "It smells of smoke and fat.",
    "The fat has gone dull, and it smells stale.",
    "It has gone off and stinks.",
)
FISH_STAGE_LINES = (
    "The flesh is firm, and it smells of the sea.",
    "It has begun to turn; the eyes have sunk and gone dull.",
    "It has gone soft and stinks.",
)
RAW_MEAT_SHELF_LIFE = 24
ROAST_SHELF_LIFE = 72           # three game days
DRIED_MEAT_SHELF_LIFE = 672     # one game month of 28 days
BERRY_SHELF_LIFE = 48

BERRIES = {
    "prototype_key": "berries",
    "typeclass": "typeclasses.consumables.Food",
    "key": "handful of berries",
    "desc": "A small handful of wild berries, tart and faintly sweet.",
    "restore_amount": 10,
    "consume_message": "You eat the berries. Tart, but they take the edge off your hunger.",
    "shelf_life": BERRY_SHELF_LIFE,
    "stage_lines": BERRY_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

BERRY_BUSH = {
    "prototype_key": "berry_bush",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "berry bush",
    "aliases": ["bush"],
    "desc": "A low, tangled bush, its branches dotted with small wild berries.",
    "resource_type": "berries",
    "max_yield": 5,
    "regen_interval": 3600,        # game-seconds per berry (see note)
    "available": 5,
    "yield_prototype": "berries",  # must equal BERRIES' prototype_key
}

SPRING = {
    "prototype_key": "spring",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "natural spring",
    "aliases": ["spring", "water"],
    "desc": "Cold, clear water wells up from between mossy stones and trickles away downhill.",
    "resource_type": "water",
    "is_water_source": True,
}

PLANT_FIBER = {
    "prototype_key": "plant_fiber",
    "typeclass": "typeclasses.objects.Object",
    "key": "plant fiber",
    "aliases": ["fiber"],
    "desc": (
        "A loose bundle of tough, stringy fibres stripped from a fibrous "
        "plant. Twisted together, they could be worked into cordage."
    ),
    # The crafting contrib matches consumables by tag key within the
    # 'crafting_material' category. "fiber" is what recipes will list.
    "tags": [("fiber", "crafting_material")],
    "enc": 0,   # Q6: at least the twine it is twisted into (twine ENC 0)
}

RAW_GOURD = {
    "prototype_key": "raw_gourd",
    "typeclass": "typeclasses.objects.Object",
    "key": "gourd",
    "aliases": ["raw gourd"],
    "desc": (
        "A hard-shelled gourd, light and hollow once dried. Fitted with a "
        "strap and a stopper, it could be made to hold water."
    ),
    "tags": [("gourd", "crafting_material")],
    "enc": 1,   # Q6: at least the waterskin it is made into (waterskin ENC 1)
}

FIBER_PLANT = {
    "prototype_key": "fiber_plant",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "fibrous plant",
    "aliases": ["plant", "fibre plant"],
    "desc": "A clump of tall, sinewy stalks whose stems peel into long, tough fibres.",
    "resource_type": "fibres",
    "max_yield": 6,
    "regen_interval": 1800,          # game-seconds per fibre; abundant (3 needed per twine)
    "available": 6,
    "yield_prototype": "plant_fiber",  # must equal PLANT_FIBER's prototype_key
}

GOURD_VINE = {
    "prototype_key": "gourd_vine",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "gourd vine",
    "aliases": ["vine", "gourd plant"],
    "desc": "A sprawling vine heavy with hard-shelled gourds ripening along the ground.",
    "resource_type": "gourds",
    "max_yield": 3,
    "regen_interval": 7200,          # game-seconds per gourd; scarcer (1 per waterskin)
    "available": 3,
    "yield_prototype": "raw_gourd",    # must equal RAW_GOURD's prototype_key
}

# --- Bootstrap primitives: stone & stick (gathered) + their nodes ---
# The zero-to-tool loop's raw inputs. STONE + STICK (+ fibre) feed the ungated
# StoneKnifeRecipe (C.3); STONE also anchors future toolmaking. Same shape as
# PLANT_FIBER/FIBER_PLANT: a crafting_material item, and a ResourceNode whose
# yield_prototype equals the material's prototype_key. Nodes are discovered by
# `forage` automatically (ResourceNode + yield_prototype, not a water source).

STONE = {
    "prototype_key": "stone",
    "typeclass": "typeclasses.objects.Object",
    "key": "stone",
    "aliases": ["rock"],
    "desc": (
        "A fist-sized stone, hard and angular. Struck against another, a shard "
        "could be knapped off to take a rough cutting edge."
    ),
    # Matched by tag-key "stone" within the crafting_material category, exactly
    # as PLANT_FIBER uses "fiber".
    "tags": [("stone", "crafting_material")],
    "enc": 1,   # Q6: fist-sized; AoL p. 29 Milling Stones (a pair) ENC 2
}

STICK = {
    "prototype_key": "stick",
    "typeclass": "typeclasses.objects.Object",
    "key": "stick",
    "aliases": ["branch"],
    "desc": (
        "A straight length of dry wood, snapped free of a deadfall. Sound "
        "enough to serve as a handle or haft."
    ),
    "tags": [("stick", "crafting_material")],
    "enc": 0,   # Q6: haft-length, short of AoL p. 29 Walking Stick (ENC 1)
}

STONE_OUTCROP = {
    "prototype_key": "stone_outcrop",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "rocky outcrop",
    "aliases": ["outcrop", "rocks"],
    "desc": (
        "A shelf of weathered rock breaking through the soil, loose stones "
        "scattered at its foot for the taking."
    ),
    "resource_type": "stones",
    "max_yield": 4,
    "regen_interval": 3600,          # game-seconds/stone; quarried, slower than fibre
    "available": 4,
    "yield_prototype": "stone",      # must equal STONE's prototype_key
}

STICK_DEADFALL = {
    "prototype_key": "stick_deadfall",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "fallen branches",
    "aliases": ["deadfall", "branches", "sticks"],
    "desc": (
        "A tangle of dead branches and dry twigs, heaped where a limb came "
        "down. Easy pickings for handles and hafts."
    ),
    "resource_type": "sticks",
    "max_yield": 6,
    "regen_interval": 1800,          # game-seconds/stick; abundant, like fibre
    "available": 6,
    "yield_prototype": "stick",      # must equal STICK's prototype_key
}

TWINE = {
    "prototype_key": "twine",
    "typeclass": "typeclasses.objects.Object",
    "key": "length of twine",
    "aliases": ["twine", "cord", "cordage"],
    "desc": "A length of twine twisted from plant fibres \u2014 rough but serviceable cordage.",
    # Twine is itself a crafting material (consumed by the waterskin recipe in 3.3).
    "tags": [("twine", "crafting_material")],
    "enc": 0,   # Q6: too light to score (AoL p. 28 Elfen Bowstring, ENC "—")
}

WATERSKIN = {
    "prototype_key": "waterskin",
    "typeclass": "typeclasses.consumables.Drink",
    "key": "waterskin",
    "aliases": ["skin"],
    "desc": "A hollow gourd fitted with a twine strap and a snug stopper, light enough to carry a few draughts of water.",
    # Drink's AttributeProperty fields, set per-prototype (same pattern as BERRIES):
    "charges": 0,            # crafted EMPTY — must be filled at a water source
    "max_charges": 5,        # quality-scaling deferred to Task 4.1
    "restore_amount": 15,
    "refillable": True,
    "enc": 1,   # Legend core p. 119 / AoL p. 29: Waterskin, ENC 1
}

LEATHER_WATERSKIN = {
    "prototype_key": "leather_waterskin",
    "typeclass": "typeclasses.consumables.Drink",
    "key": "leather waterskin",
    # "skin" is the gourd's alias too, on purpose: who carries both and writes
    # `skin` is asked which, and `waterskin` alone stays the gourd (VSD4).
    "aliases": ["skin", "leather skin"],
    "desc": (
        "A pouch of tanned leather, folded over and stitched close, its neck "
        "bound shut with twine. Water carried in it tastes a little of the "
        "hide."
    ),
    # SOURCE: LeatherWaterskinRecipe (leather + twine). SINK: every refill
    # wears it (WaterVessel.REFILL_WEAR) until it splits.
    "charges": 0,            # crafted empty, as the gourd
    "max_charges": 8,        # a serviceable make's; the recipe writes the band's
    "restore_amount": 15,
    "refillable": True,
    "enc": 1,   # AoL's adventuring kit: Water Flask (full), ENC 1 (VSD3)
}

LEATHER_BUCKET = {
    "prototype_key": "leather_bucket",
    # A plain WaterVessel (VSD2): drunk from straight it spills three draughts
    # for each one swallowed, and it has no restore_amount of its own.
    "typeclass": "typeclasses.consumables.WaterVessel",
    "key": "leather bucket",
    "aliases": ["bucket"],
    "desc": (
        "Two pieces of leather stitched into a deep pail. One stick is bent "
        "round the mouth to hold it open, another lashed across it for a "
        "handle. Full, it drags at the arm."
    ),
    # SOURCE: LeatherBucketRecipe (leather x2 + stick x2 + twine). SINK: every
    # refill wears it, as the skins.
    "charges": 0,            # crafted empty
    "max_charges": 20,       # a serviceable make's; the recipe writes the band's
    "refillable": True,
    "enc": 2,   # Water Design VP4: the full bucket's weight, one number (VSD3)
}

KNIFE = {
    "prototype_key": "knife",
    "typeclass": "typeclasses.tools.Tool",
    "key": "knife",
    "aliases": ["blade"],
    "desc": "A simple bladed knife, handy for shaping and cutting.",
    "tags": [("knife", "crafting_tool")],
    "enc": 0,   # Legend core p. 106: Knife, ENC "—" -- too light to score
}

# --- Bootstrap tool: crude stone knife (crafted, C.3) ---
# The zero-to-tool loop's OUTPUT: a knapped stone flake lashed to a haft. A real
# Tool typeclass (so it owns `condition` for free via DurableObject), tagged
# ("knife", "crafting_tool") -- the SAME tool-key as the metal KNIFE, so it
# satisfies every recipe that wants a knife (waterskin, leather). DISTINCT from
# KNIFE (locked decision a): a named, world-flavoured crude tool and a target for
# Component D wear balance. It starts at `condition` 40, not the DurableObject
# default (100) -- see the "condition" line below (D.5).
STONE_KNIFE = {
    "prototype_key": "stone_knife",
    "typeclass": "typeclasses.tools.Tool",
    "key": "stone knife",
    # NOT "knife"/"blade": individuated so it never multimatches the metal KNIFE
    # (key "knife", alias "blade"). Tool-matching is by TAG, not name, so this
    # alias choice costs nothing downstream.
    "aliases": ["stone blade"],
    "desc": (
        "A crude knife: a sharp-knapped stone flake lashed to a short wooden "
        "haft with plant fibre. Rough, but it holds an edge well enough to work."
    ),
    "tags": [("knife", "crafting_tool")],
    # Data-driven repair (D.4): a stone knife is re-hafted, not patched -- re-lash
    # the flake to a fresh stick with plant fibre. Tag-keys: STICK ("stick") +
    # PLANT_FIBER ("fiber"). Overrides CmdRepair's cloth/twine default.
    "repair_materials": ("stick", "fiber"),
    # Data-driven repair TOOL (G.2): re-hafting is bare-handed, so no tool eases
    # it -- "" means "no tool needed", read by CmdRepair._tool_modifier as a flat
    # 0 (no bonus, no penalty). This also stops a carried needle from wrongly
    # shifting a stone-knife repair (the old garment-centric bug).
    "repair_tool_tag": "",
    # Crude bootstrap tool: short-lived so wear is felt early (D.5). Overrides
    # DurableObject's autocreate-100. Metal KNIFE stays pristine (no override).
    "condition": 40,
    "enc": 0,   # Legend core p. 106: Knife, ENC "—" -- too light to score
}

# --- Felling chain: flint, stone axe, wood, tree, club (AC2.2) ---
# The second bootstrap loop. Flint (gathered bare-handed) + stick + twine make
# the stone axe; the axe is the only way to take wood from a TREE (its
# required_tool, checked and worn by `forage`, AC2.1); wood's first consumer is
# the club. Every item carries Legend ENC (`enc`, AD8): from the rulebook where
# it gives one, else Q6's rule -- too light to score is stored as 0, and the
# 20-to-1 counting is left to the weight mechanic. Nothing reads `enc` yet.
# Nodes carry none: they cannot be picked up.

FLINT = {
    "prototype_key": "flint",
    "typeclass": "typeclasses.objects.Object",
    "key": "flint nodule",
    "aliases": ["flint"],
    "desc": (
        "A knobbly nodule of flint, chalk-white outside and glassy dark within. "
        "Struck right, it flakes away in sharp-edged shells."
    ),
    # tag-key "flint" is what recipes list in consumable_tags. SOURCE: the
    # flint_scatter node. SINK: StoneAxeRecipe knaps it into the axe head.
    # `build fire` asks for one carried and does not spend it (Food FO-T10).
    "tags": [("flint", "crafting_material")],
    "enc": 0,   # Q6: too light to score (AoL lists flint and tinder as "—")
}

FLINT_SCATTER = {
    "prototype_key": "flint_scatter",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "flint scatter",
    "aliases": ["scatter", "flints"],
    "desc": (
        "A spill of pale flint nodules weathering out of a chalky bank, the "
        "ground around them glittering with old flakes."
    ),
    "resource_type": "flint",
    "max_yield": 4,
    "regen_interval": 3600,          # game-seconds/nodule; as the stone outcrop
    "available": 4,
    "yield_prototype": "flint",      # must equal FLINT's prototype_key
}

# The felling tool. A Tool (condition via DurableObject), tagged ("axe",
# "crafting_tool"): the tag `forage` checks against TREE's required_tool, and
# what the registry's `axe` entry points at. No bare "axe" alias -- the stone
# knife's lesson: a future metal axe must never multimatch it.
STONE_AXE = {
    "prototype_key": "stone_axe",
    "typeclass": "typeclasses.tools.Tool",
    "key": "stone axe",
    "aliases": ["stone hatchet"],
    "desc": (
        "A knapped flint head seated in a split wooden haft and bound tight with "
        "twine. Heavy at the business end, and sharp enough to bite into a trunk."
    ),
    # SOURCE: StoneAxeRecipe (flint + stick + twine). Never consumed (a tool).
    # SINK: wear -- every successful `forage` from a TREE costs it
    # FORAGE_TOOL_WEAR, and a broken axe is refused until repaired.
    "tags": [("axe", "crafting_tool")],
    # Re-hafted, not patched: a fresh stick, lashed with twine (D.4). Without
    # this CmdRepair falls back to the garment default (cloth/twine + needle).
    "repair_materials": ("stick", "twine"),
    "repair_tool_tag": "",           # bare-handed: no tool eases it (G.2)
    "condition": 40,                 # crude bootstrap tool, as STONE_KNIFE (D.5)
    "enc": 1,                        # Legend core p. 106: Hatchet, ENC 1
}

WOOD = {
    "prototype_key": "wood",
    "typeclass": "typeclasses.objects.Object",
    "key": "length of wood",
    "aliases": ["wood", "log"],
    "desc": "A length of green timber hacked from a living trunk, heavy and sound.",
    # tag-key "wood" -- one generic tag, species is flavour (AD2, DECISION #10).
    # SOURCE: the tree node, axe required. SINK: ClubRecipe and the other
    # recipes that name it, and the fire (`build fire`, `feed fire`; FO-T10).
    "tags": [("wood", "crafting_material")],
    "enc": 1,   # Q6: at least the club it is shaped into (club ENC 1)
}

TREE = {
    "prototype_key": "tree",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "tree",
    "aliases": ["trunk"],
    "desc": (
        "A tall ash, straight-grained and grey-barked, its lower limbs within "
        "reach of an axe. Nothing comes off it by hand."
    ),
    "resource_type": "wood",
    "max_yield": 3,
    "regen_interval": 7200,          # game-seconds/length; scarcer, as the gourd vine
    "available": 3,
    "yield_prototype": "wood",       # must equal WOOD's prototype_key
    "required_tool": "axe",          # crafting_tool tag-key; `forage` refuses without one
}

CLUB = {
    "prototype_key": "club",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "club",
    "aliases": ["cudgel"],
    "desc": "A length of wood shaped to a heavy, knotted head and a grip worn smooth.",
    # SOURCE: ClubRecipe (wood). SINK: repair (wood; a knife) once a fight
    # wears it -- nothing wears a weapon before ML (GR19).
    "enc": 1,   # Legend core p. 106: Club, ENC 1
    # GR24: what mends it (commands/repair_commands.py reads both).
    "repair_materials": ("wood",),
    "repair_tool_tag": "knife",
}

# --- Clay chain: clay, clay bank, sling bullet (AC2.3) ---
# Clay is dug bare-handed from a CLAY_BANK; its first consumer is the sling
# bullet, rolled by hand and left to dry in the sun. Sun-dried is a real stage,
# not a collapsed one (AoL's potter makes "sun-dried" jugs); the fired variant
# is BLOCKED: kiln, and no drying timer is modelled (a per-object timer, AGENTS
# section 1 rule 7). Both items carry `enc` (AD8): 0 is Q6's "too light to
# score", never weightless -- the weight mechanic counts such items 20 to 1.

CLAY = {
    "prototype_key": "clay",
    "typeclass": "typeclasses.objects.Object",
    "key": "lump of clay",
    "aliases": ["clay"],
    "desc": (
        "A fist-sized lump of grey riverbank clay, cold and slick, that keeps "
        "the print of every finger pressed into it."
    ),
    # tag-key "clay" is what recipes list in consumable_tags. SOURCE: the
    # clay_bank node. SINK: SlingBulletRecipe rolls it into a bullet.
    "tags": [("clay", "crafting_material")],
    "enc": 0,   # Q6: at least the bullet it is rolled into (bullet ENC 0)
}

CLAY_BANK = {
    "prototype_key": "clay_bank",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "clay bank",
    "aliases": ["bank"],
    "desc": (
        "A slumped bank of grey clay where the water has cut into the slope, "
        "smooth and glistening where it is wet."
    ),
    "resource_type": "clay",
    "max_yield": 4,
    "regen_interval": 3600,          # game-seconds/lump; as the flint scatter
    "available": 4,
    "yield_prototype": "clay",       # must equal CLAY's prototype_key
}

SLING_BULLET = {
    "prototype_key": "sling_bullet",
    "typeclass": "typeclasses.objects.Object",
    "key": "sling bullet",
    # The plurals answer `get bullets` and `drop sling bullets` (Projectiles
    # PJD10 (3)); a craft gives ten at a success (PJD9).
    "aliases": ["bullet", "bullets", "sling bullets"],
    "desc": "A hard oval of sun-dried clay, rolled smooth between the palms.",
    # SOURCE: SlingBulletRecipe (clay). SINK: every shot spends it, hit or
    # miss (Combat Design PJ9; `gear.AMMUNITION`'s `spent`, deleted in
    # `world.fight.exchange`).
    "enc": 0,   # AoL: Sling Bullets (10), ENC "—" -- too light to score (Q6)
}

RABBIT = {
    "prototype_key": "rabbit",
    "typeclass": "typeclasses.creatures.Creature",
    "key": "rabbit",
    "aliases": ["bunny", "coney"],
    "desc": (
        "A small wild rabbit with a soft grey-brown coat, ears flat against "
        "its back. It freezes, watchful, ready to bolt at the first wrong move."
    ),
    # siz 4 overrides the typeclass default (8): a rabbit is small prey. The
    # value is the project's own (Hunt Reconciliation HRD8): the books have no
    # rabbit, and the smallest dogs are SIZ 1D3, 2 on average, while 4 is the
    # medium mongrel's 1D6 (Monsters of Legend p. 110). At 2 its meat would go
    # from 2 to 1 and its General Hit Points from 4 to 3; whether 4 stands is
    # a calibration row read against the alpha's ledger, meat made against
    # hunger (OQ-CE1). It drives harvest yield (H4) and the Hit Points below;
    # the hunt does not read it, and rolls against `flee_skill` alone.
    "siz": 4,
    # con 4 is the hawk's (Monsters of Legend p. 113: CON 2D3, average 4): the
    # books have no rabbit (pp. 103-122), and the hawk is the only wild animal
    # of its size. With siz 4: 4 General Hit Points, a Critical Wound rating
    # of 2 and Resilience 22 (Creatures CE2, CE7; world/creature_wounds.py).
    "con": 4,
    # Evade 90 % and 4 Combat Actions are the hawk's row too (Monsters of
    # Legend p. 113), printed and not worked out: the core rule (DEX 29,
    # INT 4) would give 3. The rabbit dodges seventeen blows in eighteen
    # (Close Combat ML2). The fight reads them (ML-T9); the hunt does not,
    # and rolls against `flee_skill`.
    "evade": 90,
    "combat_actions": 4,
    # Strike Rank +19 is the hawk's too (Monsters of Legend p. 113; Combat
    # Design DR9 (1)), read for the opening beat (DR6 (2); Dangerous Rooms
    # DR-T10): 1.7 seconds to the floor's half second on ML3's scale. A
    # rabbit spawned before this reads None and has no opening; DRD12's
    # entry deletes every creature and seeds them again.
    "strike_rank": 19,
    # Explicit even though it matches the default -- the rabbit is the canonical
    # owner of the "rabbit" harvest table (meat + a small hide, H4.2).
    "harvest_template": "rabbit",
    # Tag fauna by species so the spawn script (H1.3) and admin tools can query
    # creatures -- mirrors the monster-tag convention in the file's examples.
    "tags": [("rabbit", "creature")],
    # flee_skill intentionally left to the typeclass default (30); the hunt
    # difficulty knob is tuned at H2.2, not baked into the prototype here.
}

WOLF = {
    "prototype_key": "wolf",
    "typeclass": "typeclasses.creatures.Creature",
    "key": "wolf",
    "desc": (
        "A lean grey wolf, long in the leg, its coat coarse and darker along "
        "the spine. It stands with its head low and its weight forward. It "
        "smells of wet fur."
    ),
    # The book's row whole (Monsters of Legend p. 122; Combat Design DR8 (1)).
    # SIZ 10 and CON 14 give 12 General Hit Points, a Critical Wound rating
    # of 6 and Resilience 52 (Creatures CE4, CE7) -- the figure printed, so
    # no `resilience` is stored. SIZ drives the harvest too: five of meat,
    # three hides and two bones (Dangerous Rooms DRD9).
    "siz": 10,
    "con": 14,
    # Fur and hide, 2 at every location the book gives; one figure, since
    # General Hit Points have no locations (CE4, CE9).
    "natural_ap": 2,
    # Evade 55 % and 2 Combat Actions, printed and not worked out (ML2).
    "evade": 55,
    "combat_actions": 2,
    "strike_rank": 12,
    # Read for Knockback (DR-T21) and the leap (DR-T22); nothing reads them
    # before.
    "athletics": 80,
    "leaps": True,
    # It goes for every prey it sees (DR4 (1)); `hunt` refuses it (DR-T11).
    "temper": True,
    # The book's two rows, both size M. It strikes with the bite, the higher
    # skill (DR8 (2)); each name is its own verb and noun (DRD7 (1)).
    "natural_weapons": {
        "bite": {"skill": 60, "damage": "1D8", "size": "M"},
        "claw": {"skill": 30, "damage": "1D3", "size": "M"},
    },
    # `fight.AGGRESSIVE`, written out: the spawner stores it as `db.tactics`,
    # the row `fight.tactics_of` reads (DRD4). A species with a temper and
    # two Combat Actions must not stand on the default *guarded*, which asks
    # for a full pool before a blow (tests/test_wolf.py).
    "tactics": "aggressive",
    "harvest_template": "wolf",
    "tags": [("wolf", "creature")],
}

ROE_DEER = {
    "prototype_key": "roe_deer",
    "typeclass": "typeclasses.creatures.Creature",
    "key": "roe deer",
    "aliases": ["deer"],
    "desc": (
        "A slight roe deer, brown along the back and pale at the rump, no "
        "taller at the shoulder than a man's hip. It stands with one forefoot "
        "raised, nostrils working at the air. Its ears turn toward each sound "
        "before its head does."
    ),
    # siz 8 is the project's own (Forest Species FA5): the book's deer is a
    # stag of SIZ 3D6+12 and a hind of 3D6+9 (Monsters of Legend p. 109), and
    # a roe deer is about a third of that. With con 11: 10 General Hit
    # Points, a Critical Wound rating of 5 and Resilience 43 (Creatures CE4,
    # CE7; FA5) -- worked out, so no `resilience` is stored: the book's 58
    # is the stag's. SIZ drives the harvest too: four of meat, two hides and
    # two bones (FA7).
    "siz": 8,
    # The book's deer, CON 3D6, its average (Monsters of Legend p. 109).
    "con": 11,
    # Hide, 1 at every location the book gives; one figure, since General
    # Hit Points have no locations (CE4, CE9).
    "natural_ap": 1,
    # Evade 70 %, 3 Combat Actions and Strike Rank +13: the book's deer,
    # printed and not worked out (ML2; FA5). The fight reads them; the hunt
    # does not, and rolls against `flee_skill`.
    "evade": 70,
    "combat_actions": 3,
    "strike_rank": 13,
    # The project's own (FA6), written here rather than left to the class's
    # 30, at which a deer is exactly as easy as a rabbit and gives twice of
    # everything. The hunt reads it alone; a club does not bring a deer down.
    "flee_skill": 50,
    # No `temper`, no `natural_weapons`, no `tactics`: it flees, and `hunt`
    # takes it as quarry (RDD2).
    "harvest_template": "roe_deer",
    "tags": [("roe_deer", "creature")],
}

# --- Tailoring: woven cloth (intermediate material) + sewing tool ---
# CLOTH is the middle of the tailoring chain: plant fibre -> cloth -> garment.
# Its tag-key "cloth" is what garment recipes list in consumable_tags. Source =
# ClothRecipe (world/recipes.py). A durability/wear SINK is deferred (same plan
# as the waterskin: a future task adds _finalize_item + per-use wear).

CLOTH = {
    "prototype_key": "cloth",
    "typeclass": "typeclasses.objects.Object",
    "key": "bolt of cloth",
    "aliases": ["cloth"],
    "desc": (
        "A length of plain woven cloth, twisted and worked from plant fibres. "
        "Cut and stitched, it can be made into a garment."
    ),
    "tags": [("cloth", "crafting_material")],
    "enc": 0,   # Q6: at least the shirt it is sewn into (shirt ENC 0)
}

# --- Healing: the bandage (Healing HL-T5; Combat Design HL5) ---
# First Aid uses up one bandage, or one cloth at -20 %. Its tag-key "bandage"
# is what `treat` (HL-T10) and the healer's kit's recipe (HL-T6) match.
# Source = BandageRecipe (world/recipes.py), two from one cloth.

BANDAGE = {
    "prototype_key": "bandage",
    "typeclass": "typeclasses.objects.Object",
    "key": "bandage",
    "desc": (
        "A strip of plain cloth, cut clean and rolled tight, "
        "kept for binding a wound."
    ),
    "tags": [("bandage", "crafting_material")],
    "enc": 0,   # lighter than the cloth it is cut from (cloth ENC 0)
}

NEEDLE = {
    "prototype_key": "needle",
    "typeclass": "typeclasses.tools.Tool",
    "key": "sewing needle",
    "aliases": ["needle"],
    "desc": "A slender needle for stitching cloth. Handy, but not strictly needed.",
    # crafting_tool, NOT crafting_material: tools are matched separately and are
    # never consumed. Its own crafting source (bone/bronze) is a future task; the
    # garment recipe works WITHOUT it at a -20 improvised penalty until then.
    "tags": [("needle", "crafting_tool")],
    "enc": 0,   # Q6: too light to score (Legend core p. 112: a craft-tools set is ENC 1)
}

# --- Bootstrap tool: bone needle (crafted from harvested bone, C.4) ---
# The tailoring bootstrap's OUTPUT, deliberately hunting-linked: its only input
# is `bone`, harvested from a corpse (C.4 harvest part). A real Tool (owns
# `condition` via DurableObject), tagged ("needle","crafting_tool") -- the SAME
# tool-key as the plain NEEDLE, so it satisfies every recipe that wants a needle
# (linen shirt, leather boots). DISTINCT from NEEDLE (parity with stone_knife):
# a crude, world-flavoured tool and a Component D wear target, while NEEDLE stays
# as a future bronze/metal needle. Start `condition` autocreates to 100.
BONE_NEEDLE = {
    "prototype_key": "bone_needle",
    "typeclass": "typeclasses.tools.Tool",
    "key": "bone needle",
    # NOT a bare "needle" alias: individuated so it never multimatches the plain
    # NEEDLE (alias "needle"). Tool-matching is by TAG, not name, so this costs
    # nothing downstream.
    "aliases": ["bone pin"],
    "desc": (
        "A crude needle ground from a splinter of bone, its eye bored by hand. "
        "Rough at the point, but it draws thread through cloth well enough."
    ),
    "tags": [("needle", "crafting_tool")],
    # Data-driven repair (D.4): re-grind the point from a fresh bone splinter.
    # Single-material by design (balance-tunable later); tag-key BONE ("bone").
    "repair_materials": ("bone",),
    # Data-driven repair TOOL (G.2): re-grinding the point is bare-handed, so no
    # tool eases it -- "" = "no tool needed" (flat 0 in CmdRepair._tool_modifier),
    # and a carried needle can't wrongly shift a bone-needle repair.
    "repair_tool_tag": "",
    # Crude bootstrap tool: short-lived so wear is felt early (D.5). Overrides
    # DurableObject's autocreate-100. Metal NEEDLE stays pristine (no override).
    "condition": 30,
    "enc": 0,   # Q6: too light to score (Legend core p. 112: a craft-tools set is ENC 1)
}

# --- Clothing: starter garments (warmth + clothing_type) ---
# Spawn targets for testing the clothing/thermal chain. In the finished economy
# these are NOT spawned freely: their SOURCE is the Task C.1 tailoring recipes
# (player-crafted from gathered fibre/hide), and a durability SINK (same pattern
# as waterskin wear) should follow. clothing_type + warmth are plain top-level
# keys -> stored as db.clothing_type / db.warmth, which is exactly what the
# clothing contrib's `wear` and world.thermal.worn_warmth read.

FUR_CLOAK = {
    "prototype_key": "fur_cloak",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "fur cloak",
    "aliases": ["cloak", "fur"],
    "desc": "A heavy cloak of stitched animal furs, thick enough to turn aside a winter wind.",
    "clothing_type": "fullbody",
    # Names NM-T15 (OQ-NM9 (3), (6)): the word the short description shows.
    "look_word": "cloaked",
    "warmth": 3,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}

WOOL_TUNIC = {
    "prototype_key": "wool_tunic",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "wool tunic",
    "aliases": ["tunic", "wool"],
    "desc": "A coarse woollen tunic, warm and hard-wearing if a little scratchy.",
    "clothing_type": "top",
    "warmth": 2,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}

LINEN_SHIRT = {
    "prototype_key": "linen_shirt",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "linen shirt",
    "aliases": ["shirt", "linen"],
    "desc": "A plain linen shirt, light against the skin and meant to be worn beneath heavier layers.",
    "clothing_type": "undershirt",
    "warmth": 1,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}

LEATHER_BOOTS = {
    "prototype_key": "leather_boots",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "leather boots",
    "aliases": ["boots"],
    "desc": "Sturdy boots of oiled leather, laced high against mud and cold.",
    "clothing_type": "shoes",
    "warmth": 1,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}

STRAW_HAT = {
    "prototype_key": "straw_hat",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "straw hat",
    "aliases": ["hat", "straw"],
    "desc": "A broad-brimmed hat woven from straw, good for keeping sun and rain off the face.",
    "clothing_type": "hat",
    # warmth 0 on purpose: this is a sun/rain piece, and what it does is
    # rain_protection (Wet WTD4). No recipe yet: straw has no source.
    "warmth": 0,
    "rain_protection": 1,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}

# --- Cloth goods (AC4.1) ---

BREECHES = {
    "prototype_key": "breeches",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "breeches",
    "aliases": ["pants", "trousers"],
    "desc": "A plain pair of cloth breeches, cut for movement and stitched hard at the seams.",
    # SOURCE: BreechesRecipe (cloth x2). SINK: worn for warmth (survival).
    "clothing_type": "bottom",
    "warmth": 1,
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

ROBE = {
    "prototype_key": "robe",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "robe",
    "aliases": ["dress", "gown"],
    "desc": (
        "A full-length cloth robe with a generous cut, deep sleeves and a "
        "closely stitched hem."
    ),
    # SOURCE: RobeRecipe (cloth x3). SINK: worn for warmth (survival).
    "clothing_type": "fullbody",
    # Names NM-T15 (OQ-NM9 (3), (6)): the word the short description shows.
    "look_word": "robed",
    "warmth": 1,
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

HOOD = {
    "prototype_key": "hood",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "hood",
    "aliases": ["cowl"],
    "desc": (
        "A deep cloth hood with a short shoulder cape and close-stitched seams. "
        "It sheds the worst of the rain and the snow."
    ),
    # SOURCE: HoodRecipe (cloth x1). SINK: worn for warmth and against the rain
    # (survival; Wet WTD4).
    "clothing_type": "hat",
    # Names NM-T15 (OQ-NM9 (3)): *hooded* in the feature's place; the person
    # is still recognised (a disguise is UP9, later).
    "conceals": ("feature",),
    "warmth": 1,
    "rain_protection": 1,   # half of what falls (world/wet.py)
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

REVERSIBLE_CLOTHES = {
    "prototype_key": "reversible_clothes",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "reversible clothes",
    "aliases": ["reversible garment", "clothes"],
    "desc": (
        "A carefully finished cloth garment with two contrasting faces and "
        "clean seams on both sides."
    ),
    # SOURCE: ReversibleClothesRecipe (cloth x4). SINK: worn for warmth (survival).
    "clothing_type": "top",
    "warmth": 1,
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

LINEN_CUIRASS = {
    "prototype_key": "linen_cuirass",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "linen cuirass",
    "aliases": ["cuirass", "linen armour"],
    "desc": (
        "Layer upon layer of linen is stitched into a close-fitting chest piece, "
        "firm to the touch without any metal fittings."
    ),
    # SOURCE: LinenCuirassRecipe (cloth x4). SINK: worn for warmth (survival)
    # and as armour; its row is world/gear.py ARMOUR (GR16).
    # Gear GR8: linen is padding, the innermost armour layer.
    "clothing_type": "armour_padding",
    # Names NM-T15 (OQ-NM9 (3), (6)): the word the short description shows.
    # Gear OQ-GR5: an armour piece has a word if and only if it covers the chest.
    "look_word": "armoured",
    "warmth": 1,
    "enc": 1,   # AoL p. 50 / Legend core p. 96: Linen, ENC 1 per chest location
}

SACK = {
    "prototype_key": "sack",
    "typeclass": "typeclasses.containers.Container",
    "key": "large sack",
    "aliases": ["sack", "bag"],
    "desc": (
        "A broad-mouthed sack of heavy plain cloth, its seams doubled and its "
        "mouth gathered with a stitched hem."
    ),
    # SOURCE: SackRecipe (cloth x2, canvas as cloth #11). SINK: none in the alpha (containers, AD8).
    "enc": 1,   # AoL p. 29: Sack, large, ENC 1
    "capacity": 10,   # AoL p. 29: holds 10 ENC (WD5, W4.1)
}

# --- Leather and bone goods (AC4.2) ---

BACKPACK = {
    "prototype_key": "backpack",
    "typeclass": "typeclasses.containers.Container",
    "key": "backpack",
    "aliases": ["pack"],
    "desc": (
        "A squared leather pack with broad shoulder straps and a flap secured "
        "by a stitched thong."
    ),
    # SOURCE: BackpackRecipe (leather x2). SINK: none in the alpha (containers, AD8).
    "enc": 1,   # AoL p. 28: Backpack, ENC 1
    "capacity": 20,   # AoL p. 28: holds 20 ENC (WD5, W4.1)
}

SCROLLCASE = {
    "prototype_key": "scrollcase",
    "typeclass": "typeclasses.objects.Object",
    "key": "scrollcase",
    "aliases": ["scroll case"],
    "desc": (
        "A hollow bone tube fitted with a snug cap, its polished sides guarding "
        "rolled parchment from creases."
    ),
    # SOURCE: ScrollcaseRecipe (bone). SINK: none in the alpha (scroll storage, AD8).
    "enc": 0,   # AoL p. 29: Scrollcase, ENC "—" -- too light to score
}

SADDLEBAG = {
    "prototype_key": "saddlebag",
    "typeclass": "typeclasses.containers.Container",
    "key": "saddlebag",
    "aliases": ["saddle bag"],
    "desc": (
        "A deep leather bag with a reinforced spine and long straps, made to "
        "hang balanced across a mount's flank."
    ),
    # SOURCE: SaddlebagRecipe (leather x3). SINK: none in the alpha (containers, AD8).
    "enc": 2,   # AoL p. 30: Saddlebag, ENC 2
    "capacity": 15,   # AoL p. 30: each holds 15 ENC (WD5, W4.1)
}

SHOES = {
    "prototype_key": "shoes",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "shoes",
    "aliases": ["leather shoes"],
    "desc": (
        "A pair of low leather shoes with stitched soles and soft uppers that "
        "close with narrow thongs."
    ),
    # SOURCE: ShoesRecipe (leather). SINK: worn for warmth (survival).
    "clothing_type": "shoes",
    "warmth": 1,
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

BANDOLIER = {
    "prototype_key": "bandolier",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "bandolier",
    "aliases": ["bandoleer"],
    "desc": (
        "A broad leather belt stitched with small loops, cut to cross from one "
        "shoulder to the opposite hip."
    ),
    # SOURCE: BandolierRecipe (leather). SINK: none in the alpha (item storage, AD8).
    "clothing_type": "accessory",
    "warmth": 0,
    "enc": 0,   # AoL p. 37 / Legend core pp. 98-100: no ENC for clothing
}

BONE_ARMOUR = {
    "prototype_key": "bone_armour",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "bone armour",
    "aliases": ["bone armor"],
    "desc": (
        "Plates of pale bone are lashed across a shaped leather backing, "
        "overlapping to shelter the chest without hiding their rough joints."
    ),
    # SOURCE: BoneArmourRecipe (bone x3 + leather). SINK: worn for warmth
    # (survival) and as armour; its row is world/gear.py ARMOUR (GR16).
    # Gear GR8: bone is rigid, the outermost armour layer.
    "clothing_type": "armour_rigid",
    # Names NM-T15 (OQ-NM9 (3), (6)): the word the short description shows.
    # Gear OQ-GR5: an armour piece has a word if and only if it covers the chest.
    "look_word": "bone-clad",
    "warmth": 1,
    "enc": 2,   # AoL p. 50: Bone, ENC 2 per location; the chest
}

# --- Gear (GR-T12): the target shield and four pieces of armour ---
# GR9-GR12, GR24. Each item's row -- its weapon figures or its Armour Points,
# locations and layer -- is world/gear.py's, found by the prototype tag
# (GR16); a prototype key renamed here orphans every item made with it.

TARGET_SHIELD = {
    "prototype_key": "target_shield",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "target shield",
    # GR10: *target* alone means something else in a MUD.
    "aliases": ["shield"],
    "desc": (
        "Boards of split wood are lashed into a round and faced with stiff "
        "leather. A ground bone spike stands from the boss."
    ),
    # SOURCE: TargetShieldRecipe (wood x2 + leather + bone). SINK: repair
    # (wood and leather; a knife) once a fight wears it -- nothing wears a
    # weapon before ML (GR19). GR10: a weapon of type `shield`, held with
    # `wield`, in no armour layer.
    "enc": 2,   # Legend core p. 107: Target, ENC 2
    "repair_materials": ("wood", "leather"),   # GR24
    "repair_tool_tag": "knife",
}

SOFT_LEATHER_TREWS = {
    "prototype_key": "soft_leather_trews",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "soft leather trews",
    "aliases": ["trews"],
    "desc": (
        "Soft leather trousers cut close to the leg, the seams doubled at "
        "knee and seat."
    ),
    # SOURCE: SoftLeatherTrewsRecipe (leather x3). SINK: worn for warmth
    # (survival) and as armour; repair (leather and twine; a needle).
    # Gear GR8: soft leather is padding, the innermost armour layer. No
    # look_word: it does not cover the chest (OQ-GR5).
    "clothing_type": "armour_padding",
    "warmth": 1,
    "enc": 3,   # Legend core p. 96: Soft leather, ENC 1 per location; abdomen, both legs
    "repair_materials": ("leather", "twine"),   # GR24
    "repair_tool_tag": "needle",
}

BONE_HELM = {
    "prototype_key": "bone_helm",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "bone helm",
    "aliases": ["helm"],
    "desc": (
        "Curved plates of bone are lashed over a leather cap, their edges "
        "ground smooth where they meet the brow."
    ),
    # SOURCE: BoneHelmRecipe (bone x2 + leather). SINK: worn for warmth
    # (survival) and as armour; repair (bone; no tool).
    # Gear GR8: bone is rigid, the outermost armour layer. No look_word: it
    # does not cover the chest (OQ-GR5).
    "clothing_type": "armour_rigid",
    "warmth": 1,
    "enc": 2,   # AoL p. 50: Bone, ENC 2 per location; the head
    "repair_materials": ("bone",),      # GR24
    "repair_tool_tag": "",              # bare-handed -- unset would mean a needle
}

HARD_LEATHER_VAMBRACES = {
    "prototype_key": "hard_leather_vambraces",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "hard leather vambraces",
    "aliases": ["vambraces"],
    "desc": (
        "Two sleeves of hardened leather, shaped to the arm and laced along "
        "the inner seam. The laces are new; the leather is not."
    ),
    # SOURCE: HardLeatherVambracesRecipe (leather x4). SINK: worn for warmth
    # (survival) and as armour; repair (leather and twine; a needle).
    # Gear GR8, GR11: hard leather is flexible, the middle armour layer --
    # made of `leather`, its hardness the work. No look_word: it does not
    # cover the chest (OQ-GR5).
    "clothing_type": "armour_flexible",
    "warmth": 1,
    "enc": 4,   # Legend core p. 96: Hard leather, ENC 2 per location; both arms
    "repair_materials": ("leather", "twine"),   # GR24
    "repair_tool_tag": "needle",
}

HARD_LEATHER_HAUBERK = {
    "prototype_key": "hard_leather_hauberk",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "hard leather hauberk",
    "aliases": ["hauberk"],
    "desc": (
        "Leather worked hard and stiff hangs in stitched panels from shoulder "
        "to hip. It creaks at the seams and keeps its shape off the body."
    ),
    # SOURCE: HardLeatherHauberkRecipe (leather x4). SINK: worn for warmth
    # (survival) and as armour; repair (leather and twine; a needle).
    # Gear GR8, GR11: hard leather is flexible, the middle armour layer.
    "clothing_type": "armour_flexible",
    # Names NM-T15 (OQ-NM9 (3), (6)): the word the short description shows.
    # Gear OQ-GR5: an armour piece has a word if and only if it covers the chest.
    "look_word": "leather-clad",
    "warmth": 1,
    "enc": 4,   # Legend core p. 96: Hard leather, ENC 2 per location; chest, abdomen
    "repair_materials": ("leather", "twine"),   # GR24
    "repair_tool_tag": "needle",
}

HEALERS_KIT = {
    "prototype_key": "healers_kit",
    "typeclass": "typeclasses.healers_kit.HealersKit",
    "key": "healer's kit",
    # "healers kit": the name as it is often typed, without the apostrophe.
    "aliases": ["kit", "healers kit"],
    "desc": (
        "A stitched leather satchel, its pockets stocked with rolled "
        "bandages, a coil of twine and a set of small bone tools."
    ),
    # SOURCE: HealersKitRecipe (leather, bandage x2, twine, bone; Healing
    # HL-T6). SINK: worn by `operate` (HL-T12), never mended (OQ-HL8).
    "enc": 1,   # Legend core p. 114: Healer's kit, ENC 1
}

SLING = {
    "prototype_key": "sling",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "sling",
    "aliases": ["leather sling"],
    "desc": (
        "A supple leather pouch tapering into two long cords, one looped for a "
        "finger and the other left free to release."
    ),
    # SOURCE: SlingRecipe (leather). SINK: repair (leather; a knife) once a
    # fight wears it -- nothing wears a weapon before ML (GR19).
    "enc": 0,   # Legend core p. 109: Sling, ENC "—" -- too light to score
    "repair_materials": ("leather",),   # GR24
    "repair_tool_tag": "knife",
}

# --- Wood and stone goods (AC4.3) ---

QUARTERSTAFF = {
    "prototype_key": "quarterstaff",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "quarterstaff",
    "aliases": ["long staff"],
    "desc": (
        "A tall wooden staff, shaped and smoothed along its full length, with "
        "a balanced grip at its middle."
    ),
    # SOURCE: QuarterstaffRecipe (wood x2). SINK: repair (wood; a knife) once a
    # fight wears it -- nothing wears a weapon before ML (GR19).
    "enc": 2,   # Legend core p. 107: Quarter staff, ENC 2
    "repair_materials": ("wood",),      # GR24
    "repair_tool_tag": "knife",
}

SPEAR = {
    "prototype_key": "spear",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "spear",
    "aliases": ["short spear"],
    "desc": (
        "A bone point seated on a long wooden shaft and bound fast with twine. "
        "Simple, light and balanced for a firm grip."
    ),
    # SOURCE: SpearRecipe (wood x2 + bone + twine). SINK: repair (wood and
    # twine; a knife) once a fight wears it -- nothing wears a weapon before
    # ML (GR19).
    "enc": 2,   # Legend core p. 107: Short spear, ENC 2
    "repair_materials": ("wood", "twine"),   # GR24
    "repair_tool_tag": "knife",
}

BOW = {
    "prototype_key": "bow",
    "typeclass": "typeclasses.weapons.Weapon",
    "key": "bow",
    "aliases": ["short bow"],
    "desc": (
        "A supple wooden stave bent into a short bow and strung with taut "
        "plant-fibre twine."
    ),
    # SOURCE: BowRecipe (wood + twine). SINK: repair (twine) once a fight
    # wears it -- nothing wears a weapon before ML (GR19).
    "enc": 1,   # Legend core p. 109: Short bow, ENC 1
    "repair_materials": ("twine",),     # GR24: restrung by hand
    "repair_tool_tag": "",              # no tool -- unset would mean a needle
}

MILLING_STONES = {
    "prototype_key": "milling_stones",
    "typeclass": "typeclasses.objects.Object",
    "key": "milling stones",
    "aliases": ["quern"],
    "desc": (
        "A matched pair of heavy stones, one dished and one rounded, their "
        "grinding faces pecked rough by hand."
    ),
    # Plain inert Object, not the registry's separate grindstone tool entry.
    # SOURCE: MillingStonesRecipe (stone x2). SINK: none in the alpha
    # (milling, unscheduled).
    "enc": 2,   # AoL p. 29: Milling Stones, ENC 2
}

TENT = {
    "prototype_key": "tent",
    "typeclass": "typeclasses.shelter.Tent",
    "key": "tent",
    "aliases": ["four-person tent"],
    "desc": (
        "Four panels of heavy cloth, with wooden poles and doubled twine guys to "
        "hold them taut."
    ),
    # SOURCE: TentRecipe (cloth x4 + wood x2 + twine x2). SINK: the weather's
    # wear while it is pitched (Shelter RO-T6), and the cloth and twine that
    # mend it; at nothing it is worn through and not gone.
    "enc": 2,   # AoL p. 29: Tent, 4 person, ENC 2
}

BEDROLL = {
    "prototype_key": "bedroll",
    "typeclass": "typeclasses.bedroll.Bedroll",
    "key": "bedroll",
    "aliases": ["roll", "bed roll"],
    "desc": (
        "Two lengths of plain cloth stitched into a pad and stuffed with plant "
        "fibre, rolled tight and tied with twine."
    ),
    # SOURCE: BedrollRecipe (cloth x2 + fiber x2 + twine; Sleep and Bedroll
    # NI-T8). SINK: the hours slept on it, and the cloth and twine that mend
    # it; at nothing it is worn through and not gone.
    "enc": 1,   # AoL p. 29: Bedroll, ENC 1
}

DRYING_RACK = {
    "prototype_key": "drying_rack",
    "typeclass": "typeclasses.drying_rack.DryingRack",
    "key": "drying rack",
    "aliases": ["rack"],
    "desc": (
        "A rough frame of sticks lashed at the corners with twine, with bars "
        "across it to hang meat and fish from. It wants open sky and a dry "
        "wind."
    ),
    # SOURCE: DryingRackRecipe (stick x4 + twine x2). SINK: none in this slice
    # (a rack does not wear; Cooking §13 would have it).
    "enc": 2,   # as the tent: no row of its own in the books
}

# --- Hunting: harvestable creature parts (H4.2) ---
# SOURCE: the harvest command (H4.3) spawns these from a corpse, gated by skill
# and decay. The three raw meats are born as old as the body they are cut
# from (`Corpse.age_hours`; Food Decomposition FOD3, FO-T4); hide and bone
# are no food and carry no clock. They are NOT spawned freely in the finished economy -- same as the
# clothing prototypes above. SINKS: rabbit_meat -> eaten (CmdEat),
# dried on the rack (FO-T9), or roasted over a fire (FO-T11); raw_hide -> consumed by the H5 tanning recipe into
# leather. Both prototype_keys are
# referenced by world/harvest_templates.py's rabbit template.

RABBIT_MEAT = {
    "prototype_key": "rabbit_meat",
    "typeclass": "typeclasses.consumables.Food",
    "key": "raw rabbit meat",
    "aliases": ["meat", "rabbit meat"],
    "desc": (
        "A portion of raw, dark rabbit meat. Edible as it is, though gamey "
        "and tough -- it would sit far better cooked."
    ),
    # Modest restore on purpose: this is raw small-game, and the larger hunger
    # payoff is the roast's (ROAST_RABBIT, FO-T11). Plain top-level keys map
    # to db.restore_amount / db.consume_message, exactly what CmdEat reads.
    "restore_amount": 15,
    "consume_message": "You eat {key}. Gamey and tough raw, but it takes the edge off your hunger.",
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": MEAT_STAGE_LINES,
    "tags": [("raw_rabbit", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# SOURCE: the harvest command, from the wolf's template (Dangerous Rooms
# DRD9). SINK: eaten (CmdEat), as rabbit_meat is,
# dried on the rack (FO-T9), or roasted over a fire (FO-T11).
WOLF_MEAT = {
    "prototype_key": "wolf_meat",
    "typeclass": "typeclasses.consumables.Food",
    "key": "raw wolf meat",
    "aliases": ["meat", "wolf meat"],
    "desc": (
        "A heavy portion of raw wolf meat, dark and lean, with a rank smell. "
        "Edible as it is, though stringy -- it would want long cooking."
    ),
    # The rabbit's restore (DRD9): a raw portion is a raw portion, and the
    # larger payoff is the roast's (FO-T11).
    "restore_amount": 15,
    "consume_message": "You eat {key}. Rank and stringy raw, but it takes the edge off your hunger.",
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": MEAT_STAGE_LINES,
    "tags": [("raw_wolf", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# SOURCE: the harvest command, from the roe deer's template (Roe Deer
# Decomposition RDD2). SINK: eaten (CmdEat), as rabbit_meat is,
# dried on the rack (FO-T9), or roasted over a fire (FO-T11).
DEER_MEAT = {
    "prototype_key": "deer_meat",
    "typeclass": "typeclasses.consumables.Food",
    "key": "raw venison",
    # *meat* matches every meat carried, as the rabbit's and the wolf's do;
    # *venison* names this one alone (RDD2).
    "aliases": ["meat", "venison", "deer meat"],
    "desc": (
        "A portion of raw venison, dark red and fine in the grain. It smells "
        "faintly of iron. Edible as it is, though chewy -- it would sit far "
        "better cooked."
    ),
    # The rabbit's and the wolf's restore (RDD2): a raw portion is a raw
    # portion, and the larger payoff is the roast's (FO-T11).
    "restore_amount": 15,
    "consume_message": "You eat {key}. Lean and chewy raw, but it takes the edge off your hunger.",
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": MEAT_STAGE_LINES,
    "tags": [("raw_venison", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# Where one fishes (Fishing Decomposition FID6, FI-T10; Fishing Design FD2).
# No `yield_prototype`: `forage` passes it by, and the species is drawn at the
# catch (`world/fishing.py`). The key and the aliases hold no word that begins
# with *fish*, or `eat fish` with a dried one in the pack would find the
# ground as well, and none of `world.water.SEA_WORDS`. The generated maps lay
# it on the shore (`world/room_resources.py`, FI-T13).
FISHING_GROUND = {
    "prototype_key": "fishing_ground",
    "typeclass": "typeclasses.resources.FishingGround",
    "key": "feeding ground",
    "aliases": ["ground"],
    "desc": (
        "The bottom falls away steeply here, close enough to reach with a "
        "line. The swell washes small life off the edge, and fish come in to "
        "feed on it."
    ),
    "resource_type": "fish",
    "max_yield": 6,
    "regen_interval": 7200,          # game-seconds per fish; empty to full in 3 real hours
    "available": 6,
}

# The first tackle (Fishing Decomposition FID8, FI-T11). The alias `line` is
# there for the linen: a search matches the start of any word, so without it
# `line` would find a linen shirt as well. No word here begins with *fish*, for
# the ground's reason above, and none is *hook*, which waits for a hook of its
# own (slice 2).
HAND_LINE = {
    "prototype_key": "hand_line",
    "typeclass": "typeclasses.tools.Tool",
    "key": "hand line",
    "aliases": ["line"],
    "desc": (
        "A length of twine wound on itself, ending in a hook ground from a "
        "splinter of bone. It should hold a fish of a fair size; a large one "
        "could part it."
    ),
    # SOURCE: HandLineRecipe (bone + twine), whose quality sets `condition`.
    # SINK: wear, `fishing.LINE_WEAR` a hooked fish, and the whole line for a
    # fish above `holds_siz` reeled in on a run, or a fumble. The wait takes
    # nothing from it.
    # No crafting_tool tag: that is for the bench and `forage`. Having
    # `holds_siz` is what makes a thing tackle.
    "holds_siz": 4,                  # `fishing.MIDDLING_TO`, as the desc says
    "repair_materials": ("twine",),
    "repair_tool_tag": "",           # bare-handed -- unset would mean a needle
    "enc": 0,   # Q6: as the twine and the bone it is made of (both ENC 0)
}

# The bait (Fishing Decomposition FID8, FI-T12). One worm is one object, as a
# sling bullet is, and the plural alias is what counts them: without it `drop
# 3 worms` drops one. The prototype's key is the bait's in
# `world/fish_data.py`.
WORMS = {
    "prototype_key": "worms",
    "typeclass": "typeclasses.objects.Object",
    "key": "worm",
    "aliases": ["worms"],
    "desc": "An earthworm, pink and slick, curling in on itself.",
    # SOURCE: the rotting_log node. SINK: every cast uses one
    # (`fishing.cast`).
    # The category `bait` is what makes a thing bait, and the tag's key is what
    # `fishing.bite_modifier` takes. No crafting_material tag: no recipe takes
    # a worm. Not `Food`, and no clock.
    "tags": [("worms", "bait")],
    "enc": 0,   # Q6: too light to score
}

# Worked with bare hands. No alias `log`: that is WOOD's, and with it `look
# log` beside a carried length of wood would answer with a list. Nor `worms`,
# which would do the same to `get 3 worms`. `forage log` finds it as it is. The
# generated maps lay it in the forest (`world/room_resources.py`, FI-T13).
ROTTING_LOG = {
    "prototype_key": "rotting_log",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "rotting log",
    "desc": (
        "A fallen trunk, long dead and gone soft. The bark comes away in "
        "plates, and the wood beneath is dark and crumbling and smells of "
        "earth."
    ),
    "resource_type": "worms",
    "stock_lines": (
        "The bark has been turned over already. No worms show for now.",
        "A worm or two draws back into the wood.",
        "Here and there a worm shifts under the bark.",
        "Under the loose bark the wood is thick with worms.",
    ),
    "max_yield": 12,
    "regen_interval": 1800,          # game-seconds per worm; empty to full in 1.5 real hours
    "available": 12,
    "yield_count": 4,                # worms a forage; one is used a cast
    "yield_prototype": "worms",      # must equal WORMS' prototype_key
}

# SOURCE: `world.fishing.land` (Fishing Decomposition FI-T8), which writes the
# length, the weight, the SIZ, the harm and `restore_amount` at the catch, so
# no fill stands here. `reel` is the command that calls it. SINK: eaten (CmdEat),
# dried on the rack, or roasted over a fire (FI-T9). Each prototype's key is
# its species' in `world/fish_data.py`. A look adds the size, the harm and the
# stage, a line each (`Fish`), so no description speaks of them.
FISH_CONSUME_MESSAGE = (
    "You eat {key} raw. It is cold and slippery, but it takes the edge off your hunger."
)

MACKEREL = {
    "prototype_key": "mackerel",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "mackerel",
    "aliases": ["fish"],
    "desc": (
        "A mackerel, its blue-green back barred with black and its belly "
        "white. The skin is smooth, with scales too fine to feel."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

GARFISH = {
    "prototype_key": "garfish",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "garfish",
    "aliases": ["fish"],
    "desc": (
        "A long, thin fish with a beak like a bird's, set with small teeth. "
        "The bones inside are green, which puts some people off."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

FLOUNDER = {
    "prototype_key": "flounder",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "flounder",
    "aliases": ["fish"],
    "desc": (
        "A flatfish, brown and rough on the upper side and blank white "
        "beneath. Both eyes sit on the same side of its crooked face."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

POLLACK = {
    "prototype_key": "pollack",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "pollack",
    "aliases": ["fish"],
    "desc": (
        "A pollack, dark along the back and dull brass down the sides. The "
        "lower jaw juts out past the upper."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

SEA_BASS = {
    "prototype_key": "sea_bass",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "sea bass",
    "aliases": ["fish"],
    "desc": (
        "A sea bass, with hard silver scales and a row of spines along its "
        "back. The spines go straight into a careless hand."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

GREY_MULLET = {
    "prototype_key": "grey_mullet",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "grey mullet",
    "aliases": ["fish"],
    "desc": (
        "A grey mullet, thick in the body, with dark lines along its scales "
        "from head to tail. The mouth is small and blunt, and it smells "
        "faintly of mud."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

COD = {
    "prototype_key": "cod",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "cod",
    "aliases": ["fish"],
    "desc": (
        "A cod, with a mottled back and a single soft barbel under its chin. "
        "The head is heavy, and most of it is mouth."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

CONGER = {
    "prototype_key": "conger",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "conger",
    "aliases": ["fish", "eel"],
    "desc": (
        "A grey eel as thick as an arm, without a scale on it. The skin is "
        "slick with slime, and the jaws are set hard."
    ),
    "consume_message": FISH_CONSUME_MESSAGE,
    "shelf_life": RAW_MEAT_SHELF_LIFE,
    "stage_lines": FISH_STAGE_LINES,
    "tags": [("raw_fish", "crafting_material")],
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# What each raw meat and fish becomes on the drying rack: (raw, dried),
# prototype keys (Food Decomposition FOD5; Fishing FID11). The rack hangs what
# has a row here and nothing else. A tuple of pairs and not a dict: Evennia
# reads every dict at this module's level as a prototype.
DRIED_FORMS = (
    ("rabbit_meat", "dried_rabbit"),
    ("wolf_meat", "dried_wolf"),
    ("deer_meat", "dried_venison"),
    ("mackerel", "dried_fish"),
    ("garfish", "dried_fish"),
    ("flounder", "dried_fish"),
    ("pollack", "dried_fish"),
    ("sea_bass", "dried_fish"),
    ("grey_mullet", "dried_fish"),
    ("cod", "dried_fish"),
    ("conger", "dried_fish"),
)

# SOURCE: the drying rack (typeclasses/drying_rack.py, FO-T9), from the raw
# meat of the same animal. SINK: eaten (CmdEat). Each keeps a game month fresh,
# in the open or in a pack, and restores more than raw and less than roast (§3).
# *dried meat* names all three. *meat* and *venison* stay the raw meat's own
# aliases, so `eat venison` with both in the pack eats the raw and saves the
# dried (FO-T9 STOPP 0, val 6).
DRIED_RABBIT = {
    "prototype_key": "dried_rabbit",
    "typeclass": "typeclasses.consumables.Food",
    "key": "dried rabbit meat",
    "aliases": ["dried meat", "dried rabbit"],
    "desc": (
        "Thin strips of rabbit meat, dried stiff and nearly black. They "
        "weigh next to nothing."
    ),
    "restore_amount": 20,
    "consume_message": "You eat {key}. It takes long chewing, and tastes of wind and iron.",
    "shelf_life": DRIED_MEAT_SHELF_LIFE,
    "stage_lines": DRIED_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

DRIED_WOLF = {
    "prototype_key": "dried_wolf",
    "typeclass": "typeclasses.consumables.Food",
    "key": "dried wolf meat",
    "aliases": ["dried meat", "dried wolf"],
    "desc": (
        "Strips of wolf meat dried as hard as old leather. Little is left of "
        "the rank smell."
    ),
    "restore_amount": 20,
    "consume_message": "You eat {key}. It is tough as leather, but it stays down.",
    "shelf_life": DRIED_MEAT_SHELF_LIFE,
    "stage_lines": DRIED_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

DRIED_VENISON = {
    "prototype_key": "dried_venison",
    "typeclass": "typeclasses.consumables.Food",
    "key": "dried venison",
    "aliases": ["dried meat"],
    "desc": (
        "Dark strips of venison, dried along the grain until they snap "
        "rather than bend."
    ),
    "restore_amount": 20,
    "consume_message": "You eat {key}. It is lean and hard, and the taste grows as you chew.",
    "shelf_life": DRIED_MEAT_SHELF_LIFE,
    "stage_lines": DRIED_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# One for all eight species (Fishing Decomposition FID11, FI-T9). It keeps the
# raw one's size, which a look tells and the fill follows
# (`world.fishing.hand_down`); the fill here is a middling one's, for a fish
# that was never landed. No alias: *fish* stays the raw one's, so `eat fish`
# with both in the pack saves the dried, and finds it when it is alone.
DRIED_FISH = {
    "prototype_key": "dried_fish",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "dried fish",
    "desc": (
        "A fish split along the belly and dried stiff as bark. The skin has "
        "gone dull, and the flesh has drawn in tight around the bones."
    ),
    "restore_amount": 25,
    "consume_message": "You eat {key}. It comes away in tough flakes, salt as the wind off the sea.",
    "shelf_life": DRIED_MEAT_SHELF_LIFE,
    "stage_lines": DRIED_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# SOURCE: the three roast recipes (world/recipes.py, FO-T11), from the raw meat
# of the same animal over a lit fire. SINK: eaten (CmdEat). Each restores twice
# what the raw portion does and keeps three times as long, and is born as far
# gone as its meat was (world/cooking.py). *roast* names all three; *meat* and
# *venison* stay the raw meat's own, as for the dried.
ROAST_RABBIT = {
    "prototype_key": "roast_rabbit",
    "typeclass": "typeclasses.consumables.Food",
    "key": "roast rabbit",
    "aliases": ["roast"],
    "desc": (
        "A portion of rabbit roasted over an open fire, dark at the edges. "
        "The meat pulls away in strands."
    ),
    "restore_amount": 30,
    "consume_message": "You eat {key}. It is tender under the crust, and leaves your fingers greasy.",
    "shelf_life": ROAST_SHELF_LIFE,
    "stage_lines": ROAST_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

ROAST_WOLF = {
    "prototype_key": "roast_wolf",
    "typeclass": "typeclasses.consumables.Food",
    "key": "roast wolf",
    "aliases": ["roast"],
    "desc": (
        "A heavy cut of wolf meat, roasted nearly black. Most of the rank "
        "smell went up with the smoke."
    ),
    "restore_amount": 30,
    "consume_message": "You eat {key}. It takes some chewing, but the fire has tamed it.",
    "shelf_life": ROAST_SHELF_LIFE,
    "stage_lines": ROAST_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

ROAST_VENISON = {
    "prototype_key": "roast_venison",
    "typeclass": "typeclasses.consumables.Food",
    "key": "roast venison",
    "aliases": ["roast"],
    "desc": (
        "A thick cut of venison, browned by the fire and still dark red "
        "along the middle."
    ),
    "restore_amount": 30,
    "consume_message": "You eat {key}. It is lean and rich, and gone too soon.",
    "shelf_life": ROAST_SHELF_LIFE,
    "stage_lines": ROAST_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

# One for all eight species, as the dried is, with the raw one's size and the
# fill that goes with it (Fishing Decomposition FID11, FI-T9).
ROAST_FISH = {
    "prototype_key": "roast_fish",
    "typeclass": "typeclasses.consumables.Fish",
    "key": "roast fish",
    "aliases": ["roast"],
    "desc": (
        "A fish roasted whole over an open fire. The skin is blistered and "
        "black in places, and the flesh beneath it is white and loose."
    ),
    "restore_amount": 40,
    "consume_message": "You eat {key}. The flesh falls off the bones, and you pick them clean.",
    "shelf_life": ROAST_SHELF_LIFE,
    "stage_lines": ROAST_STAGE_LINES,
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}

RAW_HIDE = {
    "prototype_key": "raw_hide",
    "typeclass": "typeclasses.objects.Object",
    "key": "raw hide",
    # NOTE: deliberately no "skin" alias -- that collides with the waterskin's
    # "skin" alias and would make `... skin` ambiguous for anyone carrying both.
    "aliases": ["hide", "pelt"],
    "desc": (
        "A raw animal hide, fur still on and the underside damp. Untreated it "
        "will spoil; tanned, it becomes leather fit for working."
    ),
    # crafting_material tag-key "raw_hide" is what the H5 tanning recipe lists in
    # consumable_tags. Same convention as PLANT_FIBER's "fiber" and CLOTH's "cloth".
    "tags": [("raw_hide", "crafting_material")],
    "enc": 0,   # Q6: at least the leather it is tanned into (leather ENC 0)
}

BONE = {
    "prototype_key": "bone",
    "typeclass": "typeclasses.objects.Object",
    "key": "bone",
    "aliases": ["small bone"],
    "desc": (
        "A slender, clean-picked bone, hard and pale. Ground to a point and "
        "eyed, it could serve as a crude sewing needle."
    ),
    # crafting_material tag-key "bone" -> BoneNeedleRecipe consumable_tags.
    # Same convention as RAW_HIDE's "raw_hide" and PLANT_FIBER's "fiber".
    "tags": [("bone", "crafting_material")],
    "enc": 0,   # Q6: at least the needle it is carved into (needle ENC 0)
}

LEATHER = {
    "prototype_key": "leather",
    "typeclass": "typeclasses.objects.Object",
    "key": "piece of leather",
    "aliases": ["leather"],
    "desc": (
        "A supple piece of tanned leather, cured from a raw hide. Worked and "
        "stitched, it becomes boots, straps and other sturdy gear."
    ),
    # crafting_material tag-key "leather" is what the leather-boots recipe (H5.2)
    # lists in consumable_tags. Same convention as CLOTH's "cloth" and
    # RAW_HIDE's "raw_hide".
    "tags": [("leather", "crafting_material")],
    "enc": 0,   # Q6: at least the boots it is sewn into (boots ENC 0)
}


SCROLL = {
    "prototype_key": "scroll",
    # F.3: Scroll subclass adds a readable recipe-detail block on `look` (via
    # get_display_desc). inscribe still spawns "scroll" and stamps db.recipe; the
    # instance is now a Scroll, so looking at it shows what it teaches.
    "typeclass": "typeclasses.scroll.Scroll",
    "key": "recipe scroll",
    "aliases": ["scroll"],
    "desc": (
        "A blank scroll of woven cloth. Inscribed with a recipe, it can teach "
        "that craft to whoever studies it -- once."
    ),
    # No crafting_material tag: a scroll is a finished knowledge-carrier consumed
    # by `learn` (Component F.2), not an ingredient for any recipe. The recipe it
    # teaches is stamped onto the spawned instance by `inscribe`
    # (obj.db.recipe = <name>), NOT baked into the prototype.
    "enc": 0,   # Q6: lighter than its case (AoL p. 29 Scrollcase, ENC "—")
}

BOOK = {
    "prototype_key": "book",
    # G.1: Book(DurableObject, Object) -- carries a `condition` wear axis and a
    # list of recipes (db.recipes). `scribe` (G.2) spawns "book", stamps the
    # recipe list + a barter-searchable key, and sets the start condition from
    # the author's craft outcome; `learn ... from <book>` (G.3) wears it down.
    "typeclass": "typeclasses.books.Book",
    "key": "recipe book",
    "aliases": ["book"],
    "desc": (
        "A blank book of bound cloth pages. Scribed with recipes, it can teach "
        "those crafts to whoever studies it -- each reading wears it a little."
    ),
    # No crafting_material tag and no baked db.recipes/condition: a book is a
    # finished knowledge-carrier, not an ingredient. Its recipe list and start
    # condition are stamped/set onto the spawned instance by `scribe` (G.2),
    # NOT baked into the prototype -- the same split the SCROLL prototype uses.
    "enc": 1,   # Legend core p. 112 / AoL p. 28: Codex, ENC 1
}

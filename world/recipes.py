"""
world/recipes.py

Concrete crafting recipes, discovered by Evennia's crafting contrib via
CRAFT_RECIPE_MODULES. Recipes subclass MongooseCraftRecipe (world/crafting_base.py)
to inherit Legend skill resolution, quality and tool modifiers. A recipe's
craft_duration is how long the `craft` command waits before the craft resolves.

NOTE: MongooseCraftRecipe and RoastRecipe are imported, not defined here. callables_from_module()
only registers classes whose __module__ is this module, so an imported base is
not picked up as a phantom recipe.

Knowledge partition (Stage 3, Component A -- MongooseCraftRecipe.requires_knowledge):
  common / ungated (inherit requires_knowledge = False) -- survival, tool and
    weapon recipes nobody has to LEARN: twine, waterskin, stone knife, bone needle,
    stone axe, club, sling bullet, sling, quarterstaff, spear, bow, milling stones,
    target shield, bandage, bedroll, drying rack, hand line, and the four roasts.
    Not having to learn a recipe is not the same as being able to make it: the
    skill ladder below still floors some of them.
  learnable / knowledge-gated (requires_knowledge = True) -- refined goods that a
    character must LEARN before crafting: cloth, leather, linen shirt, leather boots,
    leather waterskin, leather bucket, breeches, robe, hood, reversible clothes,
    linen cuirass, sack, backpack, scrollcase, saddlebag, shoes, bandolier, bone
    armour, tent, soft leather trews, bone helm, hard leather vambraces, hard
    leather hauberk, healer's kit.
  Rationale: survival/tools stay ungated so no one can be locked out of staying
  alive or making a first tool; refinement/goods are where the learn-buy-sell-teach
  economy (Stage 3 B/C/D) has something to trade. The flag is declaration only --
  the enforcing gate lives in Component B.

Skill ladder (E.1, AC5.1 -- Skill Progression decomp section 7; Alpha Content
decomp Q4): every recipe declares its own min_skill on the rungs 0 / 20 / 40 /
60, ceiling 60 (journeyman). The rung follows craft_duration (20 s -> 0; 25 and
30 s -> 20; 40 s -> 40; 45 s -> 60) with three exceptions: the bootstrap tools
(stone knife, bone needle, stone axe) and the waterskin sit at 0 so no character
is locked out of survival, and leather sits at 20 because the sling and the
bandolier consume it. No product sits below a recipe that makes one of its
inputs. min_skill is read four ways: the craft floor (crafting_base, .value),
the trivial-work gate (world/knowledge.py routine_for, against .current),
disassemble's modifier (commands/crafting_commands.py) and the recipe displays.
tests/test_min_skill_ladder.py pins the ladder.
"""

from world.cooking import RoastRecipe
from world.crafting_base import MongooseCraftRecipe
from world.crafting_quality import (
    quality_band,
    band_alias,
    SUPERIOR,
    SERVICEABLE,
    POOR,
    SHODDY,
)


# --- Quality-band capability tables (Component E) --------------------------
# Recipes read a BAND (world/crafting_quality.quality_band), never a raw quality
# number. Each table says what a band MEANS for one item type; the band
# classification itself lives in crafting_quality (single source of truth).

_WATERSKIN_STATS_BY_BAND = {   # band -> (max_charges, start condition)
    # Start condition on DurableObject's axis; at WaterVessel.REFILL_WEAR (8)
    # a fill these are 12 / 10 / 6 / 3 refills, the lifespans the durability
    # counter had before Survival Loop SL4 (tests/test_water.py pins the
    # division).
    SUPERIOR: (6, 96),
    SERVICEABLE: (5, 80),
    POOR: (4, 48),
    SHODDY: (3, 24),
}

_LEATHER_WATERSKIN_STATS_BY_BAND = {   # the gourd's draughts x 1.6 (VSD5)
    # The gourd's start conditions: leather buys how much a skin holds, not
    # how many fills it lasts.
    SUPERIOR: (10, 96),
    SERVICEABLE: (8, 80),
    POOR: (6, 48),
    SHODDY: (5, 24),
}

_LEATHER_BUCKET_STATS_BY_BAND = {      # the gourd's draughts x 4 (VSD5)
    SUPERIOR: (24, 96),
    SERVICEABLE: (20, 80),
    POOR: (16, 48),
    SHODDY: (12, 24),
}


def _apply_vessel_quality(obj, stats_by_band):
    """
    Shared vessel _finalize_item body: quality -> draughts, start condition
    (its lifespan in refills at WaterVessel.REFILL_WEAR a fill, SL4) and the
    superior alias. A vessel is made empty, whatever its prototype says.

    A plain module-level function, NOT a CraftingRecipe subclass, so Evennia's
    _load_recipes() never registers it as a phantom recipe (same reason as
    _apply_quality_condition).

    Args:
        obj (WaterVessel): the crafted vessel, its quality stamped.
        stats_by_band (dict): band -> (max_charges, start condition).
    """
    band = quality_band(obj.db.quality)
    obj.db.max_charges, obj.condition = stats_by_band[band]
    obj.db.charges = 0
    alias = band_alias(band, obj.key)
    if alias:
        obj.aliases.add(alias)


# Band -> start condition on the 0-100 wear axis, for garments and for the
# pure weapons (GR21: the book's "fewer Hit Points", AoL p. 43, on one axis).
# The bench's tools and the axe are not in it: their start condition is the
# prototype's. The hand line is, though it is a Tool (Fishing FI-T11).
CONDITION_BY_BAND = {
    SUPERIOR: 100,
    SERVICEABLE: 90,
    POOR: 70,
    SHODDY: 50,
}


def _apply_quality_condition(obj):
    """Shared _finalize_item body: quality -> start condition + alias.

    A plain module-level function, NOT a CraftingRecipe subclass, so Evennia's
    _load_recipes() (which registers only issubclass(CraftingRecipeBase) classes
    *defined* in this module) never picks it up as a phantom recipe. Called from
    each garment recipe (every ClothingWithBuffs output), each pure weapon's
    (every Weapon output, GR21), the healer's kit's (Healing HL-T6: its
    condition is how many operations it lasts), the hand line's (Fishing
    FI-T11: how many fish), the tent's (Shelter RO-T6) and the bedroll's
    (Sleep and Bedroll NI-T8: how many nights), so they share one
    quality->condition mapping instead of duplicating branches. Named for both
    since GR-T2; it was _apply_garment_quality, and the table
    GARMENT_CONDITION_BY_BAND.

    Writing obj.db.condition overrides the DurableObject autocreate default
    (100); the write lands on the very Attribute apply_wear / is_broken /
    condition_line read back, so a shoddy garment or club is born already
    half-worn.
    """
    band = quality_band(obj.db.quality)
    obj.db.condition = CONDITION_BY_BAND[band]
    alias = band_alias(band, obj.key)
    if alias:
        obj.aliases.add(alias)


def _apply_tool_quality(obj):
    """Shared tool _finalize_item body: superior alias only (no condition table).

    A plain module-level function, NOT a CraftingRecipe subclass, so Evennia's
    _load_recipes() never registers it as a phantom recipe (same reason as
    _apply_quality_condition).

    Unlike garments, a tool's start condition is PROTOTYPE-driven (STONE_KNIFE 40,
    BONE_NEEDLE 30, STONE_AXE 40 -- the D.5 wear tuning), so this deliberately does NOT touch
    obj.db.condition. Quality is already stamped on the tool by do_craft; all this
    adds is the individuating "superior <key>" alias, so a player can target the
    good tool in a pile and it reads as superior at a glance. The +tool_bonus a
    superior tool grants when USED is read live from db.quality by
    MongooseCraftRecipe._tool_modifier -- never from this alias.
    """
    band = quality_band(obj.db.quality)
    alias = band_alias(band, obj.key)
    if alias:
        obj.aliases.add(alias)


class TwineRecipe(MongooseCraftRecipe):
    """Twist three plant fibres into a length of twine."""

    name = "twine"
    discipline = "weaving"
    consumable_tags = ["fiber", "fiber", "fiber"]   # three fibres, matched by tag-key
    output_prototypes = ["twine"]
    tool_tag = None                                 # handcraft; no tool benefit
    craft_duration = 20                             # quick craft (overrides base 30)
    min_skill = 0                                # E.1 rung 0 (AC5.1)


class WaterskinRecipe(MongooseCraftRecipe):
    """Fit a hollow gourd with a twine strap and stopper to make a waterskin."""

    name = "waterskin"
    discipline = "leatherwork"
    consumable_tags = ["gourd", "twine"]   # consumed
    output_prototypes = ["waterskin"]
    tool_tag = "knife"                     # OPTIONAL: knife shapes the gourd (baseline 0); improvised -20
    craft_duration = 45                    # more involved than twine
    min_skill = 0                          # E.1 rung 0: survival bootstrap, never floored (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Quality -> capacity (draughts) + start condition, classified through
        # the shared band helper so this recipe never hard-codes a raw
        # threshold. This replaces the old >=125 branch.
        #
        # ⚠️ SUPERSEDED (Stage 4.5, D.2). The removal was originally justified as
        # "max craft quality is 110 (skill cap 100 -> crit_score 10), so no craft
        # ever reached 125". The premise is gone: there is no skill cap any more,
        # crit_score is `.value // 10`, and a crafter at skill 250 stamps 125.
        # The removal still stands, for a better reason than the old one -- the
        # band helper is the single place quality is classified, and a recipe
        # reopening a raw threshold would reintroduce exactly the split
        # world/crafting_quality.py exists to prevent. Recorded rather than
        # quietly rewritten: this is the fifth claim in this epic to be undone by
        # a mechanism changing underneath it, and the first caught before it went
        # false rather than after.
        _apply_vessel_quality(obj, _WATERSKIN_STATS_BY_BAND)


class ClothRecipe(MongooseCraftRecipe):
    """Weave plant fibres into a bolt of plain cloth."""

    name = "cloth"
    discipline = "weaving"
    requires_knowledge = True                       # refined good -> learnable (Stage 3, Component A)
    consumable_tags = ["fiber", "fiber", "fiber"]   # three fibres per bolt
    output_prototypes = ["cloth"]
    tool_tag = None                                 # handwoven; no tool benefit
    craft_duration = 25                             # between twine (20) and waterskin (45)
    min_skill = 20                               # E.1 rung 20 (AC5.1)


class BandageRecipe(MongooseCraftRecipe):
    """Cut one bolt of cloth into two bandages (Healing HL-T5; lock HL5).

    Ungated: First Aid needs a bandage, or a cloth at -20 %, and anyone may
    make one (HL5). Two from one cloth (OQ-HL8): one would make the bandage a
    tax of craft time on the -20 %; two make a crafter's cloth go further
    than a torn tunic's. No tool: under the inherited raw policy every
    attempt yields, so a knife could only move a quality nothing reads.
    min_skill is the input chain's: cloth sits at 20, and no product sits
    below a recipe that makes one of its inputs.
    """

    name = "bandage"
    discipline = "weaving"
    consumable_tags = ["cloth"]                     # one bolt
    output_prototypes = ["bandage", "bandage"]      # two bandages from it
    tool_tag = None                                 # torn and rolled by hand
    craft_duration = 25                             # rung 20's, as cloth's
    min_skill = 20                                  # E.1 rung 20: cloth's floor

    # Two products, so the two lines whose verb agrees with {outputs} are
    # plural ("two bandages come out poorly made"); the others read either way.
    tier_messages = {
        **MongooseCraftRecipe.tier_messages,
        "failure": "The work fights you; {outputs} come out poorly made.",
        "fumble": "You botch the work badly — {outputs} are shoddy, barely usable.",
    }


class LeatherRecipe(MongooseCraftRecipe):
    """Tan two raw hides into a piece of workable leather."""

    name = "leather"                              # recipe-registry name (≠ prototype_key, separate namespace)
    discipline = "leatherwork"
    requires_knowledge = True                     # refined good -> learnable (Stage 3, Component A)
    consumable_tags = ["raw_hide", "raw_hide"]    # two hides per piece, matched by tag-key
    output_prototypes = ["leather"]               # the new H5.1 prototype
    tool_tag = "knife"                            # OPTIONAL: knife scrapes/cuts the hide (baseline 0); absent = -20
    craft_duration = 45                           # involved work (soak/scrape/tan); overrides base 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)


class LeatherWaterskinRecipe(MongooseCraftRecipe):
    """Fold and stitch a piece of leather into a waterskin, tied with twine."""

    name = "leather waterskin"
    discipline = "leatherwork"
    requires_knowledge = True              # refined good -> learnable; the gourd stays free
    consumable_tags = ["leather", "twine"]
    output_prototypes = ["leather_waterskin"]
    tool_tag = "needle"                    # OPTIONAL: needle eases stitching (baseline 0); improvised -20
    craft_duration = 40                    # cut & stitch, as shoes (one leather)
    min_skill = 40                         # E.1 rung 40, by the ladder's rule for 40 s

    def _finalize_item(self, obj, outcome):
        _apply_vessel_quality(obj, _LEATHER_WATERSKIN_STATS_BY_BAND)


class LeatherBucketRecipe(MongooseCraftRecipe):
    """Stitch two pieces of leather round a hoop of stick into a bucket."""

    name = "leather bucket"
    discipline = "leatherwork"
    requires_knowledge = True              # refined good -> learnable
    consumable_tags = ["leather", "leather", "stick", "stick", "twine"]
    output_prototypes = ["leather_bucket"]
    tool_tag = "needle"                    # OPTIONAL, as the leather waterskin's
    craft_duration = 40
    min_skill = 40                         # E.1 rung 40, by the ladder's rule for 40 s

    def _finalize_item(self, obj, outcome):
        _apply_vessel_quality(obj, _LEATHER_BUCKET_STATS_BY_BAND)


class LinenShirtRecipe(MongooseCraftRecipe):
    """Cut and stitch cloth into a linen shirt (undershirt layer)."""

    name = "linen shirt"
    discipline = "weaving"
    requires_knowledge = True              # refined good -> learnable (Stage 3, Component A)
    consumable_tags = ["cloth", "cloth"]   # two bolts per shirt
    output_prototypes = ["linen_shirt"]    # the existing B.3 prototype
    tool_tag = "needle"                    # OPTIONAL: needle eases stitching (baseline 0); improvised -20
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # E.3: quality -> garment start-condition (+ superior alias) via the
        # shared helper. Reads obj.db.quality stamped by the base; superior
        # starts pristine (100), shoddy already worn-in (50).
        _apply_quality_condition(obj)


class LeatherBootsRecipe(MongooseCraftRecipe):
    """Stitch two pieces of leather into a pair of sturdy boots."""

    name = "leather boots"                       # space, mirroring "linen shirt"
    discipline = "leatherwork"
    requires_knowledge = True                    # refined good -> learnable (Stage 3, Component A)
    consumable_tags = ["leather", "leather"]     # two pieces per pair
    output_prototypes = ["leather_boots"]        # existing Component B prototype
    tool_tag = "needle"                          # OPTIONAL: needle eases stitching (baseline 0); improvised -20
    craft_duration = 40                          # mirrors linen shirt
    min_skill = 40                               # E.1 rung 40: cut & stitch (AC5.1). Was the
                                                 # Component F.2 placeholder 30.

    def _finalize_item(self, obj, outcome):
        # E.3: same shared quality -> start-condition + superior alias as the
        # linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BreechesRecipe(MongooseCraftRecipe):
    """Cut and stitch cloth into a pair of breeches."""

    name = "breeches"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth", "cloth"]
    output_prototypes = ["breeches"]
    tool_tag = "needle"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class RobeRecipe(MongooseCraftRecipe):
    """Cut and stitch cloth into a full-length robe."""

    name = "robe"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth", "cloth", "cloth"]
    output_prototypes = ["robe"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class HoodRecipe(MongooseCraftRecipe):
    """Shape and stitch cloth into a hood."""

    name = "hood"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth"]
    output_prototypes = ["hood"]
    tool_tag = "needle"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class ReversibleClothesRecipe(MongooseCraftRecipe):
    """Sew a finished garment with two contrasting cloth faces."""

    name = "reversible clothes"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth", "cloth", "cloth", "cloth"]
    output_prototypes = ["reversible_clothes"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class LinenCuirassRecipe(MongooseCraftRecipe):
    """Layer and stitch linen into a fitted cuirass."""

    name = "linen cuirass"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth", "cloth", "cloth", "cloth"]
    output_prototypes = ["linen_cuirass"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class SackRecipe(MongooseCraftRecipe):
    """Cut and stitch heavy cloth into a large sack."""

    name = "sack"
    discipline = "weaving"
    requires_knowledge = True
    consumable_tags = ["cloth", "cloth"]
    output_prototypes = ["sack"]
    tool_tag = "needle"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)


class BackpackRecipe(MongooseCraftRecipe):
    """Cut and stitch leather into a strapped backpack."""

    name = "backpack"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "leather"]
    output_prototypes = ["backpack"]
    tool_tag = "needle"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)


class ScrollcaseRecipe(MongooseCraftRecipe):
    """Carve and cap a bone tube into a scrollcase."""

    name = "scrollcase"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["bone"]
    output_prototypes = ["scrollcase"]
    tool_tag = "knife"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)


class SaddlebagRecipe(MongooseCraftRecipe):
    """Cut, shape and stitch leather into a saddlebag."""

    name = "saddlebag"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "leather", "leather"]
    output_prototypes = ["saddlebag"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)


class ShoesRecipe(MongooseCraftRecipe):
    """Cut and stitch leather into a pair of shoes."""

    name = "shoes"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather"]
    output_prototypes = ["shoes"]
    tool_tag = "needle"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BandolierRecipe(MongooseCraftRecipe):
    """Cut leather and stitch its loops into a bandolier."""

    name = "bandolier"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather"]
    output_prototypes = ["bandolier"]
    tool_tag = "needle"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BoneArmourRecipe(MongooseCraftRecipe):
    """Lash shaped bone plates to a leather backing as chest armour."""

    name = "bone armour"
    discipline = "bonework"
    requires_knowledge = True
    consumable_tags = ["bone", "bone", "bone", "leather"]
    output_prototypes = ["bone_armour"]
    tool_tag = "knife"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


# --- Gear (GR-T12, GR24): the target shield and four pieces of armour ---
# The shield is a weapon and ungated, as every weapon is; the four pieces are
# refined goods and gated, each with a scroll in the Old Temple
# (world/seed_data.py SCROLLS). Hard leather is `leather` and more of the work
# (GR11): about two pieces a location and the top rung.


class TargetShieldRecipe(MongooseCraftRecipe):
    """Lash split boards into a round, face it with leather, set a bone spike."""

    name = "target shield"
    discipline = "woodwork"
    consumable_tags = ["wood", "wood", "leather", "bone"]
    output_prototypes = ["target_shield"]
    tool_tag = "knife"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class SoftLeatherTrewsRecipe(MongooseCraftRecipe):
    """Cut and stitch soft leather into close-fitting trews (padding armour)."""

    name = "soft leather trews"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "leather", "leather"]
    output_prototypes = ["soft_leather_trews"]
    tool_tag = "needle"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BoneHelmRecipe(MongooseCraftRecipe):
    """Lash curved bone plates over a leather cap (rigid armour)."""

    name = "bone helm"
    discipline = "bonework"
    requires_knowledge = True
    consumable_tags = ["bone", "bone", "leather"]
    output_prototypes = ["bone_helm"]
    tool_tag = "knife"
    craft_duration = 40
    min_skill = 40                               # E.1 rung 40 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class HardLeatherVambracesRecipe(MongooseCraftRecipe):
    """Work leather hard and shape it to both arms (flexible armour)."""

    name = "hard leather vambraces"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "leather", "leather", "leather"]
    output_prototypes = ["hard_leather_vambraces"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class HardLeatherHauberkRecipe(MongooseCraftRecipe):
    """Work leather hard and stitch it to hang from shoulder to hip (flexible armour)."""

    name = "hard leather hauberk"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "leather", "leather", "leather"]
    output_prototypes = ["hard_leather_hauberk"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Garment quality -> start condition (+ superior alias), the same
        # mapping as the linen shirt. See _apply_quality_condition.
        _apply_quality_condition(obj)


class HealersKitRecipe(MongooseCraftRecipe):
    """Stitch a leather satchel and stock it for surgery (Healing HL-T6; HL3, HL9).

    Gated, with a scroll in the temple (GR24's pattern): knowing this recipe
    is having the Healing skill (HL3; world.skill_base.knows_healing). The
    book's kit is a leather satchel stocked with bandages and barber's tools
    (Legend p. 114): leather, two bandages, twine for the sutures and a bone
    for the tools. The needle is a tool and is never consumed, so it is the
    tool the kit is stitched with, as every stitched good's is (OQ-HL8).
    Quality sets the start condition, as a garment's does, so a better
    crafter's kit lasts more operations (typeclasses.healers_kit). min_skill
    is the input chain's: leather and the bandage sit at 20, and rung 20 is
    the lowest a first reader of the scroll can reach soon (HL3: she is the
    only teacher until she has made five).
    """

    name = "healer's kit"
    discipline = "leatherwork"
    requires_knowledge = True
    consumable_tags = ["leather", "bandage", "bandage", "twine", "bone"]
    output_prototypes = ["healers_kit"]
    tool_tag = "needle"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20: leather's and the bandage's floor

    def _finalize_item(self, obj, outcome):
        # Quality -> start condition (+ superior alias), the garments' and
        # weapons' mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class SlingRecipe(MongooseCraftRecipe):
    """Cut and shape a leather pouch and cords into a sling."""

    name = "sling"
    discipline = "leatherwork"
    consumable_tags = ["leather"]
    output_prototypes = ["sling"]
    tool_tag = "knife"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class QuarterstaffRecipe(MongooseCraftRecipe):
    """Shape two lengths of wood into a balanced quarterstaff."""

    name = "quarterstaff"
    discipline = "woodwork"
    consumable_tags = ["wood", "wood"]
    output_prototypes = ["quarterstaff"]
    tool_tag = "knife"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class SpearRecipe(MongooseCraftRecipe):
    """Haft a bone point on wooden shafts and lash it with twine: a spear."""

    name = "spear"
    discipline = "woodwork"
    consumable_tags = ["wood", "wood", "bone", "twine"]
    output_prototypes = ["spear"]
    tool_tag = "knife"
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BowRecipe(MongooseCraftRecipe):
    """Shape a wooden stave and string it with twine: a short bow."""

    name = "bow"
    discipline = "woodwork"
    consumable_tags = ["wood", "twine"]   # AD4: a fibre string, never sinew
    output_prototypes = ["bow"]
    tool_tag = "knife"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class MillingStonesRecipe(MongooseCraftRecipe):
    """Shape two gathered stones into a matched pair of milling stones."""

    name = "milling stones"
    discipline = "stonework"
    consumable_tags = ["stone", "stone"]
    output_prototypes = ["milling_stones"]
    # tool_tag=None -> _tool_modifier() returns 0 (NO improvised penalty): a
    # pair you shape with your hands must not be penalised for lacking a tool.
    tool_tag = None
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)


class TentRecipe(MongooseCraftRecipe):
    """Stitch cloth panels, raise wooden poles and lash a tent with twine."""

    name = "tent"
    discipline = "woodwork"
    requires_knowledge = True
    consumable_tags = [
        "cloth", "cloth", "cloth", "cloth",
        "wood", "wood", "twine", "twine",
    ]
    output_prototypes = ["tent"]
    tool_tag = "needle"
    craft_duration = 45
    min_skill = 60                               # E.1 rung 60 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # Quality scales how long the tent stands in the weather (Shelter
        # RO-T6): the garments' mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)


class BedrollRecipe(MongooseCraftRecipe):
    """Stitch two bolts of cloth into a stuffed pad: a bedroll (Sleep and Bedroll NI-T8).

    Ungated (NID5): without one a night out of the temple wakes a body Winded
    at best, so whoever can get the cloth may make one. The fibre is the
    stuffing and the twine ties it, where the book has a leather cord (AoL,
    *Bedroll*), which would take a second trade. min_skill is the input
    chain's: cloth sits at 20.
    """

    name = "bedroll"
    discipline = "weaving"
    consumable_tags = ["cloth", "cloth", "fiber", "fiber", "twine"]
    output_prototypes = ["bedroll"]
    tool_tag = "needle"                    # OPTIONAL: needle eases stitching (baseline 0); improvised -20
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20: cloth's floor

    def _finalize_item(self, obj, outcome):
        # Quality -> start condition (+ superior alias): how many nights it
        # lasts. See _apply_quality_condition.
        _apply_quality_condition(obj)


class DryingRackRecipe(MongooseCraftRecipe):
    """Lash four sticks into a frame with twine: a rack to dry meat on (FO-T8).

    Ungated, tool-free and at floor 0: food rots for everyone, so a character
    who knows nothing can still keep meat (Food Decomposition OQ-FO8; Adam,
    2026-12-23). The rung is the ladder's own for twenty seconds. Quality is
    stamped and changes nothing: a rack dries at the weather's pace.
    """

    name = "drying rack"
    discipline = "woodwork"
    consumable_tags = ["stick", "stick", "stick", "stick", "twine", "twine"]
    output_prototypes = ["drying_rack"]
    tool_tag = None                     # lashed by hand: no tool, no penalty
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s


class StoneKnifeRecipe(MongooseCraftRecipe):
    """Knap a stone flake, haft it to a stick, lash it with fibre: a crude knife.

    The bootstrap tool of the zero-to-tool loop -- ungated and tool-free so a
    brand-new character can make their first knife from gathered primitives alone.
    """

    name = "stone knife"
    discipline = "stonework"
    # Stone flake + wooden haft + fibre lashing, matched by crafting_material
    # tag-key. Raw `fiber` (not crafted twine) keeps this a SINGLE craft with no
    # nested sub-craft, so the very first tool stays low-friction (decision b).
    consumable_tags = ["stone", "stick", "fiber"]
    output_prototypes = ["stone_knife"]
    # tool_tag=None -> _tool_modifier() returns 0 (NO improvised penalty): a
    # bootstrap you make with your hands must not be penalised for lacking the
    # very tool it exists to give you.
    tool_tag = None
    craft_duration = 30                 # base default; a first-tool assembly
    min_skill = 0                       # E.1 rung 0: survival bootstrap, never floored (AC5.1)

    # consume_policy inherits "raw" -> every attempt yields a knife (quality scales
    # with the roll), so a new player never loses gathered materials to a bad roll
    # and is never left tool-less.

    def _finalize_item(self, obj, outcome):
        # Component G: a superior stone knife (critical craft, quality > 100) gains
        # a "superior stone knife" alias so it's targetable and reads as superior.
        # db.quality is already stamped by the base; the +tool_bonus it grants when
        # USED as a tool is read live from that quality by _tool_modifier, not from
        # this alias. No db.condition write -- start condition stays prototype-driven
        # (40, D.5).
        _apply_tool_quality(obj)


class BoneNeedleRecipe(MongooseCraftRecipe):
    """Grind a harvested bone to a point and eye it: a crude sewing needle.

    The tailoring bootstrap, deliberately hunting-linked -- its only input is
    `bone`, taken from a corpse (C.4 harvest part). Ungated and tool-free so a
    single hunt can yield a needle with no prior tools.
    """

    name = "bone needle"
    discipline = "bonework"
    consumable_tags = ["bone"]          # one harvested bone, matched by tag-key
    output_prototypes = ["bone_needle"]
    # tool_tag=None -> _tool_modifier() returns 0 (no improvised penalty). (A future
    # tool_tag="knife" -- carving needs a blade -- is a deliberate deferral.)
    tool_tag = None
    craft_duration = 30                 # small, fiddly assembly; mirrors stone knife
    min_skill = 0                       # E.1 rung 0: survival bootstrap, never floored (AC5.1)

    # consume_policy inherits "raw" -> a hunt is never wasted on a bad roll.

    def _finalize_item(self, obj, outcome):
        # Component G: a superior bone needle (critical craft, quality > 100) gains a
        # "superior bone needle" alias -- same rationale as the stone knife. db.quality
        # is stamped by the base; the +tool_bonus it grants when USED is read live from
        # it by _tool_modifier. No db.condition write (start condition prototype-driven,
        # 30, D.5).
        _apply_tool_quality(obj)


class HandLineRecipe(MongooseCraftRecipe):
    """Grind a bone to a hook and tie it to twine: the first tackle (Fishing FID8).

    Ungated and tool-free, as the bone needle is: there is no fishing without a
    line. It shares the garments' mapping and not the needle's fixed start, so
    a better one lasts more fish: 10, 9, 7 or 5 at `fishing.LINE_WEAR` a fish.
    What it can hold is the prototype's, and the same for every quality.
    """

    name = "hand line"
    discipline = "bonework"
    consumable_tags = ["bone", "twine"]
    output_prototypes = ["hand_line"]
    tool_tag = None                     # by hand: no tool, and no penalty for none
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s

    def _finalize_item(self, obj, outcome):
        # Quality -> start condition (+ superior alias). See
        # _apply_quality_condition.
        _apply_quality_condition(obj)


class StoneAxeRecipe(MongooseCraftRecipe):
    """Knap a flint head, seat it in a stick haft, bind it with twine: a stone axe.

    The felling bootstrap (AC2.2). The tree node will not yield wood without an
    axe, so the axe itself must be makeable from what grows and lies about --
    ungated and tool-free, like the stone knife.
    """

    name = "stone axe"
    discipline = "stonework"
    # Flint head + wooden haft + twine lashing, matched by crafting_material
    # tag-key. Twine, not raw fibre: an axe head takes a heavier binding than a
    # knife flake, and twine is one quick craft away.
    consumable_tags = ["flint", "stick", "twine"]
    output_prototypes = ["stone_axe"]
    # tool_tag=None -> _tool_modifier() returns 0 (no improvised penalty): a
    # bootstrap tool is never penalised for lacking itself.
    tool_tag = None
    craft_duration = 30                 # mirrors the stone knife
    min_skill = 0                       # E.1 rung 0: survival bootstrap, never floored (AC5.1)

    # consume_policy inherits "raw" -> every attempt yields an axe.

    def _finalize_item(self, obj, outcome):
        # Superior alias only, as the stone knife; start condition stays
        # prototype-driven (40).
        _apply_tool_quality(obj)


class ClubRecipe(MongooseCraftRecipe):
    """Shape a length of wood into a club: wood's first consumer (AC2.2)."""

    name = "club"
    discipline = "woodwork"
    consumable_tags = ["wood"]          # one length, matched by tag-key
    output_prototypes = ["club"]
    tool_tag = "knife"                  # OPTIONAL: a knife shapes the head (baseline 0); improvised -20
    craft_duration = 30
    min_skill = 20                               # E.1 rung 20 (AC5.1)

    def _finalize_item(self, obj, outcome):
        # GR21: quality -> start condition (+ superior alias), the garments'
        # mapping. See _apply_quality_condition.
        _apply_quality_condition(obj)

class SlingBulletRecipe(MongooseCraftRecipe):
    """Roll a lump of clay into sling bullets and dry them: clay's first consumer (AC2.3).

    One lump, a batch whose number follows the craft (Projectiles PJ-T4; PJ7 (3),
    PJD9): a bullet for every ten points of the quality the outcome stamps,
    rounded down and never under one -- a fumble 2, a failure 5, a success 10
    (core p. 110 counts *Sling bullets (10)*), a critical 10 and one more for
    every hundred of the modified skill. Each bullet is its own object (PJ7 (1)),
    and a bullet's quality is read by nothing, so the roll shows in the number.
    AC4.0 struck the stone variant (B7); the fired variant is BLOCKED: kiln.
    """

    name = "sling bullet"
    discipline = "stonework"
    consumable_tags = ["clay"]          # one lump, matched by tag-key
    output_prototypes = ["sling_bullet"]
    # tool_tag=None -> _tool_modifier() returns 0 (no improvised penalty): rolled
    # by hand. The registry's knife shapes wood and bone, not clay.
    tool_tag = None
    craft_duration = 20                 # a quick hand-craft; mirrors twine
    min_skill = 0                       # E.1 rung 0 (AC5.1)

    # The card says what a success gives, not the one key in the list.
    card_output = "10x sling bullet at a success; fewer on a poor roll"

    # consume_policy inherits "raw" -> every attempt yields a batch, never fewer
    # than two (a fumble's 25), so the two lines whose verb agrees with
    # {outputs} are plural, as the bandage's are; the others read either way.
    tier_messages = {
        **MongooseCraftRecipe.tier_messages,
        "failure": "The work fights you; {outputs} come out poorly made.",
        "fumble": "You botch the work badly — {outputs} are shoddy, barely usable.",
    }

    def _products_for(self, outcome):
        """One bullet for every ten points of this outcome's quality, at least one."""
        count = max(1, self._quality_for(outcome) // 10)
        return list(self.output_prototypes) * count

# --- Future garments (one-liners once their materials have a source) ---
# class WoolTunicRecipe(MongooseCraftRecipe):   # needs a "wool" source (shearing)
# class FurCloakRecipe(MongooseCraftRecipe):    # needs "fur" (no fur source yet)


# --- Roasts (Food Decomposition FO-T11) ------------------------------------
# One raw portion each, over a lit fire in the room (world/cooking.py). Ungated,
# tool-free and at floor 0, on the rack's own rung: food rots for everyone
# (OQ-FO8; Adam, 2026-12-24). `craft roast rabbit` with no *from* takes the
# oldest portion that is not off.


class RoastRabbitRecipe(RoastRecipe):
    """Roast a portion of raw rabbit meat over a fire."""

    name = "roast rabbit"
    discipline = "cooking"
    consumable_tags = ["raw_rabbit"]
    consumable_names = ["raw rabbit meat"]
    output_prototypes = ["roast_rabbit"]
    output_names = ["roast rabbit"]
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s


class RoastWolfRecipe(RoastRecipe):
    """Roast a portion of raw wolf meat over a fire."""

    name = "roast wolf"
    discipline = "cooking"
    consumable_tags = ["raw_wolf"]
    consumable_names = ["raw wolf meat"]
    output_prototypes = ["roast_wolf"]
    output_names = ["roast wolf"]
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s


class RoastVenisonRecipe(RoastRecipe):
    """Roast a portion of raw venison over a fire."""

    name = "roast venison"
    discipline = "cooking"
    consumable_tags = ["raw_venison"]
    consumable_names = ["raw venison"]
    output_prototypes = ["roast_venison"]
    output_names = ["roast venison"]
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s


class RoastFishRecipe(RoastRecipe):
    """Roast a raw fish of any species over a fire (Fishing FI-T9).

    One roast for all eight, since a fish roasts as a fish (FID11), and as
    filling as the raw one was large (`Fish.hand_down`).
    """

    name = "roast fish"
    raw_word = "fish"
    discipline = "cooking"
    consumable_tags = ["raw_fish"]
    consumable_names = ["raw fish"]
    output_prototypes = ["roast_fish"]
    output_names = ["roast fish"]
    craft_duration = 20
    min_skill = 0                       # E.1 rung 0, the rung of 20 s

"""
PolishedWorld Character typeclass

Implements Mongoose Legend characteristics with Evennia's Traits contrib.
Includes survival mechanics (hunger, thirst, fatigue) and skill system.
"""

from evennia.contrib.game_systems.clothing import ClothedCharacter
from evennia.contrib.game_systems.clothing.clothing import get_worn_clothes
from evennia.contrib.rpg.rpsystem import ContribRPCharacter, RPSystemCmdSet
from evennia.objects.objects import DefaultCharacter, DefaultObject
from evennia.utils import lazy_property
from evennia.utils.utils import delay, inherits_from, iter_to_str, make_iter
from evennia.contrib.rpg.traits import TraitHandler
from evennia.contrib.rpg.buffs import BuffHandler
from evennia.contrib.game_systems.cooldowns import CooldownHandler

from .objects import ObjectParent
from evennia import create_object, AttributeProperty
from evennia.utils import logger
from world.survival_buffs import DeathWeakness
from world.death_contract import death_message
from world.improvement import improvement_roll, tier_for
from world.currency import CurrencyHandler
from world import body
from world import encumbrance
from world import gear
from world import fatigue as fatigue_rules
from world import client_state
from world import room_text
from world import survival_ticker
from world import timed_actions
from world import activity_log
from world import decay
from world import wounds
from world import sdesc as sdesc_rules
from world import sleep as sleep_rules
from world import skill_base
from world import thermal
from world import wet
from world import combat_styles
from world.progression import (
    level_for_xp,
    progress_within_level,
    render_progress_bar,
    xp_threshold,
)
from world.skill_xp import SkillXPHandler
from world.completion_counter import CompletionCounter
from world.recipe_mastery import RecipeMasteryHandler
from world.chargen import start_or_resume_chargen

import re

from django.conf import settings
from django.utils.translation import gettext as _
from evennia.utils import search


# Dangerous Rooms DR-T4 (DR13; DRD10 (1), (2)): what a `death` line calls its
# cause. A wound's clock kills with the string "wound", which the line reads
# as blood; "survival" is read from the gauges (`_cause_of`).
BLOOD = "blood"
_STRING_CAUSES = {"wound": BLOOD}
_GAUGES = ("hunger", "thirst")


def _at_floor(char, key):
    """A survival gauge at its floor, read as the ticker reads it."""
    trait = char.traits.get(key)
    return trait is not None and trait.current <= trait.min


def _cause_of(killer, char):
    """
    The cause of a death, or of a wound, as a `death` line names it (DR-T4's
    STOPP 0, second choice).

    A string: "wound" is `blood`; "survival" is the gauges standing at their
    floor in `char`, `hunger`, `thirst` or `hunger+thirst` in that order, and
    `survival` itself when none does; any other string is read as itself, so
    a new source shows in the report the day it is added. An object: its tag
    in the category `creature`, the species' key (DR-T2's convention, held by
    a test of every creature prototype); else `character` for any
    `DefaultCharacter`; else `unknown`, as for None.

    Args:
        killer (Object | str | None): what the door or the hook was handed.
        char (Character): the body; read only under "survival", before the
            death restores the gauges.

    Returns:
        str: never None.
    """
    if isinstance(killer, str):
        if killer == "survival":
            floor = [key for key in _GAUGES if _at_floor(char, key)]
            return "+".join(floor) if floor else killer
        return _STRING_CAUSES.get(killer, killer)
    if isinstance(killer, DefaultObject):
        species = killer.tags.get(category="creature", return_list=True)
        if species:
            return species[0]
        if isinstance(killer, DefaultCharacter):
            return "character"
    return "unknown"


def capital(name):
    """
    A name at the start of a line, as `$You()` writes it: the first character
    up, the rest as written (funcparser.py:1270-1272; Names NM-T9 lock 1B).
    """
    return name[:1].upper() + name[1:]


# Evennia's move lines (objects.py:2293, :2349), with the mover through
# `$You()`: per reader and with a capital, where Evennia's `{object}` gives
# the reader's name but leaves it lower-case (Names NM-T10 lock 1 A). The
# wording is Evennia's; `{origin}` and `{destination}` are its mapping.
MOVE_FROM = "$You() is leaving {origin}, heading for {destination}."
MOVE_TO = "$You() arrives to {destination} from {origin}."


class _Sleeper:
    """
    A character as a room line names them while their body is stone.

    `at_post_unpuppet` runs after the account has let go, so the character is
    already a statue and its own `get_display_name` says *stone statue of*.
    `$Your(sleeper)` with this in `mapping` reads `living_name` instead, per
    reader and with `$You()`'s capital (Names NM-T11 lock 1 A). The funcparser
    passes no kwargs to `get_display_name` (funcparser.py:1349), so a flag on
    the call cannot do it. `$pron(your, sleeper)` reads `gender` from it,
    so it passes the character's through (Names NM-T15b).
    """

    def __init__(self, character):
        self.character = character

    def get_display_name(self, looker=None, **kwargs):
        return self.character.living_name(looker, **kwargs)

    @property
    def gender(self):
        return self.character.gender


# The sexes in `db.appearance` that are also Evennia's pronoun genders
# (pronouns.py GENDERS); any other value reads singular *they* (NM-T15b).
_PRONOUN_SEXES = frozenset({"male", "female"})


# Tag category under which a Character's learned (known) crafting recipes live.
# Stage 3 / Component A. The known-recipe set is TAG-based, NOT an
# AttributeProperty set (§2 lock), for three reasons:
#   1. Queryable -- we can later find *who* knows recipe X with a tag search,
#      which an Attribute-stored set cannot do efficiently.
#   2. No mutable-default sharing trap -- there is no per-class list/dict that
#      could accidentally be shared across instances.
#   3. Case-insensitive round-trip -- the TagHandler lowercases keys on both
#      write and read, so callers need not normalise.
# We store the canonical *recipe name* (MongooseCraftRecipe.name, the recipe-
# registry key, e.g. "cloth" or "linen shirt"), never a prototype_key.
KNOWN_RECIPE_CATEGORY = "known_recipe"

# Known spells, kept as known recipes are and apart from them: a spell is a
# kind of knowledge of its own (MG8, MHD6). The key is the spell's name, a key
# of world.spells.SPELLS.
KNOWN_SPELL_CATEGORY = "known_spell"

# Who counts as a giver when a receive is refused (W2.1): the same path the
# encumbrance walk skips characters by, so a statue or an NPC counts too.
_CHARACTER_PATH = "evennia.objects.objects.DefaultCharacter"

# The game's multimatch form (`2-fiber`, settings.py MULTIMATCH FORM), compiled
# the way evennia/objects/manager.py:28 compiles it. get_search_result reads
# the number itself rather than leaving it to the rpsystem contrib's parser.
_MULTIMATCH_REGEX = re.compile(settings.SEARCH_MULTIMATCH_REGEX, re.I + re.U)


class Character(ObjectParent, ClothedCharacter, ContribRPCharacter):
    """
    PolishedWorld character with Mongoose Legend integration.

    Uses three separate TraitHandlers:
    - stats: Mongoose Legend characteristics (STR, DEX, CON, SIZ, INT, POW, CHA)
    - traits: Survival gauges (hunger, thirst, fatigue, health)
    - skills: Learnable skills using percentile system (0-100%)

    Encumbrance: read-only `carried_enc`, `enc_limit`, `encumbrance_state`,
    computed on every read (world/encumbrance.py). A move that would put the
    character above twice the limit is refused (`at_pre_object_receive`). A
    move that carries the character across the limit is announced
    (`at_object_receive`, `at_object_leave`); a path that runs no hook --
    `delete()`, a direct `location =`, `move_hooks=False` (death), a change
    to STR or SIZ -- crosses it silently (W2.2 Q4). A step through an exit
    while past the limit costs fatigue (`at_post_move`, W3.2).

    Names (Combat Decomposition NM2, NM-T2): the rpsystem contrib's
    `ContribRPCharacter` is the LAST base. The order is

        Character, ObjectParent, ClothedCharacter, ContribRPCharacter,
        DefaultCharacter, ContribRPObject, DefaultObject

    so the project's hooks and the clothing contrib's resolve before the
    contrib's, and `super()` in `get_display_name` reaches the contrib's
    per-viewer name: recog, else short description, else key. What the project
    changes on top: the contrib's command set is taken off at creation
    (`sdesc` and `mask` are not player commands, NM3), names carry no colour
    (NM11), and the search is the project's (`get_search_result`, NM9/NM10).
    tests/test_names_character.py asserts the order by name.

    Close combat (Close Combat MLD8): the fight asks a body `fighting_with`
    (Dangerous Rooms DR-T9), `armour_at`,
    `evade_value`, `strike_rank_value` (Dangerous Rooms DR-T10),
    `combat_actions_max`, `is_helpless`,
    `physical_modifier`, `note_fought` and `attempt_skill_improvement`,
    and `Creature` answers the same questions by the same names, so
    `world/fight.py` never asks for the class (tests/test_fight_census.py).
    `attack` asks `is_body` first, which both answer True and
    `ObjectParent` False (ML-T14b). The slot asks `may_hold_slot` and
    `start_refusal` the same way (Combat Design DR2; Dangerous Rooms
    DR-T1), so `world/timed_actions.py` never asks for the class either.
    """

    @lazy_property
    def stats(self):
        """
        Handler for Mongoose Legend characteristics (Static traits).

        These are the core attributes that define a character's 
        physical and mental capabilities. Each is calculated as base + mod.
        
        - STR (Strength): Physical power
        - DEX (Dexterity): Agility and reflexes  
        - CON (Constitution): Health and stamina
        - SIZ (Size): Physical mass and reach
        - INT (Intelligence): Reasoning and memory
        - POW (Power): Willpower and magical potency
        - CHA (Charisma): Personality and leadership
        """
        return TraitHandler(
            self, 
            db_attribute_key="stats",
            db_attribute_category="stats"
        )
    
    @lazy_property
    def traits(self):
        """
        Handler for survival traits (Gauge traits with rate support).

        These depletable resources affect character survival and performance.
        All use the Gauge type which empties from max (base + mod).
        
        - hunger: Food need (0=starving, 100=full)
        - thirst: Water need (0=dehydrated, 100=hydrated)
        - fatigue: Rest need (0=debilitated, 100=fresh; Legend's six levels,
          world/fatigue.py)
        - health: Hit points (0=dead, max=CON-based)
        
        Supports .rate for automatic changes (e.g., gradual hunger increase).
        """
        return TraitHandler(
            self, 
            db_attribute_key="traits",
            db_attribute_category="traits"
        )
    
    @lazy_property
    def skills(self):
        """
        Handler for learnable skills (Counter traits).

        Mongoose Legend uses a percentile system where skills range 
        from 0-100%. Base represents starting skill, current tracks 
        progress, and mod can apply temporary bonuses/penalties.
        
        Skills will be added dynamically as characters learn them.
        Common skills might include:
        - Athletics, Stealth, Perception
        - Combat skills (Swords, Bows, Unarmed, etc.)
        - Craft skills (Smithing, Carpentry, Cooking, etc.)
        - Lore skills (Nature, History, Magic, etc.)
        """
        return TraitHandler(
            self, 
            db_attribute_key="skills",
            db_attribute_category="skills"
        )
    
    @lazy_property
    def buffs(self):
        """
        Handler for temporary effects (Evennia buffs contrib).

        Carries survival rate-modifiers (e.g. hot/cold environment scaling
        hunger/thirst depletion) and condition markers (starving, dehydrated).
        Default dbkey "buffs" does not collide with the stats/traits/skills
        handlers, which use their own namespaced db attributes.
        """
        return BuffHandler(self)

    @lazy_property
    def cooldowns(self):
        return CooldownHandler(self, db_attribute="cooldowns")

    @lazy_property
    def currency(self):
        """
        Wallet handler: a single int Attribute denominated in Copper (S4-2).

        Note what is NOT here: no matching `self.currency...` call in
        at_object_creation, and no AttributeProperty declaration. Both are
        deliberate. The handler reads its Attribute with default=0, so a
        character who has never touched money simply has none and the Attribute
        is not created until the first mutation. That means existing characters
        need no backfill -- and because nothing writes a starting value, the
        TraitHandler.add(force=True) shape of trap (Evennia Reference 3.5)
        cannot clobber a live balance here.

        It also means there is no `char.wallet = 500` shortcut for anything
        outside world/currency.py to reach for, which is how S4-R2 is enforced
        by construction rather than by review.
        """
        return CurrencyHandler(self, db_attribute="wallet")

    @lazy_property
    def skill_xp(self):
        """
        Per-skill lifetime XP store (Stage 4.5, P-1). Storage only -- as of
        Component B nothing reads this for gameplay; Component C makes it the
        thing that moves `.current`.

        Note what is NOT here, and it is the same list as `currency` above: no
        `at_object_creation` initialisation and no AttributeProperty
        declaration. Both deliberate, both for D6's reason -- there is no
        `char.skill_xp = {...}` shortcut for code outside world/skill_xp.py to
        reach for, so P-2's single-writer rule holds by construction rather
        than by review.

        Unlike `currency` there is also no backfill task anywhere, and that is
        a stronger claim than "we did the migration". The handler derives an
        absent entry from the skill's own `.current` on read, so a character
        created after any migration would have run is still consistent, and
        cannot be de-levelled by Component C. See world/skill_xp.py's
        absent-entry rule for why a one-shot migration could not have covered
        that population.
        """
        return SkillXPHandler(self, db_attribute="skill_xp")

    @lazy_property
    def recipe_mastery(self):
        """
        Per-recipe completed-craft counter (Recipe Mastery M1, MD1), with
        `do_craft` as its single writer.

        Same list of what is NOT here as `skill_xp` and `currency`: no
        `at_object_creation` initialisation and no AttributeProperty, so there
        is no `char.recipe_mastery = {...}` shortcut around
        world/recipe_mastery.py. No backfill either: every character starts at
        0 in every recipe.
        """
        return RecipeMasteryHandler(self, db_attribute="recipe_mastery")

    @lazy_property
    def spell_mastery(self):
        """
        How many castings of each spell have succeeded (Hearth Magic MH-T3,
        MHD6), for the right to pass it on. The counter recipes use, without
        their bonus to the roll, and an Attribute of its own; `cast` is to be
        its one writer. Nothing is stored before the first, and no backfill.
        """
        return CompletionCounter(self, db_attribute="spell_mastery")

    @lazy_property
    def sdesc(self):
        """
        The short description, composed live from the appearance facts, the
        state and the outermost garment (Names NM-T15, OQ-NM9; world/sdesc.py).
        Replaces the contrib's handler of the same name (`rpsystem.py:1311`):
        `lazy_property` caches on the instance by name, so every contrib
        reader and the project's search read this one.
        """
        return sdesc_rules.LiveSdescHandler(self)

    def at_object_creation(self):
        """
        Called once when character is first created.

        Initializes all Mongoose Legend characteristics with base values,
        sets up survival traits at full, and prepares skills system.
        """
        super().at_object_creation()

        # Names NM3: ContribRPCharacter.at_object_creation added RPSystemCmdSet
        # persistently (rpsystem.py:1565). It carries `sdesc` and `mask`, which
        # players must not have; the commands the game keeps are added to
        # CharacterCmdSet one at a time. Removing the persistent set also takes
        # its path out of cmdset_storage, so a reload does not bring it back.
        try:
            self.cmdset.remove(RPSystemCmdSet)
        except Exception:
            logger.log_trace(f"Names: could not remove RPSystemCmdSet from {self.dbref}")
        # Names NM-T15 (Rev 6's finding): the contrib wrote *A normal person*
        # (rpsystem.py:1567), with a capital, and *normal* found every new
        # character. A new one reads the placeholder until NM-T16 writes its
        # appearance facts.
        self.sdesc.add(sdesc_rules.PLACEHOLDER)
        
        # === MONGOOSE LEGEND CHARACTERISTICS ===
        
        self.stats.add(
            "str", "Strength",
            trait_type="static",
            base=10,
            mod=0
        )
        
        self.stats.add(
            "dex", "Dexterity", 
            trait_type="static",
            base=10,
            mod=0
        )
        
        self.stats.add(
            "con", "Constitution",
            trait_type="static", 
            base=10,
            mod=0
        )
        
        self.stats.add(
            "siz", "Size",
            trait_type="static",
            base=10,
            mod=0
        )
        
        self.stats.add(
            "int", "Intelligence",
            trait_type="static",
            base=10, 
            mod=0
        )
        
        self.stats.add(
            "pow", "Power",
            trait_type="static",
            base=10,
            mod=0
        )
        
        self.stats.add(
            "cha", "Charisma",
            trait_type="static",
            base=10,
            mod=0
        )

        # === SURVIVAL TRAITS ===
        # Gauges that deplete and can recover with rate
        # All start at maximum (100) for a fresh, healthy character
        
        self.traits.add(
            "hunger", "Hunger",
            trait_type="gauge",
            base=100,
            mod=0,
            min=0,
            # Rate will be set by game systems (e.g., -0.1 per second = slowly getting hungry)
            rate=0,
            descs={
                0: "starving",
                20: "famished", 
                40: "hungry",
                60: "peckish",
                80: "satisfied",
                95: "full"
            }
        )
        
        self.traits.add(
            "thirst", "Thirst",
            trait_type="gauge", 
            base=100,
            mod=0,
            min=0,
            rate=0,
            descs={
                0: "dying of thirst",
                20: "parched",
                40: "thirsty", 
                60: "could drink",
                80: "hydrated",
                95: "quenched"
            }
        )
        
        self.traits.add(
            "fatigue", "Fatigue",
            trait_type="gauge",
            base=100, 
            mod=0,
            min=0,
            rate=0,
            # Legend's six levels (S3.1, SL8), built from the one table
            # fatigue_desc() reads; characters made before S3.1 keep their
            # old descs, which nothing reads for fatigue any more.
            descs=dict(fatigue_rules.DESCS),
        )
        
        # Health is not a trait (Wounds WN-T6, WN2b): the body's Hit Points
        # follow CON + SIZ per location and the damage is stored on them
        # (world/wounds.py). Characters made before keep a `health` trait
        # that nothing reads.

        # === SKILLS ===
        # Placeholder bases. A character born through an account has every
        # base below re-derived from its characteristics by the chargen menu
        # (world.chargen.SKILL_BASE_PAIRS, CC5) before it can play; these
        # numbers survive only on characters made without one (test
        # fixtures, a builder's `create`). Counter traits: `.base` is the
        # starting score, `.current` the score after improvement.
        #
        # The six words of each skill come from `skill_base.ladder()`, keyed
        # by the top of each band (0-19, 20-39, ... 95 upward): the traits
        # contrib reads a `descs` key as an inclusive upper bound (BD-T5b).
        self.skills.add(
            "perception", "Perception",
            trait_type="counter",
            base=25,  # placeholder; chargen derives INT + POW (Legend p.13)
            current=25,
            mod=0,
            min=0,
            # No max (D.2, P-7). A CounterTrait with max set CLAMPS INSIDE ITS
            # OWN SETTER -- `.current = 105` on a max=100 trait silently stores
            # 100 -- which would break `.current == level_for_xp(total)` where no
            # reader could see it. The curve is the ceiling now, not this field.
            descs=skill_base.ladder("perception"),
        )
        
        self.skills.add(
            "stealth", "Stealth", 
            trait_type="counter",
            base=20,  # placeholder; chargen derives DEX + INT
            current=20,
            mod=0,
            min=0,
            # No max (D.2, P-7) -- see the note on `perception` above.
            descs=skill_base.ladder("stealth"),
        )
        
        self.skills.add(
            "athletics", "Athletics",
            trait_type="counter", 
            base=25,  # placeholder; chargen derives STR + DEX
            current=25,
            mod=0,
            min=0,
            # No max (D.2, P-7) -- see the note on `perception` above.
            descs=skill_base.ladder("athletics"),
        )

        # Generic Craft skill. Mongoose Legend: Craft is an Advanced skill with
        # base = DEX + INT. MVP uses ONE generic Craft skill; Legend's
        # specialised Craft (Weaver), Craft (Cooper), etc. are a post-MVP
        # upgrade. base/current are read from the placeholder stats here; the
        # chargen menu re-derives both from the characteristics the player
        # chose (CC5), as it does every skill above.
        craft_base = self.stats.dex.value + self.stats.int.value
        self.skills.add(
            "craft", "Crafting",
            trait_type="counter",
            base=craft_base,
            current=craft_base,
            mod=0,
            min=0,
            # No max (D.2, P-7) -- see the note on `perception` above. The cap
            # this comment used to defer is lifted; skill_check() has always
            # handled >100 faithfully, and improvement_roll now does too.
            descs=skill_base.ladder("craft"),
        )

        # Hunting skill. Custom PolishedWorld skill -- Legend has no "Hunting"
        # Common skill; its nearest analogue is the Advanced "Track" skill
        # (base INT+CON). Named "hunting" deliberately to avoid colliding with
        # the "survival" trait-gauge category (hunger/thirst/fatigue). Flat
        # base=25 is a placeholder like those above; chargen derives INT + CON,
        # Track's pair (CC5). Drives the hunt skill-check (H2.2) and, later,
        # hide-harvesting (H4.1).
        #
        # NOTE: keep these values in sync with HUNTING_SKILL_DEFAULTS in
        # world/character_migrations.py so backfilled characters are identical
        # to freshly created ones.
        self.skills.add(
            "hunting", "Hunting",
            trait_type="counter",
            base=25,
            current=25,
            mod=0,
            min=0,
            # No max (D.2, P-7) -- see the note on `perception` above.
            descs=skill_base.ladder("hunting"),
        )

        # Resilience, Evade, Unarmed and Brawn: the four Common skills combat
        # reads (Body decomposition BD5, BD6; Legend p. 14). Built from the
        # one table the backfill also reads (world.character_migrations), so
        # a backfilled character is identical to a fresh one. The placeholder
        # is the placeholder characteristics' own sum, as `craft` above, so
        # a fixture's Resilience is CON x 2 and natural healing's numbers do
        # not move; the chargen menu re-derives all four (CC5).
        # First Aid (Healing HL2; p. 14) is made the same way from its own
        # table, which `backfill_first_aid` also reads; so is Fishing
        # (Fishing FID10), from the one `backfill_fishing` reads.
        # No max (D.2, P-7) -- see the note on `perception` above.
        made_at_creation = (
            skill_base.COMBAT_SKILL_TRAITS
            | skill_base.FIRST_AID_TRAITS
            | skill_base.FISHING_TRAITS
        )
        for skill_key, spec in made_at_creation.items():
            self.skills.add(
                skill_key, spec["name"],
                **skill_base.trait_kwargs(self, skill_key),
            )

    def at_post_unpuppet(self, account=None, session=None, **kwargs):
        """
        Override default: keep character in room as statue instead
        of removing them from the world. The visual statue presentation
        is handled by get_display_name and return_appearance overrides.

        A body a wound holds -- a running clock, or a wound's unconsciousness
        -- does not turn to stone yet (WN4; OQ-WN6, Wounds WN-T9 choice C): it
        lies where it fell, a body and not a statue, and `turn_to_stone` runs
        when the hold ends -- from the waking, `wounds.stop_clock` or the
        death (Wounds WN-T10, choice B).

        A sleep ends with its player's going (Sleep and Bedroll NI-T3), and
        before the hold is asked about: a body that bleeds on would otherwise
        sleep on at the keyboard's rate with nobody there. The night away is
        another sleep, and begins with the stone (NI-T7), on the bedding that
        was slept on already (NI-T8). A fault in it is logged and stops no
        log-out.
        """
        # Bail if any sessions are still puppeting (multisession scenarios)
        if self.sessions.count():
            return
        # Character Panel CL-T8 (CLD5 (3); STOPP 0, val 3): a fight this body
        # ran stops counting at once (`attackers_of` asks `may_hold_slot`),
        # so its target is told. At the call: `world.fight` imports
        # `world.names`, which imports this module.
        from world import fight

        fight.fight_left(self)
        bedding = None
        try:
            bedding = sleep_rules.leave(self)
        except Exception:
            logger.log_trace(f"at_post_unpuppet: ending the sleep of {self.dbref} failed")
        if wounds.holds_body(self):
            return
        self.turn_to_stone(bedding=bedding)

    def turn_to_stone(self, announce=True, bedding=None):
        """
        The statue begins (Wounds WN-T10, choice B): with `announce`, the line
        and the room's push. Called by
        `at_post_unpuppet` when nothing holds the body, by the wound module
        when a hold ends on a body with no player, and quietly by
        `at_character_death` for a body that died with no player -- it comes
        to the temple without a word, and the death pushes the rooms.

        A statue is a snapshot (HL10, Healing HL-T3): the body comes back with
        the wounds and the `db.heal_progress` it left with, as hungry, as wet
        and as cold. A stamp of time away stored before HL is left where it is,
        unread. The one exception is tiredness (Sleep and Bedroll NI-T7, NID1):
        the statue sleeps, from here (`sleep_rules.stamp`), and the next puppet
        gives the gauge and the awake clock what it has slept. `bedding` is what
        a body that slept as its player went lay on, or None.

        What the statue carries does not age (Food Decomposition FOD3; Decay
        DKP6): the pack is settled first, on every road here, so each thing
        with a decay record books its age to now and reads the statue's
        factor 0 from here on (`decay.settle_carried`). A settle credits no
        time away: nothing is read back at the puppet but the decay record,
        which has not moved. `is_statue` reads True on each road --
        the unpuppet has no session and asked the hold, the wound's road asks
        the same two things, and a death has emptied the pack (OQ-FO2). A
        fault in the clock is logged and stops no log-out.
        """
        try:
            decay.settle_carried(self)
        except Exception:
            logger.log_trace(f"turn_to_stone: settling the pack of {self.dbref} failed")
        try:
            sleep_rules.stamp(self, bedding)
        except Exception:
            logger.log_trace(f"turn_to_stone: the night of {self.dbref} did not begin")
        # Note: we deliberately do NOT call super() in at_post_unpuppet.
        # Default behavior would set self.location = None, which would
        # break the statue logout system.

        if announce and self.location:
            self.db.prelogout_location = self.location  # safety, behåll konventionen
            # Already a statue here: the sleeper is named by `living_name`
            # (`_Sleeper`, Names NM-T11 lock 1 A).
            self.location.msg_contents(
                "$Your(sleeper) body slowly turns to weathered stone, "
                "$pron(your, sleeper) final pose frozen in place.",
                from_obj=self,
                exclude=[self],
                mapping={"sleeper": _Sleeper(self)},
            )
            # W4.2: the others' room lists move this character from the
            # awake list to the statues (is_statue reads the sessions and
            # the wound module's hold).
            client_state.push_room_soon(self.location)

    def at_post_puppet(self, **kwargs):
        """
        Broadcast awakening when a player re-takes control; then, for a
        character born through an account and not yet made, the creation
        menu (CC3.2) -- started, or resumed where it was left.

        The first three steps are DefaultCharacter.at_post_puppet's
        (objects.py:3280-3289), copied with its look replaced by
        `world.room_text.room_look` (webclient W5.4, WC4), and its arrival
        line sent through `msg_contents` with `$You()` in place of
        `for_contents` (Names NM-T11 lock 2 A): per reader, with a capital,
        and read by the names census. super() is not called:
        DefaultCharacter's version would send the one-message look, and it
        never calls its own parent, so nothing else is skipped
        (tests/test_room_look.py TestHookMro). Without a location the look
        and the arrival line are left out instead of raising. A statue heals
        nothing (HL10); what it has slept is given here (NI-T7, below).

        The pack is settled first (Food Decomposition FOD3): what was carried
        through the stone reads the player's factor 1 again from here, with
        the age it left with. First, so that a fault further on does not skip
        it; in its own `try`, so that a fault in the clock stops no log-in
        (OQ-FO2).

        Then the time away is slept (Sleep and Bedroll NI-T7, NID1), before the
        room is shown or told anything: what a crash left would read *sleeping*
        in the arrival line. How the body woke is said after the room's lines.
        """
        try:
            decay.settle_carried(self)
        except Exception:
            logger.log_trace(f"at_post_puppet: settling the pack of {self.dbref} failed")
        woke = None
        try:
            woke = sleep_rules.come_back(self)
        except Exception:
            logger.log_trace(f"at_post_puppet: the night of {self.dbref} was not given")
        self.msg(_("\nYou become |c{name}|n.\n").format(name=self.key))
        if self.location is not None:
            room_text.room_look(self, self.location)
            self.location.msg_contents(
                "$You() has entered the game.", from_obj=self, exclude=[self]
            )

        # C.3: the `progress` baseline is taken at every puppet.
        self.snapshot_skill_baseline()
        # S2.1: the survival tick's clock starts again at this puppet. ndb
        # survives an unpuppet on the cached object, so without this the
        # first tick would credit the whole time spent as a statue.
        self.ndb.survival_tick_at = None
        # TH-T3: what was told of the cold or the heat goes the same way, so
        # one who comes back cold hears of it at the next tick, and
        # yesterday's cold does not let go today (world/thermal.py).
        self.ndb.comfort_told = None
        # RO-T7: and why there was no place under a shelter.
        self.ndb.left_out_told = None
        # WT-T4: and what was told of the wet (world/wet.py).
        self.ndb.wet_told = None
        # S3.4: a body that logged out collapsed, and whose gauge has not left
        # 0 while it was away, is still down and sleeps on here (NI-T4).
        if self.db.collapsed:
            sleep_rules.arm(self)
        # W4.1: every webclient panel gets its state (WC5). OOB only, so
        # where it sits among the text below changes nothing on screen;
        # push never raises. Sent in chargen too -- chargen's end pushes
        # again with the final values (W4.2, chargen_menu).
        client_state.push(self, *client_state.DOMAINS)
        # DR3 (Dangerous Rooms DR-T15): a statue that wakes is prey again,
        # so the creatures in its room look about. At the call:
        # `world.creature_turn` imports `world.fight`, which imports this
        # module through `world.names`.
        from world import creature_turn
        creature_turn.look_about_soon(self.location)
        # W4.2: the others in the room see the statue wake (WC8).
        client_state.push_room_soon(self.location)

        if self.location:
            self.location.msg_contents(
                "The stone form of $you() stirs, color flowing back "
                "into $pron(your) flesh as $pron(you) $pconj(draw) breath.",
                from_obj=self,
                exclude=[self],
            )
        if woke:
            self.msg(woke)

        # CC3.2: last, so the menu is the final thing on the screen. Its
        # cmdset replaces the character's until node_done -- that is the gate.
        start_or_resume_chargen(self)

    # === Display & Appearance ===

    def process_sdesc(self, sdesc, obj, **kwargs):
        """
        A short description as THIS character reads it: no colour (Names NM11).

        The contrib paints it `|b` (rpsystem.py:1651). Dark blue reads badly,
        and a leading colour code stops `$You()` from capitalising a name at
        the start of a line (funcparser_callable_you capitalises `name[:1]`).
        The case markers of the contrib's `ref` are kept, with one change:
        a capital (`t`, an emote's `/Tall`, a line start) is `$You()`'s --
        the first character up and the rest as written, where the contrib
        lowered the rest first (rpsystem.py:1643-1645). *a woman from Kvarn*
        starts a line as *A woman from Kvarn* whichever asks (NM-T9 lock 1B).
        """
        if not sdesc:
            return ""
        ref = kwargs.get("ref", "~")
        if "t" in ref:
            sdesc = capital(sdesc)
        elif "^" in ref:
            sdesc = sdesc.upper()
        elif "v" in ref:
            sdesc = sdesc.lower()
        return sdesc

    def process_recog(self, recog, obj, **kwargs):
        """
        A recog as THIS character reads it: as written, no colour (Names NM11).

        The contrib paints it `|m` (rpsystem.py:1670) and ignores `ref`. Here
        a capital (`t`) is given as `$You()` gives one -- the first character
        up, the rest as written -- so a name starts a line the same way in a
        say, a whisper, a look and a room message (NM-T9 lock 1B). No other
        marker rewrites it: `/mia` or `/MIA` in an emote leaves what a
        player chose to call someone as they wrote it.
        """
        if not recog:
            return ""
        return capital(recog) if "t" in kwargs.get("ref", "~") else recog

    def reset_pose(self):
        """
        Set the pose back to the default (Names UP19, NM14; NM-T7).

        A pose describes a place: *is warming her hands by the fire* is said
        of one room, and must not arrive in the next. The default is the
        contrib's `pose_default` (*is here.*, rpsystem.py:1566, backfilled by
        NM-T4); a character without one gets an empty pose. Never raises:
        it runs inside at_post_move, where an exception would make move_to
        report a failed move after the move has happened (objects.py:1331).
        """
        try:
            self.db.pose = self.db.pose_default or ""
        except Exception:
            logger.log_trace(f"Names: could not reset the pose of {self.dbref}")

    def at_pre_say(self, message, **kwargs):
        """
        A whisper is returned as it is (Names NM-T7, lock 2 A).

        The contrib's hook wraps all speech as an emote, `/Me says, "..."`
        or `/Me whispers "..."` (rpsystem.py:1569-1581), for its own `say`,
        which parses emotes. Evennia's `whisper` calls the same hook and does
        not, so the receiver read the wrapper itself (run 2026-11-15).
        Evennia's at_say already names the whisperer per receiver.
        """
        if kwargs.get("whisper"):
            return message
        return super().at_pre_say(message, **kwargs)

    def at_say(
        self,
        message,
        msg_self=None,
        msg_location=None,
        receivers=None,
        msg_receivers=None,
        **kwargs,
    ):
        """
        A whisper names the whisperer with a capital (Names NM-T7).

        Evennia's at_say puts `{object}` -- `get_display_name(receiver)` --
        at the start of the receiver's line and never capitalises it
        (objects.py:2961); a short description starts lower-case, so the
        receiver read *a lanky man whispers: ...*. For a whisper with
        Evennia's own wording this hook writes the two lines itself, the
        receiver's with the name asked for as the start of a sentence
        (`ref="t"`, as an emote does: the first character up, the rest as
        written, as `$You()` writes it -- NM-T9 lock 1B). A `say`, or a
        whisper with a custom
        `msg_receivers`, goes to Evennia unchanged.
        """
        if not kwargs.get("whisper") or msg_receivers is not None:
            return super().at_say(
                message,
                msg_self=msg_self,
                msg_location=msg_location,
                receivers=receivers,
                msg_receivers=msg_receivers,
                **kwargs,
            )
        receivers = make_iter(receivers) if receivers else []
        if msg_self:
            template = (
                _('{self} whisper to {all_receivers}, "|n{speech}|n"')
                if msg_self is True
                else msg_self
            )
            mapping = {
                "self": _("You"),
                "object": self.get_display_name(self),
                "location": self.location.get_display_name(self) if self.location else None,
                "receiver": None,
                "all_receivers": ", ".join(recv.get_display_name(self) for recv in receivers)
                or None,
                "speech": message,
            }
            mapping.update(kwargs.get("mapping", {}))
            self.msg(text=(template.format_map(mapping), {"type": "whisper"}), from_obj=self)
        for receiver in receivers:
            name = self.get_display_name(receiver, ref="t")
            receiver.msg(
                text=(f'{name} whispers: "|n{message}|n"', {"type": "whisper"}),
                from_obj=self,
            )

    def get_search_result(self, searchdata, candidates=None, **kwargs):
        """
        The search, with the game's `N-` number and exact names first (Names
        NM9, NM10).

        The contrib's search (ContribRPObject.get_search_result,
        rpsystem.py:1326) runs its emote parser over the candidates. Left to
        it, three things go wrong, each run in the sandbox (2026-11-15):

        * It matches the start of any word and nothing exact comes first, so
          `leather` is a multimatch with a *leather strap* in the pack.
        * Its candidate map has a row for the key and one per alias
          (rpsystem.py:383-395) and counts `N-` in that list (:490-495), so
          `1-fiber` and `2-fiber` were the same *plant fiber* (alias `fiber`).
        * A number past the matches gives the last match, `0-` the first.

        So the number is taken off here with SEARCH_MULTIMATCH_REGEX, the
        contrib finds the matches for the bare name (it already removes
        duplicates), the exact ones are kept when there are any, and the
        number is counted in that list. A number past the end, or 0, finds
        nothing, as in Evennia's own search (manager.py:497-501). As in
        Evennia's search too, a string that is itself an exact name
        (*2-handed sword*) is never read as a number.

        "Exact" is what the searcher can see: a thing's key or an alias; a
        character's recog or short description as THIS searcher reads it,
        never its key, which would single out a stranger by a name the player
        has not been given.

        A global search (no candidates) and a non-string query go to the
        contrib unchanged; it passes them to Evennia's default.
        """
        if candidates is None or not isinstance(searchdata, str):
            return super().get_search_result(searchdata, candidates=candidates, **kwargs)

        number = None
        name = searchdata.strip()
        match = _MULTIMATCH_REGEX.match(name)
        if match:
            whole = [obj for obj in candidates if name.lower() in self._exact_names(obj)]
            if whole:
                # An exact name that looks like a number (*2-handed sword*).
                # The contrib's parser would read its `2-` as one, so
                # Evennia's default search takes it, over those objects only.
                return list(
                    DefaultObject.get_search_result(
                        self, name, candidates=whole, **kwargs
                    ) or []
                )
            number, name = int(match.group("number")), match.group("name").strip()

        results = list(
            super().get_search_result(name, candidates=candidates, **kwargs) or []
        )
        try:
            wanted = name.lower()
            exact = [obj for obj in results if wanted in self._exact_names(obj)]
        except Exception:
            # A narrowing that fails must not lose the search: unnarrowed is
            # what the contrib alone would have answered.
            logger.log_trace(f"Names: exact narrowing failed for {searchdata!r}")
            exact = []
        if exact:
            results = exact

        if number is None:
            return results
        if 1 <= number <= len(results):
            return [results[number - 1]]
        return []

    def _exact_names(self, obj):
        """
        The lower-cased names `obj` can be typed by exactly, as THIS character
        sees it (see get_search_result).
        """
        if obj is self:
            return {self.key.lower()}
        if hasattr(obj, "sdesc"):
            shown = self.get_sdesc(obj) or ""
            return {shown.lower()} if shown else set()
        names = {obj.key.lower()}
        names.update(alias.lower() for alias in obj.aliases.all())
        return names

    def get_display_name(self, looker=None, **kwargs):
        """
        Show 'stone statue of X' in room listings when in statue state. With
        `title=True`, as `return_appearance` asks, the name has a capital: it
        is the title of a look, and one's own key may be in lower case.
        """
        base_name = super().get_display_name(looker=looker, **kwargs)
        if kwargs.get("title"):
            base_name = capital(base_name)
        if self.is_statue:
            return f"|wstone statue of {base_name}|n"
        return base_name

    def living_name(self, looker, **kwargs):
        """
        The name `looker` knows this character by, without the statue: the
        recog or the short description (Names K2, K3). For a statue's own
        lines and look.
        """
        return super().get_display_name(looker=looker, **kwargs)

    def absent_name(self, looker):
        """
        `living_name` without the word for how this character is now, for what
        names one that may be elsewhere: its body on the ground, and a tent it
        has pitched (Sleep and Bedroll NI-T9). A body is not *sleeping* because
        its owner is.

        Args:
            looker (Object or None): who reads it.

        Returns:
            str: the recog, or the short description with no state word.
        """
        if looker is None:
            return self.sdesc.get(state=False)
        if looker == self or not hasattr(looker, "recog") or looker.recog.get(self):
            return self.living_name(looker)
        return looker.process_sdesc(self.sdesc.get(state=False), self)

    def name_in_sentence(self, looker=None, **kwargs):
        """
        This character's name inside a sentence, as `looker` reads it (Close
        Combat MLD11; BACKLOG *A statue's name takes no article in a
        sentence*).

        A statue is *the stone statue of ...*: `get_display_name`'s row with
        the article in front. The article stands outside the colour code,
        because `$You()` capitalises `name[:1]` (funcparser.py:1274) and a
        statue's name opens with `|w`. A living character is named as
        `get_display_name` gives it: a short description carries its own
        article (*a weathered woman*) and a recog is a name.

        Built on `get_display_name`, so the statue and the recog are written
        in one place, and a room's list (which reads `get_display_name`) is
        untouched. For a `mapping`, hand `world.names.InSentence(self)`.
        Reads and writes nothing else.

        Args:
            looker (Object, optional): who reads the sentence.

        Returns:
            str: the name, with its colour codes.
        """
        name = self.get_display_name(looker, **kwargs)
        return f"the {name}" if self.is_statue else name

    @property
    def gender(self):
        """
        The pronouns others read for this character (Names NM-T15b, OQ-NM9 (7)):
        `"male"` or `"female"` from the sex in `db.appearance`, else
        `"plural"` -- singular *they*, for `unstated`, for no facts and for
        anything else stored there. Never Evennia's `"neutral"`, which is *it*
        (pronouns.py:84) and what an object without `gender` gets
        (funcparser.py:1609). `$pron()` and `$pconj()` -- the verb after a
        pronoun -- read it per receiver (funcparser.py:1612, :1477); `$conj()`
        does not (`:1383`), so a verb whose subject is a pronoun is `$pconj()`.
        A property, so it is never stale.
        """
        appearance = self.attributes.get("appearance")
        try:
            sex = appearance.get("sex")
        except AttributeError:  # no facts (None), or something not a mapping
            return "plural"
        return sex if sex in _PRONOUN_SEXES else "plural"

    def return_appearance(self, looker, **kwargs):
        """
        Statue description instead of character description in statue state.
        A living body's look names it once, in the title (`title`, which
        `get_display_name` reads); the text under it says *she*, *they* or
        *you* (`get_display_desc`).
        """
        if self.is_statue:
            return (
                f"|wA weathered stone statue depicting {self.living_name(looker)}.|n\n"
                "The carved figure stands silent and unmoving, "
                "its features captured in fine detail. "
                "It seems to be waiting."
            )
        return super().return_appearance(looker, **{**kwargs, "title": True})

    def get_display_desc(self, looker, **kwargs):
        """
        The body's own description, then one text of what it shows: *She is
        wearing a robe and holding a club in the right hand. She is attacking
        the rabbit.* A sentence each, in this order: the clothes and what the
        hands hold (Gear GR-T9, GR5); that it is wet (Wet WTD9); that it
        shivers or swelters (Cold and Heat TH-T5, KP2), so the cause stands
        before what it does; whom it is attacking (Close Combat ML-T25, ML16,
        MLD10); that it lies on the ground (DR10, DRD7 (3); Dangerous Rooms
        DR-T20). A part with nothing to say is left out, but for the clothes:
        that a body wears nothing is what another can answer with a cloak.

        The title above has named the body, so the text does not: a pronoun
        to others (`gender`), *you* to the body itself.

        The clothing contrib's own text is not asked for. It is one line that
        begins with the name and gives its garments no article
        (clothing.py:348); which garments show is still the contrib's rule.

        A statue never reaches this: `return_appearance` answers for it
        first, so a statue shows nothing held and no fight.
        """
        # At the call, as `_attacking` imports `world.fight`.
        from world import names

        subject = "You are"
        if looker != self:
            subject = capital(names.pronoun(self, "you"))
            subject += " are" if self.gender == "plural" else " is"
        parts = (
            self._dressed_and_armed(looker),
            wet.seen_of(self),
            thermal.comfort_of(self).seen,
            self._attacking(looker),
            self._lying(),
            sleep_rules.LABEL if sleep_rules.lies_asleep(self) else "",
        )
        text = " ".join(f"{subject} {part}." for part in parts if part)
        return f"{self.db.desc}\n\n{text}" if self.db.desc else text

    def _dressed_and_armed(self, looker):
        """
        *wearing a, b and c, and holding d in the right hand*, each as the
        looker reads it. A covered garment is not named, and a wear style
        follows its garment, as the contrib has it. The hands say nothing
        when they are empty, and a useless hand is (GR22): `gear.held` reads
        it so.
        """
        worn = []
        for garment in get_worn_clothes(self, exclude_covered=True):
            name = room_text.with_article(garment, looker)
            style = garment.db.worn
            worn.append(f"{name} {style}" if isinstance(style, str) else name)
        text = f"wearing {iter_to_str(worn, endsep=' and') or 'nothing'}"

        hands = gear.held(self)
        if hands[gear.RIGHT] is not None and hands[gear.RIGHT] == hands[gear.LEFT]:
            held = [f"{room_text.with_article(hands[gear.RIGHT], looker)} in both hands"]
        else:
            held = [
                f"{room_text.with_article(hands[hand], looker)} in the {hand} hand"
                for hand in gear.HANDS
                if hands[hand] is not None
            ]
        if not held:
            return text
        # The comma keeps a list of garments apart from the hands.
        return f"{text}{',' if len(worn) > 1 else ''} and holding {' and '.join(held)}"

    def _attacking(self, looker):
        """
        *attacking Y*, or "" (Close Combat ML-T25, ML16, MLD10).

        Read from this body's own intent through `fight.intent_of`, so a
        record whose slot moved on -- a `stop`, a walk, a collapse, a
        knock-out -- shows nothing, and a body that only defends has no part.
        The target must still be there, by the beat's test (`_beat`, TR2):
        a target dead, deleted or gone from the room is not named, though the
        record holds until the next beat ends it. A deleted target reads no
        room, so its `pk` is not asked; an attacker in no room shows nothing,
        since `None != None` is False. Y is the
        target's `name_in_sentence` as the looker reads it, and *you* to the
        target itself, as every line of the fight names it. Reads and writes
        nothing else.
        """
        # At the call: `world.fight` imports `world.names`, which imports this
        # module's `capital`, so a module-level import is a cycle whenever
        # this module loads first (the server's order).
        from world import fight

        intent = fight.intent_of(self)
        if intent is None:
            return ""
        target = intent.target
        if self.location is None or target.location != self.location:
            return ""
        whom = "you" if looker == target else target.name_in_sentence(looker)
        return f"attacking {whom}"

    def _lying(self):
        """
        *lying on the ground*, or "" (DR10, DRD7 (3); Dangerous Rooms
        DR-T20): read from `fight.lies`, which writes nothing. A body a wound
        keeps out shows nothing more: its *senseless* already lies (ML16,
        `wounds.lies_senseless`, which wakes no one).
        """
        # At the call, as `_attacking` imports it.
        from world import fight

        if not fight.lies(self) or wounds.lies_senseless(self):
            return ""
        return fight.LYING

    def get_display_things(self, looker, **kwargs):
        """
        What the body carries, to itself alone: *You are carrying a club.*

        Evennia lists everything a character carries to whoever looks, and
        the clothing contrib only takes away what is worn. A looker should
        see what someone wears and holds (`get_display_desc`) and not
        inventory their pockets. What is held is left out here too, since
        the text above has just said it; `inventory` lists it in its own
        table (GR-T9). Builders can still use `examine`.
        """
        if looker is not self:
            return ""
        held = [obj for obj in gear.held(self).values() if obj is not None]
        loose = [
            obj for obj in self.filter_visible(self.contents_get(content_type="object"), looker)
            if not obj.db.worn and obj not in held
        ]
        names = room_text.numbered_names(loose, looker, single=room_text.with_article)
        return f"You are carrying {iter_to_str(names, endsep=' and')}." if names else ""

    # === Properties ===
    
    @property
    def is_statue(self):
        """
        True when no account is currently puppeting this character and no
        wound holds the body (WN4; Wounds WN-T10). Used by display/appearance
        overrides for the statue logout system. `wounds.holds_body` only
        reads -- this is read while others look, and must wake or kill no one
        (choice C). "Has a player" is `has_account`.
        """
        return not self.has_account and not wounds.holds_body(self)

    @property
    def carried_enc(self):
        """
        Total ENC this character carries, read live (W1.1, WD4).

        Read-only and uncached (WD3 b): every read walks the inventory
        through `world.encumbrance.carried_enc`, the single reader.

        Returns:
            int
        """
        return encumbrance.carried_enc(self)

    @property
    def enc_limit(self):
        """
        This character's carrying limit, STR + SIZ, read live (WD1).

        Returns:
            int
        """
        return encumbrance.enc_limit(self)

    @property
    def encumbrance_state(self):
        """
        FREE, OVERLOADED or CEILING (WD2), computed on every read.

        Nothing is stored: the band follows the inventory and the
        characteristics the moment either changes.

        Returns:
            str: one of the constants in `world.encumbrance`.
        """
        return encumbrance.encumbrance_state(self)

    def physical_modifier(self):
        """
        The modifier on this character's physical skill tests (W3.1, S3.2,
        ML15).

        Three terms, summed:

        - Overload (W3.1). Legend core p.86: an overloaded character takes
          -20% on every test that requires a physical action. Past the limit
          means OVERLOADED or CEILING; at or under it the term is 0.
        - The fatigue level (S3.2, SL8). Legend core p.90: each level below
          Fresh costs 10% more, down to -50% at Debilitated
          (`world.fatigue.penalty_for`, read on the gauge's value, which is
          what `status` prints). No fatigue gauge, no term.
        - A maimed head, chest or abdomen (ML15): -20% for each, read from
          `wounds.states_of`, until surgery takes it (`wounds.cure_maimed`).
          *Severed* never lands on a vital location. And a leg (DR11 (4)):
          -20% for each with a state -- *disabled* until its use is given
          back, *maimed* or *severed* until surgery. An arm gives nothing:
          it is already useless (GR22).

        The three add (Rest NP2), so an overloaded, debilitated character
        rolls at -70, and each maimed vital location or hurt leg takes 20
        more. Read live at the moment of each roll and never stored, so the
        modifier follows the load, the gauge and the body (a timed craft
        reads it when it completes, not when it starts).

        The third term reaches the wound's Resilience test too, on purpose
        (ML15): a body with a maimed head stands worse against its next wound.

        The ten physical rolls add this to their own modifiers: craft
        (`MongooseCraftRecipe.do_craft`), `disassemble`, `scribe`, `repair`,
        `hunt` (as `attacker_mod`), `harvest`, the awake test
        (`world.fatigue.awake_test`, S3.3), the collapse test
        (`world.fatigue.collapse_test`, S3.4), the wound's Resilience test
        (`wounds.resilience_test`, WN7) and First Aid's test
        (`treatment.first_aid`, HL5; Healing HL-T9). A new skill test decides
        whether it is physical (the census in tests/test_encumbrance.py).
        A later penalty of the same kind is added here too, so the call sites
        never change.

        Returns:
            int: 0 when free, Fresh and unmaimed; otherwise the sum of
                `encumbrance.OVERLOAD_PENALTY` (if past the limit), minus
                the fatigue level's penalty,
                `wounds.VITAL_MAIMED_PENALTY` for each maimed vital location
                and `wounds.LEG_PENALTY` for each leg with a state.
        """
        modifier = 0
        if self.encumbrance_state != encumbrance.FREE:
            modifier += encumbrance.OVERLOAD_PENALTY
        fatigue = self.traits.get("fatigue")
        if fatigue is not None:
            modifier -= fatigue_rules.penalty_for(fatigue.value)
        states = wounds.states_of(self)
        maimed = sum(1 for key in wounds.VITAL if states.get(key) == wounds.MAIMED)
        modifier += wounds.VITAL_MAIMED_PENALTY * maimed
        lame = sum(1 for key in wounds.LEGS if key in states)
        modifier += wounds.LEG_PENALTY * lame
        return modifier

    # --- Close combat: what the fight asks (Close Combat MLD8) ---------------
    # `Creature` answers the same questions by the same names, so
    # `world/fight.py` never asks which kind of body it holds (the census in
    # tests/test_fight_census.py). `physical_modifier` above is one of them;
    # the improvement's call is `attempt_skill_improvement` below.

    def fighting_with(self):
        """
        What this body fights with: what it holds, read by
        `fight.from_hands` (MLD6; Dangerous Rooms DR-T9). A creature answers
        its natural weapon by the same name.

        Returns:
            fight.FightingWith
        """
        # At the call: `world.fight` imports `world.names`, which imports this
        # module (BACKLOG *`world/fight.py` reaches `typeclasses/characters.py`
        # through `world/names.py`, and back*).
        from world import fight

        return fight.from_hands(self)

    def shooting_with(self):
        """
        What this body shoots with: the launcher it holds, read by
        `fight.launcher_from_hands` (Projectiles PJD11 (3)). A creature
        answers None by the same name (PJ10 (5)).

        Returns:
            fight.ShootingWith or None
        """
        # At the call: `world.fight` imports `world.names`, which imports this
        # module (BACKLOG *`world/fight.py` reaches `typeclasses/characters.py`
        # through `world/names.py`, and back*).
        from world import fight

        return fight.launcher_from_hands(self)

    def armour_at(self, location):
        """
        The Armour Points that protect one Hit Location now: what is worn
        there, through `gear.armour_at` (AR1, GR18; MLD8).

        Args:
            location (str): a key of `body.LOCATIONS`.

        Returns:
            int: 0 or more.

        Raises:
            ValueError: for a location the body does not have.
        """
        return gear.armour_at(self, location)

    def evade_value(self):
        """
        Evade, the defence that is not a parry: the trait's value, or its
        base where the character has no trait yet (`skill_base.value_of`;
        MLD8). Read live; the penalties are the roll's, through
        `physical_modifier`, not the value's.

        Returns:
            int or float
        """
        return skill_base.value_of(self, "evade")

    def athletics_value(self):
        """
        Athletics, read for *Knockback* (Combat Design DR10 (6); Dangerous
        Rooms DRD5 (1), DR-T21): the trait's value, or its base where the
        character has no trait (`skill_base.value_of`, STR + DEX at
        `world/chargen.py`). Read live; the penalties are the roll's.

        Returns:
            int, float or None: None for a body without the characteristics.
        """
        return skill_base.value_of(self, "athletics")

    def size_value(self):
        """
        SIZ, read for *Knockback* (core p. 137; DR10 (6), DR-T21): the
        characteristic's value.

        Returns:
            int or None: None for a body without the characteristic.
        """
        siz = self.stats.get("siz")
        return siz.value if siz is not None else None

    def strike_rank_value(self):
        """
        Strike Rank, read for the opening beat (ML3; Combat Design DR6 (2);
        MLD8): from DEX, INT, the Armour Points worn and the fatigue word,
        through `body.derived` as `sheet` reads it.

        Returns:
            int or None: None for a body without the five characteristics,
                which has no opening.
        """
        numbers = body.derived(self)
        return numbers["strike_rank"] if numbers else None

    def combat_actions_max(self):
        """
        The size of this body's own pool: Combat Actions from DEX, INT and
        the fatigue word, read through `body.derived` as `sheet` reads them,
        so the fight and the sheet never differ (core p. 10, p. 90; MLD8).
        A shield's or a second weapon's one more is not here: the pool adds
        it from what is held (ML11): `world.fight.pool_size`.

        Returns:
            int: at least 1; 0 for a body without the five characteristics,
                which does not defend.
        """
        numbers = body.derived(self)
        return numbers["combat_actions"] if numbers else 0

    def is_helpless(self):
        """
        Whether a blow at this body is a critical with no roll (HB1; MLD8):
        it sleeps (`sleep_rules.lies_asleep`, Sleep and Bedroll NI-T5, NID4),
        it has collapsed (`db.collapsed`, S3.4), or a wound keeps it out
        (`wounds.lies_senseless`, ML-T6). It only reads -- the fight asks it
        at every blow, and it must wake no one: `wounds.unconscious` would.
        A body awake with a running clock is not helpless; it bleeds and
        defends.

        Returns:
            bool
        """
        return (bool(self.attributes.get("collapsed")) or sleep_rules.lies_asleep(self)
                or wounds.lies_senseless(self))

    def is_body(self):
        """
        Whether a fight can meet this: a character is a body, a statue too
        (Close Combat ML-T14b). `attack` asks the target, never its class;
        `ObjectParent` answers False for everything else.

        Returns:
            bool: True.
        """
        return True

    def is_prey(self):
        """
        Whether a creature with a temper may go for this body (Combat Design
        DR4 (2); Dangerous Rooms DR-T8): while it is no statue. `is_statue`
        reads `wounds.holds_body`, so a body whose player has gone and whose
        clock runs is prey (WN4), and like it this only reads. The guard is
        asked apart (HV7). `is_statue` is a property, not a call.

        Returns:
            bool
        """
        return not self.is_statue

    def at_attacked(self, attacker):
        """
        Nothing: an attack on a character begins with no answer from its
        body (Dangerous Rooms DRD3, DR-T13). HB3 reads its slot at the blow
        (`fight._surprise`), and its player answers the rest. `Creature`
        carries the same hook, and flees by it (DR9).

        Args:
            attacker (Object): who attacks it.
        """
        return None

    def next_target(self, current):
        """
        `current`: a character strikes the target its player chose
        (Dangerous Rooms DR-T17). `fight._beat` asks at each beat;
        `Creature` carries the same hook, and chooses again by it (DR5).

        Args:
            current (Object): the fight's target now.

        Returns:
            Object
        """
        return current

    def at_fight_ended(self):
        """
        Nothing: a character's fight ending asks nothing of its body
        (Dangerous Rooms DRD3, DRD5 (1), DR-T15). `fight` tells the body at
        each end of `_beat`; `Creature` carries the same hook, and looks
        about by it (DR3).
        """
        return None

    def at_fight_changed(self):
        """
        Push this body's panel: whether a fight holds it may answer otherwise
        now (Character Panel CLD5 (3), CL-T8). `fight` says so at each door
        where the answer changes, never at a beat that changes nothing;
        `Creature` carries the same hook and answers nothing. `push_soon`: a
        door can run inside a move (`interrupt` from `at_pre_move`), and a
        beginning's two calls are one send.
        """
        client_state.push_soon(self, "char")

    def may_be_surprised(self):
        """
        Whether HB3's surprise is read for this body: yes (ML-T24). A
        creature answers no (DR9 (3); DR-T13).

        Returns:
            bool: True.
        """
        return True

    def note_fought(self):
        """
        Stamp this body as having fought now (ML13; MLD8), through
        `gear.mark_combat`: the garment wear tick (GR20) and natural healing
        (ML20, MLD9) read the stamp. The exchange stamps both bodies
        (ML-T13); nothing calls this before it.
        """
        gear.mark_combat(self)

    def rolls_fumble_table(self):
        """
        Whether a fumbled attack, parry or Evade rolls the Close Combat
        Fumble Table (core p. 130; ML9, MLD8): a character's does.

        Returns:
            bool: True.
        """
        return True

    def fumble_table(self):
        """
        Which table a character's fumble rolls (ML9; Dangerous Rooms
        DR-T25): the Close Combat Fumble Table (core p. 130).

        Returns:
            str: `fight.CLOSE`.
        """
        # At the call, as `fight` is imported elsewhere in this module:
        # `world.fight` imports `world.names`, which imports this module.
        from world import fight

        return fight.CLOSE

    # --- The slot: what it asks (Combat Design DR2) ---------------------------
    # `Creature` answers the same two questions by the same names, so
    # `world/timed_actions.py` never asks which kind of body it holds.

    def may_hold_slot(self):
        """
        Whether this body may hold the timed-action slot (DR2; Dangerous
        Rooms DR-T1): while it is puppeted. A statue's slot is emptied by
        whoever asks (Timed Actions T3), and `fight.attackers_of` passes it
        over. "Is puppeted" is `has_account`, a count of sessions.

        Returns:
            bool
        """
        return bool(self.has_account)

    def start_refusal(self):
        """
        The line this body is told when it may begin nothing, or None (DR2;
        DR-T1): `wounds.OUT_COLD` while a wound keeps it out (Wounds WN-T9).
        Read through `wounds.unconscious`, the reader that wakes: a body
        whose time has passed comes to here and begins. A sleep, a collapse's
        too, is not asked: it takes its own slot through `start`, which asks
        here first, and would be refused it. Once it holds the slot, `start`'s
        busy line answers; the commands have asked `refuse_if_collapsed` before.

        Returns:
            str or None
        """
        if wounds.unconscious(self):
            return wounds.OUT_COLD
        return None

    def snapshot_skill_baseline(self):
        """
        Record each skill's permanent level as the `progress` baseline (C.3).

        Reads `.current`, never `.value` -- a tool buff worn at login must not
        skew the baseline. Called from `at_post_puppet`, so a fresh dict every
        puppet resets the baseline on reconnect (the "since login" semantics
        we want), and from the chargen menu's last node, so the derived bases
        and the profession bonus are not reported as growth (CC3.1). Cheap (a
        handful of skills) and per-character, so no shared state across
        concurrent players. (Comprehension is fine here: real method code, not
        an @py exec, so the §11.16 exec-locals gotcha does not apply.)
        """
        self.login_skill_snapshot = {
            key: self.skills.get(key).current for key in self.skills.all()
        }

    def health_desc(self):
        """
        The health word, for the percentage `health` shows.

        Read through the wound module (WN-T3): the numbers from
        `wounds.health_of()`, the word from `wounds.word_for()`, whose table
        is the `health` trait's `descs` copied (WN2b). The rule is the one
        this method has kept since BACKLOG *Health `descs` use a 0-100
        scale*: the word follows the percentage, never the absolute value
        (a full 20/20 once read `critically wounded`), each key an inclusive
        upper bound, the top word above the top key.

        Returns:
            str: the word, or "" for a body with no health to read.
        """
        reading = wounds.health_of(self)
        if reading is None:
            return ""
        return wounds.word_for(reading[2])

    def fatigue_desc(self):
        """
        The fatigue word: the level of Legend's six the gauge is in (S3.1, SL8).

        Read from `world.fatigue.LEVELS`, never from the gauge's stored
        `descs`: characters made before S3.1 carry the old table (keys
        0/20/40/60/80/95, `exhausted` .. `energetic`), and reading the one
        table here means none of them needs its data rewritten. New
        characters store the same table (`fatigue.DESCS`), so their own
        `trait.desc()` agrees for every whole value (tests/test_fatigue.py).
        `status`, `sheet`, the client's `survival` snapshot and the tick's
        warning all print this word, the `health_desc()` precedent.

        Returns:
            str: the level's word, or "" if the character has no fatigue gauge.
        """
        trait = self.traits.get("fatigue")
        if trait is None:
            return ""
        return fatigue_rules.word_for(trait.value)

    def improve_skill_on_use(self, skill_key):
        """
        Attempt one Legend improvement roll on a skill and bank the result as XP.

        The on-use analogue of spending an Improvement Roll in the tabletop
        game, and the single chokepoint for on-use skill growth. It does NOT
        decide *whether* a use is eligible (success-only, real-difficulty,
        cooldown) -- that gate lives in the caller. By the time this runs, the
        decision to attempt improvement has already been made.

        WHAT STAGE 4.5 CHANGED HERE
        ---------------------------
        The roll is untouched (P-3): `improvement_roll` still takes the skill's
        *level* and still returns 1 on the floor, 2-5 on a beat. What changed is
        what that number means. It used to be added to `.current` directly, which
        put a Craft skill from 20 to 100 in roughly 38 eligible ticks -- 19
        minutes of wall clock. It is now banked as lifetime XP, and the level is
        recomputed from the total through an exponential curve
        (`world/progression.py`). Same roll, same grain, ~77x the pacing.

        Two throttles therefore multiply, and only the second is a knob:
        Legend's roll self-throttles because it must *exceed* your own skill (the
        grain falls from ~3.25 to ~1.38 across the scale), and the curve makes
        each point cost more than the last. The curve does essentially all of the
        work; do not tune one thinking it moves the other.

        WHAT D.2 CHANGED HERE -- THERE IS NO CEILING ANY MORE
        -----------------------------------------------------
        This method used to open with an `old >= cap` short-circuit that returned
        `rolled=False` and banked nothing, and the comment above it argued at
        length that the guard was load-bearing rather than redundant. Both the
        guard and the argument are gone, and the argument is worth restating so
        nobody reintroduces either: the guard existed *because there was a cap*.
        It kept the lifetime total frozen inside [threshold(100), threshold(101))
        so that `.current == level_for_xp(total)` stayed true at a ceiling where
        `.current` could not follow the total upward. With the ceiling removed
        the invariant holds unconditionally, which is a stronger property than
        the one the guard was defending, not a weaker one.

        Nothing replaces it as a limit, and nothing needs to. At (6, 20) with
        INT 12 a point costs 192 XP at skill 100, 1 086 at 150 and 6 144 at 200 --
        roughly 8 and 44 hours of pure 30 s cooldown respectively -- and Legend's
        second band halves the applied INT the moment you pass 100. The curve and
        the rulebook throttle the top of the scale between them; a number here
        would be a third throttle nobody could later attribute an effect to.

        P-1 / P-2: lifetime XP is the sole persisted truth. `.current` is a
        materialised cache of `level_for_xp(total)` with exactly one writer --
        this method -- the same discipline `world/currency.py` holds over the
        wallet Attribute (S4-R2).

        Improvement is measured against the skill's *permanent* learned level
        (`.current`), NOT its effective `.value`. `.value` folds in situational
        `.mod` (e.g. a +20 tool buff); a temporary bonus must not raise the
        roll's target and make a skill *harder to permanently improve*.

        Args:
            skill_key (str): key of the skill, e.g. "craft" or "hunting".

        Returns:
            dict or None: None if this character has no such skill. Otherwise a
            summary the felt-progress layer consumes:
              - "skill_key" (str)
              - "rolled" (bool): **always True on this path since D.2.** The key
                is kept rather than dropped because `_improvement_feedback` and
                the tests read this dict without knowing which branch built it,
                and a shape that changes shape is how a KeyError gets discovered
                inside a live craft. Treat it as a shape contract, not a signal.
              - "old" / "new" (int): permanent skill % before / after. **These
                are now usually equal**; the level moves once in dozens of ticks.
              - "delta" (int): new - old. **Usually 0.** Any caller that treats
                a non-zero delta as "a tick happened" is now wrong; use "rolled".
              - "beat" (bool): did the roll beat the band's target (the 1D4+1
                outcome)?
              - "crossed" (list[int]): which of 25/50/75/100 were passed this
                tick -- the celebration hooks. D.2 deliberately did NOT extend
                this list above 100: 100 stays the top celebration, which is
                where "mastery" honestly sits, and inventing 125/150 marks would
                celebrate altitudes the curve makes nearly unreachable.
              - "xp_gained" (int): XP banked by this tick.
              - "xp_total" (int): lifetime XP for this skill after the bank.
              - "progress" (tuple): `(earned, needed, fraction)` within the
                current point, from `progress_within_level`. Component D.1 draws
                its bar from this; nothing about it is stored (P-1).

        Multiplayer note: this is a read-modify-write on the XP Attribute and on
        `.current`. Evennia's Twisted reactor runs single-threaded and does not
        preempt a command mid-call, so concurrent uses serialise safely without
        an explicit lock. Do not introduce a yield, `utils.delay` or deferred
        between the read and the write.
        """
        skill = self.skills.get(skill_key)
        if skill is None:
            # Unknown/unlearned skill: silent no-op rather than raising, so a
            # shared call site that passes a key this character lacks stays safe.
            return None

        old = int(skill.current)

        # D.2 CAP-LIFT REPAIR -- the migration, and the reason it is not a
        # migration script.
        #
        # at_object_creation no longer sets `max`, so every character created
        # from D.2 onward is already correct. Characters that existed BEFORE it
        # carry max=100 inside their stored trait, and that number is enforced
        # by Evennia's own setter:
        #
        #     @current.setter
        #     def current(self, value):
        #         self._data["current"] = ..._enforce_boundaries(value)
        #
        # so `skill.current = 105` on such a trait silently stores 100. This is
        # exactly B.2's problem with the opposite remedy available: B.2 could
        # solve it read-time because WE owned the read (SkillXPHandler.get);
        # here the enforcement lives in a setter we do not own, so a read-time
        # fallback has nothing to intercept -- by the time we read, the value is
        # already clamped. The write has to happen.
        #
        # It happens HERE rather than in a one-shot admin command for B.2's
        # stated reason: a script only covers the characters alive when someone
        # remembered to run it, and does not survive a restored backup. Routing
        # it through the single writer (P-2) makes it idempotent by construction
        # -- after the first tick there is nothing left to write, forever.
        if skill.max is not None:
            skill.max = None

        # P-1 repair, and the one branch that is a no-op in every normal life.
        # `.current` is supposed to be written only by this method, but an admin
        # `@py`, a restored backup or a legacy write can leave it standing above
        # what the stored total implies -- and then `level_for_xp` below would
        # DE-LEVEL the character. Top the total up to the level's own floor
        # first, so the grain lands on a consistent base. This is exactly B.2's
        # absent-entry rule (`xp_threshold(.current)`) applied to a *present*
        # entry that has fallen behind, and it routes through the single writer.
        floor_xp = xp_threshold(old)
        stored_xp = self.skill_xp.get(skill_key)
        if stored_xp < floor_xp:
            self.skill_xp.add(skill_key, floor_xp - stored_xp)

        int_char = self.stats.int.value   # INT offered to the roll; improvement_
                                          # roll divides it down above 100 (D.2)
        res = improvement_roll(old, int_char)

        # Bank first, then derive. `add()` returns the new lifetime total, which
        # keeps this a single read-modify-write rather than a read, a write and
        # a second read.
        new_xp = self.skill_xp.add(skill_key, res["gained"])

        # The curve, not the roll, decides the level -- a grain of 5 usually
        # moves nothing at all. No clamp: D.2 removed the ceiling, and a
        # `min(cap, ...)` here would be the ceiling wearing a different name.
        new = level_for_xp(new_xp)

        # Write ONLY on a real move (P-2). The common case is that the level did
        # not change, and a write per craft would be pointless churn on the
        # Attribute behind the trait.
        if new != old:
            skill.current = new

        crossed = [t for t in (25, 50, 75, 100) if old < t <= new]

        return {"skill_key": skill_key, "rolled": True, "old": old, "new": new,
                "delta": new - old, "beat": res["beat"], "crossed": crossed,
                "xp_gained": res["gained"], "xp_total": new_xp,
                "progress": progress_within_level(new_xp)}

    # Real-time seconds between on-use improvement ticks *per skill*. Real time,
    # not game time: this throttles wall-clock action spam, not in-game duration.
    #
    # NO LONGER A BALANCE KNOB, and this is a frozen value (Stage 4.5,
    # sub-decision closed 2026-08-05). It is the wall-clock floor underneath the
    # whole XP curve: ~2 931 eligible ticks from Craft 20 to 100 x 30 s is
    # ~24 hours, and that multiplication is the only thing turning an abstract
    # curve into a duration.
    #
    # It stays at 30 for two reasons. P-5 first: raising it is a *tightening*,
    # and the curve is the only lever allowed to move under recalibration.
    # More importantly, two knobs doing one job is how a system becomes
    # uncalibratable -- halving this and halving SKILL_XP_BASE produce the same
    # observable change, so after the fact nobody can say which one did it.
    # THE CURVE IS THE CALIBRATION KNOB (server/conf/settings.py); this is held
    # fixed. It is rarely the binding constraint for craft anyway: materials,
    # gathering time and a successful roll all bite first.
    improvement_cooldown = 30

    # D.1, DISPLAY ONLY. Skill keys that some call-site actually routes through
    # attempt_skill_improvement, so `progress` can say "(not yet trainable)"
    # instead of drawing a bar that is guaranteed never to move. First Aid
    # joined with its test (HL6; Healing HL-T9): the label and the call move
    # together; Healing joined with surgery's test (HL6, HL9; Healing
    # HL-T12a), an Advanced skill whose trait a character has only once she
    # knows the healer's kit's recipe (HL2, HL3). Evade, Unarmed and the
    # close-combat styles joined with the exchange's two calls, Resilience
    # with the wound test's (ML20, WN8; Close Combat ML-T13b). The styles are
    # BD8's "own rule": read from the table, not listed, since a style is a
    # trait only once used (BD3) and a row that has not been used is not
    # shown; the ranged styles wait for the slice that rolls them. Fishing joined
    # with the strike (FID10; Fishing FI-T15). Common Magic exists (MG9) and
    # joins with `cast` (Hearth Magic MH-T7). Brawn waits
    # too (ML20: nothing rolls it yet), and perception, stealth and athletics
    # have no call-site at all; an empty bar beside them reads as broken, and
    # hiding the rows would hide the fact that they are untrained content.
    #
    # ⚠️ NOT A GATE. The policy of which uses teach is "which call-sites exist"
    # (P-6, thirteen of them), and this set must never be read to decide whether a
    # tick may fire -- that would be two knobs for one job, and the second one
    # would be the wrong one. It is a label, so drift costs a wrong caption and
    # nothing else. tests/test_improvement_engine.py::TestImprovableSkillsSet
    # holds it against the call-sites and the harvest table so the drift is
    # caught rather than trusted.
    improvable_skills = frozenset(
        {"craft", "hunting", "first_aid", "healing", "evade", "unarmed", "resilience",
         "fishing"}
        | {key for key, row in combat_styles.STYLES.items() if not row["ranged"]}
    )

    # C.3: per-login baseline of every skill's permanent level, captured in
    # at_post_puppet and diffed on demand by the `progress` command to show
    # growth *this session*. default=None + autocreate=False, and we always
    # ASSIGN a fresh dict at login (never mutate in place), sidestepping the
    # mutable-default sharing trap; readers coalesce None -> {}.
    login_skill_snapshot = AttributeProperty(default=None, autocreate=False)

    def attempt_skill_improvement(self, skill_key, outcome, meaningful=True):
        """
        Gated entry point for on-use skill growth. Call sites route every
        relevant skill_check through here; this decides whether the use is
        eligible and, if so, performs one improvement roll via
        improve_skill_on_use.

        Three gates, all of which must pass (Component B.2 design lock):
          1. Success-only: only a passed check teaches. A failed/fumbled attempt
             (outcome["success"] is False) never improves -- mirrors RuneQuest's
             "experience check on success" and stops failure from paying.
          2. Real difficulty: `meaningful` must be True. A call site passes
             meaningful=False when the task is too easy to teach, so AFK-farmable
             work does not reward. Thirteen call sites: craft (do_craft) and
             disassemble pass meaningful= from world.knowledge.routine_for (the
             E.2 trivial-work gate); repair, hunt-attack, hunt-harvest, scribe,
             First Aid (`treatment.first_aid`, HL6), surgery
             (`treatment.surgery`, HL9), the exchange's attack and defence
             (`fight.exchange`, ML20), the leap's defence (DR11), the wound's
             Resilience test (`wounds.resilience_test`, WN8) and the strike on
             a fish (`fishing.strike`, FID9) pass the default -- each site
             says why.
          3. Cooldown: at most one tick per skill per `improvement_cooldown` real
             seconds (Cooldowns contrib). The direct anti-spam rate-limiter -- a
             hunter firing many checks still banks only one improvement per window.

        Args:
            skill_key (str): the skill the check exercised, e.g. "craft"/"hunting".
            outcome (dict): a world.skillcheck.skill_check result (needs the
                "success" bool). opposed_check callers pass the *winning side's
                own* skill_check dict (e.g. result["attacker"]), and only when
                the player actually won.
            meaningful (bool): False to opt a trivial call site out of gate 2.

        Returns:
            dict or None: the improve_skill_on_use summary (for felt-progress)
            when a tick fired, else None (gated out -- the common case, so
            callers MUST handle None).
        """
        # Gates 1 + 2: cheap booleans first, before touching the cooldown store.
        if not meaningful or not outcome.get("success"):
            return None

        # Gate 3: per-skill cooldown, namespaced so skills throttle
        # independently (improving craft doesn't block a hunting tick).
        cd_key = f"improve_{skill_key}"
        if not self.cooldowns.ready(cd_key):
            return None

        # Eligible. Apply the roll, then start the window *only if* a real tick
        # happened.
        #
        # ⚠️ SUPERSEDED (Stage 4.5, D.2). This used to read "a maxed skill
        # (rolled=False) can't grow, so it shouldn't burn a cooldown". There is
        # no maxed skill any more and `rolled` is always True on the non-None
        # path, so the second half of the condition below is now a shape check
        # rather than a signal -- kept because a dict arriving here without the
        # key means it did not come from the engine, and that is worth failing
        # on. The cooldown is in practice burned on every eligible attempt.
        # No await between ready-check and add -> no race (single-threaded
        # reactor), so check+set stays atomic.
        result = self.improve_skill_on_use(skill_key)
        if result and result["rolled"]:
            self.cooldowns.add(cd_key, self.improvement_cooldown)
            # Launch Minimum L2.2: a tick is an event; a gated attempt (None)
            # is not. `old`/`new` are the engine's own names for the skill %
            # before and after (usually equal: XP banks in grains), and `xp` is
            # what this tick banked, which is the number that always moves.
            activity_log.record(
                "improve",
                self,
                skill=skill_key,
                old=result["old"],
                new=result["new"],
                xp=result["xp_gained"],
            )
        return result

    def _improvement_feedback(self, result):
        """
        Render the player-facing feedback for one improvement result.

        Presentation layer for on-use skill growth: the improvement primitive
        (world/improvement.py) stays pure and silent; every call site that fires
        a tick routes its result dict through here and messages the return. One
        place for the copy across all THIRTEEN call sites (craft, repair, hunt-attack,
        hunt-harvest, disassemble, scribe -- P-6 -- First Aid, whose rule
        returns the result and whose command, `treat`, messages it: Healing
        HL-T9, HL-T10 -- surgery, whose rule returns it for `operate`:
        HL-T12 -- and the exchange's two and the wound test's one, whose
        answers wait in `fight.Exchange` and the door's answer until
        `fight._say` messages them: ML20, WN8, ML-T13b, ML-T15 -- the leap's
        defence, DR-T22 -- and the strike on a fish, FI-T15), and the single
        seam the threshold celebration composes onto. The count has been wrong
        here three times; if you add a fourteenth, this line is part of the
        change.

        THREE OUTCOMES, ONE SIGNAL EACH (Stage 4.5, C.2 then D.1)
        ---------------------------------------------------------
        This used to be a two-way gate: a tick either rolled (and then always
        gained at least Legend's +1, so it always had something to announce) or
        it did not. C.1 broke that equivalence. A tick now banks XP nearly every
        time and moves the percentage roughly once in dozens, so `rolled` and
        "something visible happened" have come apart:

            not rolled            -> ""                      (gated out only)
            rolled, delta == 0    -> the derived progress bar (the common case)
            rolled, delta > 0     -> "improves!" + any tier celebration

        C.2 filled the middle branch with a wordless practice line as a
        placeholder; D.1 replaced it with the bar the placeholder was standing in
        for. The bar is computed from `result["progress"]` on read and stored
        nowhere (P-1), and it carries no figure (P-8).

        WHY THE BAR IS NOT ALSO DRAWN ON A LEVELLING TICK (locked D-2)
        --------------------------------------------------------------
        One felt-progress signal per tick. On a levelling tick the strongest true
        thing to say is that the percentage moved, and the bar there would be the
        *new* point's bar -- near-empty, because a level-up resets the numerator
        (measured: 59 -> 60 yields `(0, 48, 0.0)`). Printing an empty bar directly
        under "improves!" reads as a demotion in the same breath as the praise.
        The alternative considered and rejected was drawing it full instead: that
        is a bar showing something other than `progress`, i.e. a second truth,
        which is the whole class of bug P-1 exists to prevent.

        Args:
            result (dict or None): the attempt_skill_improvement summary, or None
                when the attempt was gated out (the common case). Callers may pass
                it straight through -- no pre-check needed.

        Returns:
            str: the message to show the player, or "" when there's nothing to
                announce (the attempt was gated out). Callers guard with
                `if text:` before messaging.
        """
        # Gated out: nothing to say.
        #
        # ⚠️ D.2 note. Both this comment and the Returns line above used to name
        # a second silent case -- "a maxed skill whose tick didn't roll". There
        # is no maxed skill any more: `improve_skill_on_use` returns None or a
        # dict with rolled=True, and nothing else. The `rolled` half of the guard
        # below is therefore dead as a *signal* and kept only as a shape check;
        # if it ever fires, the dict came from somewhere that is not the engine.
        #
        # ⚠️ This comment used to read "A rolled tick always has delta >= 1
        # (Legend's +1 floor), so rolled=True is a sufficient gate." That was
        # true when the roll's gain went straight onto `.current`. After C.1 the
        # gain is XP and the percentage is derived, so rolled=True is NO LONGER
        # sufficient for the "improves!" line -- it is only sufficient for
        # "something happened at all". The delta check below is what replaced it.
        if not result or not result.get("rolled"):
            return ""

        # Re-fetch for the display label ("Crafting", not "craft"). The skill
        # existed when the tick fired; guard against a mid-command removal by
        # falling back to a title-cased key.
        skill = self.skills.get(result["skill_key"])
        label = skill.name if skill is not None else result["skill_key"].title()

        if not result.get("delta"):
            # Banked, but the percentage did not move -- the common case after
            # C.1, and the thing this branch exists to make legible.
            #
            # `improve_skill_on_use` returns "progress" on the one branch it
            # still has, so the bar has its input without a second read of the
            # XP store. (Until D.2 this sentence named "every branch including
            # the capped one"; the capped branch is gone.) The tuple is unpacked
            # rather than indexed so that a
            # change in its shape fails here loudly instead of drawing a wrong
            # bar quietly; `_earned`/`_needed` are deliberately unused, since
            # showing either of them would be the second progression figure P-8
            # rejects.
            _earned, _needed, fraction = result["progress"]
            return f"|y{label}|n  {render_progress_bar(fraction)}"

        lines = [f"Your {label} improves! (+{result['delta']}, now {result['new']}%)"]

        # Tier-celebration: fire only on the tick that actually crosses a
        # desc-tier boundary (a genuine named rank-up), never on the raw quarter
        # marks. Computed from the permanent old/new ints via tier_for (NOT
        # skill.desc(), which reads the buff-inflated .value), so a tool buff can
        # neither fake nor mask a crossing.
        #
        # It sits INSIDE the delta > 0 branch on purpose. It would be a harmless
        # no-op outside it -- old == new means the tiers match -- but structure
        # is a better guarantee than an argument. D.1 rewrote the branch above
        # it and this line was not touched, which is the guarantee paying out.
        # Crossings are strictly rarer after C.1, which is what makes this line
        # worth more, not less: it is now the rarest and therefore the most
        # meaningful thing this method can say.
        #
        # ⚠️ TWO SUPERSEDED VERSIONS OF THIS ARGUMENT, BOTH LEFT VISIBLE.
        #
        # It first read "improvement is monotonic (delta >= 1) and boundaries sit
        # >= 15 apart while a single tick gains at most 5". Both halves went stale
        # at C.1: delta is usually 0, and the "at most 5" is 5 XP rather than 5
        # percentage points.
        #
        # C.2 replaced it with "a single tick can now move at most ONE point, so
        # each boundary is crossed on exactly one tick". **That is false, and it
        # was falsified in-game during D.1's own protocol**: a tick took Craft
        # from 20 to 60 in one move. It held only under the unstated assumption
        # that `.current` has no writer but this method -- and the D.1 protocol
        # itself tells the tester to set `.current` by hand, which is the same
        # shape as C.1's F7 finding. When `.current` sits below what the stored
        # total buys, the level snaps up to the truth (P-1 working, not failing)
        # and delta is however many points that is.
        #
        # What actually holds, and it is all this line needs: the celebration
        # fires only when the tier CHANGES, and the level is monotonic, so a
        # given tier is announced at most once per character. A multi-point jump
        # therefore announces the tier landed in and says nothing about the ones
        # passed through -- `tier_for` reports where you stand, not where you
        # have been. That is deliberate and not a gap: intermediate tiers are
        # unreachable except through an out-of-band write.

        # descs is None on an un-migrated character -> tier_for returns "" -> skip.
        descs = skill.descs if skill is not None else None
        old_tier = tier_for(result["old"], descs)
        new_tier = tier_for(result["new"], descs)
        if new_tier and new_tier != old_tier:
            lines.append(f"Your {label} reaches a new tier: |y{new_tier}|n.")

        return "\n".join(lines)

    # --- Recipe knowledge (Stage 3, Component A) ---
    # A per-character set of *known* crafting recipes, stored as Tags under
    # KNOWN_RECIPE_CATEGORY (see module top for why tags beat an
    # AttributeProperty set). This is storage + query ONLY -- the gate that
    # turns "does this character know recipe X?" into a craft allow/deny lives
    # in Component B. B/C/D all read through these three helpers, so the
    # storage shape can change later without touching call sites.

    def knows_recipe(self, name):
        """
        Return True if this character has learned the recipe `name`.

        Args:
            name (str): the canonical recipe-registry name
                (MongooseCraftRecipe.name, e.g. "cloth" or "linen shirt"),
                NOT a prototype_key. Case is irrelevant -- the TagHandler
                lowercases keys on both write and read.

        Returns:
            bool: True if the recipe tag is present on this character.
        """
        return self.tags.has(name, category=KNOWN_RECIPE_CATEGORY)

    def learn_recipe(self, name):
        """
        Teach this character the recipe `name`, idempotently.

        We check knows_recipe() FIRST and only add the tag if it is new. That
        lets call sites (a `learn` command, reading a scroll) distinguish the
        two outcomes from the return value -- "You study the scroll and learn
        to weave cloth." vs. "You already know this." -- WITHOUT wasting the
        scroll / materials on a recipe the character already has.

        tags.add is itself idempotent at the DB level (a matching key+category
        is re-used, never duplicated), so the guard exists purely to produce
        the return signal, not to prevent duplicate rows.

        Args:
            name (str): canonical recipe-registry name (see knows_recipe).

        Returns:
            bool: True if newly learned this call, False if already known.

        Multiplayer note: this is a read-then-write on the tag set. Evennia's
        Twisted reactor is single-threaded and does not preempt a command
        mid-call, so two near-simultaneous learn attempts serialise safely;
        the worst case is the second seeing knows_recipe() True and returning
        False -- exactly the intended "already known" outcome.
        """
        if self.knows_recipe(name):
            return False
        self.tags.add(name, category=KNOWN_RECIPE_CATEGORY)
        return True

    def known_recipes(self):
        """
        Return the list of recipe names this character has learned.

        Returns:
            list[str]: canonical recipe names (lowercased by the TagHandler),
                always a list -- empty when nothing is known. Order is
                unspecified (tag/cache order); presentation-layer callers that
                need determinism should sort there.
        """
        return self.tags.get(category=KNOWN_RECIPE_CATEGORY, return_list=True)

    # --- Spell knowledge (Hearth Magic MH-T3, MHD6) ---
    # The same three for spells, under KNOWN_SPELL_CATEGORY. They are storage
    # and query alone: who may cast or pass one on is asked elsewhere, and the
    # skill comes by world.skill_base.ensure_common_magic.

    def knows_spell(self, name):
        """
        Return True if this character has learned the spell `name`.

        Args:
            name (str): a key of world.spells.SPELLS; case is irrelevant.

        Returns:
            bool: True if the spell's tag is present on this character.
        """
        return self.tags.has(name, category=KNOWN_SPELL_CATEGORY)

    def learn_spell(self, name):
        """
        Teach this character the spell `name`, idempotently, as `learn_recipe`
        does a recipe (and with its multiplayer note).

        Args:
            name (str): a key of world.spells.SPELLS; case is irrelevant.

        Returns:
            bool: True if newly learned this call, False if already known.
        """
        if self.knows_spell(name):
            return False
        self.tags.add(name, category=KNOWN_SPELL_CATEGORY)
        return True

    def known_spells(self):
        """
        Return the list of spells this character has learned.

        Returns:
            list[str]: their names in lower case, empty when none is known.
                Order is unspecified; who shows them sorts them.
        """
        return self.tags.get(category=KNOWN_SPELL_CATEGORY, return_list=True)

    def apply_health_damage(self, amount, *, location, source=None, made=None,
                            how=None, quiet_clock=False):
        """
        Single chokepoint for all HP loss. Puts `amount` on the body through
        `wounds.damage`, fires at_character_death() if the call's outcome
        says this blow kills (Wounds WN-T8, choice A: a won Resilience test
        at a vital Major Wound leaves the same damage as a lost one, so the
        stored body cannot answer), and returns its answer, as a
        creature's door does (Close Combat MLD8).

        Every damage source -- survival conditions now, combat later -- must
        route through here so death can never be bypassed, and so the future
        dying-state (H7.4) has exactly one place to hook.

        Args:
            amount (int): HP to remove. <= 0 is a no-op, so callers can pass a
                summed total without special-casing a zero-damage tick.
            location (str): where it lands -- `wounds.ALL`, `wounds.RANDOM` or
                a key of `body.LOCATIONS`. Keyword-only with no default (WO5):
                a damage source cannot leave out where it hits.
            source (Object | str | None): what dealt the damage; forwarded to
                at_character_death as `killer`. An object's is noted as the
                body's `wound_source` when the blow lands (DR-T4).
            made (dict | None): the attack roll's successful `skill_check`
                dict, which a Serious or Major Wound is tested against
                (p. 145). None for a source with no attack roll: no test
                (OQ-WN1).
            how (str | None): how the hurt was dealt -- `"shot"` for a
                shot's damage (Projectiles PJ-T1; PJ12, PJD15). Taken so
                the fight calls both kinds of body alike (MLD8), and not
                used: the `death` line names the cause, not the act
                (OQ-PJ7, PJ-T1's STOPP 0). The one shot that can kill a
                character is its own *Misfire*, which reads `character` as
                a fumbled blow on oneself does. Not checked: the words are
                the creature's module's, and a character imports none.
            quiet_clock (bool): True from a fight, which says
                `wounds.CLOCK_START` itself after the blow's own line
                (`fight._say_clock`): a wound whose clock starts now has
                `"clock_unsaid": True` in the answer, and the line is not
                said here. Not for a wound that lays the body out: the body
                then speaks of the blow alone, the blood before the dark.

        Raises:
            ValueError: for any other `location`, a `made` that is not a
                success, or a `made` with `wounds.ALL` -- before anything is
                written and whatever the amount (Wounds WN-T4, choice C;
                WN-T8, choice B).

        Returns:
            dict or None: the door's answer -- None if nothing was written,
                else `wounds.damage`'s {"dies", "wounds"} -- returned last,
                after the death or the wound's consequences and the push
                (MLD8). At a death it tells of the blow, not of the body: a
                wound in it may call for a clock that was never started, and
                the body has been restored at respawn.
        """
        # The door writes nothing for an amount <= 0, a body with no health,
        # or a body whose death is in progress (`ndb._dying`). That last is
        # defense-in-depth for future direct callers (combat); the summation
        # in the ticker is the primary double-death guard.
        outcome = wounds.damage(self, amount, location, made)
        if not outcome:
            return None
        # DR-T4 (DRD10 (2)): an object's blow that landed is noted as what
        # last wounded the body, by its cause's string and never the object,
        # before a death can read it; a string source ("survival") leaves it.
        if isinstance(source, DefaultObject):
            wounds.note_source(self, _cause_of(source, self))
        if outcome["dies"]:
            # The blow's answer, not a read of the body: what WN-T9 and
            # WN-T10 carry out (unconsciousness, the clock) is in the same
            # outcome.
            self.at_character_death(killer=source)
        else:
            # What the wound calls for. WN-T10: a Major Wound's clock; a vital
            # one survived is unconscious until the clock's deadline (choice
            # A). WN-T9: a wound's unconsciousness with a length (a vital
            # Serious Wound or a limb's Major Wound, lost).
            for wound in outcome["wounds"]:
                minutes = wound["minutes"]
                if wound["clock"]:
                    lays_out = wound["unconscious"] and not wounds.lies_senseless(self)
                    unsaid = (quiet_clock and not lays_out
                              and wound["location"] not in wounds.clocks_of(self))
                    deadline = wounds.start_clock(self, wound["location"], quiet=unsaid)
                    if unsaid:
                        wound["clock_unsaid"] = True
                    if minutes is None:
                        minutes = wounds.minutes_until(deadline)
                if wound["unconscious"] and minutes:
                    # A sleeper knocked out never woke (NI-T5).
                    sleep_rules.lose(self)
                    wounds.knock_out(self, wound["location"], minutes)
        # W4.2: after the death check, so a fatal blow sends the refilled
        # value (death also schedules all four).
        client_state.push(self, "char")
        # MLD8: last, so whoever reads the answer reads it with the death
        # or the wound already carried out.
        return outcome

    def _leave_coin_in(self, corpse):
        """
        Move the whole wallet into `corpse` as a `CoinPile` (DL2, DLD12).

        Two steps, and the coin leaves the character only in the second. The
        pile is made already stamped -- `owner` is the character's id, as the
        body's (DLD5), and `home` is the body's room, so a body deleted by any
        road leaves the pile on that floor (DLD2). Then the whole sum, read
        just before, is moved with `transfer_to()`, nothing between the read
        and the move. A wallet at 0 makes no pile and logs nothing: dying poor
        is no failure.

        Every failure leaves the wallet as it was -- the items' safe failure
        (DL7 (5)) -- and none may abort the death. A pile that cannot be made
        is logged. A transfer that is refused or raises has touched neither
        wallet (`world/currency.py`), so the pile is empty, and an empty pile
        is deleted without a Treasury (`CoinPile.at_object_delete`).

        Args:
            corpse (PlayerCorpse): the body just made, which holds the items.
        """
        amount = self.currency.value
        if not amount:
            return
        try:
            pile = create_object(
                # A path, as the corpse's: no import of the class here.
                "typeclasses.coin.CoinPile",
                location=corpse,
                home=corpse.location,
                attributes=[("owner", self.id)],
            )
        except Exception:
            logger.log_trace(
                f"at_character_death: CoinPile spawn failed for {self}; "
                f"{amount} copper retained on character."
            )
            return
        moved = False
        try:
            moved = self.currency.transfer_to(pile, amount, reason="death")
            if not moved:
                logger.log_err(
                    f"at_character_death: {amount} copper of {self} refused by "
                    f"the transfer to {pile.dbref} in {corpse.dbref}; coin "
                    f"retained on character."
                )
        except Exception:
            logger.log_trace(
                f"at_character_death: transfer of {amount} copper to "
                f"{pile.dbref} failed for {self}; coin retained on character."
            )
        if not moved:
            try:
                pile.delete()
            except Exception:
                logger.log_trace(
                    f"at_character_death: empty CoinPile {pile.dbref} in "
                    f"{corpse.dbref} could not be deleted."
                )

    def _record_death(self, killer):
        """
        Write this death's line in the activity log (DR13; DRD10 (1); DR-T4).

        `cause` is `_cause_of(killer)`; under `blood` the line always has
        `after`, what last wounded the body (`wounds.source_of`), None when
        nothing is kept. The room is `record`'s own, the body's location now:
        the caller writes the line before the relocation.
        """
        fields = {"cause": _cause_of(killer, self)}
        if fields["cause"] == BLOOD:
            fields["after"] = wounds.source_of(self)
        activity_log.record("death", self, **fields)

    def _tell_room_of_death(self, killer, had_lain=False):
        """
        Say this death to the room, the dead left out. A fatal blow has no
        line of its own (Close Combat ML5, MLD11), so this one stands for it.

        A body that lies already -- asleep, senseless, collapsed or brought down --
        does not sink to the ground. A wound's clock ("wound") has told the
        room itself (`wounds._clock_due`), and a body that is nowhere has no
        room to tell.

        Args:
            killer (Object | str | None): as `at_character_death`'s.
            had_lain (bool): whether the body lay asleep or collapsed when it
                died; the death has ended both by now.
        """
        if killer == "wound" or not self.location:
            return
        # At the call: see `_attacking`.
        from world import fight

        lying = had_lain or self.is_helpless() or fight.lies(self)
        line = wounds.CLOCK_OUT_ROOM if lying else wounds.DEATH_ROOM
        self.location.msg_contents(line, from_obj=self, exclude=self)

    def _get_respawn_location(self):
        """
        Resolve where this character respawns on death.

        Priority: per-character override (db.respawn_location), then a global
        default from settings (DEFAULT_RESPAWN_DBREF -- points at the GameGold
        temple once it's built), then the character's home, then current
        location as a last resort. Every step is guarded so a stale or missing
        dbref can never strand a dead player.
        """
        override = self.db.respawn_location
        if override:
            return override
        dbref = getattr(settings, "DEFAULT_RESPAWN_DBREF", None)
        if dbref:
            matches = search.search_object(dbref)
            if matches:
                return matches[0]
        return self.home or self.location

    def at_character_death(self, killer=None):
        """
        Consequence hook for a character hitting 0 HP.

        Not permadeath -- by decision, not by default: roadmap decision log,
        Death-consequence policy (i). This method is the mechanism that policy
        describes; the player-facing promise is in `world/death_contract.py`.

        Spawns a PlayerCorpse where the character fell, moves all non-soulbound
        inventory (worn items stripped first) into it, then the whole wallet as
        a `CoinPile` that the corpse holds (DL2), relocates the character to
        their respawn point, restores health/hunger/thirst, sets fatigue to
        Wearied with the awake clock at zero (S3.5), clears survival conditions,
        a collapse and the wet, applies a timed post-death weakness, and tells the
        player the contract: where the body lies, how long it keeps their
        belongings (owner-first for a grace window), that the weakness passes,
        and that rest mends the weariness. The room is told before the body is
        moved (`_tell_room_of_death`). The coin stays with the character
        when there is no corpse, or when the pile cannot be made or filled
        (DLD12; `_leave_coin_in`).

        This is the single consequence chokepoint (H7.1). In normal play H7.2's
        apply_health_damage is the only caller; the reentrancy guard below is
        defense-in-depth against a direct or duplicate call (e.g. two damage
        sources resolving in one tick) so one death never spawns two corpses.

        Args:
            killer (Object | str | None): whatever dealt the fatal blow; read
                into the `death` line's cause (DR-T4). Mechanically unused.
        """
        # Reentrancy guard. ndb (non-persistent) suffices: a death resolves
        # synchronously in one call, and a post-reload session can't be mid-death.
        # Unset ndb reads as None (falsy), so the first entry always proceeds.
        if self.ndb._dying:
            return
        self.ndb._dying = True
        try:
            # DR-T4 (DR13, DRD10 (1)): the `death` line first, after the guard
            # and before anything is moved or restored, so its room is where
            # the body fell and the gauges still stand where they stood.
            # Guarded as the steps below are: the log must never strand a
            # body at 0 HP.
            try:
                self._record_death(killer)
            except Exception:
                logger.log_trace(f"at_character_death: death line failed for {self}")
            # DR14 (Combat Close-out CO-T6): a death ends what every creature
            # knows of this body, so going back for the corpse meets a warning
            # (DR6 (3)) and not the wolf at once. `died` never raises; the
            # guard is the steps' own, a death must never stall here.
            try:
                from world import creature_turn
                creature_turn.died(self)
            except Exception:
                logger.log_trace(f"at_character_death: creatures could not forget {self}")
            # D7: end any timed action FIRST. The relocation below moves with
            # move_hooks=False, so at_pre_move -- the hook that normally does
            # this -- never runs, and a rest would otherwise keep ticking at the
            # respawn point. First, so an action's on_interrupt (a rest's "gets
            # up") never sees a half-moved body or an emptied inventory.
            # Not silenced (T13): the actor hears the action's interrupt_msg
            # just before "You have died.", which is true.
            # Guarded like the corpse spawn below: a failing interrupt must not
            # abort the death sequence and strand the character at 0 HP.
            # interrupt() empties the slot before it messages anyone, so the
            # slot is clear even when this logs.
            # A sleep and a collapse end here, and the room's line asks whether
            # the body lay: read first. They end before the interrupt and in
            # silence, for who dies asleep has not woken (NI-T4, NI-T5).
            had_lain = sleep_rules.is_asleep(self) or bool(self.db.collapsed)
            try:
                sleep_rules.lose(self)
                timed_actions.interrupt(self)
            except Exception:
                logger.log_trace(
                    f"at_character_death: timed-action interrupt failed for {self}"
                )

            # After the interrupt, so a rester gets up before it falls, and
            # before the body is moved: `$You()` is read while it is here.
            try:
                self._tell_room_of_death(killer, had_lain)
            except Exception:
                logger.log_trace(f"at_character_death: the room was not told of {self}")

            location = self.location

            # Spawn the corpse where they fell. A character with no location is
            # not in the world -- skip the corpse but still respawn/heal so we
            # can never strand them in a dead state.
            corpse = None
            if location:
                try:
                    corpse = create_object(
                        "typeclasses.corpse.PlayerCorpse",
                        # Named per reader by PlayerCorpse.get_display_name;
                        # the key names nobody (Names K3, NM-T11).
                        key="corpse",
                        aliases=["body"],
                        location=location,
                        attributes=[("owner", self.id)],
                    )
                except Exception:
                    # A failed corpse spawn must not abort respawn. Log and fall
                    # through: the player keeps their items rather than voiding
                    # them -- the safe failure for a player-driven economy.
                    logger.log_trace(
                        f"at_character_death: PlayerCorpse spawn failed for {self}"
                    )

            # Drop inventory into the corpse. list() snapshots contents because
            # we mutate it while iterating.
            if corpse:
                for obj in list(self.contents):
                    if obj.tags.has("soulbound"):
                        continue
                    try:
                        if obj.db.worn:
                            obj.remove(self, quiet=True)
                        # move_to returns False on failure WITHOUT raising, so a
                        # silent stranding would otherwise vanish from the loot. Log
                        # it and leave the item on the character (safe economic
                        # failure: they keep it rather than it disappearing).
                        if not obj.move_to(corpse, quiet=True, move_hooks=False):
                            logger.log_err(
                                f"at_character_death: {obj} (#{obj.id}) failed to "
                                f"move to corpse of {self}; item retained on character."
                            )
                    except Exception:
                        # One bad item must not abort the whole death sequence.
                        logger.log_trace(
                            f"at_character_death: failed to move {obj} to corpse"
                        )
                # The move above runs without hooks, so what has a decay record
                # still reads the pack's place: settle the body's contents, and
                # they read the room's pace from here (Food Decomposition FOD3;
                # FO-T3 STOPP 0, point 2). A fault is logged and stops no death.
                try:
                    decay.settle_carried(corpse)
                except Exception:
                    logger.log_trace(
                        f"at_character_death: settling the body of {self} failed"
                    )
                # Then the coin, as `help death` says it: everything carried
                # goes in, and so does the purse (DL2, DLD12, DLD13). With no
                # corpse this is never reached and the wallet stays, which is
                # what the no-body death line says.
                self._leave_coin_in(corpse)

            # Relocate to respawn. respawn_location gets its temple default in
            # H7.3; the fallback chain guarantees a valid destination today
            # (self.home always exists).
            destination = self._get_respawn_location()
            if destination:
                self.move_to(destination, quiet=True, move_hooks=False)
                # The relocation runs without hooks, so at_post_move does not
                # reset the pose (Names UP19, NM-T7): a body does not come
                # back from death still warming its hands.
                self.reset_pose()
                # DR3 (Dangerous Rooms DR-T15, DRD6): a body moved with no
                # hook calls the look itself (at the call; see at_post_puppet).
                from world import creature_turn
                creature_turn.look_about_soon(destination)

            # Restore vitals (decision 2: reset hunger/thirst -- fed and watered).
            # The body through the wound module (WN9; Wounds WN-T4).
            wounds.restore_at_respawn(self)
            for gauge_key in ("hunger", "thirst"):
                gauge = self.traits.get(gauge_key)
                if gauge:
                    gauge.current = gauge.max
            # S3.5 (SL12): not fresh, though -- death's chill is tiredness. The
            # body comes back Wearied whatever it died at, and its day starts
            # again, so the awake clock cannot roll on the tick after respawn.
            # Sleep mends it; the death message says so.
            fatigue = self.traits.get("fatigue")
            if fatigue:
                fatigue.current = fatigue_rules.RESPAWN_AT
            fatigue_rules.reset_clock(self)

            # Clear survival conditions now so the next tick doesn't flash
            # "Starving" on a freshly-fed character (the ticker would clear them
            # anyway once the gauge reads above min; this just avoids the lag).
            for condition_key in ("starving", "dehydrated"):
                self.buffs.remove(condition_key)
            # S3.4 (SL11): death ends a collapse; the interrupt above has done
            # it already for a body with a player.
            sleep_rules.release(self)
            # A fall's stamp outlives the move (BACKLOG *A body brought down and
            # killed gets up where it comes back*). Not before the room is told
            # of the death: that line asks whether the body lay.
            from world import fight
            fight.stand(self)
            # WTD11: it wakes under a roof, and dry; no line says so.
            wet.clear(self)

            # The contract line names the room the corpse is in, read from the
            # corpse itself, so it is never claimed when no corpse was made.
            # Sent BEFORE the debuff below: DeathWeakness.at_apply messages the
            # owner at once ("You claw back from the edge of death..."), and a
            # player must read that they died before they read that they came
            # back.
            self.msg(death_message(corpse.location if corpse else None))

            # Timed post-death debuff. remove-then-add guarantees a fresh single
            # stack with a fresh duration on re-death (buffs.add otherwise stacks).
            self.buffs.remove(DeathWeakness.key)
            self.buffs.add(DeathWeakness)
            # Wounds WN-T10 (choice B): a body that died with no player -- a
            # clock ran out after its player left -- becomes a statue where it
            # came back, without a line: it arrived without one.
            if not self.has_account:
                self.turn_to_stone(announce=False)
            # W4.2: the relocation above runs with move_hooks=False, so no
            # room hook pushed: the room where they fell (the body gone, the
            # corpse there) and the respawn room are pushed here, and the
            # character gets all four (health, hunger and thirst refilled,
            # fatigue set to Wearied, inventory emptied) -- on the next reactor
            # turn, like every hook site.
            # The short description goes first: the line that told of the death
            # made it a moment ago, with the wound and the wet it had then.
            self.sdesc.forget()
            client_state.push_soon(self, *client_state.DOMAINS)
            client_state.push_room_soon(location)
            client_state.push_room_soon(self.location)
        finally:
            # Always clear the guard, even on exception, so a later legitimate
            # death is never silently swallowed.
            self.ndb._dying = False

    def start_resting(self):
        """
        Begin resting: occupy the shared timed-action slot and schedule the
        first recovery tick (Epic A, TA1.3).

        Two refusals, in this order. The order follows T8's precedent for
        `work`: the gate about the action the player NAMED runs first.

        1. Rested as far as rest goes, at the ceiling of `sleep_rules.REST` or
           above it -- checked here, before the slot is touched, so a refused
           rest never occupies the slot and never has to give it back. A Fresh
           body is not tired; one at the ceiling is still winded, and is told
           that sleep is what is left (Sleep and Bedroll NID2). The gauge is
           asked and not the level's word: 61-79 is winded too, and may rest.
        2. "You are already <label>." -- written by `timed_actions.start()`
           itself (T2) when the slot holds anything, a chore included. Nothing
           is said here; `None` is the whole signal.

        Busy AND Fresh therefore answers "You are not tired.". Both are
        true; the one that wins is about the action the player asked for.

        Nobody hears "settles down" until `start()` has succeeded: those lines
        must never be sent for a rest that did not begin.

        The tick is the module-level `_rest_tick(char, marker)` (T10) -- the
        callback shape `_finish_task` already has. The room's "gets up" on an
        interrupt is `_announce_getting_up`, run by `interrupt()` as
        `on_interrupt`.
        """
        fatigue = self.traits.get("fatigue")
        if fatigue is None:
            return
        if fatigue.current > sleep_rules.REST.ceiling:
            self.msg(sleep_rules.NOT_TIRED)
            return
        if fatigue.current == sleep_rules.REST.ceiling:
            self.msg(sleep_rules.REST_NO_MORE)
            return
        marker = timed_actions.start(
            self,
            "rest",
            sleep_rules.seconds_a_point(sleep_rules.REST),
            _rest_tick,
            label="resting",
            interrupt_msg="You get up, interrupting your rest.",
            on_interrupt=_announce_getting_up,
        )
        if marker is None:
            return
        self.msg("You settle down to rest.")
        if self.location:
            self.location.msg_contents(
                "$You() settles down to rest.", from_obj=self, exclude=self
            )

    def stop_resting(self, reason="You stop resting."):
        """
        End a rest in progress. A no-op unless the slot holds a REST (T12).

        "Safe to call from anywhere" is the contract this method has always
        had, and the shared slot is what makes it need a guard: a bare
        `interrupt(self, reason)` ends whatever occupies the slot, so calling
        this while working would cancel the chore and tell the worker "You stop
        resting.". The key check keeps the method about rest.

        Everything past the guard is `timed_actions.interrupt()`: it empties the
        slot, sends `reason` -- which overrides the "You get up, interrupting
        your rest." recorded at start (T4) -- and runs `_announce_getting_up` for
        the room. The pending tick is not cancelled; it fires, `is_current()`
        finds its marker gone, and it stops without touching the gauge.

        Args:
            reason (str): what the actor is told.

        Returns:
            bool: True if a rest was ended, False if there was none.
        """
        record = timed_actions.is_busy(self)
        if record is None or record.key != "rest":
            return False
        return timed_actions.interrupt(self, reason)

    def collapse(self):
        """
        Fall where you stand (S3.4, SL11): the survival tick calls this when a
        Debilitated body fails its Difficult test.

        Whatever the slot held is interrupted (its own line first), the sleep
        of one that has fallen begins (`sleep_rules.fall`, Sleep and Bedroll
        NI-T4; `db.collapsed`, in `db`, so a reload or a relog does not wake
        anyone), and the body and the room are told -- first, so that the room
        reads the name of one who is awake yet (NI-T5). A body a wound keeps out
        lies already and does not fall.
        """
        if wounds.unconscious(self):
            return
        timed_actions.interrupt(self)
        self.msg(fatigue_rules.FALL)
        if self.location:
            self.location.msg_contents(
                fatigue_rules.FALL_ROOM, from_obj=self, exclude=self
            )
        sleep_rules.fall(self)

    def refuse_if_collapsed(self, line, sleeper_may=False):
        """
        Refuse what takes hands or feet to a body that has collapsed (S3.4,
        SL11), that a wound has knocked out (Wounds WN-T9; WN11) or that sleeps
        (Sleep and Bedroll NI-T6, NID4): one refusal, three causes, the gravest
        first. `tests/test_refused_alike.py` holds the list of who asks.

        A wound's unconsciousness is asked first: the body is told
        `wounds.OUT_COLD`, whatever `line` says, and nothing is armed -- its
        waking is its own stored time and no sleep's (§2's third choice), so
        this refusal leaves the timed-action slot as it was. Otherwise a
        collapse: says `line` and arms the sleep if it has lost its slot, or
        was never begun (lock H1; `sleep_rules.arm`). A sleeper is told
        `sleep_rules.ASLEEP`, whatever `line` says, and its slot is armed the
        same way. The commands call it first, before parsing anything.

        Args:
            line (str): what a collapsed body is told.
            sleeper_may (bool): whether an ordinary sleep refuses nothing:
                for `sleep`, `wake` and `stop`, which answer a sleeper
                themselves.

        Returns:
            bool: True when refused (the caller returns), False otherwise.
        """
        if wounds.unconscious(self):
            self.msg(wounds.OUT_COLD)
            return True
        if self.db.collapsed:
            self.msg(line)
        elif sleep_rules.is_asleep(self) and not sleeper_may:
            self.msg(sleep_rules.ASLEEP)
        else:
            return False
        sleep_rules.arm(self)
        return True

    def refuse_if_out_of_the_fight(self):
        """
        Refuse what a running Major Wound's clock forbids (ML14; Close
        Combat ML-T23): `attack`, `hunt`, `work` and `craft` ask it, after
        `refuse_if_collapsed`, so a body a wound keeps out hears
        `wounds.OUT_COLD` instead. `treat`, the walk and speech do not ask
        it (HL8). Arms nothing and leaves the slot as it was.

        Returns:
            bool: True when refused (the caller returns), False otherwise.
        """
        if not wounds.out_of_the_fight(self):
            return False
        self.msg(wounds.BLEEDING_TOO_FAST)
        return True

    def at_pre_move(self, destination, move_type="move", **kwargs):
        """
        Refuse the walk of a body that has collapsed (S3.4), lies senseless or
        sleeps (NI-T6); otherwise interrupt whatever
        timed action is in progress, and allow the move.

        One line for every timed action there is or will be (Epic A, D1). The
        hook knows that something was interrupted, never what: the sentence the
        player sees is the `interrupt_msg` the action recorded at start ("You
        break off what you were doing." for a chore, "You get up, interrupting
        your rest." for a rest), and a rest's `on_interrupt` tells the room
        "<name> gets up.". A new timed action joins by passing its own messages
        to `start()`; it does not edit this method.

        `interrupt()` is a silent no-op on an empty slot, so an idle character
        who moves is not messaged and pays for nothing.

        Clearing the slot is what cancels the action. The pending delay still
        fires on schedule, `claim()` (work) or `is_current()` (rest) finds the
        marker gone, and the callback returns without effect.

        This hook does not run for `move_to(..., move_hooks=False)` or a direct
        `location =` assignment. Death relocates with `move_hooks=False`, which
        is why `at_character_death()` calls `interrupt()` itself (D7).

        A body that lies on the ground does not walk out of the room (DR10
        (4); Dangerous Rooms DR-T20): after the collapse's refusal, a
        traverse is refused with `fight.STILL_DOWN`, before any free blow
        and before the interrupt; a teleport, a bare `move` and death's
        `move_hooks=False` go through.

        A collapsed body cannot walk (S3.4, SL11): an exit's move
        (`move_type="traverse"`) is refused BEFORE the interrupt, so the
        collapse's sleep in the slot runs on. Only the walk is refused
        (lock A1, OQ-S2): `teleport` (staff `@tel`, `home`, a deleted room),
        a bare `move` and `move_hooks=False` paths go through. The exit's own
        *You cannot go there.* is silenced for a collapsed body
        (`Exit.at_failed_traverse`, lock B1). A body a wound has knocked out
        is refused the same walk through the same refusal (Wounds WN-T9), and
        so is a sleeper, before any attacker is given its free blow (NI-T6).

        Leaving under attack (SR3, Close Combat ML-T24): after the collapse's
        refusal and before the interrupt, a traverse gives every attacker
        one free exchange (`fight.disengage`); a body they fell -- dead,
        senseless, collapsed, or laid on the ground (DR10 (4); DR-T26b) --
        does not go, and says nothing more. A body whose clock runs walks
        (ML14, HL8), so no refusal is added.
        """
        # At the call: `world.fight` imports `world.names`, which imports this
        # module's `capital`, so a module-level import is a cycle whenever
        # this module loads first (the server's order).
        from world import fight

        if move_type == "traverse" and self.refuse_if_collapsed(fatigue_rules.CANNOT_MOVE):
            return False
        if move_type == "traverse" and fight.lies(self):
            self.msg(fight.STILL_DOWN)
            return False
        if move_type == "traverse" and not fight.disengage(self):
            return False
        timed_actions.interrupt(self)
        return super().at_pre_move(destination, move_type=move_type, **kwargs)

    def announce_move_from(self, destination, msg=None, mapping=None, move_type="move", **kwargs):
        """
        Tell the room left behind, naming the mover as each reader knows them
        (Names NM-T10 lock 1 A): Evennia's line with `$You()` for `{object}`.

        A `msg` given by the caller is kept as given.
        """
        super().announce_move_from(
            destination, msg=msg or MOVE_FROM, mapping=mapping, move_type=move_type, **kwargs
        )

    def announce_move_to(self, source_location, msg=None, mapping=None, move_type="move", **kwargs):
        """
        Tell the room entered, naming the mover as each reader knows them
        (Names NM-T10 lock 1 A).

        Evennia ignores `msg` when there is no `source_location`
        (objects.py:2388-2394) and says *{object} arrives to {destination}.*
        A character comes from nowhere only by `quiet=True` moves (arrival,
        death), which send no line, so that branch is not reached here.
        """
        super().announce_move_to(
            source_location, msg=msg or MOVE_TO, mapping=mapping, move_type=move_type, **kwargs
        )

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        Look around, then charge a step taken while overloaded (W3.2).

        The look is `world.room_text.room_look` (webclient W5.4, WC4): the
        room's description and its lists as two messages. This hook does not
        call super(): above Character only DefaultCharacter and
        DefaultObject define it (tests/test_room_look.py TestHookMro), and
        DefaultCharacter's is nothing but the one-message look
        (objects.py:3230-3236), DefaultObject's is `pass`. Its view check is
        kept; a missing location sends nothing instead of raising.

        Legend halves an overloaded character's Movement (core p.86); here
        every room entered through an exit costs `OVERLOAD_MOVE_FATIGUE`
        fatigue while the band is OVERLOADED or CEILING (WD3, Q4). The cost is
        flat and read live: no buff, no rate multiplier, nothing stored.

        Only walking costs (Q1). An exit moves with `move_type="traverse"`
        (Evennia `objects.py:3734`); `home` and `@tel` use `"teleport"`, and a
        script's bare `move_to` defaults to `"move"` -- neither pays. Death
        relocates with `move_hooks=False`, so this hook never runs for it.

        The gauge clamps at its `min` (Q5): a step at 0 leaves 0; the
        consequence of 0 is the tick's collapse test (S3.4).

        The survival warning is checked on both sides of the drain. The check
        before sets the baseline in `ndb.survival_buckets` -- empty after a
        reload until the next tick, up to 600 s away -- and never warns,
        since only the ticker lowers a gauge and it checks right after. The
        check after warns once if the step crossed into a worse bucket (Q2,
        tightened in session 6). No message of its own: the warning and the
        `inventory` line say what happened and why.

        The panel's `survival` is asked for at every step, however it was
        made, since another room is another warmth (Cold and Heat THD8).
        `push_soon` never raises, and builds the snapshot when this hook is
        done, so an overloaded step's fatigue rides in the same frame. No line
        tells of the cold here (KP1), and a statue has no panel.

        The gauge is read with `traits.get()` and skipped if absent, as the
        ticker does: an exception here would make `move_to` return False after
        the move has happened (`objects.py:1331`), and the exit would tell a
        character who did move "You cannot go there."
        """
        # RO-T7: why there was no place under a shelter is told anew after a
        # walk (`typeclasses/shelter.py`, `seek`).
        self.ndb.left_out_told = None
        # Names UP19, NM14 (NM-T7): a pose is left at the door, before the
        # look so the room lists read the arrival as *is here.*
        self.reset_pose()
        if self.location is not None and self.location.access(self, "view"):
            room_text.room_look(self, self.location)
        if self.has_account:
            client_state.push_soon(self, "survival")
        if move_type != "traverse":
            return
        if self.encumbrance_state == encumbrance.FREE:
            return
        fatigue = self.traits.get("fatigue")
        if fatigue is None:
            return
        survival_ticker._check_survival_warnings(self)   # baseline (reload)
        fatigue.current -= encumbrance.OVERLOAD_MOVE_FATIGUE
        survival_ticker._check_survival_warnings(self)

    def at_pre_object_receive(self, arriving_object, source_location, **kwargs):
        """
        Refuse anything that would put this character above the ceiling (W2.1).

        The ceiling is OVERLOAD_FACTOR x the limit (WD2). The sum after the
        move comes from the reader (`encumbrance.enc_after_receiving`), never
        from arithmetic here: the twenty-to-one rule, a container's contents
        and an item already carried are the reader's business.

        `move_to` asks this hook before every move into the character
        (`get`, `give`, `get ... from`, and the five product sites through
        `receive_or_set_down`, W5.1), passes `move_type` and its other
        `kwargs` on, and logs and refuses if the hook raises -- so there is no
        `try/except` here. It does not run for a direct `location =`
        assignment or `move_hooks=False`; barter moves by assignment and is
        checked before the swap instead (`world/barter.py`, W5.1 Q5).

        On a refusal the character is told; a giving character is told too,
        since `CmdGive` prints only its generic line. The refusal also sets
        `ndb._enc_refused`, which `CmdGet` (commands/inventory_commands.py)
        reads to drop the contrib's own "This can't be picked up." -- one
        refusal, one sentence (W2.2 Q3). With `enc_quiet=True` in `kwargs`
        the hook refuses all the same but says nothing and sets no flag:
        `receive_or_set_down`'s caller sends the one line (W5.1 Q2).

        Returns:
            bool: False refuses the move; the object stays where it was.
        """
        if not super().at_pre_object_receive(arriving_object, source_location, **kwargs):
            return False
        ceiling = encumbrance.OVERLOAD_FACTOR * encumbrance.enc_limit(self)
        if encumbrance.enc_after_receiving(self, arriving_object) > ceiling:
            if kwargs.get("enc_quiet"):
                return False
            self.msg("You cannot carry any more.")
            self.ndb._enc_refused = True
            if (
                source_location is not None
                and source_location != self
                and inherits_from(source_location, _CHARACTER_PATH)
            ):
                source_location.msg(
                    f"{self.get_display_name(source_location)} cannot carry any more."
                )
            return False
        return True

    def at_object_leave(self, moved_obj, target_location, move_type="move", **kwargs):
        """
        Announce leaving the overloaded band (W2.2).

        `move_to` calls this before `moved_obj` moves (objects.py:1290), so
        *before* is the current sum and *after* is the reader's sum with the
        object at `target_location` (`encumbrance.enc_without`) -- never
        `carried_enc - item_enc`, which misses the twentieth item at `enc` 0.
        `move_to(None)` returns before any hook (objects.py:1244), so
        `target_location` is never None here.

        Args:
            moved_obj (Object): the object leaving this character.
            target_location (Object): where it is going.
            move_type (str): passed on to `super()`.
            **kwargs: passed on to `super()`.
        """
        super().at_object_leave(moved_obj, target_location, move_type=move_type, **kwargs)
        before = encumbrance.carried_enc(self)
        after = encumbrance.enc_without(self, moved_obj, target_location)
        self._announce_enc_crossing(before, after)
        # W4.2: every change of `carried`, not only a band crossing (WC1:
        # `inventory` prints carried/limit). Soon: the object has not moved
        # yet, and the snapshot is built once it has.
        client_state.push_soon(self, "char")

    def at_object_receive(self, moved_obj, source_location, move_type="move", **kwargs):
        """
        Announce entering the overloaded band (W2.2).

        `move_to` calls this after `moved_obj` has arrived (objects.py:1322),
        so *before* is the reader's sum with the object back at
        `source_location` (`encumbrance.enc_without`) and *after* is the
        current sum. `create_object(location=self)` calls it too, with
        `source_location` None and before the new object's Attributes are set
        (objects.py:1975): the newcomer weighs 0 at that moment, so only the
        twentieth item at `enc` 0 can cross there.

        Args:
            moved_obj (Object): the object that arrived.
            source_location (Object or None): where it came from.
            move_type (str): passed on to `super()`.
            **kwargs: passed on to `super()`.
        """
        super().at_object_receive(moved_obj, source_location, move_type=move_type, **kwargs)
        before = encumbrance.enc_without(self, moved_obj, source_location)
        after = encumbrance.carried_enc(self)
        self._announce_enc_crossing(before, after)
        # W4.2: soon, like the leave hook -- and because `create_object`
        # calls this before the new object's Attributes (its `enc`) are set.
        client_state.push_soon(self, "char")

    def _announce_enc_crossing(self, before, after):
        """
        Tell the character when `before` and `after` sit on different sides of
        the limit (W2.2 Q2). OVERLOADED <-> CEILING is no crossing: W3 prices
        `!= FREE`, and no `move_to` enters CEILING (W2.1). Both sums go
        through the reader's band rule (`encumbrance.band`) against one read
        of the limit.

        No `try/except`, as in `at_pre_object_receive`: if the leave hook
        raises, `move_to` logs and refuses the move (objects.py:1291); the
        receive hook makes the reads `at_pre_object_receive` has just made,
        without error, for the same `move_to`.
        """
        limit = encumbrance.enc_limit(self)
        was_free = encumbrance.band(before, limit) == encumbrance.FREE
        now_free = encumbrance.band(after, limit) == encumbrance.FREE
        if was_free == now_free:
            return
        self.msg("You are no longer overloaded." if now_free else "You are overloaded.")

    def receive_or_set_down(self, objs):
        """
        Put new objects in this character's hands, or at its feet (W5.1 Q1).

        The one way a product reaches its maker: craft, forage, harvest,
        inscribe and scribe all call this, and none writes a fallback of its
        own. Each object goes through `move_to`, so the ceiling hook runs
        (W2.1) and a delivery that crosses the limit is announced (W2.2).
        `enc_quiet=True` keeps a refusal silent (Q2): the caller sends one
        line, after its own result line, from `set_down_message`.

        A refused object is moved to `self.location`. With no location (Q6),
        or a location that refuses it, the character keeps it after all,
        hooks off, and a warning is logged: a load above the ceiling in a
        case that should not occur beats a product at `location` None.

        Products arrive one at a time and in order, so a batch that fills the
        character part-way lands as "the first ones held, the rest set down",
        with the twenty-to-one rule read afresh for each.

        Args:
            objs (iterable of Object): new objects, normally at `location`
                None (spawned) -- never in this character already.

        Returns:
            list: the objects set down, in order; empty when all were taken.
        """
        set_down = []
        for obj in objs:
            if obj.move_to(self, quiet=True, enc_quiet=True):
                continue
            if self.location is not None and obj.move_to(self.location, quiet=True):
                set_down.append(obj)
                continue
            logger.log_warn(
                f"receive_or_set_down: {obj.key}(#{obj.id}) refused by "
                f"{self.key}(#{self.id}) with nowhere to set it down "
                f"(location {self.location!r}); kept above the ceiling."
            )
            obj.move_to(self, quiet=True, move_hooks=False)
        return set_down

    def set_down_message(self, objs):
        """
        The one line for what `receive_or_set_down` set down (W5.1 Q2).

        One object is named; several are counted, so a command's own line
        ("You harvest 6 ...") stays true and this one says how many of them
        did not stay in hand.

        Args:
            objs (list): what `receive_or_set_down` returned; not empty.

        Returns:
            str
        """
        if len(objs) == 1:
            return f"You cannot carry the {objs[0].get_display_name(self)}; you set it down."
        return f"You cannot carry {len(objs)} of them; you set them down."


# --- Rest callbacks (Epic A, TA1.3) -------------------------------------------
# Module level, not methods (T10). `timed_actions.start()` invokes its callback
# as `callback(char, *args, marker)` (T1), so a bound method would receive the
# character twice. This is the shape `_finish_task` (work) already has and
# `_complete_craft` (craft, TA2.1) will have: one callback shape for every timed
# action, each directly callable from a test without a running reactor.


def _rest_tick(char, marker):
    """
    One recovery step of a rest. Reschedules itself while the rest continues.

    A step is one point, and its length follows from `sleep_rules.REST`, the
    book's light activity (Sleep and Bedroll NID2): every 15 real seconds, to
    the top of Winded. The awake clock is left alone; only sleep turns it back.

    Three ways out, and who empties the slot in each:

    - **Not current** -- a stale marker, an emptied slot, a deleted or an
      unpuppeted character. `is_current()` refuses. It clears the slot only for
      the unpuppeted body (T3); a stale tick must not clear anything, because
      the slot may now hold a newer rest or a chore that is none of its
      business.
    - **The rest ends here** -- at its ceiling, or no fatigue gauge at all. This
      function empties the slot with `claim()` (T11), as the first statement of
      the branch: before any message, so a `msg()` that raises cannot leave the
      character resting forever. `claim()` cannot be refused at that point --
      `is_current()` said yes in this same synchronous call, and the reactor is
      single-threaded -- so its return value is not consulted.
    - **Otherwise** -- reschedule with `delay(..., marker)` directly. Not via
      `start()`: the slot is occupied by this very rest, so `start()` would
      refuse it.

    Args:
        char (Character): the resting character.
        marker (object): the identity token `start()` minted for this rest.
    """
    if not timed_actions.is_current(char, marker):
        return
    fatigue = char.traits.get("fatigue")
    if fatigue is None:
        timed_actions.claim(char, marker)
        return
    row = sleep_rules.REST
    fatigue_rules.recover(char, 1, row.ceiling)
    client_state.push(char, "survival")   # W4.2
    if fatigue.current >= row.ceiling:
        timed_actions.claim(char, marker)
        char.msg(sleep_rules.REST_DONE)
        if char.location:
            char.location.msg_contents(
                sleep_rules.REST_DONE_ROOM, from_obj=char, exclude=char
            )
        return
    delay(sleep_rules.seconds_a_point(row), _rest_tick, char, marker)   # reschedule


def _announce_getting_up(char):
    """
    The room's half of an interrupted rest: `on_interrupt` for "rest".

    `timed_actions.interrupt()` runs this after the actor's own message, and
    only for a puppeted character -- under statue logout nobody is there to be
    seen getting up. Module level rather than a lambda in `start_resting()` so
    a test can assert identity on it and a traceback names it.
    """
    if char.location:
        char.location.msg_contents("$You() gets up.", from_obj=char, exclude=char)

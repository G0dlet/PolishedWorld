"""
Knowledge-aware crafting commands (Stage 3, Component B.2).

CmdCraftGated overrides the contrib's stock `craft` so an advanced recipe the
caller has not learned is rejected *before* the command hunts the inventory for
ingredients -- a kinder UX than letting them gather materials for a recipe they
cannot make. This is polish only: the authoritative enforcement lives in
MongooseCraftRecipe.pre_craft (Component B.1), which blocks every code path that
reaches craft() (this command, barter-craft, scripts), so if this early reject
is ever bypassed the backstop still consumes nothing.
"""

# Stdlib time, NOT world/gametime_utils: the teach-offer window (H.1) is a
# real-time window, like every cooldown in this module. gametime_utils is the
# source of truth for *in-game* time -- world processes that tick on their own
# (node regen, corpse decay, seasons) -- whereas this measures how long a human
# player has to answer. The cooldowns contrib itself is hardcoded to time.time(),
# so mixing clocks here would put TEACH_TIMEOUT and TEACH_COOLDOWN in different
# units and quietly make their documented invariant false.
import time

from evennia import Command
from evennia.contrib.game_systems.crafting.crafting import (
    CmdCraft,
    CraftingError,
    CraftingValidationError,
    _load_recipes,
    _RECIPE_CLASSES,
    craft,
)

from world.skillcheck import skill_check
from evennia.prototypes.spawner import spawn
from evennia.utils import logger

from world.knowledge import _can_transmit, meets_floor, render_recipe_detail, routine_for
from world.recipe_mastery import (
    DISCIPLINES,
    MASTERY_CAP,
    MASTERY_STEP_SIZE,
    MASTERY_TITLES,
)
from world import activity_log, client_state, fatigue, knowledge, names, timed_actions

# Real-time seconds between reverse-engineering attempts (Component E.2). A
# conservative dev value: the disassemble roll is already destructive (the item
# is consumed win or lose), so this only paces the *attempts*, keeping the item
# channel from undercutting the paid scroll/teach channels. Tune once playtesting
# shows the real cadence -> docs/BACKLOG.md.
DISASSEMBLE_COOLDOWN = 300

# Real-time seconds between inscribe attempts (Component F.1). Conservative dev
# value; the material cost (a bolt of cloth) is the real economic throttle, so
# this only stops scroll-spam. Tune once playtesting shows the cadence ->
# docs/BACKLOG.md.
INSCRIBE_COOLDOWN = 60

# crafting_material tag-key consumed as the scroll's writing surface. MVP reuse
# of the existing (EXISTS) cloth material -- a woven/linen scroll -- rather than a
# new hide-derived parchment primitive, which would pull in the unbuilt tanning
# chain (leather is DECISION-status). Parchment deferred -> docs/BACKLOG.md.
INSCRIBE_MATERIAL_TAG = "cloth"

# --- Component G.2: book scribing -------------------------------------------

# Real-time seconds between scribe attempts (Component G.2). Conservative dev
# value: double INSCRIBE_COOLDOWN, since a book is the bulk, higher-value channel
# and should not be spun out as fast as a one-use scroll. The material cost
# (cloth x2 + twine) is the real economic throttle; this only stops book-spam.
# Tune once playtesting shows the cadence -> docs/BACKLOG.md.
SCRIBE_COOLDOWN = 120

# crafting_material tag-keys consumed to bind a book (Component G.2). Duplicates
# encode quantity, the same flat-list convention MongooseCraftRecipe.consumable_tags
# uses: two bolts of cloth for the pages, one length of twine to bind them. MVP
# reuse of EXISTS materials -- a hide-derived parchment/leather cover was the
# decomposition's first shape but pulls in the unbuilt tanning chain (leather is
# DECISION-status, parchment BLOCKED), so it is deferred -> docs/BACKLOG.md.
SCRIBE_MATERIAL_TAGS = ["cloth", "cloth", "twine"]

# Human-readable "2x cloth, 1x twine" for the shortfall message, computed once
# from SCRIBE_MATERIAL_TAGS so the message can never drift from the real cost.
# dict.fromkeys preserves first-seen order and de-dupes; .count gives the qty.
_SCRIBE_MATERIAL_NEEDED = ", ".join(
    f"{SCRIBE_MATERIAL_TAGS.count(t)}x {t}" for t in dict.fromkeys(SCRIBE_MATERIAL_TAGS)
)

# Flat permanent-Craft floor to scribe a BOOK, ON TOP of the per-recipe
# _can_transmit gate (Component G.2). A book is the bulk, durable knowledge-carrier,
# so authoring one asks a "professional" standing (Legend p.72-73, professional >=
# 50%) in addition to mastering each recipe it holds. Read as permanent .current,
# NOT effective .value: a fleeting buff must not confer the standing to author a
# lasting book. (_can_transmit read .current the same way until M3.1; it now
# reads completed crafts.) Tune -> docs/BACKLOG.md.
SCRIBE_MIN_CRAFT = 50

# Result-tier -> book START-condition (Component G.2). Mirrors the craft pipeline's
# QUALITY_BY_TIER shape (world/crafting_base.py) -- a critical adds crit_score on
# top -- but tuned as a WEAR axis, not item quality: success sits at 80 (not 100)
# so a critical's superior binding (100 + crit_score, the only tier reaching
# pristine-or-above) is a visible reward that buys extra studies before the book
# crumbles. The four values map cleanly onto DurableObject's condition colour bands
# (green > 66, yellow 33-66, red < 33), so `look` reads the binding quality at a
# glance. Tuning -> docs/BACKLOG.md.
SCRIBE_CONDITION_BY_TIER = {"critical": 100, "success": 80, "failure": 50, "fumble": 25}

# Per-tier flavour for a completed scribe, echoing how well the binding went (which
# is exactly what the start-condition encodes). Mirrors crafting_base's
# RESULT_MESSAGES in spirit -- feedback the player can feel.
SCRIBE_TIER_FLAVOUR = {
    "critical": "The binding is superb -- it will bear many readings.",
    "success": "It is soundly bound.",
    "failure": "The binding is rough; it will not last many readings.",
    "fumble": "The binding is shoddy -- it may barely survive a reading or two.",
}

# Wear points a single study spends from a book's condition (Component G.3). Flat
# per-lesson cost: the book's start-condition (set by scribe's roll) decides HOW
# MANY readers it can teach, and each study chips a fixed amount off. At 20, a
# soundly-bound book (success, condition 80) teaches 4 readers, a rough one
# (failure, 50) teaches 3, a shoddy one (fumble, 25) teaches 2, and a superior one
# (critical, 100+) teaches 5+ -- always more than a scroll's single reader, scaling
# with the binding quality. Conservative dev value (start stingy, loosen if
# playtest wants wider spread); tune -> docs/BACKLOG.md.
BOOK_WEAR_PER_STUDY = 20

# --- Component H.1: live teaching -------------------------------------------

# Real-time seconds a pending `teach` offer stays answerable (Component H.1).
# Short on purpose: an offer is a person standing in front of you saying "want me
# to show you?", not a contract. Deliberately in the same ballpark as the barter
# contrib's TRADE_TIMEOUT invite window, which is the same kind of two-party
# handshake. Tune -> docs/BACKLOG.md.
TEACH_TIMEOUT = 60

# Real-time seconds between teaching OFFERS (Component H.1). Teaching is free --
# no material, no roll -- so the cooldown is the whole economic and social
# throttle, and it is spent when the offer is SENT rather than when the lesson
# completes: an unsolicited offer is the only thing `teach` can push at an
# unwilling stranger, so that is what has to be rate-limited.
#
# INVARIANT: TEACH_COOLDOWN >= TEACH_TIMEOUT. That is what makes "one student at
# a time" (the MVP lock) structural rather than bookkeeping -- an old offer has
# always lapsed before a teacher may make a new one, so there is never more than
# one live offer per teacher and no second copy of the state to keep in sync.
# Preserve this relationship when tuning. Matches SCRIBE_COOLDOWN's cadence: a
# lesson is the bulk-transfer channel's live sibling. Tune -> docs/BACKLOG.md.
TEACH_COOLDOWN = 120

# `learn` on a thing with no writing on it (Hearth Magic MH-T4, MHD8), a
# crafted one or a stone. Not "nothing to learn from that", which a blank
# scroll is told: a garment can teach, to whoever takes it apart.
NOTHING_WRITTEN = "There's nothing written there to learn from."
# `learn` from a teacher who sleeps, has collapsed or lies senseless.
NO_STATE_TO_TEACH = "{Teacher} is in no state to teach."


def _resolve_recipe(name):
    """
    Resolve a recipe *class* from a (lowercased) name the same way the contrib's
    module-level craft() does: exact key, else a unique `startswith`, else a
    unique substring `in` match. Returns the class or None (no instantiation --
    requires_knowledge and name are class attributes).

    For `craft` and `recipes`, which are about recipes alone. What can be
    taught, written down or learned is `knowledge.look_up`'s, by the same rule
    (`match_name`; Hearth Magic MH-T4).

    NOTE: the rule is a copy of the contrib's matcher, which exposes no public
    resolver. pre_craft (B.1) is the real backstop if this drifts; logged in
    docs/BACKLOG.md to consolidate once/if the contrib stabilises one.
    """
    return _RECIPE_CLASSES.get(knowledge.match_name(name, knowledge.recipe_names()))


class CmdCraftGated(CmdCraft):
    """
    Craft an item using ingredients and tools.

    Usage:
      craft <recipe> from <ingredient>, ... [using <tool>, ...]
      craft <roast>

    A roast needs a lit fire where you stand. Name no ingredient, and the
    oldest meat or fish of its kind that is still good goes over the fire.

    Crafting takes time. You set to work at once and the item is made when
    you finish; nothing is used up until then. Moving away stops the work,
    and your materials are left as they were.

    Crafting, working and resting each take time, and you can only be
    doing one of them at once.

    Attempting an advanced recipe you have not learned is refused at once --
    before the command searches your inventory for ingredients you would never
    get to use.

    A recipe well above its skill floor is routine for you: you still make it,
    your tools still wear, it still counts towards mastery, but it no longer
    improves your Craft. The hardest recipes known to the world always do.
    `recipes` marks routine recipes; `recipes <name>` says whether one still
    teaches you.
    """

    # key/locks are inherited from CmdCraft. func() is the START half of
    # a timed craft (Epic A, TA2.1); the COMPLETION half is the module-level
    # _complete_craft below, which runs the contrib's own func().

    # True when the player named no ingredient and the recipe chooses its own
    # (`MongooseCraftRecipe.choose_inputs`; Food FO-T11). Set by parse().
    chooses = False

    def parse(self):
        """
        The contrib's parse, and one form it does not have: a recipe alone,
        for a recipe that chooses its own ingredients. The contrib reads a
        name only with *from* or *using* after it, so for any other recipe
        `craft <recipe>` stays what it was: no recipe, and the usage line.
        """
        super().parse()
        if any(self.ingredients):
            return
        name = self.recipe or self.args
        cls = _resolve_recipe(name) if name else None
        if cls is not None and cls.choose_inputs(self.caller) is not None:
            self.recipe = name
            self.chooses = True

    def func(self):
        """
        Start a timed craft.

        Every check in here is a courtesy (D5): it refuses early what the
        contrib would refuse anyway, and it touches no state. What counts is
        the contrib's own pass at completion, which searches the inventory
        again, runs every gate again, rolls and consumes -- all in one tick.
        Nothing read here decides anything there.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        # 1. Which recipe. parse() (inherited) has populated self.recipe,
        # lowercased, and _resolve_recipe matches it the way contrib craft()
        # will, against the same registry -- so the class found here is the
        # class that runs at completion, and its craft_duration is the right
        # wait. When nothing resolves (no arguments, neither "from" nor
        # "using", an unknown or ambiguous name) there is nothing to time:
        # the contrib answers at once, in its own words, and nothing is
        # scheduled. Before TA2.1 an unresolved name also went straight to
        # super().func(), so what the player sees here is unchanged.
        cls = _resolve_recipe(self.recipe) if self.recipe else None
        if cls is None:
            super().func()
            return

        # 2. Knowledge early-reject (Stage 3, B.2) -- unchanged, and still
        # BEFORE the inventory search: that is its whole point. If caller lacks
        # the knows_recipe helper (never true for a puppeted Character, but the
        # guard mirrors B.1's defensiveness), we fall through and let pre_craft
        # be the backstop rather than second-guessing here.
        if (
            getattr(cls, "requires_knowledge", False)
            and getattr(caller, "knows_recipe", None)
            and not caller.knows_recipe(cls.name)
        ):
            caller.msg("You don't know how to make that.")
            return

        # 3. Would the contrib accept these inputs right now? If not, it has
        # already said why, in the words completion would have used.
        if not self._inputs_pass(cls):
            return

        # 4. The busy gate and the scheduling are ONE call (T2): start() refuses
        # an occupied slot, says "You are already <label>." itself and returns
        # None. The courtesy checks run first, as work's cooldown gate does
        # (T8): busy AND naming bad inputs is answered about the inputs. Both
        # answers are true; the one that wins is about the craft the player
        # actually named.
        #
        # `self` is handed over as the callback's argument (D6). cmdhandler
        # copies the command per dispatch (retain_instance is False), so this
        # instance and its parse() state belong to this one craft.
        #
        # No on_interrupt. Moving, dying and `stop` interrupt a craft:
        # at_pre_move, at_character_death and CmdStop (ML19) call interrupt(),
        # and stop_resting() leaves anything but a rest alone (T12). A move
        # shows the room the crafter leaving, and the start line never told
        # the room what was being made. A craft stopped with `stop` ends in
        # place and the room is told nothing; that gap is left as it is
        # (ML-T5's STOPP 0, val 5), and rest alone has an on_interrupt.
        #
        # A running Major Wound's clock forbids a craft (ML14; Close Combat
        # ML-T23), asked here, before the slot, after the courtesy checks:
        # what a recipe needs stays readable, since reading is not crafting.
        if caller.refuse_if_out_of_the_fight():
            return
        if timed_actions.start(
            caller,
            "craft",
            cls.craft_duration,
            _complete_craft,
            self,
            label="crafting",
            interrupt_msg="You set your crafting aside; your materials are untouched.",
        ) is None:
            return

        # Announced after scheduling, as work does: announcing first would
        # announce a craft that start() might still refuse. The room sees the
        # act, not the recipe -- and there is no room line at completion (Q4).
        caller.msg(f"You set to work on {cls.name}.")
        if caller.location:
            caller.location.msg_contents(
                "$You() begins to craft something.",
                from_obj=caller,
                exclude=caller,
            )

    def _inputs_pass(self, cls):
        """
        Would the contrib's own pass accept these inputs right now? (D5)

        The search half mirrors CmdCraft.func: the same two calls, in the same
        order, so a missing or ambiguous name is answered by the very sentence
        completion would give. The inputs are then dry-run through the recipe's
        pre_craft on a throwaway instance. pre_craft only reads -- the
        contrib's input validation sets attributes on the instance; the
        knowledge and skill gates read tags and traits -- and consumption
        lives in post_craft, which is never called here.
        Whatever refuses has already messaged the crafter.

        NOT mirrored: the contrib's refusal of puppeted or nocraft-locked
        inputs. Such an input can pass here and is refused at completion,
        after the wait, in the contrib's own words. Nothing is consumed either
        way; the cost is the wait.

        Args:
            cls (type): the resolved recipe class.

        Returns:
            bool: True if the craft may be scheduled.
        """
        caller = self.caller

        ingredients = cls.choose_inputs(caller) if self.chooses else []
        for ingr_key in self.ingredients:
            if not ingr_key:
                continue
            obj = caller.search(ingr_key, location=caller)
            if not obj:
                return False
            ingredients.append(obj)

        tools = []
        for tool_key in self.tools:
            if not tool_key:
                continue
            obj = caller.search(tool_key)
            if not obj:
                return False
            tools.append(obj)

        try:
            cls(caller, *(tools + ingredients)).pre_craft()
        except (CraftingError, CraftingValidationError):
            return False
        return True


def _complete_craft(caller, cmd, marker):
    """
    The completion half of a timed craft. Runs `craft_duration` seconds after
    CmdCraftGated.func scheduled it (D6).

    Args:
        caller (Object): the crafter. timed_actions.start() injects it first
            (T1), so this can never complete a craft for someone else's slot.
        cmd (CmdCraftGated): the instance that started this craft; its parse()
            state -- recipe, ingredients, tools -- is what the contrib reads.
        marker (object): the identity token. start() appends it last.

    claim() goes first. It refuses a stale marker (this craft was interrupted,
    perhaps followed by another) and a body nobody is puppeting any more (T3),
    and on a matching marker it empties the slot before anything below can
    raise. Silent on refusal, like work's _finish_task: an interrupted crafter
    has already been told, and a logged-out one is not there to hear it.

    Then the contrib's func, reached past our override, runs exactly as an
    instant craft used to: it searches the inventory again (an ingredient given
    away during the wait is simply not found), runs every gate in pre_craft,
    rolls and consumes -- all in this one tick. A craft whose recipe chooses
    (`cmd.chooses`) has no names to search for: the recipe chooses again, and
    the contrib's craft() runs the same gates on what it chose. post_craft
    has then delivered the product, so nothing is placed here.
    """
    if not timed_actions.claim(caller, marker):
        return

    # Outside the command handler now, so nothing catches an error for us. The
    # cmdhandler used to log it and tell the player; an error escaping a
    # delayed callback goes back into its Deferred, which Twisted logs as
    # unhandled, and the player hears nothing. So do both here by hand. The
    # slot is already empty: a crash can never leave the crafter busy.
    try:
        if cmd.chooses:
            craft(caller, cmd.recipe, *_resolve_recipe(cmd.recipe).choose_inputs(caller))
        else:
            super(CmdCraftGated, cmd).func()
    except Exception:
        logger.log_trace(f"craft: completion of {cmd.recipe!r} raised.")
        caller.msg("Something went wrong as you finished your crafting.")
    # W4.2b: the contrib places the products with `obj.location = caller`
    # (crafting.py:1098), which runs no hook. Soon, so it joins the `char`
    # push the consumed materials' deletion already scheduled: one frame.
    client_state.push_soon(caller, "char")


def _visible_recipes(caller):
    """
    Split the recipe registry into what `caller` can see.

    The one place the `recipes` command decides visibility for its overview,
    its discipline summary and its discipline view (M4.2), so the three can
    never disagree about what a character "knows". `_show_detail` keeps its own
    gate because it refuses by name rather than skipping.

    Args:
        caller (Character): the viewer; uses knows_recipe() if present.

    Returns:
        tuple: (common, known, hidden) -- two lists of recipe classes sorted by
            name, and the count of advanced recipes the caller has not learned.

    Reading the contrib's private registry here is not a new reader: it is the
    loop `_show_list` always had, moved (BACKLOG *`CmdCraftGated`
    recipe-resolver duplication*, Rev 24).
    """
    # Populate the contrib's module-level registry (idempotent; loads once and
    # caches). Read-only iteration over the *classes* -- no instances, no
    # state -- so no multiplayer race on the single-threaded reactor.
    _load_recipes()

    common = []
    known = []
    hidden = 0

    for cls in _RECIPE_CLASSES.values():
        # Defensive skip of the abstract base sentinel. It should never be in
        # the registry (callables_from_module filters imports by __module__),
        # but this keeps the list honest if a helper-subclass ever leaks in.
        rname = getattr(cls, "name", "")
        if not rname or rname == "mongoose craft base":
            continue

        if not getattr(cls, "requires_knowledge", False):
            common.append(cls)
        elif getattr(caller, "knows_recipe", None) and caller.knows_recipe(rname):
            known.append(cls)
        else:
            hidden += 1

    # Registry order is unspecified; sort for a stable, scannable display.
    common.sort(key=lambda c: c.name)
    known.sort(key=lambda c: c.name)
    return common, known, hidden


# Discipline name -> label ("leatherwork" -> "Leatherworker"), from the closed
# set in world.recipe_mastery. `recipes <word>` checks this dict with an exact
# key lookup BEFORE trying a recipe name: no discipline name is a recipe name,
# and exact matching keeps "leather" (a recipe) from reaching "leatherwork".
_DISCIPLINE_LABELS = dict(DISCIPLINES)


class CmdRecipes(Command):
    """
    List the recipes you know, or inspect one in detail.

    Usage:
      recipes              - list common + learned recipes, and your disciplines
      recipes <discipline> - one discipline's recipes and how many you've made
      recipes <name>       - one recipe's ingredients, tool, skill floor, time,
                             whether it still teaches you, and how many
                             you've made

    The bare list shows the common recipes everyone can make plus any advanced
    recipes you have personally learned, in two groups: those your Craft lets
    you attempt now, and those you know but whose skill floor is above you,
    each with the Craft it needs. A buff or a penalty on your Craft moves
    recipes between the two while it lasts. `recipes <name>` details a recipe you
    can see: its ingredients, whether a tool helps, any skill floor, how long it
    takes to craft, and what it produces. Recipes you have not learned stay
    hidden -- their ingredients are part of what you learn, buy, or are taught.

    The disciplines are weaving, leatherwork, stonework, bonework, woodwork and
    cooking.
    Every five successful crafts of one recipe add +5 to its roll, up to +20,
    and once you have made a learned recipe five times you can inscribe, scribe
    or teach it. Your best single recipe in a discipline earns you a title:
    Apprentice at 5, Journeyman at 10, Master at 20.

    A recipe well above its skill floor is routine for you: you still make it,
    your tools still wear, it still counts towards mastery, but it no longer
    improves your Craft. The hardest recipes known to the world always do.
    `recipes` marks routine recipes; `recipes <name>` says whether one still
    teaches you.
    """

    key = "recipes"
    aliases = ["recipe"]
    locks = "cmd:all()"
    help_category = "Crafting"

    # Tuning flag (Component C.1). Default off preserves the mystery: the hint
    # says advanced crafts EXIST without leaking how many remain. Flip to True
    # during playtest/balance to surface the exact hidden count.
    SHOW_HIDDEN_COUNT = False

    def func(self):
        # `recipes` -> overview; `recipes <discipline>` -> one discipline;
        # `recipes <name>` -> one recipe's detail. base Command leaves
        # self.args raw (unstripped, unsplit), so normalise here.
        name = self.args.strip().lower()
        if not name:
            self._show_list()
        elif name in _DISCIPLINE_LABELS:
            self._show_discipline(name)
        else:
            self._show_detail(name)

    # --- mastery helpers (M4.2) ----------------------------------------------
    def _mastery(self):
        """The caller's RecipeMasteryHandler, or None for a caller without one."""
        return getattr(self.caller, "recipe_mastery", None)

    def _count_and_modifier(self, rname):
        handler = self._mastery()
        if handler is None:
            return 0, 0
        return handler.count(rname), handler.modifier(rname)

    def _can_teach(self, cls):
        """
        True if the caller could inscribe, scribe or teach `cls` right now.

        Same rule the three commands apply, in the same order: a common recipe
        is "Everyone already knows this" (requires_knowledge is checked first,
        as _can_transmit's docstring asks of every caller), and the count
        threshold comes from _can_transmit alone, so the display can never
        promise what `teach` would then refuse.
        """
        if not getattr(cls, "requires_knowledge", False):
            return False
        if self._mastery() is None:
            return False
        return _can_transmit(self.caller, cls.name)

    def _title(self, label, members):
        """
        The caller's title in a discipline, or "" below the first tier.

        Taken from the highest count on any ONE of `members`, never the sum
        (MASTERY_TITLES); the tiers are walked highest first, so only the
        highest tier met shows.
        """
        best = max((self._count_and_modifier(c.name)[0] for c in members), default=0)
        for threshold, rank in MASTERY_TITLES:
            if best >= threshold:
                return f"{rank} {label}"
        return ""

    @staticmethod
    def _members(visible, discipline):
        return [c for c in visible if getattr(c, "discipline", None) == discipline]

    # --- overview ------------------------------------------------------------
    @staticmethod
    def _list_note(caller, cls, craftable):
        """
        The tag after a recipe's name in the bare list (L3.2).

        A recipe you can craft never shows its floor -- you are past it -- and
        may show `(routine)`. A recipe you cannot craft yet shows the floor it
        needs and is never routine: routine_for reads `.current`, so a penalty
        on `.value` could otherwise tag a recipe the gate refuses.
        """
        if not craftable:
            floor = getattr(cls, "min_skill", 0) or 0
            return f" |x(needs Craft {floor}%)|n"
        # Trivial-work gate (E.2, TD6): the rule is learnable only if it is
        # visible before the craft. routine_for is the call the improvement
        # roll makes, so the tag cannot disagree with what a craft teaches --
        # and it reads .current, so a tool or buff worn while looking does not
        # move the tag.
        return " |x(routine)|n" if routine_for(caller, cls) else ""

    def _show_list(self):
        caller = self.caller
        common, known, hidden = _visible_recipes(caller)

        lines = []
        if not common and not known:
            lines += ["\n|wRecipes you can craft:|n", "|g" + "=" * 50 + "|n"]
            lines.append("  You know no recipes yet.")
        else:
            # Two groups by the floor rule pre_craft enforces (L3.2): meets_floor
            # is the call the skill-gate makes, so a recipe listed as craftable is
            # one the gate lets you attempt right now. A group with no recipes
            # prints no heading -- at Craft 100 only the first is shown.
            groups = (
                ("Recipes you can craft:", True),
                ("Recipes you know but cannot craft yet:", False),
            )
            for heading, craftable in groups:
                buckets = [
                    (label, [c for c in bucket if meets_floor(caller, c) is craftable])
                    for label, bucket in (("Common", common), ("Known", known))
                ]
                if not any(members for _label, members in buckets):
                    continue
                lines += [f"\n|w{heading}|n", "|g" + "=" * 50 + "|n"]
                for label, members in buckets:
                    if not members:
                        continue
                    lines.append(f"  |w{label}|n")
                    for cls in members:
                        lines.append(f"    |y{cls.name}|n{self._list_note(caller, cls, craftable)}")

        # One line per discipline with at least one visible recipe, in
        # DISCIPLINES order. "known" here is what the list above shows: common
        # plus learned. The teach part is left out at 0 (stonework is all
        # common, so it would read "0" forever).
        summary = []
        visible = common + known
        for discipline, label in DISCIPLINES:
            members = self._members(visible, discipline)
            if not members:
                continue
            parts = [f"{len(members)} known"]
            teachable = sum(1 for c in members if self._can_teach(c))
            if teachable:
                parts.append(f"{teachable} you can teach")
            text = f"    |y{discipline.capitalize()}|n: " + ", ".join(parts)
            title = self._title(label, members)
            if title:
                text += f". {title}"
            summary.append(text)
        if summary:
            lines.append("  |wDisciplines|n")
            lines.extend(summary)

        lines.append("|g" + "=" * 50 + "|n")
        lines.append("|xTip: 'recipes <name>' shows what a recipe needs.|n")
        if summary:
            lines.append(
                "|xTip: 'recipes <discipline>' shows how much of each you've made.|n"
            )

        if hidden > 0:
            if self.SHOW_HIDDEN_COUNT:
                plural = "craft" if hidden == 1 else "crafts"
                lines.append(
                    f"|xWhispers speak of {hidden} {plural} beyond your knowing.|n"
                )
            else:
                lines.append("|xWhispers speak of crafts beyond your knowing.|n")

        caller.msg("\n".join(lines))

    # --- one discipline (M4.2) -----------------------------------------------
    def _show_discipline(self, discipline):
        caller = self.caller
        label = _DISCIPLINE_LABELS[discipline]
        common, known, _hidden = _visible_recipes(caller)
        members = sorted(self._members(common + known, discipline), key=lambda c: c.name)

        lines = [
            f"\n|w{discipline.capitalize()} recipes you know:|n",
            "|g" + "=" * 50 + "|n",
        ]
        if not members:
            lines.append("  None you can see yet.")
        for cls in members:
            count, modifier = self._count_and_modifier(cls.name)
            lines.append(f"    |y{cls.name:<20}|n made {count} (+{modifier})")
        lines.append("|g" + "=" * 50 + "|n")
        title = self._title(label, members)
        if title:
            lines.append(f"  {title}")
        caller.msg("\n".join(lines))

    # --- detail --------------------------------------------------------------
    def _teaches_line(self, cls):
        """
        The viewer's own verdict for `recipes <name>`: whether a success at this
        recipe can still improve their Craft (Trivial Work TD6). Per-viewer, so
        it is passed to render_recipe_detail as an extra line and never drawn
        on a scroll (lesson 188). The label is wider than the others on
        purpose: "Teaches:" alone would read as mastery's "you can teach this".
        """
        if routine_for(self.caller, cls):
            return "  |wTeaches you:|n no -- this is routine work for you"
        return "  |wTeaches you:|n yes"

    def _mastery_lines(self, cls):
        """
        The viewer's own lines for `recipes <name>`: count, roll modifier, the
        next step while below the cap, and whether they can pass it on. Passed
        to render_recipe_detail as extra_lines; the scroll path never sees them.
        """
        if self._mastery() is None:
            return []
        handler = self._mastery()
        count, modifier = self._count_and_modifier(cls.name)
        text = f"  |wMade:|n    {count}, roll +{modifier}"
        if modifier < MASTERY_CAP:
            next_at = (handler.step(cls.name) + 1) * MASTERY_STEP_SIZE
            text += f", next step at {next_at}"
        lines = [text]
        if self._can_teach(cls):
            lines.append("           you can teach this")
        return lines

    def _show_detail(self, name):
        caller = self.caller

        # _resolve_recipe (defined at module level, B.2) calls _load_recipes()
        # itself and mirrors the contrib's fuzzy match (exact -> startswith ->
        # unique substring). Returns the class or None.
        cls = _resolve_recipe(name)

        # Visibility gate -- mirror the list exactly. A recipe is visible if it
        # is common (ungated) or one this caller has learned. An advanced recipe
        # the caller has NOT learned is refused: we never reveal its ingredients,
        # because those are what the learn/buy/teach economy trades in.
        #
        # We DO name it in the refusal so a player who heard of it from a teacher
        # gets a clear nudge toward learning it. For zero existence-leak instead,
        # replace this branch's message with the "No recipe matches" one below.
        if cls is not None:
            rname = getattr(cls, "name", "")
            advanced = getattr(cls, "requires_knowledge", False)
            knows = (
                bool(getattr(caller, "knows_recipe", None))
                and caller.knows_recipe(rname)
            )
            if advanced and not knows:
                caller.msg(
                    f"You don't know the recipe for '{rname}'. "
                    "Seek someone who does."
                )
                return
        else:
            caller.msg(f"No recipe matches '{name}'.")
            return

        # Presentation extracted to world.knowledge.render_recipe_detail (F.3)
        # so `recipes <name>` and `look <scroll>` render from one place. The
        # visibility gate above stays here -- it is command policy, not layout.
        # The viewer's lines: the Teaches verdict first, beside Skill (it is a
        # statement about the skill), then mastery's Made block.
        extra = [self._teaches_line(cls), *self._mastery_lines(cls)]
        caller.msg(render_recipe_detail(cls, extra_lines=extra))


class CmdDisassemble(Command):
    """
    Take a crafted item apart to try to learn how it was made.

    Usage:
      disassemble <item>
      salvage <item>

    Sacrifice a player-crafted item for a chance to work out its recipe. The
    item is destroyed whether you succeed or fail, so only take apart things
    you're willing to lose. Reverse-engineering only bites on player-crafted
    goods (a bought rival's garment teaches; loot and spawned items do not).
    Recipes everyone already knows, and ones you've already learned, can't be
    learned this way -- taking those apart is refused before anything breaks.
    Something you are wearing has to come off first.
    """

    key = "disassemble"
    aliases = ["salvage"]
    locks = "cmd:all()"
    help_category = "Crafting"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        target_name = self.args.strip()
        if not target_name:
            caller.msg("Take what apart? (usage: |wdisassemble <item>|n)")
            return

        # Resolve among what the caller holds or wears; search() messages on a
        # miss or multimatch, so a falsy return just bails.
        target = caller.search(target_name, candidates=caller.contents)
        if not target:
            return

        # The recipe stamp (Component E.1). Only player-crafted output carries
        # it; spawned/loot/admin items leave db.recipe None. No stamp -> nothing
        # to learn, and nothing is destroyed.
        recipe_name = target.db.recipe
        if not recipe_name:
            caller.msg("You can't learn anything by taking this apart.")
            return

        # Resolve the stamped name to its recipe class by EXACT key: the stamp is
        # the canonical recipe name (self.name), so no fuzzy match is wanted here
        # (a prefix collision must not resolve a different recipe). A recipe that
        # has since been removed/renamed resolves to None -> treat as unlearnable
        # and DON'T destroy: no reason to burn an item for vanished knowledge.
        # (Reads the contrib's private registry, the same coupling _resolve_recipe
        # already carries -- logged in docs/BACKLOG.md.)
        _load_recipes()
        cls = _RECIPE_CLASSES.get(recipe_name)
        if cls is None:
            caller.msg("You can't learn anything by taking this apart.")
            return

        # Common (ungated) recipes, or ones already known, teach nothing new.
        # Refuse BEFORE destroying -- there's no reason to sacrifice the item.
        # (caller is always a puppeted Character here, so knows_recipe exists.)
        if not getattr(cls, "requires_knowledge", False) or caller.knows_recipe(recipe_name):
            caller.msg("You already know how these are made.")
            return

        # Anti-spam: one attempt per window. Checked only now -- the harmless
        # guards above never trip it -- and BEFORE any destruction, so a player
        # on cooldown keeps their item.
        if not caller.cooldowns.ready("disassemble"):
            left = caller.cooldowns.time_left("disassemble", use_int=True)
            caller.msg(
                f"Your hands are unsteady. Try taking something apart again in {left}s."
            )
            return

        # A worn garment comes off first (Adam, 2026-12-27), as `offer` asks in
        # world/barter.py: a deletion runs no remove(), so the warmth would go
        # with no word to the wearer and none to their panel. Last of the
        # guards, because taking it off costs that warmth: whoever would learn
        # nothing, or must wait, has heard so by now and undresses for neither.
        if target.db.worn:
            caller.msg(
                f"You can't take your {target.get_display_name(caller)} apart "
                "while you're wearing it \u2014 remove it first."
            )
            return

        # Difficulty scales with the recipe's skill floor: a negative modifier
        # makes an advanced recipe harder to reverse-engineer. min_skill defaults
        # to 0 (no penalty) -- read via the repo's getattr-with-default idiom.
        min_skill = getattr(cls, "min_skill", 0) or 0
        trait = caller.skills.get("craft")
        skill_value = trait.value if trait else 0     # counter .value = current + mod
        # Plus the physical modifier (overload W3.1, fatigue S3.2): taking a
        # piece apart is physical work.
        outcome = skill_check(skill_value, modifier=-min_skill + caller.physical_modifier())

        # Committed: the item is destroyed on every outcome and the cooldown set.
        # Capture the display name first (get_display_name needs a live object).
        # The single-threaded reactor makes read-roll-delete atomic against a
        # concurrent disassemble, and delete() runs exactly once.
        name = target.get_display_name(caller)
        target_key = target.key  # read before delete(), for the event line
        target.delete()
        caller.cooldowns.add("disassemble", DISASSEMBLE_COOLDOWN)

        if outcome["success"]:
            caller.learn_recipe(recipe_name)
            caller.msg(
                f"You take the {name} apart and work out how it was made. "
                f"You now know the |y{recipe_name}|n recipe."
            )
            # Fifth on-use improvement check-site (Component B.3): route the
            # successful check through the gated path (success + cooldown gates
            # live inside attempt_skill_improvement). Placed after the result
            # message so a "your Crafting improves" line reads as the next beat.
            # Trivial-work gate (E.2, Trivial Work TD5): a recipe that is routine
            # for the caller still teaches the recipe above, but not the skill.
            # routine_for reads the permanent skill (.current), never the
            # skill_value this roll used (.value) -- a buff or the physical
            # modifier shifts the roll, not what the piece can teach. Nearly
            # inert today: only an unknown, gated recipe reaches this line, so
            # it fires once per recipe. It is here for the salvage mode BACKLOG
            # *Disassemble yields parts and raw materials* describes, so that
            # craft-then-dismantle never becomes the grind through a side door.
            # A gated attempt returns None, which prints nothing, as a cooldown
            # already does.
            imp = caller.attempt_skill_improvement(
                "craft", outcome, meaningful=not routine_for(caller, cls)
            )
            text = caller._improvement_feedback(imp)
            if text:
                caller.msg(text)
        else:
            caller.msg("The piece falls apart before you grasp how it was made.")

        # Launch Minimum L2.2: the item is gone on both outcomes, so both are
        # events. Last, because the success branch's last write (learn_recipe)
        # sits between that branch's messages.
        activity_log.record(
            "dismantle",
            caller,
            target=target_key,
            recipe=recipe_name,
            learned=bool(outcome["success"]),
        )


class CmdInscribe(Command):
    """
    Write a recipe you have mastered onto a scroll for another crafter.

    Usage:
      inscribe <recipe>

    Set a recipe you know well down as a one-use scroll. Another player can
    `learn` from the scroll to gain the recipe permanently -- the scroll is
    consumed in the reading. Writing one costs a bolt of cloth to inscribe on.

    You can only inscribe an advanced recipe you have learned; the survival
    basics everyone already knows aren't worth writing down. You must have
    completed a recipe five times before you can pass it on.
    """

    key = "inscribe"
    locks = "cmd:all()"
    help_category = "Crafting"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        recipe_input = self.args.strip()
        if not recipe_input:
            caller.msg("Inscribe which recipe? (usage: |winscribe <recipe>|n)")
            return

        # Resolve the typed name the same fuzzy way craft/recipes do (exact ->
        # prefix -> substring), so a prefix works. None -> no such recipe at all.
        known = knowledge.look_up(caller, recipe_input)
        if known is None:
            caller.msg("You don't know of any recipe by that name.")
            return
        recipe_name = known.name

        # Common (ungated) recipes are knowledge everyone already has -- nothing
        # to transmit. Distinct message from the mastery guard below.
        if known.is_common():
            caller.msg("Everyone already knows this. There's nothing to inscribe.")
            return

        # Shared mastery gate (F/G/H): must KNOW it and have completed it five
        # times. Collapses "haven't learned it" and "haven't made enough" into
        # one message on purpose -- if you don't know it, you've made none.
        if not known.may_be_passed_on_by(caller):
            caller.msg("You haven't made enough of these to inscribe it.")
            return

        # Anti-spam: checked only after the harmless guards, and BEFORE any
        # material is spent, so a player on cooldown keeps their cloth.
        if not caller.cooldowns.ready("inscribe"):
            left = caller.cooldowns.time_left("inscribe", use_int=True)
            caller.msg(
                f"Your hand is still cramped from the last one. Try again in {left}s."
            )
            return

        # Writing material: one inventory item carrying the crafting_material tag
        # we use as a writing surface (cloth by default). Matched by tag, the same
        # way the crafting contrib matches consumables -- robust to key/alias drift.
        material = next(
            (
                obj
                for obj in caller.contents
                if obj.tags.has(INSCRIBE_MATERIAL_TAG, category="crafting_material")
            ),
            None,
        )
        if material is None:
            caller.msg(
                f"You need a bolt of {INSCRIBE_MATERIAL_TAG} to inscribe a scroll on."
            )
            return

        # Commit. Spawn the scroll FIRST; consume the material only once the
        # scroll exists, so a spawn failure never eats the cloth. spawn/move_to/
        # delete run under the single-threaded reactor -> atomic against a
        # concurrent inscribe, and delete() runs exactly once.
        try:
            scroll = spawn("scroll")[0]
        except Exception:
            logger.log_trace()
            caller.msg("The inscription smears and fails; nothing is lost.")
            return

        material_key = material.key  # read before delete(), for the event line
        material.delete()
        # stamp() owns the scroll's identity (recipe + searchable key); flavour
        # and the readable detail render live from the stamp in the Scroll
        # typeclass (F.4), so we set nothing else here.
        scroll.stamp(recipe_name)
        # Into the hands, or at the feet past the ceiling (W5.1).
        set_down = caller.receive_or_set_down([scroll])

        caller.cooldowns.add("inscribe", INSCRIBE_COOLDOWN)
        # Launch Minimum L2.2: after the last write, before the first message.
        # `carrier` lets the report follow the scroll to the learn that spends it.
        activity_log.record(
            "knowledge",
            caller,
            verb="inscribe",
            recipe=recipe_name,
            medium="scroll",
            carrier=scroll.dbref,
            consumed=[material_key],
        )
        caller.msg(
            f"You carefully inscribe the |y{recipe_name}|n recipe onto a scroll."
        )
        if set_down:
            caller.msg(caller.set_down_message(set_down))


class CmdScribe(Command):
    """
    Compile several recipes you have mastered into a book for other crafters.

    Usage:
      scribe <recipe>, <recipe>[, ...]
      scribe book of <recipe>, <recipe>[, ...]

    Bind a set of recipes you know well into a single book. Another player can
    `learn <recipe> from <book>` to gain a recipe permanently -- each study wears
    the book down a little, and it finally crumbles once it is used up. A book is
    the bulk, durable sibling of the one-use scroll: it holds MANY recipes and
    teaches MANY readers.

    You can only scribe advanced recipes you have learned, and binding a book
    asks a professional's hand. You must have completed a recipe five times
    before you can pass it on. A book costs two bolts of cloth for the pages and
    a length of twine to bind them.
    """

    key = "scribe"
    locks = "cmd:all()"
    help_category = "Crafting"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        raw = self.args.strip()
        if not raw:
            caller.msg("Scribe which recipes? (usage: |wscribe <recipe>, <recipe>|n)")
            return

        # Accept the decomposition's documented `scribe book of <list>` form too.
        # stamp() owns the "book of " key prefix, so the user need only name the
        # recipes; stripping an optional leading "book of " keeps the longer
        # phrasing working, mirroring CmdLearn accepting `learn from <scroll>`.
        if raw.lower().startswith("book of "):
            raw = raw[8:].strip()

        # Parse the comma-separated list; drop empties so a trailing/double comma
        # does not create a blank entry.
        typed = [part.strip() for part in raw.split(",") if part.strip()]
        if not typed:
            caller.msg("Scribe which recipes? (usage: |wscribe <recipe>, <recipe>|n)")
            return

        # Resolve + validate EVERY entry before consuming anything, so one bad name
        # costs no material. Preserve author order and DE-DUPLICATE (a book listing
        # the same recipe twice is nonsense and would double it in the key).
        recipe_names = []
        for name in typed:
            known = knowledge.look_up(caller, name)
            if known is None:
                caller.msg(f"You don't know of any recipe called '{name}'.")
                return
            # Common (ungated) recipes are knowledge everyone already has -- nothing
            # to bind into a book. Same distinction inscribe draws.
            if known.is_common():
                caller.msg(
                    f"Everyone already knows |w{known.name}|n -- there's nothing to scribe there."
                )
                return
            # Per-recipe mastery gate (shared with inscribe/teach): you must KNOW
            # each recipe and have completed it five times to write it down.
            if not known.may_be_passed_on_by(caller):
                caller.msg(f"You haven't made enough |w{known.name}|n to scribe it.")
                return
            if known.name not in recipe_names:
                recipe_names.append(known.name)

        # Book-specific floor ON TOP of the per-recipe gate. Read permanent .current
        # (not effective .value): a fleeting buff must not confer the standing to
        # author a lasting book. See SCRIBE_MIN_CRAFT.
        trait = caller.skills.get("craft")
        craft_current = trait.current if trait else 0
        if craft_current < SCRIBE_MIN_CRAFT:
            caller.msg(
                f"Binding a book asks a steadier hand -- you need Craft "
                f"{SCRIBE_MIN_CRAFT}% to scribe one."
            )
            return

        # Anti-spam: after the harmless guards and BEFORE any material is spent, so
        # a player on cooldown keeps their cloth and twine.
        if not caller.cooldowns.ready("scribe"):
            left = caller.cooldowns.time_left("scribe", use_int=True)
            caller.msg(
                f"Your hand is still cramped from the last binding. Try again in {left}s."
            )
            return

        # Gather writing materials by tag (robust to key/alias drift, like inscribe
        # and the crafting contrib). Duplicates in SCRIBE_MATERIAL_TAGS encode
        # quantity, so we claim a DISTINCT object per required instance. Check ALL
        # are present BEFORE consuming ANY: the single-threaded reactor makes this
        # gather-then-consume atomic against a concurrent scribe -- no dupe, no
        # partial loss.
        to_consume = []
        for tag in SCRIBE_MATERIAL_TAGS:
            material = next(
                (
                    obj
                    for obj in caller.contents
                    if obj.tags.has(tag, category="crafting_material")
                    and obj not in to_consume
                ),
                None,
            )
            if material is None:
                caller.msg(f"You need {_SCRIBE_MATERIAL_NEEDED} to scribe a book.")
                return
            to_consume.append(material)

        # Roll the author's Craft to set the book's start-condition. Effective skill
        # (.value = current + mod), mirroring do_craft: a tool/situational buff can
        # lift the binding's QUALITY even though the .current gate above governs
        # PERMISSION. No tool modifier -- there is no scribing implement in the MVP
        # (a quill/pen tool is a future addition). The one modifier is the physical
        # modifier (overload W3.1, fatigue S3.2): binding is a Craft roll, and
        # Craft is DEX+INT.
        skill_value = trait.value if trait else 0
        outcome = skill_check(skill_value, caller.physical_modifier())
        tier = outcome["result"]
        condition = SCRIBE_CONDITION_BY_TIER.get(tier, 50)
        if tier == "critical":
            condition += outcome["crit_score"]

        # Commit. Spawn the book FIRST; consume materials only once it exists, so a
        # spawn failure eats nothing. spawn/delete/stamp/move_to all run under the
        # single-threaded reactor -> atomic against a concurrent scribe, and each
        # delete() runs exactly once.
        try:
            book = spawn("book")[0]
        except Exception:
            logger.log_trace()
            caller.msg("The binding falls apart in your hands; nothing is lost.")
            return

        consumed = [material.key for material in to_consume]  # before delete()
        for material in to_consume:
            material.delete()

        # stamp() owns the book's identity (recipe list + searchable key); the
        # start-condition is scribe's to set (G.1 deliberately left it unset), so we
        # set it AFTER stamp. condition is a raw-int AttributeProperty -- assign it
        # directly (NOT .current).
        book.stamp(recipe_names)
        book.condition = condition
        # Into the hands, or at the feet past the ceiling (W5.1).
        set_down = caller.receive_or_set_down([book])

        caller.cooldowns.add("scribe", SCRIBE_COOLDOWN)
        # Launch Minimum L2.2: after the last write, before the first message.
        activity_log.record(
            "knowledge",
            caller,
            verb="scribe",
            recipe=list(recipe_names),
            medium="book",
            carrier=book.dbref,
            consumed=consumed,
            condition=condition,
        )
        listed = ", ".join(recipe_names)
        tail = SCRIBE_TIER_FLAVOUR.get(tier, "")
        caller.msg(f"You bind a book of |y{listed}|n. {tail}".rstrip())
        if set_down:
            caller.msg(caller.set_down_message(set_down))

        # Sixth on-use improvement call-site (Stage 4.5, P-6). Scribing is a real
        # Craft roll with a material cost and a failure mode; leaving it out was
        # an omission, not a decision -- "some Craft rolls teach and some do not,
        # and you are not told which" is not a rule a player can learn. The gates
        # (success-only, cooldown) live inside attempt_skill_improvement, so a
        # failed binding still produces its low-condition book and teaches
        # nothing. Placed after the result message so the feedback line reads as
        # the next beat, exactly as in CmdDisassemble.
        # No difficulty datum comparable to `min_skill` here (a book has no
        # floor; the roll carries only the physical term); meaningful=True is
        # deliberate (Skill Progression decomp section 7 E.3, Trivial Work TD5),
        # not an omission -- BACKLOG carries scribe's own entry.
        imp = caller.attempt_skill_improvement("craft", outcome)
        text = caller._improvement_feedback(imp)
        if text:
            caller.msg(text)


class CmdTeach(Command):
    """
    Offer to teach a recipe you have mastered to another crafter.

    Usage:
      teach <recipe> to <player>

    Pass a recipe on face to face. A lesson costs nothing but time -- no
    materials, no roll -- but the other person has to be in the room with you
    and has to agree: they answer with `learn <recipe> from <you>` before the
    offer lapses. Nobody can have knowledge pushed on them.

    You can only teach an advanced recipe you have learned; the survival basics
    everyone already knows aren't worth a lesson. You must have completed a
    recipe five times before you can pass it on.
    """

    key = "teach"
    locks = "cmd:all()"
    help_category = "Crafting"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        raw = self.args.strip()
        if not raw:
            caller.msg("Teach what, to whom? (usage: |wteach <recipe> to <player>|n)")
            return

        # rpartition, not partition: split on the LAST " to ", so a multi-word
        # recipe could contain the separator without eating the student's name.
        recipe_input, sep, student_name = raw.rpartition(" to ")
        recipe_input, student_name = recipe_input.strip(), student_name.strip()
        if not sep or not recipe_input or not student_name:
            caller.msg("Teach what, to whom? (usage: |wteach <recipe> to <player>|n)")
            return

        # Resolve the typed name the same fuzzy way craft/recipes/inscribe do
        # (exact -> prefix -> substring). None -> no such recipe at all.
        known = knowledge.look_up(caller, recipe_input)
        if known is None:
            caller.msg("You don't know of any recipe by that name.")
            return
        recipe_name = known.name

        # Common (ungated) recipes are knowledge everyone already has -- there is
        # no lesson to give. Same distinction inscribe and scribe draw.
        if known.is_common():
            caller.msg("Everyone already knows this. There's nothing to teach.")
            return

        # Shared mastery gate (F/G/H): must KNOW it and have completed it five
        # times. NOTE the Teaching *skill* is deliberately NOT consulted -- Legend
        # p.72-73 treats Teaching as an amplifier, never a gate (decomposition
        # section 2(d)); a Teaching bonus is deferred -> docs/BACKLOG.md.
        if not known.may_be_passed_on_by(caller):
            caller.msg("You haven't made enough of these to teach it.")
            return

        # Same-room requirement, enforced implicitly: Object.search defaults to
        # location.contents + self.contents, so a target in another room simply
        # is not found (and search emits its own miss/multimatch message).
        student = caller.search(student_name)
        if not student:
            return
        if student == caller:
            caller.msg("You know it well enough already.")
            return
        # A teachable target is a *played* character: has_account is truthy only
        # while a session is connected, and learn_recipe is the Character-side
        # knowledge chokepoint. Together they reject objects, NPCs and idle
        # unpuppeted bodies with one honest message.
        if not (student.has_account and hasattr(student, "learn_recipe")):
            caller.msg(
                f"{names.line_start(student, caller)} isn't someone you can teach."
            )
            return

        # We deliberately do NOT check whether the student already knows the
        # recipe here. Their known-set is their own business -- probing it via
        # teach would turn the command into a "who knows what" scanner, which is
        # real intelligence in a knowledge economy. They find out at accept time.

        # Anti-spam, checked before the offer is sent: an unsolicited offer is the
        # only thing `teach` can push at a stranger, so the cooldown has to gate
        # the OFFER, not the completed lesson.
        if not caller.cooldowns.ready("teach"):
            left = caller.cooldowns.time_left("teach", use_int=True)
            caller.msg(f"You've only just finished a lesson. Try again in {left}s.")
            return

        # Commit the offer. It lives on the STUDENT (they are the one who must
        # answer, so the accept path finds it in O(1) on self) and in ndb, not db:
        # a pending offer is session state and must not survive a reload, the same
        # reason barter keeps its handler on ndb.tradehandler. A fresh offer simply
        # overwrites any older one to the same student.
        student.ndb.pending_teach = (caller, recipe_name, time.time() + TEACH_TIMEOUT)

        # The cooldown lands here, and since TEACH_COOLDOWN >= TEACH_TIMEOUT a
        # teacher structurally has at most ONE live offer out at a time -- the MVP
        # "one student at a time" rule, with no second copy of the state to keep
        # in sync.
        caller.cooldowns.add("teach", TEACH_COOLDOWN)

        caller.msg(
            f"You offer to teach {student.get_display_name(caller)} the "
            f"|y{recipe_name}|n recipe. They have {TEACH_TIMEOUT}s to take you up on it."
        )
        # Names NM-T12 (K5, UP15): the line to type names the teacher as the
        # student can type them -- their recog, or a word of the short
        # description -- never the key (world/names.py).
        student.msg(
            f"{names.line_start(caller, student)} offers to teach you the "
            f"|y{recipe_name}|n recipe. Answer with "
            f"|wlearn {recipe_name} from {names.name_to_type(student, caller)}|n "
            f"within {TEACH_TIMEOUT}s."
        )


class CmdLearn(Command):
    """
    Study inscribed knowledge, or take a lesson, and learn a recipe.

    Usage:
      learn <scroll>
      learn from <scroll>
      learn <recipe> from <book>
      learn <recipe> from <teacher>

    A scroll carries one recipe and is used up in the studying, passing its
    knowledge to exactly one person. A book carries many recipes and wears down a
    little with each study, teaching several readers before its binding finally
    gives out -- name which recipe you want with `learn <recipe> from <book>`.

    A living teacher is the third source: once someone has offered to `teach` you
    something, this is how you accept. The offer lapses quickly, and both of you
    must still be in the same room, and awake, when you take it up.
    """

    key = "learn"
    locks = "cmd:all()"
    help_category = "Crafting"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        raw = self.args.strip()
        if not raw:
            caller.msg(
                "Study what? (usage: |wlearn <scroll>|n, or |wlearn <recipe> from <book>|n)"
            )
            return

        # Two syntaxes share this command:
        #   scroll:  `learn <scroll>` / `learn from <scroll>`   (F.2/F.3, unchanged)
        #   book:    `learn <recipe> from <book>`               (G.3)
        # A book holds MANY recipes, so the book form names WHICH recipe BEFORE
        # "from". The scroll's `learn from <scroll>` has nothing before "from", so
        # we distinguish on "is there text to the LEFT of a ' from ' separator".
        recipe_request = None
        if " from " in raw:
            left, _, right = raw.partition(" from ")
            if left.strip():
                recipe_request = left.strip()
                target_name = right.strip()
            else:
                target_name = right.strip()
        else:
            target_name = raw
            if target_name.lower().startswith("from "):
                target_name = target_name[5:].strip()

        if not target_name:
            caller.msg(
                "Study what? (usage: |wlearn <scroll>|n, or |wlearn <recipe> from <book>|n)"
            )
            return

        # A living teacher is the third knowledge carrier (H.1), and the only one
        # that is not an object in the student's hands. Check for a pending offer
        # BEFORE the carrier search below, which is inventory-scoped and would
        # emit its own "could not find" for a teacher standing in the room.
        # Returns True only when the input really was a teaching handshake, so a
        # `learn cloth from tome` still finds the book while an offer is pending.
        if self._learn_from_teacher(caller, recipe_request, target_name):
            return

        # Must have the carrier in hand to study it. search() messages on a miss or
        # multimatch, so a falsy return just bails.
        target = caller.search(target_name, candidates=caller.contents)
        if not target:
            return

        # The thing says what it teaches (MHD8), and only a scroll and a book
        # can. Its Attributes are not asked: every crafted thing carries the
        # name of its recipe, for `disassemble`, and a shirt was once read as a
        # scroll and used up by it.
        teaches = getattr(target, "teaches", None)
        if teaches is None:
            caller.msg(NOTHING_WRITTEN)
            return
        written = teaches()
        if not written:
            caller.msg("There's nothing to learn from that.")
            return
        if target.holds_many:
            self._learn_from_book(caller, target, written, recipe_request)
            return
        (recipe_name,) = written

        # Resolve the stamped name by EXACT key: the stamp is the canonical recipe
        # name (self.name), so no fuzzy match is wanted (a prefix collision must
        # not resolve a different recipe). A recipe since removed/renamed resolves
        # to None -> nothing to learn, and the scroll is NOT consumed: no reason to
        # burn it for vanished knowledge.
        known = knowledge.look_up_exact(recipe_name)
        if known is None:
            caller.msg("There's nothing to learn from that.")
            return

        # Common (ungated) recipes are knowledge everyone already has. `inscribe`
        # refuses to write one, so this only bites on a hand-stamped or seeded
        # scroll -- but the guard is what keeps the known-set's invariant intact:
        # it holds ADVANCED recipes only, so tagging a common one here would
        # double-list it in `recipes`. Refuse BEFORE anything is learned, and
        # don't consume.
        if known.is_common():
            caller.msg("Everyone already knows this. There's nothing to learn.")
            return

        # ALREADY known -> leave the scroll intact for someone who can still use
        # it. Read-then-write, serialised safely by the single-threaded reactor.
        if known.known_by(caller):
            caller.msg("You already know this recipe. You set the scroll aside, unread.")
            return
        known.teach(caller)

        # Committed: the knowledge is tagged, so the scroll is spent. Capture the
        # display name first (get_display_name needs a live object); delete() runs
        # exactly once, atomically against a concurrent learn.
        name = target.get_display_name(caller)
        scroll_ref = target.dbref  # a deleted object's dbref reads "#None"
        target.delete()

        # Launch Minimum L2.2: after the last write, before the first message.
        activity_log.record(
            "knowledge",
            caller,
            verb="learn",
            recipe=recipe_name,
            medium="scroll",
            carrier=scroll_ref,
        )

        caller.msg(
            f"You study the {name} and commit the |y{recipe_name}|n recipe to "
            "memory. Its work done, the scroll crumbles away."
        )

    def _learn_from_teacher(self, caller, recipe_request, target_name):
        """Accept a pending `teach` offer from a live teacher (Component H.1).

        The offer was parked on THIS character by CmdTeach as
        ndb.pending_teach = (teacher, recipe_name, expires_at). Accepting it is
        the student's half of the consent handshake: knowledge only ever moves
        because both parties typed something.

        Everything CmdTeach checked when the offer went out is re-checked here,
        because the world moved in between -- this is the barter finish() lesson
        (world/barter.py): a handshake that validates only at offer time will
        happily complete against a teacher who has since walked out of the room.

        Args:
            caller (Character): the student, i.e. the one accepting.
            recipe_request (str | None): text left of " from ", or None for the
                `learn from <teacher>` form.
            target_name (str): text right of " from " -- who/what to study.

        Returns:
            bool: True if the input was handled as a teaching handshake (taught,
                or refused with a message). False to fall through to the
                scroll/book carrier search.
        """
        pending = caller.ndb.pending_teach
        if not pending:
            return False

        teacher, recipe_name, expires_at = pending

        # A deleted teacher leaves a dangling reference that cannot be name-matched
        # at all. Drop the offer and fall through rather than raising on it.
        if not teacher or not teacher.pk:
            caller.ndb.pending_teach = None
            return False

        # Does the typed name actually mean the teacher? Let the engine's own
        # matcher decide, over a single candidate and quietly, so a non-match says
        # nothing and simply falls through to the scroll/book path.
        if not caller.search(target_name, candidates=[teacher], quiet=True):
            return False

        # Backstop re-validation. Lapsed, teacher gone from the room, or teacher
        # logged out -> the lesson quietly does not happen. We still tell the
        # STUDENT, who just typed a command and is owed an answer; what we do not
        # do is announce anything to the room or half-apply the transfer.
        if (
            time.time() > expires_at
            or teacher.location != caller.location
            or not teacher.has_account
        ):
            caller.ndb.pending_teach = None
            caller.msg("That lesson has lapsed.")
            return True

        # Nor does one who sleeps, has collapsed or lies senseless teach
        # (MHD8). The offer is left as it is: who wakes within its time can
        # still give the lesson that was agreed to.
        if teacher.is_helpless():
            caller.msg(NO_STATE_TO_TEACH.format(Teacher=names.line_start(teacher, caller)))
            return True

        # `learn from <teacher>` (no recipe named) takes the one thing on offer.
        # Naming a DIFFERENT recipe is a typo, not a second offer -- say so rather
        # than silently teaching something else.
        if recipe_request and recipe_request.lower() != recipe_name.lower():
            caller.msg(
                f"{names.line_start(teacher, caller)} offered to teach you "
                f"|w{recipe_name}|n, not |w{recipe_request}|n."
            )
            return True

        # Resolve the offered name by EXACT key (same discipline as the scroll and
        # book paths -- it is a canonical name, never user input). A recipe removed
        # or turned common since the offer went out is no longer transmissible, and
        # the common-guard is what keeps the known-set's "advanced recipes only"
        # invariant intact.
        known = knowledge.look_up_exact(recipe_name)
        if known is None or known.is_common():
            caller.ndb.pending_teach = None
            caller.msg("There's nothing to learn there.")
            return True

        # The teacher must STILL be qualified to pass this on -- the same shared
        # gate CmdTeach applied, re-run against the live teacher (completed
        # crafts, which cannot fall, but the recipe may have left the registry
        # or the teacher's knowledge since the offer). The student is not told
        # the teacher's count.
        if not known.may_be_passed_on_by(teacher):
            caller.ndb.pending_teach = None
            caller.msg(f"{names.line_start(teacher, caller)} can't teach you that.")
            return True

        # The offer has now been answered either way, so retire it BEFORE the
        # transfer: that makes a second accept a no-op instead of a re-run, and on
        # the single-threaded reactor no other command can interleave between this
        # clear and the tag write below.
        caller.ndb.pending_teach = None

        # Nothing is consumed by a lesson, so an already-known recipe costs
        # nobody anything -- we just say so to both sides.
        if known.known_by(caller):
            caller.msg("You already know this recipe. The lesson is a pleasant one anyway.")
            teacher.msg(
                f"{names.line_start(caller, teacher)} already knows |y{recipe_name}|n."
            )
            return True
        known.teach(caller)

        # Launch Minimum L2.2: the lesson is the teach event. `teach` only
        # leaves an offer (ndb.pending_teach); knowledge moves here, on the
        # student's accept, so the student is the actor and the teacher the
        # counterpart. An already-known recipe returned above: nothing moved.
        activity_log.record(
            "knowledge",
            caller,
            verb="teach",
            recipe=recipe_name,
            medium="lesson",
            counterpart=[teacher.dbref, teacher.key],
        )
        caller.msg(
            f"{names.line_start(teacher, caller)} walks you through the "
            f"|y{recipe_name}|n recipe until it sticks. You have learned it."
        )
        teacher.msg(
            f"You teach {caller.get_display_name(teacher)} the |y{recipe_name}|n recipe."
        )
        return True

    def _learn_from_book(self, caller, book, book_recipes, recipe_request):
        """Study one recipe out of a multi-recipe book (Component G.3).

        The reader names WHICH recipe (`learn <recipe> from <book>`). On a
        successful study the recipe becomes theirs and the book wears down by
        BOOK_WEAR_PER_STUDY; the study that spends the last of the binding still
        COMPLETES (the reader keeps the recipe) and only THEN does the book crumble
        -- the locked complete-then-crumble rule, so no empty husk lingers. A
        recipe the reader already knows, or one the book does not hold, wears
        nothing.
        """
        if recipe_request is None:
            held = ", ".join(book_recipes)
            caller.msg(
                "Which recipe? (usage: |wlearn <recipe> from <book>|n). "
                f"That book holds: {held}."
            )
            return

        # Match the request against the book's contents. Case-insensitive: recipe
        # names are canonical-lowercase, but a reader may type any case.
        wanted = recipe_request.lower()
        match = next((r for r in book_recipes if r.lower() == wanted), None)
        if match is None:
            held = ", ".join(book_recipes)
            caller.msg(
                f"That book doesn't hold a |w{recipe_request}|n recipe. It holds: {held}."
            )
            return

        # Resolve the canonical class by EXACT key (same discipline as the scroll
        # path). A recipe removed/renamed since the book was scribed resolves to
        # None -> nothing to learn, and the book is NOT worn: no reason to spend a
        # study on vanished knowledge.
        known = knowledge.look_up_exact(match)
        if known is None:
            caller.msg("There's nothing to learn from that.")
            return

        # Books are only scribed from advanced recipes (scribe enforces
        # requires_knowledge), so this only bites a hand-stamped/seeded book -- but
        # it keeps the known-set's "advanced only" invariant. Refuse before tagging,
        # and don't wear.
        if known.is_common():
            caller.msg("Everyone already knows this. There's nothing to learn.")
            return

        # Already known -> be kind, wear nothing, leave the book for the next reader
        # (parity with the scroll's "set aside, unread").
        if known.known_by(caller):
            caller.msg(
                "You already know this recipe. You leaf past it, leaving the book untouched."
            )
            return
        known.teach(caller)

        # Committed: the lesson took, so it costs the binding one study. Capture the
        # display name while the book is live, wear it, then decide survival. Per
        # complete-then-crumble the reader KEEPS the recipe regardless; we only
        # decide whether the book survives. apply_wear floors at 0 and logs the
        # break; is_broken reads condition <= 0. delete() runs exactly once, atomic
        # against a concurrent study on the single-threaded reactor.
        name = book.get_display_name(caller)
        book_ref = book.dbref  # a deleted object's dbref reads "#None"
        book.apply_wear(BOOK_WEAR_PER_STUDY)
        crumbled = bool(book.is_broken)
        if book.is_broken:
            book.delete()
            caller.msg(
                f"You study the {name} and commit the |y{match}|n recipe to memory. "
                "The worn binding gives out as you close it, and the book crumbles away."
            )
        else:
            caller.msg(
                f"You study the |y{match}|n recipe from the {name}, committing it to "
                "memory. The book is more thumbed for it."
            )

        # Launch Minimum L2.2: last, because the crumbling branch's delete()
        # is this path's last write and sits before that branch's message.
        activity_log.record(
            "knowledge",
            caller,
            verb="learn",
            recipe=match,
            medium="book",
            carrier=book_ref,
            crumbled=crumbled,
        )

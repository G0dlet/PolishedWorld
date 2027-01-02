"""
Shared recipe-knowledge transmission gate (Stage 3, Component F).

The written and taught knowledge channels -- `inscribe` (F, scroll), `scribe`
(G, book) and `teach` (H, live) -- all answer the same question before they let
a character pass a recipe on: *are you actually qualified to teach this one?*
Rather than copy that rule into three commands, it lives here once.

The rule (locked in the decomposition, section 2 "Delad behorighets-regel";
revised by per-recipe mastery, M3.1):

    a character may transmit a recipe iff they KNOW it AND have COMPLETED it
    at least MASTERY_TRANSMIT_THRESHOLD (5) times.

Two deliberate choices:

* Completed crafts (`char.recipe_mastery`), not the Craft skill. Until M3.1
  this read the permanent Craft skill against the recipe's `min_skill` floor;
  the floor still gates *crafting* the recipe, but no longer *passing it on*.
  The count carries over the old rule's reason for reading `.current` and not
  `.value`: it is written only by a successful `do_craft`
  (`world/crafting_base.py`), so no buff, tool or situational modifier can
  confer the standing to author a lasting scroll.

* A pure threshold, no roll. Mastery is a gate, not a gamble: if you meet the
  bar you always succeed at *writing it down* (the reader still needs the skill
  to craft from it). This matches the Legend "professional teacher" flavour
  (Legend.pdf p.72-73) without importing the Teaching skill as a gate (Teaching
  is an amplifier, deferred to BACKLOG).

Coupling note: `_can_transmit` reads the crafting contrib's private
`_RECIPE_CLASSES` registry (via `_load_recipes()` + an exact `.get`), the same
coupling `_resolve_recipe` (B.2) and `CmdDisassemble` (E.2) already carry. It is
the THIRD consumer of that registry -- logged as the one shared entry in
docs/BACKLOG.md, not a new one.

The trivial-work gate (E.2) lives here for the same reason: `routine_for()`
answers *does this recipe still teach this crafter?*, and the `ladder_top()` it
needs reads the same registry, so by the Rev 24 rule it joins the module that
already does rather than opening a new reader.

WHAT A WORD MEANS (Hearth Magic MH-T4; MHD4, MHD5)
--------------------------------------------------
    look_up(char, word)    what a typed word means to this body, or None
    look_up_exact(name)    what a written name is, or None
    match_name(word, names)    the rule for a shortened name, alone

`teach`, `learn`, `inscribe` and `scribe` ask here what is meant, whether
everyone knows it, whether a body knows it or may pass it on, and how it is
learned. Each kind of knowledge is a class in `KINDS`, and a second kind is a
second class there. `craft` and `recipes` are about recipes and never ask:
`_resolve_recipe` matches by the same rule over the recipes alone.
"""

from collections import Counter

from django.conf import settings
from evennia.contrib.game_systems.crafting.crafting import (
    _load_recipes,
    _RECIPE_CLASSES,
)

from world.recipe_mastery import MASTERY_TRANSMIT_THRESHOLD

# Used only when settings.py lacks SKILL_TRIVIAL_BAND (a stripped test settings
# file, say); the live value is read per call in trivial_band().
_DEFAULT_TRIVIAL_BAND = 30


def recipe_names():
    """
    Every canonical recipe name the registry knows.

    Returns:
        list[str]: `MongooseCraftRecipe.name` for each registered recipe,
            sorted.

    This exists so that `world/recipe_mastery.py` can union its stored counts
    with the registry without importing the contrib's private
    `_RECIPE_CLASSES` itself. BACKLOG *`CmdCraftGated` recipe-resolver
    duplication* (Rev 24) requires any new reader of that registry to live in a
    module that already reads it; this module already does, via
    `_can_transmit`.
    """
    _load_recipes()
    return sorted(_RECIPE_CLASSES)


def match_name(word, names):
    """
    The one of `names` that `word` means (MHD5), or None.

    A whole name goes before a shortened one: the name itself, else the one
    that starts with the word, else the one that has it somewhere. More than
    one fit is no fit. The rule is the crafting contrib's own (`craft()`), which `craft`
    runs at completion, so the two must agree.

    Args:
        word (str): what was typed, in lower case as the names are.
        names (iterable of str): the names there are to mean.

    Returns:
        str | None
    """
    names = list(names)
    if word in names:
        return word
    fits = ([name for name in names if name.startswith(word)]
            or [name for name in names if word in name])
    return fits[0] if len(fits) == 1 else None


def trivial_band():
    """
    How far above a recipe's floor a crafter may stand before it stops teaching.

    Returns:
        int: `settings.SKILL_TRIVIAL_BAND`, read on every call (so a change
            takes effect on @reload, as world/progression.py reads its curve),
            falling back to `_DEFAULT_TRIVIAL_BAND`, and never below 0.

    A negative band would make a recipe routine *below* its own floor, which no
    crafter can stand at; 0 is the strictest meaningful value (only the floor
    itself teaches). The band is a calibration constant, not a promise to the
    player: help text says "well above its floor", never the number.
    """
    return max(0, int(getattr(settings, "SKILL_TRIVIAL_BAND", _DEFAULT_TRIVIAL_BAND)))


def ladder_top():
    """
    The highest `min_skill` of any recipe in the registry.

    Returns:
        int: the largest `min_skill` across the registered recipe classes (a
            missing or `None` floor reads as 0), or 0 if the registry is empty.

    Read on every call, never cached: the day a higher rung lands (smithing),
    the old top rung goes routine for a crafter far above it on that commit,
    without anyone editing E.2. It is also what lets a test patch the registry.
    Twenty-nine classes make the scan free.
    """
    _load_recipes()
    return max(
        ((getattr(cls, "min_skill", 0) or 0) for cls in _RECIPE_CLASSES.values()),
        default=0,
    )


def routine_for(crafter, recipe_cls):
    """
    Return True if `recipe_cls` is routine for `crafter` -- too easy to teach.

    Args:
        crafter (Object): whoever would craft (or take apart) the recipe. Read
            through `getattr`, as `MongooseCraftRecipe._skill_value` reads it:
            an object without a `skills` handler, or without the recipe's
            skill, stands at 0.
        recipe_cls (type): a recipe class (`MongooseCraftRecipe` subclass). Its
            `min_skill` (missing/None -> 0) is the floor and its `skill_name`
            (default "craft") names the trait.

    Returns:
        bool: True iff the recipe is below the registry's top rung AND the
            crafter's permanent skill stands more than `trivial_band()` points
            above its floor. A routine recipe still crafts normally; callers
            pass `meaningful=not routine_for(...)` to the improvement roll.

    Notes:
        Why `.current` and nothing else (TD2). Progression reads `.current`,
        resolution reads `.value` (Evennia Ref section 3.5). A tool's bonus
        shifts the roll, not the crafter; a buff must not make a task harder,
        and so more instructive, than it is, and overload or tiredness must
        not make it easier; mastery's +20 is a roll term. None of them is read here, so
        none of them can move a recipe across the line.

        Why the top rung always teaches (TD3). Without the exemption a crafter
        past `top + band` would find every recipe routine and the skill frozen
        at a number the alpha reaches in weeks. With it, only the top rung
        teaches up there -- the grind as it stands, never worse -- and because
        `ladder_top()` is read live, the exemption moves itself when a higher
        rung is added. `>=` rather than `==` keeps a recipe outside the
        registry (removed, or a test fixture) with a floor above the top on the
        generous side.
    """
    floor = getattr(recipe_cls, "min_skill", 0) or 0
    if floor >= ladder_top():
        return False
    skills = getattr(crafter, "skills", None)
    trait = skills.get(getattr(recipe_cls, "skill_name", "craft")) if skills else None
    current = trait.current if trait else 0
    return current - floor > trivial_band()


def meets_floor(crafter, recipe):
    """
    Return True if `crafter` may attempt `recipe` now -- its skill floor is met.

    Args:
        crafter (Object): whoever would craft. Read through `getattr`, as
            `MongooseCraftRecipe._skill_value` reads it: an object without a
            `skills` handler, or without the recipe's skill, stands at 0.
        recipe (type or MongooseCraftRecipe): a recipe class or instance. Its
            `min_skill` (missing/None -> 0) is the floor and its `skill_name`
            (default "craft") names the trait.

    Returns:
        bool: True iff the crafter's effective skill (`.value`) is at least
            the floor.

    Notes:
        The one floor rule (Launch Minimum L3.2). `pre_craft`'s skill-gate
        calls it, and so does `recipes` when it sorts a list into "can craft"
        and "cannot craft yet", so the list cannot promise what the gate then
        refuses. It reads `.value`, unlike `routine_for` beside it: the gate
        asks "may you try right now", so a buff or penalty on the trait moves
        a recipe across the floor while it lasts. The tool modifier and the
        physical modifier (overload, fatigue level) are roll terms, not trait
        mods, and never reach it.
    """
    floor = getattr(recipe, "min_skill", 0) or 0
    skills = getattr(crafter, "skills", None)
    trait = skills.get(getattr(recipe, "skill_name", "craft")) if skills else None
    value = trait.value if trait else 0
    return value >= floor


def _can_transmit(char, recipe_name):
    """
    Return True if `char` may inscribe/scribe/teach the recipe `recipe_name`.

    Args:
        char (Character): the would-be author/teacher. Must expose
            knows_recipe() and a `recipe_mastery` handler (a puppeted
            Character always does).
        recipe_name (str): the canonical recipe-registry name
            (MongooseCraftRecipe.name, e.g. "cloth"), NOT a prototype_key. The
            caller is expected to have already resolved a user-typed name to
            this canonical form (e.g. via _resolve_recipe).

    Returns:
        bool: True iff `char` knows the recipe AND has completed it at least
            MASTERY_TRANSMIT_THRESHOLD times (`char.recipe_mastery.count`).
            False if the recipe is unknown to `char`, has been removed from the
            registry, or has been completed fewer times than that. The recipe's
            `min_skill` floor is not consulted.

    Notes:
        The "common / ungated recipe" case is intentionally NOT handled here: a
        common recipe is knowable by everyone, so there is nothing to transmit,
        which is a different message ("Everyone already knows this.") from
        "you haven't made enough of these". Callers check requires_knowledge
        first.
    """
    if not char.knows_recipe(recipe_name):
        return False

    # Exact-key resolve: recipe_name is already canonical, so no fuzzy match is
    # wanted (a prefix collision must not resolve a different recipe). A recipe
    # since removed resolves to None -> cannot be transmitted.
    _load_recipes()
    cls = _RECIPE_CLASSES.get(recipe_name)
    if cls is None:
        return False

    # Completed crafts, not the Craft skill: the count only grows through a
    # successful do_craft, so nothing temporary can lift it. See module
    # docstring.
    return char.recipe_mastery.count(recipe_name) >= MASTERY_TRANSMIT_THRESHOLD


class RecipeKnowledge:
    """
    One recipe as something to know: the first row of `KINDS`.

    Any kind answers the same: `kind`, its word; `names_for` and `exists` of
    the kind, and the rest of the one thing it holds.

    Args:
        name (str): the canonical name, which `exists`.
    """

    kind = "recipe"

    def __init__(self, name):
        self.name = name

    @classmethod
    def names_for(cls, char):
        """
        The names a word typed by `char` can mean. Every recipe, known or not:
        the refusals tell of a recipe as they always have. A kind that is not
        to be heard of leaves out what `char` does not know, so that no answer
        gives it away, a shortened name that fits two included (MHD5).
        """
        return recipe_names()

    @classmethod
    def exists(cls, name):
        """Whether `name` is, whole, one of this kind."""
        _load_recipes()
        return name in _RECIPE_CLASSES

    def is_common(self):
        """Whether everyone knows it, so that there is nothing to pass on."""
        return not getattr(_RECIPE_CLASSES[self.name], "requires_knowledge", False)

    def known_by(self, char):
        """Whether `char` has learned it."""
        return char.knows_recipe(self.name)

    def may_be_passed_on_by(self, char):
        """Whether `char` may teach it or write it down."""
        return _can_transmit(char, self.name)

    def teach(self, char):
        """Make it `char`'s. The caller has asked `known_by` first."""
        char.learn_recipe(self.name)


# The kinds of knowledge there are. No name may be in two of them (MHD5).
KINDS = (RecipeKnowledge,)


def look_up(char, word):
    """
    What `word`, typed by `char`, means among all there is to know.

    The kinds are matched together and not one after the other, so a whole
    name in any of them goes before a shortened one in another.

    Args:
        char (Character): who typed it.
        word (str): what was typed.

    Returns:
        RecipeKnowledge | None: one of `KINDS`; None when nothing fits, or
            more than one thing.
    """
    kind_of = {name: kind for kind in KINDS for name in kind.names_for(char)}
    name = match_name(word, kind_of)
    return kind_of[name](name) if name is not None else None


def look_up_exact(name):
    """
    What `name` is, when it was written by the game and not typed: a scroll's
    or a book's, or the one in a teacher's offer. Never a shortened one, which
    could mean something else than what was written.

    Args:
        name (str | None): the canonical name.

    Returns:
        RecipeKnowledge | None: one of `KINDS`; None when there is no such
            thing (any more).
    """
    for kind in KINDS:
        if kind.exists(name):
            return kind(name)
    return None


def render_recipe_detail(cls, extra_lines=None):
    """
    Render a resolved recipe class as its Needs/Tool/Skill/Time/Output detail block.

    Pure presentation: takes an already-resolved recipe CLASS and returns the
    coloured multi-line string, performing NO visibility check. The caller
    decides who may see it -- CmdRecipes (C.2) gates on known/common, a Scroll
    (F.3) gates on physical possession. Sharing one renderer keeps the `recipes`
    detail view and the `look <scroll>` view from ever drifting apart.

    Args:
        cls (type): a MongooseCraftRecipe subclass (already resolved by the
            caller, e.g. via _resolve_recipe or an exact registry get).
        extra_lines (iterable of str, optional): already-formatted lines to
            insert directly after the Skill line. CmdRecipes passes the
            viewer's own lines here -- whether the recipe still teaches them
            (Trivial Work T3.1), then their mastery lines (M4.2); the scroll
            path passes nothing. The renderer stays viewer-independent: it never reads a
            character, it only places what the caller computed. A per-viewer
            line computed in here would reach every reader of a scroll.

    Returns:
        str: the formatted, Evennia-coloured detail block. The leading newline
            is intentional -- it spaces the block off from a command prompt or a
            preceding description line.
    """
    # Ingredients: consumable_tags is a flat list where duplicates encode
    # quantity (["fiber","fiber","fiber"] -> 3x fiber). Counter preserves
    # first-seen order (py3.7+), so display order matches declaration order.
    tags = list(getattr(cls, "consumable_tags", []) or [])
    if tags:
        counts = Counter(tags)
        needs = ", ".join(f"{qty}x {tag}" for tag, qty in counts.items())
    else:
        needs = "nothing"
    # And what is asked for that is not carried: a roast's fire (Food FO-T11).
    if getattr(cls, "card_needs", None):
        needs = f"{needs}, and {cls.card_needs}"

    # Tool: a single optional tag or None. Tools are never hard-required --
    # absence only costs the -20 improvised modifier -- so we say "optional".
    tool_tag = getattr(cls, "tool_tag", None)
    tool = (
        f"{tool_tag} (optional; improvising takes a penalty)"
        if tool_tag
        else "none needed"
    )

    floor = getattr(cls, "min_skill", 0) or 0
    skill = f"Craft {floor}% minimum" if floor > 0 else "no minimum"

    # Time: the realtime wait the `craft` command imposes before the craft
    # resolves (Epic A), shown so the cost is visible before a player commits
    # to it. Read directly, not via getattr like the lines above: the base
    # class defines craft_duration and TestOneKnob holds every recipe to > 0,
    # so a default here could only ever show a number `craft` does not wait.
    # Plain seconds rather than work's _format_wait: world/ does not import
    # from commands/ (see world/timed_actions.py). Under a minute the two
    # read the same; a longer craft would read "90 seconds", still true.
    duration = f"{cls.craft_duration} seconds"

    # Output: output_prototypes holds prototype KEYS, not display names.
    # Prettify the key (underscores -> spaces) for now; resolving the
    # prototype's real key/desc and correct article/pluralisation (e.g.
    # "a pair of leather boots") is deferred -> docs/BACKLOG.md.
    # A key that repeats is counted in the Needs line's form ("2x bandage";
    # Healing HL-T5, the first recipe with two of one product). A key that
    # appears once is shown as before.
    # A recipe whose number follows the roll says so itself (card_output,
    # Projectiles PJ-T4): counting its list would show one sling bullet where
    # a success gives ten.
    outputs = list(getattr(cls, "output_prototypes", []) or [])
    produced = getattr(cls, "card_output", None) or ", ".join(
        (f"{qty}x " if qty > 1 else "") + key.replace("_", " ")
        for key, qty in Counter(outputs).items()
    ) if outputs else "something"

    lines = [
        f"\n|w{cls.name.title()}|n",
        "|g" + "=" * 50 + "|n",
        f"  |wNeeds:|n   {needs}",
        f"  |wTool:|n    {tool}",
        f"  |wSkill:|n   {skill}",
        *(extra_lines or ()),
        f"  |wTime:|n    {duration}",
        f"  |wOutput:|n  {produced}",
        "|g" + "=" * 50 + "|n",
    ]
    return "\n".join(lines)


def render_recipe_detail_by_name(recipe_name):
    """
    Resolve a canonical recipe name and render its detail block, or None.

    A name-taking wrapper around render_recipe_detail that keeps ALL access to
    the contrib's private _RECIPE_CLASSES registry inside this module. The Scroll
    typeclass (F.3) holds only a stamped name (obj.db.recipe), not a class; by
    resolving here it calls this and never touches the registry itself, so the
    scroll does not become yet another registry consumer (the coupling is logged
    once in docs/BACKLOG.md).

    Exact-key resolve: the caller passes a canonical stamp (written by inscribe),
    not user input, so no fuzzy match is wanted -- a prefix collision must not
    mis-resolve. A blank, unknown, or since-removed name returns None so the
    caller can fall back to showing just the base description.

    Args:
        recipe_name (str | None): the canonical recipe name, or a falsy value.

    Returns:
        str | None: the detail block, or None if there is nothing to render.
    """
    if not recipe_name:
        return None
    _load_recipes()
    cls = _RECIPE_CLASSES.get(recipe_name)
    if cls is None:
        return None
    return render_recipe_detail(cls)

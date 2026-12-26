"""
One-off character data migrations for PolishedWorld.

at_object_creation only runs for NEW objects, so any skill/attribute added
there must be backfilled separately onto characters that already exist.
These helpers are ad-hoc and meant to be run once after such a change.

Design rule: keep every migration IDEMPOTENT -- safe to run more than once
without clobbering player progress. This matters specifically because
TraitHandler.add(force=True) (the default) does remove()+recreate on an
existing trait, which would wipe a skill's `current` value. We therefore
guard each grant with an explicit "does it already exist?" check.

Run in-game (recommended -- same process as the live game):
    @py from world.character_migrations import backfill_hunting; backfill_hunting()

Run from a stopped server's shell:
    evennia shell
    >>> from world.character_migrations import backfill_hunting
    >>> print(backfill_hunting())
"""

from evennia.contrib.rpg.rpsystem import RPSystemCmdSet
from evennia.utils import logger

from typeclasses.characters import Character
from world import skill_base
from world.sdesc import PLACEHOLDER


# Keep in sync with the matching self.skills.add("hunting", ...) call in
# Character.at_object_creation. Single source of truth for the backfill so a
# backfilled character is byte-for-byte identical to a freshly created one.
#
# ⚠️ NO "max" KEY (Stage 4.5, D.2, P-7). It was 100 and it is deliberately
# absent, not accidentally missing. A CounterTrait with max set clamps inside
# its own setter, so a backfilled character carrying max=100 would have its
# `.current` silently pinned at 100 while its lifetime XP kept climbing --
# breaking `.current == level_for_xp(total)` in the one place no reader looks.
# Character.improve_skill_on_use repairs pre-D.2 traits on first use; this file
# must not manufacture new ones for it to repair.
HUNTING_SKILL_DEFAULTS = {
    "trait_type": "counter",
    "base": 25,
    "current": 25,
    "mod": 0,
    "min": 0,
    # The same ladder creation stores (BD-T5b).
    "descs": skill_base.ladder("hunting"),
}


def backfill_hunting():
    """
    Grant the 'hunting' skill to every existing character that lacks it.

    Idempotent: characters that already have 'hunting' are skipped, preserving
    any skill progress (see module docstring re: force=True). Safe to re-run.

    all_family() is used so the migration also covers any future Character
    subclasses, not just the exact base typeclass.

    Returns:
        str: Human-readable summary (granted vs. skipped), wrapped as a string
            so it prints cleanly from @py without being parsed as (text, opts).
    """
    granted, skipped = [], []

    for char in Character.objects.all_family():
        try:
            if char.skills.get("hunting") is not None:
                skipped.append(char.key)
                continue
            char.skills.add("hunting", "Hunting", **HUNTING_SKILL_DEFAULTS)
            granted.append(char.key)
        except Exception as err:
            # One broken character must not abort the whole batch.
            skipped.append(f"{char.key} (ERROR: {err})")

    return (
        f"backfill_hunting: granted to {len(granted)} character(s) {granted}; "
        f"skipped {len(skipped)} {skipped}."
    )


# ---------------------------------------------------------------------------
# Names (Stage 5, NM-T4): the rpsystem contrib's data on older characters
# ---------------------------------------------------------------------------

# OQ-NM6: one placeholder for every character made before the short
# description had a source. Lower case, because the contrib and $You() add
# the capital where a sentence starts.
NAMES_PLACEHOLDER_SDESC = PLACEHOLDER   # world/sdesc.py since NM-T15

# The contrib's own default (rpsystem.py:1567). Nobody chose it, so a character
# that has it is treated as one that has none.
CONTRIB_DEFAULT_SDESC = "A normal person"

# What ContribRPObject / ContribRPCharacter.at_object_creation write
# (rpsystem.py:1322-1324, :1560-1562), with the values they write.
_NAMES_ATTRIBUTE_DEFAULTS = (
    ("_recog_ref2recog", dict),
    ("_recog_obj2recog", dict),
    ("pose", lambda: ""),
    ("pose_default", lambda: "is here."),
)


def backfill_names():
    """
    Give every existing character what the rpsystem contrib writes at creation.

    Names NM-T4 (Combat Decomposition NM8, OQ-NM6, Names UQ7). For each
    character in `Character.objects.all_family()`:

    * the two recog dictionaries, when missing. This is the one that matters:
      `RecogHandler.add` (rpsystem.py:836-837) writes into
      `attributes.get(name, default={})`, and with no Attribute that default
      is never saved -- a recog would last until the next reload;
    * `pose` and `pose_default`, when missing;
    * the placeholder short description, when `_sdesc` is missing, empty or
      the contrib's own *A normal person*;
    * no persistent `RPSystemCmdSet` (NM-T2 takes it off new characters).

    Idempotent: nothing a character already has is touched, and a second run
    reports `changed 0`. One broken character does not stop the batch.

    Returns:
        str: a summary for `@py ...; self.msg(backfill_names())`.
    """
    changed, unchanged, errors = [], 0, []

    for char in Character.objects.all_family():
        try:
            done = []
            for name, default in _NAMES_ATTRIBUTE_DEFAULTS:
                if not char.attributes.has(name):
                    char.attributes.add(name, default())
                    done.append(name)

            if char.attributes.get("_sdesc") in (None, "", CONTRIB_DEFAULT_SDESC):
                # Through the handler, so a loaded character's cache follows.
                char.sdesc.add(NAMES_PLACEHOLDER_SDESC)
                done.append("_sdesc")

            if char.cmdset.has(RPSystemCmdSet):
                char.cmdset.remove(RPSystemCmdSet)
                done.append("rpsystem_cmdset")

            if done:
                # A loaded character's handler may hold the unsaved dicts the
                # default gave it; read the stored ones back.
                char.recog._cache()
                changed.append(f"{char.key} ({', '.join(done)})")
            else:
                unchanged += 1
        except Exception as err:
            logger.log_trace(f"backfill_names: {getattr(char, 'key', char)!r}")
            errors.append(f"{getattr(char, 'key', char)} (ERROR: {err})")

    return (
        f"backfill_names: changed {len(changed)} {changed}; "
        f"unchanged {unchanged}; errors {len(errors)} {errors}."
    )


# ---------------------------------------------------------------------------
# The body (Stage 5, BD-T5): Resilience, Evade, Unarmed and Brawn
# ---------------------------------------------------------------------------


def backfill_combat_skills():
    """
    Give every existing character the four combat skills it lacks.

    Body decomposition BD-T5 (lock BD6; Legend core p. 14). For each
    character in `Character.objects.all_family()` and each key of
    `skill_base.COMBAT_SKILL_TRAITS` the character has no trait for, the
    trait is added exactly as `Character.at_object_creation` adds it
    (`skill_base.trait_kwargs`), with `base` and `current` at the sum of the
    character's OWN characteristics. Not a flat default, as
    `backfill_hunting` used before character creation existed: a character
    who chose CON 14 gets Resilience 28.

    A skill that is present is left as it is, whatever its value, which is
    what makes a second run idle (the module docstring on `force=True`). A
    character whose base cannot be worked out for a missing skill -- it has
    no such characteristic -- is skipped whole and named, so no character is
    left with three of the four. Until it is backfilled, every reader still
    gets its base through `skill_base.value_of` (BD6's net).

    Nothing is written to `skill_xp`: an absent entry is derived on read from
    the skill's `.current` (CC5/CC7).

    Multiplayer: one synchronous call on Twisted's single-threaded reactor;
    no command runs between two of its writes. A connected character's
    `skills` and `progress` show the four on the next read.

    Returns:
        str: a summary for `@py ...; self.msg(backfill_combat_skills())`.
    """
    changed, unchanged, skipped, errors = [], 0, [], []

    for char in Character.objects.all_family():
        try:
            missing = [
                key for key in skill_base.COMBAT_SKILL_TRAITS
                if char.skills.get(key) is None
            ]
            if not missing:
                unchanged += 1
                continue

            # Every base before the first write, so a refusal writes nothing.
            kwargs = {key: skill_base.trait_kwargs(char, key) for key in missing}
            no_base = [key for key in missing if kwargs[key] is None]
            if no_base:
                skipped.append(f"{char.key} (no base for {', '.join(no_base)})")
                continue

            for key in missing:
                name = skill_base.COMBAT_SKILL_TRAITS[key]["name"]
                char.skills.add(key, name, **kwargs[key])
            changed.append(f"{char.key} ({', '.join(missing)})")
        except Exception as err:
            # One broken character must not abort the whole batch.
            logger.log_trace(f"backfill_combat_skills: {getattr(char, 'key', char)!r}")
            errors.append(f"{getattr(char, 'key', char)} (ERROR: {err})")

    return (
        f"backfill_combat_skills: changed {len(changed)} {changed}; "
        f"unchanged {unchanged}; skipped {len(skipped)} {skipped}; "
        f"errors {len(errors)} {errors}."
    )


# ---------------------------------------------------------------------------
# One skill every character has: First Aid (HL-T4) and Fishing (FI-T6)
# ---------------------------------------------------------------------------


def _backfill_skill(label, key, name):
    """
    Give every existing character one skill trait it lacks.

    What `backfill_first_aid` and `backfill_fishing` share. For each character
    in `Character.objects.all_family()` without a trait for `key`, the trait
    is added exactly as `Character.at_object_creation` adds it
    (`skill_base.trait_kwargs`), with `base` and `current` at the sum of the
    character's OWN two characteristics.

    A trait that is present is left as it is, whatever its value, which is
    what makes a second run idle (the module docstring on `force=True`). A
    character whose base cannot be worked out -- it lacks one of the two
    characteristics -- is skipped and named. Nothing is written to
    `skill_xp`: an absent entry is derived on read from the skill's
    `.current` (CC5/CC7).

    Multiplayer: one synchronous call on Twisted's single-threaded reactor;
    no command runs between two of its writes. A connected character's
    `skills`, `progress` and `sheet` show the skill on the next read.

    Args:
        label (str): the calling backfill's name, for the summary and the log.
        key (str): the skill's trait key, one `skill_base.trait_kwargs` takes.
        name (str): the trait's name, as a player reads it.

    Returns:
        str: the summary the calling backfill returns.
    """
    changed, unchanged, skipped, errors = [], 0, [], []

    for char in Character.objects.all_family():
        try:
            if char.skills.get(key) is not None:
                unchanged += 1
                continue
            kwargs = skill_base.trait_kwargs(char, key)
            if kwargs is None:
                skipped.append(f"{char.key} (no base for {key})")
                continue
            char.skills.add(key, name, **kwargs)
            changed.append(char.key)
        except Exception as err:
            # One broken character must not abort the whole batch.
            logger.log_trace(f"{label}: {getattr(char, 'key', char)!r}")
            errors.append(f"{getattr(char, 'key', char)} (ERROR: {err})")

    return (
        f"{label}: changed {len(changed)} {changed}; "
        f"unchanged {unchanged}; skipped {len(skipped)} {skipped}; "
        f"errors {len(errors)} {errors}."
    )


def backfill_first_aid():
    """
    Give every existing character the First Aid trait it lacks, at INT + DEX.

    Healing decomposition HL-T4 (lock HL2; Legend core p. 14). What it does to
    each character is `_backfill_skill`'s.

    Why it matters beyond the sheet: `chargen.apply_allocation` refuses a
    character with a base pair and no trait, and First Aid's pair is in
    `chargen.SKILL_BASE_PAIRS`. Until it is backfilled, a reader still gets
    the base through `skill_base.value_of` (BD6's net).

    Returns:
        str: a summary for `@py ...; self.msg(backfill_first_aid())`.
    """
    return _backfill_skill(
        "backfill_first_aid", "first_aid",
        skill_base.FIRST_AID_TRAITS["first_aid"]["name"],
    )


def backfill_fishing():
    """
    Give every existing character the Fishing trait it lacks, at POW + CON.

    Fishing Decomposition FI-T6 (FID10; Fishing Design FD5). What it does to
    each character is `_backfill_skill`'s; why it is run before anyone logs in
    is `backfill_first_aid`'s: a character still in its creation menu is
    refused by `chargen.apply_allocation` until it has the trait.

    Returns:
        str: a summary for `@py ...; self.msg(backfill_fishing())`.
    """
    return _backfill_skill(
        "backfill_fishing", "fishing",
        skill_base.FISHING_TRAITS["fishing"]["name"],
    )


# ---------------------------------------------------------------------------
# The skill ladders (Stage 5, BD-T5b): bands that start where they say
# ---------------------------------------------------------------------------


def backfill_skill_ladders():
    """
    Give every existing character's skills the ladders creation stores now.

    Body decomposition BD-T5b; BACKLOG *`descs` tables are read as upper
    bounds but shaped like lower bounds*, decided for the skills 2026-11-22.
    A skill's six words belong to the bands 0-19, 20-39, 40-59, 60-79, 80-94
    and 95 upward. The traits contrib reads a `descs` key as an inclusive
    upper bound, and the five older skills were keyed by band bottoms
    (0/20/40/60/80/95), so they read one rung early. A trait keeps the table
    it was created with; this writes `skill_base.ladder(key)` onto every
    skill a character has whose stored table differs.

    Only the table is written, through the trait's own `descs` setter:
    `base`, `current` and `mod` are not touched, no trait is removed or
    re-added (the module docstring on `force=True`), no skill is invented
    for a character that lacks it, and nothing is written to `skill_xp`.
    A skill whose table is already the ladder is left alone, so a second
    run reports `changed 0`.

    What a player sees change: the word beside a skill between two bands
    (Athletics 25 read *capable*, now *weak*), and the "reaches a new tier"
    line, which now comes at 20, 40, 60, 80 and 95. No roll reads a word.

    Multiplayer: one synchronous call on Twisted's single-threaded reactor;
    no command runs between two of its writes.

    Returns:
        str: a summary for `@py ...; self.msg(backfill_skill_ladders())`.
    """
    changed, unchanged, errors = [], 0, []

    for char in Character.objects.all_family():
        try:
            done = []
            for key in sorted(skill_base.SKILL_LADDERS):
                skill = char.skills.get(key)
                if skill is None:
                    continue
                wanted = skill_base.ladder(key)
                stored = skill.descs
                if stored is not None and list(stored.items()) == list(wanted.items()):
                    continue
                skill.descs = wanted
                done.append(key)
            if done:
                changed.append(f"{char.key} ({', '.join(done)})")
            else:
                unchanged += 1
        except Exception as err:
            # One broken character must not abort the whole batch.
            logger.log_trace(f"backfill_skill_ladders: {getattr(char, 'key', char)!r}")
            errors.append(f"{getattr(char, 'key', char)} (ERROR: {err})")

    return (
        f"backfill_skill_ladders: changed {len(changed)} {changed}; "
        f"unchanged {unchanged}; errors {len(errors)} {errors}."
    )

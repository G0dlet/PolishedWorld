"""
world/melee.py
==============
Close combat (Combat Design §4.16, ML1-ML21; the Close Combat
Decomposition, slice ML). Born at ML-T9 with no code: the questions the
fight asks a body are answered by the body itself. Its first reader,
`fighting_with`, came with ML-T10.

WHAT A BODY ANSWERS (MLD8)
--------------------------
`Character` and `Creature` carry the same readers by the same names, as
CE9 gave them `apply_health_damage`:

    armour_at(location)   -> int, the Armour Points at one Hit Location
    evade_value()         -> Evade %, or None for a body that does not defend
    combat_actions_max()  -> the body's own pool, without a shield's one
    is_helpless()         -> collapsed or senseless, read without waking
    physical_modifier()   -> the roll's physical penalty; 0 for a creature
    note_fought()         -> the stamp (ML13); nothing on a creature
    attempt_skill_improvement(skill_key, outcome, meaningful=True)
                          -> the improvement's gate; None on a creature

This module never asks for the class. A census,
tests/test_melee_census.py, holds it and commands/melee_commands.py free
of `isinstance`, `inherits_from` and `is_typeclass`: the fourth guard
beside ML6's three, which ML-T13 writes there.

WHAT IS FOUGHT WITH (MLD6, ML11, ML13)
--------------------------------------
    fighting_with(body)   -> FightingWith(style, main, second, outside)

One reader answers the style, the main weapon and the second hand, from
`gear.held` alone, so a useless arm is already an empty hand (GR22). An
item's kind is its weapon row (`gear.weapon`), never its class. The rules,
in the order they are read:

1. An item held in both hands (a two-handed row) is one item.
2. The main weapon is the first item, right hand before left, that is
   usable and has a row in `combat_styles.STYLES` with its type and hand
   among the styles that are not ranged. No row's main type is a shield
   (a style *Shield* was rejected by MLD6), so a shield is never the main
   weapon beside a weapon: the table says it, not a line here. A bow or a
   sling is never the main weapon: the book gives it no close-combat use
   (core p. 140), so it is held outside the style.
3. The second hand counts only when the style names a `second` type and
   the other item is of that type and usable (ML11).
4. With no main weapon, a usable shield is the main item, right before
   left, and the style is the best by `skill_base.value_of` of those that
   name a shield as `second`, ties in the table's order, a value of None
   lowest. It has no second hand: another shield is held outside.
5. Nothing usable: style None, which is Unarmed (ML13).
6. `outside` is everything else held, right before left: a broken weapon,
   a torch, the shield beside a knife. What to tell the player of it is
   the caller's (ML-T14).

A creature holds nothing and is Unarmed. No trait is made here: the caller
that rolls calls `skill_base.ensure_style`.

NOT HERE YET
------------
    the pool        Combat Actions as a count and a stamp (ML-T11)
    modifiers       the blow's situational rows (ML-T12)
    exchange        one blow between two bodies (ML-T13)

Each task takes its line out when it lands.
"""

from typing import NamedTuple

from world import combat_styles, gear, skill_base

_SHIELD = "shield"


class FightingWith(NamedTuple):
    """What a body fights with (MLD6): see the module docstring."""

    style: str | None
    main: object
    second: object
    outside: tuple


def _close_style(row):
    """The key of the close-combat style for a weapon row, or None."""
    for key, style in combat_styles.STYLES.items():
        if (
            not style["ranged"]
            and style["main"] == row["weapon_type"]
            and style["hand"] == row["hand"]
        ):
            return key
    return None


def _is_type(obj, weapon_type):
    """True for a usable item whose weapon row is of `weapon_type`."""
    row = gear.weapon(obj)
    return row is not None and row["weapon_type"] == weapon_type and gear.usable(obj)


def _best_shield_style(body):
    """The style a shield alone is fought with (MLD6): the best that names one."""
    best, best_value = None, None
    for key, style in combat_styles.STYLES.items():
        if style["ranged"] or style["second"] != _SHIELD:
            continue
        value = skill_base.value_of(body, key)
        if best is None or (value is not None and (best_value is None or value > best_value)):
            best, best_value = key, value
    return best


def fighting_with(body):
    """
    The style, the main item, the second hand and what is held outside them.

    Args:
        body (Object): a character or a creature.

    Returns:
        FightingWith: `style` a key of `combat_styles.STYLES` or None for
            Unarmed; `main` and `second` items or None; `outside` a tuple.
    """
    hands = gear.held(body)
    items = []
    for hand in gear.HANDS:
        obj = hands[hand]
        if obj is not None and obj not in items:
            items.append(obj)

    style = main = second = None
    for obj in items:
        row = gear.weapon(obj)
        if row is None or not gear.usable(obj):
            continue
        style = _close_style(row)
        if style is not None:
            main = obj
            break

    if main is not None:
        wanted = combat_styles.STYLES[style]["second"]
        if wanted is not None:
            second = next(
                (obj for obj in items if obj is not main and _is_type(obj, wanted)), None)
    else:
        main = next((obj for obj in items if _is_type(obj, _SHIELD)), None)
        if main is not None:
            style = _best_shield_style(body)

    outside = tuple(obj for obj in items if obj is not main and obj is not second)
    return FightingWith(style, main, second, outside)

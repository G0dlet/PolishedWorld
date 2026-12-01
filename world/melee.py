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

THE POOL (CT4, ML8 (3), ML11, MLD7)
-----------------------------------
    ROUND_SECONDS          CT2's dial, 5 to start (core p. 125)
    pool_size(body)        -> combat_actions_max(), one more for a second hand
    beat_seconds(body)     -> the round over the size; None for no pool
    actions_left(body)     -> the count now
    spend(body)            -> True, or False when none is left
    forfeit(body, count)   -> Lose Balance, Stunned; never below 0

A body's Combat Actions are `ndb.melee_pool`, a tuple `(count, stamp)`. A
full pool has no record, so a body nothing has touched is full and a full
pool never carries an old stamp. The read refills the whole beats since the
stamp and moves the stamp by them, so the part of a beat is kept; at the
ceiling it takes the record away, and a read that changes nothing writes
nothing. The beats are counted as `elapsed * size // ROUND_SECONDS`,
multiplied and not divided by the beat: 5 / 3 is a float a hair high, and
three beats of it floored to two. `spend` from a full pool stamps now.

No timer runs for it (ML6; CT7): the pool is refilled at the read, and a
reload empties `ndb`, so every pool is full when every fight ends.

The clock is `_now()`, the server's runtime, as the wound clocks' is (HL11):
the fight's own, which the tests patch, not `wounds._now`.

The size is the body's own and one more when `fighting_with` gives a second
hand (ML11), read at every call, so a shield taken up or put down counts at
the next read (ML6). A shield alone has no second hand and gives none: the
book ties the bonus to the off hand beside a main weapon (core p. 124,
*Missing Weapons*) and gives one-handed styles none. A body whose own is 0
does not defend (MLD8): no pool and no beat, with a shield or without.

NOT HERE YET
------------
    modifiers       the blow's situational rows (ML-T12)
    exchange        one blow between two bodies (ML-T13)

Each task takes its line out when it lands.
"""

from typing import NamedTuple

from evennia.utils import gametime

from world import combat_styles, gear, skill_base

_SHIELD = "shield"

# CT2: the book's five-second round (core p. 125), a calibration constant
# that starts at 5 and is set by playtest. The beat is this over the pool's
# size. The wound modules' round constants are not it (WN3's reason).
ROUND_SECONDS = 5

_POOL = "melee_pool"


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


def _now():
    """
    The server's runtime, `gametime.runtime()`: the fight's one reader of
    *now*, for the pool's stamp. It stands still while the server is down,
    as the wound clocks' does (HL11). Tests patch this function.
    """
    return gametime.runtime()


def pool_size(body):
    """
    The pool's ceiling: the body's own Combat Actions, and one more when
    `fighting_with` gives a second hand (ML11). Read at every call (ML6).

    Args:
        body (Object): a character or a creature.

    Returns:
        int: 0 for a body whose own is 0, which does not defend (MLD8).
    """
    own = body.combat_actions_max()
    if own == 0:
        return 0
    return own + (1 if fighting_with(body).second is not None else 0)


def beat_seconds(body):
    """
    The beat: the round over the pool's size (CT2).

    Args:
        body (Object): a character or a creature.

    Returns:
        float or None: None for a body with no pool, which has no beat.
    """
    size = pool_size(body)
    return ROUND_SECONDS / size if size else None


def actions_left(body):
    """
    The Combat Actions left now: the stored count and one for every whole
    beat since the stamp, never above the size (CT4, ML8 (3)). The stamp
    moves by the beats counted; at the ceiling the record is taken away; a
    read that changes nothing writes nothing.

    Args:
        body (Object): a character or a creature.

    Returns:
        int: the size for a body with no record; 0 for a body with no pool.
    """
    size = pool_size(body)
    if size == 0:
        return 0
    record = body.ndb.melee_pool
    if record is None:
        return size
    count, stamp = record
    beats = int((_now() - stamp) * size // ROUND_SECONDS)
    if count + beats >= size:
        body.nattributes.remove(_POOL)
        return size
    if beats > 0:
        count += beats
        body.ndb.melee_pool = (count, stamp + beats * ROUND_SECONDS / size)
    return count


def _take(body, left, count):
    """Write `left - count`, keeping the stamp, or now from a full pool."""
    record = body.ndb.melee_pool
    stamp = _now() if record is None else record[1]
    body.ndb.melee_pool = (left - count, stamp)


def spend(body):
    """
    Take one Combat Action, for an attack or a parry (CT4).

    Args:
        body (Object): a character or a creature.

    Returns:
        bool: True when one was taken; False when none was left, and
            nothing changes.
    """
    left = actions_left(body)
    if left == 0:
        return False
    _take(body, left, 1)
    return True


def forfeit(body, count):
    """
    Take `count` Combat Actions, never below 0: *Lose Balance* and a
    creature's *Stunned* (MLD7). What is left is not said.

    Args:
        body (Object): a character or a creature.
        count (int): how many the rule takes.
    """
    left = actions_left(body)
    taken = min(count, left)
    if taken > 0:
        _take(body, left, taken)

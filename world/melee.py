"""
world/melee.py
==============
Close combat (Combat Design §4.16, ML1-ML21; the Close Combat
Decomposition, slice ML). Born at ML-T9 with no code: the questions the
fight asks a body are answered by the body itself. Its first reader,
`fighting_with`, came with ML-T10; the exchange with ML-T13a, what it
teaches with ML-T13b, the beat with ML-T14a, and what is said of a blow
with ML-T15.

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
beside ML6's three, of which ML-T13a writes the first there.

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

THE BLOW'S MODIFIERS (ML10, ML13, HB1, HB3)
-------------------------------------------
    modifiers(attacker, defender, weapon, parry=None)
                           -> Modifiers(attack, defence, helpless)

One function sums the situational rows that apply to a blow (ML10). A row
is a function of the same four arguments answering `(attack, defence)`,
and `_ROWS` sums them in order; DR adds *prone* as a row (OQ-ML1). What is
not a number is not a row: prone's *no Evade* belongs to the choice of
defence. Three rows:

1. `_physical` -- each body's `physical_modifier()` on its own side (ML13).
2. `_minimum` -- MINIMUM_PENALTY, -5, a point of STR and of DEX under the
   item's row, when attacking and parrying with it (core p. 101): the
   attacker's for `weapon`, the defender's for `parry`. A characteristic is
   read as `gear._meets` and `body.derived` read it, `int(stat.value)`; a
   minimum of None, no item, no row or no `stats` is 0.
3. `_surprised` -- SURPRISED_BONUS, +20, to the attack while the
   defender's `ndb.melee_surprised_until` is after `_now()` (HB3; core
   p. 135, *Target surprised*). ML-T24 writes the stamp, a round long;
   until then this row reads a stamp nobody sets. It only reads: an old
   stamp is harmless, and expires by being read (MLD7's form).

`helpless` is the defender's `is_helpless()`, read once: a critical with
no roll (HB1), not a number. The sums are counted all the same, and it
changes neither. The attacker's own state is the command's bar (HB2,
MLD2), not the blow's.

`weapon` and `parry` are the caller's -- what strikes from `fighting_with`,
what parries from the choice of defence (ML12) -- so this function never
chooses the defence. A creature asks no question of its own: its 0 comes
from its readers (MLD8) and, for the minimum, from having no `stats`, not
from a rule; a creature given characteristics and an item would pay it.

THE EXCHANGE (ML1, ML6, ML13, ML18, MLD3, MLD8)
-----------------------------------------------
    exchange(attacker, defender) -> Exchange or None

One blow between two bodies, in one synchronous call: no `yield` and no
`delay` between the attack roll and the last write (ML6 (1); the census in
tests/test_melee_census.py). In this order:

1. What the attacker fights with, `fighting_with`: the style, or None for
   Unarmed, and the weapon, or None.
2. The attacker's Combat Action, `spend`. None left: the answer is None and
   nothing is written. Who checks a pool before striking is the caller's.
3. The defence, chosen before the die (ML12): HELPLESS for a body
   `is_helpless()` says is, which spends nothing; NONE when the defender's
   `spend` finds nothing; PARRY with the larger of the style's main item
   and its second hand (`fighting_with`; the main one at the same size),
   unless the hands hold nothing the style covers or that item is two
   sizes or more under the attacking weapon, which is EVADE (core pp. 129,
   136). A parry that stops half is a parry. PARRY and EVADE have spent
   one, and a parry spends it even against a miss (p. 128; p. 129's choice
   to withhold it is a player's). A creature holds nothing and Evades
   (ML1). An EVADE, won, lost or a stalemate, puts the defender's next
   attack off a beat (`_put_off`, the hold; p. 136, MLD7). No body is
   prone before DR (ML10), so nothing here forbids an Evade.
4. `modifiers(attacker, defender, weapon, parry)`, now that the parry is
   known. `is_helpless` is read again inside it, at the same moment, by a
   reader that writes nothing; the defence is chosen from the first read.
5. The rolls (MLD3). A style is made a trait at its first use (BD3,
   `skill_base.ensure_style`) and read by `value_of`; Unarmed is `unarmed`;
   Evade is the defender's `evade_value()`. HELPLESS rolls nothing: a hit,
   the attacker's, two levels (critical over failure). EVADE is
   `opposed_check`, which takes the over-100 excess off both; its winner
   hits, and its levels are `compare_levels` on the two results, so a win
   at the same level gives none. PARRY rolls `skill_check` for each side,
   NONE for the attack alone against an automatic FAILURE (p. 131); the
   attack's success hits, and `compare_levels` gives the winner and the
   levels. The attack is rolled once. A fumble is a plain failure (MLD12).
6. On a hit, the damage, worked out and not yet written (ML13, ML18): the
   weapon's dice or Unarmed's 1D3 (`UNARMED_DAMAGE`) and the attacker's
   Damage Modifier, rolled through the Dice contrib
   (`evennia.contrib.rpg.dice.roll`), never below 0; a parry made takes
   off all of it at the attacker's size or above, half rounded up one size
   under, none two or more under (core p. 129, `SIZES`; Unarmed is Small,
   p. 128); the location is rolled here on the 1D20 and named to the door
   (MLD8); the defender's `armour_at` there is taken off.
7. The writes, the door last (ML6): a use of the attacker's weapon on a hit
   and of the parrying item on a parry made against a hit
   (`gear.wear_weapon`; a miss, a dodge and a parry against a miss wear
   nothing, ML13); both bodies' `note_fought()`; the lessons (ML20), each
   body's own roll through its own `attempt_skill_improvement`, whose
   30-second gate per skill is CS4's: the attack teaches the style, or
   Unarmed, on a hit; the defence teaches Evade on an Evade won, the
   winner's own dict (`opposed_check`'s contract), and the parry's style on
   a parry made, against a hit or a miss alike, since the book rolls it for
   the levels either way (p. 129); a helpless body's critical rolls no die
   and teaches nothing (HB1), and a creature's gate answers None (MLD8);
   `meaningful` is the default, as the hunt's is; then, only for damage left
   above 0, the defender's `apply_health_damage` with the location, the
   attacker as `source` and the attack roll as `made`. A helpless body's
   door is handed a critical built at the top of the band for the attack's
   target (`_automatic_critical`), since HB1 rolls no die and ML18 hands
   the door a roll; the record's `attack` stays None.

`Exchange` is the record the lines are chosen from (ML-T15): the style,
the weapon, the defence and the parrying item, the modifiers, the attack
and defence rolls, the winner and the levels, whether it hit, the location,
the damage rolled, parried, stopped by armour and let through, the door's
answer, and each body's lesson: the improvement engine's answer or None,
which `_say` hands to `_improvement_feedback`. Resilience's lesson
is the wound module's (WN8), in the door's answer, under each wound's
`test` as `improved`.

THE FIGHT (CT1-CT7, ML3, ML8, ML12, ML19, MLD2, MLD7)
-----------------------------------------------------
    begin(attacker, target)    -> the slot's marker, or None
    turn_to(attacker, target)  -> a running fight's new target
    opening_wait(body)         -> seconds before the first blow
    tactics_of(body)           -> GUARDED or AGGRESSIVE
    intent_of(body)            -> Intent(marker, target), or None
    attackers_of(target)       -> who attacks it, read from the room

A fight is the attacker's timed action (CT6): the slot's key is "attack",
its label "attacking", so `rest`, `work` and `craft` are refused while it
runs and a walk interrupts it. Beside the slot lies the intent,
`ndb.melee`, the marker and the target; it counts only while the slot holds
the same marker (MLD7), so an old one is never cleaned. Who attacks a
target is read from the room through it (ML8 (2)): nothing is stored on the
target.

`begin` asks nothing -- the bars are the command's and the beat's -- and in
one call: rolls the Initiative, 1D10 + Strike Rank, for the wait
`ROUND_SECONDS x (INITIATIVE_TOP - initiative) / INITIATIVE_TOP`, never under
`OPENING_FLOOR` and never before the body's hold (ML3); takes the slot with
the wait; then writes the intent, the attacker's stamp and the room's line
(MLD2). When `start` refuses, the die is thrown away and nothing is
written. The target is stamped by an exchange, which meets it (ML13).

`turn_to` is a change of target while the fight runs (ML8, MLD7; ML-T16):
it writes the intent's `target` and nothing else -- not the slot, not the
pending `delay`, no Initiative and no stamp -- so the next blow falls when
it would have, on the new target, and an exchange stamps it. `attack` asks
the room and the guard for the new target first, and a refusal leaves the
old fight as it was. On the same target `attack` changes nothing (ML8), so
a macro cannot roll the Initiative again.

`_beat(char, marker)` is the callback, at module level in `_rest_tick`'s
form; each beat reads everything again (ML6 (3)), in this order:
`is_current`; the intent; the target's `pk` and room (TR2); the guard,
`haven.attack_refusal` (MLD2); the attacker's own `is_helpless`, which
wakes no one; the hold, `ndb.melee_hold_until`, which strikes nothing and
calls again at its time (MLD7); the setting, `tactics_of` (CT5, ML12):
under GUARDED the beat attacks only when a Combat Action is left after it
(for a pool of one, when it is full), under AGGRESSIVE whenever one is
there, and a beat that does not attack says nothing; one `exchange` and
its lines (`_say`); `is_current` again, since a door runs hooks; a death;
the next call at `beat_seconds`. An empty pool is no end: the next beat
is a beat away. An end clears the slot with `claim` before any line. The
setting is `db.tactics`, GUARDED when missing; its command is ML-T19's.

The lines of a start and an end (ML5, ML19): `BEGUN` to the whole room,
the target reading *you* (CT3); `TURNED` at a change of target, to the
whole room, naming the old target and the new (`BEGUN` when the old is
deleted or gone from the room, since it cannot be named); `BROKEN_OFF`, the slot's `interrupt_msg`,
for a walk, `stop`, a collapse or a knock-out; `GONE` for a target deleted
or in another room; the guard's own line for a haven; and the room's
`STOPPED` at every end but a death, whose lines are the body's (ML18). A
beat that finds the attacker helpless, logged out or with an old marker
ends without a line: what put it there has already spoken, or nobody is
there. An exchange that raises, or its lines, is logged and ends the fight
with `BROKEN_OFF`, so a fault never leaves a body *already attacking*. A
reload ends every fight (CT7): `ndb` and the `delay` die with the process.

THE LINES (ML5, TR3, MLD11; ML-T15)
-----------------------------------
    _say(attacker, defender, record)   the exchange's line, then the lessons

The beat says an exchange's line after `exchange` has answered, so it is
chosen from the whole record, the door's answer with it. One sentence a
receiver: attack, defence and outcome together, never two (ML5). Three
outcomes are whole lines, to the two alone: `MISS` (a stalemate, a miss,
a parry made against a miss), `DODGED` (an Evade won) and `PARRIED` (a
parry that takes all of a blow). A hit is an opening and an ending:
`STRIKE` (an Evade lost, no defence, a helpless body) or `THROUGH` (a parry
that takes half or nothing), then `NO_WEIGHT` (nothing rolled, the Damage
Modifier having eaten it), `GLANCES` (the parry and the armour took the
rest), `HURT` or `WOUNDED`. Only `HURT` and `WOUNDED` reach the room: it
is not told of a miss, a parry or a dodge.

`WOUNDED` is read from the door's answer, never from the class (MLD8): a
character's `wounds`, a creature's table `row` or stored `state`. When the
answer says the body has spoken -- `dies`, a creature's test at 0 or
table test lost, a character's wound that knocks it out -- ML says nothing:
the body's line is the exchange's (MLD11's reading of ML18). The cost: at
a fall or a death the attacker does not read how the blow went in; and a
character's clock line, to the wounded alone, comes before the exchange's,
which only DR's bodies reach.

Every line goes through `$You()` with role keys, `mapping={"attacker":
..., "defender": ...}`, each a `names.InSentence`, so each receiver reads
their own name for each body and a statue or a creature takes its article
(TR3, MLD11); no number is in any (Tone Guide §7). The census in
tests/test_melee_census.py holds both modules free of `.key`, `.name` and
`db_key` (TR4).

Then the lessons, each to its learner as a message of its own, as every
call site of the improvement sends it (ML20; `_improvement_feedback`):
the attacker's, the defender's, and each wound's Resilience test's (WN8),
in that order; a creature's gate answers None and says nothing. ML5's
*never two* is the exchange's telling, not the learner's progress.

NOT HERE YET
------------
    manoeuvres      the levels are counted and not spent (ML-T18)
    fumbles         the fumble table and its time (ML-T20, ML-T21)
    wound effects   *Stunned* and the wound's 1D3 (ML-T23); the beat and
                    `attack` read no ML14 clock until ML-T23 gives its
                    reader
    a player's defence
                    no caller in play before DR (§12 of the
                    decomposition): ML12's choice for a character, and
                    the setting's pace under attack, are held by tests
    a creature's attack
                    DR's (ML1): a creature holding a weapon would reach
                    `ensure_style` with no `skills`, and its Unarmed reads
                    None, and `opening_wait` reads Strike Rank from
                    `derived`, which a creature has not. DR gives the body
                    its own reader, as MLD8 does.

Each task takes its line out when it lands.
"""

from dataclasses import dataclass
from math import ceil
from random import randint
from typing import NamedTuple

from evennia.contrib.rpg.dice import roll
from evennia.utils import gametime, logger
from evennia.utils.utils import delay

from world import combat_styles, gear, haven, names, skill_base, skillcheck, timed_actions, wounds
from world.body import derived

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


# -- the blow's modifiers (ML10, ML13, HB1, HB3) ----------------------------------

# Core p. 101: -5% a point of STR and of DEX under the weapon's row, when
# attacking and parrying with it (ML13).
MINIMUM_PENALTY = -5

# Core p. 135, *Close Combat Situational Modifiers*: *Target surprised* (HB3).
SURPRISED_BONUS = 20

# HB3's stamp: a time on `_now()`'s clock. ML-T24 writes it, a round long.
_SURPRISED = "melee_surprised_until"

_MINIMA = (("str", "str_min"), ("dex", "dex_min"))


class Modifiers(NamedTuple):
    """A blow's situational modifiers (ML10): see the module docstring."""

    attack: int
    defence: int
    helpless: bool


def _under_minimum(body, item):
    """
    The points of STR and DEX `body` lacks for `item`'s weapon row, summed.

    Read as `gear._meets` and `body.derived` read a characteristic,
    `int(stat.value)`. Nothing to compare -- no item, no row, a minimum of
    None, no `stats` (a creature) or no such characteristic -- is 0.
    """
    row = gear.weapon(item) if item is not None else None
    if row is None:
        return 0
    stats = getattr(body, "stats", None)
    if stats is None:
        return 0
    points = 0
    for key, field in _MINIMA:
        need = row[field]
        stat = stats.get(key) if need is not None else None
        if stat is not None:
            points += max(0, need - int(stat.value))
    return points


def _physical(attacker, defender, weapon, parry):
    """Each body's `physical_modifier()` (ML13): a creature's is 0 (MLD8)."""
    return attacker.physical_modifier(), defender.physical_modifier()


def _minimum(attacker, defender, weapon, parry):
    """
    -5 a point under the item's STR and DEX (core p. 101; ML13): the
    attacker's for `weapon`, the defender's for `parry`, each on its own side.
    """
    return (MINIMUM_PENALTY * _under_minimum(attacker, weapon),
            MINIMUM_PENALTY * _under_minimum(defender, parry))


def _surprised(attacker, defender, weapon, parry):
    """
    +20 to the attack on a surprised target (HB3), read from the defender's
    stamp while `_now()` is before it. The row only reads: nothing writes the
    stamp before ML-T24, so until then it reads a stamp nobody sets.
    """
    until = getattr(defender.ndb, _SURPRISED, None)
    return (SURPRISED_BONUS if until is not None and _now() < until else 0), 0


# The rows that apply to a blow, summed in this order (ML10). DR adds *prone*
# as a row (OQ-ML1).
_ROWS = (_physical, _minimum, _surprised)


def modifiers(attacker, defender, weapon, parry=None):
    """
    The blow's situational modifiers (ML10, ML13, HB1, HB3).

    Args:
        attacker (Object): who strikes.
        defender (Object): who is struck.
        weapon (Object or None): what the attacker strikes with; None unarmed.
        parry (Object or None): what the defender parries with; None for
            Evade, no defence, or a helpless defender.

    Returns:
        Modifiers: `attack` and `defence`, the sums of the rows; `helpless`,
            True when the blow is a critical with no roll (HB1).
    """
    attack = defence = 0
    for row in _ROWS:
        a, d = row(attacker, defender, weapon, parry)
        attack += a
        defence += d
    return Modifiers(attack, defence, bool(defender.is_helpless()))


# -- the exchange (ML1, ML6, ML13, ML18, MLD3, MLD8) --------------------------------

# The defences a blow meets (ML-T13a; ML12's choice since ML-T17).
NONE = "none"
EVADE = "evade"
PARRY = "parry"
HELPLESS = "helpless"

# ML13, *Unarmed Combat*: empty hands, or a broken weapon alone, strike for
# 1D3, and count as Small when parried (core p. 128, *Human unarmed combat*).
UNARMED_DAMAGE = "1D3"
UNARMED_SIZE = "S"

# Core p. 128: the size categories, smallest first. A parry stops all of a
# blow at the attacker's size or above, half one size under, none below that.
SIZES = ("S", "M", "L", "H", "E")

_UNARMED = "unarmed"

# The skill an Evade won teaches (ML20). Its own name, not EVADE's value:
# the defence and the trait share a word, not a meaning.
_EVADE = "evade"


class Exchange(NamedTuple):
    """
    One blow between two bodies (ML-T13a), and what it taught each (ML-T13b):
    see the module docstring.
    """

    style: str | None
    weapon: object
    defence: str
    parry: object
    modifiers: Modifiers
    attack: dict | None
    defended: dict | None
    winner: str | None
    levels: int
    hit: bool
    location: str | None
    rolled: int
    parried: int
    armour: int
    through: int
    outcome: dict | None
    attacker_improved: dict | None
    defender_improved: dict | None


def _skill_value(body, style):
    """
    The value a body rolls with a style, or Unarmed for None. A style is made
    a trait at its first use (BD3); `value_of` then reads it.
    """
    if style is None:
        return skill_base.value_of(body, _UNARMED)
    skill_base.ensure_style(body, style)
    return skill_base.value_of(body, style)


def _size(item):
    """The index in `SIZES` of an item's row, or of Unarmed for None (ML13)."""
    return SIZES.index(UNARMED_SIZE if item is None else gear.weapon(item)["size"])


def _parry_with(held, weapon):
    """
    What parries `weapon` (ML12): the larger of the style's main item and
    its second hand, the main one when they are the same size; None, for
    an Evade, when the hands hold nothing the style covers or that item is
    two sizes or more under the attacking weapon (core pp. 129, 136). A
    parry that stops half is a parry. Reads nothing but its arguments.
    """
    items = [obj for obj in (held.main, held.second) if obj is not None]
    if not items:
        return None
    item = max(items, key=_size)
    if _size(weapon) - _size(item) >= 2:
        return None
    return item


def _defence(defender, weapon):
    """
    The defence `weapon` meets, chosen before the die (ML12, MLD3), as
    `(defence, parry, style)`: HELPLESS, which spends nothing; NONE when no
    Combat Action is left; PARRY with the item `_parry_with` gives; else
    EVADE. PARRY and EVADE have spent their Combat Action, and a parry
    spends it whether or not the blow misses (core p. 128: a parry declared
    ahead *cannot be converted back*; p. 129's choice to withhold one is a
    player's, and the defence here has no player).
    """
    if defender.is_helpless():
        return HELPLESS, None, None
    if not spend(defender):
        return NONE, None, None
    held = fighting_with(defender)
    item = _parry_with(held, weapon)
    if item is not None:
        return PARRY, item, held.style
    return EVADE, None, None


def _automatic_critical(target):
    """
    The made roll a helpless body's door is handed (HB1, ML18): a critical at
    the top of the band for `target`, in `skill_check`'s keys. No die is rolled.
    """
    made = max(1, ceil(target / 10))
    return {"result": skillcheck.CRITICAL, "success": True, "roll": made,
            "target": target, "margin": target - made, "crit_score": max(0, target // 10)}


def _weapon_damage(weapon):
    """The weapon's damage dice rolled, or Unarmed's 1D3 (ML13)."""
    return roll(UNARMED_DAMAGE if weapon is None else gear.weapon(weapon)["damage"])


def _damage_modifier(body):
    """
    The body's Damage Modifier rolled (core pp. 10-11), negative when its sign
    is; 0 for +0 or a body without the characteristics.
    """
    numbers = derived(body)
    if numbers is None:
        return 0
    sign, dice, sides = numbers["damage_modifier"]
    if dice == 0:
        return 0
    return sign * roll(dice, sides)


def _parried(rolled, weapon, parry):
    """
    What a parry made takes off the damage, by the two sizes (core p. 129):
    all at the attacker's size or above, half (rounded up) one under, none
    two or more under.
    """
    steps = _size(weapon) - _size(parry)
    if steps <= 0:
        return rolled
    if steps == 1:
        return -(-rolled // 2)
    return 0


def exchange(attacker, defender):
    """
    One blow between two bodies, resolved in one synchronous call (ML1, ML6).

    Args:
        attacker (Object): who strikes.
        defender (Object): who is struck.

    Returns:
        Exchange or None: None, and nothing written, when the attacker has no
            Combat Action left; else the record the lines are written from.
    """
    held = fighting_with(attacker)
    style, weapon = held.style, held.main
    if not spend(attacker):
        return None
    defence, parry, parry_style = _defence(defender, weapon)
    mods = modifiers(attacker, defender, weapon, parry)
    value = _skill_value(attacker, style)

    attack = defended = made = None
    if defence == HELPLESS:
        made = _automatic_critical(int(value) + mods.attack)
        hit, winner = True, skillcheck.ATTACKER
        levels = skillcheck.compare_levels(skillcheck.CRITICAL, skillcheck.FAILURE)["levels"]
    elif defence == EVADE:
        contest = skillcheck.opposed_check(
            value, defender.evade_value(), mods.attack, mods.defence)
        attack, defended = contest["attacker"], contest["defender"]
        hit = contest["winner"] == skillcheck.ATTACKER
        winner = None if contest["winner"] == skillcheck.STALEMATE else contest["winner"]
        levels = skillcheck.compare_levels(attack["result"], defended["result"])["levels"]
    else:
        attack = skillcheck.skill_check(value, mods.attack)
        if defence == PARRY:
            defended = skillcheck.skill_check(
                _skill_value(defender, parry_style), mods.defence)
        compared = skillcheck.compare_levels(
            attack["result"], defended["result"] if defended else skillcheck.FAILURE)
        hit, winner, levels = attack["success"], compared["winner"], compared["levels"]
    if made is None:
        made = attack

    parry_made = defence == PARRY and defended["success"]
    rolled = parried = armour = through = 0
    location = outcome = None
    if hit:
        rolled = max(0, _weapon_damage(weapon) + _damage_modifier(attacker))
        if parry_made:
            parried = _parried(rolled, weapon, parry)
        location = wounds.location_for(randint(1, 20))
        armour = defender.armour_at(location)
        through = max(0, rolled - parried - armour)

    # ML6: everything the exchange writes is written before the door, whose
    # death runs hooks that may start another exchange.
    if hit and weapon is not None:
        gear.wear_weapon(weapon)
    if hit and parry_made:
        gear.wear_weapon(parry)
    attacker.note_fought()
    defender.note_fought()
    # Evade's price, won, lost or a stalemate (core p. 136; ML12, MLD7).
    if defence == EVADE:
        _put_off(defender, 1)
    # ML20: each body's own roll, and only one that won. `meaningful` is the
    # default: no floor makes a blow routine, as a recipe's does, and CS4's
    # 30-second gate per skill keeps a blow a second from teaching a second.
    attacker_improved = defender_improved = None
    if hit and attack is not None:
        attacker_improved = attacker.attempt_skill_improvement(style or _UNARMED, attack)
    if (defence == EVADE and winner == skillcheck.DEFENDER) or parry_made:
        defender_improved = defender.attempt_skill_improvement(
            _EVADE if defence == EVADE else parry_style, defended)
    if through > 0:
        outcome = defender.apply_health_damage(
            through, location=location, source=attacker, made=made)

    return Exchange(style, weapon, defence, parry, mods, attack, defended, winner,
                    levels, hit, location, rolled, parried, armour, through, outcome,
                    attacker_improved, defender_improved)


# -- the fight: the intent, the opening wait and the beat (CT1-CT7, ML3, ML8, ML19) --

# ML3: the Initiative's scale and the opening wait's floor, calibration
# constants. Thirty is the top: a human's highest Strike Rank is 18, the die
# adds 10, and the hawk reaches 29. Half a second is the floor.
INITIATIVE_TOP = 30
OPENING_FLOOR = 0.5

# The slot's key and label (`timed_actions.start`): *You are already attacking.*
_KEY = "attack"
_LABEL = "attacking"

# MLD7: the intent beside the slot, and the stamp that puts a blow off.
_INTENT = "melee"
_HOLD = "melee_hold_until"

# CT5, ML12: the setting's two words, at `db.tactics`; guarded by default.
GUARDED = "guarded"
AGGRESSIVE = "aggressive"
_TACTICS = "tactics"

# The lines of a fight's start and end (ML5, ML19).
BEGUN = "$You() $conj(go) for $you(target)."
TURNED = "$You() $conj(leave) $you(old) and $conj(go) for $you(target)."
BROKEN_OFF = "You break off the fight."
GONE = "What you were fighting is no longer here."
STOPPED = "$You() $conj(stop) fighting."

# The exchange's lines (ML5, TR3; ML-T15's STOPP 0): three whole lines to
# the two, and a hit as an opening and an ending. No number, no game word,
# no weapon and no place (Tone Guide §5, §7).
MISS = "$You(attacker) $conj(strike) at $you(defender) and $conj(miss)."
DODGED = "$You(defender) $conj(twist, defender) aside from $your(attacker) blow."
PARRIED = ("$You(defender) $conj(catch, defender) $your(attacker) blow "
           "and $conj(turn, defender) it aside.")
STRIKE = "$You(attacker) $conj(strike) $you(defender)"
THROUGH = "$You(attacker) $conj(beat) down $your(defender) guard"
NO_WEIGHT = ", but there is no weight behind it."
GLANCES = ", but the blow glances off."
HURT = ", and the blow goes home."
WOUNDED = ", and the blow goes deep."


@dataclass(slots=True, eq=False)
class Intent:
    """
    The attacker's intent (ML8, MLD7): the slot's marker and the target. It
    counts only while the slot holds the same marker; `intent_of` reads it.
    A change of target writes `target` and nothing else (`turn_to`).
    """

    marker: object
    target: object


def intent_of(body):
    """
    The body's intent, while it holds (MLD7).

    Args:
        body (Object): a character, or anything in a room.

    Returns:
        Intent or None: None when there is no record, or when the slot no
            longer holds its marker; an old record is never cleaned.
    """
    intent = getattr(body.ndb, _INTENT, None)
    if intent is None:
        return None
    record = timed_actions.is_busy(body)
    if record is None or record.marker is not intent.marker:
        return None
    return intent


def attackers_of(target):
    """
    Who attacks `target`, read from the room (ML8 (2), MLD7): those present,
    puppeted, whose intent names it, in the room's order.

    Args:
        target (Object): the body asked about.

    Returns:
        list: the attackers; empty for a target with no room.
    """
    room = target.location
    if room is None:
        return []
    found = []
    for obj in room.contents:
        if obj is target or not obj.has_account:
            continue
        intent = intent_of(obj)
        if intent is not None and intent.target is target:
            found.append(obj)
    return found


def opening_wait(body):
    """
    The wait before the first blow (ML3, CT3): 1D10 + Strike Rank as the
    Initiative, `ROUND_SECONDS x (INITIATIVE_TOP - initiative) / INITIATIVE_TOP`,
    never under `OPENING_FLOOR` and never before the body's hold (MLD7).

    Args:
        body (Object): a character; a body without the five
            characteristics does not attack before DR (ML1).

    Returns:
        float: seconds.
    """
    initiative = randint(1, 10) + derived(body)["strike_rank"]
    wait = max(OPENING_FLOOR, ROUND_SECONDS * (INITIATIVE_TOP - initiative) / INITIATIVE_TOP)
    until = getattr(body.ndb, _HOLD, None)
    if until is not None:
        wait = max(wait, until - _now())
    return wait


def _put_off(body, beats):
    """
    Put off a body's next attack by `beats` of its own beat (MLD7): the
    hold becomes now plus that, unless it already stands later. Evade's
    price writes it (ML12), and *Falter* and a wound's 1D3 will.
    """
    until = _now() + beats * beat_seconds(body)
    current = getattr(body.ndb, _HOLD, None)
    if current is None or until > current:
        setattr(body.ndb, _HOLD, until)


def tactics_of(body):
    """
    The body's setting (CT5, ML12): AGGRESSIVE only for that word in
    `db.tactics`; GUARDED for anything else, a missing word among them.

    Args:
        body (Object): a character or a creature.

    Returns:
        str: GUARDED or AGGRESSIVE.
    """
    return AGGRESSIVE if body.attributes.get(_TACTICS) == AGGRESSIVE else GUARDED


def _may_attack(body):
    """
    Whether the beat attacks now (ML12): under AGGRESSIVE when one Combat
    Action is left; under GUARDED when one is left after it, or, for a pool
    of one, when it is full -- a fight at one that never struck would beat
    in silence.
    """
    needed = 1 if tactics_of(body) == AGGRESSIVE else min(2, pool_size(body))
    return actions_left(body) >= needed


def _announce_stopping(char):
    """The room's half of a fight's end: `on_interrupt` for "attack"."""
    if char.location:
        char.location.msg_contents(STOPPED, from_obj=char, exclude=char)


def begin(attacker, target):
    """
    Begin a fight (CT1, CT3, MLD2): roll the Initiative, take the slot, and
    then write the intent, the attacker's stamp and the room's line. Asks
    nothing: the bars are the command's and the beat's.

    Args:
        attacker (Object): a character.
        target (Object): what it attacks.

    Returns:
        object or None: the slot's marker; None when `start` refused, and
            nothing written (the Initiative's die is thrown away).
    """
    wait = opening_wait(attacker)
    marker = timed_actions.start(
        attacker, _KEY, wait, _beat,
        label=_LABEL, interrupt_msg=BROKEN_OFF, on_interrupt=_announce_stopping)
    if marker is None:
        return None
    setattr(attacker.ndb, _INTENT, Intent(marker, target))
    attacker.note_fought()
    if attacker.location:
        attacker.location.msg_contents(
            BEGUN, from_obj=attacker, mapping={"target": names.InSentence(target)})
    return marker


def turn_to(attacker, target):
    """
    Change a running fight's target (ML8, MLD7): write the intent's `target`
    and say so to the room. Asks nothing -- the room and the guard are the
    command's -- and touches neither the slot nor the pending call, so the
    next blow falls at its time, on `target`, with no new Initiative.

    Args:
        attacker (Object): a character whose fight runs (`intent_of`).
        target (Object): the new target, not the old.

    Returns:
        bool: False, and nothing written or said, when no fight runs.
    """
    intent = intent_of(attacker)
    if intent is None:
        return False
    old = intent.target
    intent.target = target
    room = attacker.location
    if room is not None:
        if old.pk and old.location == room:
            room.msg_contents(TURNED, from_obj=attacker, mapping={
                "old": names.InSentence(old), "target": names.InSentence(target)})
        else:
            room.msg_contents(
                BEGUN, from_obj=attacker, mapping={"target": names.InSentence(target)})
    return True


def _spoken(outcome):
    """
    Whether the door's answer says the body has spoken of this blow: a
    death, a creature's test at 0 or table test lost (its fall or its
    knock-out), a character's wound that knocks it out (MLD11, ML18).
    """
    if not outcome:
        return False
    if outcome.get("dies"):
        return True
    for key in ("test", "row_test"):
        test = outcome.get(key)
        if test is not None and not test["success"]:
            return True
    return any(wound["unconscious"] for wound in outcome.get("wounds", ()))


def _wounded(outcome):
    """A blow that wounds: a character's wound, a creature's table row or state."""
    if not outcome:
        return False
    return bool(outcome.get("wounds")) or outcome.get("row") is not None \
        or outcome.get("state") is not None


def _line(record):
    """
    The exchange's line and whether the room reads it, `(text, to_room)`,
    chosen from the record alone; None when the body's own line is the
    exchange's (ML5, ML18).
    """
    if not record.hit:
        if record.defence == EVADE and record.winner == skillcheck.DEFENDER:
            return DODGED, False
        return MISS, False
    parry_made = record.defence == PARRY and record.defended["success"]
    if record.rolled and record.parried == record.rolled:
        return PARRIED, False
    opening = THROUGH if parry_made else STRIKE
    if record.rolled == 0:
        return opening + NO_WEIGHT, False
    if record.through == 0:
        return opening + GLANCES, False
    if _spoken(record.outcome):
        return None
    return opening + (WOUNDED if _wounded(record.outcome) else HURT), True


def _lesson(body, result):
    """One lesson's own line to its learner (ML20); nothing for None."""
    if result:
        text = body._improvement_feedback(result)
        if text:
            body.msg(text)


def _say(attacker, defender, record):
    """
    The exchange's line, to the two or to the room (ML5, TR3), then each
    lesson to its learner: the attacker's, the defender's, each wound's
    Resilience test's (ML20, WN8).
    """
    chosen = _line(record)
    room = attacker.location
    if chosen is not None and room is not None:
        text, to_room = chosen
        others = None if to_room else [
            obj for obj in room.contents if obj != attacker and obj != defender]
        room.msg_contents(
            text, from_obj=attacker, exclude=others,
            mapping={"attacker": names.InSentence(attacker),
                     "defender": names.InSentence(defender)})
    _lesson(attacker, record.attacker_improved)
    _lesson(defender, record.defender_improved)
    for wound in (record.outcome or {}).get("wounds", ()):
        if wound["test"] is not None:
            _lesson(defender, wound["test"].get("improved"))


def _end(char, marker, line=None):
    """Clear the slot first, then the attacker's line and the room's."""
    timed_actions.claim(char, marker)
    if line:
        char.msg(line)
    _announce_stopping(char)


def _beat(char, marker):
    """
    One beat of a fight (CT1, CT2, TR2, ML6 (3), MLD2, MLD7): everything is
    read again, then one exchange and its lines (`_say`), then the next
    call. Module level, in `_rest_tick`'s form; `timed_actions.start`
    calls it first, and each beat sets the next with `delay`.
    """
    if not timed_actions.is_current(char, marker):
        return
    intent = intent_of(char)
    if intent is None:
        timed_actions.claim(char, marker)
        return
    target = intent.target
    if not target.pk or char.location is None or target.location != char.location:
        _end(char, marker, GONE)
        return
    refusal = haven.attack_refusal(char, target)
    if refusal:
        _end(char, marker, refusal)
        return
    if char.is_helpless():
        timed_actions.claim(char, marker)
        return
    until = getattr(char.ndb, _HOLD, None)
    if until is not None and until > _now():
        delay(until - _now(), _beat, char, marker)
        return
    result = None
    if _may_attack(char):
        try:
            result = exchange(char, target)
            if result is not None:
                _say(char, target, result)
        except Exception:
            logger.log_trace(f"melee: the exchange or its lines failed for {char.dbref}")
            _end(char, marker, BROKEN_OFF)
            return
    if not timed_actions.is_current(char, marker):
        return
    if result is not None and result.outcome and result.outcome.get("dies"):
        timed_actions.claim(char, marker)
        return
    seconds = beat_seconds(char)
    if seconds is None:
        timed_actions.claim(char, marker)
        return
    delay(seconds, _beat, char, marker)

"""
Global survival ticker callback.

Registered with Evennia's TICKER_HANDLER (see server/conf/at_server_startstop.py).
A single module-level callable iterates all currently puppeted characters and
applies survival depletion (hunger and thirst), the awake clock that tires a
body (world/fatigue.py, S3.3), natural healing (world/healing.py) and what
rain and shelter do to a body (world/wet.py).
Module-level (not a closure/lambda) so the callback is picklable, which
TICKER_HANDLER requires for persistent tickers.
"""

from evennia import SESSION_HANDLER
from evennia.utils import logger
from world.survival_buffs import Starving, Dehydrated
from world.thermal import apply_thermal_stress
from world import wounds
from world import (
    client_state, fatigue, gametime_utils, healing, hero_points, sleep, timed_actions, wet)

# Base depletion per tick, before buff modifiers. Tunable.
# Thirst bites faster than hunger (loosely echoes Legend: thirst in hours,
# starvation in days). Fatigue is not drained (S3.3, SL9): time awake tires a
# body through the awake clock in world/fatigue.py, and an overloaded step
# through Character.at_post_move.
BASE_RATES = {"hunger": 1, "thirst": 2}

# The gauges whose fall into a worse bucket the tick warns about (lock G1):
# the drained two and fatigue, which the awake test lowers.
WARNED = ("hunger", "thirst", "fatigue")

# Starvation and thirst take one point from every location per two survival
# ticks, per condition (WN6, Wounds WN-T7): 1200 real seconds, 80 game
# minutes. Legend's one point a day (p. 90) would be sixty hours at the
# keyboard, since the tick runs only for characters with a session, and
# would kill no one. At CON + SIZ 21 the head (5) reaches a Major Wound after
# ten points, 3 h 20 min -- the time before WN. What changes is what it
# follows: the head's Hit Points, from 2 h at head 3 to 5 h 20 min at head 8.
# BACKLOG *Survival loop tuning* owns the number.
STARVE_TICKS_PER_POINT = 2

# (gauge key, condition buff) pairs that damage health at zero.
# Fatigue is deliberately absent: in Legend, exhaustion is skill penalties
# and collapse, not location damage -- the level's penalty is
# Character.physical_modifier()'s (S3.2) and the collapse is the tick's
# test at 0 (S3.4).
HEALTH_CONDITIONS = (
    ("hunger", Starving),
    ("thirst", Dehydrated),
)

def deplete_all_survival_traits():
    """
    Tick callback: deplete survival gauges for every online character.

    Iterates logged-in sessions only (get_sessions() filters on logged_in),
    skips logged-in-but-OOC sessions (puppet is None), and dedupes characters
    that have more than one session connected (multisession modes 2-3) so a
    character is never depleted twice in a single tick.

    Offline characters are never touched: they have no session, so they do
    not appear in this loop and take no depletion or damage while logged out.
    """
    seen = set()
    for sess in SESSION_HANDLER.get_sessions():
        char = getattr(sess, "puppet", None)
        if not char or char.id in seen:
            continue
        seen.add(char.id)
        _deplete_character(char)


def _deplete_character(char):
    """
    Recompute thermal stress, deplete hunger and thirst, apply
    zero-conditions, run the awake clock, heal, earn Hero Points, wet or dry
    the body, warn.

    The awake clock (S3.3) runs after the conditions (lock D1), so a
    Starving or Dehydrated condition applied this tick already adds its -20
    to the test. The tick writes the gauge (lock B1): one test at a time, so
    a second test in the same tick reads the level the first one left. A
    failure at 0 changes nothing and says nothing (lock E1).

    Then the collapse (S3.4, SL11): a collapsed body has its recovery
    re-armed if a reload wiped the slot, and is not rolled for again; a body
    at 0 that is not resting (lock E1) rolls the Difficult test and falls on
    a failure.

    In sleep the day stands still (Sleep and Bedroll NI-T3): no clock, no awake
    test and no collapse's roll. What is asked is whether the body sleeps now,
    so a sleep begun or ended since the last tick is counted wrong by that
    span at the most. The slot is armed again if something emptied it.

    Healing runs after the conditions (S2.1), so a Starving or Dehydrated
    condition applied this tick already stops it, and a character the
    conditions just killed and respawned at full health only has their
    counter zeroed.

    Hero Points are earned beside it from the same span (Hero Points HE4):
    after the conditions, so a tick that ended in a death and a respawn is
    still counted -- death touches neither the points nor the counter (HE5).
    A tick that lands a point pushes `char` as well, and only such a tick
    (Character Panel CLD4 (4)).

    The wet moves last (WTD7): a tick charges for the state `status` has
    shown, and never for one nobody has been told of. If its word moved, the
    stress is reckoned again, so the cold's own line comes now and its cost at
    the next tick.
    """
    elapsed = _tick_game_seconds(char)
    apply_thermal_stress(char)
    for key, base in BASE_RATES.items():
        trait = char.traits.get(key)
        if trait is None:
            continue
        rate = char.buffs.check(base, f"{key}_rate")
        trait.current -= _whole_points(char, key, rate)
    _apply_survival_conditions(char)
    gauge = char.traits.get("fatigue")
    if sleep.is_asleep(char):
        sleep.arm(char)
    elif gauge is not None:
        fatigue.advance_clock(char, elapsed)
        for _ in range(fatigue.tests_due(char)):
            result = fatigue.awake_test(char)
            if result is None or result["success"] or gauge.current <= gauge.min:
                continue
            gauge.current -= fatigue.LEVEL_POINTS   # clamps at min
            char.msg(fatigue.AWAKE_FAILED)
        if char.db.collapsed:
            char.arm_collapse()
        elif gauge.current <= gauge.min and not _resting(char):
            result = fatigue.collapse_test(char)
            if result is not None and not result["success"]:
                char.collapse()
    if healing.accrue(char, elapsed):
        char.msg(healing.HEALED)
    # Hero Points (HE4): the same span through their own door, and one line
    # when a point lands.
    landed = hero_points.accrue(char, elapsed)
    if landed:
        char.msg(hero_points.EARNED)
    if wet.advance(char):
        apply_thermal_stress(char)
    _check_survival_warnings(char)
    # W4.2: after the warnings, so the text and the panel agree. `world`
    # rides along: Evennia's clock only runs while the server does (WC9).
    client_state.push(char, "survival", "world")
    # Character Panel CLD4 (4): the panel shows the points, so a tick that
    # lands one pushes `char`, after the write; every other tick does not.
    if landed:
        client_state.push(char, "char")


def _whole_points(char, key, rate):
    """
    The whole points this tick takes from the gauge `key`; the fraction left
    over is carried to the next tick (Cold and Heat THD3), as
    `db.heal_progress` carries healing's.

    A gauge with a whole-number base is rounded at every read (Evennia's
    `GaugeTrait._update_current`), so a rate of 1.32 written to it straight is
    1, tick after tick, and any multiplier below x1.5 on hunger is lost.

    The fraction is `db.hunger_remainder` / `db.thirst_remainder`, gone when
    it is 0: a body in comfort has none, and nothing is written for it. It is
    always under one point, so food, drink and death leave it alone. Six
    decimals keep a float's error from ever costing a point.
    """
    name = f"{key}_remainder"
    carried = char.attributes.get(name, default=0)
    due = round(carried + rate, 6)
    whole = int(due)
    remainder = round(due - whole, 6)
    if remainder != carried:
        if remainder:
            char.attributes.add(name, remainder)
        else:
            char.attributes.remove(name)
    return whole


def _resting(char):
    """True while the timed-action slot holds a rest (S3.4, lock E1)."""
    record = timed_actions.is_busy(char)
    return record is not None and record.key == "rest"


def _tick_game_seconds(char):
    """
    Game seconds since this character's previous tick, then stamp now.

    The stamp lives in ndb, so a reload loses it, and
    `Character.at_post_puppet` clears it (Evennia keeps ndb on a cached
    object through an unpuppet): the first tick after either returns 0.
    At most one tick's time is lost, never a span gained -- a statue heals
    nothing (HL10). A clock that reads earlier than the stamp
    returns 0 rather than a negative span.

    Returns:
        int: game seconds, 0 or more.
    """
    now = gametime_utils.get_absolute_gametime()
    last = char.ndb.survival_tick_at
    char.ndb.survival_tick_at = now
    if last is None:
        return 0
    return max(0, now - last)


def _apply_survival_conditions(char):
    """
    Apply or clear starvation/dehydration conditions, then route the summed
    damage through the death chokepoint.

    At gauge minimum: ensure the condition buff is present (at_apply fires its
    onset message once, thanks to the has() guard) and count the tick. Above
    minimum: remove() the condition by key (no-ops if absent, only fires
    at_remove the tick it actually clears).

    The count is `db.starve_progress` (WN6): one a tick for each condition
    that is on; whole multiples of STARVE_TICKS_PER_POINT become points on
    every location and the remainder is carried. The first tick with no
    condition on removes the Attribute, so a body that has eaten starts its
    next hunger from nothing.

    We SUM across conditions and make a SINGLE apply_health_damage call. This
    keeps "one fatal tick -> one corpse" correct independently of two other
    facts (the reset-on-respawn in at_character_death, and the <=min guard in
    apply_health_damage): a per-condition reroute would only stay single-death
    by accident of those, and would silently start double-killing the day either
    changed. Summation makes the intent explicit -- a character both starving
    and dehydrated takes its point in one call and dies once.
    """
    conditions = 0
    for key, buffclass in HEALTH_CONDITIONS:
        trait = char.traits.get(key)
        if trait is None:
            continue
        if trait.current <= trait.min:
            if not char.buffs.has(buffclass):
                char.buffs.add(buffclass)
            conditions += 1
        else:
            char.buffs.remove(buffclass.key)

    if not conditions:
        if char.attributes.has("starve_progress"):
            char.attributes.remove("starve_progress")
        return
    progress = (char.db.starve_progress or 0) + conditions
    total_damage, char.db.starve_progress = divmod(progress, STARVE_TICKS_PER_POINT)
    if total_damage:
        char.apply_health_damage(total_damage, location=wounds.ALL, source="survival")

def _check_survival_warnings(char):
    """
    Message the character only when a gauge drops into a *worse* descs bucket.

    Fatigue's bucket is Legend's level and its word `fatigue_desc()` (S3.1),
    both from world/fatigue.py, never the gauge's stored `descs`: characters
    made before S3.1 store the old table. Hunger and thirst keep their own.

    Previous bucket indices are tracked in non-persistent char.ndb, so this
    costs no DB writes and resets harmlessly on reload (baseline re-established
    silently on the next tick). Recovery messages are handled by the eat/drink/
    rest commands, not here.
    """
    last = char.ndb.survival_buckets
    if last is None:
        last = {}

    for key in WARNED:
        trait = char.traits.get(key)
        if trait is None:
            continue
        if key == "fatigue":
            idx = fatigue.level_for(trait.value)
        else:
            idx = _bucket_index(trait)
        if idx is None:
            continue
        prev = last.get(key)
        if prev is not None and idx < prev:
            # dropped into a worse bucket -> warn
            word = char.fatigue_desc() if key == "fatigue" else trait.desc()
            char.msg(f"|yYou feel {word}.|n")
        last[key] = idx

    char.ndb.survival_buckets = last

def _bucket_index(trait):
    """
    Return the index of the descs bucket the trait's value currently falls in.

    Mirrors GaugeTrait.desc(): descs is an ordered {upper_bound_inclusive: text}
    map, small->big. The first bucket (lowest bound) is the *worst* state, so a
    lower index means a worse condition. Returns None if the trait has no descs.

    Indexing by position (not by label string) avoids ambiguity if two buckets
    ever share the same label.
    """
    descs = trait.descs
    if not descs:
        return None
    value = trait.value
    for i, bound in enumerate(descs.keys()):
        if value <= bound:
            return i
    return len(descs) - 1   # above the highest bound = best/last bucket

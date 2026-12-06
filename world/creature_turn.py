"""
A creature's turn (Dangerous Rooms Decomposition DRD3; Combat Design DR2-DR9).

What a creature decides lives here: to look about, to choose prey, to warn
and wait, to begin an attack, to follow, to flee and to go home. The fight
itself -- the exchange, the beat, the free blow on leaving -- is
`world/melee.py`'s, and is the same for both kinds of body; `world/melee.py`
never imports this module (DRD3). It tells the body instead, in MLD8's form:
`melee.begin` and `melee.turn_to` call the target's `at_attacked`, which a
character answers with nothing and a creature with `attacked` here.

DR-T13 builds the flight (DR9). A creature with no temper that is attacked
takes the slot with a flight whose wait is its own Initiative
(`melee.opening_wait`, ML3); the delayed call empties the slot, reads the
body and its room again (ML6 (3)), picks at random an exit it may pass and
walks through it as a traverse, so `Creature.at_pre_move` gives each
attacker its free blow (SR3). A blow that fells or kills it calls the walk
off. A creature with no exit, no Strike Rank or a temper stands, and
dodges as before.

Three rules hold the module, and tests/test_creature_turn_census.py reads
them off its source:

- **No class is asked** (DRD5): every question goes to the body by a name
  `Character` and `Creature` both answer, or `ObjectParent` does.
- **One thread** (DR3, ML6 (1)): no `yield`, no `repeat`, no ticker. A
  creature acts only through a delayed call, set by `timed_actions.start`.
- **No body by its key** (TR3, TR4): a line names a body through `$You()`
  and an exit through the mapping.

Every entry point is guarded: a fault here is logged and never breaks the
attacker's fight or the delayed call that runs it.
"""

from random import choice

from evennia.utils import logger

from world import melee, names, timed_actions

# The slot's key and label for a flight (D3: the busy line, *You are already
# fleeing.*, is dropped by a creature's `msg`).
FLEE = "flee"
FLEEING = "fleeing"

# The room left behind is told, once the creature is through the exit; the
# room entered hears nothing, as for the hunt's flight (DR9, DRD7). The
# creature is named as a sentence names it, *The rabbit* (MLD11).
FLED = "$You(creature) $conj(bolt, creature) {exit}."


def attacked(creature, attacker):
    """
    An attack on `creature` has begun (DR9 (1)): one with no temper takes
    the slot with a flight. Called by `Creature.at_attacked`, from
    `melee.begin` and `melee.turn_to`. Asks nothing of the attacker.

    Nothing starts when the creature has a temper (DR9 (2): it fights on),
    when its slot already holds anything -- a second attacker meets the
    flight that waits, which gives it its free blow too -- or when it has no
    Strike Rank, which has no Initiative and stands (DR-T10).

    Args:
        creature (Object): the body attacked.
        attacker (Object): who attacks it; unread, kept for the turn's later
            decisions (DR4).

    Returns:
        object or None: the flight's marker, or None when none began.
    """
    try:
        if creature.has_temper() or timed_actions.is_busy(creature) is not None:
            return None
        wait = melee.opening_wait(creature)
        if wait is None:
            return None
        return timed_actions.start(creature, FLEE, wait, _flee, label=FLEEING)
    except Exception:
        logger.log_trace(f"creature_turn: a flight failed to begin for {creature.dbref}")
        return None


def _passable(creature, room):
    """The exits of `room` that `creature` may pass, in the room's order."""
    return [exit_ for exit_ in room.exits if exit_.access(creature, "traverse")]


def _flee(creature, marker):
    """
    The flight's delayed call (DR9 (1), SR3): the slot is emptied first, as
    `_finish_task` empties it, so it is empty under the free blows and after
    the walk. Then everything is read again (ML6 (3)): a creature that no
    longer stands in a room, or lies helpless, stays; so does one with no
    exit it may pass. Otherwise one exit is chosen at random and the
    creature walks through it as a traverse -- `move_to` with its hooks and
    without its announcements -- so `Creature.at_pre_move` gives each
    attacker one free exchange, and refuses the walk when one fells or
    kills it. The room left is told only once the walk is made.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return
        room = creature.location
        if room is None or creature.is_helpless():
            return
        exits = _passable(creature, room)
        if not exits:
            return
        exit_ = choice(exits)
        if creature.move_to(exit_.destination, quiet=True, move_type="traverse",
                            exit_obj=exit_):
            room.msg_contents(FLED, from_obj=creature, mapping={
                "creature": names.InSentence(creature), "exit": exit_})
    except Exception:
        logger.log_trace(f"creature_turn: a flight failed for {creature.dbref}")

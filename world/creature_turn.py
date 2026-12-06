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

DR-T14 builds the walk home (DR7 (4), DR9 (4)). A creature that arrives
anywhere -- `Creature.at_post_move` calls `arrived`, and so does the
hunt's flight, whose move runs no hook -- and is not at home, with
nothing else in the slot, takes the slot with the walk for `HOME_WAIT`
seconds. The delayed call reads it all again and moves it home in one
quiet `move_to`, a teleport with its hooks and no path (OQ-DR4). Home is
a room that counts it: one that carries the spawn script's flag, so a
creature at home in Limbo, in nothing or in a thing stays where it is.
The walk's marker lies beside the slot (`going_home`, MLD7's form), and
an attack ends the walk before it does anything else.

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

# The slot's key and label for the walk home (DR7 (4)).
HOME = "home"
GOING_HOME = "going home"

# How long a creature away from home waits before it walks back, in real
# seconds: five minutes, twenty in the game at TIME_FACTOR 4 -- as long as
# `CreatureSpawnScript`'s tick. The creature's absence, not a room's wait
# (DRD8 (4)'s six hours). A calibration constant, judged at the alpha.
HOME_WAIT = 300

# Beside the slot, the walk's marker (MLD7's form, as `melee.intent_of`):
# it counts only while the slot holds the same marker, and an old one is
# never cleaned. The slot's key is never read (TR3; the census).
_HOMEWARD = "creature_homeward"

# A home is a room that counts the creature: the spawn script's flag
# (`typeclasses/scripts.py`, `CreatureSpawnScript`).
SPAWN_FLAG = "creature_spawn"
SPAWN_FLAG_CATEGORY = "room_flag"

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
    Strike Rank, which has no Initiative and stands (DR-T10). A walk home
    in the slot is ended first (DR7 (4), DR-T14): the creature then flees,
    or stands and fights, as one with an empty slot does.

    Args:
        creature (Object): the body attacked.
        attacker (Object): who attacks it; unread, kept for the turn's later
            decisions (DR4).

    Returns:
        object or None: the flight's marker, or None when none began.
    """
    try:
        if going_home(creature):
            timed_actions.interrupt(creature)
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


def going_home(creature):
    """
    Whether `creature`'s slot holds its walk home (MLD7's form): the walk's
    marker beside the slot, and the slot holding the same marker.

    Args:
        creature (Object): the body asked.

    Returns:
        bool
    """
    marker = getattr(creature.ndb, _HOMEWARD, None)
    record = timed_actions.is_busy(creature)
    return marker is not None and record is not None and record.marker is marker


def _away(creature):
    """
    The home `creature` would walk to, or None: a home that carries the
    spawn flag, the creature in a room that is not it.
    """
    home = creature.home
    if home is None or not home.tags.has(SPAWN_FLAG, category=SPAWN_FLAG_CATEGORY):
        return None
    room = creature.location
    if room is None or room == home:
        return None
    return home


def arrived(creature):
    """
    `creature` has arrived somewhere (DR7 (4)): one away from home, with
    nothing in the slot, takes it with the walk home for `HOME_WAIT`
    seconds. Called by `Creature.at_post_move` and by the hunt's flight,
    which moves with no hook. It sets a delayed call and nothing else
    (DRD3).

    Args:
        creature (Object): the body that arrived.

    Returns:
        object or None: the walk's marker, or None when none began.
    """
    try:
        if _away(creature) is None or timed_actions.is_busy(creature) is not None:
            return None
        marker = timed_actions.start(creature, HOME, HOME_WAIT, _go_home,
                                     label=GOING_HOME)
        if marker is not None:
            setattr(creature.ndb, _HOMEWARD, marker)
        return marker
    except Exception:
        logger.log_trace(f"creature_turn: a walk home failed to begin for {creature.dbref}")
        return None


def _go_home(creature, marker):
    """
    The walk's delayed call (DR7 (4)): the slot is emptied first, then
    everything is read again (ML6 (3)) -- a helpless body, a home gone or
    no longer flagged, and one already home stay. Otherwise one quiet
    `move_to` home, a teleport with its hooks: no exit, no path, no free
    blow (SR3 asks a traverse), and nobody on the way sees it (OQ-DR4).
    Its arrival home starts nothing.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return
        if creature.is_helpless():
            return
        home = _away(creature)
        if home is None:
            return
        creature.move_to(home, quiet=True, move_type="teleport")
    except Exception:
        logger.log_trace(f"creature_turn: a walk home failed for {creature.dbref}")

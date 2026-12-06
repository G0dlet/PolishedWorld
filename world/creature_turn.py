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

DR-T15 builds the look (DR3, DRD6). Every event that can put prey and a
creature in one room calls `look_about_soon(room)`, which only sets a
delayed call, on the next reactor turn and once per room however often it
is asked before then: a body that walks in (`Room.at_object_receive`), a
statue that wakes (`Character.at_post_puppet`), a fight's end
(`at_fight_ended`, which `melee` tells the body at each end of `_beat`),
the server's start (`at_start`) and the four places that move a body with
no hook (tests/test_creature_turn_census.py holds the list). The delayed
call, `_look_about`, reads the room once all are in and finds the
creatures there with a temper and an empty slot; what they do is DR-T16's.
The call runs after the arriving player's `look`, so no line of the
creature's comes before the room (DR3). The server's start sends home too
every creature that stands away from a flagged home (OQ-DR9): its walk, a
delayed call, was lost.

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

from django.db.models import F
from evennia.prototypes.prototypes import search_prototype
from evennia.utils import logger
from evennia.utils.search import search_tag
from evennia.utils.utils import delay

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

# A creature's species is its tag in this category (`world/prototypes.py`).
CREATURE_TAG_CATEGORY = "creature"

# The room's look waits in `ndb` (DRD6): set when the call is set, cleared
# when it falls due, so a burst of arrivals is one look. A reload loses the
# flag and the call together.
_LOOK_PENDING = "creature_look_pending"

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


def _gone(obj):
    """True when `obj` is None or has been deleted."""
    return obj is None or getattr(obj, "id", None) is None


def look_about_soon(room):
    """
    Something has changed in `room` that can put prey and a creature
    together (DR3): the creatures there look about on the next reactor
    turn, once however often this is asked before then (DRD6). It sets a
    delayed call and nothing else, and never raises. Called by
    `Room.at_object_receive` for a body, `Character.at_post_puppet`,
    `Creature.at_fight_ended`, `at_start` and the four places that move a
    body with no hook.

    Args:
        room (Object or None): where the change happened; None and a
            deleted room set nothing.
    """
    try:
        if _gone(room) or getattr(room.ndb, _LOOK_PENDING, False):
            return
        setattr(room.ndb, _LOOK_PENDING, True)
        delay(0, _look_about, room)
    except Exception:
        logger.log_trace(f"creature_turn: a look could not be set for {room!r}")
        try:
            setattr(room.ndb, _LOOK_PENDING, False)
        except Exception:
            pass


def _look_about(room):
    """
    The look's delayed call (DR3): the room's flag cleared, then the room
    read once, everyone in. It finds the creatures there with a temper and
    an empty slot, and does nothing more: what they do is DR-T16's. A room
    gone meanwhile finds nothing.

    Returns:
        list: the creatures that would look, in the room's order.
    """
    try:
        if _gone(room):
            return []
        setattr(room.ndb, _LOOK_PENDING, False)
        return [obj for obj in room.contents
                if obj.has_temper() and timed_actions.is_busy(obj) is None]
    except Exception:
        logger.log_trace(f"creature_turn: a look failed in {room!r}")
        return []


def _has_temper(prototype):
    """
    Whether `prototype` gives its creature a temper: Evennia's loading puts
    a top-level field such as `temper` among `attrs`, as
    (key, value, category, locks).
    """
    if prototype.get("temper"):
        return True
    return any(attr[0] == "temper" and attr[1] for attr in prototype.get("attrs") or ())


def _temper_species():
    """The species whose prototype carries a temper, by their creature tag."""
    species = set()
    for prototype in search_prototype():
        if not _has_temper(prototype):
            continue
        for tag in prototype.get("tags") or ():
            # A tag is (key, category[, data]); a bare string's second
            # letter is never the category, and the module asks no class.
            if len(tag) > 1 and tag[1] == CREATURE_TAG_CATEGORY:
                species.add(tag[0])
    return species


def at_start():
    """
    The server has started, after a reload as after a cold start (DR3's
    fifth event; `server/conf/at_server_startstop.py`). Two sweeps, each by
    tag and never over the world:

    - every room that holds a creature with a temper looks about -- its
      species found by the prototypes that carry one, and each creature
      asked `has_temper` too;
    - every creature whose home carries the spawn flag and that stands
      elsewhere sets its walk home again (OQ-DR9), its delayed call lost
      with the server: `arrived` decides, as at any arrival.

    Each part logs its own fault and never stops the start.
    """
    try:
        for species in sorted(_temper_species()):
            for creature in search_tag(species, category=CREATURE_TAG_CATEGORY):
                if creature.has_temper():
                    look_about_soon(creature.location)
    except Exception:
        logger.log_trace("creature_turn: the look at the server's start failed")
    try:
        homes = search_tag(SPAWN_FLAG, category=SPAWN_FLAG_CATEGORY)
        away = search_tag(category=CREATURE_TAG_CATEGORY).filter(
            db_home__in=homes).exclude(db_location=F("db_home"))
        for creature in away:
            arrived(creature)
    except Exception:
        logger.log_trace("creature_turn: the walks home at the server's start failed")

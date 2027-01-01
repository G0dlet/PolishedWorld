"""
A creature's turn (Dangerous Rooms Decomposition DRD3; Combat Design DR2-DR9).

What a creature decides lives here: to look about, to choose prey, to warn
and wait, to begin an attack, to follow, to flee and to go home. The fight
itself -- the exchange, the beat, the free blow on leaving -- is
`world/fight.py`'s, and is the same for both kinds of body; `world/fight.py`
never imports this module (DRD3). It tells the body instead, in MLD8's form:
`fight.begin` and `fight.turn_to` call the target's `at_attacked`, which a
character answers with nothing and a creature with `attacked` here.

DR-T13 builds the flight (DR9). A creature with no temper that is attacked
takes the slot with a flight whose wait is its own Initiative
(`fight.opening_wait`, ML3); the delayed call empties the slot, reads the
body and its room again (ML6 (3)), picks at random an exit it may pass and
walks through it as a traverse, so `Creature.at_pre_move` gives each
attacker its free blow (SR3). A blow that fells or kills it calls the walk
off. A creature with no exit, no Strike Rank or a temper stands, and
dodges as before.

DR-T14 builds the walk home (DR7 (4), DR9 (4)). A creature that arrives
anywhere -- `Creature.at_post_move` calls `arrived`, for the hunt's
flight too, a traverse with its hooks (HR-T2; HRD7) -- and is not at
home, with nothing else in the slot, takes the slot with the walk for
`HOME_WAIT` seconds. The delayed call reads it all again and moves it
home in one quiet `move_to`, a teleport with its hooks and no path
(OQ-DR4). Home is a room that counts it: one that carries the spawn
script's flag, so a creature at home in Limbo, in nothing or in a thing
stays where it is.
The walk's marker lies beside the slot (`going_home`, MLD7's form), and
an attack ends the walk before it does anything else.

DR-T15 builds the look (DR3, DRD6). Every event that can put prey and a
creature in one room calls `look_about_soon(room)`, which only sets a
delayed call, on the next reactor turn and once per room however often it
is asked before then: a body that walks in (`Room.at_object_receive`), a
statue that wakes (`Character.at_post_puppet`), a fight's end
(`at_fight_ended`, which `fight` tells the body at each end of `_beat`),
the server's start (`at_start`) and the four places that move a body with
no hook (tests/test_creature_turn_census.py holds the list). The delayed
call, `_look_about`, reads the room once all are in and finds the
creatures there with a temper and an empty slot; what they do is DR-T16's.
The call runs after the arriving player's `look`, so no line of the
creature's comes before the room (DR3). The server's start sends home too
every creature that stands away from a flagged home (OQ-DR9): its walk, a
delayed call, was lost.

DR-T23 keeps a lame creature where it is (DR11 (3)): one that
`creature_wounds.is_lame` answers for does not flee, follow or go home --
each delayed call reads it again, as it reads a body that lies -- and its
fight opens with no leap. It is lame until its damage has healed whole.

DR-T16 builds the choice and the warning (DR4, DR5, DR6 (3), DRD7 (2)).
Each creature the look finds chooses its prey (`choose_prey`): whoever
attacks it, then prey that stands, the last in first, then a body that
lies -- each asked `is_prey` and the guard, both rooms (HV7). The last in
is read from a stamp `Room.at_object_receive` writes (`came_in`); a body
with none counts as first in. The creature takes the slot with a wait of
one round, `WARNING_WAIT`, and only then tells the prey alone that it has
been seen, so a creature warns one prey at a time and a busy one warns
nobody. The wait's call (`_after_warning`) reads everything again (ML6
(3)): the prey is kept while it is prey here, an attacker before it;
otherwise the room looks again. What the creature then begins is
DR-T17's.

DR-T17 builds the attack (DR2, DR5, DR6, HB1). The body chosen -- by the
wait's call, by the look when the body attacks the creature or is the one
it fought last, or by an attack on a creature with a temper and an empty
slot -- is attacked at once through `fight.begin` (`_engage`), the
Initiative the species'. The fight then beats in `fight._beat` as a
character's does, and its lines to the creature fall away with no session.
At every beat the fight asks the body whom it strikes (`next_target`): the
creature chooses again with its target kept, so it turns to one that
stands when its target falls (DR5), goes on alone with the fallen -- each
blow a critical, HB1, which the exchange already makes -- and stops when
nobody is left that it may strike, a statue among them. Every body it
fights is kept in `ndb` (`_MET`), so neither the look after a fight -- a
fallen body it bit before another, among them -- nor a prey that steps out
and back is warned a second time (DR7 (3)); a reload loses them with the
fight (CT7), and the server's look warns again.

Combat Close-out CO-T6 ends that memory at a death (Combat Design DR14):
`Character.at_character_death` calls `died`, and every creature drops the
body from those it has met, so whoever goes back for their corpse is
warned as a stranger is (DR6 (3)). A body that walks out alive and back
is met as before.

Projectiles PJ-T16 has a pursuer arrive close (PJ6 (2)): `_pursue`, the
walk made, sets the pair of the creature and the prey it followed `close`
through `distance.set_close`, before it chooses; to every other body in
the room it stands at the room's start. `world/distance.py` imports
nothing of the game's (PJD3 (3)).

Projectiles PJ-T17 sends home at once a creature that cannot reach its
attacker (PJ6 (3), an addition to DR7 (4)): in `left`, a creature whose
fight names the body walking out -- or that the body attacked while it
warned, which a mark beside the warning keeps (`_warned_by`), the walker's
own intent being gone by then -- and whose exit leads out of its range
gives the fight or the warning up and takes the slot with its walk home
with no wait. One that has other prey in the room, one at home and a
lame one are left as they were; a pursuit or a walk home is never read.

Projectiles PJ-T18b closes the two gaps PJ-T18's probe found inside a
range (PJ6 (2), (3); OQ-PJ4). A body that attacked a creature while it
warned, and walks on inside its range, is followed as a fight is (`left`).
A pursuit keeps its prey beside it (`_PURSUING`, MLD7's form), and the
prey that comes back into the pursuer's room before the call falls due --
`came_in` asks -- has the pursuit given up as it comes in and stands close
to its pursuer, as an arrival does; the room's look then has the creature
go for it at once. A body a creature follows is kept among those it has
met (`_MET`), so neither the arrival nor the return warns it again.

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

from itertools import count
from random import choice

from django.db.models import F
from evennia.prototypes.prototypes import search_prototype
from evennia.utils import logger
from evennia.utils.search import search_tag
from evennia.utils.utils import delay

from typeclasses.characters import capital
from world import creature_wounds, distance, haven, fight, names, sleep, timed_actions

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

# Beside the slot, the walk's marker (MLD7's form, as `fight.intent_of`):
# it counts only while the slot holds the same marker, and an old one is
# never cleaned. The slot's key is never read (TR3; the census).
_HOMEWARD = "creature_homeward"

# Beside a warning, its marker (MLD7's form, as `_HOMEWARD`): it counts
# only while the slot holds the same marker, and an old one is never
# cleaned (PJ-T17's STOPP, val 1b).
_WATCHING = "creature_watching"

# Beside a warning, the body that attacked the creature while it warned
# (PJ6 (3); PJ-T17's STOPP, val 1b): (the warning's marker, the body),
# written by `attacked`, which starts nothing then, and read by `left` --
# by the time a body's walk reaches `left` its own slot is interrupted
# (`Character.at_pre_move`), so its intent no longer names anything.
_WARNED_BY = "creature_warned_by"

# Beside a pursuit, the prey it follows (PJ6 (2); PJ-T18b's STOPP 0, val
# 1): (the pursuit's marker, the prey), written by `left` and read by
# `came_in` when a body comes into the pursuer's room, so the prey that
# comes back before the call falls due is met at once. It counts only
# while the slot holds that pursuit, and an old one is never cleaned.
_PURSUING = "creature_pursuing"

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

# A body's arrival (DR4 (3), DR-T16): its room and a number that only
# grows, in `ndb`, written by `Room.at_object_receive`. It counts only in
# the room it names, as a marker counts only while the slot holds it; a
# reload loses the stamps and the count together.
_CAME_IN = "creature_came_in"
_ARRIVALS = count(1)

# The slot's key and label for the warning's wait (DR6 (3)).
WARN = "warn"
WATCHING = "watching"

# The wait between the warning and what follows, in real seconds: one
# round, as ML's `ROUND_SECONDS` stood at the lock (DR6 (3)). A calibration
# constant of its own: the round's dial changes the fight, not this window.
WARNING_WAIT = 5

# The warning (DRD7 (2)), to the prey alone: the creature as a sentence
# names it, at the start of a line.
WARNING = "{creature}'s head comes up. It has seen you, and it does not look away."

# The bodies a creature has fought (DR-T17): a list, added to when an attack
# begins and at each beat, read by the look, lost at a reload (CT7). A body
# deleted is dropped at each write, and a body that dies is dropped from
# every creature's list (`died`; DR14, CO-T6); nothing else is removed.
_MET = "creature_met"

# The room left behind is told, once the creature is through the exit (DR9,
# DRD7), and then the room it comes to, whose line names no direction: an
# exit need not have one that leads back. The creature is named as a
# sentence names it, *The rabbit* (MLD11).
FLED = "$You(creature) $conj(bolt, creature) {exit}."
BOLTED_IN = "$You(creature) $conj(bolt, creature) in."

# The slot's key and label for a pursuit (DR7 (1); DR-T18).
PURSUE = "pursue"
FOLLOWING = "following"

# A creature's range (DR7 (2), DRD8 (2)): a tag on rooms in this category,
# read from the creature's home. DR-T19's seed field writes it; a home with
# none -- the rabbit's -- follows nobody.
RANGE_CATEGORY = "creature_range"

# The room left behind is told when a creature follows its prey out (DRD7),
# and then the room it comes to, before it goes for anyone (`fight.BEGUN`):
# whoever waits there, as an archer may (PJD5), reads it arrive. Both named as
# a sentence names them (MLD11).
FOLLOWED = "$You(creature) $conj(go, creature) {exit} after $you(prey)."
CAME_AFTER = "$You(creature) $conj(come, creature) in after $you(prey)."


def attacked(creature, attacker):
    """
    An attack on `creature` has begun (DR9): one with no temper takes the
    slot with a flight; one with a temper fights back at once (DR9 (2),
    DR-T17), its prey chosen with the attacker kept, so the guard is asked
    and no warning comes first. Called by `Creature.at_attacked`, from
    `fight.begin` and `fight.turn_to`.

    Nothing starts when the creature's slot already holds anything -- a
    second attacker meets the flight that waits, which gives it its free
    blow too; a warning stands, and the attacker comes first when it falls
    due (DR-T16); a fight goes on, the beat choosing again -- or when it has
    no Strike Rank, which has no Initiative and stands (DR-T10). A warning
    that stands keeps the attacker beside it (`_warned_by`; PJ6 (3),
    PJ-T17), for `left` to read when that body walks out: out of the
    range it is sent home, inside it is followed (PJ-T18b). A walk home
    in the slot is ended first (DR7 (4), DR-T14): the creature then flees,
    or fights, as one with an empty slot does.

    Args:
        creature (Object): the body attacked.
        attacker (Object): who attacks it.

    Returns:
        object or None: the flight's or the fight's marker, or None when
            none began.
    """
    try:
        if going_home(creature):
            timed_actions.interrupt(creature)
        if timed_actions.is_busy(creature) is not None:
            if _held(creature, _WATCHING):
                setattr(creature.ndb, _WARNED_BY,
                        (timed_actions.is_busy(creature).marker, attacker))
            return None
        if creature.has_temper():
            chosen = choose_prey(creature, kept=attacker)
            return _engage(creature, chosen) if chosen is not None else None
        wait = fight.opening_wait(creature)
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
    longer stands in a room, lies helpless or is lame (DR11 (3); DR-T23)
    stays, and nothing is said; so does one with no exit it may pass.
    Otherwise one exit is chosen at random and the creature walks through
    it as a traverse -- `move_to` with its hooks and without its
    announcements -- so `Creature.at_pre_move` gives each attacker one free
    exchange, and refuses the walk when one fells or kills it. The room
    left and the room it comes to are told only once the walk is made.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return
        room = creature.location
        if room is None or creature.is_helpless() or creature_wounds.is_lame(creature):
            return
        exits = _passable(creature, room)
        if not exits:
            return
        exit_ = choice(exits)
        if creature.move_to(exit_.destination, quiet=True, move_type="traverse",
                            exit_obj=exit_):
            room.msg_contents(FLED, from_obj=creature, mapping={
                "creature": names.InSentence(creature), "exit": exit_})
            exit_.destination.msg_contents(BOLTED_IN, from_obj=creature, mapping={
                "creature": names.InSentence(creature)})
    except Exception:
        logger.log_trace(f"creature_turn: a flight failed for {creature.dbref}")


def _held(creature, name):
    """
    Whether the marker kept beside `creature`'s slot under `name` is the
    one the slot holds (MLD7's form). Reads only.
    """
    marker = getattr(creature.ndb, name, None)
    record = timed_actions.is_busy(creature)
    return marker is not None and record is not None and record.marker is marker


def going_home(creature):
    """
    Whether `creature`'s slot holds its walk home (MLD7's form): the walk's
    marker beside the slot, and the slot holding the same marker.

    Args:
        creature (Object): the body asked.

    Returns:
        bool
    """
    return _held(creature, _HOMEWARD)


def _beside(creature, name):
    """
    The body kept beside `creature`'s slot under `name`, as (the slot's
    marker, the body), or None: it counts only while the slot holds that
    marker (MLD7's form). Reads only.
    """
    stamp = getattr(creature.ndb, name, None)
    record = timed_actions.is_busy(creature)
    if not stamp or record is None or record.marker is not stamp[0]:
        return None
    return stamp[1]


def _warned_by(creature):
    """
    The body that attacked `creature` while it warned (PJ-T17), or None:
    the mark counts only while the slot holds the warning it was written
    beside. Reads only.
    """
    return _beside(creature, _WARNED_BY)


def _pursuing(creature):
    """
    The prey `creature`'s pursuit follows (PJ-T18b), or None: the mark
    counts only while the slot holds the pursuit it was written beside.
    Reads only.
    """
    return _beside(creature, _PURSUING)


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
    seconds. Called by `Creature.at_post_move` -- the hunt's flight
    reaches it there, a traverse with its hooks (HR-T2; HRD7) -- and by the
    look for a creature that finds nobody (DR-T18). It sets a delayed
    call and nothing else (DRD3).

    Args:
        creature (Object): the body that arrived.

    Returns:
        object or None: the walk's marker, or None when none began.
    """
    try:
        if _away(creature) is None or timed_actions.is_busy(creature) is not None:
            return None
        return _walk_home(creature, HOME_WAIT)
    except Exception:
        logger.log_trace(f"creature_turn: a walk home failed to begin for {creature.dbref}")
        return None


def _walk_home(creature, seconds):
    """
    Take `creature`'s slot with its walk home, falling due in `seconds`,
    and keep the walk's marker beside it: the walk's one writer, for
    `arrived` (`HOME_WAIT`) and `left` (no wait; PJ6 (3), PJ-T17's STOPP 0,
    val 2). The delayed call reads everything again. A slot that holds
    anything refuses it.

    Returns:
        object or None: the walk's marker, or None when none began.
    """
    marker = timed_actions.start(creature, HOME, seconds, _go_home, label=GOING_HOME)
    if marker is not None:
        setattr(creature.ndb, _HOMEWARD, marker)
    return marker


def _go_home(creature, marker):
    """
    The walk's delayed call (DR7 (4)): the slot is emptied first, then
    everything is read again (ML6 (3)) -- a helpless body, a home gone or
    no longer flagged, and one already home stay. One that lies on the
    ground does not go (DR10 (4); DR-T20): the teleport asks nothing, so the
    walk asks, and takes the slot again with a whole walk (`arrived`); so
    does one that is lame (DR11 (3); DR-T23), until its damage has healed.
    Otherwise one quiet
    `move_to` home, a teleport with its hooks: no exit, no path, no free
    blow (SR3 asks a traverse), and nobody on the way sees it (OQ-DR4).
    Its arrival home starts nothing.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return
        if creature.is_helpless():
            return
        if fight.lies(creature) or creature_wounds.is_lame(creature):
            arrived(creature)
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
    read once, everyone in. Each creature there with a temper and an empty
    slot chooses its prey and warns it (DR-T16), in the room's order, each
    for itself -- or attacks it at once, with no warning, when the prey
    attacks it or is a body it has fought (`_met`; DR-T17). One that finds
    nobody and stands away from home sets its walk (`arrived`; DR-T18): a
    pursuit's arrival ends the walk, and a fight's end sets none. A room
    gone meanwhile finds nothing.

    Returns:
        list: the creatures that looked, in the room's order.
    """
    try:
        if _gone(room):
            return []
        setattr(room.ndb, _LOOK_PENDING, False)
        found = [obj for obj in room.contents
                 if fight.answers(obj, "has_temper")
                 and timed_actions.is_busy(obj) is None]
    except Exception:
        logger.log_trace(f"creature_turn: a look failed in {room!r}")
        return []
    for creature in found:
        try:
            prey = choose_prey(creature)
            if prey is None:
                arrived(creature)
                continue
            if _met(creature, prey) or prey in fight.attackers_of(creature):
                _engage(creature, prey)
            else:
                warn(creature, prey)
        except Exception:
            logger.log_trace(f"creature_turn: a choice failed for {creature.dbref}")
    return found


def came_in(body, room):
    """
    Stamp `body` as come into `room` now (DR4 (3)): called by
    `Room.at_object_receive` for a body, before the look. Then every
    creature in `room` whose pursuit follows `body` -- the prey come back
    before the pursuit's call fell due -- gives the pursuit up, its slot
    claimed and nothing said, and stands close to it, as an arrival in
    pursuit does (PJ6 (2); PJ-T18b's STOPP 0, val 1): the look that
    follows has it go for `body` at once, a body it follows being one it
    has met. The pursuit's call then falls due on a slot that no longer
    holds it, and does nothing. Writes `ndb` only, and never raises.
    """
    try:
        setattr(body.ndb, _CAME_IN, (room, next(_ARRIVALS)))
    except Exception:
        logger.log_trace(f"creature_turn: an arrival could not be stamped for {body!r}")
    try:
        for creature in [obj for obj in room.contents if _pursuing(obj) is body]:
            timed_actions.claim(creature, timed_actions.is_busy(creature).marker)
            distance.set_close(creature, body)
    except Exception:
        logger.log_trace(f"creature_turn: a pursuer could not meet {body!r} again")


def _arrival(body):
    """`body`'s stamp in the room it stands in; 0 when it has none there."""
    stamp = getattr(body.ndb, _CAME_IN, None)
    if not stamp or stamp[0] != body.location:
        return 0
    return stamp[1]


def _latest(bodies, kept):
    """`kept` if it is among `bodies`, else the last in; None for none."""
    if kept is not None and kept in bodies:
        return kept
    latest = None
    for body in bodies:                         # the room's order breaks a tie
        if latest is None or _arrival(body) >= _arrival(latest):
            latest = body
    return latest


def _candidates(creature):
    """
    The bodies `creature` may go for in its room, in the room's order:
    prey (`is_prey`) that the guard lets through, both rooms (HV7). Read by
    `choose_prey` and by `left` (PJ-T17's STOPP 0, val 3). Reads only.
    """
    room = creature.location
    if room is None:
        return []
    return [obj for obj in room.contents
            if obj is not creature and fight.answers(obj, "is_prey")
            and not haven.attack_refusal(creature, obj)]


def choose_prey(creature, kept=None):
    """
    The body `creature` goes for (DR4 (2), (3); DR5), read from its room:
    prey (`is_prey`, so never a statue nor a creature) that the guard lets
    through, both rooms (HV7). Among them, whoever attacks the creature
    (`fight.attackers_of`) and stands; then one that stands, the last in first; then
    one that lies senseless, collapsed or asleep (`is_helpless`), the last in
    first.
    Reads only.

    Args:
        creature (Object): the creature that chooses.
        kept (Object, optional): a body that keeps its place within its
            step -- the prey already warned (DR4 (3)).

    Returns:
        Object or None
    """
    candidates = _candidates(creature)
    if not candidates:
        return None
    standing = [obj for obj in candidates if not obj.is_helpless()]
    lying = [obj for obj in candidates if obj.is_helpless()]
    # A body that has fallen strikes nobody, though its slot may still hold
    # its fight until its own next beat (DR5; DR-T17).
    attackers = [obj for obj in fight.attackers_of(creature) if obj in standing]
    for step in (attackers, standing, lying):
        chosen = _latest(step, kept)
        if chosen is not None:
            return chosen
    return None


def warn(creature, prey):
    """
    `creature` has seen `prey` (DR6 (3), DRD7 (2)): it takes the slot with
    a wait of one round, and only then the prey alone is told -- a creature
    whose slot holds anything warns nobody, so it warns one prey at a time.
    A prey that sleeps wakes to it, and has the round that anyone awake has
    (`sleep.startle`; Sleep and Bedroll NI-T5, NID4); one that has collapsed
    is told and lies there.

    Returns:
        object or None: the wait's marker, or None when none began.
    """
    marker = timed_actions.start(creature, WARN, WARNING_WAIT, _after_warning,
                                 prey, label=WATCHING)
    if marker is None:
        return None
    setattr(creature.ndb, _WATCHING, marker)
    sleep.startle(prey)
    prey.msg(WARNING.format(creature=capital(creature.name_in_sentence(prey))))
    return marker


def _after_warning(creature, prey, marker):
    """
    The wait's delayed call (DR6 (3), ML6 (3)): the slot is emptied first,
    then everything is read again. A creature helpless or nowhere does
    nothing. The prey warned is kept while it is still the creature's
    choice -- prey here, let through by the guard, and not fallen while
    another stands -- and an attacker of the creature comes before it.
    Otherwise the room looks again, and another may be warned. The body
    kept or the attacker is attacked at once (`_engage`, DR-T17).

    Returns:
        Object or None: the body the creature goes for, or None.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return None
        room = creature.location
        if room is None or creature.is_helpless():
            return None
        chosen = choose_prey(creature, kept=prey)
        if chosen is not None and (chosen is prey
                                   or chosen in fight.attackers_of(creature)):
            _engage(creature, chosen)
            return chosen
        look_about_soon(room)
        return None
    except Exception:
        logger.log_trace(f"creature_turn: a warning's wait failed for {creature.dbref}")
        return None


def _met(creature, body):
    """Whether `creature` has fought `body` since the server started."""
    return any(met is body for met in getattr(creature.ndb, _MET, None) or ())


def _remember(creature, body):
    """
    Keep `body` among those `creature` has fought (DR-T17): once, and with
    every body since deleted dropped, so the list is no longer than the
    bodies it met that still exist.
    """
    kept = [met for met in getattr(creature.ndb, _MET, None) or ()
            if met is not body and not _gone(met)]
    setattr(creature.ndb, _MET, kept + [body])


def died(body):
    """
    `body` has died (DR14; Combat Close-out CO-T6): every creature forgets
    it, so the body that comes back for its corpse is warned again (DR6
    (3)) and not gone for at once (`_met`). Called by
    `Character.at_character_death`. A sweep by the creature tag, as
    `at_start`'s walks home are, and never over the world; a creature
    that met nobody, or not this body, is left as it was. It reads and
    writes `ndb` alone, and never raises.

    Args:
        body (Object): the body that died.

    Returns:
        list: the creatures that forgot it.
    """
    forgot = []
    try:
        for creature in search_tag(category=CREATURE_TAG_CATEGORY):
            met = getattr(creature.ndb, _MET, None) or ()
            if any(other is body for other in met):
                setattr(creature.ndb, _MET, [other for other in met if other is not body])
                forgot.append(creature)
    except Exception:
        logger.log_trace(f"creature_turn: a death could not be forgotten for {body!r}")
    return forgot


def _engage(creature, prey):
    """
    `creature` attacks `prey` (DR2, DR6 (2); DR-T17): `fight.begin`, the
    Initiative the species', the room told by `BEGUN`, and the species'
    `leaps` handed on, so the fight opens with a leap (DR11 (1), DRD5 (3);
    DR-T22) -- none when it is lame (DR11 (3); DR-T23). Asks nothing else
    -- the caller chose `prey` through `choose_prey`, the guard asked -- and
    keeps `prey` among the bodies met when the slot is taken.

    Returns:
        object or None: the fight's marker, or None when none began.
    """
    leaps = bool(creature.leaps) and not creature_wounds.is_lame(creature)
    marker = fight.begin(creature, prey, leap=leaps)
    if marker is not None:
        _remember(creature, prey)
    return marker


def next_target(creature, current):
    """
    Whom `creature` strikes at this beat (DR5; DR-T17), asked by
    `fight._beat` through `Creature.next_target`: its choice made again
    with `current` kept, so an attacker comes first, one that stands
    before one that lies, and `current` holds its place within its step.
    None when nobody is left it may strike -- a statue, a body in a haven
    -- and the fight ends. Keeps the body chosen among those met. A fault
    keeps `current`.

    Args:
        creature (Object): the creature whose fight beats.
        current (Object): its target now.

    Returns:
        Object or None
    """
    try:
        chosen = choose_prey(creature, kept=current)
        if chosen is not None:
            _remember(creature, chosen)
        return chosen
    except Exception:
        logger.log_trace(f"creature_turn: a target could not be chosen for {creature.dbref}")
        return current


def _range_tags(room):
    """The keys of `room`'s tags in `RANGE_CATEGORY`, as a set."""
    return set(room.tags.get(category=RANGE_CATEGORY, return_list=True) or ())


def range_of(creature):
    """
    The range `creature` follows inside (DR7 (2), DRD8 (2)): the keys of
    its home's tags in `RANGE_CATEGORY`. Reads only.

    Args:
        creature (Object): the body asked.

    Returns:
        set: empty for a home with none, or no home -- it follows nobody.
    """
    home = creature.home
    if _gone(home):
        return set()
    return _range_tags(home)


def _inside(creature, room):
    """Whether `room` is in `creature`'s range: a key shared, and no haven."""
    if _gone(room) or haven.is_haven(room):
        return False
    return bool(range_of(creature) & _range_tags(room))


def left(body, room, exit_obj=None):
    """
    `body` walks out of `room` (DR7 (1); DR-T18): each creature there whose
    fight names it, that has a temper and whose range holds the exit's
    destination, gives up the fight -- its slot claimed, nothing said -- and
    takes the slot with a pursuit one of its beats long (`beat_seconds`).
    Called by `Room.at_object_leave` for a body, after its free blows (SR3,
    `at_pre_move`) and before it has moved. Only a walk through an exit of
    `room` is followed: a teleport, `home` and a death's move are not. A
    warning is not followed (DR6 (3)), and a lame creature follows nobody
    (DR11 (3); DR-T23): its fight goes on. It sets delayed calls and nothing
    else (DRD3), and never raises.

    A creature that `body` attacked while it warned (`_warned_by`) is
    followed as one whose fight names it (PJ6 (3) inside the range;
    PJ-T18b's STOPP 0, val 2): its warning is given up as a fight is. The
    prey is kept beside each pursuit (`_PURSUING`), for `came_in`, and
    among the bodies the creature has met, so it is gone for at once.

    A creature that cannot reach its attacker goes home at once (PJ6 (3);
    PJ-T17): one whose fight names `body`, or that `body` attacked while it
    warned (`_warned_by`), that has a temper, is not lame, stands away from
    home and has no prey in the room but `body`, and whose range does not
    hold the exit's destination (`_cannot_reach`), gives up its fight or
    its warning -- its slot claimed, nothing said -- and takes the slot
    with its walk home with no wait (`_walk_home`); the delayed call falls
    due once `body` has moved. One with other prey in the room
    (`_candidates`) is left to its fight, whose beat turns to it as
    before.

    Args:
        body (Object): the body walking out.
        room (Object): the room it leaves.
        exit_obj (Object, optional): the exit it walks through.

    Returns:
        list: the pursuits' markers.
    """
    started = []
    try:
        if exit_obj is None or exit_obj.location != room:
            return started
        destination = exit_obj.destination
        warned = [obj for obj in room.contents
                  if obj is not body and _warned_by(obj) is body]
        attackers = list(dict.fromkeys(fight.attackers_of(body) + warned))
        followers = [obj for obj in attackers
                     if obj.has_temper() and _inside(obj, destination)]
        followers = [obj for obj in followers if not creature_wounds.is_lame(obj)]
        homeward = [obj for obj in attackers if _cannot_reach(obj, body, destination)]
    except Exception:
        logger.log_trace(f"creature_turn: a pursuit could not be read for {body!r}")
        return started
    for creature in followers:
        try:
            seconds = fight.beat_seconds(creature)
            if seconds is None:
                continue
            record = timed_actions.is_busy(creature)
            if record is not None:
                timed_actions.claim(creature, record.marker)
            marker = timed_actions.start(creature, PURSUE, seconds, _pursue,
                                         body, exit_obj, label=FOLLOWING)
            if marker is not None:
                setattr(creature.ndb, _PURSUING, (marker, body))
                _remember(creature, body)
                started.append(marker)
        except Exception:
            logger.log_trace(f"creature_turn: a pursuit failed to begin for {creature.dbref}")
    for creature in homeward:
        try:
            record = timed_actions.is_busy(creature)
            if record is not None:
                timed_actions.claim(creature, record.marker)
            _walk_home(creature, 0)
        except Exception:
            logger.log_trace(f"creature_turn: a walk home failed to begin for {creature.dbref}")
    return started


def _cannot_reach(creature, body, destination):
    """
    Whether `creature` goes home at once as `body` walks to `destination`
    (PJ6 (3); PJ-T17's STOPP 0, val 3): a temper, not lame, a home it
    stands away from, a destination outside its range, and no prey in its
    room but `body`. Reads only. A pursuit and a walk home are never asked
    (val 4): their slot holds neither a fight nor a warning, so neither
    reading in `left` finds them.
    """
    return (creature.has_temper() and not creature_wounds.is_lame(creature)
            and _away(creature) is not None
            and not _inside(creature, destination)
            and not any(obj is not body for obj in _candidates(creature)))


def _pursue(creature, prey, exit_, marker):
    """
    The pursuit's delayed call (DR7 (1), (3); ML6 (3)): the slot emptied
    first, then everything read again. A creature helpless or nowhere stays.
    One that lies on the ground (DR10 (4); DR-T20), or is lame (DR11 (3);
    DR-T23), whose exit is gone, no longer in its room or not passable,
    whose prey no longer stands beyond it, or whose range no longer holds
    the room there stays too, and its room looks about. Otherwise it walks
    through as a traverse -- `Creature.at_pre_move` gives each attacker its
    free blow (SR3) and refuses the walk when one fells it -- and the room
    left is told, then the room it came to. Arrived, it chooses with the
    prey kept: nobody leaves the walk home its arrival set; a body met or an
    attacker is gone for at once, the walk ended first (DR-T14), with a new
    Initiative and no warning (`_engage`) -- the prey it followed among
    them, `left` having kept it among those met (PJ-T18b); any other is the
    arrival's look's to warn. A prey come back with a hook has had the
    pursuit given up by `came_in`, so this call does nothing.

    Arrived, and before the room is told or it chooses, it stands close to
    the prey it followed (PJ6 (2); PJ-T16's STOPP 0, val 1 and 2): the
    prey, and not the body it then chooses; any other pair stands at the
    room's start. A creature that stays writes nothing.

    Returns:
        object or None: the fight's marker, or None when none began.
    """
    try:
        if not timed_actions.claim(creature, marker):
            return None
        room = creature.location
        if room is None or creature.is_helpless():
            return None
        destination = None if _gone(exit_) else exit_.destination
        if (fight.lies(creature) or creature_wounds.is_lame(creature)
                or destination is None
                or exit_.location != room or _gone(prey)
                or prey.location != destination or not _inside(creature, destination)
                or not exit_.access(creature, "traverse")):
            look_about_soon(room)
            return None
        if not creature.move_to(destination, quiet=True, move_type="traverse",
                                exit_obj=exit_):
            return None
        distance.set_close(creature, prey)
        room.msg_contents(FOLLOWED, from_obj=creature, mapping={
            "creature": names.InSentence(creature), "prey": names.InSentence(prey),
            "exit": exit_})
        destination.msg_contents(CAME_AFTER, from_obj=creature, mapping={
            "creature": names.InSentence(creature), "prey": names.InSentence(prey)})
        chosen = choose_prey(creature, kept=prey)
        if chosen is None:
            return None
        if going_home(creature):
            timed_actions.interrupt(creature)
        if _met(creature, chosen) or chosen in fight.attackers_of(creature):
            return _engage(creature, chosen)
        return None
    except Exception:
        logger.log_trace(f"creature_turn: a pursuit failed for {creature.dbref}")
        return None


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

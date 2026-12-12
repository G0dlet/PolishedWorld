"""
Distance: how far apart two bodies in one room stand, in steps, and where a
pair begins. This module answers a room's start (PJ-T7) and holds the
pair's table, its writer and its reader (PJ-T13); `world/melee.py` and
`world/creature_turn.py` read them from PJ-T14 on.

Projectiles Decomposition, Tasks PJ-T7 and PJ-T13; the locks are the Combat
Design's §4.19 (PJ2, PJ6 (5)) and the decomposition's PJD3 (3), PJD4 and
PJD5.

THE STEPS (PJ2 (2))
-------------------
The steps are ordered data, nearest first: `close`, then `open`. Close
combat needs `close`; a step nearer moves one place towards the start of
`STEPS` and never past it, and a step costs a Combat Action (SR2, PJ-T14).
There are two (PJ3): both put every target inside a sling's and a bow's
Range, so a shot has no Range term. A third waits for a room wide enough
(OQ-PJ3); it is one more name in `STEPS`, and nothing that reads a step's
name changes.

A ROOM'S START (PJ2 (3), PJD5)
------------------------------
A room says where a pair begins with the Attribute `room.db.start_distance`,
a step's name. A room without it begins `open`, so no room that existed
before the slice is touched. The seed writes it where it gives it and
nowhere else (`world/seed_data.py`), as the haven's flag is written
(HV3): The Den alone is `close` (PJ6 (5)) -- *a shelf of rock ... a low
opening under the stone*, a room where two bodies cannot stand apart. A
creature's home beginning close is the tactic PJ6 gives: the wolf leaves
the den only in pursuit and arrives close to its prey, while an archer who
waits in The Hollow stands open to it.

The Attribute is read here and nowhere else: every other module asks
`start(room)`, and `tests/test_distance.py`'s census holds that. Staff set
it with `@set here/start_distance = close` and take it off with
`@set here/start_distance =`. The word is compared as it stands: a word that
is no step -- `Close`, a typo, a number -- begins `open`, and the read logs
a warning naming the room, so that whoever set it can find it. A missing
Attribute is no error and logs nothing.

A database that existed before the seed carried the field gets The Den's
value by a `py` line in the Alpha Runbook's §7 (PJD5 (4); PJ-T26): the
seeder never touches a room it finds.

THE PAIR'S TABLE (PJ2 (1), (4), (5), PJD4)
-----------------------------------------
A pair's distance is the pair's *in its room*: `room.ndb` holds one table,
the pair's two ids, in no order, to a row. A pair with no row stands at the
room's start, so a room nobody has closed a step in has no table at all.
Pairs are independent (PJ2 (5)): a wolf can stand close to one body and
open to another, and no geometry is kept.

One function reads, `between(a, b)`. It answers a step's name for two
bodies that stand in one room, and `None` for any other pair -- two rooms,
no room, a body and itself -- so that no caller takes *no distance* for
`open` (PJ-T13's STOPP 0, choice 2). It writes nothing.

One function writes, `_write`, and three callers go through it (PJD4 (3)):
`nearer(a, b)`, a step closed (PJ-T14); `set_close(a, b)`, a pursuer that
arrives (PJ-T16); and `strike(body, room)`, a body that walks out, called
by `Room.at_object_leave`. `tests/test_distance.py`'s census holds that
`_write` alone stores, and that `_row` hands out one row and never the
table.

A ROW THAT IS OLD (OQ-PJ9; PJ-T13's STOPP 0, choice 1)
------------------------------------------------------
A row must not outlive the standing it describes: a pair that parts and
meets in the same room an hour later stands at the room's start. The hook
strikes a leaver's rows, but not every move runs a hook --
`move_to(..., move_hooks=False)` calls neither `at_object_leave` nor
`at_object_receive` (Evennia 6.1.0, `objects/objects.py:1288`, `:1318`),
and that is how a death relocates a body, how the hunt's quarry bolts and
how a protocol's `py` line moves one; an assignment to `location` and a
delete run none either. So the reader does not lean on the hook. Each
body carries a stamp of its last change of room, and a row carries the
pair's two stamps as they were when it was written; the reader counts a
row only while both still match.

The stamp is written by `moved(body)`, which
`ObjectParent.at_db_location_postsave` calls for a body: Evennia calls
that hook after the location field is saved, *no matter how*
(`objects/models.py:374`; the idmapper, `utils/idmapper/models.py:490`),
so a move with its hooks, one without, an assignment, a creation and a
delete all stamp. `moved` stamps only when the room is another than the
stamp names, so a save that changes no room ages no row.
`creature_turn.came_in` is another stamp and is not this one: it is
written by `Room.at_object_receive` alone and says who came in last
through a door (DR4 (3)).

The stamps and the table live in `ndb` and the count in this module, so a
reload loses them together and every pair stands at its room's start
(CT7). Nothing is cleaned (PJ2 (4), ML8 (4)): a row whose body was
deleted, or went out with no hook, lies in the table until the reload and
is never counted. A row is small and is written only by a step or a
pursuit.

This module imports nothing of the game's and nothing of the fight
(PJD3 (3)), so the fight, the creature's turn, the seed and the
typeclasses can all import it without a cycle.
"""

from itertools import count

from evennia.utils import logger

# PJ2 (2): nearest first. The order is the rule -- a step nearer is the
# name before -- so it is a tuple, and a test holds it.
CLOSE = "close"
OPEN = "open"
STEPS = (CLOSE, OPEN)

# PJ2 (3): the Attribute a room's start is read from, here alone.
ATTRIBUTE = "start_distance"

# PJD4 (1): the pair's table, in the room's `ndb`: a frozenset of the two
# ids to a row, `(step, stamps)`. Named in `_row` and `_write` alone.
_TABLE = "distance_pairs"

# OQ-PJ9: a body's last change of room, in its `ndb`: the room and a number
# that only grows. Written by `moved` alone.
_MOVED = "distance_moved"
_MOVES = count(1)


def start(room):
    """
    Where a pair of bodies begins in `room` (PJ2 (3)).

    Args:
        room (Object or None): the room asked about, usually a body's
            `location`.

    Returns:
        str: a name in `STEPS`. `OPEN` for no room at all, for a room with
        no `start_distance` (or one set to nothing), and for a word that is
        no step, the last with a logged warning; else the room's own step.

    The word is compared as it is stored, so `"Close"` is no step (STOPP 0,
    choice 2): one rule, and the log line says what to mend. An error in the
    read itself is not caught, as `haven.is_haven` does not catch one.
    """
    if room is None:
        return OPEN
    word = room.attributes.get(ATTRIBUTE)
    if word is None or word == "":
        return OPEN
    if word in STEPS:
        return word
    logger.log_warn(
        f"distance: {room.key}(#{room.id}) has {ATTRIBUTE}={word!r}, "
        f"which is no step {STEPS}; read as {OPEN!r}."
    )
    return OPEN


def moved(body):
    """
    Stamp `body` as having changed room (OQ-PJ9): called by
    `ObjectParent.at_db_location_postsave` for a body, after every save of
    its location. A save that leaves it in the room its stamp names stamps
    nothing. Writes `ndb` only, and never raises.

    Args:
        body (Object): the body whose location was saved.
    """
    try:
        room = body.db_location
        stamp = getattr(body.ndb, _MOVED, None)
        if stamp is not None and stamp[0] == room:
            return
        setattr(body.ndb, _MOVED, (room, next(_MOVES)))
    except Exception:
        logger.log_trace(f"distance: a move could not be stamped for {body!r}")


def _key(a, b):
    """The pair's key (PJD4 (2)): its two ids in no order, so one value."""
    return frozenset((a.id, b.id))


def _stamps(a, b):
    """The pair's two stamps as they stand now, each with its body's id."""
    return frozenset((body.id, getattr(body.ndb, _MOVED, None)) for body in (a, b))


def _shared_room(a, b):
    """The room `a` and `b` both stand in; None for any other pair."""
    if a is None or b is None or a is b:
        return None
    room = a.location
    if room is None or b.location != room:
        return None
    return room


def _row(room, key):
    """The row stored for `key` in `room`, or None. Reads only."""
    table = getattr(room.ndb, _TABLE, None)
    if not table:
        return None
    return table.get(key)


def _write(room, put=None, strike=None):
    """
    The table's one writer (PJD4 (3)).

    Args:
        room (Object): the room whose table is written.
        put (tuple, optional): `(key, row)`, a row to store.
        strike (int, optional): a body's id; every row that names it goes.

    A room gets its table with its first row, never by a strike.
    """
    table = getattr(room.ndb, _TABLE, None)
    if table is None:
        if put is None:
            return
        table = {}
        setattr(room.ndb, _TABLE, table)
    if strike is not None:
        for key in [key for key in table if strike in key]:
            del table[key]
    if put is not None:
        key, row = put
        table[key] = row


def between(a, b):
    """
    How far apart `a` and `b` stand (PJ2 (4), PJD4 (4)). The one reader.

    Args:
        a, b (Object or None): two bodies, in either order.

    Returns:
        str or None: a name in `STEPS` for two bodies that stand in one
        room -- the pair's row while it is theirs, else the room's start
        (`start`). None for a pair that has no distance: two rooms, no
        room, one body twice, or no body.

    A row is the pair's only while both bodies carry the stamps it was
    written with (OQ-PJ9), so one that went out and came back stands at the
    room's start whatever moved it. Reads only.
    """
    room = _shared_room(a, b)
    if room is None:
        return None
    row = _row(room, _key(a, b))
    if row is not None and row[1] == _stamps(a, b):
        return row[0]
    return start(room)


def _set(a, b, step_for):
    """Write the pair's step as `step_for(now)` gives it; the step, or None."""
    room = _shared_room(a, b)
    if room is None:
        return None
    now = between(a, b)
    step = step_for(now)
    if step != now:
        _write(room, put=(_key(a, b), (step, _stamps(a, b))))
    return step


def nearer(a, b):
    """
    Move the pair one step nearer (PJ2 (2), PJD6): the name before in
    `STEPS`, and never past the first. Whoever closes, the pair has one
    value, and no other pair moves (PJ2 (5)).

    Args:
        a, b (Object): two bodies in one room, in either order.

    Returns:
        str or None: the step the pair now stands at; None, and nothing
        written, for a pair that has no distance. Nothing is written
        either where the pair already stands nearest.
    """
    return _set(a, b, lambda now: STEPS[max(STEPS.index(now) - 1, 0)])


def set_close(a, b):
    """
    Set the pair `close` (PJ6 (2); PJ-T16's pursuer that arrives).

    Args:
        a, b (Object): two bodies in one room, in either order.

    Returns:
        str or None: `CLOSE`; None, and nothing written, for a pair that
        has no distance.
    """
    return _set(a, b, lambda now: CLOSE)


def strike(body, room):
    """
    Strike every row of `body` in `room` (PJD4 (3)): called by
    `Room.at_object_leave` for a body that walks out, before it has moved.
    Never raises: an error in that hook would stop the move
    (`objects/objects.py:1288`).

    Args:
        body (Object): the body leaving.
        room (Object): the room it leaves.
    """
    try:
        if body is None or room is None:
            return
        _write(room, strike=body.id)
    except Exception:
        logger.log_trace(f"distance: the rows of {body!r} could not be struck in {room!r}")

"""
Distance: how far apart two bodies in one room stand, in steps, and where a
pair begins. This module answers a room's start (PJ-T7); the pair's table,
its writer and its reader come with PJ-T13, and `world/melee.py` and
`world/creature_turn.py` read them from PC2 and PC3.

Projectiles Decomposition, Task PJ-T7; the locks are the Combat Design's
§4.19 (PJ2 (2), (3), PJ6 (5)) and the decomposition's PJD3 (3) and PJD5.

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

This module imports nothing of the game's and nothing of the fight
(PJD3 (3)), so the fight, the creature's turn and the seed can all import
it without a cycle.
"""

from evennia.utils import logger

# PJ2 (2): nearest first. The order is the rule -- a step nearer is the
# name before -- so it is a tuple, and a test holds it.
CLOSE = "close"
OPEN = "open"
STEPS = (CLOSE, OPEN)

# PJ2 (3): the Attribute a room's start is read from, here alone.
ATTRIBUTE = "start_distance"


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

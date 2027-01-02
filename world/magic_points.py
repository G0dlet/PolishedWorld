"""
world/magic_points.py
=====================
How many Magic Points a body has (Magic Design MG3, MG4, MG7; Hearth Magic
MH-T1, MHD1). The one writer of `db.magic_points`.

    ceiling(char)                     the most it can have: its POW
    points(char)                      whole points now
    seconds_to_full(char, bedded)     game seconds, awake or on the ground, or
                                      asleep on bedding
    take(char, points)                False, and nothing taken, if it has fewer
    give_back(char, points)           a casting that came to nothing by a fault
    settle(char)                      reckon the time awake to now
    slept(char, seconds, bedded)      reckon time asleep instead

The first three only read. A record is

    {"left": parts of a point, "at": the game second they were reckoned}

and no record means full, so a body that never cast has none and needs no
backfill. Whatever fills a body takes its record off.

THE RATE
--------
From empty to full takes 12 game hours whatever the POW, and half of that
asleep on bedding (Legend core p. 154). A game second so gives POW parts of
43,200 to a point, a whole number: nothing is lost to rounding, however often
it is reckoned. Nothing ticks. A reading adds the time since the record at the
rate of being awake, by the POW there is as it reads.

Sleep at the keyboard goes twelve times faster, and that is the caller's to
count: `slept` takes seconds at the book's rate (`world/sleep.py`), which stand
in place of the time that has passed since the record and are not added to it.
So whoever begins a sleep calls `settle` first, or the hours awake are lost.

THE CEILING
-----------
It is read from POW each time and never stored. While POW is lower than what
the record holds the answer is cut and the record stands, so that what was
there is there again if POW comes back before the next writing. A body with no
POW has no points, and its record is left alone until it has.

Two faults are met. A record that cannot be read is full and is logged, and the
next writing mends it. A clock that reads earlier than the record, as it can
after a crash, gives nothing, and the next writing counts on from there.

Nothing here knows of spells, of sleep or of who is shown the points.
"""

from collections.abc import Mapping

from evennia.utils import logger

from world import gametime_utils

# Game seconds from empty to full, at the book's slow rate: 12 hours. And so the
# parts of a point, since each of those seconds gives as many parts as the body
# can have points.
PARTS = 12 * 3600

# Asleep on bedding, *fully resting*: 6 hours.
BEDDED = 2


def ceiling(char):
    """
    The most points `char` can have: its POW, in whole numbers.

    Args:
        char (Character): the character.

    Returns:
        int: 0 for one without POW.
    """
    power = char.stats.get("pow")
    return 0 if power is None else max(0, int(power.value))


def points(char):
    """
    The whole points `char` has now. Only reads.

    Args:
        char (Character): the character.

    Returns:
        int: 0 up to `ceiling`.
    """
    return _left(char) // PARTS


def seconds_to_full(char, bedded=False):
    """
    How long until `char` is full, if it spends nothing. Only reads.

    Args:
        char (Character): the character.
        bedded (bool): asleep on bedding; else awake or on the bare ground,
            which are the same.

    Returns:
        int: game seconds at the book's rate, rounded up; 0 when it is full.
    """
    most = ceiling(char)
    if not most:
        return 0
    missing = most * PARTS - _left(char)
    return -(-missing // _rate(most, bedded))


def take(char, points):
    """
    Spend `points`, if `char` has them.

    Args:
        char (Character): the character.
        points (int): whole points.

    Returns:
        bool: False when it has fewer, and then nothing is taken or written.

    Raises:
        ValueError: if `points` is less than 0, which would give points.
    """
    _refuse_negative(points)
    left = _left(char)
    if points * PARTS > left:
        return False
    if points:
        _write(char, left - points * PARTS)
    return True


def give_back(char, points):
    """
    Return `points` that were taken, to the ceiling at most.

    Args:
        char (Character): the character.
        points (int): whole points.

    Raises:
        ValueError: if `points` is less than 0.
    """
    _refuse_negative(points)
    _write(char, _left(char) + points * PARTS)


def settle(char):
    """
    Reckon the time awake to now, before time of another kind begins.

    Args:
        char (Character): the character.
    """
    _write(char, _left(char))


def slept(char, seconds, bedded):
    """
    Give `char` what it has slept since its record was last written.

    Args:
        char (Character): the character.
        seconds (int): game seconds at the book's rate, those of the keyboard
            multiplied already; less than 0 gives nothing.
        bedded (bool): on bedding or the bare ground.
    """
    record = _read(char)
    most = ceiling(char)
    left = most * PARTS if record is None else record["left"]
    _write(char, left + max(0, seconds) * _rate(most, bedded))


def _rate(most, bedded):
    """Parts of a point to a game second, for a body that can have `most` points."""
    return most * BEDDED if bedded else most


def _left(char):
    """Parts of a point that `char` has now, the time since its record as awake."""
    most = ceiling(char)
    record = _read(char)
    if record is None:
        return most * PARTS
    passed = max(0, gametime_utils.get_absolute_gametime() - record["at"])
    return min(most * PARTS, record["left"] + passed * _rate(most, False))


def _read(char):
    """The record as a plain dict, or None for none and for a faulty one."""
    stored = char.attributes.get("magic_points")
    if stored is None:
        return None
    if isinstance(stored, Mapping):
        record = dict(stored)
        if (isinstance(record.get("left"), int) and record["left"] >= 0
                and isinstance(record.get("at"), int)):
            return record
    logger.log_err(
        f"magic_points: {char.dbref} read as full, a faulty record: {stored!r}")
    return None


def _write(char, left):
    """
    Write that `char` has `left` parts now, or take its record off if that is
    all it can have. A body without POW keeps what it has.
    """
    most = ceiling(char)
    if not most:
        return
    if left >= most * PARTS:
        char.attributes.remove("magic_points")
        return
    char.attributes.add("magic_points", {
        "left": int(left),
        "at": gametime_utils.get_absolute_gametime(),
    })


def _refuse_negative(points):
    """Raise ValueError for less than 0 points: a fault in whoever calls."""
    if points < 0:
        raise ValueError(f"Magic Points less than 0: {points!r}")

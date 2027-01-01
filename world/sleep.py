"""
world/sleep.py
==============
The rates of sleep and rest (Sleep and Bedroll NI-T1, NID2; Rest Design NP6,
NP8, NP9), and what is bedding (NI-T2, NID3; NP10, NP12).

Three rows, each the game hours to a fatigue level and the gauge's ceiling:

    row      hours a level   ceiling
    BEDDED   2               100      asleep on bedding, complete rest
    GROUND   4               80       asleep on bare ground
    REST     4               80       awake and sitting, light activity

The hours and the ceiling at Winded are Rest Design's citations of Legend
core p. 89; that sleep without a bedroll is not complete rest is *Arms of
Legend* (`docs/reference/arms_of_legend.md:146`).

AT THE KEYBOARD
---------------
Sleep and `rest` go `SLEEP_SPEED` times faster than the book for a body whose
player is there, and at the book's rate for one that is away, so that whoever
plays on is not worse off than whoever logs out. Twelve is the factor healing
took (`world.healing.SPEED_FACTOR`, HL10) in a constant of its own, so that one
can be moved without the other. A guess until the alpha's data (BACKLOG
*Survival loop tuning*):

                          a point   a level   a night
    asleep on bedding     7.5 s     2.5 min   10 min
    on the ground, REST   15 s      5 min     10 min (a rest is no night)

Every figure follows from the constants; none is typed anywhere else.

BEDDING
-------
Two things are bedding, and nothing between (NID3): a room that is bedded
throughout, as the temple is with its pallets, and a thing that says it is,
carried by the sleeper. A roof, a tent and a lean-to are not.

    bedding_for(body)  -> the room, the thing, or None for the bare ground

The answer is the bedding itself and not a row, so that whoever wears a bedroll
wears the one that was slept on.

A room is bedded when it holds a true Attribute `room.db.is_bedded`, the form
of `world.haven.is_haven`, and the flag is read here and nowhere else. The seed
writes it on the Old Temple when it makes the room; staff set it with
`@set here/is_bedded = True` and take it off with `@set here/is_bedded =`.
`@set` stores whatever it is given, so `= no` is a string that is not empty and
is bedded.

A thing is asked by its method `is_bedding()`, and one without it is none, as
`world.thermal.radiant_warmth` asks what burns. Nothing in the game has it
before the bedroll (NI-T8).

Nothing here writes to a character. `world/fatigue.py` raises the gauge
(`recover`) and turns the awake clock back (`take_off_clock` after a nap,
`reset_clock` after a night).
"""

from collections import namedtuple

from django.conf import settings

from world.fatigue import HOUR, LEVEL_POINTS

# hours: game hours to one fatigue level. ceiling: the gauge's value where the
# row stops, the top of a level in `fatigue.LEVELS` (a test holds the two
# together).
Row = namedtuple("Row", "hours ceiling")

BEDDED = Row(hours=2, ceiling=100)   # to Fresh
GROUND = Row(hours=4, ceiling=80)    # to Winded
REST = Row(hours=4, ceiling=80)      # to Winded

# Game hours asleep that are a night and start the day again (Rest NP8).
NIGHT_HOURS = 8

# At the keyboard: the book's hours divided by this (NID2).
SLEEP_SPEED = 12

# The lines of a rest. They speak of what is left and not of a breath got back:
# at the ceiling `status` still says *winded*.
NOT_TIRED = "You are not tired."
REST_NO_MORE = (
    "Sitting down will do no more for you. What weariness is left, only sleep "
    "will take."
)
REST_DONE = (
    "The ache goes out of your legs. What weariness is left, only sleep will "
    "take."
)
REST_DONE_ROOM = "$You() gets up, moving more easily."


def is_bedded(room):
    """
    Whether `room` is bedded throughout (NID3): room for everyone, no wear.

    Args:
        room (Object or None): the room asked about.

    Returns:
        bool: False for no room at all, else the truth of `room.db.is_bedded`.
    """
    return room is not None and bool(room.db.is_bedded)


def bedding_for(body):
    """
    What `body` would sleep on where it is.

    The room comes first, so that a bedroll is not worn where there are
    pallets. Only what the body carries itself is asked, and not what lies
    beside it, which is somebody else's to lie on.

    Args:
        body (Object): a character, a statue too.

    Returns:
        Object or None: the room, the thing it carries, or None for the bare
            ground.
    """
    if is_bedded(body.location):
        return body.location
    return next((thing for thing in body.contents if _is_bedding(thing)), None)


def _is_bedding(thing):
    """What `thing` answers; one that has no answer is not bedding."""
    asked = getattr(thing, "is_bedding", None)
    return callable(asked) and bool(asked())


def points_for(row, hours):
    """
    The whole points of fatigue that `hours` give on `row`, its ceiling aside.

    Args:
        row (Row): `BEDDED`, `GROUND` or `REST`.
        hours (int or float): game hours.

    Returns:
        int: whole points; a part of one is not given. Six decimals keep a
            float's error from costing a point, as in
            `survival_ticker._whole_points`.
    """
    return int(round(hours * LEVEL_POINTS / row.hours, 6))


def is_night(hours):
    """True when `hours` asleep, in game time, start the day again."""
    return hours >= NIGHT_HOURS


def real_seconds(hours):
    """
    What `hours` of sleep or rest take at the keyboard.

    Args:
        hours (int or float): game hours, at the book's rate.

    Returns:
        float: real seconds, by `SLEEP_SPEED` and the game clock's own
            `settings.TIME_FACTOR`.
    """
    return hours * HOUR / (SLEEP_SPEED * settings.TIME_FACTOR)


def seconds_a_point(row):
    """Real seconds at the keyboard to one point of fatigue on `row`."""
    return real_seconds(row.hours / LEVEL_POINTS)

"""
world/sleep.py
==============
The rates of sleep and rest (Sleep and Bedroll NI-T1, NID2; Rest Design NP6,
NP8, NP9), what is bedding (NI-T2, NID3; NP10, NP12), and a body's sleep at the
keyboard (NI-T3, NID2).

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

A SLEEP
-------
This module is the one writer of `db.sleep`, and a body sleeps while it has it:

    at       the game's clock when the sleep was last reckoned
    seconds  seconds slept by then, at the book's rate
    bedded   whether there was bedding as the body lay down
    bedding  the bedding itself, the room or the thing, or None
    before   the gauge as the body lay down, for the activity log

`bedded` stands beside `bedding` because a thing that is deleted reads back as
None, which is the bare ground. The bedding is asked about once.

What is gained is worked out from the stamp and never from a count of calls
(`reckon`): the whole points of all that was slept, less the whole points of
what was reckoned before. The part of a point left over is so never lost and
needs no place of its own, and a late call, a reload and a hundred calls give
one sum. `world/fatigue.py` writes the gauge (`recover`) and the awake clock
(`take_off_clock` for a nap, `reset_clock` once a night has passed).

The timed-action slot holds the sleep as it holds a rest, for the busy line and
for the calls that reckon it. Whatever empties the slot ends the sleep:
`interrupt` runs `_interrupted`, so a teleport, a blow, `stop` and a death all
wake. Two things empty it and run nothing. A reload takes `ndb` and not the
Attribute, so `at_reload` arms the slot again, with the survival tick as the
net under it. And a body whose player has gone is not told and runs no hook, so
`Character.at_post_unpuppet` asks `leave` to end the sleep.

Until the night away (NI-T7) a sleep ends with its player's going. What a crash
leaves is put away at the next login (`clear_left_over`) and credits nothing:
the half minute since it was last reckoned at the most.
"""

import math
from collections import namedtuple
from collections.abc import Mapping

from django.conf import settings
from evennia.objects.models import ObjectDB
from evennia.utils import logger
from evennia.utils.utils import delay

from world import activity_log, client_state, fatigue, gametime_utils, timed_actions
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

# The timed-action slot's key and label: *You are already asleep.*
KEY = "sleep"
LABEL = "asleep"

# Real seconds between two reckonings (OQ-NI2): the wait is seen to move, four
# points at a time on bedding. The sum is the same whatever this is.
STEP = 30

# The lines of a sleep. Room lines name the sleeper through `$You()`, sent with
# it as `from_obj`.
LIE_DOWN = "You lie down and pull the quiet over you."
LIE_DOWN_GROUND = "You lie down on the bare ground and wait for sleep."
LIE_DOWN_ROOM = "$You() lies down to sleep."
GROUND_NO_MORE = (
    "The bare ground will do no more for you. What weariness is left wants "
    "bedding under it."
)
ALREADY = f"You are already {LABEL}."
WAKE = "You wake, and get to your feet."
STARTLED = "You start awake."
WAKE_ROOM = "$You() wakes and gets up."
AWAKE = "You are already awake."

# hours: game hours at the book's rate. bedded: on bedding or the bare ground.
Slept = namedtuple("Slept", "hours bedded")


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


# --- A sleep at the keyboard (NI-T3) ---------------------------------------------


def is_asleep(body):
    """Whether `body` sleeps. Only reads."""
    return body.attributes.has("sleep")


def slept(body):
    """
    How long `body` has slept in the sleep it is in, and on what.

    Only reads: what no call has reckoned yet is counted in.

    Args:
        body (Object): a character.

    Returns:
        Slept or None: None when it is awake or its record is faulty.
    """
    record = _read(body)
    if record is None:
        return None
    return Slept((record["seconds"] + _since(record)) / HOUR, record["bedded"])


def lie_down(body):
    """
    Begin a sleep where `body` is, or say why not.

    One who sleeps is told so and sleeps on: a word typed twice costs no
    sleep, where a second `rest` ends the rest. There is nothing to gain at the
    place's ceiling and under an hour awake. Then the slot answers for
    whatever else the body is busy with.

    Args:
        body (Object): a character.
    """
    if is_asleep(body):
        arm(body)
        body.msg(ALREADY)
        return
    if body.refuse_if_collapsed(f"You are already {fatigue.COLLAPSE_LABEL}."):
        return
    gauge = body.traits.get("fatigue")
    if gauge is None:
        return
    bedding = bedding_for(body)
    bedded = bedding is not None
    if gauge.current >= _row(bedded).ceiling and _clock(body) < HOUR:
        body.msg(NOT_TIRED if gauge.current >= BEDDED.ceiling else GROUND_NO_MORE)
        return
    if _occupy(body, _wait(body, bedded, 0)) is None:
        return
    body.db.sleep = {
        "at": gametime_utils.get_absolute_gametime(),
        "seconds": 0,
        "bedded": bedded,
        "bedding": bedding,
        "before": gauge.current,
    }
    body.msg(LIE_DOWN if bedded else LIE_DOWN_GROUND)
    if body.location:
        body.location.msg_contents(LIE_DOWN_ROOM, from_obj=body, exclude=body)


def get_up(body):
    """
    End one's own sleep: `wake`.

    Args:
        body (Object): a character; one awake is told so.
    """
    if not is_asleep(body):
        body.msg(AWAKE)
        return
    arm(body)
    timed_actions.interrupt(body, WAKE)


def arm(body):
    """
    Give a sleeping body its slot back, unless it has it.

    Anything else in the slot was begun while it stood empty, and is
    interrupted, as `Character.arm_collapse` does.

    Args:
        body (Object): a character that sleeps.
    """
    held = timed_actions.is_busy(body)
    if held is not None and held.key == KEY:
        return
    if held is not None:
        timed_actions.interrupt(body)
    record = _read(body)
    # A faulty record is for the next step to find, and to log.
    _occupy(body, 1 if record is None else
            _wait(body, record["bedded"], record["seconds"] + _since(record)))


def at_reload():
    """
    Arm every sleep that a reload cut off from its slot.

    Called by `server/conf/at_server_startstop.py`. The sessions take their
    bodies back just after it, well before the first step is due; a body with
    no player loses the slot at that step (`timed_actions.is_current`).
    """
    for body in ObjectDB.objects.get_by_attribute(key="sleep"):
        try:
            arm(body)
        except Exception:
            logger.log_trace(f"sleep.at_reload: {body.dbref} was not armed")


def leave(body):
    """
    End the sleep of a body whose player has gone, and tell nobody.

    `interrupt` empties the slot of such a body and runs no hook.

    Args:
        body (Object): a character.
    """
    if not is_asleep(body):
        return
    timed_actions.interrupt(body)
    _close(body)


def clear_left_over(body):
    """
    Put away, at a login, a sleep that only a crash can have left.

    A sleep that holds the slot is running, under another session.

    Args:
        body (Object): a character.
    """
    held = timed_actions.is_busy(body)
    if held is None or held.key != KEY:
        body.attributes.remove("sleep")


def reckon(body):
    """
    Give `body` what it has slept since it was last reckoned.

    The record is written first, so that a fault further on can cost a step and
    never give one twice. A clock that reads earlier than the stamp gives
    nothing, and the sleep is counted on from there.

    Args:
        body (Object): a character.

    Returns:
        bool: False when it has no record that can be read.
    """
    record = _read(body)
    if record is None:
        return False
    since = _since(record)
    before = record["seconds"] / HOUR
    after = (record["seconds"] + since) / HOUR
    body.db.sleep = {
        **record,
        "at": gametime_utils.get_absolute_gametime(),
        "seconds": record["seconds"] + since,
    }
    row = _row(record["bedded"])
    fatigue.recover(body, points_for(row, after) - points_for(row, before), row.ceiling)
    if is_night(after):
        fatigue.reset_clock(body)
    else:
        fatigue.take_off_clock(body, since / HOUR)
    client_state.push(body, "survival")
    return True


def _read(body):
    """The record as a plain dict, or None for none and for a faulty one."""
    stored = body.attributes.get("sleep")
    if not isinstance(stored, Mapping):
        return None
    record = dict(stored)
    whole = all(isinstance(record.get(key), int) for key in ("at", "seconds", "bedded"))
    return record if whole else None


def _since(record):
    """Seconds slept since the stamp, at the book's rate; never below 0."""
    passed = gametime_utils.get_absolute_gametime() - record["at"]
    return max(0, passed) * SLEEP_SPEED


def _row(bedded):
    """The row a sleeper gains by."""
    return BEDDED if bedded else GROUND


def _clock(body):
    """Seconds awake. Under one is a float's error and reads as none."""
    awake = body.db.awake_seconds or 0
    return awake if awake >= 1 else 0


def _wait(body, bedded, seconds):
    """
    Real seconds to the next reckoning: `STEP`, or what is left of the sleep.

    Args:
        body (Object): a character.
        bedded (bool): whether it lies on bedding.
        seconds (int): seconds slept so far, at the book's rate.

    Returns:
        int: whole seconds, 1 at the least.
    """
    row = _row(bedded)
    hours = seconds / HOUR
    gauge = body.traits.get("fatigue")
    wanted = 0 if gauge is None else max(0, row.ceiling - gauge.current)
    to_ceiling = 0
    if wanted:
        to_ceiling = (points_for(row, hours) + wanted) * row.hours / LEVEL_POINTS - hours
    to_morning = min(_clock(body) / HOUR, max(0, NIGHT_HOURS - hours))
    left = math.ceil(real_seconds(max(to_ceiling, to_morning)))
    return max(1, min(STEP, left))


def _is_over(body, bedded):
    """
    Whether the body wakes by itself: its gauge at the place's ceiling or above
    it, and its clock at nothing, which a night makes it.
    """
    gauge = body.traits.get("fatigue")
    return gauge is None or (gauge.current >= _row(bedded).ceiling and not _clock(body))


def _occupy(body, seconds):
    """Take the slot for a sleep; the marker, or None when it was refused."""
    return timed_actions.start(
        body, KEY, seconds, _sleep_tick,
        label=LABEL, interrupt_msg=STARTLED, on_interrupt=_interrupted,
    )


def _sleep_tick(body, marker):
    """
    One step of a sleep: reckon it, and wake the body when it is over.

    In `_rest_tick`'s form: `is_current` refuses a stale marker, and the step
    sets the next one itself. A record that cannot be read ends the sleep.

    Args:
        body (Object): the sleeper.
        marker (object): the token `timed_actions.start` minted.
    """
    if not timed_actions.is_current(body, marker):
        return
    if not reckon(body):
        timed_actions.interrupt(body, WAKE)
        return
    record = _read(body)
    if _is_over(body, record["bedded"]):
        timed_actions.interrupt(body, WAKE)
        return
    delay(_wait(body, record["bedded"], record["seconds"]), _sleep_tick, body, marker)


def _interrupted(body):
    """`on_interrupt`: the sleep ends with its slot, and the room sees it."""
    _close(body)
    if body.location:
        body.location.msg_contents(WAKE_ROOM, from_obj=body, exclude=body)


def _close(body):
    """
    Reckon the sleep to now, take the record off and log one line (OQ-NI1).

    The record goes whatever happens: no fault may leave a body asleep.
    """
    try:
        if not reckon(body):
            logger.log_err(
                f"sleep: {body.dbref} woken, a faulty record: "
                f"{body.attributes.get('sleep')!r}"
            )
            return
        record = _read(body)
    finally:
        body.attributes.remove("sleep")
    gauge = body.traits.get("fatigue")
    activity_log.record(
        "sleep", body,
        hours=round(record["seconds"] / HOUR, 2),
        bedded=record["bedded"],
        away=False,
        before=record.get("before"),
        after=None if gauge is None else gauge.current,
    )

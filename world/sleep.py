"""
world/sleep.py
==============
The rates of sleep and rest (Sleep and Bedroll NI-T1, NID2; Rest Design NP6,
NP8, NP9), what is bedding and how it wears (NI-T2, NI-T8, NID3, NID5; NP10,
NP12), a body's sleep at the keyboard (NI-T3, NID2), the collapse, which is one
(NI-T4, NID2), what others do to a sleeper (NI-T5, NID4), the night of a body
whose player is away (NI-T7, NID1), and the Magic Points that sleep gives back
(Hearth Magic MH-T2).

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
`world.thermal.radiant_warmth` asks what burns. The bedroll has it
(`typeclasses/bedroll.py`, NI-T8), in the hands or in a container that is
carried. Of several the most worn comes first, so that one is used up before
the next is begun.

A thing that wears has a method `slept_on(seconds)` too, which each sleep calls
once as it ends (`_wear`), however it ends: with the seconds slept, a night's at
the most, and of the thing the sleep began on, whoever has it by then. So a week
away wears a roll as a night does. Two sleeps are two: who logs out asleep wears
it by each. The thing writes its own wear. One that comes to nothing in a sleep
is bedding until that sleep ends, and a night that goes on after a log-out goes
on on it (`leave`, `stamp`), since a dropped line is to cost nothing. Its owner
is told, after the lines of the waking or of the login. One who lies down with
it later reads why the ground is bare (`_of_the_ground`, NI-T9).

A SLEEP
-------
This module is the one writer of `db.sleep`, and a body sleeps while it has it:

    away       whether its player has gone (THE NIGHT AWAY)
    at         the game's clock when the sleep was last reckoned
    seconds    seconds slept by then, at the book's rate
    bedded     whether there was bedding as the body lay down
    bedding    the bedding itself, the room or the thing, or None
    before     the gauge as the body lay down, for the activity log
    collapsed  whether the body fell and did not lie down, for the log too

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
`interrupt` runs `_interrupted`, so a teleport wakes. A blow, a wound
and a death have their own ways (THE OTHERS). Two things empty it and run
nothing. A reload takes `ndb` and not the Attribute, so `at_reload` arms the
slot again, with the survival tick as the net under it. And a body whose player
has gone is not told and runs no hook, so `Character.at_post_unpuppet` asks
`leave` to end the sleep.

THE NIGHT AWAY
--------------
Who logs out has slept when they come back (NID1). The sleep at the keyboard
ends with its player's going, whatever it was, and another begins as the body
turns to stone (`stamp`), with the bedding that is there then. Its record is
marked `away` and holds no slot, and nothing touches it before the login, which
reckons it once and takes it off (`come_back`), at the book's rate and not at
twelve times it. A body a wound holds is no statue and gets no stamp until the
hold ends; one that dies with no player gets it where it comes back.

Eight hours away are a night and start the day again; less takes its length
off. A night away with no bedding wakes the body Winded at best, one that lay
down Fresh too. Anything shorter can only help, so a dropped line costs
nothing. At the keyboard sleep lowers nobody.

How one woke is told by the gauge and the bedding (`_has_all`, NI-T9): at the
ceiling of what it lay on a body is rested or stiff from the ground, and under
it there is sleep left. `wake`, `stop` and a sleep that ends by itself say so,
and so does the login of a night.

A stamp is not a sleep at the keyboard, and `is_asleep` says so: nothing that
asks whether a body sleeps has to know of it, and one left over by a fault
refuses its owner nothing. `slept` reads both.

What the login tells and what the activity log is given follow one rule
(`_close`): a night, or a gauge that moved. Ten seconds away are neither.

A crash runs no log-out. Evennia runs it a minute after the next start
(`server_maintenance`), for every body it had marked as played, so one that was
awake is stamped as well. Only a login within that minute meets a record with
no mark, and reads it as away.

A COLLAPSE
----------
A body that falls sleeps where it lies (`fall`), with `db.collapsed` on. This
module is the one writer of that flag as well; many read it. While it is on
nothing the player types ends the sleep: `wake`, `stop` and the walk ask
`Character.refuse_if_collapsed`, and the slot is labelled as the fall is.

The flag goes as soon as the gauge has left 0 (`reckon`), 15 real seconds on
the ground and 8 on bedding, and the sleep runs on as any other. The wait for
that point is cut as the wait for a sleep's end is (`_wait`).

Whatever ends the sleep of a body with a player takes the flag too, and in
silence: a teleport, a wound that knocks it out, a death. So no body lies with
the flag on and no sleep, and a body put on its feet at 0 is rolled for again
by the next survival tick.

A body whose player goes keeps the flag and loses the sleep (`leave`), or a
log-out would be a way up. The night away takes it if the gauge has left 0 by
the login, three minutes on the ground. One with the flag and no sleep -- still
at 0 then, or fallen before NI-T4 -- is laid down anew by `arm`: at the login,
by the next refused command or by the survival tick.

MAGIC POINTS
------------
Sleep gives them back, and lack of them is a reason to sleep (Hearth Magic
MHD2; Magic Design MG4, MG5). This module knows that a body has points, and
nothing of spells. `world/magic_points.py` has the rates and is the one writer:

    _write     settles the hours awake, as any sleep begins
    reckon     hands over the seconds slept, at the book's rate, and whether
               there was bedding; so every way out of a sleep gives them
    _to_full   how long is left. `lie_down`, `_wait` and `_is_over` ask it
               beside the gauge and the clock, and a body that has them all
               sleeps as if there were none

A collapse does not wait for them, and a `rest` gives them as being awake does.
No line and no log speaks of them: how one woke is told by the gauge, as it is
when only the clock is left (OQ-MH1).

A fault in them is logged and reads as a body that has them all (`_of_points`),
so that it ends no chain of steps and keeps nobody asleep.

WHAT A SLEEPER MAY
------------------
Look and speak (NID4). What takes hands or feet is refused, by the same call and
in the same commands as for the collapsed and the senseless:
`Character.refuse_if_collapsed`, which `wake`, `stop` and `sleep` ask with
`sleeper_may`, since they answer a sleeper themselves. The walk is refused too,
so a sleeper does not get up by typing a direction.

THE OTHERS
----------
Who sleeps is helpless and is seen to sleep (`lies_asleep`): `is_helpless`, the
short description's *sleeping* and the text of a look all ask it. A body with
no player is a statue or held by a wound, and shows neither.

Three things end a sleep from outside, and a collapse by none of the first two:

    rouse    ends it and says nothing, for whoever has a line of its own: a
             blow, whose line comes first (`fight.exchange`, `fight._say`),
             and `wake <name>`
    startle  `rouse` and the two lines, for a creature's warning
    lose     ends a collapse too, and says nothing: a body struck senseless
             or killed in its sleep never wakes and gets up

What others read of the body changes as the record is written and as it goes,
so there, and nowhere else, its short description is composed anew and the
room's panels are sent it, as when a body gets wet (`_seen_anew`). Whoever
tells the room that a body lies down or falls does so first, while it is awake.
"""

import math
from collections import namedtuple
from collections.abc import Mapping

from django.conf import settings
from evennia.objects.models import ObjectDB
from evennia.utils import logger
from evennia.utils.utils import delay

from world import (
    activity_log, client_state, encumbrance, fatigue, gametime_utils, magic_points,
    timed_actions, wounds)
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
# For what takes hands or feet (`Character.refuse_if_collapsed`, NI-T6).
ASLEEP = "You are asleep. |wwake|n gets you up."
# A collapsed body that types `sleep` or `rest`.
FELL = f"You are already {fatigue.COLLAPSE_LABEL}."
WAKE = "You wake, and get to your feet."
# And how it was, by what the sleep has given (`_waking_line`, NI-T9).
WAKE_RESTED = f"{WAKE} You are rested."
WAKE_STIFF = f"{WAKE} The ground has left you stiff."
WAKE_EARLY = f"{WAKE} You have not slept your fill."
STARTLED = "You start awake."
WAKE_ROOM = "$You() wakes and gets up."
AWAKE = "You are already awake."
# At the login, of the time away (NI-T7).
NIGHT = "You have slept the night through, and slept well."
NIGHT_MORE = "You have slept the night through, and could sleep longer still."
NIGHT_GROUND = (
    "You have slept on the bare ground, and you are stiff with it. Bedding "
    "would have given you more."
)
NAP = "You have slept a little, and some of the weariness is gone."
# After any of them, and after a waking (NI-T8).
WORN_THROUGH = (
    "Your bedroll has worn through under you, and gives no rest until it is "
    "mended."
)
# After a line of the bare ground, to one that carries such a roll (NI-T9).
ROLL_IS_WORN = "Your bedroll is worn through, and gives no rest until it is mended."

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
    pallets. Only what the body carries itself is asked, in a container too, and
    not what lies beside it, which is somebody else's to lie on. The most worn
    comes first; a thing that does not wear is as a whole one.

    Args:
        body (Object): a character, a statue too.

    Returns:
        Object or None: the room, the thing it carries, or None for the bare
            ground.
    """
    if is_bedded(body.location):
        return body.location
    return min(filter(_is_bedding, encumbrance.carried_things(body)),
               key=lambda thing: getattr(thing, "condition", 100), default=None)


def _is_bedding(thing):
    """What `thing` answers; one that has no answer is not bedding."""
    asked = getattr(thing, "is_bedding", None)
    return callable(asked) and bool(asked())


def _of_the_ground(body, line):
    """
    `line`, which tells `body` of the bare ground, and why it is bare if the
    body carries a bed that is worn through. For one that `bedding_for` has
    found no bedding for.
    """
    worn = any(callable(getattr(thing, "is_bedding", None))
               for thing in encumbrance.carried_things(body))
    return f"{line} {ROLL_IS_WORN}" if worn else line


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
    """
    Whether `body` sleeps at the keyboard, one that has collapsed too.

    Only reads. The stamp of a night away is no such sleep.

    Args:
        body (Object): a character.

    Returns:
        bool
    """
    return body.attributes.has("sleep") and not _is_away(body)


def lies_asleep(body):
    """
    Whether others find `body` asleep: it sleeps, and its player is there.

    Only reads. The one sleep with no player is what a crash leaves.

    Args:
        body (Object): a character.

    Returns:
        bool
    """
    return is_asleep(body) and bool(body.has_account)


def slept(body):
    """
    How long `body` has slept in the sleep it is in, and on what.

    Only reads: what no call has reckoned yet is counted in. Of a body whose
    player is away too, in the book's hours.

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

    One that has collapsed is told that it lies there, which comes first since
    it sleeps too. One who sleeps is told so and sleeps on: a word typed twice
    costs no sleep, where a second `rest` ends the rest. There is nothing to
    gain at the place's ceiling, under an hour awake and with every Magic Point
    left. Then the slot answers for whatever else the body is busy with.

    Args:
        body (Object): a character.
    """
    if body.refuse_if_collapsed(FELL, sleeper_may=True):
        return
    if is_asleep(body):
        arm(body)
        body.msg(ALREADY)
        return
    gauge = body.traits.get("fatigue")
    if gauge is None:
        return
    bedding = bedding_for(body)
    bedded = bedding is not None
    mended = gauge.current >= _row(bedded).ceiling and not _to_full(body, bedded)
    if mended and _clock(body) < HOUR:
        body.msg(NOT_TIRED if gauge.current >= BEDDED.ceiling
                 else _of_the_ground(body, GROUND_NO_MORE))
        return
    if _occupy(body, _wait(body, bedded, 0)) is None:
        return
    body.msg(LIE_DOWN if bedded else _of_the_ground(body, LIE_DOWN_GROUND))
    if body.location:
        body.location.msg_contents(LIE_DOWN_ROOM, from_obj=body, exclude=body)
    # Last: the room reads the name of one who is awake yet.
    _begin(body, bedding, collapsed=False)


def fall(body):
    """
    Begin the sleep of a body that has collapsed, where it is (NI-T4).

    `Character.collapse` is the door: it empties the slot first and tells of
    the fall. Nothing is asked about what there is to gain.

    Args:
        body (Object): a character that no wound keeps out.
    """
    body.db.collapsed = True
    arm(body)


def release(body):
    """
    Take the collapse off a body that a death has restored.

    For one whose sleep ended with no hook run, since its player had gone.

    Args:
        body (Object): a character.
    """
    body.attributes.remove("collapsed")


def get_up(body):
    """
    End one's own sleep: `wake`, and `stop`. Refused while the body has
    collapsed.

    Args:
        body (Object): a character; one awake is told so.
    """
    if body.refuse_if_collapsed(fatigue.CANNOT_WAKE, sleeper_may=True):
        return
    if not is_asleep(body):
        body.msg(AWAKE)
        return
    arm(body)
    _wake(body)


def rouse(body):
    """
    End the sleep of a body that something wakes, and say nothing.

    Args:
        body (Object): whoever was struck or shaken; one that is awake, or is
            no character, is left alone, and so is one that has collapsed.

    Returns:
        bool: True when it slept and has woken.
    """
    if not is_asleep(body) or _is_down(body):
        return False
    _end(body)
    return True


def startle(body):
    """
    Wake a sleeper that danger has reached, and tell it and the room.

    Args:
        body (Object): as `rouse`'s.

    Returns:
        bool: as `rouse`'s.
    """
    if not rouse(body):
        return False
    tell_startled(body)
    return True


def tell_startled(body):
    """The two lines of a sleeper that started awake, for whoever roused it."""
    body.msg(STARTLED)
    if body.location:
        body.location.msg_contents(WAKE_ROOM, from_obj=body, exclude=body)


def lose(body):
    """
    End the sleep of a body that a wound lays out or kills, a collapse too,
    and say nothing: it never wakes. What was slept is given and logged, and
    wears the bedding.

    Args:
        body (Object): a character; one that is awake is left alone.
    """
    if not is_asleep(body):
        return
    body.attributes.remove("collapsed")
    _end(body, told=False)


def _wake(body):
    """
    End the sleep of a body that wakes of itself or by its own word, and tell it
    and the room. The sleep is closed first, so that the line is of all of it.
    """
    record = _end(body)
    body.msg(_waking_line(body, record))
    if body.location:
        body.location.msg_contents(WAKE_ROOM, from_obj=body, exclude=body)


def _end(body, told=True):
    """
    Close the sleep and empty its slot, with no hook run; `told` and what it
    returns are `_close`'s.
    """
    held = timed_actions.is_busy(body)
    if held is not None and held.key == KEY:
        timed_actions.claim(body, held.marker)
    return _close(body, told)


def arm(body):
    """
    Give a sleeping body its slot back, unless it has it, and one that has
    collapsed its sleep too, if it lies without one.

    Anything else in the slot was begun while it stood empty, and is
    interrupted. While a wound keeps the body out nothing is done and nothing
    said: the slot would be refused it aloud.

    Args:
        body (Object): a character; one that neither sleeps nor has collapsed
            is left alone.
    """
    if not (is_asleep(body) or _is_down(body)) or wounds.unconscious(body):
        return
    held = timed_actions.is_busy(body)
    if held is not None and held.key == KEY:
        return
    if held is not None:
        timed_actions.interrupt(body)
    if not is_asleep(body):
        _begin(body, bedding_for(body), collapsed=True)
    record = _read(body)
    # A faulty record is for the next step to find, and to log.
    _occupy(body, 1 if record is None else
            _wait(body, record["bedded"], record["seconds"] + _since(record)))


def at_reload():
    """
    Arm every sleep that a reload cut off from its slot.

    Called by `server/conf/at_server_startstop.py`. The sessions take their
    bodies back just after it, well before the first step is due; a body with
    no player loses the slot at that step (`timed_actions.is_current`). One
    that is away sleeps on by its stamp: `arm` would write a new sleep over
    that of a body that has collapsed.
    """
    for body in ObjectDB.objects.get_by_attribute(key="sleep"):
        try:
            if is_asleep(body):
                arm(body)
        except Exception:
            logger.log_trace(f"sleep.at_reload: {body.dbref} was not armed")


def leave(body):
    """
    End the sleep of a body whose player has gone, and tell nobody.

    `interrupt` empties the slot of such a body and runs no hook. One that has
    collapsed is still down if its gauge has not left 0.

    Args:
        body (Object): a character.

    Returns:
        Object or None: the bedding it lay on, for `stamp`.
    """
    if not is_asleep(body):
        return None
    timed_actions.interrupt(body)
    record = _close(body)
    return None if record is None else record.get("bedding")


def stamp(body, bedding=None):
    """
    Begin the night of a body whose player has gone, where it is (NID1).

    Args:
        body (Object): a character that is a statue from now on; one that is
            not made yet has no gauge, and gets none.
        bedding (Object, optional): what it slept on as its player went
            (`leave`), which is its bed still if that sleep wore it through.
            Without it the body lies on what there is now.
    """
    if body.traits.get("fatigue") is not None:
        _write(body, bedding_for(body) if bedding is None else bedding,
               collapsed=_is_down(body), away=True)


def come_back(body):
    """
    Give `body`, at its player's login, what it has slept while they were away,
    and end that sleep.

    A record with no mark is what a crash has left, and is read as away from
    its last reckoning. One that holds the slot is running, under another
    session. Tells nobody: at the login there is more to say first.

    Args:
        body (Object): a character.

    Returns:
        str or None: the line for the player; None when there is none to say.
    """
    held = timed_actions.is_busy(body)
    if not body.attributes.has("sleep") or (held is not None and held.key == KEY):
        return None
    record = _read(body)
    if record is not None:
        body.db.sleep = {**record, "away": True}
    record = _close(body)
    if record is None:
        return None
    if not is_night(record["seconds"] / HOUR):
        return NAP
    if not record["bedded"]:
        return _of_the_ground(body, NIGHT_GROUND)
    return NIGHT if _has_all(body, True) else NIGHT_MORE


def reckon(body):
    """
    Give `body` what it has slept since it was last reckoned.

    The record is written first, so that a fault further on can cost a step and
    never give one twice. A collapse is over once the gauge has left 0; whoever
    asked tells the body. A clock that reads earlier than the stamp gives
    nothing, and the sleep is counted on from there.

    A night away on the bare ground lowers the gauge to the ground's ceiling.
    It is the hours away that are a night here, and none slept before them at
    the keyboard, where sleep lowers nobody.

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
    _of_points(magic_points.slept, body, since, bool(record["bedded"]))
    row = _row(record["bedded"])
    fatigue.recover(body, points_for(row, after) - points_for(row, before), row.ceiling)
    if _is_away(body) and not record["bedded"] and is_night(since / HOUR):
        fatigue.lower_to(body, row.ceiling)
    if _has_left_zero(body):
        body.attributes.remove("collapsed")
    if is_night(after):
        fatigue.reset_clock(body)
    else:
        fatigue.take_off_clock(body, since / HOUR)
    client_state.push(body, "survival")
    return True


def _begin(body, bedding, collapsed):
    """Begin a sleep at the keyboard, on `bedding` or None, and let it be seen."""
    _write(body, bedding, collapsed, away=False)
    _seen_anew(body)


def _write(body, bedding, collapsed, away):
    """
    Write the record of a sleep that begins now. The Magic Points of the hours
    awake are settled first, since what is slept is counted in their place.
    """
    _of_points(magic_points.settle, body)
    gauge = body.traits.get("fatigue")
    body.db.sleep = {
        "away": away,
        "at": gametime_utils.get_absolute_gametime(),
        "seconds": 0,
        "bedded": bedding is not None,
        "bedding": bedding,
        "before": None if gauge is None else gauge.current,
        "collapsed": collapsed,
    }


def _seen_anew(body):
    """
    Others read *sleeping* of `body`, or no longer: its short description is
    composed anew, past the memo, and the room's panels are sent it.
    """
    body.sdesc.forget()
    client_state.push_room_soon(body.location)


def _is_away(body):
    """Whether the record is the stamp of a night away. One that is faulty is not."""
    stored = body.attributes.get("sleep")
    return isinstance(stored, Mapping) and bool(stored.get("away"))


def _is_down(body):
    """Whether `body` has collapsed and its gauge has not been seen to leave 0."""
    return bool(body.attributes.get("collapsed"))


def _has_left_zero(body):
    """Whether a body may get up: out of Debilitated, or with no gauge."""
    gauge = body.traits.get("fatigue")
    return gauge is None or gauge.current > gauge.min


def _read(body):
    """The record as a plain dict, or None for none and for a faulty one."""
    stored = body.attributes.get("sleep")
    if not isinstance(stored, Mapping):
        return None
    record = dict(stored)
    whole = all(isinstance(record.get(key), int) for key in ("at", "seconds", "bedded"))
    return record if whole else None


def _since(record):
    """
    Seconds slept since the stamp, at the book's rate; never below 0. Each of
    the game's clock is `SLEEP_SPEED` of them at the keyboard and one away.
    """
    passed = gametime_utils.get_absolute_gametime() - record["at"]
    return max(0, passed) * (1 if record.get("away") else SLEEP_SPEED)


def _row(bedded):
    """The row a sleeper gains by."""
    return BEDDED if bedded else GROUND


def _clock(body):
    """Seconds awake. Under one is a float's error and reads as none."""
    awake = body.db.awake_seconds or 0
    return awake if awake >= 1 else 0


def _of_points(ask, body, *args):
    """
    What a function of `world.magic_points` answers of `body`; 0, and the fault
    logged, if it raises.
    """
    try:
        return ask(body, *args)
    except Exception:
        logger.log_trace(f"sleep: the Magic Points of {body.dbref} are passed over")
        return 0


def _to_full(body, bedded):
    """Seconds of sleep, at the book's rate, until no Magic Point is missing."""
    return _of_points(magic_points.seconds_to_full, body, bedded)


def _wait(body, bedded, seconds):
    """
    Real seconds to the next reckoning: `STEP`, or what is left of the sleep, or
    of the collapse: the wait for the first point above 0.

    The Magic Points of what no call has reckoned yet are not counted in, so
    after a reload a sleep for them can end a `STEP` late.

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
    down = _is_down(body)
    ceiling = 1 if down else row.ceiling
    wanted = 0 if gauge is None else max(0, ceiling - gauge.current)
    to_ceiling = 0
    if wanted:
        to_ceiling = (points_for(row, hours) + wanted) * row.hours / LEVEL_POINTS - hours
    to_morning = 0 if down else min(_clock(body) / HOUR, max(0, NIGHT_HOURS - hours))
    to_full = 0 if down else _to_full(body, bedded) / HOUR
    # Rounded first: a float's error would else cost a whole second.
    left = math.ceil(round(real_seconds(max(to_ceiling, to_morning, to_full)), 6))
    return max(1, min(STEP, left))


def _has_all(body, bedded):
    """Whether the gauge is at the place's ceiling or above it, or is none."""
    gauge = body.traits.get("fatigue")
    return gauge is None or gauge.current >= _row(bedded).ceiling


def _is_over(body, bedded):
    """
    Whether the body wakes by itself: what the place can give it has, its clock
    is at nothing, which a night makes it, and no Magic Point is missing.
    """
    return body.traits.get("fatigue") is None or (
        not _to_full(body, bedded)
        and _has_all(body, bedded) and not _clock(body))


def _waking_line(body, record):
    """
    How `body` woke from the sleep that `record` is of: rested, stiff from the
    ground, or with sleep left in it. Without a record that could be read, or
    without a gauge, it is told that it woke and no more.
    """
    if record is None or body.traits.get("fatigue") is None:
        return WAKE
    if not _has_all(body, record["bedded"]):
        return WAKE_EARLY
    return WAKE_RESTED if record["bedded"] else WAKE_STIFF


def _occupy(body, seconds):
    """
    Take the slot for a sleep; the marker, or None when it was refused.

    That of a body that has collapsed answers with the fall's label, and says
    nothing when it is cut short: what cuts it has its own line.
    """
    down = _is_down(body)
    return timed_actions.start(
        body, KEY, seconds, _sleep_tick,
        label=fatigue.COLLAPSE_LABEL if down else LABEL,
        interrupt_msg=None if down else STARTLED, on_interrupt=_interrupted,
    )


def _sleep_tick(body, marker):
    """
    One step of a sleep: reckon it, and wake the body when it is over.

    In `_rest_tick`'s form: `is_current` refuses a stale marker, and the step
    sets the next one itself. A record that cannot be read ends the sleep.
    The step that ends a collapse takes the slot anew, for the sleep's own label
    and line, and tells the body that it may get up.

    Args:
        body (Object): the sleeper.
        marker (object): the token `timed_actions.start` minted.
    """
    if not timed_actions.is_current(body, marker):
        return
    was_down = _is_down(body)
    if not reckon(body):
        timed_actions.interrupt(body, WAKE)
        return
    record = _read(body)
    if _is_over(body, record["bedded"]):
        _wake(body)
        return
    wait = _wait(body, record["bedded"], record["seconds"])
    if was_down and not _is_down(body):
        timed_actions.claim(body, marker)
        _occupy(body, wait)
        body.msg(fatigue.LET_GO)
        return
    delay(wait, _sleep_tick, body, marker)


def _interrupted(body):
    """
    `on_interrupt`: the sleep ends with its slot, and the room sees it.

    A collapse ends with it, and is not told as a waking: what took the body
    from it tells its own. A wound that knocks a sleeper out and a death do not
    come here (`lose`).
    """
    was_down = _is_down(body)
    body.attributes.remove("collapsed")
    _close(body)
    if body.location and not was_down:
        body.location.msg_contents(WAKE_ROOM, from_obj=body, exclude=body)


def _wear(body, record, told):
    """
    Wear the bedding by the sleep that has ended (NID5), if it wears, and if it
    is there still. A fault in it is logged and keeps nobody asleep.

    Args:
        body (Object): who slept.
        record (dict): the record as it ended.
        told (bool): whether to tell the body of a thing that is worn through.
    """
    bedding = record.get("bedding")
    slept_on = getattr(bedding, "slept_on", None)
    if not callable(slept_on):
        return
    try:
        slept_on(min(record["seconds"], NIGHT_HOURS * HOUR))
    except Exception:
        logger.log_trace(f"sleep: {bedding.dbref} was not worn by {body.dbref}")
        return
    if told and not _is_bedding(bedding):
        # At the reactor's next turn: whoever ends a sleep has its own lines.
        delay(0, _tell_worn_through, body, bedding)


def _tell_worn_through(body, bedding):
    """Tell `body` of it, if it has the thing still, and the thing is not mended."""
    if (body.pk and bedding.pk and not _is_bedding(bedding)
            and bedding in encumbrance.carried_things(body)):
        body.msg(WORN_THROUGH)


def _close(body, told=True):
    """
    Reckon the sleep to now, take the record off, wear the bedding and log one
    line (OQ-NI1).

    The record goes whatever happens: no fault may leave a body asleep. Time
    away is a line only when it was a night or moved the gauge, or the log would
    have one for every login; it wears the bedding all the same.

    Args:
        body (Object): a character.
        told (bool): False for one that hears nothing, struck senseless or dead.

    Returns:
        dict or None: the record as it ended; None for one that was faulty, or
            for time away that is not worth a line.
    """
    gauge = body.traits.get("fatigue")
    left_at = None if gauge is None else gauge.current
    try:
        if not reckon(body):
            logger.log_err(
                f"sleep: {body.dbref} woken, a faulty record: "
                f"{body.attributes.get('sleep')!r}"
            )
            return None
        record = _read(body)
    finally:
        body.attributes.remove("sleep")
        _seen_anew(body)
    _wear(body, record, told)
    hours = record["seconds"] / HOUR
    now_at = None if gauge is None else gauge.current
    away = bool(record.get("away"))
    if away and now_at == left_at and not is_night(hours):
        return None
    activity_log.record(
        "sleep", body,
        hours=round(hours, 2),
        bedded=record["bedded"],
        collapsed=bool(record.get("collapsed")),
        away=away,
        before=record.get("before"),
        after=now_at,
    )
    return record

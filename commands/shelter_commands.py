"""
The shelter's commands (Shelter Decomposition RO-T2, RO-T3; ROD3, ROD4, ROD8):
`build lean-to`, which also renews one that has begun to sag, at the same price
and in the same time. What a shelter is, its places, its price and its life are
`typeclasses/shelter.py`.

A lean-to takes a real minute in the timed slot (`world/timed_actions.py`), so
two can be at it in one room at once. Nothing is claimed when the work begins:
whoever is done first has it, and the other keeps every stick. What hinders is
therefore asked twice, by the one function `_hindrance`, and what the lean-to
costs is spent at the end alone. Whether it is a new one or a renewal is settled
at the end too: the old one can fall while it is being mended.
"""

from evennia import create_object
from evennia.utils import logger
from evennia.utils.utils import int2str

from commands.command import Command
from commands.fire_commands import _carried
from typeclasses import shelter
from world import activity_log, fatigue, timed_actions

STANDS_HERE = "A lean-to already stands here, and it needs no new sticks yet."
DONE_FIRST = ("Someone else was done here first. "
              "Your sticks and fibres are untouched.")


def _count(number, thing):
    """*one stick*, *two sticks*."""
    return f"{int2str(number)} {thing}{'' if number == 1 else 's'}"


def _materials(caller):
    """The sticks and the fibres to build with, as many as there are, loose in the hands."""
    return (_carried(caller, "stick")[:shelter.LEAN_TO_STICKS],
            _carried(caller, "fiber")[:shelter.LEAN_TO_FIBRES])


def _hindrance(caller, stands_here):
    """
    Why `caller` cannot have a lean-to where they stand now, or None.

    Args:
        caller (Object): the builder.
        stands_here (str): the line when a sound lean-to is there already,
            which is one thing before the work and another after it. One that
            sags is no hindrance: it is renewed.

    Returns:
        str or None: the line for the builder.
    """
    room = caller.location
    if room is None:
        return "There is nowhere here to build a lean-to."
    if room.db.is_indoor:
        return "You are under a roof already."
    lean_to = shelter.lean_to_in(room)
    if lean_to and not lean_to.wants_mending:
        return stands_here
    sticks, fibres = _materials(caller)
    short = [_count(missing, thing) for missing, thing in (
        (shelter.LEAN_TO_STICKS - len(sticks), "stick"),
        (shelter.LEAN_TO_FIBRES - len(fibres), "fibre")) if missing]
    if short:
        return (f"You need {_count(shelter.LEAN_TO_STICKS, 'stick')} and "
                f"{_count(shelter.LEAN_TO_FIBRES, 'plant fibre')} to build a lean-to. "
                f"You are {' and '.join(short)} short.")
    return None


class CmdBuildLeanTo(Command):
    """
    Build a lean-to where you stand.

    Usage:
      build lean-to

    It takes six sticks and four plant fibres, no tool, and a minute of your
    time. Nothing is used up until it stands. Moving away stops the work, and
    so does a blow.

    A lean-to keeps rain and snow off two. Stand in the room, and you have a
    place if one is free: whoever comes first has it, and the one who built it
    is first. It does not warm you. It is built under open sky, and a room
    holds one.

    The weather wears it, and in the end takes it. Once it has begun to sag,
    whoever builds here puts new sticks and fibre in it, as many as for a new
    one, and it is sound again.
    """

    key = "build lean-to"
    aliases = ["build lean to", "build leanto"]
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        if self.args.strip():
            caller.msg("Type |wbuild lean-to|n on its own.")
            return
        room = caller.location
        if room is not None:
            shelter.end_fallen(room)
        line = _hindrance(caller, STANDS_HERE)
        if line:
            caller.msg(line)
            return
        mending = shelter.lean_to_in(room) is not None
        if timed_actions.start(
            caller,
            "build",
            shelter.LEAN_TO_SECONDS,
            _finish_lean_to,
            label="mending the lean-to" if mending else "building a lean-to",
            interrupt_msg=f"You leave the lean-to {'as it was' if mending else 'unbuilt'}; "
                          "your sticks and fibres are untouched.",
        ) is None:
            return
        work = "put new sticks in the lean-to" if mending else "build a lean-to"
        room.msg_contents(f"$You() $conj(begin) to {work}.", from_obj=caller)


def _finish_lean_to(caller, marker):
    """
    The end of the minute. Everything is asked again, and the rest is one step
    on the reactor: the lean-to first, new or renewed, and the materials after,
    so neither a fault nor another builder costs anything.

    The builder asks for a place at once, before anyone else can. By `over`
    and not by `take_place`: one who has a place in another shelter keeps that.
    One who renews a full lean-to gets none: those under it stay (ROD1).

    Args:
        caller (Object): the builder; `timed_actions.start` injects it.
        marker (object): the token `start` minted.
    """
    if not timed_actions.claim(caller, marker):
        return
    if caller.location is not None:
        shelter.end_fallen(caller.location)
    line = _hindrance(caller, DONE_FIRST)
    if line:
        caller.msg(line)
        return
    room = caller.location
    sticks, fibres = _materials(caller)
    lean_to = shelter.lean_to_in(room)
    mended = lean_to is not None
    try:
        if mended:
            lean_to.renew()
        else:
            lean_to = create_object(
                shelter.LeanTo, key="lean-to", aliases=["lean to", "leanto"], location=room)
    except Exception:
        logger.log_trace("build lean-to: no lean-to was made")
        caller.msg("The sticks will not hold together. They and your fibres are untouched.")
        return
    consumed = [thing.key for thing in sticks + fibres]
    for thing in sticks + fibres:
        thing.delete()
    shelter.over(caller)
    activity_log.record(
        "craft",
        caller,
        recipe="lean-to",
        consumed=consumed,
        product=[lean_to.key],
        quality=None,
        tier=None,
        duration=shelter.LEAN_TO_SECONDS,
    )
    done = ("the last new stick in place, and the lean-to is sound again" if mended
            else "the last stick in place, and the lean-to stands")
    room.msg_contents(f"$You() $conj(lash) {done}.", from_obj=caller)

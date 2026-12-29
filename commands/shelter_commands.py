"""
The shelter's commands (Shelter Decomposition RO-T2, RO-T3, RO-T5; ROD3-ROD6,
ROD8): `build lean-to`, which also renews one that has begun to sag, at the same
price and in the same time; and the tent's, `pitch tent`, `take down tent` and
`invite`. What a shelter is, its places, its price and its life are
`typeclasses/shelter.py`.

A lean-to takes a real minute in the timed slot (`world/timed_actions.py`), so
two can be at it in one room at once. Nothing is claimed when the work begins:
whoever is done first has it, and the other keeps every stick. What hinders is
therefore asked twice, by the one function `_hindrance`, and what the lean-to
costs is spent at the end alone. Whether it is a new one or a renewal is settled
at the end too: the old one can fall while it is being mended.

A tent takes half a minute in the same slot, and stays in the hands until it
stands. It is taken down at once, as a thing is picked up.
"""

from evennia import create_object
from evennia.utils import logger
from evennia.utils.utils import int2str

from commands.command import Command
from commands.fire_commands import _carried
from typeclasses import shelter
from typeclasses.characters import Character, capital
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


NO_TENT = "You have no tent at hand to pitch. One that is packed away must be taken out first."
WORN_THROUGH = "Your tent is worn through and would keep nothing off. It must be mended first."


def _no_ground(caller):
    """Why no tent can be pitched where `caller` stands, or None."""
    room = caller.location
    if room is None:
        return "There is nowhere here to pitch a tent."
    if room.db.is_indoor:
        return "You are under a roof already."
    return None


class CmdPitchTent(Command):
    """
    Pitch a tent where you stand.

    Usage:
      pitch tent

    You need a tent in your hands and half a minute. Moving away stops the
    work, and so does a blow. It is pitched under open sky, and there may be
    several in one place.

    A tent keeps rain and snow off four. One place is always yours, whether
    you are there or not. The others are for those you let in: see |whelp
    invite|n. It does not warm you.

    A pitched tent cannot be picked up. Only you can take it down again, with
    |wtake down tent|n.

    The weather wears a tent for as long as it is pitched, and spares one that
    is taken down. One that is worn through keeps nothing off, and anyone can
    take it down. Mend it with |wrepair tent|n, once you have it in your hands.
    """

    key = "pitch tent"
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        if self.args.strip():
            caller.msg("Type |wpitch tent|n on its own.")
            return
        line = _no_ground(caller)
        if line:
            caller.msg(line)
            return
        tents = [thing for thing in caller.contents
                 if thing.is_typeclass(shelter.Tent, exact=False)]
        tent = next((thing for thing in tents if not thing.is_broken), None)
        if tent is None:
            caller.msg(WORN_THROUGH if tents else NO_TENT)
            return
        if timed_actions.start(
            caller,
            "pitch",
            shelter.TENT_SECONDS,
            _finish_tent,
            tent,
            label="pitching a tent",
            interrupt_msg="You leave the tent unpitched.",
        ) is None:
            return
        caller.location.msg_contents("$You() $conj(begin) to pitch a tent.", from_obj=caller)


def _finish_tent(caller, tent, marker):
    """
    The end of the half minute. The ground is asked again, and whether this
    very tent is still in hand: it may have been given away, or be no more. So
    is its condition: a mending can be botched in the meantime.

    Args:
        caller (Object): the pitcher; `timed_actions.start` injects it.
        tent (Tent): the one that was in hand when the work began.
        marker (object): the token `start` minted.
    """
    if not timed_actions.claim(caller, marker):
        return
    line = _no_ground(caller)
    if line is None and not (tent.pk and tent.location == caller):
        line = "You no longer have the tent."
    if line is None and tent.is_broken:
        line = WORN_THROUGH
    if line:
        caller.msg(line)
        return
    try:
        stands = tent.pitch(caller)
    except Exception:
        logger.log_trace("pitch tent: the tent was not pitched")
        stands = False
    if not stands:
        caller.msg("The tent will not stand. You still have it.")
        return
    caller.location.msg_contents(
        "$You() $conj(draw) the last line taut, and the tent stands.", from_obj=caller)


class CmdTakeDownTent(Command):
    """
    Take down a tent and pick it up.

    Usage:
      take down tent

    Only the one who pitched a tent can take it down. If they are gone for
    good, or the tent is worn through, anyone can. You must be able to carry
    it. Whoever sheltered in it stands in the open again, and those you had let
    in must be invited anew the next time you pitch it.
    """

    key = "take down tent"
    aliases = ["take tent down"]
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        if self.args.strip():
            caller.msg("Type |wtake down tent|n on its own.")
            return
        if caller.location:
            shelter.end_fallen(caller.location)
        tents = shelter.tents_in(caller.location) if caller.location else []
        if not tents:
            caller.msg("No tent is pitched here.")
            return
        # One's own first, and then one that is anyone's: its pitcher is no
        # more, or the weather has worn it through (ROD6).
        mine = [tent for tent in tents if tent.pitcher == caller]
        anyones = [tent for tent in tents if tent.pitcher is None or not tent.stands]
        tent = next(iter(mine + anyones), None)
        if tent is None:
            caller.msg("Only the one who pitched a tent can take it down.")
            return
        if not tent.take_down(caller):
            # The ceiling has said why (`Character.at_pre_object_receive`).
            caller.msg("The tent stays up.")


class CmdInvite(Command):
    """
    Let someone into your tent.

    Usage:
      invite <name>

    You must stand where your tent is pitched, and so must they. A tent has
    four places. One is always yours, and those you have invited share the
    other three: whoever comes first has one. They need not type anything.

    The invitation lasts until the tent is taken down.
    """

    key = "invite"
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        room = caller.location
        tents = [tent for tent in shelter.tents_in(room) if tent.pitcher == caller] if room else []
        if not tents:
            caller.msg("You have no tent pitched here.")
            return
        tents = [tent for tent in tents if tent.stands]
        if not tents:
            caller.msg("Your tent is worn through and keeps nothing off. "
                       "There is no use in inviting anyone.")
            return
        name = self.args.strip()
        if not name:
            caller.msg("Invite whom? Type |winvite <name>|n.")
            return
        guest = caller.search(name, location=room)
        if not guest:
            return
        if guest == caller:
            caller.msg("You have a place in it already.")
            return
        if not guest.is_typeclass(Character, exact=False):
            caller.msg("You can only invite people.")
            return
        closed = [tent for tent in tents if not tent.keeps_for(guest)]
        if not closed:
            caller.msg(f"{capital(guest.living_name(caller))} is already invited.")
            return
        for tent in closed:
            tent.invite(guest)
        room.msg_contents(
            "$You() $conj(invite) $you(guest) into the tent.",
            from_obj=caller, mapping={"guest": guest})

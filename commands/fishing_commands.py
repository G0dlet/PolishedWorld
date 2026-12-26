"""
commands/fishing_commands.py
============================

The angler's commands (Fishing Decomposition FID9). They stand in the
character's set always, and each says why it can do nothing here and now.

`fish` casts a line and waits. What the wait is, what may come and every line
the angler reads is `world/fishing.py`'s; the command asks the body's own bars
and hands over. `strike` answers a sign: it hooks the fish or ends the cast.
`reel` and `slack` are FI-T16's.
"""

from commands.command import Command
from world import fatigue, fishing


class CmdFish(Command):
    """
    Cast a line and wait for a bite.

    Usage:
        fish

    You fish where the fish come in to feed: look for a feeding ground along
    the shore. You need a hand line, made from a bone and some twine, and a
    worm for the hook. Worms live in rotting logs in the forest.

    Each cast costs a worm, whatever comes of it.

    The wait lasts about a minute, and you feel what happens through the
    line. Use |wstrike|n when a fish takes. A new angler can only tell that
    something is there. A practised one can tell a nibble from a take.

    Everyone who fishes a ground shares its fish. Look at it to see how it
    is doing. The season, the hour and the weather decide what bites.

    Use |wstop|n, or walk away, to draw in your line. You cannot craft, work
    or rest while you fish.
    """

    # No alias: `cast` may be wanted when a cast has a direction (slice 2).
    # What follows the word is not read, as with `rest`.
    key = "fish"
    aliases = []
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        # The body's own bars, first, as `hunt` asks them.
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        fishing.cast(caller)


class CmdStrike(Command):
    """
    Strike when a fish takes the bait.

    Usage:
        strike

    Pull hard on the line to set the hook. You have a few seconds from the
    moment you feel something. Strike at a take, and the fish is on. Strike
    at a nibble, and you draw in a bare hook and must cast again. Wait too long
    at a take, and the fish goes off with the worm.

    Leave a nibble alone, and another fish may come.

    You can only strike while you |wfish|n. To hit something, use |wattack|n.
    """

    # What follows the word is not read, as with `fish`.
    key = "strike"
    aliases = []
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        fishing.strike(caller)

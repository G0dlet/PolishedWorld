"""
commands/direction_commands.py
==============================
A step with no exit says why (Large Surfaces Decomposition LSD7, Task
LS-T3; Atlas QP22: never an invisible wall).

Four commands, `north`, `south`, `east` and `west` with the aliases `n`,
`s`, `e` and `w`, in the character's set (`commands/default_cmdsets.py`,
`DirectionCmdSet`). Each answers only where the room has no exit of its
name: an exit's command set has priority 101 (`evennia/objects/objects.py:3536`)
and is merged over the character's, and two commands are one to a merge
when their keys and aliases share a word (`evennia/commands/command.py:249-264`),
so an exit `north` (alias `n`) replaces the command `north` whole and the
step goes through the exit. Every exit the project makes by direction
carries the short alias too: the seed's (`world/seed_data.py`) and the
grid's (`xymap_legend.py` `direction_spawn_defaults`).

ONE COMMAND TO A DIRECTION
--------------------------
Never one command with the four directions as aliases: a room's single
exit `north` would replace that command, and with it `west`, `south` and
`east`, which would answer *Command 'west' is not available* again
(tried, Decomposition Appendix C; mutant LSM9).

WHAT IS SAID
------------
The body is asked first, as a step through an exit asks it
(`Character.at_pre_move`), so a body that cannot walk hears the same
refusal whichever way it turns: a wound that keeps it out, `OUT_COLD`; a
collapse, `CANNOT_MOVE` (both through `refuse_if_collapsed`, which re-arms
a collapse's recovery as every refused command does); lying on the ground,
`STILL_DOWN`. Nothing moves, so leaving a fight costs no free exchange
(`fight.disengage` is the exit's, and nobody leaves).

Then the room: its `refused` Attribute, `{direction: kind}`
(`world.maps.ROOM_OWN_DATA`), names the kind of thing in the way, and the
kind's words are `world.room_refusals.WORDS`, the variant chosen for the
room's place and the direction (`world.room_layers.variant_for`). They are
read at the step, so a changed word is a `reload` (LSD7). A room that
states no kind for the direction, a room with no such Attribute (the
hand-drawn rooms), a kind with no words and a value that is not a mapping
all give `room_refusals.PLAIN` and never raise.

These are not movement: no exit, no hook, no traverse. Staff go where a
map has no link with `teleport`.
"""
from collections.abc import Mapping

from evennia import CmdSet

from commands.command import Command
from world import fatigue, room_layers, room_refusals


class _CmdNoExit(Command):
    """The four directions' common body; each subclass is one direction."""

    locks = "cmd:all()"
    help_category = "General"

    def func(self):
        caller = self.caller
        # At the call: `world.fight` imports `world.names`, which imports the
        # characters' module (as in `typeclasses/exits.py`).
        from world import fight

        if caller.refuse_if_collapsed(fatigue.CANNOT_MOVE):
            return
        if fight.lies(caller):
            caller.msg(fight.STILL_DOWN)
            return
        caller.msg(self.reason(caller.location))

    def reason(self, room):
        """
        What the room says to a step `self.key` where it has no exit.

        Args:
            room (Object or None): where the caller stands.

        Returns:
            str: the kind's words, or `room_refusals.PLAIN` for the direction.
        """
        plain = room_refusals.PLAIN.format(direction=self.key)
        if room is None:
            return plain
        refused = room.attributes.get("refused")
        kind = refused.get(self.key) if isinstance(refused, Mapping) else None
        line = room_layers.variant_for(
            room_layers.place_of(room), "refused", self.key,
            room_refusals.WORDS.get(kind))
        return line or plain


class CmdNorth(_CmdNoExit):
    """
    Try to go north.

    Usage:
      north    (n)

    Where the room has an exit north, you go through it. Where it has none,
    you are told what is in the way.
    """

    key = "north"
    aliases = ["n"]


class CmdSouth(_CmdNoExit):
    """
    Try to go south.

    Usage:
      south    (s)

    Where the room has an exit south, you go through it. Where it has none,
    you are told what is in the way.
    """

    key = "south"
    aliases = ["s"]


class CmdEast(_CmdNoExit):
    """
    Try to go east.

    Usage:
      east    (e)

    Where the room has an exit east, you go through it. Where it has none,
    you are told what is in the way.
    """

    key = "east"
    aliases = ["e"]


class CmdWest(_CmdNoExit):
    """
    Try to go west.

    Usage:
      west    (w)

    Where the room has an exit west, you go through it. Where it has none,
    you are told what is in the way.
    """

    key = "west"
    aliases = ["w"]


class DirectionCmdSet(CmdSet):
    """The four directions, one command to each (LSD7)."""

    key = "direction_cmdset"

    def at_cmdset_creation(self):
        for command in (CmdNorth, CmdSouth, CmdEast, CmdWest):
            self.add(command())

"""
commands/melee_commands.py

Close combat's commands (Combat Design §4.16; the Close Combat Decomposition).
The first is not a blow:

    stop    leave off whatever keeps you busy (ML19; ML-T5)

`attack` joins this module at ML-T14.

WHY `stop` IS GENERAL
---------------------
ML19 adds `stop` to Timed Actions D7: it interrupts whatever the slot holds,
not only a fight. The machinery is `timed_actions.interrupt()`, one call for
every action there is. Once something strikes back, walking away costs a free
attack (SR3) and is no way to stop; and a command that worked in a fight and
not at the anvil would be two rules.

THE ACTION'S OWN LINE
---------------------
`interrupt(caller)` is called with no reason, so the line the action recorded
at `start()` is what the player reads -- *You break off what you were doing.*,
*You get up, interrupting your rest.* -- and its `on_interrupt`, if any, runs
(a rest's *gets up* to the room). T12's warning, that a thin wrapper interrupts
whatever is there, is met by each action carrying its own line; this command
adds none. A rest stopped here reads its recorded line, not `rest`'s own
*You stop resting.* (OQ-ML8, ML-T5's STOPP 0).

Nothing is consumed or paid before a timed action's callback (D7), so a
stopped chore pays nothing and a stopped craft uses nothing; the time is gone.

A COLLAPSED BODY IS REFUSED FIRST
---------------------------------
A collapse's recovery holds the slot and carries no line. Interrupted, it
would end in silence and leave `db.collapsed` with no clock to clear it. So
the refusal comes before anything else, as it does in `at_pre_move`, with the
same line: a collapsed body is told it cannot get up, its recovery runs on,
and a body a wound has knocked out is told `wounds.OUT_COLD`
(`Character.refuse_if_collapsed`, S3.4, WN11).
"""

from commands.command import Command
from world import fatigue, timed_actions

# ML-T5's STOPP 0, val 3: the slot is empty.
NOTHING_TO_STOP = "You aren't doing anything."


class CmdStop(Command):
    """
    stop what you are doing

    Usage:
      stop

    Leaves off whatever keeps you busy: a chore, a craft, a rest, the
    tending of a wound. A chore stopped pays nothing and a craft uses
    nothing; a wound is left as it was. The time you spent is gone.
    A body that has fallen where it stood cannot stop lying there.
    """

    key = "stop"
    locks = "cmd:all()"
    help_category = "General"

    def func(self):
        """
        Refuse a collapsed body, tell an idle one so, and otherwise interrupt
        the slot with no reason, so the action speaks for itself.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_MOVE):
            return
        if timed_actions.is_busy(caller) is None:
            caller.msg(NOTHING_TO_STOP)
            return
        timed_actions.interrupt(caller)

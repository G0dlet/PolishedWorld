"""
commands/melee_commands.py

Close combat's commands (Combat Design §4.16; the Close Combat Decomposition):

    attack <target>   begin a fight, or turn a running one on another
                      (CT1, ML8, ML17, MLD2; ML-T14b, ML-T16)
    stop              leave off whatever keeps you busy (ML19; ML-T5)

WHAT `attack` ASKS, AND IN WHAT ORDER (MLD2, MLD11, ML17)
--------------------------------------------------------
A refused attacker has spent nothing: no die, no stamp, no line to the
room. So everything that costs lies in `melee.begin`, after the slot is
taken, and `attack` asks first, in this order:

1. The body's own bars: `refuse_if_collapsed` (HB2). ML14's clock is not
   read until ML-T23 gives its reader (`world/melee.py`, NOT HERE YET).
2. A target named at all.
3. The search and the room, `names.find_other` (MLD11, ML17; ML-T16):
   `me` and `self`, then the room's contents without the caller, then
   *That is not here.* for a Builder's `#dbref` from elsewhere. A word the
   caller shares with another finds the other, and one's own name alone
   finds nobody. The room comes before the body now, since it is the
   helper's (said at ML-T16's STOPP 0).
4. Oneself, a line of its own (MLD11): `me`, `self`, one's own `#dbref`.
5. A body: the target's `is_body()`, True for a character or a creature
   and False on `ObjectParent`, so the class is never asked (MLD8's
   census). An addition to MLD2's list, said at ML-T14b's STOPP 0.
6. The guard, `haven.attack_refusal` (PV1, PV3), for the target named --
   at a change of target too, so a refusal leaves the old fight as it was
   (MLD2).
7. A fight already running: on the same target it changes nothing and
   says so (ML8), so a macro cannot roll the Initiative again; on another,
   `melee.turn_to` writes the intent's target and the room's line, and the
   next blow falls at its time, on the new target (MLD7).
8. The slot, through `melee.begin`; a refusal there is `start`'s own line
   (*You are already resting.*, D3), and the Initiative's die is thrown
   away.

Then, once the fight has begun, a line for each thing held that is no part
of it (`fighting_with(...).outside`): a broken weapon (ML13), or anything
else (MLD6), which is how a knife beside a shield shows its trap.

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
from world import fatigue, gear, haven, melee, names, timed_actions

# ML-T5's STOPP 0, val 3: the slot is empty.
NOTHING_TO_STOP = "You aren't doing anything."

# ML-T14b's STOPP 0, val 4: `attack`'s own lines, to the attacker alone.
WHAT = "Attack what?"
ONESELF = "You will not raise a hand against yourself."
NOT_A_BODY = "You cannot fight {target}."
ALREADY = "You are already fighting {target}."
BROKEN = "Your {item} is broken: you fight without it."
NO_PART = "Your {item} plays no part in how you fight."


class CmdAttack(Command):
    """
    go for something, and keep at it

    Usage:
      attack <target>

    Goes for a creature here and keeps striking, blow after blow, until it
    falls or is gone, until you walk away, or until you |wstop|n. The
    first blow comes after a moment's wait, which a good Strike Rank
    shortens. While you fight you cannot rest, work or craft.
    Name another while you fight and your next blow falls on it instead.
    No hand is raised in a haven.
    """

    key = "attack"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """
        Ask MLD2's questions in order, each refusal spending nothing; then
        turn a running fight on the new target, or begin, and tell the
        attacker what in their hands takes no part.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        text = self.args.strip()
        if not text:
            caller.msg(WHAT)
            return
        target = names.find_other(caller, text)
        if not target:
            return   # find_other() has told the caller
        if target is caller:
            caller.msg(ONESELF)
            return
        if not target.is_body():
            caller.msg(NOT_A_BODY.format(target=target.get_display_name(caller)))
            return
        refusal = haven.attack_refusal(caller, target)
        if refusal:
            caller.msg(refusal)
            return
        intent = melee.intent_of(caller)
        if intent is not None:
            if intent.target is target:
                caller.msg(ALREADY.format(target=target.name_in_sentence(caller)))
            else:
                melee.turn_to(caller, target)
            return
        if melee.begin(caller, target) is None:
            return   # start() has told the caller
        for item in melee.fighting_with(caller).outside:
            broken = gear.weapon(item) is not None and not gear.usable(item)
            line = BROKEN if broken else NO_PART
            caller.msg(line.format(item=item.get_display_name(caller)))


class CmdStop(Command):
    """
    stop what you are doing

    Usage:
      stop

    Leaves off whatever keeps you busy: a fight, a chore, a craft, a rest,
    the tending of a wound. A chore stopped pays nothing and a craft uses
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

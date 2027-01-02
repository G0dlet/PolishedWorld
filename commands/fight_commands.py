"""
commands/fight_commands.py

Close combat's commands (Combat Design §4.16; the Close Combat Decomposition):

    attack <target>   begin a fight, or turn a running one on another
                      (CT1, ML8, ML17, MLD2; ML-T14b, ML-T16)
    shoot <target>    the same fight, its act a shot (Combat Design §4.19,
                      PJ3 (1), PJ4, PJ8; Projectiles PJ-T12)
    load              ready the shot outside a fight (PJ4 (3), PJD7;
                      Projectiles PJ-T19)
    aim <target>      begin a fight that aims before its first shot (PJ4
                      (5), PJD7; Projectiles PJ-T20a)
    stop              leave off whatever keeps you busy (ML19; ML-T5)
    tactics           the setting and the two standing lists (CT5, CM1,
                      ML12, MLD5; ML-T19)

WHAT `attack` ASKS, AND IN WHAT ORDER (MLD2, MLD11, ML17)
--------------------------------------------------------
A refused attacker has spent nothing: no die, no stamp, no line to the
room. So everything that costs lies in `fight.begin`, after the slot is
taken, and `attack` asks first, in this order:

1. The body's own bars: `refuse_if_collapsed` (HB2), then a running Major
   Wound's clock, `refuse_if_out_of_the_fight` (ML14; ML-T23).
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
   `fight.turn_to` writes the intent's target and the room's line, and the
   next blow falls at its time, on the new target (MLD7).
8. The slot, through `fight.begin`; a refusal there is `start`'s own line
   (*You are already resting.*, D3), and the Initiative's die is thrown
   away.

Then, once the fight has begun, a line for each thing held that is no part
of it (`fighting_with(...).outside`): a broken weapon (ML13), or anything
else (MLD6): a torch, or a knife beside a club.

A launcher, with nothing held that is fought with, strikes Unarmed (PJ10
(4), OQ-PJ2): the line for it is `UP_CLOSE`, that the hand strikes, in
place of `NO_PART` (PJD13 (5); PJ-T23's STOPP 0, val 1). It is the
attacker's alone and names no command, and `attack` says it again when it
turns a running shot into blows, after `NOW_STRIKING` or the room's
`TURNED` (val 2). A shield beside the sling strikes, so the sling plays no
part (PJD11); a broken sling keeps `BROKEN`, which says the hand fights.

WHAT `shoot` ASKS, AND THE ACT OF A RUNNING FIGHT (PJ-T12)
----------------------------------------------------------
`shoot` asks `attack`'s questions 1 to 6 by the same helpers, in the same
order, and then, before a fight already running and before the slot, what
the body shoots with, each refusal spending nothing:

- a launcher held and broken, `BROKEN_LAUNCHER`, the command's own line,
  since `shooting_with` passes over it and *nothing to shoot with* would
  not say why (STOPP 0, val 3);
- `fight.cannot_shoot`, the beat's own reader: no usable launcher; a
  launcher whose kind no item is of, the bow's line (PJD8 (3)); none of
  the kind carried, here `NONE_AT_HAND` and not the beat's *left*, which
  is as true of a bullet in a sack (PJ7 (4); val 2).

So a resting body with no sling hears of the sling, and its rest is not
asked. Nothing is taken or loaded here: the first beat loads (PJ4 (2)).

The verb says the act (val 1). In a running fight `shoot` writes a shot and
`attack` a blow through `fight.change_act`, the one writer: on the same
target a line to the one who typed, `NOW_SHOOTING` or `NOW_STRIKING`, and
nothing to the room, for which nothing changes (PJD13 (2)); on another the
fight turns as well, and `TURNED` is the line. The same act on the same
target changes nothing and says `ALREADY`. The loaded mark is not touched
(PJD7 (1)). `shoot` says nothing of what else is held: a shield beside a
sling parries (PJD11), and `attack` with a launcher is said below.

WHAT `aim` ASKS (PJ-T20a)
-------------------------
`aim` asks `shoot`'s questions in `shoot`'s order, by the same helpers,
and then, in place of the act of a running fight, refuses one: an aim is
for the opening shot and begins its fight (PJ4 (5); STOPP 0, val 4). The
fight's first shot loosed, `AIM_AFTER_THE_SHOT`; an aim at the same
target, `ALREADY_AIMING`, so a macro cannot roll the Initiative again
(ML8); anything else, `AIM_IN_A_FIGHT`. A fight against the body that it
has not begun is no bar: one who is attacked may aim back. Then the slot,
through `fight.begin(..., aim=True)`.

`shoot` at the target aimed at ends the aim for its shot (`fight.end_aim`)
and says `NOW_SHOOTING`; at another target the fight turns, and the aim is
gone. `attack` ends it through `change_act`.

WHAT `load` ASKS (PJ-T19)
-------------------------
`load` names no target, so it asks `shoot`'s questions of the body (1) and
of what it shoots with, by the same helpers, and none of the target's; a
haven refuses nothing, since no hand is raised (STOPP 0, val 2). Then a
shot ready already, `LOADED_ALREADY`; then a fight -- the body's own
intent, or an intent against it in the room (`fight.attackers_of`) --
`LOAD_IN_A_FIGHT`, so that neither a body bitten before it fights nor a
`stop` in a running fight loads for free (val 1). A wolf's round of
warning is no fight: no intent names the body yet. Then the mark, through
`fight._load`, its one writer: no slot, no time, no bullet taken (PJ4 (3);
the bullet goes at the loosing, PJ4 (4)), and `fight.LOADS` to the loader
alone (PJD13 (2)). A mark is never cleaned (PJD7 (1)): it counts while the
body holds the sling it names, so a sling dropped and taken up is ready
again, and a reload empties it.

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
*You stop resting.* (OQ-ML8, ML-T5's STOPP 0). One exception: a sleep's
recorded line is of danger, *You start awake.*, so `stop` ends a sleep as
`wake` does (`sleep.get_up`, Sleep and Bedroll NI-T9).

Nothing is consumed or paid before a timed action's callback (D7), so a
stopped chore pays nothing and a stopped craft uses nothing; the time is gone.

WHAT `tactics` WRITES (MLD5, HE3)
---------------------------------
A choice and not an act, `hero`'s form: refused to nobody, costing nothing.
The setting is `db.tactics` through `fight.set_tactics`, which removes the
Attribute for *guarded*, so the default is missing. A list is the book's
words for the names the player gave, in order, through `fight.set_standing`;
the full order is `fight.standing_words`', worked out at every read, so a
row added later falls in by the default.

The player's text is matched here and only here (`_named`): the whole name,
or a prefix only one row of the list begins with; an ambiguous prefix, a
name of the other list, an unknown name and the same row twice (MLD4) are
refused, and the first refusal leaves `db` as it was. The book's words are
stored and never the player's shortening, so a row added later can make a
prefix ambiguous when it is typed but never changes a stored list. A change
is read at the next exchange (ML6).

A COLLAPSED BODY IS REFUSED FIRST
---------------------------------
A collapse is a sleep that cannot be ended until the gauge has left 0 (Sleep
and Bedroll NI-T4), and it holds the slot. Interrupted, it would end in silence
and the body be on its feet. So the refusal comes before anything else, as it
does in `at_pre_move`, with the same line: a collapsed body is told it cannot
get up, its sleep runs on,
and a body a wound has knocked out is told `wounds.OUT_COLD`
(`Character.refuse_if_collapsed`, S3.4, WN11).
"""

from commands.command import Command
from world import fatigue, gear, haven, fight, names, sleep, timed_actions

# ML-T5's STOPP 0, val 3: the slot is empty.
NOTHING_TO_STOP = "You aren't doing anything."

# ML-T14b's STOPP 0, val 4: `attack`'s own lines, to the attacker alone.
WHAT = "Attack what?"
ONESELF = "You will not raise a hand against yourself."
NOT_A_BODY = "You cannot fight {target}."
ALREADY = "You are already fighting {target}."
BROKEN = "Your {item} is broken: you fight without it."
NO_PART = "Your {item} plays no part in how you fight."
# PJ-T23's STOPP 0, val 1 and 2 (PJ10 (4), PJD13 (5)): a launcher, with
# nothing that is fought with, strikes Unarmed; said in place of `NO_PART`.
UP_CLOSE = "Your {item} is no weapon up close: it is your hand that strikes."

# PJ-T12's STOPP 0, val 1 to 3: `shoot`'s own lines, and the act changed in
# a running fight, each to the one who typed alone.
SHOOT_WHAT = "Shoot what?"
BROKEN_LAUNCHER = "Your {item} is broken: you cannot shoot with it."
NONE_AT_HAND = "You have no {kind} at hand."
NOW_SHOOTING = "You will shoot at {target} now."
NOW_STRIKING = "You will strike at {target} now."

# PJ-T20a's STOPP 0, val 4: `aim`'s own lines, to the one who typed.
AIM_WHAT = "Aim at what?"
AIM_IN_A_FIGHT = "You take aim before a fight, not in the middle of one."
AIM_AFTER_THE_SHOT = "Your first shot is loosed: there is no aiming now."
ALREADY_AIMING = "You are already taking aim at {target}."

# PJ-T19's STOPP 0, val 3: `load`'s own lines, to the loader alone; its
# success is the beat's own, `fight.LOADS`.
LOADED_ALREADY = "Your next shot is ready already."
LOAD_IN_A_FIGHT = "In a fight, each shot is readied in its turn."

# ML-T19's STOPP 0, val 1 and 4: `tactics`' own lines.
TACTICS_SET = {
    fight.GUARDED: ("Your tactics are now guarded: you strike only when that "
                    "leaves you a Combat Action to defend with."),
    fight.AGGRESSIVE: ("Your tactics are now aggressive: you strike whenever "
                       "you can, and keep nothing back."),
}
TACTICS_ALREADY = "Your tactics are already {word}."
ORDERED = "Your {side} manoeuvres, in order: {words}."
UNKNOWN = "There is no {side} manoeuvre called '{text}'. They are: {words}."
OTHER_LIST = "'{text}' is a {other} manoeuvre: order it with tactics {other}."
AMBIGUOUS = "'{text}' could be {words}."
TWICE = "You named {word} twice."
TACTICS_USAGE = (
    "Usage: tactics, tactics guarded, tactics aggressive, "
    "tactics attack <name>, <name>..., tactics defence <name>, <name>..."
)

# The side words (val 2: `defense` too), and each list's words in the
# default order, which the refusals name.
_SIDES = {"attack": fight.ATTACK, "defence": fight.DEFENCE, "defense": fight.DEFENCE}
_ORDER = {fight.ATTACK: fight.ATTACK_ORDER, fight.DEFENCE: fight.DEFENCE_ORDER}
_OTHER = {fight.ATTACK: fight.DEFENCE, fight.DEFENCE: fight.ATTACK}


def _broken_launcher(body):
    """
    A launcher the body holds that is broken, the right hand before the
    left, or None: what `fight.shooting_with` passes over (PJ-T12).
    """
    hands = gear.held(body)
    for hand in gear.HANDS:
        obj = hands[hand]
        if obj is None or gear.usable(obj):
            continue
        row = gear.weapon(obj)
        if row is not None and row["ammunition"] is not None:
            return obj
    return None


def _launcher_alone(body, held=None):
    """
    The launcher a body would shoot with when nothing it holds is fought
    with, or None (PJ-T23): a sling or a bow strikes Unarmed (OQ-PJ2), and
    a shield beside it strikes instead (PJD11).

    Args:
        body (Object): a character.
        held (FightingWith, optional): `fight.fighting_with(body)`, if read.

    Returns:
        Object or None: `fight.shooting_with(body).launcher`, or None.
    """
    held = held if held is not None else fight.fighting_with(body)
    if held.main is not None:
        return None
    shooting = fight.shooting_with(body)
    return None if shooting is None else shooting.launcher


class CmdAttack(Command):
    """
    go for something, and keep at it

    Usage:
      attack <target>

    Goes for a creature here and keeps striking, blow after blow, until it
    falls or is gone, until you walk away, or until you |wstop|n. The
    first blow comes after a moment's wait, which a good Strike Rank
    shortens. While you fight you cannot rest, work or craft.
    One that stands off from you must be reached first, and your first
    blow waits until you have closed on it.
    Name another while you fight and your next blow falls on it instead.
    If you were shooting, |wattack|n puts the shot aside and you strike.
    No hand is raised in a haven. See |whelp shooting|n.
    """

    key = "attack"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """
        Ask MLD2's questions in order, each refusal spending nothing; then
        turn a running fight on the new target, or begin, and tell the
        attacker what in their hands takes no part, and that the hand
        strikes when a launcher is all that is held (PJ-T23).
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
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
        intent = fight.intent_of(caller)
        if intent is not None:
            changed = fight.change_act(caller, fight.HOW_BLOW)
            if intent.target is not target:
                fight.turn_to(caller, target)
            else:
                line = NOW_STRIKING if changed else ALREADY
                caller.msg(line.format(target=target.name_in_sentence(caller)))
            launcher = _launcher_alone(caller) if changed else None
            if launcher is not None:
                caller.msg(UP_CLOSE.format(item=launcher.get_display_name(caller)))
            return
        if fight.begin(caller, target) is None:
            return   # start() has told the caller
        held = fight.fighting_with(caller)
        launcher = _launcher_alone(caller, held)
        for item in held.outside:
            if item is launcher:
                line = UP_CLOSE
            elif gear.weapon(item) is not None and not gear.usable(item):
                line = BROKEN
            else:
                line = NO_PART
            caller.msg(line.format(item=item.get_display_name(caller)))


class CmdShoot(Command):
    """
    shoot at something, and keep at it

    Usage:
      shoot <target>

    Goes for a creature here with the sling in your hand and keeps
    shooting until it falls or is gone, until you walk away, or until you
    |wstop|n. A shot is your skill with the sling against the creature's
    Evade, and a hit wounds it; it falls when its wounds are enough. An
    animal quick to dodge is hard to hit: for a rabbit, |whunt|n is the
    surer way. A shot is two things, one after the other: you ready it, and
    then you loose it. Each shot takes a bullet from what you carry
    yourself, not from a sack or a pack, and wears the sling a little.
    Name another while you fight and your next shot is for it instead.
    If you were striking, |wshoot|n takes up the sling again, and
    |wattack|n puts it aside.
    No hand is raised in a haven. See |whelp shooting|n.
    """

    key = "shoot"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """
        Ask `attack`'s questions in order, then what the body shoots with,
        each refusal spending nothing; then write a running fight's act,
        turning it when another is named, or begin one whose act is a shot.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        text = self.args.strip()
        if not text:
            caller.msg(SHOOT_WHAT)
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
        shooting = fight.shooting_with(caller)
        broken = _broken_launcher(caller) if shooting is None else None
        if broken is not None:
            caller.msg(BROKEN_LAUNCHER.format(item=broken.get_display_name(caller)))
            return
        why = fight.cannot_shoot(caller, shooting, none=NONE_AT_HAND)
        if why:
            caller.msg(why)
            return
        intent = fight.intent_of(caller)
        if intent is not None:
            changed = fight.change_act(caller, fight.HOW_SHOT)
            if intent.target is not target:
                fight.turn_to(caller, target)
            else:
                # An aim ended for its shot (PJ-T20a).
                changed = fight.end_aim(caller) or changed
                line = NOW_SHOOTING if changed else ALREADY
                caller.msg(line.format(target=target.name_in_sentence(caller)))
            return
        fight.begin(caller, target, how=fight.HOW_SHOT)   # start() tells a refusal


class CmdLoad(Command):
    """
    ready a shot before a fight

    Usage:
      load

    Readies the sling in your hand, so that when you |wshoot|n the first
    thing you do is loose. It takes no time and spends nothing: the
    bullet is taken when the shot is loosed, so you need one at hand.
    In a fight each shot is readied in its turn, and |wload|n does not
    hurry it. See |whelp shooting|n.
    """

    key = "load"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """
        Ask `shoot`'s questions of the body and of what it shoots with,
        then whether the shot is ready already, then whether a fight is
        running -- the body's own, or one against it (PJ-T19's STOPP 0,
        val 1 and 2); then write the loaded mark through its one writer,
        taking no slot and no time, and tell the loader alone (PJ4 (3),
        PJD7 (1), PJD13 (2)). A haven refuses nothing: there is no target.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        shooting = fight.shooting_with(caller)
        broken = _broken_launcher(caller) if shooting is None else None
        if broken is not None:
            caller.msg(BROKEN_LAUNCHER.format(item=broken.get_display_name(caller)))
            return
        why = fight.cannot_shoot(caller, shooting, none=NONE_AT_HAND)
        if why:
            caller.msg(why)
            return
        if fight.loaded(caller):
            caller.msg(LOADED_ALREADY)
            return
        if fight.intent_of(caller) is not None or fight.attackers_of(caller):
            caller.msg(LOAD_IN_A_FIGHT)
            return
        fight._load(caller, shooting.launcher)
        caller.msg(fight.LOADS)


class CmdAim(Command):
    """
    take aim before your first shot

    Usage:
      aim <target>

    Takes aim at a creature here with the sling in your hand, steadier
    and surer for each moment you give it, until it is as steady as it
    will get. Nothing is loosed until you |wshoot|n it; an unready shot
    is readied first. What you aim at does not know it until the shot;
    others here see you take aim. Walking away spoils the aim, and a
    blow that gets through or knocks you down throws it off: you steady
    it again from nothing. An aim comes before a fight, never in one.
    No hand is raised in a haven. See |whelp shooting|n.
    """

    key = "aim"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """
        Ask `shoot`'s questions in its order, then refuse a running fight
        of one's own (STOPP 0, val 4), each refusal spending nothing; then
        begin a fight that aims (`fight.begin(..., aim=True)`).
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if caller.refuse_if_out_of_the_fight():
            return
        text = self.args.strip()
        if not text:
            caller.msg(AIM_WHAT)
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
        shooting = fight.shooting_with(caller)
        broken = _broken_launcher(caller) if shooting is None else None
        if broken is not None:
            caller.msg(BROKEN_LAUNCHER.format(item=broken.get_display_name(caller)))
            return
        why = fight.cannot_shoot(caller, shooting, none=NONE_AT_HAND)
        if why:
            caller.msg(why)
            return
        intent = fight.intent_of(caller)
        if intent is not None:
            if intent.opened:
                caller.msg(AIM_AFTER_THE_SHOT)
            elif intent.aiming and intent.target is target:
                caller.msg(ALREADY_AIMING.format(target=target.name_in_sentence(caller)))
            else:
                caller.msg(AIM_IN_A_FIGHT)
            return
        fight.begin(caller, target, how=fight.HOW_SHOT, aim=True)   # start() tells a refusal


class CmdStop(Command):
    """
    stop what you are doing

    Usage:
      stop

    Leaves off whatever keeps you busy: a fight, a chore, a craft, a rest,
    a sleep, the tending of a wound. A chore stopped pays nothing and a
    craft uses nothing; a wound is left as it was. The time you spent is
    gone, but what you have slept is not.

    A body that has just fallen from weariness cannot get up at once.
    """

    key = "stop"
    locks = "cmd:all()"
    help_category = "General"

    def func(self):
        """
        Refuse a collapsed body, tell an idle one so, and otherwise interrupt
        the slot with no reason, so the action speaks for itself. A sleep is
        ended as by `wake`, whose lines say how one woke.
        """
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_MOVE, sleeper_may=True):
            return
        if sleep.is_asleep(caller):
            sleep.get_up(caller)
            return
        if timed_actions.is_busy(caller) is None:
            caller.msg(NOTHING_TO_STOP)
            return
        timed_actions.interrupt(caller)


def _either(words):
    """'a', 'a or b', 'a, b or c'."""
    return words[0] if len(words) == 1 else f"{', '.join(words[:-1])} or {words[-1]}"


def _matching(words, text):
    """The words `text` names: itself whole, else those it begins."""
    if text in words:
        return [text]
    return [word for word in words if word.startswith(text)]


def _named(side, text):
    """
    The book's word a player's `text` names on one list (ML-T19's STOPP 0,
    val 2), as `(word, None)`, or `(None, line)` for a refusal: the whole
    name, else a prefix only one row of the list begins with; an ambiguous
    prefix names the rows it fits; a name of the other list says which
    list; anything else lists this one's words.
    """
    found = _matching(_ORDER[side], text)
    if len(found) == 1:
        return found[0], None
    if found:
        return None, AMBIGUOUS.format(text=text, words=_either(found))
    other = _OTHER[side]
    if _matching(_ORDER[other], text):
        return None, OTHER_LIST.format(text=text, other=other)
    return None, UNKNOWN.format(side=side, text=text, words=", ".join(_ORDER[side]))


class CmdTactics(Command):
    """
    how you fight, and what you do with a roll well won

    Usage:
      tactics
      tactics guarded
      tactics aggressive
      tactics attack <name>, <name>...
      tactics defence <name>, <name>...

    Guarded, the default, strikes only when that leaves you a Combat
    Action to parry or Evade with: against a foe that fights back you
    strike about half as often, but you keep a defence for the blow that
    comes back. Aggressive strikes whenever it can.

    When your roll beats the other's by a level or more, each level
    becomes a manoeuvre: the first on your list that would change this
    blow. Name them in the order you want; the ones you leave out follow
    in the usual order. A name may be cut short while it fits only one.
    A change counts from your next blow. Choosing costs nothing, and
    nothing stops you from choosing.
    """

    key = "tactics"
    locks = "cmd:all()"
    help_category = "Combat"

    def func(self):
        """Show the setting and the lists, or set one (MLD5)."""
        caller = self.caller
        parts = self.args.strip().lower().split(None, 1)
        if not parts:
            self.show(caller)
            return
        head, rest = parts[0], parts[1] if len(parts) > 1 else ""
        if head in TACTICS_SET and not rest:
            if fight.set_tactics(caller, head):
                caller.msg(TACTICS_SET[head])
            else:
                caller.msg(TACTICS_ALREADY.format(word=head))
            return
        side = _SIDES.get(head)
        texts = [" ".join(piece.split()) for piece in rest.split(",")]
        texts = [text for text in texts if text]
        if side is None or not texts:
            caller.msg(TACTICS_USAGE)
            return
        chosen = []
        for text in texts:
            word, refusal = _named(side, text)
            if refusal:
                caller.msg(refusal)
                return
            if word in chosen:
                caller.msg(TWICE.format(word=word))
                return
            chosen.append(word)
        fight.set_standing(caller, side, chosen)
        caller.msg(ORDERED.format(
            side=side, words=", ".join(fight.standing_words(caller, side))))

    def show(self, caller):
        """The setting and both lists in full, and how to change them."""
        caller.msg(
            f"  |y{'Setting':9}|n {fight.tactics_of(caller)}\n"
            f"  |y{'Attack':9}|n {', '.join(fight.standing_words(caller, fight.ATTACK))}\n"
            f"  |y{'Defence':9}|n {', '.join(fight.standing_words(caller, fight.DEFENCE))}\n"
            "  Change them with tactics guarded, tactics aggressive,\n"
            "  tactics attack <name>, <name>... or tactics defence <name>, <name>..."
        )

"""
Inventory commands (Weight and Encumbrance, Tasks W2.2 and W4.2;
Projectiles Decomposition PJ-T5 and PJ-T6).

Three contrib commands and two of Evennia's. CmdInventory, CmdGet, CmdDrop
and CmdGive replace their command in commands/default_cmdsets.py; CmdPut adds
one the cmdset did not have.

    CmdInventory  clothing's worn/carried split (clothing.py:642), with what
                  is held between them (Gear GR-T9, GR5), plus one line:
                  "Carrying 7/20 ENC", with " (overloaded)" outside FREE.
                  The number is the in-game receipt every weight protocol
                  reads.
    CmdGet        the containers contrib's `get` and `get ... from`
                  (containers.py:152), with a number (PJD10), minus the
                  contrib's own refusal line when the ceiling hook
                  (Character.at_pre_object_receive, W2.1) has already said
                  why.
    CmdPut        the containers contrib's `put <obj> in <container>`
                  (containers.py:227), with a number (PJD10), minus the
                  contrib's own refusal line when the container's
                  `at_pre_put_in` (Container, or ObjectParent for anything
                  else) has already said why (W4.2 Q2).
                  A container may order the stack it takes from
                  (`put_order`) and word the line (`put_line`); the drying
                  rack does both (typeclasses/drying_rack.py, FO-T8).
                  `get ... from` lets one ready itself before the search
                  (`before_get_from`): the rack dries what is done (FO-T9).
    CmdDrop       Evennia's `drop` (general.py:485), with a number (PJD10).
    CmdGive       Evennia's `give` (general.py:545), with a number (PJD10),
                  stopping at the first move the receiver refuses.

CmdGet and CmdPut called `super().func()` until PJ-T5, so that a fix upstream
reached them (W2.2 Q3, W4.2 Q1). The contrib's `func` searches for one thing
and never with `stacked`, so twenty bullets on a floor answered `get bullet`
and `get 5 bullet` with a list (Projectiles Decomposition §4). Each now has a
`func` of its own, written in the contrib's order with the contrib's lines;
a change upstream no longer reaches them, and the order is held by
tests/test_counted_get_put.py. `put <obj>` with no container goes to the
game's `drop`, as the contrib sent it to Evennia's. Evennia's `drop` and
`give` searched with `stacked=self.number`, so no number gave a list of
twenty (Projectiles Decomposition §4); each has a `func` of its own since
PJ-T6, in Evennia's order with Evennia's lines, held by
tests/test_counted_drop_give.py.

The number (PJD10 (1), (2)): Evennia's NumberedTargetCommand already takes a
leading number off (`general.py:384`); the search is `stacked` by it, or by
one when none is given, so a number moves that many identical things and no
number moves one, in all four commands. "Identical" is Evennia's `get_stacked_results`
(`objects/objects.py:656`): every match has the first match's key, so a
stack may hold things of unlike quality (PJ-T5's STOPP 0, val 1); unlike keys
under one word give the list as before. A typed `0` moves nothing, says
why and asks how many (val 2; the words are PJ-T6's STOPP 0, val 1). Each thing is asked and moved for itself, and the first
refusal stops the rest: its own line where it falls, then one line that
counts what moved (val 3). `drop` and `give` ask every thing before anything
moves, as Evennia does, and `give` stops at the first move the receiver
refuses (PJ-T6's STOPP 0, val 2): the ceiling's sentence is said once. Where a number was given, fewer were found and
every one found moved, that line says so: *all 14 sling bullets*, *the only
sling bullet* (STOPP 1, `_moved_name`) -- to the one who typed the number
alone, and to the room only for a `get` from the floor; the room, and the
one given to, read the bare count (PJ-T6's STOPP 0, val 3, `_counted`): what
someone had is not told. Each reader reads that name, and
the container's, by the name they know it by (PJ-T5b, `_PerReader`): a body
is *your body* to its owner and *the body of ...* to everyone else, where the
contrib named it once, as the taker sees it, for the whole room. `at_get` and `at_drop` run after that line, as in
the contrib, which a pile of coins needs (`CoinPile.at_get`).

CmdInventory builds its own tables since GR-T9: the
contrib's filter is inside its `func` (clothing.py:673), and a held item
must not stand under *carrying* (GR5; GR-T9's STOPP 0, val 1). It builds
them with the contrib's own tools, and a change to the contrib's tables
does not reach it.
"""

from evennia.contrib.game_systems.clothing.clothing import (
    CmdInventory as ClothingCmdInventory,
)
from evennia.contrib.game_systems.containers.containers import CmdContainerGet
from evennia.commands.default.general import CmdDrop as EvenniaCmdDrop
from evennia.commands.default.general import CmdGive as EvenniaCmdGive
from evennia.contrib.game_systems.containers.containers import CmdPut as ContribCmdPut
from evennia.utils import crop, group_objects_by_key_and_desc, make_iter
from evennia.utils.ansi import raw as raw_ansi

from typeclasses.consumables import read_pack
from world import encumbrance, fatigue, gear

# clothing.py:664 -- the contrib's line for an empty inventory, kept word for word.
EMPTY = "You are not carrying or wearing anything."

# The headers, the contrib's two (clothing.py:682, :695) and GR5's between.
CARRYING = "|wYou are carrying:|n"
HOLDING = "|wYou are holding:|n"
WEARING = "You are wearing:|n"
NOTHING = " Nothing."
BOTH_HANDS = "both hands"

# containers.py:211 -- what CmdContainerGet says for any refused move_to.
CONTRIB_REFUSAL = "This can't be picked up."

# containers.py:280 -- what the contrib's CmdPut says when the container's
# at_pre_put_in refuses.
PUT_REFUSAL = "You can't put that there."

# The room's line for a `put`, the contrib's (containers.py:290). A container
# with a `put_line` of its own is read instead.
PUT_LINE = "$You() $conj(put) {name} in {container}."

# PJ-T5's STOPP 0, val 2 -- a typed 0 moves nothing. PJ-T6's STOPP 0, val 1
# -- the line says why, then asks: Evennia's "Get what?" (general.py) asked of
# the number. Held word for word by tests/test_counted_drop_give.py.
GET_NONE = "Zero is nothing to get. Get how many?"
PUT_NONE = "Zero is nothing to put. Put how many?"
DROP_NONE = "Zero is nothing to drop. Drop how many?"
GIVE_NONE = "Zero is nothing to give. Give how many?"


class CmdInventory(ClothingCmdInventory):
    """
    view inventory

    Usage:
      inventory
      inv

    Shows what you carry, what you hold and in which hand, and what you
    wear. The last line is the ENC you carry against your limit (STR+SIZ);
    above the limit you are overloaded. What you hold is carried too.
    """

    def _table(self, objs):
        """The contrib's table for a list of items (clothing.py:674-683)."""
        table = self.styled_table(border="header")
        for key, desc, _ in group_objects_by_key_and_desc(objs, caller=self.caller):
            table.add_row(f"{key}|n", "{}|n".format(crop(raw_ansi(desc or ""), width=50) or ""))
        return str(table) if table.nrows > 0 else NOTHING

    def _holding(self, hands):
        """GR5: each held item once, with its hand; a staff is in both."""
        table = self.styled_table(border="header")
        seen = []
        for hand in gear.HANDS:
            obj = hands[hand]
            if obj is None or obj in seen:
                continue
            seen.append(obj)
            both = hands[gear.RIGHT] == hands[gear.LEFT]
            # Named as the contrib's tables name an item (utils.py:1844).
            table.add_row(
                f"{obj.get_numbered_name(1, self.caller, return_string=True)}|n",
                BOTH_HANDS if both else f"{hand} hand",
            )
        return str(table) if table.nrows > 0 else NOTHING

    def _useless(self):
        """GR22: one line per useless arm, the words `wield` refuses with."""
        return [
            " " + gear.ARM_USELESS.format(hand=hand)
            for hand in gear.HANDS
            if gear.hand_state(self.caller, hand) == gear.USELESS
        ]

    def func(self):
        caller = self.caller
        # The pack is read first (Food Decomposition FO-T6; DKP14): what has
        # ended goes, and what has turned since it was last told of is told
        # once, before the list.
        news = read_pack(caller)
        if news:
            caller.msg("\n".join(news))
        items = caller.contents
        if not items:
            caller.msg("\n".join([EMPTY, *self._useless()]))
        else:
            hands = gear.held(caller)
            in_hand = [obj for obj in hands.values() if obj is not None]
            loose = [obj for obj in items if not obj.db.worn and obj not in in_hand]
            worn = [obj for obj in items if obj.db.worn]
            lines = [
                CARRYING, self._table(loose),
                HOLDING, self._holding(hands), *self._useless(),
                WEARING, self._table(worn),
            ]
            caller.msg(text=("\n".join(lines), {"type": "inventory"}))
        # The ENC line comes last, on an empty inventory too.
        # One read of each number; the band is the reader's rule over them.
        carried = encumbrance.carried_enc(caller)
        limit = encumbrance.enc_limit(caller)
        line = f"Carrying {carried}/{limit} ENC"
        if encumbrance.band(carried, limit) != encumbrance.FREE:
            line += " (overloaded)"
        caller.msg(line)


class CmdGet(CmdContainerGet):
    """
    pick up something

    Usage:
      get [<number>] <obj>
      get [<number>] <obj> from <container>

    Picks up an object from your location or a container and puts it in
    your inventory. With a number, picks up that many of the same thing:
    'get 5 bullet', 'get 5 bullet from sack'; with none, picks up one. What
    you pick up counts toward the ENC you carry, shown by 'inventory': above
    your limit you are overloaded, and you cannot take anything that would
    put you above twice your limit.
    """

    # W2.2 Q3. On a ceiling refusal the hook says "You cannot carry any
    # more." and sets caller.ndb._enc_refused; the contrib then sends
    # CONTRIB_REFUSAL for the same refused move_to. While the flag is set,
    # that one line is dropped here -- every other line passes, and so does
    # the same line after any other refusal. The flag is cleared before and
    # after the contrib's func: ndb is never saved, and a flag that a `give`
    # set on this character earlier must not silence this `get`.

    def parse(self):
        super().parse()
        self.zero = _zero_typed(self)

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        caller.ndb._enc_refused = False
        try:
            self._get()
        finally:
            caller.ndb._enc_refused = False

    def _get(self):
        """The contrib's `func` (containers.py:165), searching stacked."""
        caller = self.caller
        location = caller.location

        if not self.args:
            self.msg("Get what?")
            return
        if self.zero:
            self.msg(GET_NONE)
            return

        if self.rhs:
            location = caller.search(self.rhs)
            if not location:
                return
            if not location.access(caller, "get_from"):
                if location.db.get_from_err_msg:
                    self.msg(location.db.get_from_err_msg)
                else:
                    self.msg("You can't get things from that.")
                return
            if hasattr(location, "before_get_from"):
                location.before_get_from(caller)

        objs = caller.search(self.lhs, location=location, stacked=self.number or 1)
        if not objs:
            return
        # a stacked search answers a list or one object (Evennia issue #3432)
        objs = make_iter(objs)
        if caller in objs:
            self.msg("You can't get yourself.")
            return

        moved = []
        for obj in objs:
            if not obj.access(caller, "get") or not obj.at_pre_get(caller):
                if obj.db.get_err_msg:
                    self.msg(obj.db.get_err_msg)
                else:
                    self.msg("You can't get that.")
                break
            if hasattr(location, "at_pre_get_from") and not location.at_pre_get_from(
                caller, obj
            ):
                self.msg("You can't get that.")
                break
            if not obj.move_to(caller, quiet=True, move_type="get"):
                self.msg(CONTRIB_REFUSAL)
                break
            moved.append(obj)
        if not moved:
            return

        floor = location == caller.location
        name = _counted(moved, len(objs), self.number, caller, room_reads_all=floor)
        if floor:
            caller.location.msg_contents(
                "$You() $conj(pick) up {name}.", from_obj=caller, mapping={"name": name}
            )
        else:
            caller.location.msg_contents(
                "$You() $conj(get) {name} from {container}.",
                from_obj=caller,
                mapping={"name": name, "container": _numbered(location)},
            )
        for obj in moved:
            obj.at_get(caller)

    def msg(self, text=None, to_obj=None, from_obj=None, session=None, **kwargs):
        if text == CONTRIB_REFUSAL and self.caller.ndb._enc_refused:
            return
        super().msg(text=text, to_obj=to_obj, from_obj=from_obj, session=session, **kwargs)


class CmdPut(ContribCmdPut):
    """
    put something in a container

    Usage:
      put [<number>] <obj> in <container>
      put [<number>] <obj> on <container>

    Puts something you carry into a container you carry or one nearby.
    With a number, puts in that many of the same thing: 'put 5 bullet in
    sack'; with none, puts in one. A
    container holds ENC, not a number of things: a sack holds 10, a
    saddlebag 15 and a backpack 20. What is inside still counts toward the
    ENC you carry. A container never goes inside another container.

    Fresh raw meat and fish are hung to dry with 'put meat on rack', on a
    drying rack that stands outdoors. A rack holds six pieces.
    """

    # W4.2 Q2. A project at_pre_put_in that refuses says why and sets
    # caller.ndb._put_refused; the contrib then sends PUT_REFUSAL for the same
    # refusal. While the flag is set, that one line is dropped here -- every
    # other line passes, and so does the same line after a refusal that did
    # not set the flag (the contrib's own ContribContainer). The flag is
    # cleared before and after the contrib's func, as in CmdGet, so a flag
    # left over from anything earlier never silences this `put`.

    def parse(self):
        super().parse()
        self.zero = _zero_typed(self)

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        caller.ndb._put_refused = False
        try:
            self._put()
        finally:
            caller.ndb._put_refused = False

    def _put(self):
        """The contrib's `func` (containers.py:240), searching stacked."""
        caller = self.caller
        if not self.args:
            self.msg("Put what in where?")
            return

        if not self.rhs:
            # the contrib's own road: `put <obj>` is a `drop`, the game's
            _drop(self)
            return
        if self.zero:
            self.msg(PUT_NONE)
            return

        objs = caller.search(
            self.lhs,
            location=caller,
            nofound_string=f"You aren't carrying {self.args}.",
            multimatch_string=f"You carry more than one {self.args}:",
            # every alike thing: the container may choose among them below
            stacked=len(caller.contents) or 1,
        )
        if not objs:
            return
        objs = make_iter(objs)

        container = caller.search(self.rhs)
        if not container:
            return

        if hasattr(container, "put_order"):
            objs = container.put_order(objs)
        objs = objs[:self.number or 1]

        if not container.access(caller, "get_from"):
            if container.db.put_err_msg:
                self.msg(container.db.put_err_msg)
            else:
                self.msg("You can't put things in that.")
            return

        moved = []
        for obj in objs:
            if not obj.at_pre_drop(caller):
                self.msg("You can't put that down.")
                break
            if hasattr(container, "at_pre_put_in") and not container.at_pre_put_in(
                caller, obj
            ):
                self.msg(PUT_REFUSAL)
                break
            if not obj.move_to(container, quiet=True, move_type="drop"):
                self.msg("This couldn't be dropped.")
                break
            moved.append(obj)
        if not moved:
            return

        name = _counted(moved, len(objs), self.number, caller)
        caller.location.msg_contents(
            getattr(container, "put_line", PUT_LINE),
            from_obj=caller,
            mapping={"name": name, "container": _numbered(container)},
        )
        for obj in moved:
            obj.at_drop(caller)

    def msg(self, text=None, to_obj=None, from_obj=None, session=None, **kwargs):
        if text == PUT_REFUSAL and self.caller.ndb._put_refused:
            return
        super().msg(text=text, to_obj=to_obj, from_obj=from_obj, session=session, **kwargs)


def _zero_typed(cmd):
    """
    Whether the number typed was 0 (PJ-T5's STOPP 0, val 2).

    NumberedTargetCommand reads `0 bullet` as `number = 0` and `bullet`
    (`general.py:391`), the same as no number at all. Its own test is asked
    of the words as typed: the first word is a number with more after it.
    `get`, `put`, `drop` and `give` take no switches, so `raw` is those
    words; `give 0 bullet to X` begins with its number as `get` does.
    """
    if cmd.number:
        return False
    first, *rest = (cmd.raw or "").split(maxsplit=1)
    return bool(rest) and first.isdecimal()


def _moved_name(moved, found, number, looker):
    """
    The name in the line that counts what moved (PJ-T5's STOPP 1).

    Evennia's own words, `get_numbered_name` (`objects/objects.py:1677`): *a
    sling bullet*, *five sling bullets*, *14 sling bullets*. Where a number
    was given, fewer were found than it asked for, and every one found moved,
    the line says that this was all there was: *all 14 sling bullets*, *the
    only sling bullet*. Where a refusal stopped the rest, the refusal's own
    line has said why, and the count stands as it is.

    Args:
        moved (list): what moved, in order; not empty.
        found (int): how many the search answered.
        number (int): the number typed; 0 when none was.
        looker (Object): who reads the name.

    Returns:
        str
    """
    count = len(moved)
    if number > found and count == found:
        if count == 1:
            only = moved[0].get_numbered_name(1, looker, return_string=True, no_article=True)
            return f"the only {only}"
        return f"all {moved[0].get_numbered_name(count, looker, return_string=True)}"
    return moved[0].get_numbered_name(count, looker, return_string=True)


def _counted(moved, found, number, actor, room_reads_all=False):
    """
    The name in a line that counts what moved, per reader (PJ-T6's STOPP 0,
    val 3).

    *all* and *the only* (`_moved_name`) answer the number the actor typed, so
    the actor reads them; everyone else reads the bare count, since the word
    would tell them what the actor had. A `get` from the floor is the one
    line the room reads them in too (`room_reads_all`): the floor is a place
    the room sees.

    Args:
        moved (list): what moved, in order; not empty.
        found (int): how many the search answered.
        number (int): the number typed; 0 when none was.
        actor (Object): who typed the command.
        room_reads_all (bool): every reader reads `_moved_name`.

    Returns:
        _PerReader
    """

    def render(looker):
        if room_reads_all or looker == actor:
            return _moved_name(moved, found, number, looker)
        return moved[0].get_numbered_name(len(moved), looker, return_string=True)

    return _PerReader(render)


class CmdDrop(EvenniaCmdDrop):
    """
    drop something

    Usage:
      drop [<number>] <obj>

    Lets you drop something you carry into the place you are in. With a
    number, drops that many of the same thing: 'drop 5 bullet'; with none,
    drops one.
    """

    def parse(self):
        super().parse()
        self.zero = _zero_typed(self)

    def func(self):
        if self.caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        _drop(self)


def _drop(cmd):
    """
    Evennia's `CmdDrop.func` (`general.py:500`), searching stacked (PJ-T6).

    Shared by CmdDrop and by CmdPut with no container. Every thing is asked
    `at_pre_drop` before anything moves, and a refusal cancels all, as in
    Evennia; a move that fails stops the rest. The room's line goes through
    `mapping`, so each reader reads the count as `_counted` gives it and a
    `{` in a name is a letter.

    Args:
        cmd (Command): a command with `number` and `zero` parsed.
    """
    caller = cmd.caller
    if not cmd.args:
        caller.msg("Drop what?")
        return
    if cmd.zero:
        caller.msg(DROP_NONE)
        return

    objs = caller.search(
        cmd.args,
        location=caller,
        nofound_string=f"You aren't carrying {cmd.args}.",
        multimatch_string=f"You carry more than one {cmd.args}:",
        stacked=cmd.number or 1,
    )
    if not objs:
        return
    # a stacked search answers a list or one object (Evennia issue #3432)
    objs = make_iter(objs)

    for obj in objs:
        if not obj.at_pre_drop(caller):
            return

    moved = []
    for obj in objs:
        if not obj.move_to(caller.location, quiet=True, move_type="drop"):
            break
        moved.append(obj)
        obj.at_drop(caller)

    if not moved:
        cmd.msg("That can't be dropped.")
        return
    caller.location.msg_contents(
        "$You() $conj(drop) {name}.",
        from_obj=caller,
        mapping={"name": _counted(moved, len(objs), cmd.number, caller)},
    )


class CmdGive(EvenniaCmdGive):
    """
    give away something to someone

    Usage:
      give [<number>] <inventory obj> <to||=> <target>

    Gives something you carry to someone, placing it among what they carry.
    With a number, gives that many of the same thing: 'give 5 bullet to
    Bob'; with none, gives one. No one can be given more than they can
    carry.
    """

    # PJ-T6's STOPP 0, val 2. Evennia's loop went on past a refused move, so
    # the ceiling's hook (Character.at_pre_object_receive) said its sentence,
    # to both, at every bullet after the first refused. The first refusal now
    # stops the rest; where it was the ceiling's, which sets the receiver's
    # ndb._enc_refused and has told the giver, Evennia's "You could not give
    # that" is not said on top (W2.2 Q3: one refusal, one sentence). The flag
    # is cleared before and after, as in CmdGet.

    def parse(self):
        super().parse()
        self.zero = _zero_typed(self)

    def func(self):
        """Evennia's `CmdGive.func` (`general.py:561`), searching stacked."""
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if not self.args or not self.rhs:
            caller.msg("Usage: give <inventory object> = <target>")
            return
        if self.zero:
            caller.msg(GIVE_NONE)
            return

        to_give = caller.search(
            self.lhs,
            location=caller,
            nofound_string=f"You aren't carrying {self.lhs}.",
            multimatch_string=f"You carry more than one {self.lhs}:",
            stacked=self.number or 1,
        )
        if not to_give:
            return
        target = caller.search(self.rhs)
        if not target:
            return
        to_give = make_iter(to_give)

        singular, plural = to_give[0].get_numbered_name(len(to_give), caller)
        if target == caller:
            caller.msg(f"You keep {plural if len(to_give) > 1 else singular} to yourself.")
            return

        for obj in to_give:
            if not obj.at_pre_give(caller, target):
                return

        target.ndb._enc_refused = False
        moved = []
        try:
            for obj in to_give:
                if not obj.move_to(target, quiet=True, move_type="give"):
                    break
                moved.append(obj)
                obj.at_give(caller, target)
            said = bool(target.ndb._enc_refused)
        finally:
            target.ndb._enc_refused = False

        if not moved:
            if not said:
                caller.msg(f"You could not give that to {target.get_display_name(caller)}.")
            return
        mine = _moved_name(moved, len(to_give), self.number, caller)
        theirs = moved[0].get_numbered_name(len(moved), target, return_string=True)
        caller.msg(f"You give {mine} to {target.get_display_name(caller)}.")
        target.msg(f"{caller.get_display_name(target)} gives you {theirs}.")


class _PerReader:
    """
    A name that each reader of a room's line reads for themselves (PJ-T5b).

    `msg_contents` renders every value of its `mapping` once per receiver, as
    `value.get_display_name(looker=receiver)` (`objects/objects.py:1160`).
    A container's `get_display_name` has no article (*large sack*) where
    `get_numbered_name` has one (*a large sack*), and a body's has its own
    (*your body*, *the body of ...*, `typeclasses/corpse.py:343`); this
    answers whatever `render(looker)` answers, so a line can be rendered by
    `get_numbered_name` per reader. A name passed through `mapping` is never
    read by `format_map` as a field, so a `{` in it is a letter.

    BACKLOG *The room's line for `get ... from` names the container as the
    taker sees it*: the contrib rendered the container once, for the taker,
    and sent that string to the room.
    """

    def __init__(self, render):
        self._render = render

    def get_display_name(self, looker=None, **kwargs):
        return self._render(looker)


def _numbered(obj):
    """`obj` with its article, as each reader names it (PJ-T5b)."""
    return _PerReader(lambda looker: obj.get_numbered_name(1, looker, return_string=True))

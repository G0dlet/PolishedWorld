"""
Coin on the body (Stage 5, slice DL): the pile.

A `CoinPile` is the one object that carries coin outside a character and the
Treasury. Only a death makes one (DL3): it lies in the body, and on the floor
where the body crumbled. It is always taken whole, and becomes wallet when it
is taken.

A pile is taken with `get coins` or `get coins from <body>`, and becomes
wallet in its own `at_get` (DL-T3, F1): `get` is the one road into a
character.

The pile guards itself (DL-T2). It hands its coin to the Treasury before
anything can delete it, whoever deletes it, so that currency is never deleted
by a cleanup that does not know of it (DL1). And it refuses to be moved to
anywhere a pile must not lie (DL7 (3)).

See `docs/PolishedWorld_Coin_Decomposition.md`.
"""

from evennia.objects.objects import DefaultObject
from evennia.utils import logger
from evennia.utils.utils import inherits_from, lazy_property

from typeclasses.objects import ObjectParent
from typeclasses.treasury import resolve_treasury
from world import activity_log
from world.currency import CurrencyHandler, format_copper

PILE_KEY = "coins"
PILE_ALIASES = ("coin", "pile")
PILE_NAME = "pile of coins"
PILE_DESC = "Coins in a loose heap, worn smooth by other hands."
# DLD11: the words `wallet` says to one with no purse.
NO_PURSE = "You have no way to carry coin."
# DLD10: the taker's line, after the command's own *You pick up ...*.
TAKEN = "You count |y{sum}|n into your purse."

# Where a pile may lie (DL7 (3), DLD7): a room, a body or a character -- a
# character only by `get` (DLD9, F1). By
# path and not by import: `typeclasses/corpse.py` will make piles (DL-T5).
# A room is Evennia's `DefaultRoom` and not the game's `Room`, so that no
# room is ever refused -- `clear_contents()` sends a pile to its `home`, or
# to `DEFAULT_HOME`, and a refused move there would leave it in an object
# being deleted. A character is `DefaultCharacter`, as `world/encumbrance.py`
# knows one; a `Creature` is none. A body is the game's `Corpse`, the
# carcass and `PlayerCorpse` alike.
PILE_PLACES = (
    "evennia.objects.objects.DefaultRoom",
    "typeclasses.corpse.Corpse",
)
PILE_TAKER = "evennia.objects.objects.DefaultCharacter"


class CoinPile(ObjectParent, DefaultObject):
    """
    A sum of coin lying somewhere, in a wallet of its own (DL2).

    Named for what it is and never for a denomination (DL5): the key is
    `coins`, the aliases `coin` and `pile`, and it reads *a pile of coins*.
    `get copper` is then always the metal and `get coins` always the money.
    The name never says how much; the sum shows on `look`.

    No `enc` is set: coin weighs nothing (DL6).

    `home` is not set here. `create_object` overwrites a `home` set in
    `at_object_creation` with its own argument, or with
    `settings.DEFAULT_HOME` when none is given (`at_first_save`), so the
    class cannot choose it. Whoever makes a pile passes `home=` the room the
    pile lies in (DLD2), so that a container deleted by any road leaves the
    pile on that floor (`clear_contents`), as a body that crumbles does (DL1).
    """

    default_description = PILE_DESC

    @lazy_property
    def currency(self):
        """
        Wallet handler, the Treasury's form word for word (DL2, S4-2).

        The Attribute is `wallet` because the audit finds holders by that
        Attribute and not by class (`world/economy_log.py`): on any other
        Attribute the pile's coin would be minted and not held. No starting
        value and no `AttributeProperty` (D6): the handler reads `default=0`.
        """
        return CurrencyHandler(self, db_attribute="wallet")

    def at_object_creation(self):
        """
        Give the pile its words (DL5). A key passed to `create_object` wins
        over this one; the makers pass none.
        """
        super().at_object_creation()
        self.key = PILE_KEY
        self.aliases.add(list(PILE_ALIASES))
        # Read by `get` when `at_pre_get` refuses (DLD11); the pile has no
        # `get` lock, so this is the only refusal that shows it.
        self.db.get_err_msg = NO_PURSE

    def get_display_name(self, looker=None, **kwargs):
        """
        *pile of coins*, for every looker and whatever the sum (DLD1).
        Evennia's own `get_numbered_name` puts the article and the plural on
        it: *a pile of coins*, *two piles of coins*.
        """
        return PILE_NAME

    def get_display_desc(self, looker, **kwargs):
        """
        The description, then the sum in a sentence of its own (DLD4).

        The figure is `self.currency.format()`, the `format_copper` that
        `wallet` prints, so a pile and a purse show one sum alike; *Carried*
        is a purse's word and is not used. The sum is here and never in the
        name (DL5). An empty pile reads *They come to nothing.* -- true, and
        it lives only between a taking's transfer and its deletion.
        """
        base = super().get_display_desc(looker, **kwargs)
        return f"{base}\n\nThey come to {self.currency.format()}."

    # --- The guards (DL-T2) -------------------------------------------------

    def at_object_delete(self):
        """
        Hand the coin to the Treasury before the pile can go (DL1, DL4).

        `delete()` asks this hook first and stops on `False`
        (`objects/objects.py:1552`), so the rule *currency is never deleted*
        is held here, by the object, and not by each cleanup that might
        delete it. An empty pile goes as any object does.

        With coin: no Treasury, and the deletion is refused (DL7 (4)) -- the
        pile and its sum stay where they are, still counted by the audit, and
        the server log says why, with `resolve_treasury()`'s problem (DLD6).
        Otherwise the whole sum is moved with `transfer_to()`, then one
        `sweep` line is written, then the parent runs. S4-4's order: the
        line says what has happened, so the transfer comes first; the line
        comes before the deletion because the pile is the actor (DLD8), as
        the body is in `crumble`, and a deleted object's dbref reads
        `#None`. `room` is where the pile lay: a room, or the body when it
        has none (DL8 (4)).

        The parent is `ObjectParent.at_object_delete`, which pushes the web
        panel and must not be skipped.

        Returns:
            bool: True to go ahead; False to refuse the deletion.
        """
        amount = self.currency.value
        if amount:
            treasury, problem = resolve_treasury()
            where = self.location.dbref if self.location else "nowhere"
            if treasury is None:
                logger.log_warn(
                    f"CoinPile {self.dbref} ({amount} copper, in {where}): "
                    f"deletion refused, no Treasury ({problem})."
                )
                return False
            if not self.currency.transfer_to(treasury, amount, reason="sweep"):
                # The whole value was read just now; a wallet that cannot
                # cover it is a bug, not a state of the world.
                logger.log_err(
                    f"CoinPile {self.dbref} ({amount} copper, in {where}): "
                    f"deletion refused, the transfer to the Treasury "
                    f"{treasury.dbref} was refused."
                )
                return False
            activity_log.record("sweep", self, copper=amount, owner=self.db.owner)
        return super().at_object_delete()

    def at_pre_move(self, destination, move_type="move", **kwargs):
        """
        A pile lies in a room or a body, and comes to a character only by
        `get` (DL7 (3), DLD7, DLD9): never into a container, a creature or
        the Treasury, and never given or teleported to anyone. DL3 (*never
        carried, given or put*) is held by the object and not by each
        command: `at_get` makes the pile wallet the moment it arrives.

        `move_to(None)` runs no hooks, so `destination` is never None here.

        Returns:
            bool: whether the move may go ahead.
        """
        if inherits_from(destination, PILE_TAKER):
            allowed = move_type == "get"
        else:
            allowed = any(inherits_from(destination, path) for path in PILE_PLACES)
        if not allowed:
            return False
        return super().at_pre_move(destination, move_type=move_type, **kwargs)

    # --- The taking (DL-T3) -------------------------------------------------

    def at_pre_get(self, getter, **kwargs):
        """
        Refuse a getter with no wallet (DLD11): the same test `transfer_to()`
        makes, so the refusal is exactly the case that would raise in
        `at_get`, after the move, with the pile in a character that cannot
        hold it. `get` then shows `get_err_msg`, *You have no way to carry
        coin.* -- one refusal, one line.

        Returns:
            bool: whether the getter may take the pile.
        """
        if not isinstance(getattr(getter, "currency", None), CurrencyHandler):
            return False
        return super().at_pre_get(getter, **kwargs)

    def at_get(self, getter, **kwargs):
        """
        The pile becomes wallet (DL2, DL3, DLD9): the whole sum moves to the
        getter by `transfer_to()`, the getter is told how much (DLD10), and
        the empty pile is deleted -- DL-T2's guard lets an empty pile go
        with no `sweep`.

        `get` calls this last, after the room's line has read the pile's
        name (`containers.py:213`, `:224`), which is why the pile becomes
        wallet here and not when it arrives (F1). The room's line names no
        sum (DL8 (3)); only the getter sees it.

        A transfer that is refused -- it cannot be, for the whole value just
        read -- leaves the pile with the getter and logs an error: the coin
        is still a pile, guarded, and counted.
        """
        super().at_get(getter, **kwargs)
        amount = self.currency.value
        if amount:
            if not self.currency.transfer_to(getter, amount, reason="get"):
                logger.log_err(
                    f"CoinPile {self.dbref} ({amount} copper): the transfer to "
                    f"{getter.dbref} was refused; the pile stays with it."
                )
                return
            getter.msg(TAKEN.format(sum=format_copper(amount)))
        self.delete()

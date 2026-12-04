"""
Coin on the body (Stage 5, slice DL): the pile.

A `CoinPile` is the one object that carries coin outside a character and the
Treasury. Only a death makes one (DL3): it lies in the body, and on the floor
where the body crumbled. It is always taken whole, and becomes wallet when it
is taken.

See `docs/PolishedWorld_Coin_Decomposition.md`.
"""

from evennia.objects.objects import DefaultObject
from evennia.utils.utils import lazy_property

from typeclasses.objects import ObjectParent
from world.currency import CurrencyHandler

PILE_KEY = "coins"
PILE_ALIASES = ("coin", "pile")
PILE_NAME = "pile of coins"
PILE_DESC = "Coins in a loose heap, worn smooth by other hands."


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

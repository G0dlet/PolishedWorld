"""
Coin on the body (Stage 5, slice DL): the pile.

DL-T1 -- `CoinPile`, an object with a wallet of its own (DL2), named for
what it is and not for a denomination (DL5). Nothing makes a pile in play
yet; these tests make one by hand.

The pile's wallet is the Treasury's form, word for word: a
`CurrencyHandler` on the Attribute `wallet`. The audit finds holders by
that Attribute and not by class (`world/economy_log.py`), so a pile is
counted with no registration anywhere -- which is why the handler's
Attribute is pinned here and nowhere else.
"""

import ast
import pathlib

from django.test import SimpleTestCase
from evennia.objects.objects import DefaultObject
from evennia.utils import create
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.world_commands import CmdRoomLook
from tests.test_currency import LedgerIsolationMixin
from typeclasses.coin import CoinPile
from world import economy_log, room_text

REPO = pathlib.Path(__file__).resolve().parent.parent
PRODUCTION = ("commands", "server", "typeclasses", "web", "world")


class CoinTestBase(LedgerIsolationMixin, EvenniaTest):
    """
    One pile on the floor of `room1`, made with no key so that the class's
    own key stands. LedgerIsolationMixin because these tests mint.
    """

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        self.pile = create.create_object(CoinPile, key=None, location=self.room1)

    def fill(self, amount=500):
        """Mint `amount` to char1 and move it all into the pile (a death's road, DL2)."""
        self.char1.currency.add(amount, source="crypto_exchange")
        self.assertTrue(self.char1.currency.transfer_to(self.pile, amount))


class TestTheWallet(CoinTestBase):
    """DL2: a wallet of its own, behind the handler, filled by transfer only."""

    def test_starts_empty(self):
        self.assertEqual(self.pile.currency.value, 0)

    def test_takes_a_transfer(self):
        self.fill(500)
        self.assertEqual(self.pile.currency.value, 500)
        self.assertEqual(self.char1.currency.value, 0)

    def test_the_audit_counts_a_filled_pile(self):
        # P1. Red before green: against a stub with no `currency` the
        # transfer has no target. Pressured by DLM1 (another Attribute): the
        # pile would hold the sum where the audit does not look, and the
        # audit would read 500 minted and nothing held.
        self.fill(500)
        result = economy_log.audit()
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["held"], 500)
        self.assertEqual(result["delta"], 0)
        self.assertEqual(result["wallet_count"], 2)  # char1 at 0, the pile at 500
        self.assertEqual(self.pile.attributes.get("wallet"), 500)


class TestTheName(CoinTestBase):
    """DL5 and DLD1: *a pile of coins*, never a denomination, never the sum."""

    def test_key_and_aliases(self):
        self.assertEqual(self.pile.key, "coins")
        self.assertIn("coin", self.pile.aliases.all())
        self.assertIn("pile", self.pile.aliases.all())

    def test_no_denomination_among_the_aliases(self):
        # Pressured by DLM2 (an alias `copper`).
        for word in ("copper", "silver", "gold"):
            self.assertNotIn(word, [a.lower() for a in self.pile.aliases.all()])

    def test_found_by_its_words_and_not_by_a_denomination(self):
        metal = create.create_object(DefaultObject, key="copper", location=self.room1)
        for word in ("coins", "coin", "pile"):
            found = self.char1.search(word, location=self.room1, quiet=True)
            self.assertEqual(list(found), [self.pile], word)
        self.assertEqual(
            list(self.char1.search("copper", location=self.room1, quiet=True)), [metal]
        )
        for word in ("silver", "gold"):
            self.assertEqual(list(self.char1.search(word, location=self.room1, quiet=True)), [])

    def test_singular_and_plural(self):
        # DLD1: the display name is the noun phrase; Evennia's own
        # get_numbered_name gives the article and the plural.
        self.assertEqual(self.pile.get_display_name(self.char1), "pile of coins")
        self.assertEqual(
            self.pile.get_numbered_name(1, self.char1, return_string=True), "a pile of coins"
        )
        self.assertEqual(
            self.pile.get_numbered_name(2, self.char1, return_string=True), "two piles of coins"
        )

    def test_the_room_lists_it_as_a_pile_of_coins(self):
        self.assertEqual(room_text.numbered_names([self.pile], self.char1), ["a pile of coins"])

    def test_the_name_does_not_change_with_the_sum(self):
        # Pressured by DLM3 (the sum in the name).
        empty = self.pile.get_display_name(self.char1)
        self.fill(10203)
        self.assertEqual(self.pile.get_display_name(self.char1), empty)
        self.assertEqual(
            self.pile.get_numbered_name(1, self.char1, return_string=True), "a pile of coins"
        )


class TestLook(LedgerIsolationMixin, EvenniaCommandTest):
    """
    DLD4: `look coins` shows the sum in a sentence of its own, under a fixed
    description, in `format_copper`'s form -- the figure `wallet` prints,
    without *Carried*. Through the project's `look`.
    """

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        self.pile = create.create_object(CoinPile, key=None, location=self.room1)
        self.char1.currency.add(10203, source="crypto_exchange")
        self.char1.currency.transfer_to(self.pile, 10203)

    def test_look_shows_the_sum(self):
        out = self.call(CmdRoomLook(), "coins", caller=self.char1)
        self.assertIn("Coins in a loose heap, worn smooth by other hands.", out)
        self.assertIn("They come to 1 Gold, 2 Silver, 3 Copper.", out)

    def test_the_name_line_holds_no_sum(self):
        out = self.call(CmdRoomLook(), "coins", caller=self.char1)
        self.assertEqual(out.splitlines()[0].split("(#")[0].strip(), "pile of coins")

    def test_an_empty_pile_comes_to_nothing(self):
        self.pile.currency.transfer_to(self.char1, 10203)
        out = self.call(CmdRoomLook(), "coins", caller=self.char1)
        self.assertIn("They come to nothing.", out)


# --------------------------------------------------------------------------- census


def _handler_calls(tree):
    """Calls spelled ``CurrencyHandler(...)`` in one parsed module."""
    return sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "CurrencyHandler"
    )


def census():
    """{relative path: call count} over the production packages."""
    found = {}
    for package in PRODUCTION:
        for path in sorted((REPO / package).rglob("*.py")):
            count = _handler_calls(ast.parse(path.read_text(encoding="utf-8")))
            if count:
                found[path.relative_to(REPO).as_posix()] = count
    return found


class TestHandlerCensus(SimpleTestCase):
    """
    D6: every wallet is a `CurrencyHandler` built in a typeclass, three of
    them. By the AST and not by `grep`: `world/currency.py`'s `__repr__`
    spells the name inside an f-string, which is no call. A handler imported
    under another name would hide from it; the import style is
    ``from world.currency import CurrencyHandler``, so the spelling counted
    here is the only one in use.
    """

    def test_three_holders_of_a_wallet(self):
        self.assertEqual(
            census(),
            {
                "typeclasses/characters.py": 1,
                "typeclasses/coin.py": 1,
                "typeclasses/treasury.py": 1,
            },
        )

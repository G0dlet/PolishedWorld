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
from unittest import mock

from django.test import SimpleTestCase, override_settings
from evennia.objects.objects import DefaultObject
from evennia.utils import create
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.inventory_commands import CmdGet
from commands.world_commands import CmdRoomLook
from tests.test_activity_log import ActivityLogMixin
from tests.test_currency import LedgerIsolationMixin
from typeclasses.coin import CoinPile
from typeclasses.corpse import Corpse, PlayerCorpse
from typeclasses.creatures import Creature
from typeclasses.rooms import Room
from typeclasses.treasury import TREASURY_DBREF_SETTING, Treasury
from world import activity_log, activity_report, economy_log, encumbrance, room_text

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


# --------------------------------------------------------------------------- the guards (DL-T2)


class GuardTestBase(ActivityLogMixin, CoinTestBase):
    """
    A Treasury in `room2`, configured, and a fresh ``LOG_DIR`` (DL-T2).
    ActivityLogMixin first, so the override is in place before the pile is
    made.
    """

    def setUp(self):
        super().setUp()
        self.treasury = create.create_object(
            Treasury, key="temple treasury", location=self.room2, home=self.room2
        )
        self.configure_treasury(self.treasury.dbref)

    def configure_treasury(self, dbref):
        override = override_settings(**{TREASURY_DBREF_SETTING: dbref})
        override.enable()
        self.addCleanup(override.disable)


class TestTheSweep(GuardTestBase):
    """DL1, DL4: a pile hands its coin to the Treasury before it is deleted."""

    def test_a_filled_pile_goes_to_the_treasury(self):
        # Red before green (P1c): against DL-T1's class the pile is deleted
        # with its coin, and the audit reads delta -500. Pressured by DLM6
        # (the sum less one).
        self.fill(500)
        self.assertTrue(self.pile.delete())
        self.assertIsNone(self.pile.pk)
        self.assertEqual(self.treasury.currency.value, 500)
        result = economy_log.audit()
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["delta"], 0)

    def test_one_sweep_line(self):
        # DLD5 and DLD8: the pile is the actor, written while it has an id;
        # `copper` is the sum and `owner` the id the death stamps.
        self.fill(500)
        self.pile.db.owner = self.char1.id
        dbref = self.pile.dbref
        self.pile.delete()
        (line,) = self.activity_records("sweep")
        self.assertEqual(line["actor"], [dbref, "coins"])
        self.assertEqual(line["room"], self.room1.dbref)
        self.assertEqual(line["copper"], 500)
        self.assertEqual(line["owner"], self.char1.id)
        self.assertEqual(self.activity_records(), [line])

    def test_a_pile_with_no_owner_writes_none(self):
        # A pile made by staff has no `owner`.
        self.fill(7)
        self.pile.delete()
        self.assertIsNone(self.last_record("sweep")["owner"])

    def test_the_transfer_comes_before_the_line(self):
        # S4-4's order: the line says what has happened. Pressured by DLM5.
        self.fill(500)
        seen = []
        real = activity_log.record

        def spy(kind, actor, **fields):
            seen.append(self.treasury.currency.value)
            return real(kind, actor, **fields)

        with mock.patch("world.activity_log.record", side_effect=spy):
            self.pile.delete()
        self.assertEqual(seen, [500])

    def test_an_empty_pile_leaves_no_line(self):
        self.assertTrue(self.pile.delete())
        self.assertIsNone(self.pile.pk)
        self.assertEqual(self.activity_records(), [])
        self.assertEqual(self.treasury.currency.value, 0)

    def test_the_panel_is_still_pushed(self):
        # The guard leaves by `super()`: ObjectParent pushes the web panel
        # there, and nothing else would (W4.2). Pressured by DLM4b.
        self.fill(500)
        with mock.patch("world.client_state.push_after_removal") as push:
            self.pile.delete()
        push.assert_called_once_with(self.room1)

    def test_in_a_body_with_no_room_the_line_names_the_body(self):
        # DL8 (4): `record` writes the actor's location as `room`, and a
        # pile in a body with no room lies in the body.
        body = create.create_object(Corpse, key="carcass", location=None)
        self.assertTrue(self.pile.move_to(body, quiet=True))
        self.fill(500)
        self.pile.delete()
        self.assertEqual(self.last_record("sweep")["room"], body.dbref)
        self.assertEqual(self.treasury.currency.value, 500)


class TestNoTreasury(ActivityLogMixin, CoinTestBase):
    """DL7 (4) and DLD6: with no Treasury a filled pile cannot be deleted."""

    def setUp(self):
        super().setUp()
        override = override_settings(**{TREASURY_DBREF_SETTING: None})
        override.enable()
        self.addCleanup(override.disable)

    def test_the_deletion_is_refused(self):
        # P2. Pressured by DLM4 (the guard answers True).
        self.fill(500)
        with mock.patch("typeclasses.coin.logger") as log:
            self.assertFalse(self.pile.delete())
        self.assertIsNotNone(self.pile.pk)
        self.assertEqual(self.pile.location, self.room1)
        self.assertEqual(self.pile.currency.value, 500)
        self.assertTrue(economy_log.audit()["ok"])
        self.assertEqual(self.activity_records(), [])
        log.log_warn.assert_called_once()
        message = log.log_warn.call_args[0][0]
        for part in (self.pile.dbref, "500 copper", self.room1.dbref, "unset"):
            self.assertIn(part, message)
        log.log_err.assert_not_called()

    def test_an_empty_pile_needs_no_treasury(self):
        self.assertTrue(self.pile.delete())
        self.assertIsNone(self.pile.pk)


class TestTheTransferRefused(GuardTestBase):
    """DLD6's second case: a refused transfer refuses the deletion."""

    def test_the_deletion_is_refused_and_logged_as_an_error(self):
        self.fill(500)
        with mock.patch.object(self.pile.currency, "transfer_to", return_value=False), \
                mock.patch("typeclasses.coin.logger") as log:
            self.assertFalse(self.pile.delete())
        self.assertIsNotNone(self.pile.pk)
        self.assertEqual(self.pile.currency.value, 500)
        self.assertEqual(self.treasury.currency.value, 0)
        self.assertEqual(self.activity_records(), [])
        log.log_err.assert_called_once()
        log.log_warn.assert_not_called()


class TestADeletedContainer(GuardTestBase):
    """
    P3 and DLD2: a deleted container sends the pile to its `home`
    (`clear_contents`, a teleport), with its sum, and nothing is swept.
    """

    def assertGoesHome(self, container):
        pile = create.create_object(CoinPile, key=None, location=container, home=self.room1)
        self.char1.currency.add(500, source="crypto_exchange")
        self.assertTrue(self.char1.currency.transfer_to(pile, 500))
        container.delete()
        self.assertEqual(pile.location, self.room1)
        self.assertEqual(pile.currency.value, 500)
        self.assertEqual(self.treasury.currency.value, 0)
        self.assertEqual(self.activity_records("sweep"), [])

    def test_a_box(self):
        self.assertGoesHome(create.create_object(DefaultObject, key="box", location=self.room1))

    def test_a_body(self):
        self.assertGoesHome(create.create_object(Corpse, key="carcass", location=self.room1))


class TestWhereAPileMayLie(CoinTestBase):
    """
    DL7 (3) and DLD7: a room, a body or a character, and nothing else. A
    room is any `DefaultRoom`, so `clear_contents` is never refused.
    Pressured by DLM7 (any destination).
    """

    def assertMoves(self, destination, move_type="move"):
        self.assertTrue(self.pile.move_to(destination, quiet=True, move_type=move_type))
        self.assertEqual(self.pile.location, destination)

    def assertRefused(self, destination):
        self.assertFalse(self.pile.move_to(destination, quiet=True))
        self.assertEqual(self.pile.location, self.room1)

    def test_into_an_evennia_room(self):
        self.assertMoves(self.room2)

    def test_into_a_game_room(self):
        self.assertMoves(create.create_object(Room, key="DL-T2 room"))

    def test_teleported_into_a_room(self):
        # The road `clear_contents` takes.
        self.assertMoves(self.room2, move_type="teleport")

    def test_into_a_carcass(self):
        self.assertMoves(create.create_object(Corpse, key="carcass", location=self.room1))

    def test_into_a_player_body(self):
        self.assertMoves(create.create_object(PlayerCorpse, key="corpse", location=self.room1))

    def test_into_a_character_by_get(self):
        # DL-T3 made it narrower (F1, DLD9): by `get` only; TestOnlyByGet
        # holds the refusals.
        self.assertMoves(self.char1, move_type="get")

    def test_not_into_a_container(self):
        self.assertRefused(create.create_object(DefaultObject, key="box", location=self.room1))

    def test_not_into_a_creature(self):
        self.assertRefused(create.create_object(Creature, key="testbeast", location=self.room1))

    def test_not_into_the_treasury(self):
        self.assertRefused(
            create.create_object(Treasury, key="temple treasury", location=self.room2)
        )


class TestTheSweepKind(SimpleTestCase):
    """DL4: `sweep` is a kind, in the log and in the report's copy. DLM8."""

    def test_both_kinds_hold_sweep(self):
        self.assertIn("sweep", activity_log.KINDS)
        self.assertIn("sweep", activity_report.KINDS)


# --------------------------------------------------------------------------- the taking (DL-T3)


class TakingTestBase(ActivityLogMixin, LedgerIsolationMixin, EvenniaCommandTest):
    """
    `get` through the project's command, with `char1` as the taker and a
    wallet at 0. The coin is minted to `char2` and moved into the pile, as a
    death will (DL-T4). No Treasury: an empty pile needs none (DL-T2).
    """

    character_typeclass = "typeclasses.characters.Character"

    def pile_in(self, location, amount=10203):
        pile = create.create_object(CoinPile, key=None, location=location, home=self.room1)
        self.char2.currency.add(amount, source="crypto_exchange")
        self.assertTrue(self.char2.currency.transfer_to(pile, amount))
        return pile

    def body(self, owner):
        body = create.create_object(
            PlayerCorpse, key="corpse", aliases=["body"], location=self.room1
        )
        body.db.owner = owner.id
        return body


class TestTheTaking(TakingTestBase):
    """DL2, DL3, DLD9, DLD10: a pile taken becomes wallet and is gone."""

    def test_from_the_floor(self):
        # Pressured by DLM9 (the pile not deleted).
        pile = self.pile_in(self.room1)
        out = self.call(CmdGet(), "coins")
        self.assertIn("You pick up a pile of coins.", out)
        self.assertIn("You count 1 Gold, 2 Silver, 3 Copper into your purse.", out)
        self.assertEqual(self.char1.currency.value, 10203)
        self.assertIsNone(pile.pk)
        self.assertTrue(economy_log.audit()["ok"])
        self.assertEqual(self.activity_records("sweep"), [])

    def test_from_the_owners_body(self):
        # DL7 (1): the owner passes the body's lock inside the grace.
        body = self.body(self.char1)
        pile = self.pile_in(body, 7)
        out = self.call(CmdGet(), "coins from body")
        self.assertIn("You count 7 Copper into your purse.", out)
        self.assertEqual(self.char1.currency.value, 7)
        self.assertIsNone(pile.pk)
        self.assertEqual(list(body.contents), [])

    def test_a_stranger_inside_the_grace_is_refused_by_the_body(self):
        # DL7 (1): no lock of its own; the body's lock and line.
        body = self.body(self.char2)
        pile = self.pile_in(body, 7)
        out = self.call(CmdGet(), "coins from body")
        self.assertIn("That body's belongings are still its owner's to reclaim.", out)
        self.assertNotIn("purse", out)
        self.assertEqual(pile.location, body)
        self.assertEqual(self.char1.currency.value, 0)

    def test_the_room_sees_no_sum(self):
        # DL8 (3). Pressured by DLM10 (the count line sent to the room).
        self.pile_in(self.room1)
        with mock.patch.object(self.char2, "msg") as heard:
            self.call(CmdGet(), "coins")
        said = " ".join(str(c) for c in heard.call_args_list)
        self.assertIn("picks up a pile of coins", said)
        for word in ("Gold", "Silver", "Copper", "purse"):
            self.assertNotIn(word, said)


class TestCoinWeighsNothing(TakingTestBase):
    """DL6: the weight reader never counts a pile (P4). Pressured by DLM11."""

    def load(self, enc, light=19):
        if enc:
            heavy = create.create_object(DefaultObject, key="load", location=self.char1)
            heavy.db.enc = enc
        for i in range(light):
            create.create_object(DefaultObject, key=f"bead{i}", location=self.char1)

    def test_an_overloaded_taker_is_not_refused(self):
        # P4. Red before green: against DL-T2's code the pile is the
        # twentieth light thing, one ENC over the ceiling, and refused.
        ceiling = encumbrance.OVERLOAD_FACTOR * encumbrance.enc_limit(self.char1)
        self.load(ceiling)
        self.assertEqual(encumbrance.carried_enc(self.char1), ceiling)
        pile = self.pile_in(self.room1)
        out = self.call(CmdGet(), "coins")
        self.assertNotIn("You cannot carry any more.", out)
        self.assertEqual(self.char1.currency.value, 10203)
        self.assertIsNone(pile.pk)

    def test_a_pile_carried_weighs_nothing(self):
        self.load(0)
        before = encumbrance.carried_enc(self.char1)
        floor = create.create_object(CoinPile, key=None, location=self.room1)
        self.assertEqual(encumbrance.enc_after_receiving(self.char1, floor), before)
        create.create_object(CoinPile, key=None, location=self.char1)
        self.assertEqual(encumbrance.carried_enc(self.char1), before)


class TestOnlyByGet(TakingTestBase):
    """DLD9, F1: `get` is the one road into a character. Pressured by DLM12."""

    def test_not_given_teleported_or_moved_into_a_character(self):
        pile = self.pile_in(self.room1)
        for move_type in ("give", "teleport", "move"):
            self.assertFalse(pile.move_to(self.char1, quiet=True, move_type=move_type), move_type)
            self.assertEqual(pile.location, self.room1)


class TestNoPurse(TakingTestBase):
    """DLD11: a getter with no wallet is refused, with one line."""

    def test_refused_with_the_wallet_line(self):
        from evennia.objects.objects import DefaultCharacter

        plain = create.create_object(DefaultCharacter, key="plain", location=self.room1)
        # `get` asks the body first (NI-T6); in play only a Character types it.
        plain.refuse_if_collapsed = lambda line: False
        pile = self.pile_in(self.room1, 7)
        out = self.call(CmdGet(), "coins", caller=plain)
        self.assertIn("You have no way to carry coin.", out)
        self.assertNotIn("You can't get that.", out)
        self.assertEqual(pile.location, self.room1)
        self.assertEqual(pile.currency.value, 7)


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


# ---------------------------------------------------------------------------
# DL-T4 -- a death fills a pile (Coin Decomposition §7; DLD12-DLD15)
# ---------------------------------------------------------------------------

from commands.currency_commands import CmdWallet  # noqa: E402
from world import death_contract  # noqa: E402

COIN_PILE = "typeclasses.coin.CoinPile"


class DeathTestBase(ActivityLogMixin, LedgerIsolationMixin, EvenniaTest):
    """
    `char1` dies in `room1` through `at_character_death()`, the one road
    (H7.1). LedgerIsolationMixin because these tests mint; no Treasury, which
    an empty pile does not need (DL-T2).
    """

    character_typeclass = "typeclasses.characters.Character"

    def die(self, amount=10203):
        if amount:
            self.char1.currency.add(amount, source="crypto_exchange")
        with mock.patch.object(self.char1, "msg") as heard:
            self.char1.at_character_death()
        self.heard = [str(c.args[0]) for c in heard.call_args_list if c.args]

    def bodies(self):
        return [o for o in self.room1.contents if isinstance(o, PlayerCorpse)]

    def piles(self, where):
        return [o for o in where.contents if isinstance(o, CoinPile)]


class TestADeathFillsAPile(DeathTestBase):
    """DL2, DLD12: the whole wallet goes into the body as one pile."""

    def test_the_body_holds_the_sum_and_the_wallet_is_empty(self):
        # The red test. Pressured by DLM13 (the sum less one).
        self.die()
        (body,) = self.bodies()
        (pile,) = self.piles(body)
        self.assertEqual(pile.currency.value, 10203)
        self.assertEqual(self.char1.currency.value, 0)
        self.assertEqual(pile.db.owner, self.char1.id)
        self.assertEqual(pile.home, self.room1)
        self.assertEqual(pile.key, "coins")
        self.assertTrue(economy_log.audit()["ok"])
        self.assertEqual(self.activity_records("sweep"), [])

    def test_an_empty_wallet_leaves_no_pile_and_logs_nothing(self):
        # Pressured by DLM14 (a pile made for an empty wallet): the pile it
        # makes cannot be filled with 0, and the failure is logged at every
        # death of a character with no coin.
        with mock.patch("typeclasses.characters.logger") as log:
            self.die(amount=0)
        (body,) = self.bodies()
        self.assertEqual(self.piles(body), [])
        self.assertFalse(log.log_trace.called, log.mock_calls)
        self.assertFalse(log.log_err.called, log.mock_calls)

    def test_no_room_no_body_and_the_wallet_stays(self):
        self.char1.location = None  # assignment runs no move hook
        self.die()
        self.assertEqual(self.char1.currency.value, 10203)
        self.assertEqual(self.bodies(), [])
        self.assertEqual(self.piles(self.room1), [])
        self.assertTrue(any("still with you" in line for line in self.heard), self.heard)

    def test_a_body_deleted_by_another_road_leaves_the_pile_on_its_floor(self):
        # Rev 2 (DLD2): `home` is the body's room, and `clear_contents` sends
        # the pile there.
        self.die()
        (body,) = self.bodies()
        (pile,) = self.piles(body)
        body.delete()
        self.assertEqual(pile.location, self.room1)
        self.assertEqual(pile.currency.value, 10203)

    def test_the_death_line_is_the_same_with_coin(self):
        # DLD14: no word of the line changes for a death with coin.
        self.die()
        lines = [line for line in self.heard if "You have died." in line]
        self.assertEqual(lines, [death_contract.death_message(self.room1)])


class TestADeathKeepsTheCoinOnAFailure(DeathTestBase):
    """DL7 (5), DLD12: every failure leaves the wallet, and the death goes on."""

    def assert_the_death_went_on(self):
        self.assertTrue(any("You have died." in line for line in self.heard), self.heard)
        self.assertEqual(len(self.bodies()), 1)
        self.assertFalse(self.char1.ndb._dying)

    def assert_the_coin_stayed(self):
        self.assertEqual(self.char1.currency.value, 10203)
        self.assertEqual(self.piles(self.bodies()[0]), [])
        self.assertTrue(economy_log.audit()["ok"])

    def test_a_pile_that_cannot_be_made(self):
        from typeclasses import characters

        real = characters.create_object

        def spawn(typeclass, *args, **kwargs):
            if typeclass == COIN_PILE:
                raise RuntimeError("no pile")
            return real(typeclass, *args, **kwargs)

        with mock.patch("typeclasses.characters.create_object", side_effect=spawn), \
                mock.patch("typeclasses.characters.logger") as log:
            self.die()
        self.assert_the_death_went_on()
        self.assert_the_coin_stayed()
        self.assertTrue(
            any("CoinPile spawn failed" in str(c) for c in log.log_trace.call_args_list),
            log.mock_calls,
        )

    def test_a_transfer_that_raises(self):
        # Pressured by DLM15 (the failure not caught).
        with mock.patch(
            "world.currency.CurrencyHandler.transfer_to", side_effect=RuntimeError("boom")
        ), mock.patch("typeclasses.characters.logger") as log:
            self.die()
        self.assert_the_death_went_on()
        self.assert_the_coin_stayed()
        self.assertTrue(log.log_trace.called, log.mock_calls)

    def test_a_transfer_refused_is_logged_as_an_error(self):
        with mock.patch(
            "world.currency.CurrencyHandler.transfer_to", return_value=False
        ), mock.patch("typeclasses.characters.logger") as log:
            self.die()
        self.assert_the_death_went_on()
        self.assert_the_coin_stayed()
        self.assertTrue(
            any("10203 copper" in str(c) for c in log.log_err.call_args_list),
            log.mock_calls,
        )


class TestTheWordsSayTheCoinGoes(SimpleTestCase):
    """DLD13, DLD15: `help death` and `wallet`'s help."""

    def test_help_death(self):
        text = death_contract.help_text()
        self.assertNotIn("Coin in your purse stays with you.", text)
        self.assertIn(
            "goes into it. So does the coin in your purse, as a pile of coins. "
            "You return to life at your respawn point with an empty purse.",
            text,
        )
        self.assertIn(
            "|wget <item> from corpse|n, and |wget coins from corpse|n for your coin.",
            text,
        )

    def test_wallet_help(self):
        doc = " ".join(CmdWallet.__doc__.split())
        self.assertNotIn("whoever finds them first", doc)
        self.assertIn(
            "If you die it goes into your body with everything else, yours to "
            "take back first and anyone's after. See |whelp death|n.",
            doc,
        )

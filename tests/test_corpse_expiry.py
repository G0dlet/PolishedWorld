"""
Corpse expiry: one writer, three triggers (BACKLOG Rev 43, feature/janitor).

`Corpse.crumble()` is the single writer (P-2) for expiry. Look
(`PlayerCorpse.return_appearance`), harvest (`CmdHarvest` step 4) and a player
entering the room (`Room.at_object_receive`) decide nothing themselves beyond
`is_expired`; they call `crumble()` and do nothing else.

Each class pressures one bug:

- TestCrumbleIsTheSingleWriter -- deleting the body before its contents have
  left it. That is the bug harvest had: `DefaultObject.delete()` teleports
  contents to their `home`, which announces itself in the home room, so the
  loot must reach the floor (DL1) before the carcass goes, and the home line
  is asserted absent. Also the double-delete crash on a stale reference.
- TestEveryPathReachesCrumble -- a call site that keeps its own deletion or
  its own message, i.e. a second writer creeping back in.
- TestHarvestLeavesPlayerLoot -- the observed in-game bug's road, unmocked,
  with the same expressions as the in-game protocol; since slice DL the loot
  is left on the floor, not destroyed.
- TestCrumbleLeavesWhatItHeld -- DL1, DLD16-DLD18: the items and a pile reach
  the room, a stranger takes the pile, each caller leaves the contents, a body
  with no room sweeps its pile, a refused move goes home and is never deleted.
- TestRoomSweep -- the lazy sweep: expired corpses only, puppeted arrivals
  only, and wired into `move_to` for real.
- TestSweepMethod -- `Room.sweep_expired_corpses()` called directly, as any
  non-hook caller does: its count must be crumbles that happened, not
  candidates seen, because callers and in-game protocols read it as a receipt.

The ids are captured before deletion and checked with
`ObjectDB.objects.filter(id=...).exists()`. Asserting `location == home` (or
its absence) would be the wrong receipt: a relocated item also stops being
inside the corpse.
"""

from contextlib import contextmanager
from unittest import mock

from evennia import create_object
from evennia.objects.models import ObjectDB
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.hunting_commands import CmdHarvest
from typeclasses.corpse import Corpse
from tests.test_activity_log import ActivityLogMixin
from world import decay

CHARACTER = "typeclasses.characters.Character"
ROOM = "typeclasses.rooms.Room"
CORPSE = "typeclasses.corpse.Corpse"
PLAYER_CORPSE = "typeclasses.corpse.PlayerCorpse"
OBJECT = "typeclasses.objects.Object"


@contextmanager
def captured_messages(obj):
    """
    Collect everything `obj.msg()` receives inside the block.

    Same swap-and-restore as `tests/test_work_command.py` and as
    `EvenniaCommandTestMixin.call()` performs on its receivers.
    """
    seen = []
    original = obj.msg

    def collect(text="", *args, **kwargs):
        seen.append(str(text))

    obj.msg = collect
    try:
        yield seen
    finally:
        obj.msg = original


def exists(obj_id):
    """The receipt used in-game too: is this id still in the database?"""
    return ObjectDB.objects.filter(id=obj_id).exists()


class _CorpseFixture:
    """Shared builders. Mixed into the Evennia base classes below."""

    character_typeclass = CHARACTER
    room_typeclass = ROOM

    def make_corpse(self, key, typeclass=PLAYER_CORPSE, expired=True, location=None):
        corpse = create_object(typeclass, key=key, location=location or self.room1)
        if expired:
            # Same expression as the in-game protocol.
            decay.age_by(corpse, 1000)
        # Precondition receipt: without it, a "nothing happened" assertion
        # could pass because the corpse was never expired to begin with.
        self.assertEqual(corpse.is_expired, expired)
        return corpse

    def make_ring(self, corpse, home):
        return create_object(OBJECT, key="janitorring", location=corpse, home=home)


class TestCrumbleIsTheSingleWriter(_CorpseFixture, EvenniaTest):
    """`crumble()` itself: leave the loot on the floor, not at its home; say it once; never crash twice."""

    def test_contents_are_left_in_the_room(self):
        # DL1. Pressured by DLM16 (an item still deleted).
        corpse = self.make_corpse("janitorcorpse")
        ring = self.make_ring(corpse, home=self.room2)
        corpse_id, ring_id = corpse.id, ring.id

        self.assertTrue(corpse.crumble())

        self.assertTrue(exists(ring_id))
        self.assertFalse(exists(corpse_id))
        self.assertTrue(ObjectDB.objects.filter(id=ring_id, db_location=self.room1).exists())
        self.assertFalse(ObjectDB.objects.filter(db_location=self.room2, db_key="janitorring").exists())

    def test_loot_never_passes_through_its_home(self):
        # The in-game symptom on c49b19f was a line in the item's home room:
        # "janitorring arrives to Limbo from janitorcorpse." Deleting the body
        # first teleports the contents home (clear_contents) *before* the loop
        # deletes them, so the final database looks clean while the move -- and
        # its arrival announcement and receive hooks -- still happened.
        corpse = self.make_corpse("janitorcorpse")
        self.make_ring(corpse, home=self.room2)
        self.char2.move_to(self.room2, quiet=True)

        with captured_messages(self.char2) as seen:
            corpse.crumble()

        self.assertFalse(any("arrives" in m for m in seen), seen)
        self.assertTrue(ObjectDB.objects.filter(db_location=self.room1, db_key="janitorring").exists())

    def test_room_hears_one_line_with_the_held_clause(self):
        corpse = self.make_corpse("janitorcorpse")
        self.make_ring(corpse, home=self.room1)

        with captured_messages(self.char1) as seen:
            corpse.crumble()

        lines = [m for m in seen if "crumbles to dust" in m]
        self.assertEqual(len(lines), 1)
        # The whole line, held inside the captured (text, kwargs) tuple.
        self.assertIn(
            "|xThe janitorcorpse finally crumbles to dust, and what it held lies where it fell.|n",
            lines[0],
        )

    def test_an_empty_corpse_claims_nothing_was_left(self):
        # DL8 (2), DLD17. Pressured by DLM18 (the clause for an empty body).
        corpse = self.make_corpse("deercorpse", typeclass=CORPSE)

        with captured_messages(self.char1) as seen:
            corpse.crumble()

        lines = [m for m in seen if "crumbles to dust" in m]
        self.assertEqual(len(lines), 1)
        self.assertIn("|xThe deercorpse finally crumbles to dust.|n", lines[0])

    def test_a_second_call_on_a_stale_reference_is_a_quiet_noop(self):
        corpse = self.make_corpse("janitorcorpse")

        self.assertTrue(corpse.crumble())
        # Same Python instance (the idmapper hands every caller this object).
        # Without the pk guard this raises ObjectDoesNotExist.
        self.assertFalse(corpse.crumble())


class TestEveryPathReachesCrumble(_CorpseFixture, EvenniaCommandTest):
    """
    With `crumble()` mocked, each trigger must call it exactly once and leave
    the corpse in the database. A call site that also deletes, or also speaks,
    shows up as a missing corpse or a leftover line.
    """

    def setUp(self):
        super().setUp()
        self.corpse = self.make_corpse("janitorcorpse")
        patcher = mock.patch.object(Corpse, "crumble", autospec=True, return_value=True)
        self.crumble = patcher.start()
        self.addCleanup(patcher.stop)

    def assert_only_crumble_acted(self):
        self.crumble.assert_called_once_with(self.corpse)
        self.assertTrue(exists(self.corpse.id))

    def test_look(self):
        self.corpse.return_appearance(self.char1)
        self.assert_only_crumble_acted()

    def test_harvest(self):
        output = self.call(CmdHarvest(), "janitorcorpse")
        self.assert_only_crumble_acted()
        self.assertNotIn("rotted", output)
        self.assertNotIn("crumbles", output)

    def test_room_entry(self):
        self.room1.at_object_receive(self.char1, self.room2)
        self.assert_only_crumble_acted()


class TestHarvestLeavesPlayerLoot(_CorpseFixture, EvenniaCommandTest):
    """The bug seen in-game on c49b19f: harvest teleported the loot home. Since DL it is left on the floor."""

    def test_harvesting_an_expired_player_corpse_leaves_what_it_held(self):
        corpse = self.make_corpse("janitorcorpse")
        ring = self.make_ring(corpse, home=self.room1)
        ring_id = ring.id

        output = self.call(CmdHarvest(), "janitorcorpse")

        self.assertIn("crumbles to dust", output)
        # Identical to in-game protocol step 4.
        self.assertEqual(
            (
                ObjectDB.objects.filter(id=ring_id).exists(),
                ObjectDB.objects.filter(id=ring_id, db_location=self.room1).exists(),
            ),
            (True, True),
        )


class TestRoomSweep(_CorpseFixture, EvenniaTest):
    """`Room.at_object_receive`: the lazy sweep on player arrival."""

    def setUp(self):
        super().setUp()
        # Precondition: the fixture's char1 is puppeted. If not, every
        # "player arrives" test below would exercise the early return.
        self.assertTrue(self.char1.has_account)

    def test_player_entry_sweeps_expired_and_spares_fresh(self):
        expired = self.make_corpse("oldcorpse", expired=True)
        fresh = self.make_corpse("newcorpse", expired=False)
        expired_id = expired.id

        self.room1.at_object_receive(self.char1, self.room2)

        # The receipt that the hook ran: its expired sibling is gone.
        self.assertFalse(exists(expired_id))
        self.assertTrue(exists(fresh.id))
        self.assertEqual(fresh.location, self.room1)

    def test_every_expired_corpse_goes_in_one_entry(self):
        ids = [self.make_corpse(f"oldcorpse{n}").id for n in range(3)]

        self.room1.at_object_receive(self.char1, self.room2)

        self.assertEqual([exists(i) for i in ids], [False, False, False])

    def test_creature_corpses_are_swept_too(self):
        corpse_id = self.make_corpse("deercorpse", typeclass=CORPSE).id

        self.room1.at_object_receive(self.char1, self.room2)

        self.assertFalse(exists(corpse_id))

    def test_an_item_arriving_does_not_sweep(self):
        corpse_id = self.make_corpse("oldcorpse").id

        # The shape of a delete cascade: an unpuppeted object teleported home.
        self.room1.at_object_receive(self.obj1, self.room2, move_type="teleport")
        self.assertTrue(exists(corpse_id))

        # Positive twin, same corpse: proves it was sweepable all along.
        self.room1.at_object_receive(self.char1, self.room2)
        self.assertFalse(exists(corpse_id))

    def test_walking_in_runs_the_sweep(self):
        self.char1.move_to(self.room2, quiet=True)
        corpse_id = self.make_corpse("oldcorpse").id

        with captured_messages(self.char1) as seen:
            self.char1.move_to(self.room1)

        self.assertFalse(exists(corpse_id))
        # The arriving player sees the line (decision 3B).
        self.assertTrue(any("crumbles to dust" in m for m in seen))


class TestSweepMethod(_CorpseFixture, EvenniaTest):
    """`Room.sweep_expired_corpses()`: the one home of the sweep loop."""

    def test_count_is_expired_corpses_only(self):
        ids = [self.make_corpse(f"oldcorpse{n}").id for n in range(2)]
        fresh = self.make_corpse("newcorpse", expired=False)

        swept = self.room1.sweep_expired_corpses()

        self.assertEqual(swept, 2)
        self.assertEqual([exists(i) for i in ids], [False, False])
        self.assertTrue(exists(fresh.id))

    def test_nothing_to_sweep_returns_zero(self):
        fresh = self.make_corpse("newcorpse", expired=False)

        swept = self.room1.sweep_expired_corpses()

        self.assertEqual(swept, 0)
        # Independent receipt that the loop saw a candidate and spared it.
        self.assertEqual(fresh.location, self.room1)

    def test_count_follows_crumble_not_candidates(self):
        corpse = self.make_corpse("oldcorpse")

        # A crumble that reports it did nothing must not be counted.
        with mock.patch.object(Corpse, "crumble", return_value=False) as crumble:
            swept = self.room1.sweep_expired_corpses()

        crumble.assert_called_once()
        self.assertEqual(swept, 0)
        self.assertTrue(exists(corpse.id))


class TestCrumbleIsLogged(ActivityLogMixin, _CorpseFixture, EvenniaTest):
    """
    Launch Minimum L2.2: a crumble writes one line, the corpse as its own
    actor, naming what it left in the room and what was lost for want of one
    (DLD18). Written before the carcass is
    deleted, so the dbref is real and the room is known; a repeated crumble is
    a no-op and writes nothing more.
    """

    def test_a_crumble_writes_the_corpse_and_what_it_held(self):
        corpse = self.make_corpse("logcorpse")
        self.make_ring(corpse, home=self.room2)
        corpse.db.owner = self.char1.id
        ref = corpse.dbref
        self.assertTrue(corpse.crumble())
        (entry,) = self.activity_records("crumble")
        self.assertEqual(
            (entry["actor"], entry["room"], entry["owner"], entry["left"], entry["lost"]),
            ([ref, "logcorpse"], self.room1.dbref, self.char1.id, ["janitorring"], []),
        )

    def test_a_second_crumble_writes_nothing_more(self):
        corpse = self.make_corpse("logcorpse", typeclass=CORPSE)
        self.assertTrue(corpse.crumble())
        self.assertFalse(corpse.crumble())
        (entry,) = self.activity_records("crumble")
        self.assertEqual((entry["owner"], entry["left"], entry["lost"]), (None, [], []))


# ---------------------------------------------------------------------------
# Coin Decomposition DL-T5 -- the body leaves what it held (DL1, DLD16-DLD19)
# ---------------------------------------------------------------------------

from django.test import SimpleTestCase, override_settings  # noqa: E402

from commands.inventory_commands import CmdGet  # noqa: E402
from tests.test_currency import LedgerIsolationMixin  # noqa: E402
from typeclasses.coin import CoinPile  # noqa: E402
from typeclasses.treasury import TREASURY_DBREF_SETTING, Treasury  # noqa: E402
from world import death_contract, economy_log  # noqa: E402


class TestCrumbleLeavesWhatItHeld(
    ActivityLogMixin, LedgerIsolationMixin, _CorpseFixture, EvenniaCommandTest
):
    """
    A player's body, owned by `char2`, holding a ring and a pile of 10203
    copper (minted to `char2` and moved in, as a death does). `char1` is a
    stranger. No Treasury unless a test makes one.
    """

    def setUp(self):
        super().setUp()
        self.corpse = self.make_corpse("janitorcorpse")
        self.corpse.db.owner = self.char2.id
        self.ring = self.make_ring(self.corpse, home=self.room2)
        self.pile = create_object(CoinPile, location=self.corpse, home=self.room1)
        self.char2.currency.add(10203, source="crypto_exchange")
        self.assertTrue(self.char2.currency.transfer_to(self.pile, 10203))

    def entry(self):
        (entry,) = self.activity_records("crumble")
        return entry

    def assert_both_on_the_floor(self):
        self.assertEqual(self.ring.location, self.room1)
        self.assertEqual(self.pile.location, self.room1)
        self.assertTrue(exists(self.ring.id))
        self.assertTrue(exists(self.pile.id))
        self.assertFalse(exists(self.corpse.id))

    def test_the_item_and_the_pile_lie_in_the_room(self):
        # DL1, DLD16, DLD18. Pressured by DLM16 and DLM17 (the pile deleted).
        self.assertTrue(self.corpse.crumble())
        self.assert_both_on_the_floor()
        self.assertEqual(self.pile.currency.value, 10203)
        self.assertTrue(economy_log.audit()["ok"])
        self.assertEqual(self.activity_records("sweep"), [])
        self.assertEqual(
            (sorted(self.entry()["left"]), self.entry()["lost"]),
            (["coins", "janitorring"], []),
        )

    def test_a_stranger_takes_the_pile_from_the_floor(self):
        # DL7 (2): no grace on the floor.
        self.corpse.crumble()
        out = self.call(CmdGet(), "coins", caller=self.char1)
        self.assertIn("You count 1 Gold, 2 Silver, 3 Copper into your purse.", out)
        self.assertEqual(self.char1.currency.value, 10203)

    def test_look_leaves_the_contents(self):
        self.corpse.return_appearance(self.char1)
        self.assert_both_on_the_floor()

    def test_harvest_leaves_the_contents(self):
        self.call(CmdHarvest(), "janitorcorpse", caller=self.char1)
        self.assert_both_on_the_floor()

    def test_a_player_arriving_leaves_the_contents(self):
        self.room1.at_object_receive(self.char1, self.room2)
        self.assert_both_on_the_floor()

    def test_a_body_with_no_room_sweeps_the_pile(self):
        # DL8 (4), DLD18. Pressured by DLM19 (the pile not swept).
        treasury = create_object(Treasury, key="treasury", location=self.room1, home=self.room1)
        pile_id = self.pile.id
        self.corpse.location = None  # assignment runs no move hook
        with override_settings(**{TREASURY_DBREF_SETTING: treasury.dbref}):
            self.assertTrue(self.corpse.crumble())
        self.assertFalse(exists(self.ring.id))
        self.assertFalse(exists(pile_id))
        self.assertEqual(treasury.currency.value, 10203)
        self.assertEqual(len(self.activity_records("sweep")), 1)
        self.assertEqual((self.entry()["left"], self.entry()["lost"]), ([], ["janitorring"]))
        self.assertTrue(economy_log.audit()["ok"])

    def test_no_room_and_no_treasury_send_the_pile_home(self):
        # The guard refuses (DL7 (4)); the carcass's delete sends the pile home.
        self.corpse.location = None
        with override_settings(**{TREASURY_DBREF_SETTING: None}):
            self.assertTrue(self.corpse.crumble())
        self.assertEqual(self.pile.location, self.room1)
        self.assertEqual(self.pile.currency.value, 10203)
        self.assertEqual(self.entry()["lost"], ["janitorring"])
        self.assertTrue(economy_log.audit()["ok"])

    def test_a_refused_move_goes_home_and_is_not_deleted(self):
        # DLD16 (3).
        real = self.ring.move_to

        def refuse_the_floor(destination, *args, **kwargs):
            if destination == self.room1:
                return False
            return real(destination, *args, **kwargs)

        with mock.patch.object(self.ring, "move_to", side_effect=refuse_the_floor), \
                mock.patch("typeclasses.corpse.logger") as log:
            self.corpse.crumble()
        self.assertEqual(self.ring.location, self.room2)
        self.assertEqual(self.entry()["left"], ["coins"])
        self.assertTrue(
            any("janitorring" in str(c) for c in log.log_err.call_args_list), log.mock_calls
        )


class TestHelpDeathSaysWhatIsLeft(SimpleTestCase):
    """DLD19: `help death`'s crumbling sentence."""

    def test_the_sentence(self):
        text = death_contract.help_text()
        self.assertIn(
            "Then it crumbles, and whatever is still inside lies where it fell, "
            "for anyone to take.",
            text,
        )
        self.assertNotIn("is lost", text)

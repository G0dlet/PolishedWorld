"""
`get` and `put` take a number (Projectiles Decomposition PJ-T5, PJD10).

The game's `CmdGet` and `CmdPut` search with Evennia's `stacked`: a number
moves that many identical things, no number moves one, and things that are
not identical under one word give the list as before. "Identical" is the
engine's: every match has the first match's key (`get_stacked_results`,
`objects/objects.py:656`), so a stack of bullets of unlike quality, or two
piles of coins with unlike sums, is one stack (PJ-T5's STOPP 0, val 1).

`0` moves nothing and asks how many (val 2), saying why since PJ-T6
(*Zero is nothing to get.*). A number larger than what was found moves all
of it and the taker's line says so, *all 14 sling bullets* (STOPP 1); since
PJ-T6's STOPP 0 (val 3) the room reads *all* only for a `get` from the floor,
and the bare count from a container and into one. Each thing is asked and moved
for itself, in the containers contrib's order, and the first refusal stops
the rest: its line comes where it falls, then the line that counts what
moved (val 3). The ceiling's refusal keeps its one sentence (W2.2 Q3), and
a container's refusal keeps its own (W4.2 Q2).

Bullets and the sack are the game's prototypes (`sling_bullet`, `sack`), as
the probe has them (`tools/sim/probe_pj_stack.py`).
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils import create
from evennia.utils.test_resources import EvenniaCommandTest

from commands.inventory_commands import (
    CONTRIB_REFUSAL,
    GET_NONE,
    PUT_NONE,
    CmdGet,
    CmdPut,
)
from tests.test_coin import TakingTestBase
from typeclasses.coin import CoinPile

CHARACTER = "typeclasses.characters.Character"
OBJ = "typeclasses.objects.Object"
PLAYER_CORPSE = "typeclasses.corpse.PlayerCorpse"
BULLET = "sling bullet"
CEILING = "You cannot carry any more."
FULL = "The large sack is full."
GRACE = "That body's belongings are still its owner's to reclaim."
STUCK = "It is wedged in the floorboards."


class _Bullets:
    """Twenty of the game's bullets, and the counts a test reads."""

    character_typeclass = CHARACTER

    def bullets(self, where, n=20):
        made = spawn(*(["sling_bullet"] * n))
        for obj in made:
            obj.location = where
        return made

    def count(self, where, key=BULLET):
        return sum(1 for obj in where.contents if obj.key == key)

    def lines(self, cmd, args, **kwargs):
        return self.call(cmd, args, **kwargs).splitlines()

    def sack(self, where):
        sack = spawn("sack")[0]
        sack.location = where
        return sack

    def stones(self, where, n=5, enc=1):
        made = []
        for _ in range(n):
            stone = create.create_object(OBJ, key="stone", location=where)
            stone.db.enc = enc
            made.append(stone)
        return made


class TestGetFromTheFloor(_Bullets, EvenniaCommandTest):
    """Twenty on a floor: no number, 5, 25, 0."""

    def setUp(self):
        super().setUp()
        self.bullets(self.room1)

    def test_no_number_takes_one(self):
        # Red: a list of twenty. Pressured by PJM22 (none taken as all).
        self.assertEqual(self.lines(CmdGet(), "bullet"), ["You pick up a sling bullet."])
        self.assertEqual(self.count(self.char1), 1)
        self.assertEqual(self.count(self.room1), 19)

    def test_five(self):
        # Red: a list of twenty. Pressured by PJM21 (the number ignored).
        self.assertEqual(self.lines(CmdGet(), "5 bullet"), ["You pick up five sling bullets."])
        self.assertEqual(self.count(self.char1), 5)
        self.assertEqual(self.count(self.room1), 15)

    def test_five_by_the_plural(self):
        # The plural is an alias since PJ-T4 (PJD10 (3)).
        self.assertEqual(self.lines(CmdGet(), "5 bullets"), ["You pick up five sling bullets."])
        self.assertEqual(self.count(self.char1), 5)

    def test_more_than_there_are_takes_them_all_and_says_so(self):
        # STOPP 1. Evennia writes a count in words up to twelve
        # (`threshold=12`, objects.py:1715) and in digits after.
        self.assertEqual(
            self.lines(CmdGet(), "25 bullet"), ["You pick up all 20 sling bullets."]
        )
        self.assertEqual(self.count(self.char1), 20)
        self.assertEqual(self.count(self.room1), 0)

    def test_exactly_as_many_as_there_are_says_no_all(self):
        self.assertEqual(self.lines(CmdGet(), "20 bullet"), ["You pick up 20 sling bullets."])
        self.assertEqual(self.count(self.room1), 0)

    def test_the_room_hears_all_too(self):
        with mock.patch.object(self.char2, "msg") as heard:
            self.call(CmdGet(), "25 bullet")
        said = " ".join(str(c) for c in heard.call_args_list)
        self.assertIn("picks up all 20 sling bullets", said)

    def test_zero_moves_nothing(self):
        # STOPP 0, val 2.
        self.assertEqual(self.lines(CmdGet(), "0 bullet"), [GET_NONE])
        self.assertEqual(self.count(self.char1), 0)
        self.assertEqual(self.count(self.room1), 20)

    def test_the_only_one(self):
        for obj in list(self.room1.contents):
            if obj.key == BULLET:
                obj.delete()
        self.bullets(self.room1, 1)
        self.assertEqual(
            self.lines(CmdGet(), "5 bullet"), ["You pick up the only sling bullet."]
        )
        self.assertEqual(self.count(self.char1), 1)

    def test_a_numbered_one_still_takes_that_one(self):
        self.assertEqual(self.lines(CmdGet(), "2-bullet"), ["You pick up a sling bullet."])
        self.assertEqual(self.count(self.char1), 1)

    def test_the_room_hears_the_count(self):
        with mock.patch.object(self.char2, "msg") as heard:
            self.call(CmdGet(), "5 bullet")
        said = " ".join(str(c) for c in heard.call_args_list)
        self.assertIn("picks up five sling bullets", said)


class TestGetFromAContainer(_Bullets, EvenniaCommandTest):
    """From a sack, and from a body inside its grace."""

    def setUp(self):
        super().setUp()
        self.bag = self.sack(self.char1)
        self.bullets(self.bag, 10)
        self.bullets(self.room1, 3)

    def test_no_number_takes_one(self):
        self.assertEqual(
            self.lines(CmdGet(), "bullet from sack"),
            ["You get a sling bullet from a large sack."],
        )
        self.assertEqual(self.count(self.char1), 1)
        self.assertEqual(self.count(self.bag), 9)

    def test_five_from_the_sack_and_none_from_the_floor(self):
        # Pressured by PJM26 (`get ... from` searching the room).
        self.assertEqual(
            self.lines(CmdGet(), "5 bullet from sack"),
            ["You get five sling bullets from a large sack."],
        )
        self.assertEqual(self.count(self.char1), 5)
        self.assertEqual(self.count(self.bag), 5)
        self.assertEqual(self.count(self.room1), 3)

    def test_more_than_the_sack_holds(self):
        self.assertEqual(
            self.lines(CmdGet(), "25 bullet from sack"),
            ["You get all ten sling bullets from a large sack."],
        )
        self.assertEqual(self.count(self.bag), 0)
        self.assertEqual(self.count(self.room1), 3)

    def test_zero_moves_nothing(self):
        self.assertEqual(self.lines(CmdGet(), "0 bullet from sack"), [GET_NONE])
        self.assertEqual(self.count(self.bag), 10)

    def _body(self, owner):
        body = create.create_object(
            PLAYER_CORPSE, key="corpse", aliases=["body"], location=self.room1
        )
        body.db.owner = owner.id
        self.bullets(body, 10)
        self.assertTrue(body.grace_active)   # receipt: inside the grace
        return body

    def test_the_owner_takes_from_the_body_inside_the_grace(self):
        body = self._body(self.char1)
        self.assertEqual(
            self.lines(CmdGet(), "5 bullet from body"),
            ["You get five sling bullets from your body."],
        )
        self.assertEqual(self.count(body), 5)

    def test_a_stranger_is_refused_once(self):
        body = self._body(self.char2)
        self.assertEqual(self.lines(CmdGet(), "5 bullet from body"), [GRACE])
        self.assertEqual(self.count(body), 10)


class TestUnlikeThings(_Bullets, EvenniaCommandTest):
    """Two keys under one word give the list, with or without a number."""

    def setUp(self):
        super().setUp()
        self.rusty = create.create_object(
            OBJ, key="rusty bullet", aliases=["bullet"], location=self.room1
        )

    def test_get_lists_and_takes_nothing(self):
        self.bullets(self.room1, 5)
        for args in ("bullet", "3 bullet"):
            out = self.call(CmdGet(), args)
            self.assertIn("More than one match for 'bullet'", out)
            self.assertEqual(self.count(self.char1), 0, args)
            self.assertEqual(self.rusty.location, self.room1, args)

    def test_put_lists_and_moves_nothing(self):
        # Pressured by PJM25 (`put` stacking unlike things).
        self.rusty.location = self.char1
        self.bullets(self.char1, 3)
        bag = self.sack(self.char1)
        for args in ("bullet in sack", "3 bullet in sack"):
            out = self.call(CmdPut(), args)
            self.assertIn("You carry more than one", out)
            self.assertEqual(self.count(bag), 0, args)
            self.assertEqual(self.rusty.location, self.char1, args)


class TestUnlikeQualityIsOneStack(_Bullets, EvenniaCommandTest):
    """The engine compares the key only (STOPP 0, val 1)."""

    def test_bullets_of_unlike_quality_stack(self):
        made = self.bullets(self.room1, 4)
        for bullet, quality in zip(made, (25, 50, 100, 105)):
            bullet.db.quality = quality
        self.assertEqual(self.lines(CmdGet(), "4 bullet"), ["You pick up four sling bullets."])
        self.assertEqual(self.count(self.char1), 4)


class TestTwoPilesOfCoins(TakingTestBase):
    """Two bodies that crumble in one room leave two piles (DL3); both are coins."""

    def test_no_number_takes_one_pile(self):
        first = self.pile_in(self.room1, 7)
        second = self.pile_in(self.room1, 30)
        out = self.call(CmdGet(), "coins")
        self.assertIn("You pick up a pile of coins.", out)
        taken = self.char1.currency.value
        self.assertIn(taken, (7, 30))
        left = second if taken == 7 else first
        self.assertEqual(left.location, self.room1)
        self.assertEqual(left.currency.value, 37 - taken)

    def test_two_takes_both(self):
        self.pile_in(self.room1, 7)
        self.pile_in(self.room1, 30)
        out = self.call(CmdGet(), "2 coins")
        self.assertIn("You pick up two piles of coins.", out)
        self.assertEqual(self.char1.currency.value, 37)
        self.assertEqual([o for o in self.room1.contents if isinstance(o, CoinPile)], [])


class TestARefusalInTheMiddleOfAStack(_Bullets, EvenniaCommandTest):
    """The first refusal stops the rest; its line comes first, then the count."""

    def test_an_items_lock_at_the_third_of_five(self):
        # Pressured by PJM23 (a lock asked of the first of a stack alone).
        made = self.bullets(self.room1, 5)
        order = self.char1.search("bullet", location=self.room1, stacked=5)
        self.assertEqual(list(order), made)   # receipt: the search's order
        made[2].locks.add("get:false()")
        made[2].db.get_err_msg = STUCK
        self.assertEqual(
            self.lines(CmdGet(), "5 bullet"), [STUCK, "You pick up two sling bullets."]
        )
        self.assertEqual(self.count(self.char1), 2)
        self.assertEqual(made[2].location, self.room1)

    def test_the_ceiling_at_the_third_of_five(self):
        # Pressured by PJM24 (the ceiling's refusal said five times).
        load = create.create_object(OBJ, key="load", location=self.char1)
        load.db.enc = 38   # the ceiling is 40 at a limit of 20
        made = self.stones(self.room1)
        self.assertEqual(
            self.lines(CmdGet(), "5 stone"), [CEILING, "You pick up two stones."]
        )
        self.assertEqual([s.location for s in made].count(self.char1), 2)
        self.assertNotIn(CONTRIB_REFUSAL, self.call(CmdGet(), "stone"))
        self.assertFalse(self.char1.ndb._enc_refused)

    def test_a_refusal_with_more_asked_than_found_says_no_all(self):
        # Five found, nine asked, two moved: the ceiling says why, not `all`.
        load = create.create_object(OBJ, key="load", location=self.char1)
        load.db.enc = 38
        self.stones(self.room1)
        self.assertEqual(
            self.lines(CmdGet(), "9 stone"), [CEILING, "You pick up two stones."]
        )

    def test_the_ceiling_at_the_first_says_one_sentence(self):
        load = create.create_object(OBJ, key="load", location=self.char1)
        load.db.enc = 40
        self.stones(self.room1)
        self.assertEqual(self.lines(CmdGet(), "5 stone"), [CEILING])

    def test_another_refusal_keeps_the_contrib_line_once(self):
        made = self.stones(self.room1, enc=0)
        with mock.patch.object(type(made[0]), "at_pre_move", return_value=False):
            self.assertEqual(self.lines(CmdGet(), "5 stone"), [CONTRIB_REFUSAL])
        self.assertEqual(self.count(self.room1, "stone"), 5)

    def test_a_full_sack_at_the_fourth_of_five(self):
        bag = self.sack(self.char1)
        self.stones(self.char1, enc=3)   # three fit in 10 ENC, the fourth does not
        self.assertEqual(
            self.lines(CmdPut(), "5 stone in sack"),
            [FULL, "You put three stones in a large sack."],
        )
        self.assertEqual(self.count(bag, "stone"), 3)
        self.assertFalse(self.char1.ndb._put_refused)


class TestPutANumber(_Bullets, EvenniaCommandTest):
    """`put` into a carried sack: no number, 5, 0."""

    def setUp(self):
        super().setUp()
        self.bullets(self.char1)
        self.bag = self.sack(self.char1)

    def test_no_number_puts_one(self):
        self.assertEqual(
            self.lines(CmdPut(), "bullet in sack"),
            ["You put a sling bullet in a large sack."],
        )
        self.assertEqual(self.count(self.bag), 1)
        self.assertEqual(self.count(self.char1), 19)

    def test_five(self):
        self.assertEqual(
            self.lines(CmdPut(), "5 bullet in sack"),
            ["You put five sling bullets in a large sack."],
        )
        self.assertEqual(self.count(self.bag), 5)

    def test_more_than_you_carry(self):
        self.assertEqual(
            self.lines(CmdPut(), "25 bullet in sack"),
            ["You put all 20 sling bullets in a large sack."],
        )
        self.assertEqual(self.count(self.bag), 20)

    def test_zero_moves_nothing(self):
        self.assertEqual(self.lines(CmdPut(), "0 bullet in sack"), [PUT_NONE])
        self.assertEqual(self.count(self.bag), 0)

    def test_and_back_out(self):
        self.call(CmdPut(), "5 bullet in sack")
        self.call(CmdGet(), "bullet from sack")
        self.assertEqual(self.count(self.bag), 4)
        self.assertEqual(self.count(self.char1), 16)


class TestTheRoomReadsEachNameAsItself(_Bullets, EvenniaCommandTest):
    """
    PJ-T5b: each reader reads the container, and what moved, by the name
    they know it by (BACKLOG *The room's line for `get … from` names the
    container as the taker sees it*). A body is *your body* to its owner and
    *the body of …* to everyone else; a sack keeps its article for all.
    """

    def heard(self, cmd, args, reader):
        with mock.patch.object(reader, "msg") as heard:
            self.call(cmd, args)
        return " ".join(str(c.kwargs.get("text", c.args)) for c in heard.call_args_list)

    def _body(self, owner):
        body = create.create_object(
            PLAYER_CORPSE, key="corpse", aliases=["body"], location=self.room1
        )
        body.db.owner = owner.id
        self.bullets(body, 3)
        return body

    def test_the_owner_takes_and_the_room_reads_the_body_of(self):
        # Red: the room read *from your body*.
        body = self._body(self.char1)
        self.assertEqual(
            self.lines(CmdGet(), "bullet from body"),
            ["You get a sling bullet from your body."],
        )
        self.bullets(body, 1)
        said = self.heard(CmdGet(), "bullet from body", self.char2)
        self.assertIn(f"from {body.get_display_name(self.char2)}.", said)
        self.assertIn("from the body of", said)
        self.assertNotIn("your body", said)

    def test_another_takes_and_the_owner_reads_your_body(self):
        body = self._body(self.char2)
        body.locks.add("get_from:all()")   # as when the grace is over
        said = self.heard(CmdGet(), "bullet from body", self.char2)
        self.assertIn("gets a sling bullet from your body.", said)
        out = self.call(CmdGet(), "bullet from body")
        self.assertIn(f"You get a sling bullet from {body.get_display_name(self.char1)}.", out)

    def test_a_sack_keeps_its_article_for_everyone(self):
        bag = self.sack(self.char1)
        self.bullets(bag, 6)
        said = self.heard(CmdGet(), "5 bullet from sack", self.char2)
        self.assertIn("gets five sling bullets from a large sack.", said)
        said = self.heard(CmdPut(), "5 bullet in sack", self.char2)
        self.assertIn("puts five sling bullets in a large sack.", said)

    def test_the_room_reads_all_and_the_count(self):
        self.bullets(self.room1, 3)
        said = self.heard(CmdGet(), "5 bullet", self.char2)
        self.assertIn("picks up all three sling bullets.", said)

    def test_a_brace_in_a_name_is_read_as_a_name(self):
        # Red: the name was pasted into the text `format_map` reads.
        for n in range(2):
            create.create_object(OBJ, key="odd {x} stone", aliases=["odd"], location=self.room1)
        self.assertEqual(self.lines(CmdGet(), "odd"), ["You pick up an odd {x} stone."])
        said = self.heard(CmdGet(), "odd", self.char2)
        self.assertIn("picks up an odd {x} stone.", said)


class TestWhoReadsAll(_Bullets, EvenniaCommandTest):
    """
    PJ-T6's STOPP 0, val 3: *all* and *the only* are read by the one who
    typed the number alone, and by the room only for a `get` from the floor.
    From a container, and into one, the room reads the bare count.
    """

    def heard(self, cmd, args, reader):
        with mock.patch.object(reader, "msg") as heard:
            self.call(cmd, args)
        return " ".join(str(c.kwargs.get("text", c.args)) for c in heard.call_args_list)

    def test_from_a_carried_sack(self):
        bag = self.sack(self.char1)
        self.bullets(bag, 3)
        said = self.heard(CmdGet(), "5 bullet from sack", self.char2)
        self.assertIn("gets three sling bullets from a large sack.", said)
        self.assertNotIn("all", said)

    def test_from_a_body_on_the_floor(self):
        body = create.create_object(
            PLAYER_CORPSE, key="corpse", aliases=["body"], location=self.room1
        )
        body.db.owner = self.char1.id
        self.bullets(body, 1)
        self.assertEqual(
            self.lines(CmdGet(), "5 bullet from body"),
            ["You get the only sling bullet from your body."],
        )
        self.bullets(body, 3)
        said = self.heard(CmdGet(), "5 bullet from body", self.char2)
        self.assertIn("gets three sling bullets from the body of", said)
        self.assertNotIn("all", said)

    def test_into_a_sack(self):
        self.sack(self.char1)
        self.bullets(self.char1, 3)
        said = self.heard(CmdPut(), "5 bullet in sack", self.char2)
        self.assertIn("puts three sling bullets in a large sack.", said)
        self.assertNotIn("all", said)
        self.bullets(self.char1, 3)
        self.assertEqual(
            self.lines(CmdPut(), "5 bullet in sack"),
            ["You put all three sling bullets in a large sack."],
        )

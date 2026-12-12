"""
`drop` and `give` take one of many (Projectiles Decomposition PJ-T6, PJD10 (2)).

The game's `CmdDrop` and `CmdGive` search with Evennia's `stacked`, as `get`
and `put` have since PJ-T5: a number moves that many identical things, no
number moves one, and things that are not identical under one word give the
list as before. Evennia's own searched with `stacked=self.number`, so no
number, and a typed `0`, gave a list of twenty (§4).

PJ-T6's STOPP 0 (Adam, 2026-12-09): a typed `0` moves nothing and says why,
in all four commands (val 1). A refusal by the receiver's ceiling stops the
rest of a `give`, its sentence said once (val 2). *all* and *the only* are
read by the one who typed the number alone; the room, and the one given to,
read the bare count -- except a `get` from the floor, where the room reads
*all* too (val 3; tests/test_counted_get_put.py holds `get` and `put`).

Bullets are the game's prototype (`sling_bullet`), the sling the game's
(`sling`), as the probe has them (`tools/sim/probe_pj_stack.py`).
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils import create
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest

from commands.default_cmdsets import CharacterCmdSet
from commands.inventory_commands import (
    DROP_NONE,
    GET_NONE,
    GIVE_NONE,
    PUT_NONE,
    CmdDrop,
    CmdGive,
    CmdPut,
)
from tests.test_counted_get_put import BULLET, CEILING, OBJ, _Bullets
from world import encumbrance, gear


class _Heard(_Bullets):
    def heard(self, cmd, args, reader, **kwargs):
        with mock.patch.object(reader, "msg") as heard:
            self.call(cmd, args, **kwargs)
        return " ".join(str(c.kwargs.get("text", c.args)) for c in heard.call_args_list)

    def leave(self, where, n):
        """Delete bullets in `where` until `n` are left."""
        for obj in [o for o in where.contents if o.key == BULLET][n:]:
            obj.delete()


class TestTheWords(EvenniaCommandTest):
    """PJ-T6's STOPP 0, val 1: the words a typed 0 reads, in all four."""

    def test_zero_says_why_and_asks(self):
        self.assertEqual(GET_NONE, "Zero is nothing to get. Get how many?")
        self.assertEqual(PUT_NONE, "Zero is nothing to put. Put how many?")
        self.assertEqual(DROP_NONE, "Zero is nothing to drop. Drop how many?")
        self.assertEqual(GIVE_NONE, "Zero is nothing to give. Give how many?")


class TestDrop(_Heard, EvenniaCommandTest):
    """Twenty carried: no number, 5, 25, 0."""

    def setUp(self):
        super().setUp()
        self.bullets(self.char1)

    def test_no_number_drops_one(self):
        # Red: a list of twenty. Pressured by PJM27 (no number read as all).
        self.assertEqual(self.lines(CmdDrop(), "bullet"), ["You drop a sling bullet."])
        self.assertEqual(self.count(self.char1), 19)
        self.assertEqual(self.count(self.room1), 1)

    def test_five(self):
        self.assertEqual(self.lines(CmdDrop(), "5 bullet"), ["You drop five sling bullets."])
        self.assertEqual(self.count(self.room1), 5)

    def test_five_by_the_plural(self):
        self.assertEqual(self.lines(CmdDrop(), "5 bullets"), ["You drop five sling bullets."])
        self.assertEqual(self.count(self.room1), 5)

    def test_more_than_you_carry_drops_them_all_and_says_so(self):
        self.assertEqual(
            self.lines(CmdDrop(), "25 bullet"), ["You drop all 20 sling bullets."]
        )
        self.assertEqual(self.count(self.char1), 0)

    def test_the_room_reads_the_bare_count(self):
        # Val 3: the room is not told it was all the dropper had.
        said = self.heard(CmdDrop(), "25 bullet", self.char2)
        self.assertIn("drops 20 sling bullets.", said)
        self.assertNotIn("all", said)

    def test_the_only_one(self):
        self.leave(self.char1, 1)
        self.assertEqual(
            self.lines(CmdDrop(), "5 bullet"), ["You drop the only sling bullet."]
        )
        self.bullets(self.char1, 1)
        said = self.heard(CmdDrop(), "5 bullet", self.char2)
        self.assertIn("drops a sling bullet.", said)
        self.assertNotIn("only", said)

    def test_zero_moves_nothing(self):
        # Red: a list of twenty.
        self.assertEqual(self.lines(CmdDrop(), "0 bullet"), [DROP_NONE])
        self.assertEqual(self.count(self.char1), 20)

    def test_a_numbered_one_still_drops_that_one(self):
        self.assertEqual(self.lines(CmdDrop(), "2-bullet"), ["You drop a sling bullet."])
        self.assertEqual(self.count(self.room1), 1)

    def test_unlike_things_under_one_word_list(self):
        # Pressured by PJM28 (unlike things stacked).
        create.create_object(OBJ, key="lead bullet", aliases=["bullet"], location=self.char1)
        for args in ("bullet", "5 bullet"):
            out = self.lines(CmdDrop(), args)
            self.assertEqual(out[0], "You carry more than one bullet:")
        self.assertEqual(self.count(self.char1), 20)
        self.assertEqual(self.count(self.room1), 0)

    def test_put_with_no_container_drops_one(self):
        # `put <obj>` is the game's `drop`, as it was Evennia's.
        self.assertEqual(self.lines(CmdPut(), "bullet"), ["You drop a sling bullet."])
        self.assertEqual(self.lines(CmdPut(), "0 bullet"), [DROP_NONE])
        self.assertEqual(self.count(self.room1), 1)

    def test_a_brace_in_a_name_is_read_as_a_name(self):
        # Red: Evennia's line pasted the name into the text `format_map` reads.
        create.create_object(OBJ, key="odd {x} stone", aliases=["odd"], location=self.char1)
        self.assertEqual(self.lines(CmdDrop(), "odd"), ["You drop an odd {x} stone."])
        create.create_object(OBJ, key="odd {x} stone", aliases=["odd"], location=self.char1)
        said = self.heard(CmdDrop(), "odd", self.char2)
        self.assertIn("drops an odd {x} stone.", said)


class TestDropBesideAHeldSling(_Heard, EvenniaCommandTest):
    """A held sling and its bullets, and a worn robe, as today."""

    def setUp(self):
        super().setUp()
        self.sling = spawn("sling")[0]
        self.sling.location = self.char1
        gear.hold(self.char1, self.sling)
        self.bullets(self.char1)

    def held(self):
        return [o for o in gear.held(self.char1).values() if o]

    def test_bullets_leave_the_sling_in_hand(self):
        # Pressured by PJM30 (a held launcher dropped with its bullets).
        for args in ("bullet", "5 bullet", "25 bullet"):
            self.call(CmdDrop(), args)
        self.assertEqual(self.count(self.char1), 0)
        self.assertEqual(self.sling.location, self.char1)
        self.assertEqual(self.held(), [self.sling])

    def test_five_by_the_launchers_word_drops_the_sling_alone(self):
        # `sling` is the sling's key and no alias of a bullet's, and Evennia's
        # search takes an exact match before a partial one.
        self.assertEqual(self.lines(CmdDrop(), "5 sling"), ["You drop the only sling."])
        self.assertEqual(self.sling.location, self.room1)
        self.assertEqual(self.count(self.char1), 20)

    def test_the_sling_by_its_name_is_dropped_as_today(self):
        self.assertEqual(self.lines(CmdDrop(), "sling"), ["You drop a sling."])
        self.assertEqual(self.sling.location, self.room1)
        self.assertEqual(self.held(), [])
        self.assertEqual(self.count(self.char1), 20)

    def test_a_worn_robe_is_dropped_and_no_longer_worn(self):
        robe = spawn("robe")[0]
        robe.location = self.char1
        robe.wear(self.char1, True, quiet=True)
        self.call(CmdDrop(), "robe")
        self.assertEqual(robe.location, self.room1)
        self.assertFalse(robe.db.worn)


class TestGive(_Heard, EvenniaCommandTest):
    """Twenty carried, given to another: no number, 5, 25, 0."""

    def setUp(self):
        super().setUp()
        self.bullets(self.char1)
        self.to = strip_ansi(self.char2.get_display_name(self.char1))

    def test_no_number_gives_one(self):
        # Red: a list of twenty.
        self.assertEqual(
            self.lines(CmdGive(), "bullet to Char2"), [f"You give a sling bullet to {self.to}."]
        )
        self.assertEqual(self.count(self.char1), 19)
        self.assertEqual(self.count(self.char2), 1)

    def test_five(self):
        self.assertEqual(
            self.lines(CmdGive(), "5 bullet = Char2"), [f"You give five sling bullets to {self.to}."]
        )
        self.assertEqual(self.count(self.char2), 5)

    def test_more_than_you_carry_says_all_to_you_alone(self):
        self.assertEqual(
            self.lines(CmdGive(), "25 bullet to Char2"),
            [f"You give all 20 sling bullets to {self.to}."],
        )
        self.bullets(self.char1, 3)
        said = self.heard(CmdGive(), "5 bullet to Char2", self.char2)
        self.assertIn("gives you three sling bullets.", said)
        self.assertNotIn("all", said)

    def test_zero_moves_nothing(self):
        # Red: a list of twenty.
        self.assertEqual(self.lines(CmdGive(), "0 bullet to Char2"), [GIVE_NONE])
        self.assertEqual(self.lines(CmdGive(), "0 bullet = Char2"), [GIVE_NONE])
        self.assertEqual(self.count(self.char2), 0)

    def test_unlike_things_under_one_word_list(self):
        create.create_object(OBJ, key="lead bullet", aliases=["bullet"], location=self.char1)
        out = self.lines(CmdGive(), "bullet to Char2")
        self.assertEqual(out[0], "You carry more than one bullet:")
        self.assertEqual(self.count(self.char2), 0)

    def test_one_that_may_not_be_given_stops_all(self):
        # Evennia's: every thing is asked before anything moves.
        third = [o for o in self.char1.contents if o.key == BULLET][2]
        with mock.patch.object(third, "at_pre_give", return_value=False):
            self.call(CmdGive(), "5 bullet to Char2")
        self.assertEqual(self.count(self.char2), 0)


class TestGiveAtTheCeiling(_Heard, EvenniaCommandTest):
    """Val 2: the receiver's ceiling stops the rest, its sentence said once."""

    def setUp(self):
        super().setUp()
        self.bullets(self.char1, 10)
        rock = create.create_object(OBJ, key="rock", location=self.char2)
        rock.db.enc = encumbrance.OVERLOAD_FACTOR * encumbrance.enc_limit(self.char2)
        self.to = strip_ansi(self.char2.get_display_name(self.char1))
        self.full = f"{self.to} cannot carry any more."

    def small(self, n):
        for i in range(n):
            create.create_object(OBJ, key=f"pebble{i}", location=self.char2)

    def test_the_ceiling_at_the_second_of_five(self):
        # Red: the ceiling's two sentences four times over.
        # Pressured by PJM29 (`give` left on Evennia's).
        self.small(18)   # the nineteenth small thing is free, the twentieth 1 ENC
        with mock.patch.object(self.char2, "msg") as heard:
            out = self.lines(CmdGive(), "5 bullet to Char2")
        self.assertEqual(out, [self.full, f"You give a sling bullet to {self.to}."])
        told = [c.args[0] if c.args else c.kwargs.get("text") for c in heard.call_args_list]
        self.assertEqual(told.count(CEILING), 1)
        self.assertEqual(self.count(self.char2), 1)
        self.assertEqual(self.count(self.char1), 9)

    def test_the_ceiling_at_the_first_says_one_sentence(self):
        # Red: Evennia's "You could not give that to …" after the ceiling's.
        self.small(19)
        self.assertEqual(self.lines(CmdGive(), "5 bullet to Char2"), [self.full])
        self.assertEqual(self.count(self.char2), 0)

    def test_another_refusal_keeps_evennias_line(self):
        with mock.patch.object(self.char2, "at_pre_object_receive", return_value=False):
            out = self.lines(CmdGive(), "5 bullet to Char2")
        self.assertEqual(out, [f"You could not give that to {self.to}."])


class TestTheCmdset(EvenniaCommandTest):
    """The character's cmdset runs the game's `drop` and `give`."""

    def test_drop_and_give_are_the_games(self):
        # Pressured by PJM29.
        cmds = {cmd.key: cmd for cmd in CharacterCmdSet().commands}
        self.assertIsInstance(cmds["drop"], CmdDrop)
        self.assertIsInstance(cmds["give"], CmdGive)

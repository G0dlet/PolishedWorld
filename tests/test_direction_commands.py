"""
Unit tests for a step with no exit (Large Surfaces Decomposition, Task
LS-T3; LSD7; Atlas QP22): the four direction commands,
`commands/direction_commands.py`, and the room's `refused` field.

`alpha_north` is spawned as the game spawns it (`tests.test_grid_walk`
`spawn_grid`), and char1 stands at The Stile. The Stile has one grid exit,
`north` (alias `n`), to Old Field; the seed's `south` to the Meadow is not
laid here, so the Stile has no exit south, east or west. A test writes the
Stile's `refused` itself: the map states the field's default, `None`
(LS-T4 writes the first map that states a kind).

What is said is read from a patched `msg`, and where char1 stands after
the command, so a refusal that moved the body, or a step that moved it and
said a reason as well, is seen.

WHAT EACH CLASS PRESSURES
-------------------------
- TestAnExitWins -- an exit of the name is taken by its key and by its
  alias, even where the room states a reason for that direction: the exit's
  command set has priority 101 (`evennia/objects/objects.py:3536`) and
  replaces the direction's command whole. Mutant LSM10 (the reason said
  although an exit is there: the commands' set above the exits' priority).
- TestTheRoomsReason -- a direction the room states a kind for is answered
  with that kind's words, by key and by alias, and the body stays; the
  variant is `variant_for`'s at the room's place, the same at every step.
  In a room with an exit `north`, `west` still answers: mutant LSM9 (the
  four directions as one command's aliases) is replaced whole by that exit
  and `west` becomes *Command 'west' is not available* -- this task's red
  before green.
- TestNoReason -- a direction the room states nothing for, a room with no
  field (the hand-drawn rooms) and a kind with no words each give
  `PLAIN`, and none raises. Mutant LSM11 (a kind with no words raising).
- TestTheSettlementsHedge -- the map's own `refused` (LS-T5; LSD12):
  `north` from Cairn and from Shepherd's Lee, the top row's two rooms off
  the join, answers with the settlement's blackthorn, the hedge the cell's
  rooms state from outside, and the body stays; Open Heath states nothing
  north, since its way north is the seed's exit (`tests/test_seeding.py`).
  Red before green: both answered `PLAIN` before.
- TestABodyThatCannotWalk -- the body is asked before the land, as a
  step through an exit asks it (`Character.at_pre_move`): a collapsed body
  is told `CANNOT_MOVE`, one a wound keeps out `OUT_COLD`, one that lies on
  the ground `STILL_DOWN`, each once and with nothing after it.
- TestTheSet -- the set holds four commands, one to a direction, whose
  keys and aliases share no word (lesson candidate 4, LSD7).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_direction_commands
"""
from unittest import mock

from commands.direction_commands import DirectionCmdSet
from tests.test_grid_walk import _GridWalkBase, _said
from world import fatigue, fight, room_layers, room_refusals, wounds

NOT_AVAILABLE = "Command '{}' is not available"


class _AtTheStile(_GridWalkBase):
    """char1 at The Stile, which has one exit, `north`."""

    def setUp(self):
        super().setUp()
        self.stile = self.stand_at_the_stile()
        self.field = self.room(1, 1)
        self.assertEqual([e.key for e in self.stile.exits], ["north"])

    def step(self, word):
        """Run `word` at the Stile; return where char1 stands and what was said."""
        self.char1.move_to(self.stile, quiet=True, move_hooks=False)
        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd(word)
        return self.char1.location, _said(msg)

    def words(self, direction, kind):
        return room_layers.variant_for(
            self.stile.xyz, "refused", direction, room_refusals.WORDS[kind])


class TestAnExitWins(_AtTheStile):

    def setUp(self):
        super().setUp()
        self.stile.db.refused = {"north": "sea"}

    def test_the_exit_by_its_key(self):
        where, said = self.step("north")
        self.assertEqual(where, self.field)
        self.assertNotIn(self.words("north", "sea"), said)

    def test_the_exit_by_its_alias(self):
        where, said = self.step("n")
        self.assertEqual(where, self.field)
        self.assertNotIn(self.words("north", "sea"), said)


class TestTheRoomsReason(_AtTheStile):

    def setUp(self):
        super().setUp()
        self.stile.db.refused = {"west": "wetland", "south": "sea"}

    def test_the_reason_by_its_key(self):
        self.assertEqual(self.step("west"), (self.stile, [self.words("west", "wetland")]))

    def test_the_reason_by_its_alias(self):
        self.assertEqual(self.step("w"), (self.stile, [self.words("west", "wetland")]))

    def test_each_direction_its_own_kind(self):
        self.assertEqual(self.step("s"), (self.stile, [self.words("south", "sea")]))

    def test_the_same_words_at_every_step(self):
        self.assertEqual(self.step("west"), self.step("west"))

    def test_the_words_are_the_kinds(self):
        _, said = self.step("west")
        self.assertIn(said[0], room_refusals.WORDS["wetland"])

    def test_never_command_not_available(self):
        # Red before green: with no command of the name, Evennia answers
        # *Command 'west' is not available*, the invisible wall QP22 forbids.
        for word in ("west", "w", "south", "s", "east", "e"):
            with self.subTest(word=word):
                _, said = self.step(word)
                self.assertFalse(any(NOT_AVAILABLE.format(word) in line for line in said))


class TestNoReason(_AtTheStile):

    def plain(self, direction):
        return [room_refusals.PLAIN.format(direction=direction)]

    def test_a_direction_the_room_states_nothing_for(self):
        self.stile.db.refused = {"west": "wetland"}
        self.assertEqual(self.step("e"), (self.stile, self.plain("east")))

    def test_the_maps_default(self):
        self.assertIsNone(self.stile.db.refused)
        self.assertEqual(self.step("west"), (self.stile, self.plain("west")))

    def test_a_room_with_no_field(self):
        self.char1.move_to(self.room1, quiet=True, move_hooks=False)
        self.assertFalse(self.room1.attributes.has("refused"))
        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("south")
        self.assertEqual((self.char1.location, _said(msg)), (self.room1, self.plain("south")))

    def test_a_kind_with_no_words(self):
        self.assertNotIn("lava", room_refusals.WORDS)
        self.stile.db.refused = {"east": "lava"}
        self.assertEqual(self.step("east"), (self.stile, self.plain("east")))

    def test_a_field_that_is_not_a_mapping(self):
        self.stile.db.refused = "west"
        self.assertEqual(self.step("west"), (self.stile, self.plain("west")))


class TestTheSettlementsHedge(_GridWalkBase):

    def step_north_from(self, x, y):
        room = self.room(x, y)
        self.char1.move_to(room, quiet=True, move_hooks=False)
        with mock.patch.object(self.char1, "msg") as msg:
            self.char1.execute_cmd("north")
        return room, self.char1.location, _said(msg)

    def test_the_top_rows_two_rooms_off_the_join_answer_with_the_hedge(self):
        for x, key in ((0, "Cairn"), (2, "Shepherd's Lee")):
            with self.subTest(room=key):
                room, where, said = self.step_north_from(x, 3)
                self.assertEqual(room.key, key)
                hedge = room_layers.variant_for(
                    room.xyz, "refused", "north", room_refusals.WORDS["settlement"])
                self.assertEqual((where, said), (room, [hedge]))

    def test_open_heath_states_nothing_north(self):
        room, where, said = self.step_north_from(1, 3)
        self.assertEqual(room.key, "Open Heath")
        self.assertIsNone(room.db.refused)
        self.assertEqual((where, said), (room, [room_refusals.PLAIN.format(direction="north")]))


class TestABodyThatCannotWalk(_AtTheStile):

    def setUp(self):
        super().setUp()
        self.stile.db.refused = {"west": "wetland"}

    def test_collapsed(self):
        self.char1.db.collapsed = True
        with mock.patch.object(self.char1, "arm_collapse"):
            self.assertEqual(self.step("west"), (self.stile, [fatigue.CANNOT_MOVE]))

    def test_out_cold(self):
        with mock.patch.object(wounds, "unconscious", return_value=True):
            self.assertEqual(self.step("west"), (self.stile, [wounds.OUT_COLD]))

    def test_on_the_ground(self):
        with mock.patch.object(fight, "lies", return_value=True):
            self.assertEqual(self.step("west"), (self.stile, [fight.STILL_DOWN]))

    def test_no_reason_either(self):
        self.char1.db.collapsed = True
        with mock.patch.object(self.char1, "arm_collapse"):
            self.assertEqual(self.step("east"), (self.stile, [fatigue.CANNOT_MOVE]))


class TestTheSet(_AtTheStile):

    def test_four_commands_one_to_a_direction(self):
        cmdset = DirectionCmdSet()
        cmdset.at_cmdset_creation()
        words = {cmd.key: set(cmd._matchset) for cmd in cmdset.commands}
        self.assertEqual(words, {
            "north": {"north", "n"}, "south": {"south", "s"},
            "east": {"east", "e"}, "west": {"west", "w"},
        })

    def test_in_the_characters_set(self):
        self.assertTrue(any(
            set(cmd._matchset) == {"west", "w"}
            for cmd in self.char1.cmdset.current.commands))

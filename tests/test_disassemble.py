"""
Command tests for `disassemble` (alias `salvage`): what it refuses and with
which line, what a refusal leaves alone, and what each tier of the roll does.

WHAT IS WORTH TESTING HERE
--------------------------
1. **A worn garment is refused** (Adam, 2026-12-27): the player takes it off
   first, and a refusal rolls nothing, destroys nothing, teaches nothing, sets
   no cooldown and logs nothing.
2. **The refusal comes last.** Taking a robe off costs its warmth, so a piece
   that has nothing to teach, or hands that must wait, is said first; nobody
   undresses to be told no a second time.
3. **One worn and one carried.** A bare word asks which; the worn one is
   refused by its number and the carried one is taken apart by its own.
4. **The older refusals**, none of which had a test: each keeps the piece.
5. **The four tiers.** A critical and a success teach; a failure and a fumble
   do not; the piece is gone and the cooldown set on all four.

What the skill gains is tests/test_craft_command.py's
`TestRoutineDisassembleDoesNotTeach`, the log line on both outcomes its
`TestDismantleIsLogged`, and the physical modifier tests/test_encumbrance.py's
`TestPenaltyReachesDisassemble`.

THE PIECE is the real robe: requires_knowledge, floor 60. With Craft at 90 the
roll's target is 30, which every pinned roll below is read against. It is worn
through the garment's own `wear()` and taken off through the contrib's `remove`,
so the tests ask the state the game writes and not a flag set by hand.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_disassemble
"""

from unittest import mock

from evennia.contrib.game_systems.clothing.clothing import CmdRemove
from evennia.objects.models import ObjectDB
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.crafting_commands import DISASSEMBLE_COOLDOWN, CmdDisassemble

from tests.test_activity_log import ActivityLogMixin

ROLL = "world.skillcheck.randint"
# Against a target of 30: 10% of it is critical, 99 and 00 fumble below 100%.
CRITICAL_ROLL, SUCCESS_ROLL, FAILURE_ROLL, FUMBLE_ROLL = 1, 30, 90, 100

WORN = (
    "You can't take your robe apart while you're wearing it \u2014 remove it first."
)
TEACHES_NOTHING = "You can't learn anything by taking this apart."
KNOWN = "You already know how these are made."
UNSTEADY = "Your hands are unsteady."
LEARNED = "You take the robe apart and work out how it was made."
FELL_APART = "The piece falls apart before you grasp how it was made."


class DisassembleTestBase(ActivityLogMixin, EvenniaCommandTest):
    """char1 at Craft 90, carrying one player-made robe, the recipe unknown."""

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        craft = self.char1.skills.get("craft")
        craft.mod = 0
        craft.base = 90
        craft.current = 90
        self.char1.cooldowns.clear()
        self.robe = self.make_robe()
        self.assertFalse(self.char1.knows_recipe("robe"))

    def make_robe(self):
        """A robe as a player's craft leaves it: the prototype and the stamp."""
        (robe,) = spawn("robe")
        robe.db.recipe = "robe"
        robe.location = self.char1
        return robe

    def disassemble(self, args="robe", roll=SUCCESS_ROLL):
        """
        Run the real command with the die pinned.

        Returns:
            tuple: what the caller was told, and how many times the die fell.
        """
        with mock.patch(ROLL, return_value=roll) as die:
            told = self.call(CmdDisassemble(), args, caller=self.char1)
        return told, die.call_count

    def exists(self, pk):
        return ObjectDB.objects.filter(id=pk).exists()

    def assert_untouched(self, piece, rolled):
        """The piece is still carried, and nothing was rolled, set or logged."""
        self.assertEqual(rolled, 0)
        self.assertTrue(self.exists(piece.id))
        self.assertEqual(piece.location, self.char1)
        self.assertEqual(self.activity_records("dismantle"), [])


class TestWornGarmentIsRefused(DisassembleTestBase):
    """Questions 1 and 2: the refusal, what it leaves alone, and its place."""

    def setUp(self):
        super().setUp()
        self.assertTrue(self.robe.wear(self.char1, True, quiet=True))

    def test_the_line_says_to_remove_it(self):
        told, _rolled = self.disassemble()
        self.assertEqual(told, WORN)

    def test_nothing_is_spent(self):
        _told, rolled = self.disassemble()
        self.assert_untouched(self.robe, rolled)
        self.assertTrue(self.robe.db.worn)
        self.assertFalse(self.char1.knows_recipe("robe"))
        self.assertTrue(self.char1.cooldowns.ready("disassemble"))

    def test_the_room_is_told_nothing(self):
        # What someone wears and wants rid of is theirs.
        with mock.patch.object(self.char2, "msg") as heard:
            told, _rolled = self.disassemble()
        self.assertEqual(told, WORN)   # receipt: the refusal ran
        heard.assert_not_called()

    def test_taken_off_it_comes_apart(self):
        self.disassemble()
        self.call(CmdRemove(), "robe", caller=self.char1)
        self.assertFalse(self.robe.db.worn)
        pk = self.robe.id
        told, rolled = self.disassemble()
        self.assertTrue(told.startswith(LEARNED), told)
        self.assertEqual(rolled, 1)
        self.assertFalse(self.exists(pk))

    def test_a_recipe_already_known_is_said_first(self):
        self.char1.learn_recipe("robe")
        told, rolled = self.disassemble()
        self.assertEqual(told, KNOWN)
        self.assert_untouched(self.robe, rolled)

    def test_unsteady_hands_are_said_first(self):
        self.char1.cooldowns.add("disassemble", DISASSEMBLE_COOLDOWN)
        told, rolled = self.disassemble()
        self.assertTrue(told.startswith(UNSTEADY), told)
        self.assert_untouched(self.robe, rolled)


class TestOneWornOneCarried(DisassembleTestBase):
    """Question 3: the word asks, the number answers."""

    def setUp(self):
        super().setUp()
        self.worn, self.carried = self.robe, self.make_robe()
        self.assertTrue(self.worn.wear(self.char1, True, quiet=True))
        # The numbers follow the order of contents, which is the search's.
        order = [obj for obj in self.char1.contents if obj.db.recipe == "robe"]
        self.assertCountEqual(order, [self.worn, self.carried])
        self.worn_name = f"{order.index(self.worn) + 1}-robe"
        self.carried_name = f"{order.index(self.carried) + 1}-robe"

    def test_the_bare_word_asks_which(self):
        told, rolled = self.disassemble()
        self.assertIn("More than one match for 'robe'", told)
        self.assert_untouched(self.worn, rolled)
        self.assert_untouched(self.carried, rolled)

    def test_the_worn_one_is_refused(self):
        told, rolled = self.disassemble(self.worn_name)
        self.assertEqual(told, WORN)
        self.assert_untouched(self.worn, rolled)
        self.assert_untouched(self.carried, rolled)

    def test_the_carried_one_comes_apart_and_the_worn_one_stays_on(self):
        pk = self.carried.id
        told, _rolled = self.disassemble(self.carried_name)
        self.assertTrue(told.startswith(LEARNED), told)
        self.assertFalse(self.exists(pk))
        self.assertTrue(self.exists(self.worn.id))
        self.assertTrue(self.worn.db.worn)


class TestOtherRefusals(DisassembleTestBase):
    """Question 4: each says its line and keeps the piece."""

    def test_no_name_asks_what(self):
        told, rolled = self.disassemble("")
        self.assertEqual(told, "Take what apart? (usage: disassemble <item>)")
        self.assert_untouched(self.robe, rolled)

    def test_a_piece_no_player_made(self):
        self.robe.attributes.remove("recipe")
        told, rolled = self.disassemble()
        self.assertEqual(told, TEACHES_NOTHING)
        self.assert_untouched(self.robe, rolled)
        self.assertTrue(self.char1.cooldowns.ready("disassemble"))

    def test_a_recipe_the_game_no_longer_has(self):
        self.robe.db.recipe = "a recipe long gone"
        told, rolled = self.disassemble()
        self.assertEqual(told, TEACHES_NOTHING)
        self.assert_untouched(self.robe, rolled)
        self.assertTrue(self.char1.cooldowns.ready("disassemble"))

    def test_a_recipe_everyone_knows(self):
        self.robe.db.recipe = "twine"     # requires_knowledge False
        self.assertFalse(self.char1.knows_recipe("twine"))
        told, rolled = self.disassemble()
        self.assertEqual(told, KNOWN)
        self.assert_untouched(self.robe, rolled)
        self.assertTrue(self.char1.cooldowns.ready("disassemble"))

    def test_a_second_piece_within_the_window_waits(self):
        self.disassemble(roll=FAILURE_ROLL)
        second = self.make_robe()
        told, rolled = self.disassemble()
        self.assertTrue(told.startswith(UNSTEADY), told)
        self.assertEqual(rolled, 0)
        self.assertTrue(self.exists(second.id))
        self.assertFalse(self.char1.knows_recipe("robe"))


class TestTheFourTiers(DisassembleTestBase):
    """Question 5: the piece is gone on every tier, the recipe comes on two."""

    def assert_tier(self, roll, line, learned):
        pk = self.robe.id
        told, rolled = self.disassemble(roll=roll)
        # An improvement line may follow a success, so the start is read.
        self.assertTrue(told.startswith(line), told)
        self.assertGreaterEqual(rolled, 1)
        self.assertFalse(self.exists(pk))
        self.assertEqual(self.char1.knows_recipe("robe"), learned)
        self.assertFalse(self.char1.cooldowns.ready("disassemble"))
        (entry,) = self.activity_records("dismantle")
        self.assertEqual(entry["learned"], learned)

    def test_a_critical_teaches(self):
        self.assert_tier(CRITICAL_ROLL, LEARNED, True)

    def test_a_success_teaches(self):
        self.assert_tier(SUCCESS_ROLL, LEARNED, True)

    def test_a_failure_does_not(self):
        self.assert_tier(FAILURE_ROLL, FELL_APART, False)

    def test_a_fumble_does_not(self):
        self.assert_tier(FUMBLE_ROLL, FELL_APART, False)

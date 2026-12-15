"""
`hunt` run to its outcome through `CmdHunt`, with both dice pinned (Skill-Check
Forms decomposition, SC-T3, SC4).

The hunt calls `opposed_check(hunting, flee_skill, attacker_mod=physical)` and
nothing else decides it, so the corrected judge (OC1, SC2) and the over-100 %
rule (OC2, SC3) reach it without an edit to `commands/hunting_commands.py`.
These tests read what became of the quarry, not what the command printed:

- a kill leaves a `Corpse` in the room and no creature;
- a flight leaves no corpse and no creature in the room (the creature moved
  through the room's exit, or was deleted where there is none --
  `hunting_commands.py:167-173`), so `pk` alone cannot tell it from a kill;
- a stalemate leaves the creature where it was.

Receipts in every test, whatever the outcome: before the command, the
hunter's physical modifier is 0 and the trait's value is the number meant, so
the target is exactly that value; after it, the patch has rolled exactly two
dice (hunter, then quarry). The skill-improvement roll after a kill uses
`world.improvement`'s own `randint` and is not counted.

Each test was red against `main`'s `world/skillcheck.py` (killed, fled, fled).

IN A HAVEN (Haven Decomposition, Task HV-T5; PV3, HV6)
------------------------------------------------------
`TestHuntInAHaven`: `hunt` asks `world.haven.attack_refusal` after the target
is found and before it is claimed, so in a haven the hunter is told the
haven's line and nothing else, and the refusal costs nothing -- no claim, no
roll, no cooldown. The cooldown is read first, as before (HV-T5's STOPP 0,
choice 1): a hunter still out of breath is told so, in a haven too. The last
test is the whole road of the haven decomposition's P3: a quarry that bolts
into a haven is refused there. The three tests above are the hunt outside a
haven, unedited.

A SPECIES THAT FIGHTS (Dangerous Rooms Decomposition, Task DR-T11; DR8 (5))
---------------------------------------------------------------------------
`TestHuntRefusesASpeciesThatFights`: quarry is a creature with no temper.
`hunt` asks `has_temper()` after the search and the guard and before the
claim, so a creature with a temper is refused with one line that says why
and names no command (DRD7 (4)), and the refusal costs nothing -- no claim,
no roll, no cooldown. In a haven the haven speaks first. A creature with no
temper is hunted as before: the tests above, unedited, are the rabbit's.

WHAT THE HUNT READS OF THE BODY (Hunt Reconciliation, Task HR-T1; HRD4)
-----------------------------------------------------------------------
A quarry that lies senseless or dying (`Creature.is_helpless`: OUT or
DYING) is taken with no roll, as a blow at it is a critical with no roll
(HB1): the cooldown is set, nothing trains, and the hunter is told why in a
line of its own before `at_death`'s. A quarry that is hurt and on its feet
rolls its `flee_skill` unmodified (core p. 145; `physical_modifier()` is
0). The state is set as every other test sets it,
`attributes.add(creature_wounds.STATE, {"kind": ..., "due": ...})`, and
the in-game protocol uses the same expression.

- `TestAHelplessQuarryIsTaken` presses on the branch missing (the senseless
  rabbit rolls and can bolt: red against `da818f8`), on the cooldown
  forgotten on it, and on the improvement attempted where no test was made.
- `TestAQuarryOnItsFeetStillRolls` presses on a branch that reads too wide
  (STANDING counted helpless, which `look` contradicts: CE12) and on a
  modifier of the project's own on the quarry's side.
- `TestTheTakeKeepsItsPlace` presses on the branch moved above the haven's
  guard or above the claim: a haven still speaks first, and two hunters
  still cannot take one animal.
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from commands.hunting_commands import CmdHunt
from tests.test_activity_log import ActivityLogMixin
from world import creature_wounds
from world.skillcheck import opposed_check

CHARACTER = "typeclasses.characters.Character"
ROOM = "typeclasses.rooms.Room"
CREATURE = "typeclasses.creatures.Creature"
CORPSE = "typeclasses.corpse.Corpse"
ROLL = "world.skillcheck.randint"
QUARRY = "sct3deer"
OPPOSED = "commands.hunting_commands.opposed_check"
# The helpless quarry's line (HR-T1's STOPP 0, OQ-HR2), then `at_death`'s own.
TAKEN = (
    f"The {QUARRY} lies senseless and cannot run. There is nothing to stalk.\n"
    f"You fell the {QUARRY}."
)


class _HuntFixture:
    character_typeclass = CHARACTER
    room_typeclass = ROOM

    def setUp(self):
        super().setUp()
        self.char1.cooldowns.clear()
        # Fresh: the fatigue term of physical_modifier() is 0 (S3.2), and the
        # fixture carries nothing, so overload's term is 0 too.
        self.char1.traits.fatigue.current = 100

    def hunt(self, hunting, flee_skill, dice):
        """Run `hunt` at exactly `hunting` against `flee_skill`; return the quarry."""
        quarry = create_object(CREATURE, key=QUARRY, location=self.room1)
        quarry.db.flee_skill = flee_skill

        trait = self.char1.skills.get("hunting")
        trait.mod = hunting - trait.current   # counter: value = current + mod
        self.assertEqual(self.char1.physical_modifier(), 0)
        self.assertEqual(trait.value, hunting)

        with mock.patch(ROLL, side_effect=list(dice)) as die:
            self.call(CmdHunt(), QUARRY, caller=self.char1)
        self.assertEqual(die.call_count, 2)
        return quarry

    def in_room(self, typeclass):
        return [o for o in self.room1.contents if o.is_typeclass(typeclass, exact=False)]

    def assertKilled(self, quarry):
        self.assertIsNone(quarry.pk)
        self.assertEqual(len(self.in_room(CORPSE)), 1)
        self.assertEqual(self.in_room(CREATURE), [])

    def assertFled(self, quarry):
        self.assertEqual(self.in_room(CORPSE), [])
        self.assertEqual(self.in_room(CREATURE), [])
        # Moved through the fixture's exit, or deleted where there is none.
        if quarry.pk:
            self.assertEqual(quarry.location, self.room2)

    def assertStillThere(self, quarry):
        self.assertEqual(self.in_room(CORPSE), [])
        self.assertEqual(self.in_room(CREATURE), [quarry])


class TestHuntUnderTheCorrectedOpposedTest(ActivityLogMixin, _HuntFixture, EvenniaCommandTest):
    def test_an_automatic_success_outside_the_skill_does_not_fell_the_quarry(self):
        # OC1: hunting 3 rolling 05 against flee 30 rolling 04. The hunter's
        # 05 lies outside his skill and counts 0; the quarry's 04 is within.
        # Before SC-T1: the higher raw roll won, and the quarry was killed.
        self.assertFled(self.hunt(3, 30, [5, 4]))

    def test_a_quarrys_success_is_lost_to_the_hunters_excess(self):
        # OC2: hunting 120 against flee 30 -> excess 20, targets 100 and 10.
        # 97 fails at 100; the quarry's 20 is a success at 30 but a failure at
        # 10. Both fail: a stalemate. Before SC-T2: the quarry fled.
        self.assertStillThere(self.hunt(120, 30, [97, 20]))

    def test_the_excess_turns_a_flight_into_a_kill(self):
        # OC2: hunting 120 against flee 90 -> excess 20, targets 100 and 70.
        # The quarry's 85 is a success at 90 and a failure at 70, so the
        # hunter's 50 wins on level. Before SC-T2: the higher 85 won, a flight.
        self.assertKilled(self.hunt(120, 90, [50, 85]))


class TestHuntInAHaven(ActivityLogMixin, _HuntFixture, EvenniaCommandTest):
    """`hunt` is refused in a haven, and the refusal costs nothing (HV6)."""

    def setUp(self):
        super().setUp()
        self.quarry = create_object(CREATURE, key=QUARRY, location=self.room1)
        self.quarry.db.flee_skill = 30

    def test_hunt_in_a_haven_gives_the_havens_line_alone(self):
        self.room1.db.is_haven = True
        self.assertEqual(
            self.call(CmdHunt(), QUARRY, caller=self.char1),
            "No hand is raised in a haven.",
        )

    def test_a_refused_hunt_costs_nothing(self):
        self.room1.db.is_haven = True
        with mock.patch("commands.hunting_commands.opposed_check") as roll:
            self.call(CmdHunt(), QUARRY, caller=self.char1)
        roll.assert_not_called()
        self.assertTrue(self.quarry.pk)
        self.assertEqual(self.quarry.location, self.room1)
        self.assertIsNone(self.quarry.ndb.hunted_by)
        self.assertTrue(self.char1.cooldowns.ready("hunt"))

    def test_on_cooldown_in_a_haven_the_cooldown_speaks_first(self):
        # HV-T5's STOPP 0, choice 1: the cooldown is read before the search.
        self.room1.db.is_haven = True
        self.char1.cooldowns.add("hunt", 30)
        self.assertTrue(
            self.call(CmdHunt(), QUARRY, caller=self.char1).startswith(
                "You are still recovering from the chase."))

    def test_a_quarry_that_flees_into_a_haven_is_refused_there(self):
        # P3: the quarry bolts through room1's exit into room2, a haven; the
        # hunter follows, gets his breath back and is refused.
        self.quarry.delete()
        self.room2.db.is_haven = True
        quarry = self.hunt(30, 30, [90, 10])   # the hunter fails, the quarry succeeds
        self.assertFled(quarry)
        self.assertEqual(quarry.location, self.room2)
        self.char1.move_to(self.room2, quiet=True, move_hooks=False)
        self.char1.cooldowns.clear()
        self.assertEqual(
            self.call(CmdHunt(), QUARRY, caller=self.char1),
            "No hand is raised in a haven.",
        )
        self.assertEqual(quarry.location, self.room2)


class TestHuntRefusesASpeciesThatFights(ActivityLogMixin, _HuntFixture, EvenniaCommandTest):
    """`hunt` refuses a creature with a temper, and the refusal costs nothing."""

    def setUp(self):
        super().setUp()
        self.beast = create_object(CREATURE, key=QUARRY, location=self.room1)
        self.beast.db.flee_skill = 30
        self.beast.temper = True

    def test_one_hunt_does_not_fell_a_species_that_fights(self):
        # Red before green: hunting 50 rolling 05 against flee 30 rolling 95
        # is the hunter's win, and before DR-T11 the creature was felled.
        trait = self.char1.skills.get("hunting")
        trait.mod = 50 - trait.current
        with mock.patch(ROLL, side_effect=[5, 95]):
            line = self.call(CmdHunt(), QUARRY, caller=self.char1)
        self.assertEqual(line, f"The {QUARRY} is no quarry. It would turn on you.")
        self.assertEqual(self.in_room(CREATURE), [self.beast])
        self.assertEqual(self.in_room(CORPSE), [])

    def test_the_refusal_costs_nothing(self):
        with mock.patch("commands.hunting_commands.opposed_check") as roll:
            self.call(CmdHunt(), QUARRY, caller=self.char1)
        roll.assert_not_called()
        self.assertTrue(self.beast.pk)
        self.assertEqual(self.beast.location, self.room1)
        self.assertIsNone(self.beast.ndb.hunted_by)
        self.assertTrue(self.char1.cooldowns.ready("hunt"))

    def test_in_a_haven_the_haven_speaks_first(self):
        self.room1.db.is_haven = True
        self.assertEqual(
            self.call(CmdHunt(), QUARRY, caller=self.char1),
            "No hand is raised in a haven.",
        )


class _BodyFixture(_HuntFixture):
    """A quarry with CON, so the body is read as `look` reads it (CE12)."""

    def setUp(self):
        super().setUp()
        self.quarry = create_object(CREATURE, key=QUARRY, location=self.room1)
        self.quarry.db.flee_skill = 30
        self.quarry.con = 4
        self.quarry.siz = 4

    def lay(self, kind):
        """The quarry's state, by the expression every test and the protocol use."""
        self.quarry.attributes.add(creature_wounds.STATE, {"kind": kind, "due": 60.0})
        self.assertEqual(creature_wounds.hurt_of(self.quarry), kind)

    def improvement(self):
        return mock.patch.object(type(self.char1), "attempt_skill_improvement")


class TestAHelplessQuarryIsTaken(ActivityLogMixin, _BodyFixture, EvenniaCommandTest):
    """A senseless or dying quarry is taken with no roll (HRD4 (1), (3))."""

    def take(self, kind):
        self.lay(kind)
        with mock.patch(OPPOSED, side_effect=AssertionError("rolled")) as roll, \
                self.improvement() as trained:
            line = self.call(CmdHunt(), QUARRY, caller=self.char1)
        roll.assert_not_called()
        trained.assert_not_called()
        return line

    def test_a_senseless_quarry_is_taken_with_no_roll(self):
        # Red before green: before HR-T1 the senseless quarry rolled.
        self.assertEqual(self.take(creature_wounds.OUT), TAKEN)
        self.assertKilled(self.quarry)

    def test_a_dying_quarry_is_taken_with_no_roll(self):
        self.assertEqual(self.take(creature_wounds.DYING), TAKEN)
        self.assertKilled(self.quarry)

    def test_the_cooldown_is_set(self):
        self.take(creature_wounds.OUT)
        self.assertFalse(self.char1.cooldowns.ready("hunt"))

    def test_nothing_trains(self):
        # No roll is no test, and the improvement is given a test's outcome.
        trait = self.char1.skills.get("hunting")
        before = (trait.base, trait.current, trait.mod)
        self.take(creature_wounds.DYING)
        self.assertEqual((trait.base, trait.current, trait.mod), before)


class TestAQuarryOnItsFeetStillRolls(ActivityLogMixin, _BodyFixture, EvenniaCommandTest):
    """A quarry hurt and on its feet rolls `flee_skill` unmodified (HRD4 (2))."""

    def roll(self):
        trait = self.char1.skills.get("hunting")
        trait.mod = 30 - trait.current
        # The hunter fails at 30, the quarry succeeds at 30: it bolts.
        with mock.patch(OPPOSED, wraps=opposed_check) as spy, \
                mock.patch(ROLL, side_effect=[90, 10]):
            self.call(CmdHunt(), QUARRY, caller=self.char1)
        spy.assert_called_once()
        args, kwargs = spy.call_args
        self.assertEqual(args, (30, 30))
        self.assertEqual(kwargs.get("defender_mod", 0), 0)
        self.assertFled(self.quarry)

    def test_a_quarry_standing_at_zero_or_below_rolls(self):
        self.quarry.attributes.add(creature_wounds.DAMAGE, 20)
        self.lay(creature_wounds.STANDING)
        self.roll()

    def test_a_hurt_quarry_rolls(self):
        self.quarry.attributes.add(creature_wounds.DAMAGE, 1)
        self.assertEqual(creature_wounds.hurt_of(self.quarry), creature_wounds.HURT)
        self.roll()


class TestTheTakeKeepsItsPlace(ActivityLogMixin, _BodyFixture, EvenniaCommandTest):
    """The haven's guard and the claim stand before the take (HR-T1)."""

    def setUp(self):
        super().setUp()
        self.lay(creature_wounds.OUT)

    def assertUntouched(self):
        self.assertTrue(self.quarry.pk)
        self.assertEqual(self.quarry.location, self.room1)
        self.assertEqual(self.in_room(CORPSE), [])
        self.assertTrue(self.char1.cooldowns.ready("hunt"))

    def test_in_a_haven_the_helpless_quarry_is_refused(self):
        self.room1.db.is_haven = True
        self.assertEqual(
            self.call(CmdHunt(), QUARRY, caller=self.char1),
            "No hand is raised in a haven.",
        )
        self.assertUntouched()
        self.assertIsNone(self.quarry.ndb.hunted_by)

    def test_a_second_hunter_meets_the_claim(self):
        self.quarry.ndb.hunted_by = self.char2
        self.assertEqual(
            self.call(CmdHunt(), QUARRY, caller=self.char1),
            f"Someone else is already hunting {QUARRY}.",
        )
        self.assertUntouched()
        self.assertIs(self.quarry.ndb.hunted_by, self.char2)

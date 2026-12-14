"""
The body answers for itself (Close Combat Decomposition ML-T9; MLD8).

`Character` and `Creature` carry the same readers by the same names, so
`world/fight.py` never asks which kind of body it holds (the census is
tests/test_fight_census.py). Each reader is tested here on both bodies,
one class per question:

- **TestTheSameQuestions** -- the eight names stand in each class's own
  `vars()`, not inherited from somewhere that answers for both.
- **TestTheSameDoor** -- the door, `apply_health_damage`, stands in each
  class's own `vars()` with one signature: names, kinds and defaults, so a
  word given to one body's door is given to the other's (Projectiles PJ-T1;
  PJD15 (6)). Green before PJ-T1 too; PJM3 is its red.
- **TestArmourAt** -- a creature's natural armour at every location; a
  location the body does not have fails on both; a character's goes to
  `gear.armour_at`.
- **TestEvadeValue** -- a character's trait; the rabbit's 90; None for a
  creature without the field.
- **TestCombatActionsMax** -- a character's is `body.derived`'s and falls
  at *debilitated*; the rabbit's printed 4; 0 for a creature without either
  field.
- **TestIsHelpless** -- collapsed or senseless, read without waking; a
  creature OUT or DYING, not STANDING.
- **TestOnlyACharacter** -- the stamp and the improvement do their work on
  a character and nothing on a creature; a creature's physical modifier
  is 0; both roll a fumble table (ML9, ML-T20; DR8 (4), DR-T25), which
  `fumble_table` names (tests/test_fight_creature_fumbles.py).

`world.wounds._now` is patched to a fixed now. A creature's state is put
on by hand: the door's own paths are CE's tests'.

Red before green: against `4f43e12` the readers do not exist.

    evennia test --settings settings.py tests.test_fight_body
"""

import inspect
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaTest

from typeclasses.characters import Character
from typeclasses.creatures import Creature
from world import body, creature_wounds, wounds
from world.body import LOCATIONS

CHARACTER = "typeclasses.characters.Character"
NOW = 1_000_000.0

# What the fight may ask a body (MLD8; world/fight.py's docstring).
READERS = (
    "armour_at",
    "evade_value",
    "combat_actions_max",
    "is_helpless",
    "physical_modifier",
    "note_fought",
    "at_fight_changed",
    "attempt_skill_improvement",
    "rolls_fumble_table",
    "fumble_table",
    "athletics_value",
    "size_value",
)


class _Bodies(EvenniaTest):
    """char1 a character; `self.beast` a bare creature in room1."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.beast = create_object(Creature, key="testbeast", location=self.room1)
        clock = mock.patch("world.wounds._now", return_value=NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def rabbit(self):
        return spawn("rabbit")[0]


class TestTheSameQuestions(_Bodies):
    def test_both_classes_answer_every_question_themselves(self):
        self.assertEqual(
            {kind.__name__: [name for name in READERS if name not in vars(kind)]
             for kind in (Character, Creature)},
            {"Character": [], "Creature": []},
        )


class TestTheSameDoor(_Bodies):
    def test_both_classes_open_the_door_themselves_with_one_signature(self):
        self.assertEqual(
            [kind.__name__ for kind in (Character, Creature)
             if "apply_health_damage" not in vars(kind)],
            [],
        )
        self.assertEqual(inspect.signature(Character.apply_health_damage),
                         inspect.signature(Creature.apply_health_damage))

    def test_the_word_is_keyword_only_and_left_out(self):
        # PJD15 (1), (2): `how`, keyword-only, None on both -- a default of
        # `HOW_BLOW` would have the character import the creature's words.
        word = inspect.signature(Creature.apply_health_damage).parameters["how"]
        self.assertEqual((word.kind, word.default),
                         (inspect.Parameter.KEYWORD_ONLY, None))


class TestArmourAt(_Bodies):
    def test_a_creature_has_its_natural_armour_at_every_location(self):
        # MLM26: read at a location, as a character's worn armour is.
        self.beast.natural_ap = 2
        self.assertEqual(
            {location: self.beast.armour_at(location) for location in LOCATIONS},
            {location: 2 for location in LOCATIONS},
        )

    def test_a_location_the_body_does_not_have_fails_on_both(self):
        for bod in (self.char1, self.beast):
            for location in ("tail", wounds.ALL, wounds.RANDOM):
                with self.assertRaises(ValueError):
                    bod.armour_at(location)

    def test_a_characters_is_what_is_worn(self):
        with mock.patch("world.gear.armour_at", return_value=7) as worn:
            self.assertEqual(self.char1.armour_at("chest"), 7)
        worn.assert_called_once_with(self.char1, "chest")


class TestEvadeValue(_Bodies):
    def test_a_characters_is_the_skill(self):
        with mock.patch("world.skill_base.value_of", return_value=44) as skill:
            self.assertEqual(self.char1.evade_value(), 44)
        skill.assert_called_once_with(self.char1, "evade")

    def test_the_rabbit_has_the_hawks_evade(self):
        self.assertEqual(self.rabbit().evade_value(), 90)

    def test_a_creature_without_the_field_has_none(self):
        self.assertIsNone(self.beast.evade_value())


class TestCombatActionsMax(_Bodies):
    def test_a_characters_is_the_sheets_and_falls_when_debilitated(self):
        self.char1.stats.dex.base = 13
        self.char1.stats.int.base = 13
        fresh = self.char1.combat_actions_max()
        same = body.derived(self.char1)["combat_actions"]
        self.char1.traits.fatigue.current = 0
        self.assertEqual((fresh, same, self.char1.combat_actions_max()), (3, 3, 2))

    def test_the_rabbit_has_the_hawks_four(self):
        self.assertEqual(self.rabbit().combat_actions_max(), 4)

    def test_a_creature_without_combat_actions_has_no_pool(self):
        # MLM29: a pool given where the field is None.
        self.beast.evade = 90
        self.assertEqual(self.beast.combat_actions_max(), 0)

    def test_a_creature_without_evade_has_no_pool(self):
        self.beast.combat_actions = 4
        self.assertEqual(self.beast.combat_actions_max(), 0)


class TestIsHelpless(_Bodies):
    def state(self, kind):
        self.beast.attributes.add(creature_wounds.STATE, {"kind": kind, "due": 60.0})

    def test_a_standing_character_is_not(self):
        self.assertFalse(self.char1.is_helpless())

    def test_a_collapsed_character_is(self):
        self.char1.db.collapsed = True
        self.assertTrue(self.char1.is_helpless())

    def test_a_senseless_character_is(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": NOW + 60}
        self.assertTrue(self.char1.is_helpless())

    def test_a_character_whose_time_has_passed_is_not_and_is_not_woken(self):
        # MLM27: `wounds.unconscious` clears the record and says COME_TO.
        self.char1.db.wound_unconscious = {"location": "head", "until": NOW - 1}
        with mock.patch.object(self.char1, "msg") as told:
            self.assertFalse(self.char1.is_helpless())
        self.assertTrue(self.char1.attributes.has("wound_unconscious"))
        told.assert_not_called()

    def test_a_creature_out_or_dying_is(self):
        for kind in (creature_wounds.OUT, creature_wounds.DYING):
            self.state(kind)
            self.assertTrue(self.beast.is_helpless(), kind)

    def test_a_creature_standing_at_zero_is_not(self):
        # MLM28: STANDING read as helpless.
        self.state(creature_wounds.STANDING)
        self.assertFalse(self.beast.is_helpless())

    def test_a_creature_without_a_state_is_not(self):
        self.assertFalse(self.beast.is_helpless())


class TestOnlyACharacter(_Bodies):
    def test_a_character_is_stamped(self):
        self.char1.note_fought()
        self.assertTrue(self.char1.attributes.has("fought_at"))

    def test_a_creature_is_not_stamped(self):
        # MLM30: the creature stamped as a character is.
        self.beast.note_fought()
        self.assertFalse(self.beast.attributes.has("fought_at"))

    def test_a_creature_improves_nothing(self):
        self.assertIsNone(
            self.beast.attempt_skill_improvement("evade", {"success": True})
        )

    def test_a_creatures_physical_modifier_is_zero(self):
        self.assertEqual(self.beast.physical_modifier(), 0)

    def test_a_character_rolls_the_fumble_table(self):
        self.assertTrue(self.char1.rolls_fumble_table())

    def test_a_creature_rolls_it_too(self):
        # DR8 (4), DR-T25: the Natural Weapon Fumbles, `fumble_table`'s.
        self.assertTrue(self.beast.rolls_fumble_table())

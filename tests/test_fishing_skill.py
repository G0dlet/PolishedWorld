"""
Tests for `fishing`, a skill every character has. Fishing Decomposition,
Task FI-T6 (FID10; Fishing Design FD5).

WHY ONE TASK
------------
`chargen.apply_allocation` refuses a character with a base pair and no
trait, so the pair (`chargen.SKILL_BASE_PAIRS`), the six words
(`skill_base.SKILL_LADDERS`), the trait at creation
(`skill_base.FISHING_TRAITS`) and the backfill land together, as First Aid's
did (tests/test_first_aid.py).

It is not in `improvable_skills` yet: the label moves with the first call,
in FI-T15. That set's own tests are in tests/test_improvement_engine.py.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestTheTable -- one row, its name and its six words; `trait_kwargs`
  answers for it.
* TestOnCreation -- a new character has the trait, made as the table says;
  `apply_allocation` passes and writes POW + CON, not INT + CON (FIM14).
* TestBackfill -- the character's own POW + CON; every character that lacks
  it, not all but one (FIM15); a trained value left as it is and a second run
  that changes nothing (FIM16); a character without POW skipped by name; one
  broken character does not stop the rest; `apply_allocation` passes for a
  character made before and backfilled; `value_of` answers the base for one
  the backfill missed (BD6's net).

The fixture's POW 17, CON 14 and INT 12 give 31 by POW + CON and 26 by
INT + CON, so the wrong pair cannot pass. Expected numbers are typed by
hand, never read from the pair table.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fishing_skill
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaTest

from typeclasses.characters import Character
from world import skill_base
from world.chargen import apply_allocation

# tests/test_chargen.py's legal allocation.
VALID = {"str": 7, "dex": 9, "con": 14, "siz": 8, "int": 12, "pow": 17, "cha": 13}
OWN_SUM = 31  # POW 17 + CON 14; INT + CON would give 26

WORDS = ("empty-handed", "hopeful", "patient", "watchful", "canny", "water-wise")


def _backfill():
    # Imported per call so that each test is red on its own before the
    # function exists.
    from world.character_migrations import backfill_fishing

    return backfill_fishing()


class TestTheTable(EvenniaTest):
    def test_one_row(self):
        self.assertEqual(sorted(skill_base.FISHING_TRAITS), ["fishing"])

    def test_its_name_and_six_words(self):
        spec = skill_base.FISHING_TRAITS["fishing"]
        self.assertEqual(spec["name"], "Fishing")
        self.assertEqual(list(spec["descs"]), [19, 39, 59, 79, 94, 100])
        self.assertEqual(tuple(spec["descs"].values()), WORDS)

    def test_trait_kwargs_answers_for_it(self):
        self.char1.stats.pow.base = 17
        self.char1.stats.con.base = 14
        kwargs = skill_base.trait_kwargs(self.char1, "fishing")
        self.assertEqual((kwargs["base"], kwargs["current"]), (OWN_SUM, OWN_SUM))
        # D.2, P-7: a CounterTrait with a max clamps inside its own setter.
        self.assertNotIn("max", kwargs)

    def test_it_is_not_a_combat_skill(self):
        self.assertNotIn("fishing", skill_base.COMBAT_SKILL_TRAITS)


class TestOnCreation(EvenniaTest):
    character_typeclass = "typeclasses.characters.Character"

    def test_a_new_character_has_the_trait_at_pow_plus_con(self):
        trait = self.char1.skills.get("fishing")
        self.assertIsNotNone(trait)
        # The placeholder characteristics are 10 each.
        self.assertEqual(
            (trait.name, trait.trait_type, trait.base, trait.current, trait.mod),
            ("Fishing", "counter", 20, 20, 0),
        )
        self.assertEqual(tuple(trait.descs.values()), WORDS)

    def test_the_allocation_writes_pow_plus_con(self):
        derived = apply_allocation(self.char1, VALID)
        self.assertEqual(derived["fishing"], OWN_SUM)
        trait = self.char1.skills.get("fishing")
        self.assertEqual((trait.base, trait.current), (OWN_SUM, OWN_SUM))


class TestBackfill(EvenniaTest):
    """`self.old` is a character made before FI-T6: its own characteristics, no `fishing`."""

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        self.old = self._old("Oldtimer")

    def _old(self, key):
        char = create_object(Character, key=key, location=self.room1)
        for stat, value in VALID.items():
            char.stats.get(stat).base = value
        char.skills.remove("fishing")
        return char

    def test_the_fixture_has_no_fishing(self):
        # Receipt: the tests below start from a character that lacks it.
        self.assertIsNone(self.old.skills.get("fishing"))

    def test_the_characters_own_pow_plus_con(self):
        said = _backfill()
        trait = self.old.skills.get("fishing")
        self.assertEqual(
            (trait.name, trait.base, trait.current), ("Fishing", OWN_SUM, OWN_SUM)
        )
        self.assertEqual(tuple(trait.descs.values()), WORDS)
        self.assertIn("backfill_fishing: changed 1 ['Oldtimer']", said)
        # char1 and char2 were made with it.
        self.assertIn("unchanged 2", said)

    def test_every_character_that_lacks_it_gets_it(self):
        olds = [self.old, self._old("Secondtimer"), self._old("Thirdtimer")]
        said = _backfill()
        self.assertEqual(
            [char.skills.get("fishing") is not None for char in olds],
            [True, True, True],
        )
        self.assertIn("changed 3 ", said)

    def test_a_trained_value_is_left_as_it_is(self):
        self.old.skills.add(
            "fishing", "Fishing", trait_type="counter",
            base=OWN_SUM, current=47, mod=0, min=0,
        )
        said = _backfill()
        trait = self.old.skills.get("fishing")
        self.assertEqual((trait.base, trait.current), (OWN_SUM, 47))
        self.assertIn("changed 0 ", said)

    def test_a_second_run_changes_nothing(self):
        _backfill()
        self.old.skills.get("fishing").current = 33   # trained since
        said = _backfill()
        self.assertIn("changed 0 ", said)
        self.assertEqual(self.old.skills.get("fishing").current, 33)

    def test_without_pow_the_character_is_skipped_by_name(self):
        nopow = self._old("Nopow")
        nopow.stats.remove("pow")
        with mock.patch.object(
            Character.objects, "all_family", return_value=[nopow, self.old]
        ):
            said = _backfill()
        self.assertIn("skipped 1 ['Nopow (no base for fishing)']", said)
        self.assertIsNone(nopow.skills.get("fishing"))
        # And the next one is still served.
        self.assertEqual(self.old.skills.get("fishing").current, OWN_SUM)

    def test_one_broken_character_does_not_stop_the_batch(self):
        broken = mock.Mock()
        broken.key = "Broken"
        broken.skills.get.side_effect = RuntimeError("no database")
        with mock.patch.object(
            Character.objects, "all_family", return_value=[broken, self.old]
        ):
            said = _backfill()
        self.assertIn("Broken (ERROR: no database)", said)
        self.assertEqual(self.old.skills.get("fishing").current, OWN_SUM)

    def test_the_allocation_passes_for_a_backfilled_character(self):
        # Without the trait it refuses; that is why the parts are one task.
        with self.assertRaises(ValueError):
            apply_allocation(self.old, VALID)
        _backfill()
        derived = apply_allocation(self.old, VALID)
        self.assertEqual(derived["fishing"], OWN_SUM)

    def test_value_of_answers_the_base_for_a_character_missed(self):
        # BD6's net: a reader is not left with None before the backfill.
        self.assertEqual(skill_base.value_of(self.old, "fishing"), OWN_SUM)

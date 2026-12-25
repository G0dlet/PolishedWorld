"""
A fish is food, on the clock (Fishing Decomposition, Task FI-T8; FID11,
Fishing Design FD3).

`world.fishing.land` makes one fish from the numbers `measure` drew: it
spawns the species' prototype, writes the numbers, the fill and the harm,
starts the clock with the hours the harm has used, and only then puts the
fish in the angler's hands. No command calls it before FI-T16.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestTheEight -- a species' key is its prototype's; each is a `Fish` with
  the tag `raw_fish`, the name and the shelf life chosen at STOPP 0, and its
  description leaves size, harm and freshness to the lines below it.
* TestTheLandedFish -- the numbers are on the fish, and it is in the hands or
  at the feet.
* TestTheHarm -- a whole fish has used nothing of its fresh span, a bruised
  one a quarter and a torn one half (FIM22).
* TestTheFill -- one of three bands by SIZ (FIM23).
* TestTheOrder -- the fish is as old as its harm when the hands get it
  (FIM24). The end state is the same either way round, so the order itself
  is what is read.
* TestAFault -- a fault leaves no half-made fish (FIM52), in the hands or in
  the database, and reaches the caller, which gives back what it claimed.
* TestEaten -- `eat` reads it as food: the band's fill, half when it has
  turned, none when it is off.
* TestLooked -- size and harm in words, in order, and no number.

Expected numbers and words are typed by hand, never imported. No `subTest`:
a loop gathers its faults in a list (see tests/test_fishing_draw.py).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fish
"""

import re
from unittest import mock

from evennia.objects.models import ObjectDB
from evennia.prototypes.prototypes import search_prototype
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import OFF_LINE
from tests.test_eat_stage import EatMixin
from tests.test_set_down import CEILING, _CeilingFixture
from typeclasses.consumables import Fish, Food
from world import decay, fish_data, fishing

# Species, which is the prototype's key too: the name a player reads.
NAMES = {
    "mackerel": "mackerel",
    "garfish": "garfish",
    "flounder": "flounder",
    "pollack": "pollack",
    "sea_bass": "sea bass",
    "grey_mullet": "grey mullet",
    "cod": "cod",
    "conger": "conger",
}

FILL = {1: 10, 2: 10, 3: 20, 4: 20, 5: 30, 6: 30, 7: 30, 8: 30}

SMALL = "There is little on it, a few mouthfuls."
MIDDLING = "It is a fair size, with a decent meal on it."
LARGE = "It is a large one, with as much meat on it as a rabbit."
BRUISED = "It is bruised along one side, and will not keep as well."
TORN = "The hook has torn it open, and it will not keep long."
FRESH_LINE = "The flesh is firm, and it smells of the sea."
TURNING_STAGE = "It has begun to turn; the eyes have sunk and gone dull."
OFF_STAGE = "It has gone soft and stinks."


def a_catch(species="cod", siz=3, length_cm=45, weight_kg=0.91):
    """What `fishing.measure` gives, with numbers chosen by the test."""
    return {
        "species": species,
        "length_cm": length_cm,
        "weight_kg": weight_kg,
        "siz": siz,
    }


class FishMixin(EatMixin):
    def land(self, damage="whole", **catch):
        fish, set_down = fishing.land(self.char1, a_catch(**catch), damage)
        self.assertEqual(set_down, [])     # a receipt: it is in the hands
        return fish


class TestTheEight(FishMixin, EvenniaCommandTest):
    def test_every_species_has_the_prototype_of_its_own_key(self):
        self.assertEqual(set(NAMES), set(fish_data.SPECIES))
        faults = []
        for species, name in NAMES.items():
            fish = spawn(species)[0]
            if type(fish) is not Fish:
                faults.append((species, "typeclass", type(fish)))
            if fish.key != name:
                faults.append((species, "key", fish.key))
            if "fish" not in fish.aliases.all():
                faults.append((species, "aliases", fish.aliases.all()))
            if not fish.tags.has("raw_fish", category="crafting_material"):
                faults.append((species, "tag", None))
            if fish.shelf_life != 24:
                faults.append((species, "shelf_life", fish.shelf_life))
            if fish.db.enc != 0:
                faults.append((species, "enc", fish.db.enc))
        self.assertEqual(faults, [])

    def test_nothing_else_is_raw_fish(self):
        tagged = {
            proto["prototype_key"]
            for proto in search_prototype(no_db=True)
            if any(tag[0] == "raw_fish" for tag in proto.get("tags", []))
        }
        self.assertEqual(tagged, set(NAMES))

    def test_eight_descriptions_that_name_no_size_harm_or_freshness(self):
        descs = {species: spawn(species)[0].db.desc for species in NAMES}
        self.assertEqual(len(set(descs.values())), 8)
        said_below = re.compile(
            r"\b(small one|large|big|huge|fresh|bruised|torn|\d+)\b", re.IGNORECASE)
        self.assertEqual(
            [key for key, desc in descs.items() if said_below.search(desc)], [])


class TestTheLandedFish(FishMixin, EvenniaCommandTest):
    def test_the_numbers_are_on_the_fish_and_it_is_in_the_hands(self):
        fish = self.land(species="sea_bass", siz=5, length_cm=62, weight_kg=2.62)
        self.assertEqual(fish.location, self.char1)
        self.assertEqual(
            (fish.species, fish.length_cm, fish.weight_kg, fish.siz, fish.damage),
            ("sea_bass", 62, 2.62, 5, "whole"),
        )

    def test_what_measure_draws_can_be_landed_for_every_species(self):
        faults = []
        for species in NAMES:
            catch = fishing.measure(species)
            fish, _ = fishing.land(self.char1, catch, "whole")
            if (fish.key, fish.weight_kg) != (NAMES[species], catch["weight_kg"]):
                faults.append((species, fish.key, fish.weight_kg))
        self.assertEqual(faults, [])


class TestPastTheCeiling(_CeilingFixture, FishMixin, EvenniaCommandTest):
    def test_a_fish_the_hands_refuse_lies_at_the_feet(self):
        self.load_to(CEILING, zeros=19)
        fish, set_down = fishing.land(self.char1, a_catch(), "torn")
        self.assertEqual(set_down, [fish])
        self.assertEqual(fish.location, self.field)
        self.assertAlmostEqual(fish.age_hours, 12.0)
        self.assertEqual(fish.db.decay["counter"], decay.EXPOSED)


class TestTheHarm(FishMixin, EvenniaCommandTest):
    def test_a_whole_fish_has_used_nothing_of_its_fresh_span(self):
        fish = self.land("whole")
        self.assertAlmostEqual(fish.age_hours, 0.0)
        decay.age_by(fish, 23)
        self.assertEqual(fish.stage, Food.FRESH)
        decay.age_by(fish, 1)
        self.assertEqual(fish.stage, Food.TURNING)

    def test_a_bruised_one_has_used_a_quarter(self):
        fish = self.land("bruised")
        self.assertEqual(fish.damage, "bruised")
        self.assertAlmostEqual(fish.age_hours, 6.0)

    def test_a_torn_one_has_used_half(self):
        fish = self.land("torn")
        self.assertEqual(fish.damage, "torn")
        self.assertAlmostEqual(fish.age_hours, 12.0)
        self.assertEqual(fish.stage, Food.FRESH)

    def test_a_harm_there_is_no_word_for_makes_no_fish(self):
        before = ObjectDB.objects.count()
        with self.assertRaises(KeyError):
            fishing.land(self.char1, a_catch(), "mangled")
        self.assertEqual(ObjectDB.objects.count(), before)


class TestTheFill(FishMixin, EvenniaCommandTest):
    def test_the_fill_follows_the_siz(self):
        self.assertEqual(
            {siz: self.land(siz=siz).restore_amount for siz in FILL}, FILL)


class TestTheOrder(FishMixin, EvenniaCommandTest):
    def test_the_fish_is_as_old_as_its_harm_when_the_hands_get_it(self):
        seen = []

        def hands(objs):
            seen.extend((obj.location, obj.age_hours) for obj in objs)
            return []

        with mock.patch.object(self.char1, "receive_or_set_down", side_effect=hands):
            fishing.land(self.char1, a_catch(), "torn")
        self.assertEqual(len(seen), 1)
        self.assertIsNone(seen[0][0])
        self.assertAlmostEqual(seen[0][1], 12.0)


class TestAFault(FishMixin, EvenniaCommandTest):
    def test_no_half_made_fish_is_left_and_the_caller_is_told(self):
        before = ObjectDB.objects.count()
        with mock.patch("world.fishing.decay.start", side_effect=RuntimeError("clock")):
            with self.assertRaises(RuntimeError):
                fishing.land(self.char1, a_catch(), "bruised")
        self.assertEqual(ObjectDB.objects.count(), before)
        self.assertEqual([obj for obj in self.char1.contents if obj.key == "cod"], [])


class TestEaten(FishMixin, EvenniaCommandTest):
    def test_a_large_fish_fills_by_its_band_and_is_gone(self):
        fish = self.land(siz=5)
        said = self.eat("fish")
        self.assertEqual(self.hunger, 80)
        self.assertIsNone(fish.pk)
        self.assertIn("You eat cod raw. It is cold and slippery", said)

    def test_a_small_one_that_has_turned_gives_half(self):
        fish = self.land("torn", siz=1)
        decay.age_by(fish, 12)
        self.eat("cod")
        self.assertEqual(self.hunger, 55)

    def test_one_that_is_off_is_refused_and_kept(self):
        fish = self.land()
        decay.age_by(fish, 48)
        self.assertIn(OFF_LINE, self.eat("cod"))
        self.assertEqual(self.hunger, 50)
        self.assertEqual(fish.location, self.char1)


class TestLooked(FishMixin, EvenniaCommandTest):
    def lines(self, fish):
        """What a look says after the description itself."""
        said = fish.return_appearance(self.char1)
        self.assertIn(fish.db.desc, said)
        after = said.split(fish.db.desc)[1]
        self.assertNotRegex(after, r"\d")
        return after.split("\n")[1:]

    def test_the_size_in_three_wordings_and_a_whole_fish_has_no_harm(self):
        self.assertEqual(
            [self.lines(self.land(siz=siz)) for siz in (1, 2, 3, 4, 5, 8)],
            [
                [SMALL, FRESH_LINE],
                [SMALL, FRESH_LINE],
                [MIDDLING, FRESH_LINE],
                [MIDDLING, FRESH_LINE],
                [LARGE, FRESH_LINE],
                [LARGE, FRESH_LINE],
            ],
        )

    def test_the_harm_stands_between_the_size_and_the_stage(self):
        self.assertEqual(self.lines(self.land("bruised")), [MIDDLING, BRUISED, FRESH_LINE])
        torn = self.land("torn")
        self.assertEqual(self.lines(torn), [MIDDLING, TORN, FRESH_LINE])
        decay.age_by(torn, 12)
        self.assertEqual(self.lines(torn), [MIDDLING, TORN, TURNING_STAGE])
        decay.age_by(torn, 24)
        self.assertEqual(self.lines(torn), [MIDDLING, TORN, OFF_STAGE])

    def test_one_that_was_never_landed_says_its_stage_alone(self):
        fish = spawn("cod")[0]
        self.assertEqual(self.lines(fish), [FRESH_LINE])

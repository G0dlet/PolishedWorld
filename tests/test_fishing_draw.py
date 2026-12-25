"""
Tests for the shore's eight species and the draw that picks one and makes its
numbers. Fishing Decomposition, Task FI-T7 (FID7; Fishing Design FD4).

`world/fish_data.py` is the table and `world/fishing.py` reads it. Nothing
here spawns a fish (FI-T8) or rolls a bite (FI-T15).

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestTheTable -- FD4's eight species, lengths and factors, and the starting
  values chosen at FI-T7's STOPP 0; every season, time and weather a row
  names is a word the world has.
* TestThePool -- the two gates: the season (FIM17) and the floor (FIM18). The
  time of day is no gate (FIM19). Every season has a fish for an angler with
  no skill at all. The draw follows the abundance (FIM51).
* TestTheBite -- the time, the weather and the bait move the modifier, and no
  combination of them is bad enough to be a gate in disguise.
* TestTheNumbers -- a length in the species' range, leaning small; weight as
  the factor times the length cubed (FIM20); the ladder's bounds (FIM21), its
  two anchors, and Arms of Legend's kit.

Expected numbers are typed by hand, never read from the table. No `subTest`:
a failing one cannot be sent between the workers of `--parallel`, so a loop
gathers its faults in a list and asserts the list is empty.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fishing_draw
"""

import random
from collections import Counter
from unittest import TestCase, mock

from world import fish_data, fishing, gametime_utils, prototypes, weather

SEASONS = ("spring", "summer", "autumn", "winter")
TIMES = ("night", "dawn", "morning", "day", "afternoon", "evening", "dusk")
WEATHERS = ("clear", "raining", "snowing", "foggy")

# Species: shortest and longest in cm, factor, and the weight in kg at each
# end, worked out from FD4's factor.
SIZES = {
    "mackerel": (25, 45, 0.0075, 0.12, 0.68),
    "garfish": (45, 85, 0.0010, 0.09, 0.61),
    "flounder": (20, 45, 0.0100, 0.08, 0.91),
    "pollack": (30, 80, 0.0090, 0.24, 4.61),
    "sea_bass": (30, 80, 0.0110, 0.30, 5.63),
    "grey_mullet": (30, 65, 0.0110, 0.30, 3.02),
    "cod": (30, 100, 0.0100, 0.27, 10.0),
    "conger": (80, 180, 0.0030, 1.54, 17.5),
}

# Species: abundance, floor, fight, stamina.
STARTING_VALUES = {
    "mackerel": (6, 0, 20, 1),
    "garfish": (5, 0, 20, 1),
    "flounder": (4, 0, 10, 1),
    "pollack": (3, 20, 50, 2),
    "sea_bass": (2, 40, 40, 3),
    "grey_mullet": (2, 50, 40, 2),
    "cod": (5, 0, 30, 2),
    "conger": (1, 30, 70, 3),
}

# What each season holds for an angler no floor stops.
POOLS = {
    "spring": {"garfish", "flounder", "pollack", "conger"},
    "summer": {"mackerel", "flounder", "pollack", "sea_bass", "grey_mullet", "conger"},
    "autumn": {"flounder", "pollack", "sea_bass", "conger"},
    "winter": {"flounder", "pollack", "cod", "conger"},
}


class TestTheTable(TestCase):
    def test_the_eight_species_and_their_sizes(self):
        got = {
            key: (*row["length_cm"], row["factor"])
            for key, row in fish_data.SPECIES.items()
        }
        self.assertEqual(got, {key: row[:3] for key, row in SIZES.items()})

    def test_the_starting_values(self):
        got = {
            key: (row["abundance"], row["floor"], row["fight"], row["stamina"])
            for key, row in fish_data.SPECIES.items()
        }
        self.assertEqual(got, STARTING_VALUES)

    def test_every_species_is_the_seas(self):
        self.assertEqual({row["water"] for row in fish_data.SPECIES.values()}, {"salt"})

    def test_every_word_is_one_the_world_has(self):
        seasons = set(weather.SEASON_ALLOWED_WEATHER)
        times = set(gametime_utils.TIMES_OF_DAY)
        states = set(weather.WEATHER_STATES)
        unknown = [
            (key, word)
            for key, row in fish_data.SPECIES.items()
            for field, known in (("seasons", seasons), ("times", times), ("weathers", states))
            for word in row[field]
            if word not in known
        ]
        self.assertEqual(unknown, [])

    def test_every_weather_is_rough_or_calm_and_none_is_both(self):
        self.assertEqual(
            sorted(fish_data.ROUGH + fish_data.CALM), sorted(weather.WEATHER_STATES)
        )


class TestThePool(TestCase):
    def test_each_season_holds_its_own_species(self):
        got = {season: set(fishing.eligible("salt", season, 100)) for season in SEASONS}
        self.assertEqual(got, POOLS)

    def test_a_floor_lets_in_at_its_own_number_and_not_below(self):
        wrong = []
        for key, floor in (("pollack", 20), ("conger", 30), ("sea_bass", 40), ("grey_mullet", 50)):
            if key in fishing.eligible("salt", "summer", floor - 1):
                wrong.append((key, floor - 1))
            if key not in fishing.eligible("salt", "summer", floor):
                wrong.append((key, floor))
        self.assertEqual(wrong, [])

    def test_every_season_has_a_fish_for_an_angler_with_no_skill(self):
        got = {season: set(fishing.eligible("salt", season, 0)) for season in SEASONS}
        self.assertEqual(
            got,
            {
                "spring": {"garfish", "flounder"},
                "summer": {"mackerel", "flounder"},
                "autumn": {"flounder"},
                "winter": {"cod", "flounder"},
            },
        )

    def test_no_time_of_day_takes_a_fish_from_the_pool(self):
        wrong = []
        for time in TIMES:
            with mock.patch("world.gametime_utils.get_time_of_day", return_value=time):
                for season in SEASONS:
                    if set(fishing.eligible("salt", season, 100)) != POOLS[season]:
                        wrong.append((season, time))
        self.assertEqual(wrong, [])

    def test_fresh_water_holds_none_of_them(self):
        self.assertEqual(fishing.eligible("fresh", "summer", 100), ())
        self.assertIsNone(fishing.draw("fresh", "summer", 100))

    def test_the_draw_is_from_the_pool(self):
        drawn = {fishing.draw("salt", "winter", 0) for _ in range(300)}
        self.assertLessEqual(drawn, {"cod", "flounder"})

    def test_the_draw_follows_the_abundance(self):
        # Summer's six weigh 6, 4, 3, 2, 2 and 1, 18 together. 18,000 draws
        # give 1,000 to a weight of one; the widest standard deviation is 63
        # (mackerel), so 300 is far outside chance and far inside a pool drawn
        # evenly, where each would have 3,000. The seed makes it repeat.
        state = random.getstate()
        self.addCleanup(random.setstate, state)
        random.seed(7)
        got = Counter(fishing.draw("salt", "summer", 100) for _ in range(18000))
        expected = {
            "mackerel": 6000,
            "flounder": 4000,
            "pollack": 3000,
            "sea_bass": 2000,
            "grey_mullet": 2000,
            "conger": 1000,
        }
        self.assertEqual(set(got), set(expected))
        far = {k: got[k] for k, n in expected.items() if abs(got[k] - n) > 300}
        self.assertEqual(far, {})


class TestTheBite(TestCase):
    def test_the_time_a_species_likes_is_worth_twenty(self):
        likes = {
            "mackerel": {"morning", "day", "afternoon", "evening"},
            "garfish": {"morning", "day", "afternoon", "evening"},
            "flounder": {"dusk", "night"},
            "pollack": {"dawn", "dusk"},
            "conger": {"night"},
            "sea_bass": set(),
            "grey_mullet": set(),
            "cod": set(),
        }
        wrong = []
        for key, times in likes.items():
            # Rain for the mullet and clear for the bass, so that neither
            # has its weather and the time stands alone.
            state = "raining" if key == "grey_mullet" else "clear"
            for time in TIMES:
                got = fishing.bite_modifier(key, time, state, None)
                if got != (20 if time in times else 0):
                    wrong.append((key, time, got))
        self.assertEqual(wrong, [])

    def test_the_weather_a_species_likes_is_worth_twenty(self):
        likes = {"sea_bass": {"raining", "snowing"}, "grey_mullet": {"clear", "foggy"}}
        wrong = []
        for key in SIZES:
            # An hour outside the species' own.
            time = "dawn" if key != "pollack" else "day"
            for state in WEATHERS:
                got = fishing.bite_modifier(key, time, state, None)
                if got != (20 if state in likes.get(key, ()) else 0):
                    wrong.append((key, state, got))
        self.assertEqual(wrong, [])

    def test_the_worm(self):
        got = {
            key: fishing.bite_modifier(key, "day", "clear", "worms")
            - fishing.bite_modifier(key, "day", "clear", None)
            for key in SIZES
        }
        self.assertEqual(
            got,
            {
                "mackerel": 0,
                "garfish": 0,
                "flounder": 10,
                "pollack": 0,
                "sea_bass": 10,
                "grey_mullet": -10,
                "cod": 10,
                "conger": 0,
            },
        )

    def test_the_three_are_summed(self):
        self.assertEqual(fishing.bite_modifier("flounder", "dusk", "clear", "worms"), 30)
        self.assertEqual(fishing.bite_modifier("sea_bass", "day", "raining", "worms"), 30)
        self.assertEqual(fishing.bite_modifier("grey_mullet", "day", "foggy", "worms"), 10)

    def test_no_state_of_the_world_is_a_gate_in_disguise(self):
        got = {
            fishing.bite_modifier(key, time, state, "worms")
            for key in SIZES
            for time in TIMES
            for state in WEATHERS
        }
        self.assertEqual((min(got), max(got)), (-10, 30))


class TestTheNumbers(TestCase):
    def test_a_length_is_whole_and_in_the_species_range(self):
        wrong = []
        for key, (low, high, *_) in SIZES.items():
            for _ in range(500):
                length = fishing.draw_length(key)
                if not isinstance(length, int) or not low <= length <= high:
                    wrong.append((key, length))
        self.assertEqual(wrong, [])

    def test_a_length_leans_small(self):
        # The mode is the shortest: the middle fish is nearer the short end.
        state = random.getstate()
        self.addCleanup(random.setstate, state)
        random.seed(7)
        lengths = sorted(fishing.draw_length("cod") for _ in range(4001))
        # 30-100 cm: the median of the lean is 50.5, of an even draw 65.
        self.assertAlmostEqual(lengths[2000], 50, delta=3)

    def test_the_weight_at_each_end_of_the_range(self):
        got = {
            key: (fishing.weight_kg(key, low), fishing.weight_kg(key, high))
            for key, (low, high, *_) in SIZES.items()
        }
        self.assertEqual(got, {key: row[3:] for key, row in SIZES.items()})

    def test_twice_the_length_is_eight_times_the_weight(self):
        self.assertEqual(fishing.weight_kg("cod", 50), 1.25)
        self.assertEqual(fishing.weight_kg("cod", 100), 10.0)

    def test_the_ladder_at_each_bound_and_just_above(self):
        bounds = (
            (0.08, 1), (0.25, 1), (0.26, 2), (0.5, 2), (0.51, 3), (1.0, 3),
            (1.01, 4), (2.0, 4), (2.01, 5), (4.0, 5), (4.01, 6), (8.0, 6),
            (8.01, 7), (16.0, 7), (16.01, 8), (17.5, 8), (40.0, 8),
        )
        got = tuple((kg, fishing.siz_of(kg)) for kg, _ in bounds)
        self.assertEqual(got, bounds)

    def test_the_ladder_stands_on_the_rabbit_and_the_roe_deer(self):
        self.assertEqual(fishing.siz_of(2.0), prototypes.RABBIT["siz"])
        self.assertEqual(fishing.siz_of(20.0), prototypes.ROE_DEER["siz"])

    def test_the_kits_siz_two_is_half_a_kilo_at_most(self):
        # Every fish the table can give, at every whole centimetre.
        fish = [
            (fishing.weight_kg(key, cm), fishing.siz_of(fishing.weight_kg(key, cm)))
            for key, (low, high, *_) in SIZES.items()
            for cm in range(low, high + 1)
        ]
        small = [kg for kg, siz in fish if siz <= 2]
        large = [kg for kg, siz in fish if siz > 2]
        self.assertLessEqual(max(small), 0.5)
        self.assertGreater(min(large), 0.5)

    def test_measure_makes_one_fish_of_the_four_numbers(self):
        with mock.patch.object(fishing, "draw_length", return_value=68):
            self.assertEqual(
                fishing.measure("pollack"),
                # 0.0090 x 68 cubed is 2,830 g.
                {"species": "pollack", "length_cm": 68, "weight_kg": 2.83, "siz": 5},
            )

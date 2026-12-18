"""
Unit tests for the variant a place reads and the layers laid in order,
`world/room_layers.py` (Biome Fragments Decomposition, Tasks BF-T3 and
BF-T4; Biome Fragments Design BF6, BF7, Appendix A, OQ-BF7; lessons 813,
814).

No database: the functions take a place, the key's words and the room's
facts and states, and import nothing of the game. The variants and the
words are made up here, not `forest`'s, so a mended word in
`world/room_fragments.py` moves no test (BF7's consequence is the words',
not this module's).

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheKeysBytes -- the key's parts written out as bytes: the length
  before each part, a dbref place unlike a grid room's, a border inside a
  part unlike a border between parts, `1` like `"1"`, and None as an empty
  part. A change to how the key is built changes every pick, so it is seen
  here first and by name.
- TestPicksWrittenOut -- five places, three layers, the variant each reads,
  written out from the first run and the same with `PYTHONHASHSEED` 1 and
  2. A changed hash, digest size or key moves these picks. Mutant BFM6
  (Python's `hash()` in place of `blake2b`: salted anew in every process,
  so the picks are another set at each run).
- TestAddingAVariant -- Biome Fragments Design Appendix A's property on its
  576 rooms: with a fifth variant, every room that changes text changes to
  the new one, and the new one wins a fair share. Mutant BFM5 (the choice
  by modulo, which moves rooms between the old variants) and BFM7 (the
  text left out of the score: every variant scores alike, the first always
  wins, and the new one wins no room).
- TestOneVariantAlways -- one of the variants is always chosen, the same at
  a second call, a single variant always reads, and the order of the
  variants in the module moves no room. BFM5 and BFM7 again: by modulo or
  with every score alike, the order decides.
- TestNoVariants -- no variants, or None, give None and do not raise: a
  layer with no words lays no line at a look.
- TestLayersDoNotFollowEachOther -- two layers of one room, given the same
  state and the same variants, choose alike in about a fifth of 576 rooms,
  not in all of them. Mutant BFM8 (the layer left out of the score: the
  two layers read one key, and choose alike in every room).

BF-T4, `lines_for` (BF6; OQ-BF7's leaning). The made-up words hold one
line to a state, named after it, so a text reads as the layers it laid:
- TestTheOrder -- base, facts, season, time, weather, and each line the
  variant its place chooses in its own layer and state. Mutant BFM9 (the
  facts and the season changed about).
- TestTheFactLine -- a coast's line, a river's line by its grade, and the
  river's when a room has both: at most one fact line.
- TestOwnWords -- a room's own words stand in the base's place; an empty
  or blank text, or None, is no words. Mutant BFM10 (the base laid beside
  them).
- TestOwnSeason -- a room's own season stands in the season line's place,
  and the base is still laid when the room has no own words. Mutant BFM12
  (the season line laid beside it).
- TestIndoors -- no lines at all, whatever the room's facts, states and
  own words (BF-T7). Mutant BFM11 (lines laid indoors).
- TestTheWeather -- `clear` lays no line even where the words hold one,
  and no weather lays none.
- TestTheCap -- five sentences at most, the room's own words never cut,
  and the lines give way season, facts, time, weather: a base of one
  sentence lays all five, own words of two to six sentences keep fewer
  lines in that order, and own season's sentences count as own words'.
  Mutant BFM13 (the cap taken away).
- TestCountingSentences -- a sentence ends at `.`, `!` or `?` before a
  space or the end, so the cap counts the Tone Guide's examples as a reader
  would.
- TestNoWords -- a key with no words, a layer missing and a state with no
  line give no line for it and never raise at a look.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_room_layers
"""
from unittest import TestCase

from world.room_layers import (
    GIVE_WAY, MAX_SENTENCES, _key, _sentences, lines_for, variant_for)

FIVE_LINES = (
    "Alders lean over the path.",
    "A fallen oak blocks the way.",
    "Moss covers every stone.",
    "Holly crowds the trunks.",
    "Beech mast crunches underfoot.",
)

# Biome Fragments Design Appendix A's rooms and variants, as its script has
# them: one map of 24 x 24 rooms, four variants and then a fifth.
ROOMS = [(x, y, "cell_a") for x in range(24) for y in range(24)]
FOUR = tuple(f"Variant text number {i}, with oaks." for i in range(4))
FIVE = FOUR + ("A newly written variant under the beeches.",)

# A fair share of 576 rooms among five variants is 115.2; one in five rooms
# chosen at random, as a count of 576, falls within 86-144 (three standard
# deviations, 9.6 each) all but three times in a thousand. The function is
# not random, so a count inside today is inside at every run.
FAIR_FIFTH = range(86, 145)


class TestTheKeysBytes(TestCase):
    def test_a_grid_rooms_key_written_out(self):
        self.assertEqual(
            _key((1, 0, "alpha_north", "base", None, "Oaks.")),
            b"1:11:011:alpha_north4:base0:5:Oaks.",
        )

    def test_a_room_with_no_map_is_its_dbref_alone(self):
        self.assertEqual(
            _key(("#12", "base", None, "Oaks.")), b"3:#124:base0:5:Oaks.")
        self.assertNotEqual(
            _key(("#12", "base", None, "Oaks.")),
            _key(("", "#12", "base", None, "Oaks.")),
        )

    def test_a_border_inside_a_part_is_not_a_border_between_parts(self):
        self.assertNotEqual(_key(("a|b", "c")), _key(("a", "b|c")))
        self.assertNotEqual(_key(("a1:b", "c")), _key(("a", "1:b", "c")))

    def test_a_coordinate_read_as_a_string_is_the_same_place(self):
        self.assertEqual(_key((1, 0, "x")), _key(("1", "0", "x")))

    def test_none_is_an_empty_part(self):
        self.assertEqual(_key(("base", None)), b"4:base0:")


class TestPicksWrittenOut(TestCase):
    # (place, layer, state) -> the index in FIVE_LINES it reads.
    PICKS = {
        ((0, 0, "alpha_north"), "base", None): 2,
        ((0, 0, "alpha_north"), "time", "dawn"): 1,
        ((0, 0, "alpha_north"), "weather", "raining"): 2,
        ((3, 1, "alpha_north"), "base", None): 3,
        ((3, 1, "alpha_north"), "time", "dawn"): 4,
        ((3, 1, "alpha_north"), "weather", "raining"): 0,
        ((-2, 5, "cell_a"), "base", None): 1,
        ((-2, 5, "cell_a"), "time", "dawn"): 2,
        ((-2, 5, "cell_a"), "weather", "raining"): 4,
        (("#7",), "base", None): 4,
        (("#7",), "time", "dawn"): 4,
        (("#7",), "weather", "raining"): 0,
        (("#123",), "base", None): 2,
        (("#123",), "time", "dawn"): 4,
        (("#123",), "weather", "raining"): 0,
    }

    def test_each_place_reads_its_written_out_variant(self):
        for (place, layer, state), index in self.PICKS.items():
            with self.subTest(place=place, layer=layer, state=state):
                self.assertEqual(
                    variant_for(place, layer, state, FIVE_LINES), FIVE_LINES[index])


class TestAddingAVariant(TestCase):
    def test_every_room_that_changes_changes_to_the_new_variant(self):
        moved = [r for r in ROOMS
                 if variant_for(r, "base", None, FOUR) != variant_for(r, "base", None, FIVE)]
        for room in moved:
            with self.subTest(room=room):
                self.assertEqual(variant_for(room, "base", None, FIVE), FIVE[-1])
        self.assertIn(len(moved), FAIR_FIFTH)

    def test_the_new_variant_wins_a_fair_share(self):
        won = sum(variant_for(r, "base", None, FIVE) == FIVE[-1] for r in ROOMS)
        self.assertIn(won, FAIR_FIFTH)


class TestOneVariantAlways(TestCase):
    def test_one_of_the_variants_is_chosen_and_again_at_a_second_call(self):
        for room in ROOMS[:50]:
            with self.subTest(room=room):
                first = variant_for(room, "time", "dusk", FIVE_LINES)
                self.assertIn(first, FIVE_LINES)
                self.assertEqual(variant_for(room, "time", "dusk", FIVE_LINES), first)

    def test_a_single_variant_is_always_read(self):
        self.assertEqual(variant_for(("#1",), "base", None, ("Oaks.",)), "Oaks.")

    def test_the_variants_order_moves_no_room(self):
        backwards = tuple(reversed(FIVE_LINES))
        for room in ROOMS:
            with self.subTest(room=room):
                self.assertEqual(
                    variant_for(room, "base", None, FIVE_LINES),
                    variant_for(room, "base", None, backwards),
                )


class TestNoVariants(TestCase):
    def test_no_variants_give_none(self):
        self.assertIsNone(variant_for((0, 0, "cell_a"), "base", None, ()))

    def test_none_for_variants_gives_none(self):
        self.assertIsNone(variant_for(("#5",), "weather", "foggy", None))


class TestLayersDoNotFollowEachOther(TestCase):
    def test_two_layers_with_one_state_and_one_set_choose_alike_in_a_fifth(self):
        alike = sum(
            variant_for(r, "season", "x", FIVE) == variant_for(r, "weather", "x", FIVE)
            for r in ROOMS
        )
        self.assertIn(alike, FAIR_FIFTH)


# BF-T4's words: one line to a state, named after it, so a text reads as
# the layers it laid. `clear` has a line here, which no written key may
# have (BF-T1's form test), so that the rule against it is pressed on.
WORDS = {
    "base": ("Base.",),
    "facts": {"coast": ("Coast.",), "brook": ("Brook.",),
              "stream": ("Stream.",), "river": ("River.",)},
    "season": {"winter": ("Winter.",), "summer": ("Summer.",)},
    "time": {"dusk": ("Dusk.",), "night": ("Night.",)},
    "weather": {"raining": ("Rain.",), "clear": ("Clear.",)},
}
PLACE = (2, 3, "cell_a")
OWN_TWO = "An old wall runs here. Its stones are furred with lichen."
OWN_THREE = OWN_TWO + " A stile crosses it."
OWN_FOUR = OWN_THREE + " Wool snags on the thorns."


def lay(place=PLACE, words=WORDS, **given):
    """`lines_for` on WORDS, in winter at dusk in the rain, with no fact."""
    args = dict(coast=False, river=None, season="winter", time="dusk",
                weather="raining", indoors=False)
    args.update(given)
    return lines_for(place, words, **args)


class TestTheOrder(TestCase):
    def test_a_room_reads_base_facts_season_time_weather(self):
        self.assertEqual(
            lay(river="brook"), ("Base.", "Brook.", "Winter.", "Dusk.", "Rain."))

    def test_each_line_is_the_variant_its_place_chooses_in_its_layer(self):
        def five(name):
            return tuple(f"{name} variant {i}." for i in range(5))
        words = {
            "base": five("Base"),
            "facts": {"coast": five("Coast")},
            "season": {"winter": five("Winter")},
            "time": {"dusk": five("Dusk")},
            "weather": {"raining": five("Rain")},
        }
        for room in ROOMS[:40]:
            with self.subTest(room=room):
                self.assertEqual(
                    lay(place=room, words=words, coast=True),
                    (variant_for(room, "base", None, five("Base")),
                     variant_for(room, "facts", "coast", five("Coast")),
                     variant_for(room, "season", "winter", five("Winter")),
                     variant_for(room, "time", "dusk", five("Dusk")),
                     variant_for(room, "weather", "raining", five("Rain"))),
                )


class TestTheFactLine(TestCase):
    def test_a_coast(self):
        self.assertEqual(
            lay(coast=True), ("Base.", "Coast.", "Winter.", "Dusk.", "Rain."))

    def test_a_river_by_its_grade(self):
        for grade, line in (("brook", "Brook."), ("stream", "Stream."),
                            ("river", "River.")):
            with self.subTest(grade=grade):
                self.assertEqual(lay(river=grade)[1], line)

    def test_a_coast_and_a_river_keep_the_rivers_line_alone(self):
        self.assertEqual(
            lay(coast=True, river="stream"),
            ("Base.", "Stream.", "Winter.", "Dusk.", "Rain."))

    def test_no_fact_lays_no_fact_line(self):
        self.assertEqual(lay(), ("Base.", "Winter.", "Dusk.", "Rain."))


class TestOwnWords(TestCase):
    def test_own_words_stand_in_the_bases_place(self):
        self.assertEqual(
            lay(river="brook", own_words="An old wall runs here."),
            ("Brook.", "Winter.", "Dusk.", "Rain."))

    def test_an_empty_or_blank_text_is_no_words(self):
        for own in ("", "  ", None):
            with self.subTest(own=own):
                self.assertEqual(lay(own_words=own)[0], "Base.")


class TestOwnSeason(TestCase):
    def test_own_season_stands_in_the_season_lines_place(self):
        self.assertEqual(
            lay(own_season="Snow lies deep."), ("Base.", "Dusk.", "Rain."))

    def test_own_season_and_own_words_leave_time_and_weather(self):
        self.assertEqual(
            lay(own_words="A wall.", own_season="Snow lies deep."),
            ("Dusk.", "Rain."))


class TestIndoors(TestCase):
    def test_indoors_lays_no_lines(self):
        cases = (
            dict(),
            dict(coast=True),
            dict(river="brook", weather="foggy"),
            dict(own_words=OWN_TWO),
            dict(own_season="Snow lies deep."),
        )
        for given in cases:
            with self.subTest(**given):
                self.assertEqual(lay(indoors=True, **given), ())


class TestTheWeather(TestCase):
    def test_clear_lays_no_line_where_the_words_hold_one(self):
        self.assertEqual(lay(weather="clear"), ("Base.", "Winter.", "Dusk."))

    def test_no_weather_lays_no_line(self):
        self.assertEqual(lay(weather=None), ("Base.", "Winter.", "Dusk."))


class TestTheCap(TestCase):
    def test_the_cap_and_the_order_lines_give_way_in(self):
        self.assertEqual(MAX_SENTENCES, 5)
        self.assertEqual(GIVE_WAY, ("season", "facts", "time", "weather"))

    def test_a_base_of_one_sentence_lays_all_five_lines(self):
        self.assertEqual(len(lay(river="brook")), 5)

    def test_own_words_of_two_to_six_sentences(self):
        cases = (
            (OWN_TWO, ("Brook.", "Dusk.", "Rain.")),
            (OWN_THREE, ("Dusk.", "Rain.")),
            (OWN_FOUR, ("Rain.",)),
            (OWN_FOUR + " A gate hangs open.", ()),
            (OWN_FOUR + " A gate hangs open. A crow calls.", ()),
        )
        for own, lines in cases:
            with self.subTest(sentences=_sentences(own)):
                self.assertEqual(lay(river="brook", own_words=own), lines)

    def test_own_seasons_sentences_count_as_own_words_do(self):
        self.assertEqual(lay(river="brook", own_season=OWN_THREE), ("Base.", "Rain."))

    def test_never_more_than_five_but_own_words_are_never_cut(self):
        owns = ("", "A wall.", OWN_TWO, OWN_THREE, OWN_FOUR, OWN_FOUR + " A gate. A crow.")
        for own in owns:
            for coast in (False, True):
                for indoors in (False, True):
                    with self.subTest(own=own, coast=coast, indoors=indoors):
                        n = _sentences(own) + len(lay(
                            river="river", coast=coast, indoors=indoors, own_words=own))
                        self.assertLessEqual(n, max(MAX_SENTENCES, _sentences(own)))


class TestCountingSentences(TestCase):
    def test_the_tone_guides_examples(self):
        self.assertEqual(_sentences(
            "Wind pushes snow through the gaps in the shutters. The hearth "
            "holds only grey ash and the smell of old smoke. Frost has crept "
            "along the inside of the door."), 3)
        self.assertEqual(_sentences(
            "Steam rises from a row of drying boots by the fire. Someone "
            "laughs, low, over a dice game."), 2)

    def test_end_marks_and_a_semicolon(self):
        self.assertEqual(_sentences("Is it raining? No!"), 2)
        self.assertEqual(_sentences(
            "South of the wall the grass stands tall; north of it the ground climbs."), 1)

    def test_no_text_is_no_sentence(self):
        self.assertEqual(_sentences(""), 0)
        self.assertEqual(_sentences(None), 0)


class TestNoWords(TestCase):
    def test_a_key_with_no_words_lays_no_line(self):
        self.assertEqual(lay(words=None, coast=True), ())
        self.assertEqual(lay(words={}, coast=True), ())

    def test_a_missing_layer_lays_no_line_for_it(self):
        self.assertEqual(lay(words={"base": ("Base.",)}, river="brook"), ("Base.",))

    def test_a_state_or_a_grade_with_no_line_lays_none(self):
        self.assertEqual(
            lay(river="creek", season="spring", time="dawn", weather="foggy"),
            ("Base.",))

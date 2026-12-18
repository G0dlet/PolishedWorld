"""
Unit tests for the variant a place reads, `world/room_layers.py`
(Biome Fragments Decomposition, Task BF-T3; Biome Fragments Design BF7,
Appendix A; lessons 813, 814).

No database: the function takes a place, a layer, a state and the
variants, and imports nothing of the game. The variants are made up here,
not `forest`'s, so a mended word in `world/room_fragments.py` moves no
test (BF7's consequence is the words', not this module's).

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

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_room_layers
"""
from unittest import TestCase

from world.room_layers import _key, variant_for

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

"""
Unit tests for the fragment library's words, `world/room_fragments.py`
(Biome Fragments Decomposition, Tasks BF-T1 and BF-T2; Biome Fragments
Design BF2, BF3, BF5, BF8; BFD9; Fishing Decomposition, Task FI-T1; Coast
Design SH3).

The module shipped with no key written (BF-T1), so the form is pressed on
small tables made up here as well as on the module: a test that read only
the module, or only the keys the maps state, would have passed while
testing nothing (BFD9). `forest` is written since BF-T2 and `shore` since
FI-T1, and the form holds them whole.

The states a key must have a line for are read from the modules that
define them, so a new season, time of day, weather state or river grade
fails this test until every written key has a line for it (BF3):
`Room.seasons_per_year`, `world.gametime_utils.TIMES_OF_DAY`,
`world.weather.WEATHER_STATES` without `clear` (clear weather has no line,
`typeclasses/rooms.py` `room_states`), and `RIVER_GRADES` beside `coast`.

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheKeys -- the eleven keys are BF2's ten and SH3's `shore`, written out
  here, so a key dropped, added or misspelt in the module is seen; and the
  river's three grades are BF9's.
- TestTheModulesForm -- every key in `FRAGMENTS` has its whole form (BFD9):
  a base, a line for every season, time of day, weather state but `clear`,
  `coast` and river grade, and every variant passes the line rules below.
  Mutants BFM1 (a written key with no line for one weather state), BFM2 (a
  time line that names the moon) and BFM3 (a variant of two sentences).
  And `forest` (BF-T2) and `shore` (FI-T1) are written at all, so their
  words cannot be lost without a failure: the form test passes on a module
  with no key.
- TestTheFormOnMadeUpTables -- the form check itself, on tables made up
  here: a whole key passes, so the check is not stricter than the form; a
  key outside the eleven fails; a key with only some of its words fails even
  when no map states it (BFD9; mutant BFM4, the check reading only the
  keys the maps state); a key a map states and the table lacks fails; a
  missing season, time, weather state, coast, river grade or base fails; a
  state the game does not have fails (a misspelt `rainy` would otherwise
  sit beside a missing `raining` as dead text); variants that are not a
  non-empty tuple of strings fail.
- TestOneSentence -- what "one sentence" means (BF8; STOPP 0, 2026-12-18):
  a capital first, one `.`, `!` or `?` at the end and none before it, no
  line break, no space at either end. Tried on the Tone Guide's own example
  sentences (§5.1, §5.2): each single sentence passes, each text of two or
  more fails.
- TestNoMarkup -- no `$`, `|` or `{` in a variant: a line is sent as
  written, never through the funcparser (BF6), and those are the
  funcparser's, the colour codes' and the string formatter's.
- TestTimeLinesLeaveTheSkyAlone -- a time-of-day line names none of the sun,
  the moon, the stars or the sky (BF8), as whole words, so `stark` and
  `start` pass; a weather line may name the sky.
- TestEveryMapsKeysHaveWords -- every key a room states on a map in
  `world.seed_data.GRID_MAPS` is one of the eleven and has its whole form
  (BF3). It reads the database, read only, as `tests/test_grid_map.py`
  does: flattening a room's prototype searches for its parent `xyz_room`.
  The rooms are read with `tests.test_grid_map.map_rooms`, which leaves an
  edge node out (Large Surfaces LS-T9).
  No room states a `biome` yet, which is why BFD9's made-up tables exist.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_room_fragments
"""
import re
from unittest import TestCase

from django.test import SimpleTestCase

from tests.test_grid_map import attr_value, map_rooms
from typeclasses.rooms import Room
from world import room_fragments
from world.gametime_utils import TIMES_OF_DAY
from world.seed_data import GRID_MAPS
from world.weather import WEATHER_STATES

# BF2's ten and SH3's `shore`, written out so the module is checked against
# the notes and not against itself.
ELEVEN_KEYS = (
    "forest", "jungle", "taiga", "grassland", "savanna",
    "wetland", "tundra", "ice", "desert", "barrens", "shore",
)

SEASONS = tuple(Room.seasons_per_year)
TIMES = tuple(TIMES_OF_DAY)
WEATHERS = tuple(state for state in WEATHER_STATES if state != "clear")
FACTS = ("coast", *room_fragments.RIVER_GRADES)
STATES = {"season": SEASONS, "time": TIMES, "weather": WEATHERS, "facts": FACTS}

MARKUP = frozenset("$|{")
ENDS = ".!?"
SKY_WORDS = re.compile(
    r"\b(suns?|sunlight|sunlit|sunrise|sunset|sunshine|"
    r"moons?|moonlight|moonlit|moonrise|"
    r"stars?|starlight|starlit|starry|"
    r"sky|skies)\b",
    re.IGNORECASE,
)


def one_sentence(text):
    """A capital first, one end mark at the end and none before it (BF8)."""
    return (
        text == text.strip()
        and "\n" not in text
        and text[:1].isupper()
        and text[-1:] in tuple(ENDS)
        and not any(mark in text[:-1] for mark in ENDS)
    )


def variant_errors(where, layer, variants):
    """What is wrong with one state's variants, as readable lines."""
    if not isinstance(variants, tuple) or not variants:
        return [f"{where}: not a non-empty tuple of variants: {variants!r}"]
    errors = []
    for text in variants:
        if not isinstance(text, str) or not one_sentence(text):
            errors.append(f"{where}: not one sentence: {text!r}")
            continue
        if MARKUP & set(text):
            errors.append(f"{where}: markup in {text!r}")
        if layer == "time" and SKY_WORDS.search(text):
            errors.append(f"{where}: a time line names the sky: {text!r}")
    return errors


def keys_to_hold(table, map_keys):
    """BFD9: every key the table has any words for, and every key a map states."""
    return set(table) | set(map_keys)


def form_errors(table, map_keys=()):
    """Everything that keeps `table` from BF5's form, as readable lines."""
    errors = []
    for key in sorted(keys_to_hold(table, map_keys)):
        if key not in room_fragments.BIOME_KEYS:
            errors.append(f"{key}: not one of the eleven keys")
            continue
        words = table.get(key)
        if not isinstance(words, dict):
            errors.append(f"{key}: no words")
            continue
        unknown_layers = set(words) - {"base", *STATES}
        if unknown_layers:
            errors.append(f"{key}: unknown layers {sorted(unknown_layers)}")
        errors += variant_errors(f"{key}.base", "base", words.get("base"))
        for layer, states in STATES.items():
            lines = words.get(layer)
            if not isinstance(lines, dict):
                errors.append(f"{key}.{layer}: not a dict of state to variants")
                continue
            for state in states:
                errors += variant_errors(f"{key}.{layer}.{state}", layer, lines.get(state))
            unknown = set(lines) - set(states)
            if unknown:
                errors.append(f"{key}.{layer}: states the game does not have {sorted(unknown)}")
    return errors


def whole_key(line="Wet leaves lie thick on the path."):
    """A made-up key with its whole form, every variant `line`."""
    return {
        "base": (line,),
        **{layer: {state: (line,) for state in states} for layer, states in STATES.items()},
    }


class TestTheKeys(TestCase):
    def test_the_eleven_keys_are_bf2s_and_the_shore(self):
        self.assertEqual(room_fragments.BIOME_KEYS, ELEVEN_KEYS)

    def test_the_river_grades_are_bf9s(self):
        self.assertEqual(room_fragments.RIVER_GRADES, ("brook", "stream", "river"))


class TestTheModulesForm(TestCase):
    def test_every_written_key_has_its_whole_form(self):
        self.assertEqual(form_errors(room_fragments.FRAGMENTS), [])

    def test_forest_is_written(self):
        self.assertIn("forest", room_fragments.FRAGMENTS)

    def test_shore_is_written(self):
        self.assertIn("shore", room_fragments.FRAGMENTS)


class TestTheFormOnMadeUpTables(TestCase):
    def assertFails(self, table, map_keys=(), expect=""):
        errors = form_errors(table, map_keys)
        self.assertTrue(errors, "the form check let a broken table through")
        self.assertTrue(any(expect in error for error in errors), errors)

    def test_a_whole_key_passes(self):
        self.assertEqual(form_errors({"forest": whole_key()}), [])

    def test_a_whole_key_a_map_states_passes(self):
        self.assertEqual(form_errors({"forest": whole_key()}, ["forest"]), [])

    def test_a_key_outside_the_eleven_fails(self):
        self.assertFails({"meadow": whole_key()}, expect="meadow: not one of the eleven")

    def test_a_half_written_key_fails_though_no_map_states_it(self):
        half = {"base": ("Oaks stand close together.",)}
        self.assertFails({"forest": half}, map_keys=(), expect="forest.season")

    def test_a_key_a_map_states_without_words_fails(self):
        self.assertFails({}, map_keys=["forest"], expect="forest: no words")

    def test_a_missing_line_fails_in_every_layer(self):
        for layer, states in STATES.items():
            for state in states:
                with self.subTest(layer=layer, state=state):
                    key = whole_key()
                    del key[layer][state]
                    self.assertFails({"forest": key}, expect=f"forest.{layer}.{state}")

    def test_a_missing_base_fails(self):
        key = whole_key()
        del key["base"]
        self.assertFails({"forest": key}, expect="forest.base")

    def test_a_missing_layer_fails(self):
        key = whole_key()
        del key["weather"]
        self.assertFails({"forest": key}, expect="forest.weather: not a dict")

    def test_a_state_the_game_does_not_have_fails(self):
        key = whole_key()
        key["weather"]["rainy"] = ("Rain drips from the oaks.",)
        self.assertFails({"forest": key}, expect="['rainy']")

    def test_clear_has_no_line(self):
        key = whole_key()
        key["weather"]["clear"] = ("The air is still.",)
        self.assertFails({"forest": key}, expect="['clear']")

    def test_an_unknown_layer_fails(self):
        key = whole_key()
        key["sounds"] = {"night": ("An owl calls.",)}
        self.assertFails({"forest": key}, expect="unknown layers")

    def test_variants_must_be_a_non_empty_tuple_of_strings(self):
        for bad in (["A list is not a tuple."], (), "A bare string.", (None,)):
            with self.subTest(bad=bad):
                key = whole_key()
                key["base"] = bad
                self.assertFails({"forest": key}, expect="forest.base")


class TestOneSentence(TestCase):
    # Tone Guide §5.1 and §5.2, one sentence each.
    TONE_GUIDE = (
        "Wind pushes snow through the gaps in the shutters.",
        "The hearth holds only grey ash and the smell of old smoke.",
        "Frost has crept along the inside of the door.",
        "The hearth crackles, throwing long shadows across the beams.",
        "The room smells of woodsmoke, wet wool and something simmering in the pot.",
        "Outside, the wind worries at the shutters, but it cannot get in.",
        "Steam rises from a row of drying boots by the fire.",
        "Someone laughs, low, over a dice game.",
        "The pines stand too close together.",
        "Something has stripped the bark from one trunk, high up.",
        "The bar across the door is new oak, still pale where it was cut.",
        "The ward-marks on the lintel are fresh, and the hand that painted them was shaking.",
    )

    def test_the_tone_guides_sentences_are_one_each(self):
        for text in self.TONE_GUIDE:
            with self.subTest(text=text):
                self.assertTrue(one_sentence(text))

    def test_two_or_more_sentences_are_not_one(self):
        texts = (
            "Steam rises from a row of drying boots by the fire. "
            "Someone laughs, low, over a dice game.",
            "The pines stand too close together. "
            "Something has stripped the bark from one trunk, high up.",
            " ".join(self.TONE_GUIDE[0:3]),
            " ".join(self.TONE_GUIDE[3:6]),
        )
        for text in texts:
            with self.subTest(text=text):
                self.assertFalse(one_sentence(text))

    def test_a_semicolon_is_one_sentence(self):
        self.assertTrue(one_sentence("Rain drips from the oaks; the path is mud."))

    def test_the_edges_are_not_one_sentence(self):
        for text in (
            "",
            "rain falls on the oaks.",
            "Rain falls on the oaks",
            "Rain falls...the oaks drip.",
            "Rain falls.\nThe oaks drip.",
            " Rain falls on the oaks.",
            "Rain falls on the oaks. ",
        ):
            with self.subTest(text=text):
                self.assertFalse(one_sentence(text))

    def test_two_sentences_in_a_table_fail(self):
        key = whole_key()
        key["facts"]["coast"] = ("Salt is on the wind. Gulls cry.",)
        errors = form_errors({"forest": key})
        self.assertTrue(any("forest.facts.coast: not one sentence" in e for e in errors), errors)


class TestNoMarkup(TestCase):
    def test_markup_fails(self):
        for text in (
            "Rain drips $state(night, slowly) from the oaks.",
            "Rain drips |bcold|n from the oaks.",
            "Rain drips {from} the oaks.",
        ):
            with self.subTest(text=text):
                key = whole_key()
                key["weather"]["raining"] = (text,)
                errors = form_errors({"forest": key})
                self.assertTrue(any("markup" in e for e in errors), errors)


class TestTimeLinesLeaveTheSkyAlone(TestCase):
    def test_a_time_line_that_names_the_sky_fails(self):
        for text in (
            "The moon hangs low over the oaks.",
            "Moonlight lies pale on the path.",
            "Sunlight slants between the trunks.",
            "Stars show between the branches.",
            "The sky greys above the canopy.",
            "Pale skies show through the branches.",
        ):
            with self.subTest(text=text):
                key = whole_key()
                key["time"]["night"] = (text,)
                errors = form_errors({"forest": key})
                self.assertTrue(any("names the sky" in e for e in errors), errors)

    def test_words_that_only_begin_alike_pass(self):
        key = whole_key()
        key["time"]["dawn"] = ("A stark light starts between the trunks.",)
        self.assertEqual(form_errors({"forest": key}), [])

    def test_a_weather_line_may_name_the_sky(self):
        key = whole_key()
        key["weather"]["snowing"] = ("Snow sifts out of a white sky.",)
        self.assertEqual(form_errors({"forest": key}), [])


class TestEveryMapsKeysHaveWords(SimpleTestCase):
    # Read only: the search for the parent prototype `xyz_room`.
    databases = {"default"}

    def test_every_key_a_map_states_is_written(self):
        keys, rooms = set(), 0
        for zcoord, module in GRID_MAPS.items():
            for node in map_rooms(module, zcoord):
                rooms += 1
                biome = attr_value(node.prototype, "biome")
                if biome is not None:
                    keys.add(biome)
        self.assertTrue(rooms)   # vacuity guard: the maps were read at all
        self.assertEqual(form_errors(room_fragments.FRAGMENTS, keys), [])

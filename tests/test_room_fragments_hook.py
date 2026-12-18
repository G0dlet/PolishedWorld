"""
Unit tests for the fragment library's hook on `Room` (Biome Fragments
Decomposition, Task BF-T6; Biome Fragments Design BF6, BFD3).

`Room.get_display_desc` asks Extended Room's chain first, as every room did
before, and a room with a `biome` gets `world.room_layers.lines_for`'s lines
after the chain's text, joined with one space in one paragraph. Which rung
of the chain answered is named by `Room.desc_source`, a mirror of
`ExtendedRoom.get_stateful_desc`'s order read on the room's cached
Attributes (STOPP 0, a). The text the chain shows is the room's own words
whatever rung answered; a season's description is its own season too, and a
state's description takes its own layer's line away (STOPP 0, b). The
season, the time of day and the weather are the first of their kind in
`room_states`, so a state pinned on the room wins (STOPP 0, 2).

The lines a test expects are taken from `world.room_layers.variant_for` and
`world/room_fragments.py`'s `forest`, layer by layer, not from `lines_for`:
these tests read the words a player will read (BFD7), and a test that
called `lines_for` would agree with the hook by construction.

WHAT EACH CLASS PRESSURES
-------------------------
- TestARoomWithNoBiomeReadsAsBefore -- BF6: a room with no `biome` gives,
  character for character, what `ExtendedRoom.get_display_desc` gives, and a
  literal besides, so a broken path cannot agree with itself. Mutant BFM17
  (a key read for every room).
- TestAKeyedRoom -- BF6's rules on a plain `Room`: the base and its lines
  for an empty `desc` (red before green: nothing at all), own words in the
  base's place and counted as they are shown, own season, no lines indoors
  (BF-T7; Mutant BFM21, the hook reading no `is_indoor`), a pinned
  fog and a pinned clear, the default text read as own words (BFD3), a line
  holding markup shown as written, and a key with no words. Mutants
  BFM16 (grid rooms only), BFM18 (the global weather past a pin), BFM19 (the
  lines through the funcparser) and BFM20 (the base laid beside the default).
- TestTheChainsAnswer -- the mirror names the text the chain shows in
  twelve cases, among them both legacy forms and a pinned season with no
  text of its own, and in three with no seasons defined; and each rung lays
  what STOPP 0 (b) took. A mirror read
  by comparing texts fails the last test.
- TestEveryLook -- the hook holds nothing and writes nothing: two lookers
  and two looks read alike, and a look leaves the room's Attributes and
  tags as they were.
- TestTheMapReadsAsItsPrototypesSay -- `tests/grid_fragment_map.py`,
  spawned: its six rooms read as their prototypes say, each `GridRoom` by
  its coordinate.
- TestTheLooksCost -- runs only with `PW_TIME_LOOK=1`: what one look costs
  beside today's (STOPP 0, 3). It prints and asserts nothing; the figures
  go in the task's *Shipped* line, with the machine they came from.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_room_fragments_hook
    PW_TIME_LOOK=1 evennia test --settings settings.py \\
        tests.test_room_fragments_hook.TestTheLooksCost
"""
import os
import statistics
import time
import unittest
from contextlib import contextmanager
from unittest import mock

from django.db import connection
from django.test.utils import CaptureQueriesContext
from evennia import create_object
from evennia.contrib.grid.extended_room.extended_room import ExtendedRoom
from evennia.utils.test_resources import EvenniaTest

from tests import grid_fragment_map as fragment_map
from tests.test_grid_fragments import _GridFragmentsBase
from world import room_fragments, room_layers

ROOM = "typeclasses.rooms.Room"
WORDS = room_fragments.FRAGMENTS["forest"]
OWN = "Old oaks stand close. Moss greens the stones."
DEFAULT = "You see nothing special."


@contextmanager
def at(season="autumn", time_of_day="morning", weather="raining"):
    """The game's season, time of day and global weather, held still."""
    with mock.patch("world.gametime_utils.get_season", return_value=season), \
            mock.patch("world.gametime_utils.get_time_of_day", return_value=time_of_day), \
            mock.patch("world.weather.get_current_weather", return_value=weather):
        yield


def line(place, layer, state=None, words=WORDS):
    """The variant `place` reads in `layer` and `state`, as a player reads it."""
    held = words[layer] if layer == "base" else words[layer][state]
    return room_layers.variant_for(place, layer, state, held)


def joined(*parts):
    """The text a room shows: its parts with one space between them."""
    return " ".join(parts)


class _RoomBase(EvenniaTest):

    def room(self, desc=None, **attrs):
        """A plain `Room`; `desc=None` keeps the default it is created with."""
        room = create_object(ROOM, key="Clearing")
        if desc is not None:
            room.db.desc = desc
        for key, value in attrs.items():
            room.attributes.add(key, value)
        return room

    def keyed(self, desc="", **attrs):
        return self.room(desc, biome="forest", **attrs)

    def place(self, room):
        return (room.dbref,)

    def look(self, room, looker=None):
        return room.get_display_desc(looker or self.char1)


class TestARoomWithNoBiomeReadsAsBefore(_RoomBase):

    def assertAsBefore(self, room, literal):
        shown = self.look(room)
        self.assertEqual(shown, ExtendedRoom.get_display_desc(room, self.char1))
        self.assertEqual(shown, literal)

    def test_a_plain_desc(self):
        with at():
            self.assertAsBefore(self.room("A clearing."), "A clearing.")

    def test_a_winter_description_in_winter(self):
        room = self.room("A clearing.", desc_winter="Snow fills the clearing.")
        with at(season="winter"):
            self.assertAsBefore(room, "Snow fills the clearing.")

    def test_state_markup_in_its_text(self):
        room = self.room("A clearing. $state(raining, Rain drips.)$state(foggy, Fog.)")
        with at():
            self.assertAsBefore(room, "A clearing. Rain drips.")

    def test_a_biome_of_none(self):
        # As alpha_north's wildcard states it (BF-T5).
        with at():
            self.assertAsBefore(self.room("A clearing.", biome=None), "A clearing.")

    def test_the_default_it_is_created_with(self):
        with at():
            self.assertAsBefore(self.room(), DEFAULT)


class TestAKeyedRoom(_RoomBase):

    def test_an_empty_desc_shows_the_base_and_its_lines(self):
        room = self.keyed()
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                line(here, "base"), line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_own_words_stand_in_the_bases_place(self):
        room = self.keyed(OWN)
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                OWN, line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_own_words_are_counted_as_they_are_shown(self):
        # Four sentences as written, two as shown: counted as written, the
        # cap would take the season and the time away (BF-T4, Carried).
        room = self.keyed("Oaks stand. Moss grows. $state(foggy, Fog hides the path. Nothing moves.)")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Oaks stand. Moss grows.", line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_its_own_season_leaves_the_season_line_out(self):
        room = self.keyed(desc_autumn="Leaves lie thick.")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Leaves lie thick.", line(here, "time", "morning"),
                line(here, "weather", "raining")))

    def test_indoors_there_are_no_lines(self):
        # The room's own words alone, and with none an empty text (BF-T7).
        with at():
            self.assertEqual(self.look(self.keyed(OWN, is_indoor=True)), OWN)
            self.assertEqual(self.look(self.keyed(is_indoor=True)), "")

    def test_a_pinned_fog_reads_whatever_the_global_weather(self):
        room = self.keyed()
        room.add_room_state("foggy")
        here = self.place(room)
        for weather in ("raining", "snowing", "clear"):
            with self.subTest(weather=weather), at(weather=weather):
                self.assertEqual(self.look(room), joined(
                    line(here, "base"), line(here, "season", "autumn"),
                    line(here, "time", "morning"), line(here, "weather", "foggy")))

    def test_a_pinned_clear_lays_no_weather_line(self):
        room = self.keyed()
        room.add_room_state("clear")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                line(here, "base"), line(here, "season", "autumn"),
                line(here, "time", "morning")))

    def test_the_default_text_is_the_rooms_own_words(self):
        # BFD3's known edge: a room dug by hand keeps the default as its own
        # words until its `desc` is emptied or written.
        room = self.room(biome="forest")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                DEFAULT, line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_a_line_holding_markup_is_shown_as_written(self):
        mark = "$state(morning, Owls call.)"
        table = {
            "base": (f"Trees stand. {mark}",),
            "season": {"autumn": (f"Leaves fall. {mark}",)},
            "time": {"morning": (f"Light grows. {mark}",)},
            "weather": {"raining": (f"Rain falls. {mark}",)},
        }
        with mock.patch.dict(room_fragments.FRAGMENTS, {"forest": table}), at():
            self.assertEqual(self.look(self.keyed()), joined(
                f"Trees stand. {mark}", f"Leaves fall. {mark}",
                f"Light grows. {mark}", f"Rain falls. {mark}"))

    def test_the_line_follows_the_text_after_one_space(self):
        room = self.keyed("Old oaks stand close.\n")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Old oaks stand close.", line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_a_key_with_no_words_shows_the_chains_text(self):
        with at():
            self.assertEqual(self.look(self.room(OWN, biome="heath")), OWN)


class TestTheChainsAnswer(_RoomBase):

    # name, Attributes, pinned states, season, time, the text the chain shows
    CASES = (
        ("desc", dict(desc="Own."), (), "winter", "night", "Own."),
        ("an empty desc", dict(desc=""), (), "winter", "night", ""),
        ("no desc", dict(), (), "winter", "night", DEFAULT),
        ("own winter", dict(desc="Own.", desc_winter="Snow."), (), "winter", "night", "Snow."),
        ("night before winter",
         dict(desc="Own.", desc_winter="Snow.", desc_night="Dark."), (), "winter", "night", "Dark."),
        ("foggy before night",
         dict(desc="Own.", desc_foggy="Fog.", desc_night="Dark."), ("foggy",), "winter", "night", "Fog."),
        ("a legacy night_desc never answers",
         dict(desc="Own.", night_desc="Old dark."), (), "winter", "night", "Own."),
        ("a legacy winter_desc answers",
         dict(desc="Own.", winter_desc="Old snow."), (), "winter", "night", "Old snow."),
        ("a pinned spring with no text falls to the season's",
         dict(desc="Own.", desc_winter="Snow."), ("spring",), "winter", "night", "Snow."),
        ("a pinned spring with its text",
         dict(desc="Own.", desc_spring="Buds.", desc_winter="Snow."), ("spring",), "winter", "night", "Buds."),
        ("an empty desc_winter does not answer",
         dict(desc="Own.", desc_winter=""), (), "winter", "night", "Own."),
        ("an empty desc and own winter",
         dict(desc="", desc_winter="Snow."), (), "winter", "night", "Snow."),
    )

    def bare(self, attrs, pinned):
        room = create_object(ROOM, key="Clearing")
        room.attributes.remove("desc")
        for key, value in attrs.items():
            room.attributes.add(key, value)
        for state in pinned:
            room.add_room_state(state)
        return room

    def test_the_mirror_names_the_text_the_chain_shows(self):
        for name, attrs, pinned, season, time_of_day, shown in self.CASES:
            with self.subTest(name), at(season, time_of_day, "clear"):
                room = self.bare(attrs, pinned)
                self.assertEqual(room.get_stateful_desc(), shown)
                _, _, key = room.desc_source(room.room_states)
                self.assertEqual(room.attributes.get(key, room.fallback_desc), shown)

    def test_the_mirror_with_no_seasons_defined(self):
        # The chain's fourth branch: with no seasons every state is a state.
        for attrs, shown in ((dict(desc="Own.", desc_raining="Rain."), "Rain."),
                             (dict(desc="Own.", desc_winter="Snow."), "Snow."),
                             (dict(desc="Own."), "Own.")):
            with self.subTest(shown), at("winter", "night", "raining"):
                room = self.bare(attrs, ())
                room.seasons_per_year = {}
                self.assertEqual(room.get_stateful_desc(), shown)
                _, _, key = room.desc_source(room.room_states)
                self.assertEqual(room.attributes.get(key, room.fallback_desc), shown)

    def test_a_weathers_description_takes_the_weather_line(self):
        room = self.keyed(desc_raining="Rain hammers the bark.")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Rain hammers the bark.", line(here, "season", "autumn"),
                line(here, "time", "morning")))

    def test_a_times_description_takes_the_time_line(self):
        room = self.keyed(desc_morning="Mist lifts off the ground.")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Mist lifts off the ground.", line(here, "season", "autumn"),
                line(here, "weather", "raining")))

    def test_a_states_own_description_stands_in_the_bases_place(self):
        room = self.keyed(desc_flooded="Water stands among the trunks.")
        room.add_room_state("flooded")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Water stands among the trunks.", line(here, "season", "autumn"),
                line(here, "time", "morning"), line(here, "weather", "raining")))

    def test_the_same_text_for_desc_and_season_is_the_seasons(self):
        room = self.keyed("Same.", desc_autumn="Same.")
        here = self.place(room)
        with at():
            self.assertEqual(self.look(room), joined(
                "Same.", line(here, "time", "morning"), line(here, "weather", "raining")))


class TestEveryLook(_RoomBase):

    def held(self, room):
        attributes = sorted((a.key, a.category or "", repr(a.value)) for a in room.attributes.all())
        tags = sorted(room.tags.all(return_key_and_category=True), key=repr)
        return attributes, tags

    def test_two_lookers_and_two_looks_read_alike(self):
        room = self.keyed()
        with at():
            texts = {self.look(room, self.char1), self.look(room, self.char2),
                     self.look(room, self.char1), self.look(room, self.char2)}
        self.assertEqual(len(texts), 1)

    def test_a_look_writes_nothing(self):
        room = self.keyed(OWN, desc_raining="Rain.", coast=True)
        room.add_room_state("foggy")
        before = self.held(room)
        with at():
            self.look(room)
            self.look(room, self.char2)
        self.assertEqual(self.held(room), before)


class TestTheMapReadsAsItsPrototypesSay(_GridFragmentsBase):

    def test_each_room_reads_as_its_prototype_says(self):
        def states(here, fact=None):
            lines = [line(here, "facts", fact)] if fact else []
            return [*lines, line(here, "season", "autumn"),
                    line(here, "time", "morning"), line(here, "weather", "raining")]

        expected = {
            "Glade": lambda here: joined(line(here, "base"), *states(here)),
            "Shore": lambda here: joined(line(here, "base"), *states(here, "coast")),
            "Ford": lambda here: joined(line(here, "base"), *states(here, "stream")),
            "Oakwood": lambda here: joined(fragment_map.OWN_WORDS, *states(here)),
            "Hut": lambda here: "",
            "Bare": lambda here: joined("An empty room.", *states(here)),
        }
        coords = {"Glade": fragment_map.GLADE, "Shore": fragment_map.SHORE,
                  "Ford": fragment_map.FORD, "Oakwood": fragment_map.OAKWOOD,
                  "Hut": fragment_map.HUT, "Bare": fragment_map.BARE}
        with at():
            for name, coord in coords.items():
                with self.subTest(name):
                    room = self.room(coord)
                    self.assertEqual(room.xyz, (*coord, fragment_map.ZCOORD))
                    self.assertEqual(room.get_display_desc(self.char1), expected[name](room.xyz))


@unittest.skipUnless(os.environ.get("PW_TIME_LOOK"), "set PW_TIME_LOOK=1 to time a look")
class TestTheLooksCost(_RoomBase):
    """What one look costs beside today's (STOPP 0, 3): printed, not held."""

    ROUNDS = 15
    LOOKS = 1000

    def test_time_a_look(self):
        today = lambda room: ExtendedRoom.get_display_desc(room, self.char1)
        hook = lambda room: room.get_display_desc(self.char1)
        variants = (
            ("today, no biome", self.room("Old oaks stand close."), today),
            ("hook, no biome", self.room("Old oaks stand close."), hook),
            ("hook, keyed, empty desc", self.keyed(), hook),
            ("hook, keyed, own words", self.keyed(OWN), hook),
        )
        runs = {name: [] for name, _, _ in variants}
        queries = {}
        with at("winter", "dusk", "raining"):
            for name, room, look in variants:
                look(room)
                with CaptureQueriesContext(connection) as seen:
                    look(room)
                queries[name] = len(seen)
            for _ in range(self.ROUNDS):
                for name, room, look in variants:
                    start = time.perf_counter()
                    for _ in range(self.LOOKS):
                        look(room)
                    runs[name].append((time.perf_counter() - start) * 1e6 / self.LOOKS)
        base = statistics.median(runs["today, no biome"])
        for name, _, _ in variants:
            spread = runs[name]
            median = statistics.median(spread)
            print(f"\n{name}: median {median:.0f} µs/look "
                  f"(min {min(spread):.0f}, max {max(spread):.0f}; "
                  f"{median - base:+.0f} µs beside today), {queries[name]} queries", end="")
        print()

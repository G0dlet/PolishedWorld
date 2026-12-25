"""
Unit tests for a refused step's words, `world/room_refusals.py` (Large
Surfaces Decomposition, Task LS-T3; LSD7; Atlas QP22).

The words are held to the fragment library's line rules
(`tests.test_room_fragments.variant_errors`: one sentence, no markup), and
the kinds to the generator's (`tools/atlas_maps.py`): a kind is the sea,
the square left out for the hand-drawn rooms, or a closed cell's biome
key. A form check, `form_errors`, is pressed on tables made up here as well
as on the module, since no map states a kind yet (LS-T4 writes the first),
and a check that read only the maps' kinds would test nothing.

WHAT EACH CLASS PRESSURES
-------------------------
- TestTheKinds -- the kinds a table may hold are the generator's `SEA`,
  `LEFT_OUT`'s and the ten keys it gives a cell, read from its modules
  (`shore` is a room's key and never a cell's, FI-T1); the
  generator's four directions are the commands' four keys; the four kinds
  chosen at STOPP 0 are written.
- TestTheModulesForm -- every kind in `WORDS` passes the form, and `PLAIN`
  is one sentence for each direction.
- TestTheFormOnMadeUpTables -- the check itself: a whole table passes; a
  kind outside the kinds fails; a kind a map states and the table lacks
  fails; a variant of two sentences, markup and an empty tuple fail.
- TestEveryMapsKindsHaveWords -- every kind a room states on a map in
  `world.seed_data.GRID_MAPS` has words. It reads the database, read only,
  as `tests/test_room_fragments.py` does, and reads the rooms with
  `tests.test_grid_map.map_rooms`, which leaves an edge node out (Large
  Surfaces LS-T9).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_room_refusals
"""
from unittest import TestCase

from django.test import SimpleTestCase

from commands.direction_commands import DirectionCmdSet
from tests.test_grid_map import attr_value, map_rooms
from tests.test_room_fragments import one_sentence, variant_errors
from tools import atlas_import, atlas_maps
from world import room_refusals
from world.seed_data import GRID_MAPS

KINDS = frozenset({
    atlas_maps.SEA, *atlas_maps.LEFT_OUT.values(), *atlas_import.BIOME_KEYS.values(),
})


def form_errors(words, map_kinds=()):
    """What is wrong with a table of refusal words, as readable lines."""
    errors = [f"{kind}: not a kind the generator states" for kind in sorted(set(words) - KINDS)]
    errors += [f"{kind}: a map states it and it has no words"
               for kind in sorted(set(map_kinds) - set(words))]
    for kind, variants in sorted(words.items()):
        errors += variant_errors(kind, "refused", variants)
    return errors


class TestTheKinds(TestCase):

    def test_the_kinds_are_the_generators(self):
        self.assertEqual(atlas_maps.SEA, "sea")
        self.assertEqual(set(atlas_maps.LEFT_OUT.values()), {"settlement"})
        self.assertEqual(len(KINDS), 12)

    def test_the_directions_are_the_commands(self):
        cmdset = DirectionCmdSet()
        cmdset.at_cmdset_creation()
        self.assertEqual({cmd.key for cmd in cmdset.commands}, set(atlas_maps.DIRECTIONS))

    def test_stopp_0s_four_are_written(self):
        self.assertEqual(set(room_refusals.WORDS), {"sea", "wetland", "settlement", "forest"})


class TestTheModulesForm(TestCase):

    def test_every_kind_passes(self):
        self.assertEqual(form_errors(room_refusals.WORDS), [])

    def test_the_plain_line(self):
        for direction in atlas_maps.DIRECTIONS:
            with self.subTest(direction=direction):
                line = room_refusals.PLAIN.format(direction=direction)
                self.assertTrue(one_sentence(line))
                self.assertIn(direction, line)
                self.assertFalse(set("$|{") & set(line))


class TestTheFormOnMadeUpTables(TestCase):

    LINE = ("Grey water laps at the stones.",)

    def assertFails(self, words, map_kinds=(), expect=""):
        errors = form_errors(words, map_kinds)
        self.assertTrue(errors)
        self.assertTrue(any(expect in error for error in errors), errors)

    def test_a_whole_table_passes(self):
        self.assertEqual(form_errors({"sea": self.LINE}, {"sea"}), [])

    def test_a_kind_outside_the_kinds_fails(self):
        self.assertFails({"lava": self.LINE}, expect="lava: not a kind")

    def test_a_kind_a_map_states_without_words_fails(self):
        self.assertFails({"sea": self.LINE}, {"sea", "wetland"},
                         expect="wetland: a map states it")

    def test_two_sentences_fail(self):
        self.assertFails({"sea": ("Grey water. Cold stones.",)}, expect="not one sentence")

    def test_markup_fails(self):
        self.assertFails({"sea": ("Grey water laps at |rthe stones.",)}, expect="markup")

    def test_no_variants_fail(self):
        self.assertFails({"sea": ()}, expect="non-empty tuple")


class TestEveryMapsKindsHaveWords(SimpleTestCase):
    # Read only: the search for the parent prototype `xyz_room`.
    databases = {"default"}

    def test_every_kind_a_map_states_has_words(self):
        kinds, rooms = set(), 0
        for zcoord, module in GRID_MAPS.items():
            for node in map_rooms(module, zcoord):
                rooms += 1
                refused = attr_value(node.prototype, "refused") or {}
                kinds.update(refused.values())
        self.assertTrue(rooms)   # vacuity guard: the maps were read at all
        self.assertEqual(form_errors(room_refusals.WORDS, kinds), [])

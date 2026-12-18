"""
Unit tests for the facts of a room's place and an empty `desc` on a spawned
grid map (Biome Fragments Decomposition, Task BF-T5; BF9, BFD3, BFD5).

The map is `tests/grid_fragment_map.py`, added from its module and spawned
as `tests/test_grid_creatures.py` does it, the deploy path (Alpha Runbook
§7). Each room is a `GridRoom`. No hook reads the rooms yet (BF-T6): these
tests read what the spawn wrote.

WHAT EACH CLASS PRESSURES
-------------------------
- TestADescAsTheMapStatesIt -- Biome Fragments Decomposition §4's table,
  held: an empty `desc` is empty on the room after a first spawn and after
  a second, words of the room's own are its `desc`, and a room that states
  no `desc` holds the contrib's *An empty room.* after both. That last is
  Evennia 6.1.0's behaviour, held so that an upgrade that changes it is
  seen: if it fails, read `xyz_room` and §4 again before BFD3's rule is
  loosened. Mutant BFM14 (Glade's `"desc": ""` left out).
- TestTheFactsReachTheirRooms -- BF9, BFD5: `biome`, `coast` and `river`
  reach the rooms that state them, as `world.room_layers.lines_for` takes
  them, and indoors with them.

That the seed's grid pass removes a fact a prototype stops stating is held
in `tests/test_seeding.py` (`TestTheGridPassRemovesWhatAPrototypeNoLongerStates`,
whose Lair states the three and then does not); mutant BFM15.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_fragments
"""
from tests import grid_fragment_map as fragment_map
from tests.test_grid_creatures import _GridCreaturesBase, add, spawn
from typeclasses.gridrooms import GridRoom

FRAGMENT_MAP = "tests.grid_fragment_map"
CONTRIB_DESC = "An empty room."


class _GridFragmentsBase(_GridCreaturesBase):

    def setUp(self):
        super().setUp()
        add(FRAGMENT_MAP)
        spawn()

    def room(self, coord):
        return GridRoom.objects.get_xyz(xyz=(*coord, fragment_map.ZCOORD))


class TestADescAsTheMapStatesIt(_GridFragmentsBase):

    def test_an_empty_desc_is_empty_after_a_first_spawn(self):
        for coord in fragment_map.EMPTY:
            with self.subTest(coord=coord):
                self.assertEqual(self.room(coord).db.desc, "")

    def test_an_empty_desc_is_empty_after_a_second_spawn(self):
        spawn()

        for coord in fragment_map.EMPTY:
            with self.subTest(coord=coord):
                self.assertEqual(self.room(coord).db.desc, "")

    def test_words_of_its_own_are_the_rooms_desc(self):
        self.assertEqual(self.room(fragment_map.OAKWOOD).db.desc, fragment_map.OWN_WORDS)
        spawn()
        self.assertEqual(self.room(fragment_map.OAKWOOD).db.desc, fragment_map.OWN_WORDS)

    def test_a_room_that_states_no_desc_holds_the_contribs_text(self):
        self.assertEqual(self.room(fragment_map.BARE).db.desc, CONTRIB_DESC)
        spawn()
        self.assertEqual(self.room(fragment_map.BARE).db.desc, CONTRIB_DESC)


class TestTheFactsReachTheirRooms(_GridFragmentsBase):

    def facts(self, coord):
        db = self.room(coord).db
        return db.biome, db.coast, db.river

    def test_every_room_has_its_key(self):
        for coord in (*fragment_map.EMPTY, fragment_map.OAKWOOD, fragment_map.BARE):
            with self.subTest(coord=coord):
                self.assertEqual(self.room(coord).db.biome, fragment_map.BIOME)

    def test_a_coast(self):
        self.assertEqual(self.facts(fragment_map.SHORE), ("forest", True, None))

    def test_a_river_by_its_grade(self):
        self.assertEqual(self.facts(fragment_map.FORD), ("forest", None, "stream"))

    def test_a_room_with_no_fact_states_none(self):
        self.assertEqual(self.facts(fragment_map.GLADE), ("forest", None, None))

    def test_indoors(self):
        hut = self.room(fragment_map.HUT)

        self.assertIs(hut.db.is_indoor, True)
        self.assertEqual(hut.db.biome, "forest")

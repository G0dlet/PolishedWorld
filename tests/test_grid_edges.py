"""
The edge node in the test database (Large Surfaces Decomposition LS-T8;
LSD9, LSD16).

The two maps of `tests.grid_edge_atlas`, written by the generator with edge
nodes toward each other, are added from their modules and spawned together,
as the deploy path and LSD16 have it (`tests/test_grid_creatures.py`
`add`, `spawn`).

WHAT EACH CLASS PRESSURES
-------------------------
- TestACrossing -- every step from a room of one cell into a room of the
  other is one exit of its direction's name, and it leads to the room
  standing on that world coordinate on the other map: the target is the
  room's place less the neighbour's origin (LSD10), and the node reads it by
  its own (X, Y). Where the border steps, two rooms step into one node and
  both reach the one room. Mutants LSM22 (the contrib's one-link check put
  back: the map does not parse) and LSM23 (X and Y changed over in the
  generator's target).
- TestAMissingTarget -- a map whose `options` lacks one edge node's
  coordinate fails at `evennia xyzgrid add`, which reloads the grid, naming
  the node, and not later at a spawn.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_grid_edges
"""
import sys
from unittest import mock

from evennia.contrib.grid.xyzgrid.utils import MapParserError

from tests import grid_edge_atlas
from tests.test_grid_creatures import _GridCreaturesBase, add, spawn
from tools import atlas_maps
from typeclasses.gridrooms import GridRoom


class TestACrossing(_GridCreaturesBase):

    def setUp(self):
        super().setUp()
        self.atlas, self.plans = grid_edge_atlas.plans()
        for path in grid_edge_atlas.install(self.addCleanup).values():
            add(path)
        spawn()

    def room(self, world):
        """The room standing on a world coordinate, on its cell's map."""
        for cell, cell_plan in self.plans.items():
            if world in cell_plan.rooms:
                ox, oy = cell_plan.origin
                return GridRoom.objects.get_xyz(
                    xyz=(world[0] - ox, world[1] - oy, grid_edge_atlas.NAMES[cell]))
        raise AssertionError(f"no cell has the room {world}")

    def crossings(self):
        """(room, direction, the room beyond) for each step from one cell into the other."""
        found = []
        for cell, cell_plan in sorted(self.plans.items()):
            for x, y in sorted(cell_plan.rooms):
                for direction, (dx, dy) in atlas_maps.DIRECTIONS.items():
                    if (x + dx, y + dy) in cell_plan.edges:
                        found.append(((x, y), direction, (x + dx, y + dy)))
        return found

    def test_every_crossing_leads_to_the_room_on_its_world_coordinate(self):
        crossings = self.crossings()
        # West's 4 nodes are each reached from two rooms; of East's 5, three are.
        self.assertEqual(len(crossings), 4 * 2 + 3 * 2 + 2)
        for world, direction, beyond in crossings:
            with self.subTest(room=world, direction=direction):
                exits = [e for e in self.room(world).exits if e.key == direction]
                self.assertEqual(len(exits), 1)
                self.assertEqual(exits[0].destination, self.room(beyond))

    def test_two_rooms_step_into_one_node_and_reach_one_room(self):
        shared = 0
        for cell, cell_plan in sorted(self.plans.items()):
            for node in sorted(cell_plan.edges):
                beside = [((node[0] - dx, node[1] - dy), direction)
                          for direction, (dx, dy) in atlas_maps.DIRECTIONS.items()
                          if (node[0] - dx, node[1] - dy) in cell_plan.rooms]
                if len(beside) < 2:
                    continue
                shared += 1
                with self.subTest(map=grid_edge_atlas.NAMES[cell], node=node):
                    destinations = {e.destination for world, direction in beside
                                    for e in self.room(world).exits if e.key == direction}
                    self.assertEqual(destinations, {self.room(node)})
        self.assertEqual(shared, 7)   # West's 4 and East's 3


class TestAMissingTarget(_GridCreaturesBase):

    def test_an_edge_node_missing_from_options_fails_at_the_add(self):
        name = grid_edge_atlas.NAMES[grid_edge_atlas.WEST]
        text = grid_edge_atlas.sources()[grid_edge_atlas.WEST]
        west = grid_edge_atlas.module("tests_missing_edge_west", text)
        edges = dict(west.XYMAP_DATA["options"]["edges"])
        missing = min(edges)
        del edges[missing]
        west.XYMAP_DATA = {**west.XYMAP_DATA, "options": {"edges": edges}}
        self.assertEqual(west.XYMAP_DATA["zcoord"], name)
        with mock.patch.dict(sys.modules, {"tests_missing_edge_west": west}):
            with self.assertRaises(MapParserError) as raised:
                add("tests_missing_edge_west")
        self.assertIn(f"XYZ=({missing[0]},{missing[1]},{name})", str(raised.exception))
        self.assertIn("options['edges']", str(raised.exception))

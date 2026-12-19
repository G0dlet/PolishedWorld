"""
The grid's own legend (Large Surfaces Decomposition LS-T8; LSD9, LSD10,
LSD16; World Grid Design XG10, Appendix A).

`EdgeNode`, the map symbol `E`, stands where a step leaves a generated map's
cell for an open neighbour's: on the neighbour's room's own world
coordinate, one step outside the map's rooms, which LSD10's margin of one
keeps at X and Y of 0 or more. It is never built (its prototype is None, as
the contrib's transition node's). The exit into it, from each room beside
it, is built with the node's target as its destination.

It is the contrib's `MapTransitionNode` with two changes:

- **Any number of links reach it.** Where the border between two cells
  steps, the room beyond it lies north of one room and east of another, and
  both step into it. The contrib allows a transition node one link
  (`xymap_legend.py` `TransitionMapNode.build_links`, Evennia 6.1.0), and
  two nodes cannot stand on one coordinate.
- **Its target is the map's data.** `options["edges"]` names, for the
  node's own (X, Y) on its map, the (X, Y, map) of the room it leads to on
  the neighbour's map. `tools/atlas_maps.py` works it out from the
  neighbour's origin and writes it; nothing is looked up on the neighbour
  at a spawn. A node whose coordinate is not there fails when the map is
  parsed -- at `evennia xyzgrid add`, which reloads the grid -- not at a
  spawn. Rejected: the target worked out from the neighbour's origin at the
  spawn (Appendix A's way, LSD9).

The neighbour must be spawned for the target to exist: maps that border
each other are spawned together (LSD16).

A map module that has edge nodes imports the class --
`from world.maps.legend import EdgeNode` -- and states
`"legend": {"E": EdgeNode}` in its `XYMAP_DATA`: the one import a
generated map has, and only a map with edge nodes has it, so a map without
them is plain data as LSD2 has it. This module imports the contrib's
legend, which needs Django's settings, so a test that runs such a map runs
under `evennia test` and not plain `unittest`.

`tests/test_grid_map.py` holds the form on every map (each target a room
of a map in `GRID_MAPS`, with a node back); `tests/test_grid_edges.py`
crosses the border in the test database.
"""

from evennia.contrib.grid.xyzgrid.utils import MapParserError
from evennia.contrib.grid.xyzgrid.xymap_legend import MapNode, MapTransitionNode


class EdgeNode(MapTransitionNode):
    """A step into an open neighbour's room, on the neighbour's map (LSD9)."""

    symbol = "E"

    def build_links(self):
        # MapNode's own: the transition node's allows one link (LSD9).
        MapNode.build_links(self)
        if (self.X, self.Y) not in self.xymap.options.get("edges", {}):
            raise MapParserError("has no target in the map's options['edges'] (LSD9).", self)

    def get_spawn_xyz(self):
        return tuple(self.xymap.options["edges"][(self.X, self.Y)])

"""
Grid rooms and grid exits (World Grid Design XG7; Foundation Decomposition
XG-T1, XGD9).

The XYZGrid contrib builds its rooms and exits from two prototypes,
`xyz_room` and `xyz_exit` (`evennia/contrib/grid/xyzgrid/prototypes.py`).
Out of the box they name the contrib's own `XYZRoom` and `XYZExit`, which
sit straight on `DefaultRoom` and `DefaultExit` and know nothing of this
project. `server/conf/settings.py` points both prototypes here instead
(`XYZROOM_PROTOTYPE_OVERRIDE`, `XYZEXIT_PROTOTYPE_OVERRIDE`), so every room
and exit `evennia xyzgrid spawn` makes is one of these two classes.

Both classes live in one module on purpose. A manager's family query
(`GridRoom.objects.get_xyz(...)`) only sees the subclasses this process has
imported; one module means one import registers both.

No shared mixin is written (XG7). The two classes share nothing that a
mixin would hold: each is the contrib's class put in front of the project's
class of the same kind, and the order is the whole point.
"""

from evennia.contrib.grid.xyzgrid.xyzroom import XYZExit, XYZRoom

from .exits import Exit
from .rooms import Room


class GridRoom(XYZRoom, Room):
    """
    A room on the grid that is also the project's `Room`.

    Which parent each method comes from (tests/test_grid_room.py locks this):

    - From `XYZRoom`, because it is first: `return_appearance` (the minimap
      above the room, when it is on) and `get_display_name` (builders see
      `name[#id(x,y,z)]`, players see the name). `Room.get_display_name`
      (rooms.py) only calls `super()` today, so nothing of the project's is
      lost by letting the contrib's win. The `objects` manager is the
      contrib's `XYZManager`, which is what `get_xyz` and `filter_xyz` need.
    - From `GridRoom` itself: `get_extra_display_name_info`, which says
      nothing, because the contrib's name already holds the dbref (below).
    - From `Room`: `get_display_desc`, which asks Extended Room's chain
      first, so seasonal and time-of-day descriptions work in grid rooms as
      in the nine rooms, and lays the fragment library's lines after it for
      a room with a `biome` (Biome Fragments BF6, BF-T6).
    - From `Room`: `at_object_creation` (the default desc, the echo rate),
      `at_object_receive` and `at_object_leave` (the room panel pushes,
      the creatures' turn and pursuit, the corpse sweep), and
      `get_display_exits`,
      `get_display_characters` and `get_display_things`, which the contrib
      does not define.

    The other order, `GridRoom(Room, XYZRoom)`, is a valid MRO too, which is
    why a test has to hold it: `Room.get_display_name` would win and builders
    would lose the coordinates on the room's name.
    """

    # The minimap is off in the foundation (XG8). The contrib reads, in
    # order, a `map_display` kwarg, the map's own `options["map_display"]`
    # and last this attribute (xyzroom.py:453), so a single map can still
    # turn it on in its options once Adam has seen it in telnet and the
    # webclient. Set here rather than in each map, so a new map that says
    # nothing is off too: the webclient has no pane for the map yet (BACKLOG).
    map_display = False

    def get_extra_display_name_info(self, looker=None, **kwargs):
        """
        Nothing: the room's name already shows a builder its dbref.

        Evennia 6.1.0's room template prints the name and then this method's
        `(#id)` for a builder (objects.py `return_appearance`,
        `get_extra_display_name_info`). The contrib's `get_display_name` was
        written before that and puts the dbref in the name itself
        (xyzroom.py `get_display_name`), so a builder read
        `The Stile[#8(1,0,alpha_north)](#8)`. Found by XG-T4's walk. A
        player is shown neither.

        Args:
            looker (Object, optional): who is looking.
            **kwargs: unused.

        Returns:
            str: always empty.
        """
        return ""


class GridExit(XYZExit, Exit):
    """
    An exit on the grid that is also the project's `Exit` (XGD9).

    From `Exit`: `at_failed_traverse`, which keeps Evennia's "You cannot go
    there." from a body that has collapsed, lies senseless or is on the
    ground. From `ObjectParent`, through `Exit`: `at_object_delete`, which
    pushes the room's panel when the exit is deleted (a re-spawn that drops
    an exit deletes it).

    From `XYZExit`: the `objects` manager (`XYZExitManager`), `create` with
    coordinates, and `xyz`, `xyz_destination`, `xyzgrid`, `__str__` and
    `__repr__`. No name is defined both by `XYZExit` and by `Exit` or
    `ObjectParent` today, so the order shows in no method yet. It is still
    the room's order, contrib first, and a test holds it, so that a name
    added to `Exit` later resolves the way it does on `GridRoom`.
    """

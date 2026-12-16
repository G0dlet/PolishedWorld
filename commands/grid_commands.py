"""
commands/grid_commands.py
=========================
The builders' grid commands (World Grid Foundation Decomposition, Task
XG-T2; XGD3): the xyzgrid contrib's `teleport`, `open` and `map`, and not
its `goto`.

GridCmdSet holds three of the contrib's four commands
(evennia/contrib/grid/xyzgrid/commands.py). CharacterCmdSet adds it right
after `super().at_cmdset_creation()`:

- `CmdXYZTeleport` and `CmdXYZOpen` subclass Evennia's `CmdTeleport` and
  `CmdOpen` and keep their keys (`@teleport`, `@open`) and their locks
  (`perm(teleport) or perm(Builder)`, `perm(open) or perm(Builder)`), so
  added after the default set they replace the defaults. Added before it,
  the default set's own commands would replace them.
- `CmdMap` (key `map`, `cmd:perm(Builders)`; the `perm` lockfunc reads the
  plural as `Builder`, evennia/locks/lockfuncs.py:130) shows a grid map as
  text. No other command in the character's set answers to `map`.

An argument that is not a coordinate does what it did before: each
command's `parse` reads it as a coordinate only when it holds all of `(`,
`)` and `,`, and otherwise searches by name or #dbref globally, as the
default does. Neither overrides `func`. So the rooms that are not on the
grid are reached as before, and a room whose name held all three
characters would have to be reached by #dbref.

`CmdGoto` (key `goto`, alias `path`, `cmd:all()`) is left out on purpose:
whether a survival game walks for its player is a design question, not an
installation's (XGD3; OQ-XG11). That is why this is a cmdset of the
project's own and not the contrib's `XYZGridCmdSet`, which adds all four.
"""

from evennia import CmdSet
from evennia.contrib.grid.xyzgrid import commands as xyzcommands


class GridCmdSet(CmdSet):
    """The contrib's `teleport`, `open` and `map`, without `goto` (XGD3)."""

    key = "grid_cmdset"

    def at_cmdset_creation(self):
        self.add(xyzcommands.CmdXYZTeleport())
        self.add(xyzcommands.CmdXYZOpen())
        self.add(xyzcommands.CmdMap())

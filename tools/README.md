# tools — development tools outside the game

Nothing in `world/`, `commands/`, `typeclasses/`, `server/` or `web/`
imports anything here, and no census reads this folder. `tools/sim/` has
a README of its own; `mutate.py` and the specs in `mutants/` are described
in `mutate.py`'s docstring.

The two tools below read `docs/PolishedWorld_System_Map.md` against
something real: its seam table against the code, its diagram against
Mermaid's parser (Combat Close-out Decomposition COD6). Both report and
never gate: nothing in the game or the suite runs them, and a row of the
map can still be wrong until someone does.

## `check_seams.py` — the seam table against the code

    python3 tools/check_seams.py                  # from the repository root

For every symbol in the map's *Load-bearing seams* table it prints where
the code uses it, with file and line; the *Consumers* column is read
against that by eye. The standard library alone, importing nothing of the
game: any shell with Python 3.10 runs it. Status 0 whatever it finds, 1
only when the map cannot be read. Its tests are `tests/test_check_seams.py`;
how a row is read and how a symbol is matched stand in its docstring.

## `check_mermaid.mjs` — the diagram through its parser

    node tools/check_mermaid.mjs                  # the System Map
    node tools/check_mermaid.mjs path/to/other.md

Every ```` ```mermaid ```` block in the file is given to `mermaid.parse()`
under jsdom, `mermaid@12.4.1` and `jsdom@31.3.0`, pinned in the script.
They are not in the repository: each run installs them into a fresh
directory under the system's temporary directory and removes it after,
interrupted or not. It needs Node `^22.22.2 || ^24.15.0 || >=26.0.0`
(jsdom's own range) and the npm registry. A run takes about six seconds
once npm's own cache holds the packages, about half a minute with an empty
cache.

| Status | Means |
| --- | --- |
| 0 | every block parses |
| 1 | a block does not parse: the parser's own message, under the line where the block opens |
| 2 | nothing could be tried: no file, no block in it, a Node outside the range, no `npm`, an install that failed, or a package that would not load |
| 127 | no Node at all: the shell's `node: command not found`, since the script cannot start |

The parser's "line N" counts the block without its `%%` comment lines,
which Mermaid removes before it parses; the stretch of text it quotes is
what finds the place. To move a version, change it in the script, in a
commit of its own, and run the map through it.

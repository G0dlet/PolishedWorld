# tools — development tools outside the game

Nothing in `world/`, `commands/`, `typeclasses/`, `server/` or `web/`
imports anything here, and no census reads this folder. `tools/sim/` has
a README of its own; `mutate.py` and the specs in `mutants/` are described
in `mutate.py`'s docstring.

The first two tools below read `docs/PolishedWorld_System_Map.md` against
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

## `due.py` — what a task's files make due

    python3 tools/due.py world/recipes.py world/prototypes.py   # from the repository root

The first line of a task's STOPP 0, and run again before its commit. Given
the files the task will change, it prints the BACKLOG entries not DONE
whose *Trigger* names one of them, or a name defined in one; the mutants
that aim at one of them and do not match exactly once; and the places where
the System Map cites one of them by line number, each with the line that
stands there now. It reports and never gates: status 0 whatever it finds, 1
only when the BACKLOG, the map or the specs' folder cannot be read. The
standard library alone (Python 3.11, for `tomllib`). What it does not see —
a trigger in words, a folder, a pattern — stands in its docstring. Its
tests are `tests/test_due.py`.

## `atlas_probe.py` — a map generator's Full export, measured

    python3 -I tools/atlas_probe.py path/to/Full.json             # the report
    python3 -I tools/atlas_probe.py path/to/Full.json --json      # the same, as JSON
    python3 -I tools/atlas_probe.py path/to/Full.json --room-m 100

The atlas spike's reader (Atlas Design §16 step 1; World Grid Design
OQ-XG2). It reads one *Export → JSON → Full* file from Azgaar's Fantasy Map
Generator and prints its provenance; whether the fields Atlas QP2 reads are
present, and which QP10 strikes; the units and kilometres to a pixel; the
land cells' areas; whether the generator's own lookup — the nearest packed
cell point — lands in the polygon a point lies in (Atlas QQ5), over the
whole map and close to every cell's edges; and the size and parse time of
QP2's slim extraction, built in memory. It decides nothing: Atlas QQ2,
how many rooms a cell holds, is read off Adam's own world, and `--room-m`
only prints what a room size would give on the map read.

The standard library alone, importing nothing of the game. Run it with
`python3 -I`: an export is somebody else's file. Status 0 when the report
is printed, whatever it found; 1 when the file is not a Full export. What
it takes from the generator, read at v1.162.0, stands in its docstring with
file and line. Its tests are `tests/test_atlas_probe.py`.

## `atlas_import.py` — the frozen extraction, written

    python3 -I tools/atlas_import.py path/to/Full.json world/atlas/knagoz.map
    python3 -I tools/atlas_import.py path/to/Full.json world/atlas/knagoz.map --out other.json

The atlas's importer (Atlas Design §16 step 2; Large Surfaces Decomposition
LSD1, LS-T1). It reads a Full export and the `.map` it was made from, and
writes `world/atlas/knagoz.json`: the land cells' rows with the biome as
the project's key, the water cells' ids and points, the lakes with their
cells, the named lore, and the provenance with both files' sha256. A land
biome with no row in its table stops it; nothing QP10 strikes is written;
the same export gives the same bytes. Its `read()` gives the extraction
back and refuses a file out of form, for the generator and the tests.

The standard library alone, importing nothing of the game and nothing of
`atlas_probe.py`: under `python3 -I` one tool cannot import another, so the
constants they share are copied, and the tests hold the copies equal.
Status 0 when the file is written, 1 when it is not. Its tests are
`tests/test_atlas_extraction.py`.

## `atlas_maps.py` — a cell of the extraction as rooms, and its map module

    python3 -m tools.atlas_maps                       # the open maps' plans, from the repository root
    python3 -m tools.atlas_maps knagoz_4116           # a map by name, beside the open cells
    python3 -m tools.atlas_maps --write               # write the open maps' modules into world/maps/
    python3 -m tools.atlas_maps --write knagoz_4115   # one map's module

The large surfaces' generator (Large Surfaces Decomposition LS-T2, LS-T4;
LSD2–LSD8, LSD10–LSD13, LSD16). It reads `world/atlas/knagoz.json` through
`atlas_import.read()` and, for a cell, works out its world rooms in one
frame of 500 m rooms, X east and Y north, a room's centre deciding its cell;
which rooms are coast (a step into the sea); what each room refuses and
why — `sea`, a closed land cell's biome key, or the kind of a square left
out; where its edge nodes stand, toward the open cells only; and the map's
origin, its least room less one step. A cell with a river or beside a lake
raises, naming the BACKLOG entry. Without `--write` it prints each map's
plan in a line.

With `--write` it writes each map's module into `world/maps/` (or `--into`
a directory): the map string, a wildcard prototype stating every field of
`world.maps.ROOM_OWN_DATA` with the cell's `biome`, `atlas_cell` and
`height` and an empty `desc`, and a one-line prototype for each room that
differs — a coast room, named a shore, and a room that refuses a step. The
modules are committed, and `tests/test_atlas_maps.py` holds each open map's
module equal to what the generator writes, to the byte: after a change to
the generator or the extraction, write the maps again and commit the diff.
A plan with edge nodes is refused until the edge node's class (LS-T8).

A map's name, its cell's point, the open maps, the square left out and a
room's names are written once at the top of the file (`MAPS`, `OPEN`,
`LEFT_OUT`, `NAMES`, `COAST_NAMES`). It imports `tools.atlas_import`, so it
runs as a module from the repository root; it needs SciPy, as the grid
does. The extraction is the repository's own file, so `-I` is not needed
as it is for an export. Status 0 when every plan is printed or module
written, 1 when a name is unknown or a cell cannot be planned or named. Its
tests are `tests/test_atlas_maps.py`.

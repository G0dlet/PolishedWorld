# PolishedWorld — Large Surfaces Decomposition (the peninsula generated from the atlas: the extraction, the generator, a cell's edge, the home cell, what stands in the rooms, the five cells out to players: LS-T)

> **Rev 15 · 2026-12-25** — a dated note at LSD5, docs only, with `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 1 (new), Biome Fragments Design Rev 7, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230. No choice is rewritten, and the status stays DONE.
> **Rev 14 · 2026-12-20** — **DONE**, docs only, on `main`, in the commit that closes the large surfaces (LS-T12), with Lessons Rev 44, Evennia Reference Rev 57, Testing Reference Rev 44, the System Map Rev 23, BACKLOG Rev 188, World Grid Design Rev 17, the Atlas note Rev 9, Biome Fragments Design Rev 6, the Alpha Runbook Rev 35, roadmap Rev 129, `docs/system_designs/HANDOFF.md` Rev 54 and README Rev 205: the status line, LS-T12's *Shipped* line, and what §12 carried, each taken. **Choices at LS-T12's STOPP 0** (Adam, 2026-12-20, each as recommended): the twenty lesson candidates sorted (thirteen lessons, 829–841; four recurred; two are facts about Evennia); L6.2's four findings read in the same pass; two BACKLOG entries and an annotation from §12's *For LS-T12*; Adam's reading at dusk carried as not given, and his reading at night, given at STOPP 1, written under OQ-BF8; a §41 in Testing Reference. **Choices at STOPP 1** (Adam, 2026-12-20, each as recommended): three BACKLOG entries whose triggers the peninsula reaches, each read and none taken.
> **Rev 13 · 2026-12-20** — docs only, on `main`, with the Alpha Runbook Rev 34, roadmap Rev 128, `docs/system_designs/HANDOFF.md` Rev 53 and README Rev 204: the status line, LS-T11's *Shipped* line, three lesson candidates (18–20) and what LS-T12 carries (§12). **The branch is merged and tagged, and the peninsula is on the box** (LSD16): `623268e` (PR #51, tree `5a5a90d`), `alpha-20261220`, deployed on `pw-alpha` on 2026-12-20 with 18 min 47 s down. **Choices** (Adam, 2026-12-20, each as recommended): the mutant specs left as they stand, with a BACKLOG entry at LS-T12; the tag, the stop that morning, the seed after the start, and `alpha-20261218` in the same deploy. LS-T12 is next.
> **Rev 12 · 2026-12-19** — docs only, on `main`, with the Alpha Runbook Rev 32, World Grid Design Rev 16 and README Rev 201: the status line, LS-T10's *Shipped* line and one lesson candidate (17). **The box is measured** (LSD16 d) on a restored copy of the night's database in a scratch directory, the live database and the running instance untouched: the five cells added in 7.6 s and spawned in 788.6 s (13 min 9 s) at a peak of 460 MB, the seed 140.8 s, and the first `look`, which reads the grid, 4.2 s — the last three each about twice the sandbox's. **Choices at LS-T10's STOPP 0** (Adam, 2026-12-19, each as recommended): the five cells, not 4115 alone; a copy never started, measured from `evennia shell`; the live game kept first by `nice` and `choom`; the seed timed too; one docs commit; and L6.2's restore rehearsal first, since it was not yet run. LS-T11 is next.
> **Rev 11 · 2026-12-19** — docs only, on `main`, with README Rev 200: the status line, LS-T9's *Shipped* line and one lesson candidate (16). LS-T9's one commit is on `feature/large-surfaces` as `8540640`, not merged, and the home machine's database has the peninsula's five cells spawned and seeded. **Choices at LS-T9's STOPP 0** (Adam, 2026-12-19, each as recommended): how the tests that read a map's rooms leave the edge nodes out, the join's seed tests with the first map and the cell alone, the tests named alone pinned to 4115 alone, and DRM99 left to LS-T11, each tried in the sandbox before it was put to him. Found at the home spawn, and put in the line: the server was running beside it. LS-T10 is next.
> **Rev 10 · 2026-12-19** — docs only, on `main`, with README Rev 199: the status line, LS-T8's *Shipped* line and one lesson candidate (15). LS-T8's one commit is on `feature/large-surfaces` as `f093056`, not merged; 4115's module is unchanged, so the home machine's database needed nothing. **Choices at LS-T8's STOPP 0** (Adam, 2026-12-19, each as recommended): the class's home, `world/maps/legend.py`, and `options["edges"]` keyed by the node's own (X, Y) with the target as a tuple, each tried in the sandbox before it was put to him. Found building, and put in the line: the counts in `ls_t2.toml`'s header had gone stale, and LS-T9 meets edge nodes in the tests that walk every map's nodes. LS-T9 is next.
> **Rev 9 · 2026-12-19** — docs only, on `main`, with README Rev 198: the status line, LS-T7's *Shipped* line and one lesson candidate (14). LS-T7's one commit is on `feature/large-surfaces` as `b02c4fa`, not merged, and the home machine's database has 4115 spawned again with its creatures. **Choices at LS-T7's STOPP 0** (Adam, 2026-12-19, each as recommended): where — the block rule, a rabbit to a block of 6 and a wolf to one of 12; how many — two rabbits with no wait, a wolf with The Den's six hours; the range — the den and every room of its map within two steps, tagged by the den's world coordinate; the table beside `RESOURCES`; the mutants LSM20–LSM21. Found building, and put in the line: a room picked for both species in 4116, and ranges cut short at the peninsula's coasts and edges.
> **Rev 8 · 2026-12-19** — docs only, on `main`, with Biome Fragments Design Rev 5, BACKLOG Rev 185 and README Rev 197: the status line, and under *Carried* (§12) two commits made between LS-T6 and LS-T7 and Adam's answers to his two objections from LS-T5's walk. On `feature/large-surfaces`, not merged and no task's: `53e117c` (ten variants to a `forest` state) and `ae9fc8a` (twenty), each pushed from the home clone (Adam, 2026-12-19) with the tree the sandbox gave. **Choices** (Adam, 2026-12-19, each as recommended): `forest` goes from five variants to a state to ten, then to twenty, with `variant_for` unchanged; the refused steps keep their words (LSD7 and QP22 stand). No code or map changes with this revision; the home database needed `evennia reload` and no spawn.
> **Rev 7 · 2026-12-19** — docs only, on `main`, with README Rev 196: the status line, LS-T6's *Shipped* line and one lesson candidate (13). LS-T6's one commit is on `feature/large-surfaces` as `558049d`, not merged, and the home machine's database has 4115's 125 nodes laid. **Choices at LS-T6's STOPP 0** (Adam, 2026-12-19, each as recommended): `forest`'s table — the nine prototypes and their blocks' sides — the rows as `GRID_NODES` in the map's module, and the seed id on the world coordinate under the map's name — each in the *Shipped* line, tried in the sandbox before it was put to him. Trying the rows found one thing §9 did not say: the grid reads and compares only a module's `XYMAP_DATA`, so the rows needed no spawn at home, a `reload` and a seed. LS-T7 is next.
> **Rev 6 · 2026-12-19** — docs only, on `main`, with README Rev 195: the status line, LS-T5's *Shipped* line, Adam's reading of the cell under *Open questions* and one lesson candidate (12). LS-T5's one commit is on `feature/large-surfaces` as `02edc41`, not merged, and the home machine's database has 4115 spawned and joined (LSD16 e). **Choices at LS-T5's STOPP 0** (Adam, 2026-12-18, each as recommended): the join as two seed rows, Open Heath as its room, `settlement` kept on the square's three other sides, the hedge north of Cairn and Shepherd's Lee, and a spawn with no coordinate — each in the *Shipped* line, tried in the sandbox before it was put to him. Trying the join found two things §8 did not say, put at the same STOPP: the seed raised where a row's other map had no rooms, and the generator still stated a reason on the joined side. LS-T6 is next.
> **Rev 5 · 2026-12-18** — docs only, on `main`, with README Rev 194: the status line, LS-T4's *Shipped* line and one lesson candidate (11). LS-T4's one commit is on `feature/large-surfaces` as `27a555a`, not merged. **Choices at LS-T4's STOPP 0** (Adam, 2026-12-18): the module's layout, the room's name, the map's `options`, the write command and the drift check, the new fields' defaults, and how the seed's tests and two censuses meet a second map — each as recommended but the name, each in the *Shipped* line, tried in the sandbox before it was put to him. **The name otherwise than recommended:** a coast room is named a shore, and a river's room will have a name of its own when the river is built (LSD8). LS-T5 is next.
> **Rev 4 · 2026-12-18** — docs only, on `main`, with README Rev 193: the status line, LS-T3's *Shipped* line and one lesson candidate (10). LS-T3's one commit is on `feature/large-surfaces` as `d9afdbb`, not merged. **Choices at LS-T3's STOPP 0** (Adam, 2026-12-18, each as recommended): the field's name, the words' module and form, the commands' home, the plain line and what a body that cannot walk is told, and the words for `sea`, `wetland`, `settlement` and `forest` — each in the *Shipped* line, tried in the sandbox before it was put to him. All four kinds are written now, where LS-T3's approach named `sea` and `wetland`, so LS-T4's form test has no exception. LS-T4 is next.
> **Rev 3 · 2026-12-18** — docs only, on `main`, with README Rev 192: the status line, LS-T2's *Shipped* line and one lesson candidate (9). LS-T2's one commit is on `feature/large-surfaces` as `265d2b3`, not merged. **Choices at LS-T2's STOPP 0** (Adam, 2026-12-18, each as recommended): the functions' names, the tables `MAPS`, `OPEN` and `LEFT_OUT`, how the generator reaches the importer's reader, and the kinds a refusal states — each in the *Shipped* line, tried in the sandbox before it was put to him. Writing the tests found one thing the decomposition did not say: a cell at the map's edge has no boundary there, so a search that grows until it finds none of the cell's rooms does not end; the generator raises for such a cell (35 of 5,975 land cells, none near the peninsula). LS-T3 is next.
> **Rev 2 · 2026-12-18** — docs only, on `main`, with README Rev 191: the status line, LS-T1's *Shipped* line and two lesson candidates (7, 8). LS-T1's one commit is on `feature/large-surfaces` as `432f0df`, not merged. **Choices at LS-T1's STOPP 0** (Adam, 2026-12-18, each as recommended): the columns, where the extraction's reader lives, what is shared with `tools/atlas_probe.py`, and `world/atlas/README.md`'s row — each in the *Shipped* line, tried in the sandbox before it was put to him. Reading the export before the STOPP found two things LSD1 did not say: 62 of the 2,107 water cells are a lake's, and the export gives a lake's cells as a count; the probe's extraction drops the marker whose id is 0. The extraction is therefore built otherwise than LSD1 and §4 describe it in three places, and the *Shipped* line says how. LS-T2 is next.
> **Rev 1 · 2026-12-18** — first version, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Design.md` Rev 15, the Atlas note Rev 8, `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 4, Evennia Reference Rev 56, roadmap Rev 125, BACKLOG Rev 184, `docs/system_designs/HANDOFF.md` Rev 50 and README Rev 190. Decomposes Stage 6's fourth sub-step, the large surfaces (World Grid Design XG2, XG10), after the fragment library was built (Biome Fragments Decomposition Rev 9). Seventeen choices (LSD1–LSD17; Adam, 2026-12-18, each as recommended, at nine STOPPs) and twelve tasks (LS-T1–LS-T12) in six components. **In short:** the game reads a frozen extraction of the atlas that also holds the water cells' points; a tool writes one map module to an open cell and the modules are committed; a room is a 500 m square in one world frame; where the neighbour is sea or closed land there is no exit and the room says why; rivers and lake shores are not built; the home cell is 4115, and the hand-drawn rooms stand in one square of it; nodes are laid one to a block; the peninsula's five cells go to the alpha's box in one deploy. Every choice was tried in the sandbox before it was put (§4, Appendices A–F). No code is written by this document.
> **Canonical:** `docs/PolishedWorld_Large_Surfaces_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_World_Grid_Design.md` XG4–XG6, XG9, XG10 and Appendix A; `docs/system_designs/PolishedWorld_Atlas_Design.md` QP1–QP8, QP12–QP15, QP22–QP24, QQ2, QQ4–QQ6 and §16 steps 2–4; `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` BF2, BF4, BF9, BF11 and OQ-BF2; `docs/PolishedWorld_Biome_Fragments_Decomposition.md` §10, BFD3 and BFD5; `docs/PolishedWorld_Evennia_Reference.md` §14.2, §14.3 and §14.12–§14.16; `docs/PolishedWorld_Alpha_Runbook.md` §7.
**Status:** **DONE** (Rev 14). LSD1–LSD17 are locked. LS-T1–LS-T9 are delivered on `feature/large-surfaces` as `432f0df`, `265d2b3`, `d9afdbb`, `27a555a`, `02edc41`, `558049d`, `b02c4fa`, `f093056` and `8540640`, merged into `main` as `623268e` by PR #51 (tree `5a5a90d`), tagged `alpha-20261220` and deployed on `pw-alpha` on 2026-12-20 (LS-T11); two commits of words stand between LS-T6 and LS-T7, `53e117c` and `ae9fc8a` (§12). LS-T10, a measurement, and LS-T12, the close, are delivered as documents on `main` (§11). LS-T11, the suite, the merge and the deploy, is delivered (§11). *(Until Rev 14 this line read IN PROGRESS, with LS-T12 next.)*
**Feature branch:** `feature/large-surfaces` — one branch, one merge. Create it with `git switch -c feature/large-surfaces --no-track origin/main`, when LS-T1 writes code. Each task's *Shipped* line, and LS-T10's and LS-T12's documents, go on `main`.
**Rough scope:** twelve tasks, of which eight write code or data (LS-T1–LS-T4, LS-T6–LS-T9), one is a join played in the game (LS-T5), one is a measurement on the alpha's box (LS-T10), one is the suite, the merge and the deploy (LS-T11) and one is the documents (LS-T12). About fourteen to eighteen hours: three to four sessions at 5 h/week. Two new tools under `tools/`, one data file under `world/atlas/`, five map modules and a legend module under `world/maps/`, two modules under `world/`, four commands, and three fields in `world.maps.ROOM_OWN_DATA`. The alpha's box is spawned once, at LS-T11, with the server stopped (LSD16).
**Philosophy:** skynda långsamt — one cell walked on the home machine before five are generated, and the box measured before a stop is promised.
**Labels:** LSD (this document's choices, §2), LS-T (tasks), LSM (mutations). The components are LS1–LS6. Open questions stay in their notes' series: OQ-XG, QQ and OQ-BF. A `grep -rnE` for `LSD[0-9]`, `LS-T`, `LSM[0-9]` and `\bLS[0-9]` over `docs/`, `AGENTS.md`, `typeclasses/`, `server/`, `world/`, `commands/`, `tests/` and `tools/` gave no hit at `d4b38f2`, before they were used.

---

## 1. What the large surfaces are

The smallest thing that lets a player walk out of the hand-drawn rooms into land the atlas describes: the peninsula of five cells (Atlas QQ4) as five grid maps of 500 m rooms (QQ2b's leaning), every room a `GridRoom` that reads `forest`'s words from the fragment library, with the sea and the bog refusing a step in words, springs to drink from, and the borders between the cells crossed anywhere.

What it is not: rivers and lake shores (LSD8), the sea as rooms, boats and swimming (LSD7), a spawn beside a running server (LSD16), `goto` and `path` for players (OQ-XG11), a zone level (BF10), `mountain` from height (QQ13), a border that blends in words (QP8, OQ-BF6), words for any key but `forest` (BF3), the climate offset (QP16–QP17), the lore pass (QP19–QP21), or the bog — the first milestone, which is opened later by generating its four cells.

---

## 2. The source, and seventeen choices this document makes

Adam, 2026-12-18, at the home machine, from the handoff for the large surfaces' decomposition, each as recommended. LSD1 at STOPP 0's point 1, LSD2 at point 2, LSD3–LSD7 at point 3, LSD8 at point 4, LSD9–LSD10 at point 5, LSD11–LSD13 at points 6 and 7, LSD14–LSD15 at point 8, LSD16 at point 9, LSD17 at STOPP 1. Each was tried in the sandbox before it was put (§4).

- **LSD1 — The generator reads a frozen extraction, `world/atlas/knagoz.json`, and nothing else.** It is written by a new `tools/atlas_import.py` from the Full export, and holds Atlas QP2's fields for the 5,975 land cells, **and the id and point of each of the 2,107 water cells**, with the rivers, lakes, routes, burgs and markers `tools/atlas_probe.py` keeps. The biome is the project's key by BF2's table, which lives in the importer (QP12); the height is raw (BF4). JSON with sorted keys and compact separators, so the same export gives the same bytes. Its provenance is the generator's version, the seed, the `.map`'s sha256 and the export's sha256; the map's id is written down and keyed on by nothing (QP3). A test holds the schema and that no struck field (QP10) is present. **Why the water cells:** a room's cell is the nearest cell point (QQ5), and with the land cells' points alone a coast cell swells into the sea — 5,986 rooms on the peninsula against 2,377 (§4, Appendix A). The 1,325 water cells that touch land gave the same answer as all of them on 480,000 points round the peninsula and 518,400 over the map; all are kept, for 18 kB, so that the file does not rest on that argument. *Rejected:* the generator reading the Full export — 12 MB of third-party data outside the repository, so neither a test nor a fresh clone could work a map out again (Atlas QG3). *Rejected:* the probe's extraction as it stands — land cells only.
- **LSD2 — The generator is a tool, `tools/atlas_maps.py`, that writes map modules into `world/maps/`, and the modules are committed.** A module is plain data, as `alpha_north.py` is; the grid reads it at every load and works nothing out. A change to the generator or to the extraction is a diff in a map before a deploy (XG4). A test runs the generator on the extraction and holds its output equal to the committed modules, so the two cannot drift. The server needs neither the extraction nor the generator. A module is small because `biome`, `atlas_cell` and `height` are the cell's and stand in the map's wildcard; only a room that differs — a coast room, a room at the cell's edge — has a prototype of its own (Appendix B: five modules, 21.7 kB). *Rejected:* a module that works the map out at import. The grid compares a map's data with what it stored at every load and builds the path matrix again when they differ (`xyzgrid.py:168`), so a rounding difference or a new SciPy could change a map on the box with no commit behind it; every load would pay SciPy's import, the extraction's parse and each cell's build; and there would be no diff to read.
- **LSD3 — One world frame, its origin at the atlas's south-west corner; a room is a 500 m square and its centre decides its cell.** X grows east and Y north. At 1 km a pixel (QQ2a) and rooms of 500 m (QQ2b) Knagoz is 3,840 × 2,160 coordinates, none negative: world room (wx, wy) covers the atlas's x from wx × 0.5 km and its y down from (2,160 − wy) × 0.5 km, since the generator's y grows south. The peninsula lies at X 2209–2287 and Y 961–1007. A map's X and Y are the world's less the map's origin (XG10; LSD10). *Rejected:* the frame's origin at the atlas's own top-left corner with Y negative northward — it works, and every coordinate a builder reads would carry a sign for no gain.
- **LSD4 — Four directions.** A generated room links north, south, east and west, as `alpha_north` does. The five cells' rooms hang together so: one component to a cell and one for the peninsula (§4). *Rejected:* eight — nearly twice the exits, and the exits are what a spawn pays for (World Grid Design §3).
- **LSD5 — `coast` is a step into the sea.** A room states `coast` when a neighbour in one of the four directions lies in a water cell of the ocean: 152 rooms on the peninsula (211 if the diagonals counted). It is then the same room that refuses the step, so the line about the shore and the refusal agree. **Only the sea counts:** `forest`'s coast lines speak of salt, kelp and the wash of the sea (`world/room_fragments.py`), so a lake's shore may not read them (LSD8). *(Rev 15, 2026-12-25: the rule stands, and its 152 rooms are to be rooms of their own — the biome key `shore`, with words of its own, and `coast` kept (Coast Design SH1–SH3). `forest`'s coast lines are then read by no room. LSD7 stands as well: the sea still refuses (SH5).)*
- **LSD6 — `atlas_cell` and `height` are the cell's.** Every room of a map states the cell's id in the extraction and its raw height (BF9, BF4), alike throughout the cell (Atlas QP7's leaning); no interpolation. The id is trusted within one extraction (QP4): a re-import generates the maps again, and a spawn writes the field again. Both join `ROOM_OWN_DATA` at LS-T4 (BFD5).
- **LSD7 — Where the neighbour is sea or closed land there is no exit, and the room says why (Atlas QP22).** No link is drawn. The room states a field of its own data — direction to the kind of thing in the way, as `{"west": "wetland", "south": "sea"}`: `sea`, or the neighbouring cell's biome key. Four direction commands on the character, **one to a direction**, answer with the kind's words when no exit of that name is there; the words are looked up at the step, as a fragment is at a look, so a changed word is a `reload` and no spawn. Tried in the test database (§4, Appendix C): an exit wins over the command by `north` and by `n`; `west` with no exit gave the room's reason; `south` with none gave a plain line. One command with the four directions as aliases was replaced whole by the room's single exit, so that form is not used. The field's name, the words' module and the commands' home are LS-T3's STOPP 0. **The sea is not rooms in this slice.** The extraction keeps every water cell's id and point (LSD1), so a sea cell can later be generated as a map like a land cell, and the coast room's refusal becomes an edge node — with boats (Fishing Design's slice 4); swimming has no note that owns it, and both are BACKLOG entries (Rev 184). *Rejected:* no exit and nothing more — Evennia's *Command 'west' is not available*, the invisible wall QP22 forbids. *Rejected:* an exit that always refuses — the grid's link must lead to a node, so every refused step would need a room or a node in the sea or the bog. *Rejected:* the sea as rooms now — hundreds of rooms with nothing to do in them until there are boats.
- **LSD8 — `river` is not built now; the generator refuses a cell it cannot yet write.** Every generated room states `river: None`. The generator raises, naming the BACKLOG entry, for a cell that holds a river (`r` not 0) and for one that borders a lake. No river cell lies within 40 km of the peninsula either way in x and y — neither in its five cells nor in the bog's four — so no generated cell could show a river line for a long while, the thresholds (OQ-BF2) would be set with no river room read, and the rasterisation's three edge cases would be tested on maps that are never spawned (lessons 817 and 266). OQ-BF2 stays open, with the figures of §4 and Appendix D; the trigger is the first cell with a river or a lake shore that is to be opened. `forest`'s fifteen river lines stay in the library. *Rejected:* building it now with thresholds at a flux of 75 and 200 — 624 cells `brook`, 448 `stream` and 159 `river` over the map, and every generated map whole from the start, for one or two tasks whose result is first seen after the bog.
- **LSD9 — The edge node is `EdgeNode(MapTransitionNode)`, and its target is data in the map's `options`.** The class lifts the contrib's check that a transition node has one link (`xymap_legend.py:506–507`), as Appendix A of World Grid Design tried. The map's `options` name, for each edge node's own coordinate, the neighbour's map and the room's coordinate on it; the generator works it out, and the node looks nothing up on the neighbour at a spawn. A form test on every generated map, with no database, holds that each edge node's target is a room on the neighbour's map and that the neighbour has a node back. Tried on two real cells with the project's `GridRoom` and `GridExit` (§4, Appendix E): 841 rooms, 58 of 58 crossings. *Rejected:* the target worked out from the neighbour's origin at the spawn (Appendix A's way) — it needs the neighbour's map loaded or a shared table, and a fault is seen at a spawn and not in the form test.
- **LSD10 — A map's origin is its cell's least room, less one step in X and in Y — always.** World Grid Design's Appendix A found that a map's origin is the least of its rooms *and* its edge nodes. Held as a rule, that moves the origin when a neighbour is opened later; every room of the map then changes coordinate, and the next spawn deletes the rooms and makes new ones, with all that stands in them. An edge node lies at most one step outside a room, so a margin of one, kept whether or not a node stands there, is enough, and an opened cell's rooms stand still when the bog or the sea is opened beside it. *Rejected:* Appendix A's rule.
- **LSD11 — The map size test counts rooms.** `MAX_SIDE = 25` (`tests/test_grid_map.py:80`, asserted at `:162–163`) becomes a ceiling of 625 rooms on a map's nodes, as XG5 was changed to at World Grid Design Rev 12. The peninsula's largest cell is 579 rooms spanning 29 × 33. Changed at LS-T4, with the first generated map.
- **LSD12 — The home cell is 4115, and the hand-drawn rooms stand in one square of it.** Old Temple and the hand-drawn rooms have their place in cell 4115 (Atlas QP24), which is the climate's baseline (QP16): it lies in the middle of the peninsula and borders the other four, it has the harbour (the burg Maidwick) for boats to come, and it is the smallest, 405 rooms. One 500 m square of it is left with no generated room, and that square is the settlement — the nine rooms and `alpha_north`; towns and houses keep rooms of their own size (Adam, Atlas QQ2b). The square is the one at the cell's point, world (2249, 989); every room within three steps of it, the diagonals too, is the cell's. **The join goes north first:** the square's north neighbour, world (2249, 990), has its `south` into `alpha_north`'s top row, and that room its `north` back; the square's other three sides state a reason (LSD7) until a join is drawn there. Whether the join is an edge node or a seed row with a grid room at both ends — `GRID_EXITS` takes one today (`world/seed_data.py`) — is LS-T5's STOPP 0. *Rejected:* 4114 (the burg Oldhome) — the name suits the temple, but the cell is the largest and lies against the bog, so a newcomer would start at the frontier's edge and farthest from the peninsula's east. *Rejected:* a named exit (`path`) from a generated room into the hand-drawn rooms, with no square left out — the way back has no direction that is true, and the rest of the world walks by direction alone.
- **LSD13 — One cell first, then four; a map's name is written once.** The whole chain is built for 4115 — extraction, generator, map, a spawn on the home machine's development database and a walk — and the other four cells are then a task that generates data (LS-T9). QQ4 stands: all five are open when the peninsula goes to players. The maps are `knagoz_4114`, `knagoz_4115`, `knagoz_4116`, `knagoz_4117` and `knagoz_4257`; a cell's id holds within one extraction only (QP4), so the name is not changed at a re-import: the generator keeps a table from a map's name to its cell's point, and a test fails when the point no longer finds the cell. *Rejected:* all five in the first task — 841 rooms took 134 s to spawn in the sandbox, and a fault in the generator is found more cheaply on 405 rooms than on 2,376.
- **LSD14 — Resources: a table by biome key, one node to a block, laid by the seed.** `world/room_resources.py` (BF11) holds, for a key, a node prototype and a block's side; only `forest` is filled now. The world frame is cut into blocks of that side, and in each block the place's hash picks one room, as `variant_for` picks a variant (`world/room_layers.py:108`): a guarantee where a share of rooms is an average, and nothing moves when a neighbouring cell is opened, since the blocks are the world frame's. The generator writes the nodes into the map module as plain rows, and the seed's grid pass lays them as it lays `GRID_NODES` today (`world/seeding.py:273`): a node that exists is skipped, a stranded one reported. A seed id is built on the world coordinate. **Springs are one to a block of 8 × 8:** 51 on the peninsula and never more than ten steps to water (§4, Appendix F). The peninsula has no river and no lake; its cells' flux is 11–16, under the generator's river threshold of 30, which suits springs. `forest`'s other rows use only the nine node prototypes that exist, so each source has its sinks already (pillar 1); their numbers are content and are LS-T6's STOPP 0. *Rejected:* a free scatter — one room in 36 gave up to sixteen steps between waters and twice as many springs in one cell as in another. *Rejected:* water as terrain and not an object (Water Design VP8) — written for recycled wilderness rooms; a grid room is stored and a resource in it is an object (XG9), so `drink` and `refill` work with no new code. *Rejected:* `GRID_NODES` rows written by hand.
- **LSD15 — Creatures in a generated cell are a task of their own.** They stand in a map's prototypes already (`spawn_creatures`, OQ-XG12); where rabbits and wolves belong in a generated cell, and how many, is LS-T7's STOPP 0.
- **LSD16 — Maps that border each other are released and spawned together, with the server stopped.** Tried (§4, Appendix E): a map with edge nodes spawned alone, its neighbour not spawned, raised `DoesNotExist` and left 405 rooms with no exits; spawned again once both stood, it was whole. So (a) the Alpha Runbook §7 holds as it stands — a backup, the server stopped, `add` for each new module, a `spawn` with no coordinate, the start, and the seed lays the nodes; (b) a map has edge nodes only toward cells in the same commit — the generator holds the list of open cells, so 4115 built alone has none, and they come when the other four are added, its rooms standing still by LSD10; (c) a form test holds that every edge node's neighbour map is in `GRID_MAPS`; (d) the box is measured before a stop is promised — LS-T10 spawns 4115 on a restored copy in a scratch directory on the box, as L6.2's rehearsal does, and times the spawn and a `look`, the live database untouched; (e) the peninsula goes to the box in one deploy, all five cells; only the home machine's database has 4115 alone; (f) a later change to one map is spawned alone, `evennia xyzgrid spawn "(*,*,<map>)"` — 21–53 s in the trial. Reckoned from the sandbox and not the box: 841 rooms took 134.5 s the first time, so the peninsula's 2,376 are somewhat over six minutes with the server down, and an unchanged spawn of everything somewhat over two. Adam: six minutes for five cells is a cheap price, and adding cells while the server runs can be looked at if it becomes a problem (BACKLOG, Rev 184). *Rejected:* one cell at a time to the box — players would meet a refusal by the sea in the middle of the forest, and each cell would cost a stop. *Rejected:* a spawn beside the running server — rejected at XG-T8, and nothing here changes its reasons.
- **LSD17 — Six components, twelve tasks, one decomposition.** §5. The reasons (LS-T3) come before the first map, since every room of 4115 that faces the sea or a cell not yet generated needs the field, and the map would otherwise be written twice. `EdgeNode` comes at LS-T8: a cell alone has no edge nodes (LSD16), and the class is tried twice already. The resources come after Adam has walked the cell, so their numbers are put against something seen. *Rejected:* two decompositions, the first cell and the peninsula — the choices are shared, and the second document would mostly point at the first. *Rejected:* the generator as one task — the rasterisation, the module writer and the first map do not fit in ninety minutes.

---

## 3. Verified source anchors (read 2026-12-18, `main` at `d4b38f2`, tree `4c8d439`; Evennia `v6.1.0` as installed by pip)

- `evennia/contrib/grid/xyzgrid/xyzgrid.py`: `maps_from_module` `:111`; `reload` `:136`, which reads each map from its module again and compares it with the stored data at `:168`; `spawn` `:239`, taking `xyz` with `*` as a wildcard, which makes the rooms of every map it is given (`:270–272`) before the exits of any (`:275–277`).
- `evennia/contrib/grid/xyzgrid/launchcmd.py` `_option_spawn` `:294`: `evennia xyzgrid spawn` with no argument spawns every map, and with `(X,Y,Z)` the coordinates named, `*` a wildcard and Z the map's name.
- `evennia/contrib/grid/xyzgrid/xymap_legend.py`: `TransitionMapNode` `:457`, its `get_spawn_xyz` `:487` and its `build_links` `:503`, which raises at `:506–507` when the node has more than one link; `MapTransitionNode` `:1178`.
- `evennia/objects/objects.py:3536`: an exit's command set has priority 101, so an exit's command wins over a character's command of the same key or alias; two commands are the same to a merge when their keys and aliases share a word (`evennia/commands/command.py:249–264`).
- `world/maps/__init__.py:75` `ROOM_OWN_DATA`, thirteen fields, the last three `biome`, `coast` and `river`.
- `world/seed_data.py:329` `GRID_MAPS`; `GRID_EXITS` and `GRID_NODES` below it, each row with a coordinate `(x, y, zcoord)` at one end. `world/seeding.py:273` `_seed_grid`.
- `tests/test_grid_map.py:80` `MAX_SIDE = 25`, asserted at `:162–163`.
- `world/room_layers.py:108` `variant_for`, `:129` `lines_for`; `typeclasses/rooms.py:317` `fragment_lines`.
- `world/survival_ticker.py:24` `BASE_RATES = {"hunger": 1, "thirst": 2}`, a tick every 600 s (`server/conf/at_server_startstop.py:29`); `world/water.py:16` `DRAUGHT = 15`, `:20` `SOURCE_DRAUGHTS = 3`; the waterskin's `max_charges` 5 (`world/prototypes.py:267`). A full gauge of 100 lasts 500 real minutes; a drink at a source restores 45.
- `typeclasses/resources.py:48` `is_water_source`; a `ResourceNode` regrows when it is read (`_update_regen`) and has no script.
- `world/atlas/README.md`: the Full export of 2026-12-18, 12,131,262 bytes, sha256 `229567246fcbb052d2928bb48018850b4b9285bd3a16d5bcd078eea81cc36d73`. The copy read here hashed the same.

**Not read:** how the generator makes the packed cells' points again from a `.map` at a load (Biome Fragments Decomposition §10); the alpha's box; `evennia xyzgrid delete`.

---

## 4. What was run

All on 2026-12-18 in Claude's sandbox: a clone of `main` at `d4b38f2`, `pip install --break-system-packages evennia==6.1.0 scipy==1.17.0`, Python 3.13, two cores, SQLite; the Full export staged from Adam's machine and hashed. The scripts are the appendices, verbatim; none is in the repository. A time is the sandbox's and varies by run.

**The export, read by `tools/atlas_probe.py`.** 8,082 packed cells, 5,975 of them land, so 2,107 water; 1 km a pixel; the containment rule (QQ5) with no mismatch on 96,984 points.

**The rasterisation (Appendix A).** The five cells are 4114, 4115, 4116, 4117 and 4257.

| Cell points used | Rooms on the peninsula, a room's centre deciding | The same, its corner deciding |
|---|---|---|
| All 8,082 | 2,377 (579, 405, 436, 540, 417) | 2,381 |
| The land cells' only | 5,986 | 5,942 |

The documents' 2,372 (Atlas QQ4, QQ2b; World Grid Design XG10) is the cells' area times four — 593 km² — and not a rasterisation; with the settlement's square left out (LSD12) the peninsula is 2,376 rooms. The extraction, written with sorted keys and compact separators: 654,328 bytes with the land cells alone, 701,284 with every water cell's id and point, 683,582 with those beside land; two runs gave the same sha256 each.

**The modules (Appendix B).** One module to a cell, written by a draft generator — the map string, the origin, the edge nodes and the coast rooms; its frame is the draft's, with Y negative, from before LSD3.

| Cell | Rooms | Span with its edge nodes | Coast rooms | Edge nodes | Module |
|---|---|---|---|---|---|
| 4114 | 579 | 29 × 33 | 25 | 32 | 4,984 bytes |
| 4115 | 405 | 28 × 22 | 25 | 56 | 4,266 |
| 4116 | 436 | 30 × 24 | 23 | 55 | 4,330 |
| 4117 | 540 | 28 × 29 | 42 | 34 | 4,310 |
| 4257 | 417 | 26 × 24 | 37 | 36 | 3,803 |

21,693 bytes in all, about a hundred lines each; a cell was built in about 90 ms; a second run with `PYTHONHASHSEED=7` gave the same five sha256. At an import, SciPy took about 190 ms and the extraction's parse about 100 ms.

**The frame, the coast and the edge (Appendix C).** In LSD3's frame the peninsula's rooms lie at X 2209–2287 and Y 961–1007. Over four directions the 2,377 rooms are one component, and each cell's rooms one. 152 rooms have a step into a water cell (211 with the diagonals), every such cell of the ocean *Windy*. 31 rooms have a step into closed land, all in 4114, toward the wetland cells 4113 and 3967. In the test database, with one command to a direction on the character: `north` and `n` with an exit there moved the character; `west` and `w` with none gave the room's reason; `south` gave the plain line. With one command keyed `north` and the other directions as its aliases, a room's one exit `north` replaced the whole command, and `west` gave *Command 'west' is not available*.

**The rivers (Appendix D).** 308 rivers over 1,231 land cells. A river cell's flux: least 30, quartile 47, median 74, upper quartile 129, 90th percentile 233, most 900; a land cell with no river has at most 98. The peninsula's five cells have no river and a flux of 11–16. No river cell lies within 40 km of (1115, 575) in x and in y. A course is a list of cells; the line between the cells' points, laid at 500 m, gave 49,084 river rooms, 4–99 to a river cell (median 35), with three edge cases: 4,160 in water cells, 2,266 in a land cell that is neither end of the line's segment, and 1,210 diagonal steps along a line; nine cell references in the rivers' lists lie outside the packed cells. Thresholds of 75 and 200 would make 624 cells `brook`, 448 `stream` and 159 `river`. The extraction names five lakes.

**Two real cells as two maps (Appendix E).** Cells 4115 and 4116, the project's `GridRoom` and `GridExit`, in the test database.

| | |
|---|---|
| Rooms and exits | 841 of 841, 3,226 exits |
| Crossings between the cells | 58 of 58 to the right room; 23 edge nodes a map |
| Add and load (parse and matrix) | 0.7 s |
| First spawn | 134.5 s |
| Second spawn, unchanged | 47.7 s |
| A step across the border, the project's hooks on | 14 ms |

A character walked across and back by `south` and `north`, and a `look` in a generated room gave `forest`'s lines. Then one map at a time:

| Step | Time | What it gave |
|---|---|---|
| 4115 alone, its neighbour not spawned | 14.8 s | raised `DoesNotExist`; 405 rooms, no exits |
| 4116 alone | 61.9 s | 841 rooms, 1,671 exits, 29 of 58 crossings |
| 4115 alone, again | 53.1 s | 3,226 exits, 58 of 58 |
| 4116 alone, again, unchanged | 21.0 s | nothing changed |

**The home square and the springs (Appendix F).** Cell 4115's point is world room (2249, 989), with every room within three steps of it in the cell; its burg, Maidwick, lies at (2248, 1000). On the peninsula's 2,376 rooms:

| Rule | Springs | Steps to the nearest: median, 90th percentile, most | A cell holds |
|---|---|---|---|
| A free scatter, one room in 36 | 53 | 4, 8, 16 | 7–15 |
| One to a block of 6 × 6 | 85 | 3, 5, 8 | 12–25 |
| A free scatter, one room in 64 | 38 | 5, 9, 16 | 5–12 |
| One to a block of 8 × 8 | 51 | 4, 7, 10 | 5–15 |

**Not run:** a spawn on the alpha's box or on the home machine; a `look` timed on either; a map with the reason field; the seed laying nodes from a map module; the whole peninsula spawned at once.

---

## 5. Dependency graph

```
LS1  T1
LS2  T1 ─> T2 ─> T4;  T3 ─> T4
LS3  T4 ─> T5
LS4  T5 ─> T6 ─> T7
LS5  T4 ─> T8 ─> T9;  T7 ─> T9
LS6  T9 ─> T10 ─> T11 ─> T12
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): LS-T1 LSM1–LSM3, LS-T2 LSM4–LSM8, LS-T3 LSM9–LSM11, LS-T4 LSM12–LSM14, LS-T5 LSM15–LSM16, LS-T6 LSM17–LSM19, LS-T7 LSM20–LSM21, LS-T8 LSM22–LSM25. LS-T9 writes data and is pressed by LS-T4's and LS-T8's tests; LS-T10–LS-T12 have none. The runs are made in the cloud sandbox (Adam, 2026-11-24). Every `old` in every spec is counted after every task that touches its file (lesson 500).

**Nothing is merged before LS-T11.** A task's *Shipped* line is written in the task's own turn.

**The names and the lines below are proposals.** Each is taken at its task's STOPP 0.

---

## 6. Component LS1 — The extraction

### Task LS-T1 — The importer and the frozen extraction
- **Goal:** `world/atlas/knagoz.json` is in the repository, written by `tools/atlas_import.py` from the Full export, and a test holds its form (LSD1; Atlas QP1–QP3, QP10, QP12, §16 step 2).
- **Dependencies:** none. The Full export is Adam's (`~/Downloads/Knagoz Full 2026-12-18-11-23.json`); it is staged, hashed against `world/atlas/README.md` and read with `python3 -I`.
- **Approach:** new `tools/atlas_import.py`, the standard library only, importing nothing of the game: it reads the export, maps the generator's biome to the project's key by BF2's table — a row for each of the twelve land biomes, so a biome with no row fails — and writes the land cells' columns, the water cells' ids and points, the rivers, lakes, routes, burgs and markers, and the provenance, with sorted keys and compact separators. It takes the `.map`'s path for the hash. STOPP 0 takes the columns' names, whether the extraction's reader is a function in `world/atlas/` or the tools' own, and what of `tools/atlas_probe.py`'s `extraction` is shared and what is left as the probe's measure. `world/atlas/README.md` gains the file's row.
- **Testing:** new `tests/test_atlas_extraction.py`, no database, on the committed file and on a small made-up export in the test: the schema; 5,975 land cells and 2,107 water cells; every land cell's biome is one of `BIOME_KEYS`; none of QP10's struck fields or tables is present; the provenance names the seed and the two hashes, and the `.map`'s hash is that of `world/atlas/knagoz.map`; writing the made-up export twice gives the same bytes.
- **Red before green:** neither the tool nor the file exists.
- **Mutations (LSM1–LSM3):** a struck field let through; the water cells left out; a biome with no row mapped to a default.
- **In-game check:** none; nothing in the game reads the file.
- **Commit:** `feat(atlas): the importer and the frozen extraction (LSD1, QP2)`
- **Shipped (Rev 2):** `432f0df` on `feature/large-surfaces`, tree `f88c8e9`, parent `f3d44e1`; pushed from the home clone (Adam, 2026-12-18) with the tree the sandbox's commit gave. A `git am` on a clean clone of `main` at `f3d44e1` gave the same tree; a fresh clone from GitHub was not made, since GitHub answered 503 through the sandbox's proxy three times. **Two things found in the export before STOPP 0**, each read field by field (lesson 791). (1) Of the 2,107 water cells, 62 are a lake's and 2,045 the sea's (`pack.features`' `type`), and a lake's `cells` in the export is a count (2, 1, 30, 26 and 3), so with the water cells' ids and points alone the generator could tell neither LSD5's sea from a lake nor LSD8's cell beside a lake. (2) `tools/atlas_probe.py`'s `named()` keeps a row only when its `i` is true, so it drops marker 0 (*Rothwark*, a volcano): 121 markers of 122. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) **The columns:** the probe's thirteen, in its order — `i, p, c, area, biome, h, r, fl, coast, haven, temp, prec, routes` — with `biome` as BF2's key; `coast` is 1 when a neighbour is a cell of the sea, 1,271 land cells, where the probe's `t == 1` gives 1,388, 117 of them beside a lake alone, which LSD5 does not allow; the water cells are `[i, p]` (`water_columns`); each lake is written with the ids of its cells, 62 in all; every marker is kept. *Rejected:* a third column of feature ids on every water cell — 2,107 values for 62 facts, and LSD1's *id and point* changed. (b) **The reader is the tools' own:** `read()` in `tools/atlas_import.py`, beside the writer and the form it checks; the test reads the file with it, and the generator will. *Rejected:* a module under `world/atlas/` — code in the game's tree that nothing in the game imports, where LSD2 says the server needs neither the extraction nor the generator. (c) **Nothing is shared with the probe by import:** tried — under `python3 -I` one tool cannot import another (`No module named 'tools'`), so the importer copies `SEA_LEVEL`, QP10's two lists and the export's top-level keys, and the test holds the copies equal to the probe's. The probe is unchanged; its `extraction()` stays its measure, marker 0 and all. *Rejected:* the importer importing the probe, which could then not be run with `-I` on somebody else's file. (d) **`world/atlas/README.md`** gains the file's row — the command, 744,730 bytes, the sha256 `707f0d7cb036cf8f663921c49132b295e90c34811a82c134461c2a823d5b8227`, the counts — and a paragraph on what the file holds; the opening no longer says the importer does not exist. `tools/README.md` gains a section for the importer. **Built otherwise than LSD1 and §4 describe.** The lakes are written with their cells and not as the probe keeps them; `coast` is the sea's alone; 122 markers, not the probe's 121. The provenance holds the generator's description, version, seed, map's name, id, size and export time, the distance and height settings, and both sha256. The file is 744,730 bytes, not §4's 701,284: the biome is a key and no longer an index, and the lakes' cells, marker 0 and a closing newline are added. Written twice, with `PYTHONHASHSEED` unset and at 7, it gave the same sha256; the rows of the peninsula's five cells and of cell 2 were read against the export field by field; Adam's other export of 2026-12-18 (`11-03`) gave a file that differs in the provenance alone — the export time, the map's id, the export's hash and the units' settings, which were changed between the two. **Tests:** `tests/test_atlas_extraction.py`, 20, no database: `TestTheTable` (2: twelve rows to the ten keys, and a biome with no row raises `UnknownBiome` naming it), `TestTheImporter` (12, on a made-up 3 × 3 export with sea, a lake, five land cells, a river off the cells at -1, marker 0 and every struck field: the land rows, the water cells, `coast` by the sea and not by the lake, a lake's cells, the lore, the river's -1 kept, no struck field, the provenance, the same bytes from a reordered export, `main` writing what `read` accepts, `read` refusing four files out of form, and the constants equal to the probe's) and `TestTheCommittedFile` (6: written in the one form, 5,975 and 2,107 cells whose ids are 0–8,081, every biome a key, the five lakes' 62 cells water, no struck field, and the provenance — the seed, the version, `knagoz.map`'s sha256 and an export hash that `world/atlas/README.md` names). **Red before green:** without the module the test module failed to import. With `tests.test_atlas_probe` and `tests.test_room_fragments` as neighbours, 60 OK in the sandbox under `evennia test`. **Mutations:** `tools/mutants/ls_t1.toml`, in the code commit: LSM1 (the pack's `provinces` let through) 2, LSM2 (the water cells left out) 2, LSM3 (a biome with no row read as `forest`) 1; all killed, each run serially after a parallel run reported no tests, as the harness does. LSM2 was predicted at 1: `test_read_refuses_a_file_out_of_form` spoils the first water row and, with none there, raised `IndexError`; the spec says so. **In-game check:** none; nothing in the game reads the file.

---

## 7. Component LS2 — The generator

### Task LS-T2 — The rasterisation
- **Goal:** pure functions say, for a cell of the extraction, which world rooms are its own, which of them are coast, what each room's refused directions are and why, and where its edge nodes stand (LSD3–LSD8, LSD10).
- **Dependencies:** LS-T1.
- **Approach:** new `tools/atlas_maps.py`, its first half: the world frame, the nearest cell point with SciPy's `cKDTree`, a cell's rooms, a room's neighbours by kind — its own cell, an open cell, a closed land cell, the sea — and a map's origin. It takes the list of open cells and the squares left out (LSD12). It raises for a cell with a river or beside a lake (LSD8), naming the BACKLOG entry. STOPP 0 takes the functions' names and how the open cells and the map names' table (LSD13) are stated.
- **Testing:** new `tests/test_atlas_maps.py`, no database, on a small made-up extraction — a few cells with a coast, a closed neighbour and an open one: each rule of the goal; the origin stands still when a neighbour is opened; a square left out has no room and its neighbours state a reason toward it; a river cell and a lake's neighbour raise. On the committed extraction: cell 4115 has 405 rooms, 404 with its square left out, and the five cells 2,376.
- **Red before green:** the module does not exist.
- **Mutations (LSM4–LSM8):** the room's corner deciding in place of its centre; Y not turned; the diagonals counted for `coast`; the origin taken from the edge nodes; a river cell let through.
- **In-game check:** none.
- **Commit:** `feat(atlas): a cell's rooms, coast and edges from the extraction (LSD3-LSD8, LSD10)`
- **Shipped (Rev 3):** `265d2b3` on `feature/large-surfaces`, tree `bad6124`, parent `432f0df`; pushed from the home clone (Adam, 2026-12-18) with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) **The functions,** pure, over an `Atlas` that `load(extraction)` builds once (the land rows by id, the sea's ids, the lakes' ids, a `cKDTree` over all 8,082 points whose index is the id): `owner`, `rooms(atlas, cell, left_out)`, `cell_for(atlas, point)`, and `plan(atlas, cell, open_cells, left_out)`, which gives a `CellPlan` — `rooms`, `coast`, `refused` (a room to `{direction: kind}`), `edges` (an edge node's world coordinate to the open cell it leads into) and `origin` — and raises `NotYetBuilt`, naming the BACKLOG entry *Rivers and lake shores on a generated map*, for a cell with a river, one whose neighbours hold a lake's cell, or a step into a lake. An edge node stands on the world coordinate of the room it leads to, so two rooms stepping into one room of the neighbour share a node (LSD9). *Rejected:* `coast()`, `refused()` and `edges()` apart — each would walk the same steps again. (b) **The tables,** at the top of `tools/atlas_maps.py`: `MAPS`, the five names to their cells' points; `OPEN = ("knagoz_4115",)`, which LS-T9 widens; `LEFT_OUT = {(2249, 989): "settlement"}`. A name finds its cell by the point, exactly, and `cell_for` raises `UnknownMap` when it finds none. *Rejected:* a name to an id — a re-import (QP4) would point the name at another cell with no error. (c) **The importer's reader** is reached as `from tools import atlas_import`, and the tool is run as `python3 -m tools.atlas_maps` from the repository's root; tried with the tests' import and as a module, and `BadExtraction` is one class to both. *Rejected:* the root put on `sys.path` by the module — it also ran under `-I` and from another directory, but no tool in the repository touches `sys.path`, and the generator reads only the repository's files. A sibling's `import atlas_import` failed from the tests. (d) **The kinds:** `sea`, a closed land cell's biome key (LSD7) and `settlement` toward the square left out; a test holds that neither of the two is a biome key. 4115 generated alone states `forest` on 66 steps toward the four closed cells — on the home machine's database alone (LSD16 e); with the five open only `sea` (212 steps), `wetland` (52) and `settlement` (4) remain. Whether `forest` has words as a refusal or takes the plain line is LS-T3's STOPP 0. *Rejected:* the square stating `forest`, the cell's own key, where the temple stands. **Built otherwise than STOPP 0 put it.** `centre` takes `(atlas, room)`: the frame's height is read from the provenance — `height` times `distanceScale`, over 500 m, 2,160 rows for Knagoz — and so is its width, 3,840. Four helpers were added: `room_at` (the room whose square holds a point), `owners` (many rooms in one query), `refuse_unbuilt` and `plan_map` (a plan by a map's name, with `OPEN` and `LEFT_OUT`). **One thing found writing the tests.** A cell's rooms are found by a square round its point that grows a ring at a time until a ring holds none of them; on the made-up atlas the first run did not end, since a cell with nothing beyond it reaches past the map's edge and has no boundary there. A cell with a room outside the frame now raises `OffTheAtlas`. Run over every land cell of the extraction: 35 of 5,975 raise, none near the peninsula; every other cell has 145–1,486 rooms; 18 s for all. **What it gives on the committed extraction:** 579, 405, 436, 540 and 417 rooms; 404 for 4115 with its square left out and 2,376 for the five; coast 25, 25, 23, 42 and 37 rooms, 152 in all; with the five open, 32, 56, 55, 34 and 36 edge nodes, as Appendix B's draft gave; the rooms at X 2209–2287 and Y 961–1007; 4115's origin (2235, 981), alone and with the five open; a cell in 2–4 ms. `tools/README.md` gains the tool's section. **Tests:** `tests/test_atlas_maps.py`, 28, no database, plain `unittest`, needing SciPy. On a made-up extraction of 12 × 12 km — a home cell, an open-able neighbour, the bog, a river cell, a cell beside a lake, the sea round them, and the bog reaching past the frame's west edge — the rules are read against an oracle that asks every room's nearest cell by arithmetic, with no tree and no ring: `TestTheFrame` (6: the frame from the provenance, a room's centre, north up, every room's owner, a cell's rooms, a cell past the edge raising), `TestTheCell` (11: the square left out, coast by four directions where one room's only sea is diagonal, each refusal's kind, the square's four neighbours, a cell alone with no edge node, the edge nodes toward an open neighbour, a node back for each, the origin, the origin and the rooms standing still when the neighbour is opened, the river cell and the lake's neighbour raising with the entry's name), `TestTheNames` (3: a point finds its cell, a point that finds none raises, the kinds are not biome keys) and `TestTheCommittedExtraction` (8: the frame, every name a land cell of its own, each cell's rooms, the square at 4115's point and 404, the peninsula, 4115 alone, the five's edge nodes and kinds, `main`'s line). **Red before green:** without the module the test module failed to import. With `tests.test_atlas_extraction` and `tests.test_atlas_probe` as neighbours, 62 OK in the sandbox under `evennia test`. **Mutations:** `tools/mutants/ls_t2.toml`, in the code commit: LSM4 (the corner deciding) 13, LSM5 (Y not turned) 11, LSM6 (the diagonals counted for `coast`) 3, LSM7 (the origin from the edge nodes, World Grid Design Appendix A's rule) 3, LSM8 (a river cell let through) 1; all killed, every count as predicted, and LSM4's and LSM5's failing tests read by name against the prediction. For LSM4 and LSM6 the deciding facts were worked out with the mutated rule beside the tests, not by running them: the corner rule gives 2,380 rooms on the peninsula and 4115 alone 403, with its origin at (2236, 982). **In-game check:** none; nothing in the game reads the tool.

### Task LS-T3 — A refused step says why
- **Goal:** a direction with no exit answers with the room's reason, and the field is a room's own data (LSD7; Atlas QP22).
- **Dependencies:** none of this document's; it is taken after LS-T2 so that the kinds are the generator's.
- **Approach:** the field joins `ROOM_OWN_DATA`, and `alpha_north`'s wildcard states it at its default; a module of words for the kinds, `sea` and `wetland` written now, plain data as `world/room_fragments.py` is; four commands, one to a direction, in the character's command set, which answer with the kind's words, or with a plain line where the room states none. STOPP 0 takes the field's name, the module, the commands' home and the plain line, what a body that cannot walk is told, and puts the words to Adam against the Tone Guide.
- **Testing:** in the test database: an exit wins by its key and by its alias; a stated reason is said; no reason gives the plain line; a kind with no words gives the plain line and does not raise; a collapsed body is told what STOPP 0 chose. The form test on every map holds that a stated kind has words.
- **Red before green:** `west` with no exit gives *Command 'west' is not available*.
- **Mutations (LSM9–LSM11):** the four directions as one command's aliases; the reason said although an exit is there; a kind with no words raising.
- **In-game check:** in a scratch room on the home machine, a direction with a reason and one without.
- **Commit:** `feat(rooms): a step with no exit says why (LSD7, QP22)`
- **Shipped (Rev 4):** `d9afdbb` on `feature/large-surfaces`, tree `ff0e464`, parent `265d2b3`; pushed from the home clone (Adam, 2026-12-18) with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) **The field is `refused`,** last in `ROOM_OWN_DATA`, `None` or `{direction: kind}`; `alpha_north`'s wildcard states `None`, as it states `river` and `spawn_creatures`. The name is `CellPlan.refused`'s, so LS-T4 writes the generator's dict under it unchanged. Tried: with the line taken out of `alpha_north`, `test_every_room_states_every_field` failed, room by room. *Rejected:* `no_way`, the trial's name, said nowhere else in the code. (b) **The words are `world/room_refusals.py`,** plain data: `WORDS`, a kind to a tuple of variants, and `PLAIN`. The variant is `variant_for(place, "refused", direction, variants)`, so a coast does not repeat one line at every room and one room may answer west and south differently. The kinds are `sea`, `settlement` and the ten biome keys. *Rejected:* a sixth layer in `world/room_fragments.py`, whose form is a biome key's, and `sea` and `settlement` are not keys (LS-T2's test). (c) **The commands are `commands/direction_commands.py`:** `CmdNorth`, `CmdSouth`, `CmdEast` and `CmdWest` (`n`, `s`, `e`, `w`) in a `DirectionCmdSet` that `CharacterCmdSet` adds right after `GridCmdSet`. No command in the Character's, the Account's or the Session's set, nor in barter's runtime set, has a direction's key or alias; every exit the project makes by direction carries the short alias (the seed's rows; the grid's `direction_spawn_defaults`), so none is hidden. *Rejected:* `commands/grid_commands.py` — the builders' commands, where these are every player's and answer in the hand-drawn rooms too. (d) **The plain line** is *There is no way west from here.*, the direction filled in; it is said too for a kind with no words and for a value that is not a mapping, and neither raises. **The body is asked first,** as a step through an exit asks it: a wound that keeps it out, `OUT_COLD`; a collapse, `CANNOT_MOVE`; lying on the ground, `STILL_DOWN`. Nothing moves, so leaving a fight costs no free exchange. *Rejected:* the reason first — one body would hear two refusals depending on the way it turned. (e) **The words,** three to a kind, against the Tone Guide's §5 and §8: the senses and things first, the danger understated, no game words, and no boat or swimming named while neither exists. `settlement` is a laid hedge of blackthorn on a bank and an old ditch, as `alpha_north`'s upland has; `forest` is QP22's own *old road lost under scrub*. *Rejected:* `forest` taking the plain line — LS-T4's form test would need an exception, and the 66 steps at home would meet an invisible wall. **Built otherwise than §7 put it.** All four kinds are written, not `sea` and `wetland` alone. A room's place is one rule, `world.room_layers.place_of`, read by the commands and by `Room.fragment_lines`, so the patch touches `typeclasses/rooms.py` and `world/room_layers.py` as well. Each direction's class carries its own help text. **Tests:** `tests/test_direction_commands.py`, 19, in the test database, on `alpha_north` spawned as the game spawns it, at The Stile, whose one exit is the grid's `north`: `TestAnExitWins` (2: the exit by its key and by its alias, the room stating `sea` for north), `TestTheRoomsReason` (6: the reason by key, by alias and for a second direction, the same words at every step, the words being the kind's, and never *Command '…' is not available*), `TestNoReason` (5: a direction the room states nothing for, the map's default, a room with no field, a kind with no words, a value that is not a mapping), `TestABodyThatCannotWalk` (4) and `TestTheSet` (2: four commands that share no word, and `west` in the character's set). `tests/test_room_refusals.py`, 12: the kinds are the generator's `SEA`, `LEFT_OUT`'s and the ten keys, and its four directions the commands' keys; the module's words and the plain line pass the fragment library's line rules; the form check on made-up tables; and every kind a map states has words (none states one yet; LS-T4's map will). **Red before green:** with the commands written and not in the character's set, `west` at the Stile gave *Command 'west' is not available*, and 15 of the 19 tests failed (20 failures, counting subtests). `tools/mutants/ls_t3.toml`'s receipt says 17, written before the red run was counted; it is mended with LS-T4's commit. With `tests.test_grid_map`, `tests.test_room_fragments`, `tests.test_haven`, `tests.test_distance`, `tests.test_grid_fragments`, `tests.test_grid_walk`, `tests.test_room_layers` and `tests.test_room_fragments_hook` as neighbours, OK in the sandbox; and the eight modules that read the character's set or `help` (`tests.test_chargen_help`, `tests.test_alpha_contract`, `tests.test_death_contract`, `tests.test_containers`, `tests.test_counted_drop_give`, `tests.test_encumbrance`, `tests.test_fight_aim`, `tests.test_fight_load_command`), 284 OK. Every mutant `old` in the specs whose files the task touched still matches once: 25. **Mutations:** `tools/mutants/ls_t3.toml`, in the code commit: LSM9 (the four directions as one command's aliases) 17, LSM10 (the reason said although an exit is there: the project's exits merged at priority -1, under the character's set) 2, LSM11 (a kind with no words raising) 1; all killed, every count as predicted, each run serially after a parallel run reported no tests, as the harness does. **In-game check** (Adam, 2026-12-18, the home machine, after `evennia reload`): in a scratch room with `refused` set to `{"west": "wetland"}`, `w` and `west` gave *Each step sinks deeper into the moss until the bog sucks at the knee.* both times, and `east` *There is no way east from here.*; the room was destroyed after.

### Task LS-T4 — The module writer and the first map
- **Goal:** `world/maps/knagoz_4115.py` is in the repository, written by the tool, in `GRID_MAPS`, and a test holds it equal to what the generator writes (LSD2, LSD6, LSD11, LSD13).
- **Dependencies:** LS-T2, LS-T3.
- **Approach:** the tool's second half writes a module: the map string, the wildcard prototype stating every field of `ROOM_OWN_DATA` — `biome`, `atlas_cell`, `height`, `"desc": ""` (BFD3) — and a prototype for each room that differs. `atlas_cell` and `height` join `ROOM_OWN_DATA`, and `alpha_north`'s wildcard states them. 4115 is generated alone, so it has no edge node and every side that faces another cell states a reason; its square is left out. `MAX_SIDE` becomes a count. STOPP 0 takes the module's layout, the room's key and the map's `options`.
- **Testing:** the drift test — the generator run on the committed extraction gives the committed module to the byte; `tests/test_grid_map.py` on the new map, with the ceiling as a count; `tests/test_room_fragments.py` holds that `forest` has its words; no generated room is indoors.
- **Red before green:** the map is not in `GRID_MAPS`.
- **Mutations (LSM12–LSM14):** the ceiling counting a side; the wildcard without `"desc": ""`; the drift test reading the module it has just written.
- **In-game check:** none yet; LS-T5 spawns it.
- **Commit:** `feat(maps): knagoz_4115, the first generated cell (LSD2, LSD11, LSD13)`
- **Shipped (Rev 5):** `27a555a` on `feature/large-surfaces`, tree `6aeed27`, parent `d9afdbb`; pushed from the home clone (Adam, 2026-12-18) with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-18). (a) **The module's layout:** a docstring that says the file is written by `python3 -m tools.atlas_maps --write <name>`, is not edited by hand and is held by a test, with the map's origin and counts; then `MAP`, labelled 0–9 and again as `alpha_north`'s is; `ROOM`, the wildcard; `PROTOTYPES`, one line to a room that differs, sorted by coordinate; `XYMAP_DATA` last; no import and no function. Every literal is written by one function, `_literal`, in one fixed form, and a value it does not know (a float) raises, so the same extraction gives the same bytes: 176 lines and 12,660 bytes for 4115, the same sha256 under `PYTHONHASHSEED=7`. The wildcard states every field of `ROOM_OWN_DATA` in its order, from the generator's `DEFAULTS` (a test holds the two the same), with the cell's `biome`, `atlas_cell` and `height` and `"desc": ""` (BFD3); a room that differs names `ROOM` as its parent and states its `coast` and its `refused`, the plan's dict unchanged. `atlas_cell` and `height` stand after `biome` in `ROOM_OWN_DATA`, in BF9's order; `refused` stays last. *Rejected:* `pprint` — it breaks lines by width, so one longer value reflows its neighbours and the diff is noise. (b) **The room's name, otherwise than recommended:** `NAMES = {"forest": "Forest"}` for the cell's rooms, in the wildcard, and `COAST_NAMES = {"forest": "Shore"}` for a coast room, in its own line; a river's name comes with the river (LSD8). A biome with no name raises `Unnamed`. The recommendation was one name to a cell, the coast being the library's line; Adam: a shore is needed, and later the river. (c) **No `options`** until the edge nodes (LS-T8): `alpha_north` has none, the minimap is off on the class, and the parsed map's `options` are `{}`. A plan with edge nodes is refused by the writer (`NotYetBuilt`) until then. (d) **The write command and the drift check:** `--write` writes the named maps, or the open ones, into `world/maps/`; without it the tool prints the plans as before. `source(atlas, name, plan)` is the module's text from a plan, `map_source(atlas, name)` the same by a map's name, and `drifted(atlas, name, path)` reads the file and writes nothing. *Rejected:* a test that runs `--write` and reads `git diff` — it writes into the repository. (e) **The defaults** of `atlas_cell` and `height` in `alpha_north`'s wildcard are `None`; only the form test and the seed's grid pass read them, and nothing in the game yet. **Found trying the map in `GRID_MAPS`, and put at the same STOPP:** the seed's grid pass reads `GRID_MAPS` and counts a map with no rooms as unspawned, so six of `tests/test_seeding.py`'s 72 failed — five counting maps, one holding the table equal to `alpha_north` alone; and the censuses in `tests/test_haven.py` and `tests/test_distance.py` allowed `alpha_north.py` alone to name `is_haven` and `start_distance`. The idempotency test and the grid pass's tests now stand `alpha_north` in `GRID_MAPS` alone (`first_map_alone`), and the table is held by form: every map's key is its module's `zcoord`, and `alpha_north` is there. The censuses allow every module in `GRID_MAPS`, so a new map needs no line. *Rejected:* the counts written again — LS-T9 would write them again; the whole `world/maps/` directory in the censuses — a module there that is not a map would pass. On the home machine the seed warns that 4115 has no rooms until LS-T5 spawns it. **Built otherwise than §7 put it.** `--into` puts the modules elsewhere, for the test of `main`. `tools/README.md`'s section is the tool's whole. **What it gives:** 404 rooms, the map's (0, 0) at the world's (2235, 981), spanning 27 × 22; 81 rooms with a line of their own, 25 of them `Shore`; height 22. **Tests:** `tests/test_atlas_maps.py`, 42 (28 before): `TestTheModule` (10, on the made-up atlas: the wildcard's fields in their order, the cell's facts and the empty `desc`, a prototype only for a room that differs, a coast room a shore and a refusal the plan's, the map string read back by a reader written in the test — each room, each link and the margin of one — the map's data binding its name, the same bytes from the plan in another order, a biome or a shore with no name raising, edge nodes refused, a float refused) and `TestTheCommittedModules` (4: every open map's module as the generator writes it; a changed copy seen and left as it was; 4115's rooms, lines, shores and facts; `main --write` writing the committed bytes where it is told). `tests/test_grid_map.py`: the ceiling is `MAX_ROOMS = 625` over every map in `GRID_MAPS`, and `TestTheGeneratedMaps` (2: every open map stands in `GRID_MAPS` under its name; a generated room is an outdoor `GridRoom`, named by its biome or its shore, one cell's facts throughout). `tests/test_seeding.py`, 73. The form tests of `test_room_fragments` and `test_room_refusals` now read a map that states `forest`, `sea` and `settlement`, and pass. **Red before green:** with the map out of `GRID_MAPS`, 4 of 189 tests failed (4 names: `TestTheGeneratedMaps`' two and the two censuses), counted from the run. **Green in the sandbox:** `tests.test_grid_map`, `test_room_refusals`, `test_room_fragments` and `test_atlas_maps` 96 OK; `test_haven` and `test_distance` 93 OK; `test_seeding` 73 OK; and `test_grid_walk`, `test_grid_fragments`, `test_room_layers`, `test_room_fragments_hook`, `test_direction_commands`, `test_grid_creatures`, `test_grid_room`, `test_atlas_extraction`, `test_atlas_probe`, `test_initial_setup_hook`, `test_arrival`, `test_chargen_menu` and `test_names_teach_arrival` 275 OK, one skipped. Of the 20 mutant `old`s in the files the task touched, 19 match once; `dr_t19`'s DRM99 in `world/seed_data.py` matches none, and matched none at `d9afdbb` either — not this task's, and not mended here. **Mutations:** `tools/mutants/ls_t4.toml`, in the code commit, over `tests.test_grid_map` and `tests.test_atlas_maps` (baseline 58 OK): LSM12 (the ceiling counting a side) 1, LSM13 (the wildcard written without `"desc": ""`, in the generator) 3, LSM14 (the drift check writing the module before reading it) 1; all killed, every count as predicted, each run serially after a parallel run reported no tests. `tools/mutants/ls_t3.toml`'s red line now says 15 of 19 (20 failures, counting subtests), as LS-T3's *Shipped* line promised. **In-game check:** none; LS-T5 spawns the map.

---

## 8. Component LS3 — The home cell

### Task LS-T5 — The join, and the cell walked
- **Goal:** a character walks north out of `alpha_north` into the generated cell and back, on the home machine's development database (LSD12).
- **Dependencies:** LS-T4.
- **Approach:** STOPP 0 takes how the join is made — an edge node on both maps, or a seed row with a grid room at both ends — which room of `alpha_north`'s top row it leaves from, and the reasons the square's other three sides state. Then a backup of the home database, `evennia xyzgrid add world.maps.knagoz_4115`, a spawn with the server stopped, the start and the seed, by the Alpha Runbook §7.
- **Testing:** the join in the test database, both ways; the seed's summary counts it; a second seed lays nothing.
- **Red before green:** `north` from `alpha_north`'s top row has no exit.
- **Mutations (LSM15–LSM16):** the way back left out; the join laid where the map is not spawned.
- **In-game check:** the protocol — out of the temple, through `alpha_north`, into the cell; a `look` in several rooms at two times of day; a step into the sea refused in words; round the square; back. The spawn is timed. Adam says what the rooms read like, which OQ-BF8 and QQ2b wait for.
- **Commit:** `feat(maps): the hand-drawn rooms joined to their cell (LSD12)`
- **Shipped (Rev 6):** `02edc41` on `feature/large-surfaces`, tree `64bf609`, parent `27a555a`; pushed from the home clone (Adam, 2026-12-18), not by the handoff's `git push` over HTTPS, which asked for a user name and was refused, with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) **The join is two rows of `GRID_EXITS`,** as the Meadow's and the Stile's are: Open Heath's `north` into the cell's room at world (2249, 990), map (14, 9), and that room's `south` back, each the project's plain `Exit`. Tried with both maps spawned in the test database: 21 exits laid and both maps joined, a second seed laying nothing, a second spawn keeping both exits by their ids (`spawn_links` finds only exits with the grid's tags, `xymap_legend.py:382`), and a character walked north and back. *Rejected:* an edge node on both maps — the class comes at LS-T8, `alpha_north` is hand-drawn, and LSD16's trial raised `DoesNotExist` where one side was not spawned. (b) **The room is Open Heath,** (1, 3), `alpha_north.CELL_JOIN`: on the top row and in the Stile's column, so the way north runs straight through the map, open heath with no wall, and with east and west alone before. *Rejected:* Shepherd's Lee, whose wall *stands with its back to the north wind*; Cairn, whose words look south over the meadow. (c) **The square's three other sides keep `settlement`.** (d) **Cairn and Shepherd's Lee state `{"north": "settlement"}`,** the blackthorn seen from inside, so the settlement is hedged on every side but the heath. *Rejected:* the plain line, with forest close behind it — the invisible wall QP22 forbids. (e) **The spawn has no coordinate,** by the Alpha Runbook §7: `alpha_north` changes too, by (d). *Rejected:* `spawn "(*,*,knagoz_4115)"`, which leaves that change out. **Found trying the join, and put at the same STOPP.** (1) With `alpha_north` spawned and 4115 not, the seed raised *map 'knagoz_4115' is spawned but has no room at (14, 9, 'knagoz_4115')* and laid nothing of `alpha_north`, the Meadow's `north` included: a row lies on its `from` end's map, and the pass asked only whether that map had rooms. A row whose other end's map has no rooms is now held — not laid, not counted, a warning naming it and the map — while the rest of its own map is laid, and a seed after that map's spawn lays it (`_other_map_unspawned` in `world/seeding.py`). (2) The cell's room at (14, 9) still stated `{"south": "settlement"}`: the exit wins, so no player would read it, but the data said a hedge stood where the way runs. **Built otherwise than §8 put it.** The generator is touched: `JOINED = frozenset({((2249, 989), "north")})`, the sides of a square left out where a join is drawn, and `OPPOSITE`; `plan` takes `joined` and states no reason on such a side, and `CellPlan` gains `joins`, the room beside it to its step into the square; a join on a square that is not left out raises `ValueError`. Written again by `--write`, 4115's module loses (14, 9)'s line, 80 rooms with a line of their own where 81 were, 12,560 bytes. `first_map_alone` stands `alpha_north`'s own rows of `GRID_EXITS` alone as well (`FIRST_MAP_ROWS`), so the grid pass's older tests count as before (lesson candidate 11). `tools/mutants/xg_t5.toml`'s XGM14 named the list the loop replaced; its `old` and `new` now name the loop's line, with the same meaning, and the spec says so. **Tests:** `tests/test_seeding.py`, 82 (73 before): `TestSeedData` gains two — the two-ended rows join `CELL_JOIN` to the cell, and every grid exit has its way back — and its one-ended test counts two rows; `TestTheGridPassJoinsTheCell` (5: Open Heath's `north` into the cell and back, the summary's 21 exits and two maps, a second seed, a second spawn, the walk) and `TestTheGridPassHoldsTheJoinWithoutTheCell` (2: the Meadow's two laid and the heath's `north` held with its warning, then laid after the cell's spawn) read the real tables with `alpha_north` spawned beside `CELL_STANDIN`, a made-up two-room stand-in for `knagoz_4115` at (14, 9) and (14, 10), since the real map takes most of a minute to spawn. `tests/test_atlas_maps.py`, 46 (42 before): a joined side states no reason and names its room, no join names none, a join on a square not left out raises, and each side in `JOINED` has the seed's two rows between the generator's room and `CELL_JOIN`; 4115 alone's `joins`, 80 rooms of their own and `main`'s line are mended. `tests/test_direction_commands.py`, 21 (19 before): `TestTheSettlementsHedge` (2: Cairn and Shepherd's Lee answer `north` with the hedge, Open Heath states nothing north). **Red before green:** with the code before LS-T5 and these tests, 16 tests failed by name, 9 in the test database and 7 in `tests.test_atlas_maps`; the walk errored there on `CELL_JOIN` missing, so it was run again with the seed's two files alone as before, and Open Heath's `north` left the character on Open Heath — the red §8 names. A test that added the stand-in to a grid already loaded first spawned nothing: `evennia xyzgrid add` reloads the grid after `add_maps` (`launchcmd.py:285–287`), and the test now does (lesson candidate 12). With every module that reads the files touched as neighbours — `tests.test_arrival`, `test_chargen_menu`, `test_direction_commands`, `test_distance`, `test_gear_goods`, `test_grid_map`, `test_grid_walk`, `test_grid_fragments`, `test_haven`, `test_healers_kit`, `test_initial_setup_hook`, `test_names_teach_arrival`, `test_recipe_sources`, `test_room_fragments`, `test_room_fragments_hook`, `test_room_layers`, `test_seeding`, `test_room_refusals`, `test_work_command` and `test_atlas_maps` — 560 OK, one skipped, in 603 s in the sandbox. Of the 29 mutant `old`s in the specs whose files the task touched, every one matches once but DRM99's, which matched nothing before LS-T4 either; XGM14's matched nothing until it was rewritten. **Mutations:** `tools/mutants/ls_t5.toml`, in the code commit: LSM15 (the way back left out) 10, LSM16 (the join laid where the map is not spawned: the guard always saying spawned) 2; both killed, as predicted, each run serially after the parallel run, as the harness does. `tools/mutants/xg_t5.toml` run again: XGM12 1, XGM13 4 (the three its `expect` names and `test_no_grid_node_is_laid_and_a_seed_after_the_spawn_lays_them`, which reads no line LS-T5 touched), XGM14 1, XGM15 1; all killed, the harness reading each as expected. **In-game check** (Adam, 2026-12-18 and 19, the home machine, after `git am`): the backup's `integrity_check` `ok`; `add` answered *Loaded and linked 2 map(s).* and *Added (or readded) 1 XYMaps to grid.*; **the spawn of both maps took 1:49.92**, 104.19 s of it user time (48 s in the sandbox); after the start the seed answered exits `created 2, skipped 19`, nodes `0` and `11`, maps `joined 2, unspawned 0, cleared 0, stranded 0`, then `created 0, skipped 21` and `joined 2`, and the cell's count `404`, as worked out before. From the Old Temple through the Stile to Open Heath, whose exits read *east, west, and north*, north into Forest (14, 9) and south back; `north` from Cairn and from Shepherd's Lee answered *A steep bank rises across the way, its crest a tangle of blackthorn.*; round the square (13, 8) `east` and (15, 8) `west` the same line, (14, 7) `north` *A laid hedge of blackthorn runs across the way, too thick to push through.*; at Shore (11, 20) `north` and `east` each a line of the sea; at (24, 1) `south` *Fallen trunks lie heaped in bramble, and no path leads through them.*; `map` drew the square's gap in row 8; `look` in rooms across the cell in the morning (07:28–08:46, fog, then rain) and in the day (09:01: *The birds that sang in the morning are mostly quiet now.*). Seen besides: the seed's exit is listed after the map's own (*east, west, and north*); a coast room may read *A weathered mooring post marks the shore's edge, grooved by ropes.* (`world/room_fragments.py:109`), a mooring where no boat exists yet. Neither is changed here. **Adam's reading:** the repetitions come far too often; the hedge, the coast and the like are really unnecessary, since no exit appears there; but it is a good start, and the system looks to work. It is carried under *Open questions* (§12).

---

## 9. Component LS4 — What stands in the rooms

### Task LS-T6 — Nodes by block
- **Goal:** a generated cell has springs and `forest`'s other nodes, laid by the seed from the map module (LSD14; BF11).
- **Dependencies:** LS-T5.
- **Approach:** new `world/room_resources.py`, plain data; the block rule as a pure function beside the generator's; the generator writes the rows into the module; the seed's grid pass reads a map's rows as it reads `GRID_NODES`. STOPP 0 takes `forest`'s table — each of the nine prototypes and its block's side, with what a cell then holds — the rows' form and the seed id.
- **Testing:** the rule with no database: one node to a block that holds a room of the key, the same room at every run, none in a square left out, nothing moved by a neighbour opened; at most one node of a prototype to a room; in the test database the seed lays a map's rows, skips them the second time and reports a stranded one; `drink` and `refill` at a generated room's spring.
- **Red before green:** a generated room has nothing in it.
- **Mutations (LSM17–LSM19):** the block cut from the map's frame and not the world's; a share of rooms in place of one to a block; the seed id built on the map's coordinate.
- **In-game check:** the seed's summary on the home machine; a walk to the nearest spring from three rooms, counted.
- **Commit:** `feat(resources): a biome's nodes, one to a block (LSD14, BF11)`
- **Shipped (Rev 7):** `558049d` on `feature/large-surfaces`, tree `a2ec8b3`, parent `02edc41`; pushed from the home clone (Adam, 2026-12-19) with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-19, each as recommended). (a) **`forest`'s table,** in `world/room_resources.py` (`RESOURCES`, a biome key to rows of a node prototype and a block's side): `spring` 8 (LSD14), `tree` 4, `stick_deadfall` 4, `fiber_plant` 5, `berry_bush` 5, `stone_outcrop` 8, `flint_scatter` 8, `gourd_vine` 8, `clay_bank` 10. The sides follow how scarce a prototype already is (`max_yield`, `regen_interval`) and what a forest is: wood and deadfall everywhere, stone and flint seldom, clay where water has cut a bank. Cell 4115 holds 5, 28, 26, 18, 20, 8, 8, 7 and 5 of them, 125 nodes in 112 of its 404 rooms, 99 with one and 13 with two; the five cells hold 51, 173, 172, 118, 116, 54, 53, 55 and 37, 829 in 693 of 2,376 rooms, none with more than four. A node runs no ticker (`last_regen` is read when it is asked), so a node costs a row and the seed's time. *Rejected:* one side of 6 for the eight — about as many nodes, and flint as common as deadfall in a forest. (b) **The rows are `GRID_NODES` in the map's module,** after `XYMAP_DATA`, in `world.seed_data.GRID_NODES`'s form — `seed_id`, `room` as the map's (x, y, zcoord), `prototype` — sorted by the world coordinate and then the prototype, and the seed's grid pass reads them from each module in `GRID_MAPS`; `alpha_north` states none. *Rejected:* rows on the world coordinate that the seed moves by the origin — the seed would have to know a map's origin, and it works nothing out today. (c) **The seed id is `alpha.node.<zcoord>.<wx>.<wy>.<prototype>`,** as `alpha.node.knagoz_4115.2249.990.tree`: the world's coordinate under the map's name, so `_report_stranded` finds it by the prefix it reads today. *Rejected:* `alpha.node.world.<wx>.<wy>.<prototype>` with no map — were a re-import to move a room to another map, the node would be found by its tag and never laid on the new one, and the report, which reads by map, would not find it. **Found trying the rows, and put at the same STOPP:** the grid reads a module's `XYMAP_DATA` alone and compares it alone with what it stored (`xyzgrid.py:125–127`, `:167`), so a module that gains rows outside it keeps its map's data — held against `02edc41` by executing both modules — and the home database needed no spawn. **Built otherwise than §9 put it.** The rule is `block_rooms(atlas, key, prototype, side, among, left_out)` in `tools/atlas_maps.py`: each block of the world frame that `among` reaches is read whole, offset by a digest of the prototype as Appendix F's rule is, and its candidates are every room of the frame whose cell has the key, open or not, less the squares left out, so nothing moves when a neighbour is opened; the room with the highest digest of its world coordinate and the prototype is picked — blake2b of eight bytes over `<length>:<bytes>`, `world.room_layers`'s form, written again in the generator. `plan` takes `resources` (default `RESOURCES`) and `CellPlan` gains `nodes`, the world room and prototype of each, sorted. The generator imports `world.room_resources`, plain data, and still nothing of Evennia or Django. In the seed, `_grid_nodes()` gives `seed_data.GRID_NODES` and then each map's rows, by `import_module`, so a module named in `GRID_MAPS` that does not load raises; `_check_prototypes` reads them too. Written again by `--write`, 4115's module gains the rows and a line of its docstring, 27,915 bytes. The rule gives Appendix F's 51 springs and at most ten steps to one on the peninsula; with 4115 alone open the farthest room, (25, 18), is fourteen steps from one, the median five, until its neighbours open at LS-T9. **Tests:** `tests/test_atlas_maps.py`, 63 (46 before): `TestTheNodes` (9, on the made-up atlas, against an oracle that cuts the world frame into blocks and scores each forest room by a digest computed in the test: a cell's nodes the oracle's; one node to each block that holds a room of the key, and none to a block with none; the same rooms at every run; none in a square left out; nothing moved when the neighbour is opened; one node of a prototype to a room and a prototype once to a key; a key with no row; the table read by default); `TestTheCommittedExtraction` gains four (each prototype's nodes in 4115 and on the peninsula, written out by hand; 4115 alone has the nodes it has among the five; a spring never more than ten steps away; no world block holding two of a prototype across the five); `TestTheModule` three (the rows named by the world coordinate, a row on a room of the map, an empty table written as `()` and outside `XYMAP_DATA`); `TestTheCommittedModules` one (4115's 125 rows in 112 rooms, each id the map's room plus the origin). `tests/test_seeding.py`, 88 (82 before): `TestSeedData` reads the maps' rows for unique ids and resolvable prototypes, and holds that 4115 states 125 of its own; `_TheCellBase` stands the stand-in's two rows (`CELL_NODES`) in the real module's place, since its 125 stand on rooms the stand-in lacks; `TestTheGridPassLaysTheCellsNodes` (4: a generated room has its row's node, the summary counts them and a second seed skips them, `drink` and `refill` at the cell's spring) and `TestTheGridPassReportsAStrandedCellNode` (1: a third room spawned with its row, then spawned away, and the seed names the node under the map). **Red before green:** before the code, 23 tests failed by name, 17 in `tests.test_atlas_maps` and 6 in the test database; `test_a_generated_room_has_its_rows_nodes` failed as §9 says, no node in the room. With the real map in the test database once, in the sandbox: the spawn took 72 s, the seed laid 136 nodes (9, 2 and 125) in 6.5 s, and a second seed skipped 136. With every module that reads the files touched as neighbours — `tests.test_activity_sites`, `test_arrival`, `test_atlas_maps`, `test_chargen_menu`, `test_client_state`, `test_direction_commands`, `test_distance`, `test_fatigue`, `test_full_gauges`, `test_gear_goods`, `test_grid_fragments`, `test_grid_map`, `test_grid_walk`, `test_haven`, `test_healers_kit`, `test_initial_setup_hook`, `test_names_census`, `test_names_room_messages`, `test_names_teach_arrival`, `test_recipe_sources`, `test_room_fragments`, `test_room_refusals`, `test_seeding`, `test_water`, `test_work_command` and `test_wound_unconscious` — 853 OK in 484 s in the sandbox. Every mutant `old` in the specs whose files the task touched matches once but DRM99's, which matched nothing before LS-T4 either. **Found, not mended:** `tools/mutants/dr_t10.toml`'s DRM46 names `world/melee.py`, which became `world/fight.py` at COD5 (`f05a45e`); not this task's file, left for LS-T11's run. **Mutations:** `tools/mutants/ls_t6.toml`, in the code commit, over `tests.test_atlas_maps` (baseline 63 OK): LSM17 (the block cut from the map's frame) 6, LSM18 (a share of rooms, one in side × side, in place of one to a block) 7, LSM19 (the seed id on the map's coordinate) 3; all killed, each run serially after the parallel run, as the harness does. LSM17 was predicted at 7: cut by each map's frame, each cell still has one spring to a block of 8 × 8 — 52 on the peninsula — and the farthest room is still ten steps from one, so the test of the ten steps holds under it; the spec says so (lesson candidate 13). **In-game check** (Adam, 2026-12-19, the home machine, after `git am` and `evennia reload`, with no spawn): `seed_world()` answered rooms `created 0, skipped 9`, exits `0` and `21`, **nodes `created 125, skipped 11`**, scrolls `0` and `20`, maps `joined 2, unspawned 0, cleared 0, stranded 0`, as worked out before. From Open Heath north into Forest (14, 9), then one step west to (13, 9), where `drink` twice answered *You kneel at the natural spring and drink from cupped hands. The water is cold enough to ache.* and `adam`'s thirst went from 0 to 90; on west along row 9 to (2, 9), north to (2, 19), and back to (1, 18). The walks from (1, 18) and (25, 18) to a spring, seven and fourteen steps worked out, were not made.

### Task LS-T7 — Creatures in a generated cell
- **Goal:** a generated cell has game to hunt and something to fear, stated in its map's prototypes (LSD15).
- **Dependencies:** LS-T6.
- **Approach:** STOPP 0 takes which creatures `forest` holds, where and how many — by the block rule or by rooms chosen otherwise — and the range a creature keeps to, against the Hunting and Dangerous Rooms decompositions and what Adam saw at LS-T5. The generator writes `spawn_creatures` and the flag as a hand-drawn map states them (OQ-XG12).
- **Testing:** `tests/test_grid_map.py`'s form on the new map; `tests/test_grid_creatures.py`'s deploy path on a generated room.
- **Red before green:** no generated room spawns a creature.
- **Mutations (LSM20–LSM21):** given at the task's STOPP 0, when the rule is chosen.
- **In-game check:** a hunt in the cell on the home machine.
- **Commit:** `feat(maps): creatures in a generated cell (LSD15)`
- **Shipped (Rev 9):** `b02c4fa` on `feature/large-surfaces`, tree `653b91b`, parent `ae9fc8a`; pushed from the home clone (Adam, 2026-12-19) with the tree the sandbox's commit gave, and a `git am` on a fresh clone of the branch from GitHub gave the same tree. **The choices at STOPP 0** (Adam, 2026-12-19, each as recommended), after reading how creatures stand today: a rabbit stays in the room that spawns it, the spawner fills a flagged room every 300 s and counts by home, and a wolf reacts only to a body that walks into the room it stands in, its range (`creature_range`) bounding how far it follows; nothing ticks for a creature on its own. (a) **Where: the block rule (LSD14) with a key of its own to each species,** a rabbit to a block of 6 × 6 and a wolf to one of 12 × 12, so nothing moves when a neighbour is opened. *Rejected:* a share of rooms — it clusters and moves rooms when a neighbour opens, as LSM18 showed for the nodes. (b) **How many:** `{"rabbit": 2}` to a warren, between the Meadow's 3 and Edge of the Woods' 1, with no wait; `{"wolf": 1}` to a den with `spawn_wait` 21600, The Den's. (c) **The range:** the den and every room of its own map within two steps, the depth of the alpha's three rooms; its tag `alpha.range.<map>.<wx>.<wy>` after the den's world coordinate; `start_distance` left at its default, since a forest room is no shelf of rock. (d) **The table:** `CREATURES` beside `RESOURCES` in `world/room_resources.py`; the generator writes the flag, `spawn_creatures`, `spawn_wait` and the tags into the prototypes, so `XYMAP_DATA` changes and the home database needs a spawn. A den keeps the forest's words: the wolf in the room's list and its warning are the sign (Tone Guide §5). (e) **The mutants** below. **Found building, and how it was taken.** (1) The block rule picked one room, cell 4116's (2234, 969), for a rabbit and a wolf; the generator raised, since a room has one `spawn_wait`. The rows are tried in the table's order, the wolf first, and a room an earlier row picked is passed over by a later one, whose block then holds none: the peninsula has 84 warrens where STOPP 0 said 85, and 4115 is unchanged. (2) STOPP 0's figures for the ranges were 4115's alone — 13 rooms each, none shared. On the peninsula a range at a coast or a cell's edge is cut short, 7 to 13 rooms, and 6 rooms of 4117 and 4257 lie in two ranges and carry both tags, which `creature_turn._inside` reads as a set (lesson candidate 14). **Built.** `world.room_resources.CREATURES`, rows of (prototype, side, count, wait, steps): `("wolf", 12, 1, 21600, 2)`, then `("rabbit", 6, 2, None, 0)`. In the generator `within(rooms, room, steps)` walks a map's rooms by four directions, `plan` takes `creatures` and `CellPlan` gains `creatures` (room, prototype, count, wait, sorted) and `ranges` (a den to its rooms); `source` writes a spawning room's `tags` (`creature_spawn` in `room_flag`, and a range's tag in `creature_range`) and its `spawn_creatures` and `spawn_wait`, and a range's tag on every room of it, with `RANGE_TAG` and `_tag`. Written again by `--write`, 4115's module has 128 rooms with a line of their own where it had 80 — 15 spawn and 39 lie in the three ranges, 4 both and 2 refusing a step already — 34,433 bytes, and its docstring counts them. Cell 4115: warrens at map (14, 11), (10, 9), (11, 7), (9, 10), (14, 17), (19, 5), (4, 8), (22, 12), (23, 5), (24, 13), (22, 16) and (6, 19), the nearest two steps from the join; dens at (14, 15), (22, 7) and (11, 18), six, ten and twelve steps from it, and the nearest range room four. **Tests:** `tests/test_atlas_maps.py`, 78 (63 before): `TestTheCreatures` (8, on the made-up atlas with a table of its own: each species' rooms the block oracle's with an earlier row's taken, a den's range every room within two steps by a walk written in the test, no range with no steps, none in a square left out, nothing moved by a neighbour, a room picked twice keeping the earlier row, no row, the table read by default); `TestTheModule` two (a spawning room's flag, plain-dict creatures and wait; every room of a range carrying its tag and only the spawning rooms flagged), its `setUp` now planning with no creatures so the older tests read the coast and refusals alone; `TestTheCommittedExtraction` four (the creatures in 4115 and on the peninsula, 4115 alone as among the five, 4115's three dens with ranges of 13 apart and none within three steps of the join, no room with two species across the five); `TestTheCommittedModules` one (4115's twelve warrens, three dens with their wait and 39 tagged rooms) and the count of own lines, 128. `tests/test_grid_creatures.py`, 13 (9 before): `TestAGeneratedMapsCreatures` (4: a map the generator writes from the made-up atlas, standing in `sys.modules` for the test and added from it as the deploy path adds a module, then spawned — a warren's and a den's creatures whole, the den's wait and flag and tag; every room of a range tagged and no room outside; the spawner filling a warren and stamping the den; a wolf at home in the den inside a room two steps out and not outside). `tests/test_grid_map.py`'s docstring: since LS-T7 the generated map spawns too. **Red before green:** before the code, 32 tests failed by name, 28 in `tests.test_atlas_maps` and 4 in the test database; 14 of them were `TestTheModule`'s older tests, erroring on the new argument in its `setUp`, and the red §9 names stood in `test_4115s_creatures`, the committed module with no creature in it (`Counter()`). With every module that reads the files touched as neighbours — `tests.test_atlas_maps`, `test_client_state`, `test_creature_spawn`, `test_creature_turn_census`, `test_creature_turn_home`, `test_creature_turn_look`, `test_creature_turn_pursuit`, `test_direction_commands`, `test_distance`, `test_grid_creatures`, `test_grid_fragments`, `test_grid_map`, `test_grid_walk`, `test_haven`, `test_room_fragments`, `test_room_refusals` and `test_seeding` — 586 OK in 276 s in the sandbox; after it two comments and a docstring were mended (the ranges' figures, above) and `tests.test_atlas_maps` ran again, 78 OK. The real 4115 was spawned once in the test database, in a temporary module removed before the commit: 54.3 s, 15 rooms flagged, two of the spawner's ticks 24 rabbits and no wolf, the den at (14, 15) `{'wolf': 1}`, 21600, its one range tag and its stamp, the range 13 rooms, the join's room (14, 9) with no tag. Every mutant `old` in the specs whose files the task touched — 13, in `ls_t2`, `ls_t4`, `ls_t6` and `ls_t7` — matches once. **Mutations:** `tools/mutants/ls_t7.toml`, in the code commit, over `tests.test_atlas_maps` and `tests.test_grid_creatures` (baseline 87 OK in 55 s): LSM20 (`spawn_creatures` written without the flag) 6, LSM21 (a den's range cut at one step) 6; both killed, as predicted, each run serially after the parallel run, as the harness does. **In-game check** (Adam, 2026-12-19, the home machine, after `git am`): with the server stopped, `evennia xyzgrid spawn` updated the cell's rooms and links and ended `... spawn complete!`, **45.69 s** in all, 45.62 s of it user time; the start; the seed answered rooms `0`/`9`, exits `0`/`21`, nodes `created 0, skipped 136`, scrolls `0`/`20`, maps `joined 2, unspawned 0, cleared 0, stranded 0`, as worked out before; `search_tag("creature_spawn", category="room_flag").count()` answered `18`, 4115's 15 and the alpha's three. From (25, 2) west along row 3 to (15, 3), north up column 15 to (15, 9), west to the join's room (14, 9) and north to (14, 11): *You see: two rabbits*. `hunt` there answered *You can't get a clean shot; the quarry keeps its distance. You can try again.* — the opposed test's stalemate (`commands/hunting_commands.py`), the quarry left standing; no rabbit was killed. A backup before the spawn was not shown, and no den was visited: a den's first wolf waits six hours from the spawner's first tick.

---

## 10. Component LS5 — The peninsula

### Task LS-T8 — The edge node
- **Goal:** `EdgeNode` is in the repository with its tests, and the generator writes edge nodes toward open cells (LSD9, LSD16).
- **Dependencies:** LS-T4.
- **Approach:** new `world/maps/legend.py` — STOPP 0 takes its home and the form of the map's `options` — with the class of Appendix E; the generator's edge rows; a test map of two small cells with a stepped border.
- **Testing:** in the test database, on the test map: each crossing leads to the room at the right world coordinate; two rooms step into one node; a target missing from `options` fails at the add. With no database, on every map in `GRID_MAPS`: an edge node's target is a room on the neighbour's map, the neighbour has a node back, and the neighbour's map is in `GRID_MAPS`.
- **Red before green:** the class does not exist.
- **Mutations (LSM22–LSM25):** the one-link check put back; X and Y changed over; the neighbour's map misnamed; the form test not asking for the node back.
- **In-game check:** none; LS-T9 walks the borders.
- **Commit:** `feat(maps): the edge node between two cells (LSD9, XG10)`
- **Shipped (Rev 10):** `f093056` on `feature/large-surfaces`, tree `1bc99fe`, parent `b02c4fa`; pushed from the home clone (Adam, 2026-12-19), and the tree on GitHub is the one the sandbox's commit gave, as a `git am` on a fresh clone of the branch from GitHub gave before the push. **The choices at STOPP 0** (Adam, 2026-12-19, each as recommended), tried first in the sandbox's test database on two small maps with a stepped border, where every crossing led both ways, one node took two rooms, a missing target failed at `reload` after `add`, and a second `reload` reported no change, the tuples whole after the grid's Attribute. (a) **The home: `world/maps/legend.py`,** importing only the contrib's legend and `MapParserError`; `GRID_MAPS` names the maps, so the file is never read as one. *Rejected:* `typeclasses/gridrooms.py` — `EdgeNode` is no typeclass, and a map would import the typeclasses as it loads. (b) **The form: `"options": {"edges": {(X, Y): (tx, ty, "knagoz_4116")}}`,** the node's own coordinate on its map to the room on the neighbour's, as `PROTOTYPES` is keyed; `_literal` learns tuples. *Rejected:* Appendix E's `"X,Y"` strings and lists, parsed at every spawn and an X-for-Y slip harder to see. What follows, put at the same STOPP: a map with edge nodes has the one import and `legend` and `options`, and a map with none is written as before, to the byte, so 4115 is unchanged while `OPEN` is 4115 alone (LSD2's *no import* has its one exception, said in the class's docstring); the form test with no database goes in `tests/test_grid_map.py` as a `SimpleTestCase`, since importing the contrib's legend without Django raises `ImproperlyConfigured` and `tests/test_atlas_maps.py` is plain `unittest`; the made-up atlas's border between cells 4 and 5 is straight (6 nodes, none taking two rooms), so the test maps have an extraction of their own; `CellPlan` gains `targets` last. **Built.** `EdgeNode(MapTransitionNode)`, symbol `E`: `build_links` is `MapNode`'s, so any number of rooms link in, and raises `MapParserError` when the node's (X, Y) is not in `options["edges"]`; `get_spawn_xyz` reads it. In the generator `origin_of(rooms)` is LSD10's origin, used for the map's own and its neighbours'; `plan` names, for each edge node, the cell beyond and that map's origin (`targets`); `source` takes `names` (a cell to its map's name, by default `MAPS`'s, read only when there are edge nodes; a neighbour with none raises `UnknownMap`) and, for a map with edge nodes, draws each `E` linked to every room beside it and to no other node, and writes `from world.maps.legend import EdgeNode`, `EDGES` after `PROTOTYPES`, and `"legend"` and `"options"` in `XYMAP_DATA`; `map_string` takes the edge nodes; `NotYetBuilt` is rivers and lakes' shores alone. `world/maps/__init__.py`'s docstring says `legend.py` is no map. **Tests:** `tests/grid_edge_atlas.py`, a made-up extraction of 6 × 6 km, two forest cells whose points lie on a diagonal ringed by eight of the sea: West 19 rooms and 4 edge nodes, all four taking two rooms; East 21 rooms and 5, three taking two; `install` puts the generator's two modules in `sys.modules` for a test, as LS-T7's test did. `tests/test_atlas_maps.py`, 84 (78 before): `TestTheEdgeNodes` (6, against an oracle that asks each room's nearest point by arithmetic: the rooms, origins and figures; the plan's targets; the module's targets by their own coordinate, its legend and its keys; the map drawn with each link; two rooms into one node; a map with no edge node having no import, legend or options), and a neighbour with no map's name refused, in place of the test that edge nodes were refused; a module with edge nodes runs there with a stand-in for `world.maps.legend`. `tests/test_grid_map.py`, 19 (16 before): `TestEveryEdgeNode` (3: `edge_faults` on every map in `GRID_MAPS` and the two test maps finds none in 9 nodes; West read alone finds its 4 nodes' neighbour among none; West with one target moved to East's room farthest from the border finds no way back). `tests/test_grid_edges.py`, new (3, in the test database: the two maps added from their modules and spawned together; all 16 crossings one exit each to the room on their world coordinate; the 7 nodes taking two rooms leading both to one room; a target missing from `options` failing at the add, naming the node). **Red before green:** six `FAIL`/`ERROR` lines under unique names — `TestTheEdgeNodes`'s `setUpClass` and the neighbour with no name in `tests.test_atlas_maps`, `tests.test_grid_map` failing to import `world.maps.legend`, and three errors in `tests.test_grid_edges` on `source`'s missing `names`. With every module that reads the files touched as neighbours — `tests.test_atlas_maps`, `test_grid_map`, `test_grid_edges`, `test_grid_creatures`, `test_room_fragments`, `test_room_refusals`, `test_seeding`, `test_distance`, `test_grid_walk` and `test_haven` — 348 OK in 163 s in the sandbox with `--parallel 2`. Every mutant `old` in the specs whose files the task touched — 19, in `bf_t5`, `ls_t2`, `ls_t4`, `ls_t6`, `ls_t7`, `ls_t8` and `xg_t7` — matches once, after LSM6's and LSM7's were written again (below); DRM99 still matches nothing, as before. **Mutations:** `tools/mutants/ls_t8.toml`, in the code commit, over `tests.test_atlas_maps`, `tests.test_grid_map` and `tests.test_grid_edges` (baseline 106 OK in 21 s): LSM22 (the contrib's one-link check put back) 6, LSM23 (X and Y changed over in the target the generator writes) 4, LSM24 (the target's map named as the node's own) 6, LSM25 (the form test not asking for the node back) 1; all killed, as predicted, each run serially after the parallel run, as the harness does. **Found building, and how it was taken.** (1) The new `origin_of(own)` broke the `old` of LSM6 and LSM7 in `ls_t2.toml`; both were written again with the same meaning, LSM7 mutating this map's origin only. Predicted from the counts in that spec's header, 3 and 3, as 3 and 6; the run (`--only LSM6 LSM7`) gave 5 and 11, both killed: the header had not counted the tests LS-T4 to LS-T7 added (the drift test and `main --write` for both; 4115's rows, the joined side and the map string for LSM7). The three LS-T8 tests failed as predicted and are added to LSM7's `expect`, and the spec says it (lesson candidate 15). (2) **For LS-T9:** `node_index_map` holds the edge nodes, whose prototype is `None`, so the tests that walk every map's nodes in `GRID_MAPS` — five loops in `tests/test_grid_map.py` (the size, a room's own data, the words, the generated maps, the creatures) and those in `tests/test_room_fragments.py` and `tests/test_room_refusals.py` — meet them when the four cells open, and the size test counts them against 625. Opened with all five, the generator writes every map without a fault, with 213 edge nodes: 4114 579 rooms and 32 (611 nodes, under 625), 4115 404 and 56, 4116 436 and 55, 4117 540 and 34, 4257 417 and 36. **In-game check:** none, as the task says; LS-T9 walks the borders. 4115's module is unchanged, so the home machine needed no spawn and no reload.

### Task LS-T9 — The other four cells
- **Goal:** the five maps of the peninsula are in the repository and spawned on the home machine, every border crossed (LSD13; Atlas QQ4).
- **Dependencies:** LS-T7, LS-T8.
- **Approach:** the list of open cells gains 4114, 4116, 4117 and 4257; the generator writes four modules and writes 4115 again, with edge nodes where it stated reasons. 4114's rooms toward the bog state `wetland`. A backup, the four modules added, a spawn with no coordinate, the server stopped.
- **Testing:** the drift test and the form tests on all five; 4115's rooms keep their coordinates — the origin's test, on the real module; 2,376 rooms over the five.
- **Red before green:** four maps are not in `GRID_MAPS`.
- **In-game check:** a walk across each of the seven borders and back; a step into the bog refused in words; the spawn timed.
- **Commit:** `feat(maps): the peninsula's five cells (LSD13, QQ4)`
- **Shipped (Rev 11):** `8540640` on `feature/large-surfaces`, tree `980a585`, parent `f093056`; pushed from the home clone (Adam, 2026-12-19), with the tree the sandbox's commit and a `git am` on a fresh clone of the branch from GitHub gave. **The choices at STOPP 0** (Adam, 2026-12-19, each as recommended), tried first in the sandbox with `OPEN` at five and the five in `GRID_MAPS`, where 220 errors and 1 failure in `tests/test_grid_map.py`, 3 failures in `tests/test_seeding.py` and 3 in `tests/test_atlas_maps.py` became 334 tests in 9 modules passing. (a) **The edge nodes left out by class:** `map_rooms(module, zcoord)` beside `parsed_map` in `tests/test_grid_map.py` gives a map's nodes that are not an `EdgeNode`, as LS-T8's test already read East's rooms, and the four loops there and the ones in `tests/test_room_fragments.py` and `tests/test_room_refusals.py` read it; the size test counts every node, 4114's 611 under 625; the edge form's count reads 222, the peninsula's 213 and the test maps' 9. *Rejected:* leaving out a node whose prototype is `None`, as the contrib's spawn does — a room that lost its prototype would then pass the tests that are there to find it. (b) **The join's seed tests** (`_TheCellBase`, three classes, 8 tests) stand `alpha_north` and 4115 in `GRID_MAPS` alone (`CELL_AND_FIRST_MAP`), as `FIRST_MAP_ALONE` does. *Rejected:* `unspawned` raised to 4 — the join's tests would change with every cell opened. (c) **The tests named alone** in `tests/test_atlas_maps.py` (three) read 4115 with no other cell open (`ALONE`); the other figures are the five's. *Rejected:* letting them read `OPEN`, so they compare the five with the five and say nothing. (d) **DRM99** (`dr_t19.toml`, its `old` gone from `world/seed_data.py`) is left to LS-T11: LS-T9 touches only `GRID_MAPS` there. *Rejected:* taking it here, a mutant's repair in a data commit. Found reading for STOPP 0: `tests/test_distance.py` and `tests/test_haven.py` read the map modules' files too, and are run with the others. **Built.** `OPEN` holds the five; the generator writes `knagoz_4114` (579 rooms, 32 edge nodes, 55 refusing a step: `sea` and, toward the bog, `wetland`), `knagoz_4116` (436, 55), `knagoz_4117` (540, 34) and `knagoz_4257` (417, 36), and writes `knagoz_4115` again with 56 edge nodes and 28 rooms refusing where 80 did, the 52 whose only reason was a closed forest cell now crossing; 2,376 rooms, 213 edge nodes, 829 resource rows and 111 spawning rooms, 27 of them dens. 4115's origin stands at (2235, 981) and its module went from 34,433 to 31,581 bytes. `GRID_MAPS` names the five. **Tests:** `tests/test_atlas_maps.py` 85 (one new: the committed 4115's rooms, read off its map string, stand where 4115 alone put them — LSD10's test on the real module); `OWN_PROTOTYPES_4115` 28 + 48, where it was 80 + 48; `main` prints five plans. `tests/test_grid_map.py` 19, its generated maps' test counting 2,376 rooms. **Red before green:** with the four maps out of `GRID_MAPS`, 3 tests failed on 6 lines — the four open maps not named, 4115's edge nodes toward maps not read, 404 generated rooms where 2,376 were asked. Green: 335 tests in 9 modules in 180 s with `--parallel 2`. **Mutants:** none named; the 24 `old`s in the specs that name a changed file each match once but DRM99's, which matched nothing before (LS-T8's handoff). **In the sandbox's test database,** in a temporary module removed before the commit: the five added in 13.6 s and spawned together in 437.6 s, 2,376 rooms, and all 260 steps from a room into an edge node, over the seven borders, led to the room beyond, which had the exit back. **On the home machine** (Adam, 2026-12-19): a backup to `~/evennia-pre-LS-T9.db3`, its sha256 the live file's (`ac2bd95d…`); `add` for the four, the three answers on the screen each `Added (or readded) 1 XYMaps to grid.`; the spawn with no coordinate, timed by `time` at 11:36.63 (659.54 s user). **Found:** `evennia start` after the spawn answered that the Portal and the Server were already running, so the spawn ran beside a running server, against LSD16 (a), with no room's coordinate changed; `evennia reload` followed. The seed answered `'nodes': {'created': 704, 'skipped': 136}` and `'maps': {'joined': 6, 'unspawned': 0, 'cleared': 0, 'stranded': 0}`, nothing else created, as reckoned before the spawn; the rooms counted 579, 404, 436, 540 and 417. **The walk:** one crossing on each of the seven borders, by `teleport` to the room beside it and the step — 4114 (27,32) east to 4115 (1,21); 4114 (28,17) east to 4116 (6,23); 4115 (2,7) south to 4116 (6,23); 4115 (25,18) east to 4117 (1,20); 4115 (26,3) south to 4257 (7,23); 4116 (28,17) east to 4257 (6,21); 4117 (2,5) south to 4257 (8,23) — each landing on the room named. The step back was not walked in the game; each room landed on listed the exit back. From 4114 (1,7) `west` was refused in the bog's words.

---

## 11. Component LS6 — Out to players

### Task LS-T10 — The box measured
- **Goal:** how long a spawn and a `look` take on the alpha's box is known and written down, the live database untouched (LSD16).
- **Dependencies:** LS-T9, pushed.
- **Approach:** an operations task, taken slowly, each command with where it runs and what it should print: a restored copy of the box's database in a scratch directory, as L6.2's rehearsal makes one; the branch checked out there; the five maps added and spawned, timed; a `look` in a generated room timed as BF-T6 timed one; the directory removed. STOPP 0 takes the commands.
- **Testing:** none; it is a measurement.
- **In-game check:** none on the live game.
- **Commit:** `docs: the box's spawn and look, measured (LS-T10)`, on `main`: the Alpha Runbook §7 and World Grid Design §3.
- **Shipped (Rev 12):** one docs commit on `main` with this line, the Alpha Runbook Rev 32 (§7, *The peninsula on the box, measured*), World Grid Design Rev 16 (§3) and README Rev 201; measured on 2026-12-19 between 16:00 and 16:26 UTC on `pw-alpha`, from the home machine with Adam at the keyboard, every figure read off his screen. **The choices at STOPP 0** (Adam, 2026-12-19, each as recommended), each tried in the sandbox before it was put to him, on a database made as the box's was (§7's fresh order at `alpha-20261217`). (a) **The five cells, not 4115 alone.** LSD16 (d) says LS-T10 spawns 4115; this section says the five maps; the deploy at LS-T11 spawns all five at once (LSD16 e), so the stop to be promised is the five's. LSD16 is not changed. *Rejected:* 4115 alone, which measures a stop no one will take. (b) **A copy that is never started.** `git clone --no-checkout` of `~evennia/PolishedWorld` into `~evennia/pw-ls-t10`, the branch fetched from GitHub and checked out detached (`8540640`, tree `980a585`), the night's `evennia.db3` from `/var/backups/pw/2026-12-19/` by `install -m 600` (`integrity_check` `ok`) and no `secret_settings.py`; a guard printed the database the copy reads (`/home/evennia/pw-ls-t10/server/evennia.db3`) before `migrate` or the grid ran; every figure taken from the shell. The branch changes no migration, `requirements.txt` or `settings.py` since `alpha-20261217`, so `migrate` answered `No migrations to apply.` and the box's one venv was not touched. *Rejected:* L6.2's rehearsal's form, a started copy behind a tunnel — the same figures for a second server on a box of 1 GB, a copied key and two ports. (c) **The live game first.** The spawn ran under `nice -n 19` and `choom -n 1000`, from a `tmux` session, after `ss` counted no established connection on 4000 or 4002; `systemctl show evennia` read `ActiveEnterTimestamp=Thu 2026-12-17 20:24:30 UTC`, `MainPID=1316` and `NRestarts=0` before and after, and `free -m` 609 MB available before and 671 after. *Rejected:* stopping the real instance for the measurement — downtime before its length is known. (d) **The seed timed as well,** since LS-T11 runs it as `@py` in the started game (§7), where it holds the server while it runs. (e) **One docs commit,** this one; the line names the commit measured, `8540640`. (f) **L6.2's restore rehearsal first** (Adam: not yet run): it was run the same afternoon from the same night's file and is written in L6.2's own commit. **What the box gave** (one vCPU, 950 MB, the live server beside it; the sandbox's figure after each): `add` of the five, `Loaded and linked 6 map(s).`, 7.6 s (4.3–5.0 s); the spawn with no coordinate, `... spawn complete!`, **788.6 s** (387–392 s; 696.6 s on the home machine with the server running, LS-T9), at a peak of **460 MB** by `getrusage` (446–457 MB); the seed, `nodes` `created 829 / skipped 11`, `exits` `2 / 19`, maps `joined 6 / unspawned 0 / cleared 0 / stranded 0`, **140.8 s** (69–71 s), and again with `created 0` throughout, 106.7 s (51 s); the first `look` in a fresh process, which reads the six maps, **4,259 and 4,218 ms** (1,982–2,309 ms in five runs, 2,152 ms with `server/.cache` moved aside); a look after it, 15 rounds of 100 in each room, `return_appearance` 3.35–3.43 ms in Forest (14, 9) of 4115 and 4.47–4.67 ms at Shore (1, 7) of 4114, `get_display_desc` 2.48–2.67 ms; the database 1,155,072 bytes before and 23,212,032 after, the cache 16 MB, written by `add`. The copy was removed (`No such file or directory`). **For LS-T11's STOPP 0, not decided here:** LSD16 reckoned somewhat over six minutes from the sandbox; the box's spawn is thirteen; and after the start two waits fall on whoever is connected, the seed's two minutes and more and the first look's four seconds. **Testing:** none; it is a measurement. **In-game check:** none on the live game.

### Task LS-T11 — The suite, the merge and the deploy
- **Goal:** the branch is merged and tagged, and the peninsula is on the box (LSD16).
- **Dependencies:** LS-T10.
- **Approach:** the whole suite on the home machine, counted first; every mutant spec run once more, every `old` counted; the protocol played whole; the merge as a pull request with a merge commit, its tree worked out first; an annotated tag; the deploy by the Alpha Runbook §7 with a backup first and the server stopped. STOPP 0 takes the tag and the hour of the stop.
- **In-game check:** the protocol's walk, on the box.
- **Commit:** the merge commit; the tag.
- **Shipped (Rev 13):** merged as `623268e` by PR #51 with a merge commit (parents `5c964fa` and `8540640`), tree `5a5a90d` — the tree `git merge-tree --write-tree origin/main origin/feature/large-surfaces` gave before the PR — tagged `alpha-20261220` (annotated, `c48a7bf`) and deployed on `pw-alpha` on 2026-12-20, from the home machine with Adam at the keyboard; `feature/large-surfaces` is deleted on GitHub. **The suite:** counted in the sandbox with `CountRunner` (Testing Reference §27.1) at the branch's tip, 5,230 — not the handoff's 5,134, which began 5,064 at LS-T5 where that figure stood before LS-T1, leaving out LS-T1–LS-T4's 96 (20, 28, 31 and 17, counted commit by commit) — and run whole on Adam's machine: `Found 5230 test(s)`, `Ran 5230 tests in 625.387s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed, the log in `~/Downloads/ls-t11-svit.log`. `main`'s changes since the merge base are documents, none read by a test, so the suite was not run again on the merge. **The mutants:** every `old` in the eight LS specs matches once, and the eight ran in the sandbox one after another (`--parallel 2`, each mutant again serially after its parallel run, as the harness does), 25 of 25 killed: LSM1 2, LSM2 2, LSM3 1, LSM4 30, LSM5 27, LSM6 5, LSM7 9, LSM8 1, LSM9 17, LSM10 2, LSM11 1, LSM12 1, LSM13 3, LSM14 1, LSM15 10, LSM16 2, LSM17 9, LSM18 13, LSM19 3, LSM20 6, LSM21 6, LSM22 11, LSM23 6, LSM24 8, LSM25 1. Predicted before the run as the last recorded count, with *at least* where the spec's modules had gained tests since; LSM22 and LSM24 were given 6 exactly and killed 11 and 8, since LS-T9's tests read the edge nodes on all five maps (candidate 15 again). **Every `old` in every spec** was counted at the tip: 182 of 648, in 49 of 140 specs, match other than once, the same 182 as at the merge base. 151 name `world/melee.py` or `commands/melee_commands.py`, renamed `fight` at COD5 (`f05a45e`), and 123 of those would match once with the path changed; DRM99's stopped matching at PJ2 (`c61f1dd`), which gave The Den's row `start_distance`. **Choice at the mutants' STOPP** (Adam, 2026-12-20, as recommended): LS-T11 mends none, and LS-T12 writes a BACKLOG entry for the 182. *Rejected:* mending DRM99 and DRM46 on the branch before the merge — the tree moves, and 180 stay. **The protocol, whole, at home** (2026-12-20, on the database LS-T9 left): LS-T5's, LS-T6's, LS-T7's and LS-T9's in-game checks with what they left unwalked — a second seed answered `created 0` throughout, nodes `skipped 840` and `joined 6`, in 124.1 s; from the Old Temple by The Stile, Old Field, Sheepfold, Birch Stand and Shepherd's Lee to Open Heath, north into Forest (14, 9) and back; the square's three blackthorn lines and two of the sea's at Shore (11, 20); 28 wolves, The Den's and one in each of the peninsula's 27 dens, read by their prototype tag and not visited; the walks to a spring from (1, 18), seven steps to (6, 20), and from (25, 18), fourteen to (13, 16); `hunt rabbit` at (14, 11), the rabbit bolting; the seven borders crossed and crossed back, each step back on the room it began from; the bog's line and the sea's at 4114 (1, 7); and the time-of-day layer at evening and at dusk. **Choices at STOPP 0** (Adam, 2026-12-20, each as recommended): the tag `alpha-20261220`; the stop that morning, straight after the tag, since the alpha is not open (no cohort's accounts, registration closed); the seed as `@py` after the start, as the runbook has it; and `alpha-20261218` deployed in the same stop. *Rejected:* `alpha-20261218` first as a reload — a second deploy for nothing a player reads; a seed in `evennia shell` with the server stopped, tried now and written into the runbook's order — a trial for a deploy no one waited on (§12 carries it). **The deploy** (Alpha Runbook Rev 34, §7, *The peninsula deployed*): stopped at 08:04:23 UTC and started at 08:23:10, 18 min 47 s down; the spawn 772.3 s; the seed after the start 149.7 s. **In-game check:** the protocol's walk on the box — LS-T5's walk, the square and the sea, the seven borders both ways and the bog — every answer as at home.

### Task LS-T12 — The close
- **Goal:** the documents say what was built (lesson 5).
- **Dependencies:** LS-T11.
- **Approach:** the lesson candidates sorted with Adam and written into the register; World Grid Design, the Atlas note, Biome Fragments Design, the System Map, Testing Reference, the Alpha Runbook, roadmap, BACKLOG, the series handoff and README; this document's status. The prose is checked against the source before the commit.
- **Commit:** `docs: close out the large surfaces (LS-T12)`
- **Shipped (Rev 14):** one docs commit on `main`, `docs: close out the large surfaces (LS-T12)`, with the twelve documents its Rev line names, from the home machine with Adam at the keyboard on 2026-12-20; the state read first: `main` and the home clone at `442de82` (tree `e73f32f`), `origin` with `main` alone, the tag on `623268e`, the directory-vs-list loop 84/0. **Choices at STOPP 0** (Adam, 2026-12-20, each as recommended), each read in the source before it was put. (1) **The candidates** (§12), read against lessons 1–828 in one pass, each searched for by its words and every hit's rule read: thirteen lessons, 829–841, numbered by first candidate, 3 and 5 made one (a trial of two maps asked what a third and one alone do to its rule); 12 refines 803, 15 refines 689 and 19 refines 807. Four recurred and are not added — 6 (817), 11 (546), 14 (765), 20 (442, refined by 744). Two are facts about Evennia: 4 is Evennia Reference §14.16 already, and 18 goes to §14.1 (`XYZExit.create` writes the `room_*` tags, `xyzroom.py:614–620`). Candidate 17's first look was counted again, 1.8–2.1 times the sandbox's (4,259 ms against 1,982), where the line above said 1.8–2.2. *Rejected:* 3 and 5 as two lessons, one trial behind both. (2) **L6.2's findings** in the same pass: the Server's shutdown from `SIGINT` (`server/service.py:30–37, 67`; no `before shutdown` trigger, as the Portal's `portal/service.py:73`) goes to Evennia Reference §33; `systemd-run -p ExecStop=`, `rrsync error` and what a start needs are the box's and stay in the Alpha Runbook §6. None is a working rule. *Rejected:* a commit of their own. (3) **BACKLOG** (§12's *For LS-T12*): *The mutant specs' `old`s that match other than once*, counted again at `442de82` — 648 `old`s in 140 specs, 182 in 49, as LS-T11 found, 123 of the 151 that name a renamed file matching once with the path changed — which takes in *`he_t5.toml`'s P1 matches nothing* (one of the 182, closed) and finds that 33 of the 49 specs name a file that is gone and are refused whole (`tools/mutate.py:117–119`); *The seed in `evennia shell`, with the server stopped*, whose reason was read first — §7's *never between the spawn and it* (`e582d5d`, XG-T8) is a running server's, which holds its maps in `ndb` until `reload` (`xyzgrid.py:43–46, 136–175`), so it does not speak of the shell, and a start after a seed in the shell is what is untried; and the skiff as a line in *The sea as rooms, with boats*. *Rejected:* an entry for the skiff — one line of words, a wreck and not a boat. (4) **Adam's reading of the rooms at dusk and at night** was not given, and is carried under OQ-BF8 with its trigger, the alpha's first players. *At STOPP 1 Adam gave the night's:* a screenshot of Shore (11, 20) of `knagoz_4115` at 23:56 on the home server, in fog — a base line, the skiff, a summer line, the night's and the fog's, each from `world/room_fragments.py` — with no change asked; dusk waits (Biome Fragments Design Rev 6, OQ-BF8). (5) **Testing Reference §41**, in §40's form, with the script that counts every `old`. **Found writing, and put at STOPP 1** (Adam, 2026-12-20, each as recommended): three entries whose triggers the peninsula reaches, each annotated and none taken. *⛔ Regional weather* — the rooms state `forest`, and BF-T8 had asked this decomposition to read the entry, which it had not; the five cells' `temp` is 15–17 and `prec` 11–16, so the block moves to the climate (Atlas QP16–QP17). *The grid's `goto` and `path` are not given to players* — the borders are walked, the contrib's pathfinder stops at an edge node, and the trigger is now a player's asking or the bog. *More forest species* — LS-T7 is merged, and the species go on in their own design note (Adam, 2026-12-19). *Rejected:* lifting the weather's block for a difference of a degree or two; `path` before a player has walked the land. **The registers:** the System Map gains `EdgeNode`, the direction commands and their words, and the row *The large surfaces* (`tools/check_seams.py` 34 rows and 145 symbols before, 35 and 149 after; `tools/check_mermaid.mjs` parses before and after); the suite counted again on `main`, 5,230 (`CountRunner`). **Testing:** none; it is documents. Every figure in it was counted from the source or the record named beside it before the commit (lesson 5).

---

## 12. Carried

**Open questions** stay in their notes. OQ-BF2 (where `brook`, `stream` and `river` divide) is open, with §4's figures; OQ-BF8 and Atlas QQ2b have LS-T5's walk and wait for the alpha's first players — Adam's reading after the walk (LS-T5's *Shipped* line): the fragment lines repeat far too often, and the refusals at the hedge and the coast are really unnecessary where no exit is listed; both are answered below, *Between LS-T6 and LS-T7*; OQ-XG11 (`goto` and `path`), BF10 (a zone level), QQ13 (`mountain`) and QP8 with OQ-BF6 (a border that blends) are not taken here.

**Between LS-T6 and LS-T7** (Rev 8; Adam, 2026-12-19, at the home machine, each as recommended).
- **The repetitions (OQ-BF8): twenty variants to a `forest` state.** Measured first, with `variant_for` and the real table, along every unbroken row and column of four rooms or more in `knagoz_4115` — 47 walks, 806 steps — in all 112 states of season, time and weather: a room read 3.8 lines, and 43% of them had stood in one of the three rooms before it, 1.64 to a step; chance with five variants is 1 − (4/5)³, 49%. Tried on made-up variants before any were written: 8 gave 1.14, 10 gave 0.94, 15 gave 0.64; season and time laid in half the rooms by a digest gave 1.02 with five and 0.60 with ten, a line shorter. *Rejected:* a spacing rule that bars the variant a neighbour scores highest — 1.63 with five made-up variants along row 9 and column 2, where the same five with no rule gave 1.64, since a neighbour that is itself barred reads another, and a rule that sees what its neighbours show is not local or is a fixed pattern that repeats every fifth room and moves nearly every room when a variant is added (BF7); season and time in half the rooms — half the rooms would not say the time of day, kept as a second step if twenty is not enough. **`53e117c`**, `feat(words): ten variants to a forest state (OQ-BF8)`, tree `e2ec099`, parent `558049d`: five new variants after BF-T2's five in each of the 18 states and the base, 95 lines, and the coast's *mooring post*, a mooring where no boat exists, replaced by *A line of dried wrack shows how far the last storm tide reached.* Measured again: 23%, 0.88 to a step. Adam walked it (*now it is a little better*) and asked for twenty. **`ae9fc8a`**, `feat(words): twenty variants to a forest state (OQ-BF8)`, tree `8fb457a`, parent `53e117c`: ten more after the ten, 190 lines, and four of the ten's mended (*great oak*, a boulder's *shoulders*, *crab apples*, *feet* on an alder) so that no new line shares a word with them across layers; as BF7 says, the rooms they won may read another line. Measured: 13%, 0.48 to a step. Adam walked it (*good enough for now; it proves the system works, and if players complain later it can grow*). Each line was checked by a script against every line of another layer it can stand beside, for a shared word that carries meaning: 11 pairs remain in the 380, nine of them BF-T2's own (*cut*, *wet*, *hollow*, *thick*, *fill*, *litter*, *bare*) and two common verbs (*grow*, *see*). The lines were written from a forest handbook Adam bought (Happicat Creations, 2023, personal use only) and a blog post (Rebecca Shedd, *The Worldbuilder's Toolkit: Forests*, 2026) as lists of subjects only; no sentence of either is in the module. **Tests,** at each commit, in the sandbox: `tests.test_room_fragments` and `test_room_layers` 64 OK; `test_room_fragments_hook`, `test_room_refusals`, `test_atlas_extraction`, `test_atlas_maps`, `test_grid_fragments`, `test_grid_map`, `test_seeding` and `test_atlas_probe` 248 OK, one skipped. `tools/mutants/bf_t1.toml`'s BFM1 named the whole `foggy` tuple and was rewritten each time with the same meaning, as the spec says; BFM1 2, BFM2 2, BFM3 2, BFM4 12, all killed, as predicted. Every other `old` in the specs whose files were touched matched once.
- **The refused steps keep their words (LSD7, QP22).** Tried in the test database at The Stile: a step the room states a kind for answered *The undergrowth closes into a wall of holly and bramble.*; a step it states none for, *There is no way south from here.*; with the four direction commands taken out, *Command 'west' is not available. Maybe you meant "sheet", "setdesc" or "rest"?* A player who reads the exits never sees a reason; one who steps anyway learns that the land ends there and is not a fault. At a closed forest cell or the settlement's hedge nothing else says so: the neighbour looks like more forest. *Rejected:* the plain line everywhere — a no with no why, the invisible wall in words; and taking the reasons out would change the generator, 80 prototypes in 4115's module with a spawn, Cairn and Shepherd's Lee, three test modules and `ls_t3`–`ls_t5`, while `refused` marks where LS-T8's and LS-T9's edge nodes go. Cairn and Shepherd's Lee keep their hedge, and the generator keeps writing `refused`.
- **Still as LS-T5 saw it:** the seed's exit is listed after the map's own (*east, west, and north* on Open Heath).

**BACKLOG entries added with this document (Rev 184):** rivers and lake shores on a generated map (LSD8); the sea as rooms, with boats (LSD7); swimming (LSD7); a spawn while the server runs (LSD16). **Added at Rev 8 (BACKLOG Rev 185):** more forest species — the deer, the boar and the badger (Adam, from the handbook's lists, for after LS-T7).

**For LS-T12 (Rev 13).** Three BACKLOG entries and a reading: the 182 mutant `old`s that match other than once (LS-T11's *Shipped* line); the seed in `evennia shell` with the server stopped, before the alpha opens, so that its minutes fall inside the stop and not on the players (124.1 s at home, 149.7 s and 106.7 s on the box); and a coast room's *skiff* (Shore (11, 20)) beside LS-T5's mooring post, boats where none exist yet. Adam's reading of the rooms at dusk and at night is not yet given. *(Rev 14: taken at LS-T12 — two BACKLOG entries and an annotation; the night's reading given at STOPP 1 and the dusk's carried, both under OQ-BF8.)*

**Lesson candidates,** to be sorted at LS-T12. *(Rev 14: sorted at LS-T12's STOPP 0 — Lessons 829–841; see LS-T12's *Shipped* line.)*
1. A figure in a design note is asked where it came from before a tool is held to it: the peninsula's 2,372 rooms were an area times four, and a rasterisation gives 2,377 (§4).
2. A lookup by the nearest point needs the points it must lose to: an extraction of the land cells alone made every coast cell two and a half times its size (LSD1).
3. A rule found in a trial of two maps is asked what a third does to it: an origin at the least of rooms and edge nodes moves every room when a neighbour is opened (LSD10).
4. Two commands that share a key or an alias are one command to a merge: an exit named `north` replaced a command keyed `north` with three other directions as its aliases, and took those with it (LSD7).
5. A spawn of one map is tried with its neighbour missing before a deploy order is written: it raised and left rooms with no exits (LSD16).
6. A feature is weighed against the land it would first be seen on: no river cell lies near the peninsula, so the river's code would have been tested on maps that are never spawned (LSD8).
7. A third-party field is read for its type before a choice keeps it: the export's lake `cells` is a count, so an extraction that kept it as the probe did could not tell a lake's cell from the sea's (LS-T1).
8. A filter on a true id drops the row whose id is 0: the probe's `named()` lost the first marker, since `pack.markers` begins at 0 where `pack.burgs` begins with a placeholder 0 (LS-T1).
9. A search that grows until it finds nothing is asked what it does where nothing bounds it: a cell at the map's edge reaches past it, and the ring round its point grew for ever; the made-up atlas's bog, with nothing west of it, found it, and on the committed file 35 land cells would have done the same (LS-T2).
10. A test's name is unique in its module when a harness counts failures by name: `tools/mutate.py` reads `FAIL: <name> (<class>)` into a set of names, so two classes' `test_by_its_key` would have been counted as one; LS-T3's were renamed before the mutants ran (LS-T3).
11. A table with readers outside the task is read for every reader before a row is added: `GRID_MAPS` is read by the seed's grid pass and its tests and by two censuses besides the map tests the decomposition named, and a second map changed eight tests' results (LS-T4).
12. A test that stands in for a command does each step the command does: `add_maps` without the `reload` that `evennia xyzgrid add` runs after it left the grid's loaded maps without the new one, the spawn spawned nothing, and the failure read as the seed's (LS-T5).
13. A mutant is asked which guarantee it leaves standing before a test of that guarantee is named to kill it: blocks cut from each map's frame still give each cell one spring to 8 × 8, so the farthest room stayed ten steps from water under LSM17, and only a test across the cells saw the frame (LS-T6).
14. A figure put to a STOPP for the whole peninsula is worked out on every cell, not on the one at hand: STOPP 0 gave 4115's ranges, 13 rooms each and none shared, for all, and the generator then found a room picked for two species in 4116 and ranges of 7 to 13 rooms with six rooms shared (LS-T7).
15. A mutant's count is predicted from the tests as they stand, not from the figures in its spec's header: `ls_t2.toml` still gave LSM6 and LSM7 their counts from LS-T2, 3 each, and the tests added since — the drift test and `main --write` for both, three more for LSM7 — had grown them to 5 and 8 before LS-T8 added three to LSM7 (LS-T8).
16. A step that LSD16 says is taken with the server stopped is checked in the shell just before it, not taken from the handoff: the handoff said the server was stopped, and only `evennia start` after the spawn said it had been running through it (LS-T9).
17. A figure from the sandbox is not promised for the box: the same steps ran about twice as long there — the spawn 2.0 times, the seed 2.0–2.1, the first look 1.8–2.2, `add` 1.5–1.8 — and LSD16's six minutes became thirteen (LS-T10).
18. A count of a map's rooms is not a count of its Z tag: `room_z_coordinate` is on the map's exits too, and `search_tag("knagoz_4115", category="room_z_coordinate")` gave 1,988, 404 rooms and 1,584 exits; rooms are counted with `GridRoom.objects.filter_xyz` (LS-T11).
19. A copy made by `sqlite3 .backup` takes the shell's umask: the deploy's copy of the box's database came `-rw-r--r--` with the accounts' password hashes in it, and was set to `0600` by hand (LS-T11).
20. A suite's figure is read from the runner, never added up from handoffs: LS-T11's handoff put 5,064 before LS-T5, where it stood before LS-T1, and 96 tests were missing from its sum (lesson 442 again; LS-T11).

---

## Appendix A — The rasterisation and the water cells (Rev 1)

Run as `python3 -I A1_raster.py <Full.json>` and `python3 -I A2_water_cells.py <Full.json> <the probe's extraction>`, the second after `python3 -I tools/atlas_probe.py <Full.json> --write-extraction <file>`. The first lays a lattice of 500 m over the peninsula and asks the nearest cell point, once with every packed cell's point and once with the land cells' only, with the room's corner (`off 0.0`) and its centre (`off 0.25`) deciding; it prints the five cells' rivers, of which there are none, and the flux of the map's river cells. The second asks whether the water cells beside land answer as all of them do, and measures the extraction three ways.

`A1_raster.py`:

```python
import json,sys,math
from scipy.spatial import cKDTree
f=json.load(open(sys.argv[1])); cells=f['pack']['cells']
pts=[c['p'] for c in cells]
want=[(1112.6,586.0),(1124.7,585.0),(1123.5,590.0),(1136.9,583.9),(1134.4,594.0)]
allT=cKDTree(pts)
ids=[int(allT.query(w)[1]) for w in want]; print('ids',ids)
for i in ids:
    c=cells[i]; print(i,c['p'],'h',c['h'],'biome',c['biome'],'area',c['area'],'t',c.get('t'),'r',c['r'],'fl',c['fl'],'haven',c['haven'],'burg',c['burg'],'nbrs',[(n,cells[n]['h']>=20,cells[n]['biome']) for n in c['c']])
land=[c for c in cells if c['h']>=20]; landT=cKDTree([c['p'] for c in land])
def ras(tree,idmap,off):
    cnt={i:0 for i in ids}; box={}
    for gx in range(2180,2300):
        for gy in range(1130,1220):
            x=gx*0.5+off; y=gy*0.5+off
            j=idmap(int(tree.query((x,y))[1]))
            if j in cnt:
                cnt[j]+=1; b=box.setdefault(j,[gx,gx,gy,gy]); b[0]=min(b[0],gx);b[1]=max(b[1],gx);b[2]=min(b[2],gy);b[3]=max(b[3],gy)
    return cnt,{k:(v[1]-v[0]+1,v[3]-v[2]+1) for k,v in box.items()}
for off in (0.0,0.25):
    a=ras(allT,lambda k:k,off); print('all cells off',off,a[0],sum(a[0].values()),a[1])
    b=ras(landT,lambda k:land[k]['i'],off); print('land only off',off,b[0],sum(b[0].values()),b[1])
# rivers touching
rv={r['i']:r for r in f['pack']['rivers']}
for i in ids:
    if cells[i]['r']: print('river',i,rv[cells[i]['r']]['name'],rv[cells[i]['r']].get('discharge'), [k for k in rv[cells[i]['r']] ])
print('river keys',list(f['pack']['rivers'][0].keys()))
fl=sorted(c['fl'] for c in land if c['r']); print('flux of river cells: n',len(fl),'p10',fl[len(fl)//10],'med',fl[len(fl)//2],'p90',fl[9*len(fl)//10],'max',fl[-1])
print('biomes',[(b) for b in f['pack']['biomes']['name']] if isinstance(f['pack']['biomes'],dict) else str(f['pack']['biomes'])[:300])
```

`A2_water_cells.py`:

```python
import json,sys,gzip,hashlib
from scipy.spatial import cKDTree
f=json.load(open(sys.argv[1])); cells=f['pack']['cells']
land={c['i'] for c in cells if c['h']>=20}
shore={n for c in cells if c['i'] in land for n in c['c'] if n not in land}
print('land',len(land),'water',len(cells)-len(land),'water beside land',len(shore))
A=cKDTree([c['p'] for c in cells])
sub=[c for c in cells if c['i'] in land or c['i'] in shore]; S=cKDTree([c['p'] for c in sub])
# every 500 m point over a 400x300 km window round the peninsula, and a coarse 2 km lattice over the map
def cmp(pts):
    a=A.query(pts)[1]; s=S.query(pts)[1]; d=0; dl=0
    for p,i,j in zip(pts,a,s):
        ci=cells[i]['i']; cj=sub[j]['i']
        la= ci in land; lb= cj in land
        if (ci if la else -1)!=(cj if lb else -1): d+=1
    return d
w=[(x*0.5,y*0.5) for x in range(1900,2700) for y in range(900,1500)]
print('window 400x300 km at 500 m:',len(w),'points, land-cell answers that differ:',cmp(w))
m=[(x*2.0,y*2.0) for x in range(960) for y in range(540)]
print('whole map at 2 km:',len(m),'points, differ:',cmp(m))
ext=json.load(open(sys.argv[2]))
water=[[c['i'],c['p']] for c in cells if c['i'] not in land]
ws=[[c['i'],c['p']] for c in cells if c['i'] in shore]
for name,extra in (('land only (probe)',None),('+ every water cell',water),('+ water beside land',ws)):
    e=dict(ext); 
    if extra is not None: e['water']=extra
    b=json.dumps(e,separators=(',',':'),sort_keys=True,ensure_ascii=False).encode()
    print(f'{name:22} {len(b):>8,} bytes  gz {len(gzip.compress(b,mtime=0)):>7,}  sha {hashlib.sha256(b).hexdigest()[:12]}')
```

---

## Appendix B — The modules (Rev 1)

Run as `python3 -I B_modules.py <Full.json>`, and again with `PYTHONHASHSEED=7`. A draft of the generator: it writes `out_<cell>.py` for each of the five cells. Its frame has Y negative northward, from before LSD3, and its origin is Appendix A of World Grid Design's, from before LSD10.

`B_modules.py`:

```python
"""Trial for STOPP 0 point 2: one cell as a written module, against a module that works the map out at import."""
import json, sys, time, hashlib, pprint
from scipy.spatial import cKDTree
OPEN = (4114, 4115, 4116, 4117, 4257)
ROOM_KM = 0.5
def load(path):
    f = json.load(open(path)); return f["pack"]["cells"]
def owner_fn(cells):
    tree = cKDTree([c["p"] for c in cells])
    def owner(gx, gy):            # world room (gx, gy), y growing north
        return int(tree.query(((gx + 0.5) * ROOM_KM, (-gy - 0.5) * ROOM_KM))[1])
    return owner
def build(cells, cell):
    owner = owner_fn(cells); land = {c["i"] for c in cells if c["h"] >= 20}
    px, py = cells[cell]["p"]; gx0, gy0 = int(px / ROOM_KM), int(-py / ROOM_KM)
    rooms = {}; edges = {}; coast = set()
    R = 45
    for gx in range(gx0 - R, gx0 + R):
        for gy in range(gy0 - R, gy0 + R):
            if owner(gx, gy) != cell: continue
            rooms[(gx, gy)] = "#"
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                n = owner(gx+dx, gy+dy)
                if n == cell: continue
                if n in OPEN: edges[(gx+dx, gy+dy)] = n
                elif n not in land: coast.add((gx, gy))
    allc = set(rooms) | set(edges)
    ox, oy = min(x for x,_ in allc), min(y for _,y in allc)
    loc = {(x-ox, y-oy): "#" for x,y in rooms}; loc.update({(x-ox, y-oy): "E" for x,y in edges})
    mx, my = max(x for x,_ in loc), max(y for _,y in loc)
    grid = [[" "]*(2*mx+1) for _ in range(2*my+1)]
    for (X,Y),ch in loc.items(): grid[2*Y][2*X] = ch
    for (X,Y),ch in loc.items():
        if ch != "#": continue
        for dx,dy,l in ((1,0,"-"),(0,1,"|"),(-1,0,"-"),(0,-1,"|")):
            if (X+dx,Y+dy) in loc: grid[2*Y+dy][2*X+dx] = l
    rows = ["   " + "".join(r).rstrip() for r in reversed(grid)]
    mapstr = "\n".join([" +", ""] + rows + ["", " +"])
    protos = {(x-ox, y-oy): {"prototype_parent": "ROOM", "attrs": [("coast", True, None, "")]} for x,y in sorted(coast)}
    return {"zcoord": f"knagoz_{cell}", "map": mapstr, "origin": [ox, oy],
            "edges": {f"{x},{y}": f"knagoz_{n}" for (x,y),n in sorted(edges.items())},
            "prototypes": protos, "nrooms": len(rooms), "span": (mx+1, my+1), "ncoast": len(coast), "nedge": len(edges)}
if __name__ == "__main__":
    t=time.perf_counter(); cells = load(sys.argv[1]); t1=time.perf_counter()-t
    tot=0
    for cell in OPEN:
        t=time.perf_counter(); d = build(cells, cell); dt=time.perf_counter()-t
        src = ("ZCOORD = %r\nORIGIN = %r\nMAP = r'''\n%s\n'''\nEDGES = %s\nCOAST = %s\n" %
               (d["zcoord"], d["origin"], d["map"], pprint.pformat(d["edges"], width=100), pprint.pformat(sorted(d["prototypes"]), width=100, compact=True)))
        open(f"out_{cell}.py","w").write(src); tot+=d["nrooms"]
        print(f"{cell}: rooms {d['nrooms']:4} span {d['span']} coast rooms {d['ncoast']:3} edge nodes {d['nedge']:3}  module {len(src):6,} bytes, {src.count(chr(10)):4} lines  sha {hashlib.sha256(src.encode()).hexdigest()[:10]}  built in {dt*1000:.0f} ms")
    print("rooms in all:", tot, f" export parsed in {t1*1000:.0f} ms")
```

---

## Appendix C — The frame, the coast, the edge and the refused step (Rev 1)

`python3 -I C1_frame_coast_edge.py <Full.json>` lays the peninsula in LSD3's frame and counts its components, its coast rooms and its rooms beside closed land. `C2_test_trial_edge.py` was saved as `tests/test_trial_edge.py` in the clone, run with `evennia test --settings settings.py tests.test_trial_edge` and removed; a first form of it, with one command keyed `north` and the aliases `n`, `south`, `s`, `east`, `e`, `west` and `w`, gave the result §4 names.

`C1_frame_coast_edge.py`:

```python
import json,sys,collections
from scipy.spatial import cKDTree
f=json.load(open(sys.argv[1])); cells=f['pack']['cells']
OPEN=(4114,4115,4116,4117,4257); land={c['i'] for c in cells if c['h']>=20}
T=cKDTree([c['p'] for c in cells]); H=1080*2
def owner(wx,wy): return int(T.query(((wx+0.5)*0.5,(H-1-wy+0.5)*0.5))[1])
rooms={}
for wx in range(2180,2300):
    for wy in range(H-1-1230,H-1-1120):
        o=owner(wx,wy)
        if o in OPEN: rooms[(wx,wy)]=o
print('rooms',len(rooms),collections.Counter(rooms.values()))
print('world x',min(x for x,_ in rooms),max(x for x,_ in rooms),'y',min(y for _,y in rooms),max(y for _,y in rooms))
D4=((1,0),(-1,0),(0,1),(0,-1)); D8=D4+((1,1),(1,-1),(-1,1),(-1,-1))
# connectivity over 4 directions, whole peninsula and each cell alone
def comps(S):
    seen=set(); out=[]
    for s in S:
        if s in seen: continue
        st=[s]; seen.add(s); n=0
        while st:
            x,y=st.pop(); n+=1
            for dx,dy in D4:
                q=(x+dx,y+dy)
                if q in S and q not in seen: seen.add(q); st.append(q)
        out.append(n)
    return sorted(out,reverse=True)
print('peninsula components',comps(set(rooms)))
for c in OPEN: print(' cell',c,comps({k for k,v in rooms.items() if v==c}))
kinds=collections.Counter(); closed=collections.Counter(); c4=set(); c8=set(); shut=set()
for (x,y),o in rooms.items():
    for d in D8:
        n=owner(x+d[0],y+d[1])
        if n in OPEN: continue
        if n in land:
            if d in D4: shut.add((x,y)); closed[(o,n,cells[n]['biome'])]+=1
        else:
            c8.add((x,y))
            if d in D4: c4.add((x,y))
print('coast rooms by 4 neighbours',len(c4),' by 8',len(c8))
print('rooms with a step into closed land',len(shut),dict(closed))
print('biome names',{i:n for i,n in enumerate(f['pack']['biomes']['name'])} if isinstance(f['pack']['biomes'],dict) else [b['name'] for b in f['pack']['biomes']])
print('features of water nbrs',{cells[n]['f']:(f['pack']['features'][cells[n]['f']]['type'],f['pack']['features'][cells[n]['f']].get('name')) for c in OPEN for n in cells[c]['c'] if n not in land})
```

`C2_test_trial_edge.py`:

```python
from unittest import mock
from evennia import CmdSet, Command, create_object
from evennia.utils.test_resources import EvenniaTest
from typeclasses.exits import Exit

def make(direction, short):
    class CmdNoWay(Command):
        key = direction
        aliases = [short]
        locks = "cmd:all()"
        def func(self):
            why = (self.caller.location.db.no_way or {}).get(direction)
            self.caller.msg(why or "You cannot go that way.")
    return CmdNoWay

class NoWaySet(CmdSet):
    key = "noway"
    def at_cmdset_creation(self):
        for d, s in (("north", "n"), ("south", "s"), ("east", "e"), ("west", "w")):
            self.add(make(d, s)())

class T(EvenniaTest):
    def test_trial(self):
        self.char1.cmdset.add(NoWaySet, persistent=False)
        self.room1.db.no_way = {"west": "The ground gives way to black water and sedge; there is no path into the bog."}
        create_object(Exit, key="north", aliases=["n"], location=self.room1, destination=self.room2)
        for word in ("north", "n", "west", "w", "south"):
            self.char1.location = self.room1
            with mock.patch.object(self.char1, "msg") as m:
                self.char1.execute_cmd(word)
            said = [str(c.args[0] if c.args else c.kwargs.get("text"))[:70] for c in m.call_args_list]
            print(f"\n{word:6} -> in {self.char1.location.key}; told: {said[-1] if said else None}")
```

---

## Appendix D — The rivers (Rev 1)

Run as `python3 -I D_rivers.py <Full.json>`.

`D_rivers.py`:

```python
import json,sys,collections,math
from scipy.spatial import cKDTree
f=json.load(open(sys.argv[1])); P=f['pack']; cells=P['cells']; land={c['i'] for c in cells if c['h']>=20}
T=cKDTree([c['p'] for c in cells])
rv=P['rivers']
print('rivers',len(rv),'types',collections.Counter(r['type'] for r in rv))
print('cells entries <0 or not in pack:',sum(1 for r in rv for c in r['cells'] if not 0<=c<len(cells)), ' last cell is water:',sum(1 for r in rv if 0<=r['cells'][-1]<len(cells) and r['cells'][-1] not in land),'of',len(rv))
rc=[c for c in cells if c['i'] in land and c['r']]
fl=sorted(c['fl'] for c in rc); q=lambda p: fl[int(p*(len(fl)-1))]
print('land river cells',len(rc),'flux min',fl[0],'p25',q(.25),'p33',q(.33),'p50',q(.5),'p67',q(.67),'p75',q(.75),'p90',q(.9),'max',fl[-1])
nr=sorted(c['fl'] for c in cells if c['i'] in land and not c['r']); print('land cells with no river: flux max',nr[-1],'p90',nr[int(.9*len(nr))])
# each river: flux at source cell and at last land cell, by type
byt=collections.defaultdict(list)
for r in rv:
    lc=[c for c in r['cells'] if 0<=c<len(cells) and c in land]
    if lc: byt[r['type']].append((cells[lc[0]]['fl'],cells[lc[-1]]['fl'],len(lc),r['discharge'],r['width']))
for t,v in byt.items():
    m=sorted(x[1] for x in v); print(f"  {t:8} n {len(v):3} cells med {sorted(x[2] for x in v)[len(v)//2]:2}  flux at mouth min {m[0]} med {m[len(m)//2]} max {m[-1]}  width km max {max(x[4] for x in v)}")
for lo,hi in ((60,150),(50,150),(75,200),(100,300)):
    c=collections.Counter('brook' if x<lo else 'stream' if x<hi else 'river' for x in fl); print(f'thresholds {lo}/{hi}:',dict(c))
# rasterise every river at 500 m: segment between consecutive cell points, rooms whose square the line passes
H=2160
def room(x,y): return (int(x/0.5), H-1-int(y/0.5))
def owner(w): return int(T.query(((w[0]+0.5)*0.5,(H-1-w[1]+0.5)*0.5))[1])
tot=0; foreign=0; seaR=0; per=collections.Counter(); gaps=0
for r in rv:
    cs=[c for c in r['cells'] if 0<=c<len(cells)]
    prev=None
    for a,b in zip(cs,cs[1:]):
        (x0,y0),(x1,y1)=cells[a]['p'],cells[b]['p']; n=int(math.hypot(x1-x0,y1-y0)/0.05)+1
        seen=[]
        for k in range(n+1):
            w=room(x0+(x1-x0)*k/n,y0+(y1-y0)*k/n)
            if not seen or seen[-1]!=w: seen.append(w)
        for u,v in zip(seen,seen[1:]):
            if abs(u[0]-v[0])+abs(u[1]-v[1])>1: gaps+=1
        for w in seen:
            o=owner(w); tot+=1
            if o not in land: seaR+=1
            elif o not in (a,b): foreign+=1
            else: per[o]+=1
print('river rooms laid',tot,' in water cells',seaR,' in a land cell that is neither end of the segment',foreign,' diagonal steps along the line',gaps)
v=sorted(per.values()); print('river rooms in a river cell: min',v[0],'med',v[len(v)//2],'max',v[-1],' cells',len(v))
near=[c for c in rc if abs(c['p'][0]-1115)<40 and abs(c['p'][1]-575)<40]
print('river cells within 40 km of the peninsula:',[(c['i'],c['p'],c['fl'],c['biome'],next(r['name'] for r in rv if r['i']==c['r'])) for c in near][:8])
```

---

## Appendix E — Two real cells as two maps (Rev 1)

`E1_trial_cells.py` was saved as `tests/trial_cells.py`, and `E2_test_trial_cells.py` and then `E3_test_trial_one.py` as `tests/test_trial_cells.py`, each run with `evennia test --settings settings.py tests.test_trial_cells` in the background and removed. The map module reads the Full export from the path written in it. Its origin is the least of a cell's rooms and edge nodes, from before LSD10, and its edge node reads its target from the map's `options` (LSD9).

`E1_trial_cells.py`:

```python
"""Trial (not committed): two real cells of the peninsula as two maps, crossed by edge nodes."""
import json
from scipy.spatial import cKDTree
from evennia.contrib.grid.xyzgrid.xymap_legend import MapNode, MapTransitionNode

OPEN = (4115, 4116)
H = 2160
_cells = json.load(open("/home/claude/atlas_in/full.json"))["pack"]["cells"]
_T = cKDTree([c["p"] for c in _cells])
_land = {c["i"] for c in _cells if c["h"] >= 20}

def owner(wx, wy):
    return int(_T.query(((wx + 0.5) * 0.5, (H - 1 - wy + 0.5) * 0.5))[1])

class EdgeNode(MapTransitionNode):
    symbol = "E"
    def get_spawn_xyz(self):
        return tuple(self.xymap.options["edges"][f"{self.X},{self.Y}"])
    def build_links(self):
        MapNode.build_links(self)

def _attr(k, v):
    return (k, v, None, "")

def cell_rooms(cell):
    px, py = _cells[cell]["p"]; cx, cy = int(px / 0.5), H - 1 - int(py / 0.5)
    return {(x, y) for x in range(cx - 45, cx + 45) for y in range(cy - 45, cy + 45) if owner(x, y) == cell}

ROOMS = {c: cell_rooms(c) for c in OPEN}
def frame(cell):
    edge = {}
    for (x, y) in ROOMS[cell]:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for n in OPEN:
                if n != cell and (x + dx, y + dy) in ROOMS[n]:
                    edge[(x + dx, y + dy)] = n
    allc = ROOMS[cell] | set(edge)
    return edge, (min(x for x, _ in allc), min(y for _, y in allc))
FRAMES = {c: frame(c) for c in OPEN}

def build(cell):
    edge, (ox, oy) = FRAMES[cell]
    loc = {(x - ox, y - oy): "#" for x, y in ROOMS[cell]}
    edges = {}
    for (x, y), n in edge.items():
        loc[(x - ox, y - oy)] = "E"
        nx, ny = FRAMES[n][1]
        edges[f"{x - ox},{y - oy}"] = [x - nx, y - ny, f"trial_{n}"]
    mx, my = max(x for x, _ in loc), max(y for _, y in loc)
    grid = [[" "] * (2 * mx + 1) for _ in range(2 * my + 1)]
    for (X, Y), ch in loc.items():
        grid[2 * Y][2 * X] = ch
    for (X, Y), ch in loc.items():
        if ch == "#":
            for dx, dy, l in ((1, 0, "-"), (0, 1, "|"), (-1, 0, "-"), (0, -1, "|")):
                if (X + dx, Y + dy) in loc:
                    grid[2 * Y + dy][2 * X + dx] = l
    rows = ["   " + "".join(r).rstrip() for r in reversed(grid)]
    room = {"prototype_parent": "xyz_room", "key": "Forest", "desc": "",
            "attrs": [_attr("is_indoor", False), _attr("is_haven", False), _attr("thermal_regime", None),
                      _attr("start_distance", None), _attr("spawn_creatures", None), _attr("spawn_wait", None),
                      _attr("desc_spring", ""), _attr("desc_summer", ""), _attr("desc_autumn", ""),
                      _attr("desc_winter", ""), _attr("biome", "forest"), _attr("coast", False), _attr("river", None)]}
    return {"zcoord": f"trial_{cell}", "map": "\n".join([" +", ""] + rows + ["", " +"]),
            "legend": {"E": EdgeNode}, "prototypes": {("*", "*"): room},
            "options": {"origin": [ox, oy], "edges": edges}}

XYMAP_DATA_LIST = [build(c) for c in OPEN]
```

`E2_test_trial_cells.py`:

```python
import tempfile, time
from unittest import mock
from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid, get_xyzgrid
from evennia.utils.test_resources import EvenniaTest
from tests import trial_cells as M
from typeclasses.gridrooms import GridRoom, GridExit

def launcher():
    for grid in XYZGrid.objects.all():
        grid.ndb.grid = None; grid.ndb.loaded = False
    return get_xyzgrid()

DIRS = {(1, 0): "east", (-1, 0): "west", (0, 1): "north", (0, -1): "south"}
class T(EvenniaTest):
    def setUp(self):
        super().setUp()
        cache = tempfile.TemporaryDirectory(); self.addCleanup(cache.cleanup)
        p = mock.patch.object(xymap, "_CACHE_DIR", cache.name); p.start(); self.addCleanup(p.stop)
    def tearDown(self):
        for grid in XYZGrid.objects.all(): grid.delete()
        super().tearDown()
    def room(self, w):
        for c in M.OPEN:
            if w in M.ROOMS[c]:
                ox, oy = M.FRAMES[c][1]
                return GridRoom.objects.get_xyz(xyz=(w[0] - ox, w[1] - oy, f"trial_{c}"))
    def test_trial(self):
        t = time.perf_counter(); g = launcher(); g.add_maps(*g.maps_from_module("tests.trial_cells")); g.reload()
        print(f"\nadd and load (parse, matrix): {time.perf_counter() - t:.1f} s")
        t = time.perf_counter(); launcher().spawn(); print(f"first spawn: {time.perf_counter() - t:.1f} s")
        nr = GridRoom.objects.count(); ne = GridExit.objects.count()
        print("rooms", nr, "expected", sum(len(v) for v in M.ROOMS.values()), "exits", ne)
        exp = ok = bad = 0
        allr = set().union(*M.ROOMS.values())
        for c in M.OPEN:
            for w in M.ROOMS[c]:
                here = None
                for (dx, dy), d in DIRS.items():
                    n = (w[0] + dx, w[1] + dy)
                    if n not in allr or n in M.ROOMS[c]: continue
                    here = here or self.room(w); exp += 1
                    ex = [e for e in here.exits if e.key == d]
                    if len(ex) == 1 and ex[0].destination == self.room(n): ok += 1
                    else: bad += 1
        print(f"crossings expected {exp}, ok {ok}, faults {bad}; edge nodes {[len(f[0]) for f in M.FRAMES.values()]}")
        # walk across and back with the project's character
        c0 = M.OPEN[0]; w = next(w for w in sorted(M.ROOMS[c0]) if any((w[0]+dx, w[1]+dy) in M.ROOMS[M.OPEN[1]] for dx, dy in DIRS))
        d = next(d for (dx, dy), d in DIRS.items() if (w[0]+dx, w[1]+dy) in M.ROOMS[M.OPEN[1]])
        back = {"east": "west", "west": "east", "north": "south", "south": "north"}[d]
        self.char1.location = self.room(w); a = self.char1.location.xyz
        t = time.perf_counter(); self.char1.execute_cmd(d); dt = time.perf_counter() - t; b = self.char1.location.xyz
        self.char1.execute_cmd(back); print("walk", a, d, "->", b, back, "->", self.char1.location.xyz, f"step {dt*1000:.0f} ms")
        print("look:", self.char1.location.get_display_desc(self.char1)[:160])
        t = time.perf_counter(); launcher().spawn(); print(f"second spawn: {time.perf_counter() - t:.1f} s; rooms {GridRoom.objects.count()} exits {GridExit.objects.count()}")
```

`E3_test_trial_one.py`:

```python
import tempfile, time
from unittest import mock
from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid, get_xyzgrid
from evennia.utils.test_resources import EvenniaTest
from tests import trial_cells as M
from typeclasses.gridrooms import GridRoom, GridExit

def launcher():
    for grid in XYZGrid.objects.all():
        grid.ndb.grid = None; grid.ndb.loaded = False
    return get_xyzgrid()

class T(EvenniaTest):
    def setUp(self):
        super().setUp()
        cache = tempfile.TemporaryDirectory(); self.addCleanup(cache.cleanup)
        p = mock.patch.object(xymap, "_CACHE_DIR", cache.name); p.start(); self.addCleanup(p.stop)
    def tearDown(self):
        for grid in XYZGrid.objects.all(): grid.delete()
        super().tearDown()
    def cross(self):
        return sum(1 for e in GridExit.objects.all() if e.destination and e.location.xyz[2] != e.destination.xyz[2])
    def step(self, label, xyz):
        t = time.perf_counter()
        try:
            launcher().spawn(xyz=xyz); err = ""
        except Exception as e:
            err = f" RAISED {type(e).__name__}: {str(e)[:120]}"
        print(f"{label}: {time.perf_counter() - t:.1f} s; rooms {GridRoom.objects.count()} exits {GridExit.objects.count()} crossing exits {self.cross()}{err}")
    def test_trial(self):
        g = launcher(); g.add_maps(*g.maps_from_module("tests.trial_cells")); g.reload()
        print()
        self.step("spawn only trial_4115", ("*", "*", "trial_4115"))
        self.step("spawn only trial_4116", ("*", "*", "trial_4116"))
        self.step("spawn only trial_4115 again", ("*", "*", "trial_4115"))
        self.step("spawn only trial_4116 again", ("*", "*", "trial_4116"))
```

---

## Appendix F — The springs (Rev 1)

Run as `python3 -I F_springs.py`; it reads the Full export from the path written in it and leaves the settlement's square out. The free scatter takes a hash modulo a count, which lesson 814 warns against for a choice among variants; it is the rejected rule. The home square's figures in §4 came from a few lines run at the prompt and not kept: each cell's point as a world room, and the widest square round it whose rooms are all the cell's.

`F_springs.py`:

```python
import json,hashlib,collections
from scipy.spatial import cKDTree
f=json.load(open('/home/claude/atlas_in/full.json')); cells=f['pack']['cells']; T=cKDTree([c['p'] for c in cells]); H=2160
OPEN=(4114,4115,4116,4117,4257)
rooms={}
for x in range(2200,2295):
    for y in range(955,1012):
        o=int(T.query(((x+.5)*.5,(H-1-y+.5)*.5))[1])
        if o in OPEN: rooms[(x,y)]=o
rooms.pop((2249,989))
def h(*parts):
    b=b"".join(b"%d:"%len(str(p).encode())+str(p).encode() for p in parts)
    return int.from_bytes(hashlib.blake2b(b,digest_size=8).digest(),"big")
def scatter(proto,n): return {r for r in rooms if h(r[0],r[1],proto)%n==0}
def blocks(proto,side):
    best={}
    for r in rooms:
        k=((r[0]+h(proto,'x')%side)//side,(r[1]+h(proto,'y')%side)//side)
        s=h(r[0],r[1],proto)
        if k not in best or s>best[k][0]: best[k]=(s,r)
    return {r for _,r in best.values()}
def far(S):
    d={s:0 for s in S}; q=collections.deque(S)
    while q:
        x,y=q.popleft()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in rooms and n not in d: d[n]=d[(x,y)]+1; q.append(n)
    v=sorted(d.values()); return len(S),v[len(v)//2],v[int(.9*len(v))],v[-1],len(rooms)-len(d)
print('rooms',len(rooms))
for name,S in (('scatter 1 in 36',scatter('spring',36)),('one a block of 6x6',blocks('spring',6)),('scatter 1 in 64',scatter('spring',64)),('one a block of 8x8',blocks('spring',8))):
    n,med,p90,mx,un=far(S); per=collections.Counter(rooms[s] for s in S)
    print(f'{name:20} springs {n:3}  steps to the nearest: median {med}, p90 {p90}, most {mx}; a cell holds {min(per[c] for c in OPEN)}-{max(per.values())}')
```

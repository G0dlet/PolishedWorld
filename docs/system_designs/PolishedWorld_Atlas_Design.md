# PolishedWorld — World Atlas Design Notes (the map the world is cut from: Azgaar's generator as the source, a frozen extraction, one cell to a region, biomes, rivers and climate as data, realms as lore, the frontier as a window)

> **Rev 11 · 2026-12-26** — a dated note at QP14, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): the coast's rooms are rooms of their own now. No QP is changed.
> **Rev 10 · 2026-12-25** — a dated note, docs only, with `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 1 (new), Biome Fragments Design Rev 7, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230: **QP14:** a coast room states the biome key `shore` and keeps `coast` (Coast Design SH1), and the sea's water at the shore says it is salt (SH6). No QP is changed.
> **Rev 9 · 2026-12-20** — dated notes, docs only, in the commit that closes the large surfaces (`docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 14, LS-T12), with README Rev 205. §16's steps 2–4 are built, merged as `623268e`, PR #51, tagged `alpha-20261220` and deployed on the alpha's box. QQ2b: the generated cells are walked by Adam at home and on the box, not yet by players; the leaning and its trigger stand. No QP is changed.
> **Rev 8 · 2026-12-18** — dated notes, docs only, with `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 1 (new), `docs/PolishedWorld_World_Grid_Design.md` Rev 15, `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 4, Evennia Reference Rev 56, roadmap Rev 125, BACKLOG Rev 184, `docs/system_designs/HANDOFF.md` Rev 50 and README Rev 190. The large surfaces are decomposed, and each of its choices was tried on Knagoz's Full export first. **QP2:** the extraction also holds the water cells' ids and points, since the nearest cell point cannot tell a coast without them. **QP14:** rivers and lake shores are not built with the first cells. **QP22:** a refused step is a room's stated reason and a command, not an exit. **QP24:** the home cell is 4115, and the hand-drawn rooms stand in one square of it. **QQ2 and QQ4:** the room counts given were areas times four; rasterised, the peninsula is 2,377 rooms. **QQ6:** the files' names. §16's steps 2–4 name their tasks. No QP is changed.
> **Rev 7 · 2026-12-18** — a dated note, docs only, with `docs/PolishedWorld_Biome_Fragments_Decomposition.md` Rev 1 (new), `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 2, `docs/PolishedWorld_World_Grid_Design.md` Rev 14, Evennia Reference Rev 55, roadmap Rev 123, BACKLOG Rev 182, `docs/system_designs/HANDOFF.md` Rev 48 and README Rev 181. QQ6: the `.map` in the repository does not hold the packed cells' points, so the extraction is made from the Full export. No proposal is changed.
> **Rev 6 · 2026-12-18** — dated notes, docs only, with `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 1, `docs/PolishedWorld_World_Grid_Design.md` Rev 13, Evennia Reference Rev 54, roadmap Rev 122, BACKLOG Rev 181, `docs/system_designs/HANDOFF.md` Rev 47 and README Rev 180. BACKLOG *Biome fragment library*'s design session is held, so **the biome keys are fixed**: ten keys for the generator's twelve land biomes (Biome Fragments Design BF2). QP12 carries the table's home, §16 step 2 and the *Prerequisites* line say the keys no longer hold the importer back, QP7 says what is stored and what is not, QP8 has a trigger, and **QQ13 is not decided**: the raw height is stored in each room and the question waits for the first high cell (BF4). No QP is changed.
> **Rev 5 · 2026-12-18** — dated notes, docs only, with `docs/PolishedWorld_World_Grid_Design.md` Rev 12, Evennia Reference Rev 53, roadmap Rev 121, BACKLOG Rev 180, `docs/system_designs/HANDOFF.md` Rev 46 and README Rev 179. World Grid Design OQ-XG1 is answered: the large surfaces are grid maps generated from this atlas, one to an open cell (XG10). **QQ2b has a leaning and a trigger** — rooms of 500 m, looked at again once the alpha's first players have walked a generated cell and decided before the bog opens — with a survey of other MUDs' room sizes. **QQ12 is answered.** QP5 and QP7 gain notes, and QQ2's Rev 4 note is read again: a cell fits a map by its count of rooms, not its side. No QP is changed.
> **Rev 4 · 2026-12-18** — dated notes, docs only, with `docs/PolishedWorld_World_Grid_Design.md` Rev 11, roadmap Rev 120, BACKLOG Rev 179, `docs/system_designs/HANDOFF.md` Rev 45 and README Rev 177, in the commit after the one that freezes the source (`world/atlas/knagoz.map`). Adam chose the world in the generator's web app — **Knagoz**: v1.162.0, seed `39274634`, template Old World, 10K points, 1920 × 1080 — and its Full export was read by `tools/atlas_probe.py` in Claude's sandbox. Three questions were then decided, one STOPP each, each as recommended. **QQ2 is split:** the scale is 1 km a pixel (QQ2a), and the room size, so the rooms to a cell, goes to World Grid Design OQ-XG1 (QQ2b). **QQ4 is answered:** the open land at the start is a peninsula of five cells, and the bog that joins it to the mainland is the frontier's edge and its first milestone. **QQ6:** the `.map` is in the repository. §2.2 gains what changing a unit does and what the latitude follows, QP3 a line on the map's id, §16 steps 0 and 1 their state, and QQ9 a line. No QP is changed.
> **Rev 3 · 2026-12-18** — dated notes, docs only, with `docs/PolishedWorld_World_Grid_Design.md` Rev 10, BACKLOG Rev 178, `docs/system_designs/HANDOFF.md` Rev 44 and README Rev 176. The spike's generic half was run in Claude's cloud sandbox on maps generated there — Adam's choice (2026-12-17), since QQ2 is his world's and not a generated one's. The generator was read again at v1.162.0 (commit `65c74ff`, 2026-12-12), built, served and driven by headless Chrome from seed `20261218`; its Full exports were read by `tools/atlas_probe.py` (merged as `223eece`, PR #49). §2.2 gains what the version moved and changed, QP2 its measured size, §16 step 1 what is left, QQ2 what the choice turns on, and QQ5 its answer; QQ6 a line. No QP is changed, and QQ2 is not decided.
> **Rev 2 · 2026-12-16** — two dated notes, docs only, with `docs/PolishedWorld_World_Grid_Design.md` Rev 1 (Stage 6's design session), roadmap Rev 114 and BACKLOG Rev 172. The session this note handed its scale to was held, and did not decide it: there was no export to read. §16's step 1 and QQ2 say where the spike now stands and what the session measured that the scale is read against. No QP or QQ is changed.
> **Rev 1 · 2026-11-10** — first version, docs only, with roadmap Rev 69, BACKLOG Rev 96, README Rev 47 and the series handoff `docs/system_designs/HANDOFF.md` Rev 10. Written from a design chat, the nineteenth note in the one-system series and, like Comfort and Homunculi, written off the queue at Adam's request: he asked what Claude thought of using Azgaar's Fantasy Map Generator (`azgaar.github.io/Fantasy-Map-Generator`) to make PolishedWorld's world — a later step he wanted to talk through now. The chat's answer was yes, as an atlas and a canon, not as a room generator; Adam then asked for a BACKLOG entry and this note. The generator was read at version 1.157.0 (commit `4b34afc`, 2026-11-09) from a shallow clone of `github.com/Azgaar/Fantasy-Map-Generator`; PolishedWorld was read at `main` `f157bc0`. Adam answered the proposal with a bare "kör", so its questions are QQ1–QQ4 with the chat's leanings; QQ5–QQ14 were found while writing. Nothing is decided; no proposal changes live behaviour, so there is no departures section and the system's content starts at §6.
> **Canonical:** `docs/system_designs/PolishedWorld_Atlas_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one feature, before its decomposition).
**Home:** `docs/BACKLOG.md`, World & Rooms, *World atlas — Azgaar's Fantasy Map Generator as the source* — a new entry (Rev 96), because nothing owned the world's macro geography: roadmap Stage 6 owns the rooms (grid and wilderness), BACKLOG *Biome fragment library* owns a room's words, and the queue's *biomes & regional resources\** owns what is found where. The roadmap's Stage 6 gains a dated *Atlas* line and the decision log's *[DEFERRED] Procedural world generation* a note that a fixed atlas does not lift the deferral (Rev 69). *Biome fragment library* gains a note that its keys are the vocabulary the atlas maps onto (QP12), and *⛔ Regional weather* a note that the atlas is a region concept it can hang on (QP17); both keep their Status.
**When to read:** at roadmap Stage 6's design session (scale, QQ2; the frontier, QP22–QP23; the grid/wilderness split, QQ12); when BACKLOG *Biome fragment library* is designed (the biome keys, QP12, QQ13); when the queue's *biomes & regional resources\** is designed (the helper, QP13–QP15); when BACKLOG *⛔ Regional weather (per-area rather than global)* is unblocked (QP16–QP17); when *maps & navigation* is designed (Lore (Regional), QP-L1; cartographers, QP-L4; the website map, QQ7); when the newcomer's economy note places the starter settlement (QP24).

---

## 1. The idea in one paragraph

Before anyone builds a wilderness room, the world already has a shape: a coast that bends north into a cold sea, a river that drains a ring of hills, a dry heath in the rain shadow of a ridge, the overgrown line of a road that once ran from a city no one lives in any more. That shape is drawn once, in Azgaar's Fantasy Map Generator, chosen by hand from as many seeds as it takes, and then frozen: a small file in the repo says, for every patch of land, what grows there, how high it lies, whether water runs through it, how warm its year is and how wet. The game never draws a map; it only looks things up. A player at the edge of the frontier sees the hills the atlas says are there, drinks from the river the atlas says runs there, and cannot yet cross the bog the atlas says lies beyond — until enough people live here that staff open the next stretch of land, which was always there.

---

## 2. Prior art

### 2.1 Daggerfall — the lesson

Sources: the UESP wiki's pages on `WOODS.WLD` (`en.uesp.net`, *Daggerfall Mod:WOODS.WLD format*), the Daggerfall Workshop blog posts on climate processing and the streaming world (`dfworkshop.net`, 2009 and 2014), and a Daggerfall Unity forum thread on custom worlds (`forums.dfworkshop.net`) (read 2026-11-10). No MUD offered a lesson for this system; the slot goes to the best lineage, and Daggerfall is the game the roadmap's Stage 6 names as its scale. Paraphrased:

- Daggerfall keeps its whole world in a handful of coarse maps of the same 1000 × 500 size: one for elevation, one for climate, one for politics.
- Inside each map pixel the terrain is generated, not stored: the pixel's height is combined with smooth noise to give the small detail a walker sees.
- The climate value of a pixel decides which ground textures and which plant set appear there — a lookup from a coarse key to a set of assets.
- The Daggerfall Unity developer's own conclusion: the world is far too large to author by hand at walking scale, and it holds together because a few coherent coarse maps drive everything procedural.

**Worth taking:** author coarse, generate fine (QG1); the coarse key decides a whole set of things — here the biome decides the room's words and what grows (QP12–QP13).

**Not for PolishedWorld:** politics as live control of the land (QP19); generated content that rolls fresh each visit (QP7 makes it a function of place).

### 2.2 Azgaar's Fantasy Map Generator — the tool

Sources: the generator's source at 1.157.0 (`src/services/io/export-json.ts`, `src/model/physical/biomes-generator.ts`, `src/model/units.ts`, `LICENSE`) and its wiki pages *Knowledge Base* and *Data import* (read 2026-11-10). Paraphrased:

- A browser application, MIT-licensed (copyright Max Haniyeu, *Azgaar*). The map is a Voronoi mesh of cells over a heightmap, with climate, biomes, rivers, cultures, states, settlements (*burgs*), routes and markers generated in that order.
- It exports JSON in four kinds — Full, Minimal, PackCells and GridCells (`export-json.ts:13–17`). A packed cell carries, among others, `biome`, `h` (height), `r` (river), `fl` (water flux), `haven` and `harbor`, `area`, `burg`, `routes`, `culture` and `state` (`:129–156`); temperature `temp` and precipitation `prec` sit on the finer grid cell (`:222–223`), reached from a packed cell by its `g`. The export's settings carry the distance unit and scale (`:113–114`); temperature defaults to °C (`units.ts:16`).
- Thirteen default biomes, from Marine through Hot desert, Grassland, Temperate deciduous forest and Taiga to Glacier and Wetland (`biomes-generator.ts:25–138`), each editable in the generator.
- The current version also generates and exports an economy of its own — `goods`, `markets` and `deals` (`export-json.ts:68–71`).
- Its wiki warns that a map saved by an old version needs that old version to open it, and that the JSON and GeoJSON exports are for other tools and cannot be loaded back into the generator.
- *(Rev 3, 2026-12-18: read again at v1.162.0, commit `65c74ff`, the release the spike pinned; the anchors above, and QP3's, are 1.157.0's. The export kinds are `export-json.ts:11–18`, the Full export `:40–54`, the info `:99–110` and the settings `:112–128`, with the distance unit and scale at `:114–115`. A packed cell's fields are gathered as columns at `:130–158` and exported as one object to a cell (`:161–189`), and the economy has reached the cell: `good`, `market`, `development` and `prosperity` sit beside `biome`. Grid `temp` and `prec` are `:224–225`; `goods`, `markets` and `deals` beside the pack `:204–208`; the thirteen biomes `biomes-generator.ts:25–146`. Temperature no longer defaults to °C: the units follow the browser's language — `en-US` and `en-GB` give miles and feet, `en-US` also °F, every other language km, m and °C (`src/model/options/options-model.ts:52–53`, `:83–86`) — while the distance scale is rolled from the seed, 1 to 5 units a pixel (`:337–339`). One seed therefore exports "2 mi" a pixel in one browser and "2 km" in another over the same geography, and a reader takes unit and scale together. A grid cell's temperature is stored in °C whatever is shown, precipitation is the value × 100 mm, and height runs 0–100 with the sea at 20 (`units.ts:16–19`, `:63–65`; `src/utils/height-utils.ts:2`). The generator is now a Vite/TypeScript project; it asks for Node 24 or later, and built and ran on Node 22.)*
- *(Rev 4, 2026-12-18: two more readings at `65c74ff`. **A unit is a name, not a conversion:** changing *Distance unit* in the Units Editor sets the name and redraws, and leaves the scale's number as it was (`src/controllers/units-editor.ts:231–246`), so "2 mi" becomes "2 km" — a smaller world — unless the scale is set as well. **The latitude does not follow the scale:** the map's box of latitude and longitude comes from *Map size*, a share of the globe, and the map's position (`src/model/physical/coordinates.ts:68–82`), never from the distance scale, so the temperatures a cell exports stay as they are whatever kilometres a pixel is chosen. Adam's first export, from a browser with a Swedish interface, came in miles, feet and °F, so the browser reported `en-US` as its language (`options-model.ts:52–53`).)*

**Worth taking:** the geography, the rivers, the biomes and the climate; routes as candidate roads; name bases for places (QP9, QP11).

**Not for PolishedWorld:** its goods, markets and deals, its armies and its populations (QP10, pillar 1).

### 2.3 The Foundry VTT importer — the atlas as lore

Sources: the *Unofficial Azgaar's Fantasy Map Generator Import* module (`foundryvtt.com/packages/azgaar-foundry`, `ethck.itch.io/azgaar`) (read 2026-11-10). Paraphrased: a tabletop tool takes a generated world into Foundry not as terrain but as journals — one entry per state, culture, settlement and so on, linked to each other — so a game master reads the world rather than walks it.

**Worth taking:** the realms and settlements as linked lore rather than as places that run (QP19–QP20).

**Not for PolishedWorld:** importing everything; most of it is struck (QP10).

### 2.4 mapwright — the generator in Python

Sources: the `mapwright` package on PyPI (read 2026-11-10). Paraphrased: a pure-Python, numpy-only, seed-deterministic world generator, written clean-room from the generator's published techniques and MIT-licensed, producing cells, biomes, rivers and names as plain data — but with terrain capped at 1,500 cells.

**Worth taking:** nothing now. It is the shape a future in-repo generator could take, if the deferral in the roadmap's decision log is ever lifted (§19).

---

## 3. Design goals

- **QG1 — Author coarse, generate fine.** The atlas says what a whole region is; a room's detail is a function of where it is, never authored per room in the wilderness (§2.1).
- **QG2 — The atlas is geography, never economy.** No generated price, good, market, population or army enters the game. Pillar 1: everything is player-made, and the land only says what can be found.
- **QG3 — Frozen and versioned.** The game reads only its own extraction, committed to the repo with its provenance. A new generator version, a new seed or a click in the browser changes nothing until a reviewed re-import.
- **QG4 — Our vocabulary wins.** Biome keys, the calendar and the words a room uses are PolishedWorld's; the generator's values are inputs mapped onto them.
- **QG5 — Nothing ticks and nothing lives on a room.** Per-place data is a read-only lookup by coordinate (Evennia Reference §14.5); one read when a room is shown for a coordinate, none per tick.
- **QG6 — The frontier is small and the atlas is its horizon.** Most of the atlas is not playable at first; it is what lies beyond, and the world grows into it.

---

## 4. Legend alignment

**Rules as written:**

- **Lore (Regional)** — p. 52: a Common Skill measuring a character's knowledge of the geography, flora and fauna of the area they grew up in or spent most time in; using it in unfamiliar surroundings is at a disadvantage — an arctic mountaineer suffers a penalty in an equatorial desert — and a fumble can mean mistaking a poisonous fungus for food or placing a capital a thousand miles from where it is.
- **Strategic Time Travel Table** — p. 68: a travelling day of about ten hours covers some 30 km walking, 60 on horseback at a casual pace, 15 by wagon, and 60 (favourable) or 32 (unfavourable) by coast or river.
- **Arms of Legend** (`docs/reference/arms_of_legend.md`): settlements by type, culture, population and price factor, from the hamlet of 10–30 people to the capital of 20,000 and more (`:842–850`); the cartographer, who writes, reads and translates maps for those about to travel into unknown land (`:2988`); the navigator, who picks directions by sun, moon and stars (`:3074`).
- Legend's core has no rule for world generation, climate zones or biomes.

**Translation proposals:**

- **QP-L1 — Lore (Regional) reads the atlas.** A character's home region is a set of atlas cells or a family of biomes; outside it the skill tests at a disadvantage, as p. 52 says. Which form, and the size of the penalty, are *maps & navigation*'s; the atlas gives the regions it needs.
- **QP-L2 — Legend's travel table is the scale's yardstick.** Thirty kilometres in a walking day (p. 68) against a game day of six real hours (`server/conf/settings.py:50–64`) is the check on any room size chosen in QQ2: a day's walk should feel like a day's walk.
- **QP-L3 — The settlement table names the ruins.** A burg's generated population maps to Arms of Legend's settlement type for lore text only — *the ruin of a small town* — and the table's price factors are not used (pillar 1).
- **QP-L4 — Maps are a trade.** The cartographer and the navigator (`:2988`, `:3074`) are players' work, *maps & navigation*'s; the atlas is the truth their maps are drawn from, never a map handed to players (QQ7).

---

## 5. The loop

Proposed phases; the first three are staff work, the rest are what players meet.

1. **Choose a world.** Adam generates and edits in the browser until a map feels right, and picks where the frontier lies (QQ4).
2. **Freeze it.** The editable source file and a slim extraction go into the repo, with the generator's version and seed (QP1–QP3).
3. **Place what is authored.** The starter settlement and every grid area get a home on the atlas (QP24).
4. **Walk it.** In the wilderness, every coordinate reads its cell: the words of the room, the water, what can be foraged, how cold the year runs (QP12–QP17).
5. **Grow into it.** When the population milestone of roadmap Stage 6 is met, staff open the next cells; the land beyond was always there (QP22–QP23).

---

## 6. The atlas as an artifact

**QP1 — Two files, one source.** The generator's own saved map (`.map`) is the editable source, kept in the repo because only it can be reopened in the generator; a slim JSON extraction made from a Full export is the only thing the game reads. Both live together (QQ6).

**QP2 — The extraction is slim.** For each land cell, only what a reader needs: an id, its point and neighbours, its area, the mapped biome key (QP12), a height band, river id and flux, coast and haven, temperature and precipitation from its grid cell, and the routes that cross it. Beside the cells: named rivers and lakes, routes, and burgs and markers as named lore sites. Everything else is dropped at import (QP10). *(Rev 3, 2026-12-18: measured on two generated maps of 1920 × 1080 px from seed `20261218`, with QP2's fields as written and the generator's raw height, since the bands are not fixed. At the generator's default 10,000 points, 3,251 land cells make an extraction of 372 kB (121 kB gzipped) from a 7.4 MB export; at 50,000 points, 15,792 land cells make 1.55 MB (488 kB) from 31.6 MB — about a hundred bytes a land cell, 5 % of the export. Python parses the export in 0.25 s and 1.1 s, and the extraction in 6 ms and 30 ms.)* *(Rev 8, 2026-12-18: **the extraction also holds every water cell's id and point** (Large Surfaces LSD1). A room's cell is the nearest cell point (QQ5), and with the land cells' points alone a coast cell swells into the sea: the peninsula's five cells were 5,986 rooms of 500 m against 2,377 with every point. Written with sorted keys and compact separators, Knagoz's extraction is 654,328 bytes with the land cells alone and 701,284 with the 2,107 water cells' ids and points. The 1,325 water cells that touch land gave the same answer on 998,400 points; all are kept.)*

**QP3 — Provenance travels with it.** The extraction records the generator's version, the seed, the map's id and export time (`export-json.ts:98–109`) and a hash of the source file. A test pins the extraction's schema and that no struck field (QP10) is present, so a careless re-export fails loudly. *(Rev 4, 2026-12-18: the map's id is not provenance. Saved again after a change of units, Knagoz kept its seed and its `pack` and `grid` to the byte but took a new `mapId` (`1797588087721`, then `1797588497197`). The extraction keys its source on the seed and the `.map`'s sha256, and records the id only as written.)*

**QP4 — Coordinates are canonical, cell ids are derived.** A cell id is trusted only within one extraction. Anything the game keys on a place — an opened frontier, a named ruin, a player's claim — stores a wilderness coordinate, and the current extraction answers which cell holds it. A re-import is then a review, not a migration of stored ids.

---

## 7. Scale — cell, region and room

**QP5 — One cell is a region, never a room.** A generator cell spans kilometres; a room a few dozen metres. A cell is a block of wilderness coordinates, and every coordinate in it reads the cell. Which cell holds a coordinate is the nearest cell point, which is containment in a Voronoi mesh (QQ5). *(Rev 5, 2026-12-18: the coordinates are a grid map's — one map to an open cell, in one world frame (World Grid Design XG10). The rule stands: every coordinate in a cell reads the cell.)*

**QP6 — Two numbers fix the size.** The atlas's distance scale and a chosen room size give the number of rooms in a cell. As an example only, not a proposal: a cell of 25 km² is about 5 km across, so at 100 m a room it is about 50 × 50 = 2,500 coordinates. The choice is Stage 6's (QQ2), checked against Legend's walking day (QP-L2).

**QP7 — Fine detail is a function of place.** Variation inside a cell — a clearing in the forest, a stony patch on the heath — is derived from the coordinate and the atlas seed, the same answer every time, never rolled per visit and never stored (§2.1's noise). The leaning for the first slice is a cell that reads the same throughout. *(Rev 5, 2026-12-18: on the grid the detail is worked out when a cell's map is generated and written into its rooms' prototypes — the same answer from the same place and seed, never rolled, but stored in the room once spawned (World Grid Design XG10).)* *(Rev 6, 2026-12-18: what is stored is the place's facts — a biome key, the cell, the raw height, coast and river (Biome Fragments Design BF9). The words are not: the fragment library chooses a variant from the room's place each time it is looked at, the same answer every time and never rolled (BF1, BF7).)*

**QP8 — Borders blend in words.** A coordinate near a neighbouring cell of another biome may borrow a line from it — *the trees thin toward open heath* — so walking across a border is a change you see coming, not a wall. *(Rev 6, 2026-12-18: not built with the first cells. The peninsula's only border with another biome is the bog's, so the borrowed line is written with `wetland`'s words, before the bog opens (Biome Fragments Design OQ-BF6).)*

---

## 8. What is kept and what is struck

**QP9 — Kept:** the coastline, lakes and islands; heights, read as bands (lowland, upland, mountain); biomes; temperature and precipitation; rivers with their flux; routes, as candidate roads and old tracks; markers, as candidate landmarks and ruins; the name bases, for naming places.

**QP10 — Struck at import:** goods, markets and deals; military and regiments; populations, development and prosperity; provinces and diplomacy as anything that acts. Pillar 1 forbids the first; a frontier empty of NPC realms (QP19) needs none of the rest.

**QP11 — Place names may come from the atlas.** Rivers, hills and ruins can keep the generator's names or be renamed by hand; character names are never drawn from it (Names Design is about people, and players name their own).

---

## 9. Biomes, rivers and the "what is here" helper

**QP12 — One mapping table, our keys.** The generator's thirteen biomes map onto the biome keys BACKLOG *Biome fragment library* owns (`forest`, `meadow`, `mountain`, `swamp`, …), many to one where needed — Temperate deciduous forest and Temperate rainforest may both read as forest. The table lives with the importer, and a test checks that every generator biome present in the extraction has a key. Whether height overrides biome (a mountain from height, not climate) is QQ13. *(Rev 6, 2026-12-18: the keys are fixed — `forest`, `jungle`, `taiga`, `grassland`, `savanna`, `wetland`, `tundra`, `ice`, `desert` and `barrens`, with the table in Biome Fragments Design BF2. Temperate deciduous forest and Temperate rainforest both read as `forest`, as leaned here; the two tropical forests read as `jungle`. Knagoz holds all twelve land biomes, so the table has a row for each. `meadow`, `mountain` and `swamp`, named above as examples, are not among the ten: `swamp` is `wetland`, `meadow` waits for a hand-drawn map that needs it, and `mountain` is QQ13's.)*

**QP13 — The helper starts from the atlas.** Water VP8, Foraging RP13, Fishing FQ5 and Forest §14 each name one helper that answers *what is here* — fixtures in authored rooms, terrain in the wilderness. In the wilderness that terrain is the atlas's cell: biome, height band, river, coast. The helper itself is the queue's *biomes & regional resources\**; this note gives it its ground.

**QP14 — Rivers, lakes and coast are water.** A coordinate on a river's course reads river water, graded by flux into brook, stream and river for fishing; a lake feature reads still fresh water; a coast or haven cell reads the sea, which is brine (Water). Water VP8's *what water is here, and what kind* gets its answer from these three. *(Rev 8, 2026-12-18: of the three, the first generated cells have the coast alone. A room states `coast` when a step in one of the four directions lies in a cell of the ocean (Large Surfaces LSD5). Rivers and lake shores are not built: no river cell lies within 40 km of the peninsula, and the generator refuses a cell with a river or beside a lake until they are (LSD8; BACKLOG *Rivers and lake shores on a generated map*). Fresh water on the peninsula is springs, laid as objects (LSD14).)* *(Rev 10, 2026-12-25: the coast's rooms are to be rooms of their own — the biome key `shore`, with `coast` kept as the fact fishing reads (Coast Design SH1). Their water is the sea's, brine: until Water's slice 3, `drink` and `refill` there refuse and say so, and nothing is filled (SH6).)* *(Rev 11, 2026-12-26: built, FI-T1 to FI-T3, and fished: 52 grounds along the 152 rooms (FI-T13).)*

**QP15 — What grows where is ours.** The resources of a biome come from PolishedWorld's tables keyed by biome key, never from the generator's goods (QG2). Regions differ because biomes differ, and that difference — clay by the river, flint on the chalk, furs in the taiga — is what travel and markets trade on.

---

## 10. Climate

**QP16 — Temperature is an offset, not a thermometer.** The generator gives each cell a yearly mean. The home cell of the starter settlement is the baseline; another cell's difference from it shifts how the season reads there — a cold upland might read autumn as winter for `thermal_regime()` (`world/thermal.py:46–80`), which today reads season and weather from room states. Temperature KP3's reserve drains only where the climate is hostile; the atlas says where that is. Bands or a continuous shift is QQ14.

**QP17 — Precipitation weights the weather.** Weather today is one global state, rolled from the season's allowed set (`world/weather.py:23`, `:28`, `:44`; read by `:89`). When BACKLOG *⛔ Regional weather (per-area rather than global)* is unblocked — it is BLOCKED because rooms have no region and no biome key to hang it on — a region's precipitation weights the roll and its temperature decides rain against snow. The atlas gives that entry its regions and its inputs; the split itself is that entry's.

**QP18 — The calendar stays ours.** Thirteen months and four seasons (`world/gametime_utils.py:56–61`) hold everywhere; the generator has no seasons and the atlas adds none. A map that crosses the equator does not flip the seasons (QQ9).

---

## 11. Realms, burgs and the lore

**QP19 — A world that has drawn back.** The generator's states and burgs become the old world: realms that withdrew, fell or forgot this coast. Inside the frontier a burg is a ruin with a name and a route is an overgrown road — places to find, not places that trade. This is the roadmap's story-justified frontier (Stage 6's goal) and it keeps pillar 1 whole: no NPC realm sells anything.

**QP20 — Beyond the frontier, words only.** Distant realms may live on in tales, a traveller's line or the gazette (BACKLOG *In-world gazette — a paper per game-month, read in game and posted outside*), but never as trading partners, quest givers or armies. Whether they still stand or are gone is QQ3.

**QP21 — Ruins carry their old size.** A ruin's text reads the burg's former size through Arms of Legend's settlement types (QP-L3) — *the grassed-over walls of what was a large town*. Nothing else of the burg is kept.

---

## 12. The frontier as a window

**QP22 — The playable land is a set of open cells.** The rest of the atlas is horizon. A coordinate at the frontier's edge refuses the step with a reason found in the land — a bog without a path, a ridge too steep, an old road lost under scrub — never an invisible wall. Which cells are open is staff data, keyed by coordinate (QP4). *(Rev 8, 2026-12-18: how the step is refused is decided (Large Surfaces LSD7). No exit is drawn toward the sea or a closed cell; the room states, for each such direction, the kind of thing in the way — `sea`, or the neighbouring cell's biome key — and a command for each direction answers with that kind's words when no exit of the name is there. On the peninsula 152 rooms have a step into the sea and 31, all in cell 4114, a step into the bog. The open cells are the generator's list, in the repository.)*

**QP23 — Opening land is a staff act at a milestone.** Roadmap Stage 6 ties the world's growth to population; when a milestone is met, staff open neighbouring cells. Nothing opens by itself in the first slice. An opening is announced in the world, and is the gazette's natural headline.

**QP24 — Authored places sit on the atlas.** The starter settlement and every grid area are placed at a chosen cell, so their weather, climate offset and what grows around them agree with the land outside. The six seeded rooms (`world/seed_data.py`, from `:81`) get a home cell; the Old Temple's cell is the climate baseline (QP16). The interim rule that nodes are placed only in bounded authored areas (roadmap decision log, Rev 27) is unchanged by the atlas. *(Rev 8, 2026-12-18: **the home cell is 4115** — the cell at (1124.7, 585.0), in the middle of the peninsula, bordering the other four, with the harbour (Large Surfaces LSD12). One 500 m square of it, at the cell's point, has no generated room: it is the settlement, the nine rooms and `alpha_north`, joined northward first. The nine rooms stay ordinary rooms (World Grid Design XG3).)*

---

## 13. Economy

**Sources:** none. **Sinks:** none. The atlas creates nothing and removes nothing; it decides *where* things can be found.

**Materials this design gives a source or a sink:** none directly. It is the map every gathering design reads: where clay banks, flint, fish, timber and furs lie (QP15), so that regions differ and goods move between them — the reason travel, carts and markets exist.

**Services:** none of its own. It is the ground for the cartographer's and the navigator's trades (QP-L4) and for guides who know a region (QP-L1).

**Coin:** none. **Logging:** an opened frontier is a staff event; whether it gets an activity-log line is QQ11.

---

## 14. Multiplayer and server load

**QP25 — Loaded once, read-only, looked up cheaply.** The extraction is read into memory once at server start and never written at runtime. The importer also writes a coarse bucket index over the map, so finding the cell for a coordinate is one bucket and a few distance checks, not a search of every cell.

- **When it is read.** Once when the wilderness shows a room for a coordinate it was not already showing — the moment Evennia Reference §14.6 already identifies as a step's cost — and never per tick.
- **No per-room state.** Nothing from the atlas is written as a Tag or an Attribute on a recycled wilderness room (Evennia Reference §14.5); no object is created per cell (§14.6).
- **No races.** Read-only data has no concurrent writers. The open-cell set (QP22) is the only mutable atlas data; it changes by staff command, rarely, and a step reads it as it stands.
- **Swaps need a reload.** A new extraction is taken in by a server reload after review (QG3), never hot-swapped while players walk.
- **Size.** A slim extraction of a few thousand land cells should be small; the spike measures it (§16 step 1).

---

## 15. Immersion extras

- **The horizon.** From a hilltop, a line names what lies beyond in the direction of the next high cell — *far to the north the land rises into blue hills* — read from neighbouring height bands.
- **Named water.** A river keeps its name along its course, so *the Ashwater* is the same river at the ford and at the mouth.
- **The old road.** A route through open land reads as a track half lost in grass, easier to follow than open country; whether it is faster is *travel/roads/boats*'.
- **Feeling the climate change.** Walking north for a game day, the season's words turn colder before the calendar does (QP16).
- **The ruin at dusk.** A named ruin is a place to rest, shelter and wonder about — never a dungeon with loot spawned in it.

---

## 16. Layers — a suggested order

0. **Now — no code.** Adam chooses a world in the browser and keeps its `.map` file, with notes on where the frontier lies (QQ4). *(Rev 4, 2026-12-18: done. Adam chose Knagoz — seed `39274634`, v1.162.0, template Old World — on 2026-12-18; its frontier is a peninsula behind a bog (QQ4), and its `.map` is in the repository (QQ6).)*
1. **Spike, at Stage 6's design session.** Read a Full export in Python: confirm the fields and units named in §2.2, the area and distance scale, the containment rule (QQ5) and the extraction's size. Decide QQ2. *(Rev 2, 2026-12-16: the session was held without an export, so the spike was not run. It is Stage 6's third sub-step, after the grid's foundation (World Grid Design XG2, OQ-XG2), and needs a Full export from the generator.)* *(Rev 3, 2026-12-18: its generic half is run — the fields and units, the scale's settings, the containment rule (QQ5) and the extraction's size — on maps generated in Claude's sandbox, by `tools/atlas_probe.py` (merged as `223eece`, PR #49). What is left is QQ2, on Adam's own Full export, read by the same file: `python3 -I tools/atlas_probe.py <Full.json> --room-m <metres>`.)* *(Rev 4, 2026-12-18: read off Knagoz, QQ2 is split — the scale is decided (QQ2a), and the room size moves to World Grid Design OQ-XG1 (QQ2b).)*
2. **Importer and extraction, with the biome keys.** QP1–QP3, QP12 and the struck-field test, once BACKLOG *Biome fragment library* has fixed its keys. *(Rev 6, 2026-12-18: fixed — Biome Fragments Design BF2. The step waits for nothing more and is part of the large surfaces' decomposition.)* *(Rev 8, 2026-12-18: Large Surfaces LS-T1 — `tools/atlas_import.py` and `world/atlas/knagoz.json`.)*
3. **The lookup, read by the "what is here" helper.** QP5, QP13–QP15, QP25, with the first wilderness. *(Rev 8, 2026-12-18: on the grid the lookup is made when a cell's map is generated (World Grid Design XG10): Large Surfaces LS-T2 and LS-T4 for a room's facts, LS-T6 for what stands in it.)*
4. **The frontier window.** QP22–QP24, with Stage 6's first open land. *(Rev 8, 2026-12-18: Large Surfaces LS-T3 for the refused step, LS-T5 for the home cell and its join, LS-T9 for the five cells and LS-T11 for their deploy.)* *(Rev 9, 2026-12-20: steps 2–4 are built — merged as `623268e`, PR #51, tagged `alpha-20261220`, on `pw-alpha` since 2026-12-20 — and the decomposition is DONE. Step 5, the climate, is not: the climate offset is not built (Large Surfaces Decomposition §1), and weather is one global state (QP17).)*
5. **Climate.** QP16–QP17, with BACKLOG *⛔ Regional weather*.
6. **The lore pass.** QP19–QP21 and the immersion lines of §15, when the land has rooms to put them in.

**Prerequisites:** roadmap Stage 6's design session; the biome keys of *Biome fragment library*. *(Rev 6, 2026-12-18: both are met — World Grid Design Rev 1 and Biome Fragments Design Rev 1.)* **Not prerequisites:** the alpha, the webclient, Stage 4.6, Stage 5's combat code (Stage 6 itself waits for combat in the roadmap; step 0 waits for nothing).

---

## 17. Seams in today's code (read at `f157bc0`)

| Need | Seam | Where |
|---|---|---|
| Room base | `Room(ObjectParent, ExtendedRoom, DefaultRoom)` | `typeclasses/rooms.py:54` |
| Season and time of day on a room | `get_time_of_day`, `get_season` | `typeclasses/rooms.py:174`, `:186` |
| Seasons | four seasons over thirteen months | `world/gametime_utils.py:56–61` |
| Weather | `WEATHER_STATES`, season sets, `roll_weather`, `get_current_weather` — one global state | `world/weather.py:23`, `:28`, `:44`, `:89` |
| Weather clock | `WeatherScript.at_repeat` | `typeclasses/scripts.py:112`, `:135` |
| Thermal regime | season and weather from room states | `world/thermal.py:46–80` |
| Resource nodes | `ResourceNode`, objects in rooms | `typeclasses/resources.py:39` |
| Seeded rooms | six rooms by `seed_id`, the Old Temple first | `world/seed_data.py:81` |
| Wilderness behaviour | recycled shells; state leaks; O(n) step | Evennia Reference §14.4–§14.6 |
| Biomes | none — no `biome` anywhere in `world/`, `typeclasses/` or `commands/` | — |

Re-read every row against live source before the decomposition locks anything (lesson: live source wins).

---

## 18. Open questions

- **QQ1** — Its own note, or does it absorb the queue's *biomes & regional resources\**? *Leaning (chat, 2026-11-10): its own note; the biomes entry stays in the queue and reads this one for its ground (QP13).*
- **QQ2** — How many rooms make a cell (QP6)? *Leaning (chat, 2026-11-10): decided at Stage 6's design session after the spike, checked against Legend's walking day (QP-L2).* *(Rev 2, 2026-12-16: not decided at the session; it waits for the spike (§16, step 1). The session measured the other side of the choice: on XYZGrid a room costs about 5.6 kB of database and 4 ms of parsing at every load, and a map of 2,500 rooms — QP6's example of one cell — takes over eight minutes to build and 75 MB for its pathfinding (World Grid Design §3). What carries a cell's coordinates is that note's OQ-XG1, and QQ12 stands: the atlas works whichever way it is decided.)* *(Rev 3, 2026-12-18: still not decided — it is read off Adam's world (§16 step 0). The spike found what the choice turns on. A cell's size is the map's pixels, its point count and its distance scale together. The scale is a setting, not geography: set from 2 to 0.5 after generating, the export's `pack` and `grid` stayed the same to the byte, so a world's kilometres to a pixel can be chosen after the world is. The point count is not: the same seed at another density is another world. On the sandbox's maps at 2 km a pixel, a median land cell was 740 km², about 27 km across, at 10,000 points, and 148 km², about 12 km, at 50,000 — those maps' figures, not a proposal.)* *(Rev 4, 2026-12-18: **split, and half decided** — Adam, as recommended. **QQ2a, the scale: 1 km a pixel.** A pixel reads as a kilometre, so the export's figures are kilometres. On Knagoz a median land cell is then 183 km², about 13.5 km across — half of Legend's walking day of 30 km (p. 68, read in the project's `Legend.pdf`) — and the burgs lie about 31 km apart, a day's walk. Both answers to World Grid Design OQ-XG1 stay open at this scale: a cell fits one grid map of at most 25 × 25 rooms (XG5) with rooms of about 540 m for the median cell and 780 m for the largest, while the wilderness contrib could carry rooms of 100–250 m. *Rejected:* both numbers now — 0.5 km a pixel and rooms of 300 m make most cells a grid map (all but 1,418 of 5,975), which decides OQ-XG1 by the back door; and the generator's roll of 3.2 km a pixel, at which no cell fits a grid map with rooms under 1.7 km, which decides it the other way. **The scale is free to change until the first coordinate is stored** (QP4). The geography stays where it is whatever the scale, but every stored coordinate finds its cell through it, so once a frontier is opened, a ruin named or a claim made, a change of scale is a migration of those places. Adam wants room to adjust it once real players have walked the land. **QQ2b, the room size and so the rooms to a cell,** moves to OQ-XG1, which decides what carries the large surfaces; `tools/atlas_probe.py --room-m` prints what a size gives.)* *(Rev 5, 2026-12-18: the Rev 4 note's *one grid map of at most 25 × 25 rooms* is read again: XG5's ceiling is a count, 625 rooms, not a side (World Grid Design XG5, changed at Rev 12). At 500 m the peninsula's cells are 404–576 rooms each, though their rooms span up to 30 × 34, so each is one map; a median land cell, 732 rooms at 500 m, is two. **QQ2b — a leaning, not a lock (Adam, 2026-12-18, as recommended): rooms of 500 m** on the large surfaces, which are grid maps (World Grid Design XG10) — two rooms to a kilometre, Legend's walking day of 30 km 60 steps, the burgs about 62 apart. Towns and houses keep rooms of their own size on hand-drawn maps (Adam). **Trigger:** looked at again once the alpha's first players have walked a generated cell, and decided at the latest before the bog — the first milestone (QQ4) — opens, since after that a change of size is a migration of what is stored by coordinate, as a change of scale is (QQ2a); BACKLOG *Room size on the large surfaces (QQ2b)*. *Rejected:* 250 m — 9,490 rooms on the peninsula, three to four maps a cell, about 53 MB and 120 steps a day, where finer rooms on a large surface mostly buy repetition; 1 km — about 590 rooms on the whole peninsula and 30 steps a day, too sparse a place for a cell's resources and game. **Other MUDs** (a survey, 2026-12-18, at Adam's suggestion): few publish a scale. In room-based games a room has no fixed size, and outdoor rooms cover more than indoor ones (Achaea's help on rooms; Raph Koster's *A Spatial Representation of the Virtual World*). Games with a scale use two or three, the coarse one outdoors: 4 Dimensions about 5 m, 20 m and 1,000 m, a whole town inside one wilderness room; Alter Aeon two scales a factor of 8 apart (Top Mud Sites forum, *Ideal wilderness versus town sizes*). A large wilderness gets a way to move many rooms at once (Discworld's *journey*), and a large grid repeats its descriptions — every forest room alike in BatMUD's outerworld — which a player of another game's generated wilderness described as feeling like not getting anywhere. 500 m sits on the coarse side, with the hand-drawn maps as the fine one.)* *(Rev 8, 2026-12-18: *404–576 rooms each* and the 2,372 they sum to are the cells' areas times four. Rasterised, the five cells are 405–579 rooms and 2,377 in all (QQ4's Rev 8 note); each is still one map.)* *(Rev 9, 2026-12-20: the five cells are walked — by Adam at home at LS-T5 and in LS-T11's protocol, at home and on the box — and not yet by players. His reading after LS-T5's walk named the words' repetition, answered by twenty variants a `forest` state (Biome Fragments Design OQ-BF8), and the refusals at the hedge and the coast, which keep their words (Large Surfaces Decomposition §12); it named nothing of the room size. The leaning and its trigger stand: BACKLOG *Room size on the large surfaces (QQ2b)*.)*
- **QQ3** — Do the realms beyond the frontier still stand, or is the old world gone? *Leaning (chat, 2026-11-10): drawn back and fallen quiet — it suits a frontier and keeps every realm out of trade (QP19–QP20).*
- **QQ4** — Map size, cell count and where the frontier lies. *Leaning (chat, 2026-11-10): open until Adam has chosen a map.* *(Rev 4, 2026-12-18: **answered** — Adam, as recommended. The map is Knagoz at 1920 × 1080 px and 10K points: 8,082 packed cells, 5,975 of them land, and at 1 km a pixel 1,096,991 km² of land. The open land at the start is a peninsula of five cells on the continent Morcaria, in the county of Midburndean: temperate deciduous and rain forest on low ground (height 22–35), with the burgs Oldhome, Maidwick (a harbour) and Outlawrest, 593 km² with sea on every side but one. Keyed by coordinate (QP4), its cells' points in kilometres are (1112.6, 586.0), (1124.7, 585.0), (1123.5, 590.0), (1136.9, 583.9) and (1134.4, 594.0). On the land side lie four cells of wetland, 370 km², and the only way on is north through one cell of rain forest at (1103.7, 560.5). The bog is the frontier's edge, refused with a reason found in the land (QP22), and its four cells are the first milestone to open (QP23). How much of the peninsula is rooms is QQ2b's and OQ-XG1's; which cell holds the starter settlement and the Old Temple is QP24's, at §16 step 4. *Rejected:* one or two cells to start, since the edge would then run through forest, with a weaker reason than the sea and the bog; and the bog open from the start, which spends the map's best edge and leaves the first milestone a forest with no clear border.)* *(Rev 8, 2026-12-18: the five cells' ids in the Full export of 2026-12-18 are 4114, 4115, 4116, 4117 and 4257, and the two wetland cells that touch them 4113 and 3967. In a world frame of 500 m rooms with its origin at the atlas's south-west corner the peninsula lies at X 2209–2287 and Y 961–1007 and is 2,377 rooms, in one piece over four directions (Large Surfaces LSD3, LSD4). None of the five cells has a river, and their flux is 11–16.)*
- **QQ5** — Found while writing: is nearest-cell-point the generator's packed-cell containment in every case, or do coast and lake cells need the polygons? *Open — the spike checks it against the exported vertices.* *(Rev 3, 2026-12-18: **answered — nearest cell point holds, and the importer needs no polygons.** It is the generator's own lookup, `Pack.findCell` (`src/model/graph/pack-generator.ts:90–92`, a quadtree on the packed points). Points laid in every packed cell's exported polygon, half of them 0.001 px inside an edge, were all found in that cell — land, coast, shore water, lake and ocean — on both sandbox maps, about 300,000 points; of 20,000 points spread over each map, none fell in a neighbour's polygon. The only part of a map in no packed polygon is deep ocean, which the generator drops (`:35`); a point there finds the nearest ocean cell.)*
- **QQ6** — Found while writing: where the two files live. *Leaning: `world/atlas/` for the extraction the game reads, with the `.map` source beside it; the importer as `world/atlas_import.py`. OpenCode may edit only the files `AGENTS.md` §0 names, none of them these, so the atlas is Claude's and Adam's work.* *(Rev 3, 2026-12-18: the spike's reader is `tools/atlas_probe.py`, a development tool outside the game, not the importer; the leaning stands.)* *(Rev 4, 2026-12-18: the source is in the repository — `world/atlas/knagoz.map`, with `world/atlas/README.md` for its provenance and a `.gitattributes` line, `world/atlas/*.map binary`, because the file mixes CRLF and LF and `git am` would otherwise strip its CRs and change its hash. The Full export stays with Adam: it can be made again from the `.map` at any time, and the extraction (§16 step 2) is what the game will read.)* *(Rev 7, 2026-12-18: **the `.map` is not enough for the extraction.** Read line by line, the lines numbered from 0 and every line counted but the SVG's: it holds the grid's 9,975 points (line 6) and fifteen lines of one value to a packed cell, 8,082 each, the biome among them (line 16), and no line with a point for each packed cell. The generator makes the packed points again when it loads a map; how was not read. So the importer reads the Full export, which Adam hands over for the large surfaces' decomposition, or `tools/atlas_probe.py --write-extraction` is run where the export is (Biome Fragments Decomposition §10).)* *(Rev 8, 2026-12-18: the extraction is `world/atlas/knagoz.json`, and the importer `tools/atlas_import.py`, beside `tools/atlas_probe.py`, not `world/atlas_import.py` as leaned here: it is run by hand on an export and nothing in the game imports it (Large Surfaces LSD1, LS-T1).)*
- **QQ7** — Found while writing: may the website show a drawn map of the frontier? *Leaning: yes, as a stylised picture for visitors — the cozy front page — while in the game every map is player-made (QP-L4).*
- **QQ8** — Found while writing: Lore (Regional)'s home region — a set of cells, a biome family, or the settlement a character starts in (QP-L1)? *Open — maps & navigation's.*
- **QQ9** — Found while writing: if the chosen map crosses the equator, do seasons flip south of it? *Leaning: no; the calendar is one for the world (QP18), and the frontier lies in one hemisphere.* *(Rev 4, 2026-12-18: Knagoz runs from 0.5° to 59.9° N, so the whole map lies in one hemisphere; the leaning stands.)*
- **QQ10** — Found while writing: credit for the generator. *Leaning: a line in the extraction's provenance and on the website's about page; MIT's notice travels with copies of the software itself, which the extraction is not, but the credit is owed all the same.*
- **QQ11** — Found while writing: does opening the frontier write an activity-log line? *Open — the family of Pottery PQ13; it is a staff act, not an economic event.*
- **QQ12** — Found while writing: does the atlas change roadmap Stage 6's open grid/wilderness split? *Leaning: no — it works with either; grid areas are placed on it (QP24), wilderness reads it (QP5).* *(Rev 5, 2026-12-18: **answered** — no split is taken: the grid carries both the hand-drawn areas and the large surfaces (World Grid Design XG10), and the atlas works as leaned.)*
- **QQ13** — Found while writing: does height override biome — a mountain from height, whatever the climate? *Leaning: yes for the top band; the fragment library decides how a snowy taiga mountain reads.* *(Rev 6, 2026-12-18: **not decided** at the fragment library's design session, as recommended. The peninsula lies at height 22–35, and a threshold with no cell to try it on would be a guess. Each generated room stores the generator's raw height, so a band can be read from it later (Biome Fragments Design BF4, BF9). The trigger is the first cell to be opened that is high enough to raise the question — BACKLOG *A `mountain` key from height*.)*
- **QQ14** — Found while writing: the climate offset as bands (a cell reads one season colder) or as a continuous shift on the thermal thresholds? *Leaning: bands first — words change in steps, and Temperature's regimes are already steps.*

---

## 19. Considered and not proposed

- **The generator at runtime.** Generating the world while the server runs, or on every wipe; QG3, and the roadmap's deferral of procedural generation.
- **One cell, one room.** A world of a few thousand rooms each kilometres wide; QP5.
- **The generator's economy.** Its goods, markets and deals as a starting economy; pillar 1, QG2.
- **Living NPC realms.** States that tax, trade or march; QP19.
- **Populations as spawns.** Peopling the land from the generator's population numbers; pillar 1, and a frontier is empty by design.
- **A Python generator in the repo now.** `mapwright` (§2.4) — capped at 1,500 cells, and a generator is the deferred thing; reconsider only if the deferral is lifted.
- **Hand-authoring every wilderness room.** The Daggerfall developer's point (§2.1): it does not survive the scale.
- **A full world map given to every player.** It would erase *maps & navigation* and the cartographer's trade before they exist (QP-L4).

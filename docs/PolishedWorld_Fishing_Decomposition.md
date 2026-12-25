# PolishedWorld — Fishing Decomposition (the Coast note whole and the Fishing note's slice 1: FI)

> **Rev 8 · 2026-12-25** — docs only, on `main`, with README Rev 238: the status line, FI-T7's *Shipped* line, OQ-FI1 answered (§12), and dated notes at FID7 (§2), the mutants' blocks (§6), FI-T7's *Mutations* and FI-T8's, FI-T11's and FI-T17's *Approach* (§8, §9, §11) and the kit (§13). `feature/fishing` holds two commits, `1228bc9` and `c312a5c`; nothing is merged. **Found building:** the core book has a page for SIZ and weight, a straight line of about 3.5 kg a point, and FID7's ladder departs from it knowingly. FI-T7 has a sixth mutant, FIM51. No choice of §2 changes. FI-T8 is next.
> **Rev 7 · 2026-12-25** — docs only, on `main`, with README Rev 237: the status line, FI-T6's *Shipped* line, and dated notes at FID10 (§2), FI-T6's *Approach* (§8) and FI-T18's *Approach* (§11). `feature/fishing` holds one commit, `1228bc9`; nothing is merged. **Found building:** the model for the backfill is First Aid's and not Hunting's, whose flat 25 is older than character creation; and the box needs `backfill_fishing` before the first login, which FI-T18 did not say. No choice of §2 changes. FI-T7 is next.
> **Rev 6 · 2026-12-25** — docs only, on `main`, with BACKLOG Rev 208, the System Map Rev 28, Coast Design Rev 3, roadmap Rev 145, `docs/system_designs/HANDOFF.md` Rev 70 and README Rev 236: the status line, FI-T5's *Shipped* line, what it read for FI-T18 (§11), and OQ-FI2's measure (§12). **The shore is merged** as `e21a7ae` (PR #56), without a tag, and the home database holds its nodes and creatures and none of the old. No choice of §2 changes. FI-T6 is next.
> **Rev 5 · 2026-12-25** — docs only, on `main`, with README Rev 235: the status line, FI-T4's *Shipped* line, and dated notes at FID3 (§2), the mutants' blocks (§6), FI-T4's *Testing* and *Mutations* and FI-T5's *Approach* (§7). `feature/shore` holds four commits, `ce66bd7`, `db17af5`, `a3b04de` and `cdbcade`; nothing is merged. **Found building:** FID3's letter, *no row in any map's `GRID_NODES`*, would take the settlement's nine nodes, whose rows are `seed_data.NODES`; the pass is held to a joined map's own nodes and rooms. FI-T4 has two more mutants, FIM49 and FIM50. FI-T5 is next.
> **Rev 4 · 2026-12-25** — docs only, on `main`, with README Rev 234: the status line, FI-T3's *Shipped* line, and dated notes at FID5 (§2), the mutants' blocks (§6), FI-T3's *Mutations* and FI-T5's *Approach* (§7). `feature/shore` holds three commits, `ce66bd7`, `db17af5` and `a3b04de`; nothing is merged. **Found building:** one of the sea's words, *water*, is also how a carried waterskin is found, which FID5 did not say; the thing goes first. FI-T3 has a fourth mutant, FIM48. FI-T4 is next.
> **Rev 3 · 2026-12-25** — docs only, on `main`, with README Rev 233: the status line, FI-T2's *Shipped* line and a dated note at its *Testing* (§7). `feature/shore` holds two commits, `ce66bd7` and `db17af5`; nothing is merged. **Found building:** two test modules and the rows' own module, none named by the task, stated what it changes. The counts of §3 stand, and no choice of §2 changes. FI-T3 is next.
> **Rev 2 · 2026-12-25** — docs only, on `main`, with README Rev 232 and `docs/board.md`: the status line, FI-T1's *Shipped* line and a dated note at its *Testing* (§7). `feature/shore` holds one commit, `ce66bd7`; nothing is merged. **Found building:** two tests read `world.room_fragments.BIOME_KEYS` as the generator's list, which it no longer is, and one of them this document had called green unedited. No choice of §2 changes. FI-T2 is next.
> **Rev 1 · 2026-12-25** — first version, docs only, on `main`, with `docs/system_designs/PolishedWorld_Fishing_Design.md` Rev 11, `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 2, BACKLOG Rev 207, roadmap Rev 144, `docs/system_designs/HANDOFF.md` Rev 69 and README Rev 231. Step (7) of Adam's order of 2026-12-20, its first half: the decomposition, not the code. Written from one session in Claude Code, thirteen questions (STOPP 0–10), each put with a recommendation and what it rejects; Adam's answer to each: as recommended (2026-12-25). Source anchors read against `main` at `dfc0a5c`; the generator's counts were run on `tools/atlas_maps` with a room's key changed in a script that is not committed (§5).
> **Canonical:** `docs/PolishedWorld_Fishing_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Coast_Design.md` SH1–SH7 and OQ-SH2; `docs/system_designs/PolishedWorld_Fishing_Design.md` FD1–FD7, FP2–FP6, FP9, FP10, §5, §8, §10, §11, §13 (slice 1), §14 and FQ2, FQ3, FQ7, FQ8; BACKLOG *A creature whose home no longer names its species*.
**Status:** **IN PROGRESS** (Rev 8). FID1–FID13 are locked (§2). FI-T1 to FI-T5 are done: the shore is merged as `e21a7ae` (PR #56), without a tag (FID1), and stands in the home database. The box has none of it until FI-T18. FI-T6 and FI-T7 are built on `feature/fishing` as `1228bc9` and `c312a5c`, not merged; FI-T8 is next.
**Feature branches:** two, each merged by a merge commit (FID1). `feature/shore` for FIC1 (FI-T1–FI-T5), created with `git switch -c feature/shore --no-track origin/main` when FI-T1 writes code, merged without a tag. `feature/fishing` for FIC2–FIC4 and FI-T17, created the same way from `origin/main` after the shore's merge. FI-T18 is the box; FI-T19 goes on `main`.
**Rough scope:** nineteen tasks, of which fifteen write code (FI-T1–FI-T4, FI-T6–FI-T16), two are a suite, mutants, protocol and merge (FI-T5, FI-T17), one is the box (FI-T18) and one writes documents (FI-T19). About thirty to forty hours: six to eight weeks at 5 h/week. One new biome key with 335 lines, one new skill with a backfill, four new commands (`fish`, `strike`, `reel` and `slack`), two new typeclasses (`FishingGround`, `Fish`), fourteen new prototypes (the ground, the log, the worms, the hand line, eight fish, the dried fish and the roast fish), one new `bonework` recipe and one roast, two new rows, one seed pass, and the five generated maps written twice.
**Philosophy:** skynda långsamt — the shore first, read in the game before anything is fished from it; then the fish, the tackle and the loop on a branch of their own; then the box once for both.
**Labels:** FI (the decomposition), FID (its choices, §2), FI-T (tasks), FIM (mutations), FIC (components), OQ-FI (open questions). `grep -rnE '\b<XX>[0-9-]'` over `docs/`, `AGENTS.md`, `CLAUDE.md`, `world/`, `commands/`, `typeclasses/`, `server/`, `tools/` and `tests/` gave no hit for `FI`, `FID`, `FIM`, `FIC` or `OQ-FI` at `dfc0a5c`, before they were used. `FD` (Fishing Design's choices), `FO` (the Food Decomposition) and `SH` (Coast Design) are taken.

---

## 1. What the decomposition is

Adam's order of 2026-12-20 ends in Fishing's decomposition and then its code (roadmap *Next*, Rev 136), and the Coast note makes the shore its first component (SH7). This document takes both: the Coast note whole (SH1–SH6) and the Fishing note's slice 1 as FD1–FD7 shaped it (§13, slice 1).

What it changes for a player:

- **The shore is a place of its own.** The 152 rooms with a step into the sea read shingle, sand and the sea itself in every season, time and weather, and hold no trees, springs or dens.
- **The sea is salt.** `drink`, `drink sea` and `refill` at the shore say why they do nothing.
- **There are fishing grounds.** Fifty-two along the shore, each with a stock everyone fishing it shares.
- **A player can fish.** A hand line of bone and twine, a worm from a rotting log in the forest, `fish` at a ground, `strike` on a take, `reel` or `slack` while the fish runs or rests, and a fish that is food on the clock — fresh, dried on the rack or roasted at the fire.

What it does not do: depth, casting directions, sinkers, floats, a rod and a rig (slice 2; FQ3, FID8); the journal and the gazette (FP13, FP14); a standing angler in the room's text (FP12, FID9); nets, traps and weirs and who owns them (slice 3, FQ4); boats and the sea as rooms (slice 4, SH5); fresh water and its fish (FD1); salt and brine (SH6); a profession that grants fishing (FD5, OQ-FI4).

---

## 2. Thirteen choices this document makes

Each was put as one question with a recommendation and the alternatives it rejects. Adam's answer to each, 2026-12-25: as recommended.

- **FID1 — One decomposition, five components, two branches, one box.** FIC1 the shore on `feature/shore`, merged when it has been read in the game and not tagged; FIC2–FIC4 on `feature/fishing`; FIC5 the close. The box gets both with fishing's tag, so the five maps are spawned there once (SH7). If a deploy is needed before fishing's tag, the shore goes with it and the grounds' rows are a second spawn later; the runbook says so then. *Rejected:* one branch and one merge — a branch that lives for weeks while every row change on `main` writes the same five map modules, and a shore that cannot be read on `main`; the shore merged and deployed alone — two spawns, rejected at SH7; the shore and the grounds only, the loop later — a fishing ground nobody can fish.
- **FID2 — A room's key is a function of the atlas, room by room.** `tools/atlas_maps.py` gains one function that gives a world room its key: `shore` when a step in one of the four directions lies in a cell that is neither land nor a lake, else its cell's biome. It reads the atlas alone, never the open cells, and asks the KD tree once for a block and its neighbours. `block_rooms` reads it in place of the cell's biome (`:382`); `plan` lays the rows of every key its rooms have (`:454`); `source` writes `("biome", "shore")` on a shore room and names it from `NAMES["shore"] = "Shore"`, so `COAST_NAMES` goes and `Unnamed` asks `NAMES` for `shore` when a cell has a coast. `plan` keeps finding `coast` from its steps, since that loop also writes the refusals; a test holds `coast` and the shore's rooms equal. `shore` becomes the eleventh of `BIOME_KEYS` (`world/room_fragments.py:63`); `tools/atlas_import.BIOME_KEYS` is not touched, since the generator never gives `shore`. *Rejected:* `block_rooms` handed `plan`'s coast — it knows its own cell's coast only, so a block across two cells would pick another room when the neighbour opens and a node would move (`tests/test_atlas_maps.py` `test_nothing_moves_when_a_neighbour_is_opened`); `shore` at the cell in the import — a coast cell is mostly inland (4115: 404 rooms, 25 on the shore); `forest` kept and the words swapped at `coast` — rejected at SH1.
- **FID3 — The seed reports what a room no longer holds, and removes it when told.** A pass in `world/seeding.py`, the module that owns what is seeded, beside `_clear_rooms`: (a) a seeded node whose `seed_id` has no row in any map's `GRID_NODES`, and (b) a creature whose home's `spawn_creatures` does not name its species. It always counts and names them in the seed's receipt, as it names stranded nodes today; it deletes them only when called with an explicit flag. Nodes hold nothing; a creature is deleted, not killed, so no body is left. On the box it runs in the runbook's order: a dry run first with the expected counts, then the deletion, one log line an object. BACKLOG *A creature whose home no longer names its species* is taken by FI-T4: its trigger is reached (§3). *Rejected:* everything left, as RDD4 did — trees and springs on 132 shore rooms, 912 nodes where a fresh world has 780, and five wolves no row counts; one-off `py` lines in the runbook — code no test reads, on the alpha's database, for a need every row change brings again (the forest's waves 2–8); a sweep in the spawner's tick — code run every tick for what happens once; nodes only — the wolves are what the trigger names. *(Rev 5, 2026-12-25, FI-T4: the flag is `seed_world(remove_gone=True)`. (a) is read as a node of a joined map, by its seed_id's form, with no row on that map: the settlement's nine nodes have theirs in `seed_data.NODES`, in no map's `GRID_NODES`. (b) is read as a creature whose home is a room of a joined map; one whose home is Limbo is no room's and is left.)*
- **FID4 — The shore's lines are chosen at FI-T1's STOPP 0, to a brief locked here.** SH3 said the lines are offered at the decomposition's STOPP 0; this moves *when*, not *who*: they are written into `world/room_fragments.py` in FI-T1 and put to Adam there, one layer a reply, from a file to read — the base and the sea (40), the river mouths (15), the seasons (80), the times (140), the weather (60) — as `forest`'s were at BF-T2. One commit, since the form test asks for the whole key (BFD9), and before the maps (FID2: `TestEveryMapsKeysHaveWords`). The brief is §3's. *Rejected:* all 335 now, as SH3 is written — six STOPPs more in this session and the lines in two homes, this document and the module; the base and the sea now and the rest at the task — the voice chosen twice in two places; the lines written without Adam's choice — against SH3 and BF-T2.
- **FID5 — The salt line is `world/water.py`'s, a source goes first, and a few words name the sea.** `world/water.py` gains the line as a constant and a function that gives it when the room states `coast` and has no source. `drink` (`commands/consumption_commands.py:188`) and `refill` (`commands/foraging_commands.py:204`) say it where they say *Drink from what?* and *There is no water source here to refill from.* A source in the room goes first: a spring on a coast square is fresh water. `drink` with a word that names the sea — *sea*, *water*, *seawater*, *ocean*, *brine*, a tuple in `world/water.py` — says it too in a coast room; any other word that finds nothing answers as before. One line for both commands, SH6's: *The sea is salt; it would only make the thirst worse.* No log line: a refusal writes none today. *Rejected:* the line in each command — two homes, and SH6 names `water.py`; the salt before the source — a spring on the shore refused; `source_in` returning a brine source — rejected at SH6; bare `drink` and `refill` only — `drink sea` at the sea would say there is no sea; every miss in a coast room answered with salt — a mistyped vessel at the shore told about the sea. *(Rev 4, 2026-12-25: a word for the sea that also finds a thing means the thing. Evennia's search matches the start of any word, so `water` finds a carried waterskin, and drinks from it at the shore as in the forest; FI-T3's STOPP 0.)*
- **FID6 — A fishing ground is `FishingGround(ResourceNode)`, with a stock of six.** The subclass changes the availability phrase alone, to words for water (fish rising, quiet, nothing stirring), and has no `yield_prototype`, so `forage` passes it by (`commands/foraging_commands.py:90`); `harvest()` takes one fish when it is hooked (Fishing §11). Starting values: `max_yield` 6, one back each two game hours (`regen_interval` 7200, 30 real minutes), empty to full in three real hours. The row `("fishing_ground", 4)` under `RESOURCES["shore"]` goes on `feature/fishing`, in the commit that writes the maps (FI-T13), as RDD3 did; the shore merges with no row, and a key with no row holds no node. The key, the description and the phrases are put at FI-T10's STOPP 0; no alias may be one of FID5's sea words, or `drink water` would find the ground. *Rejected:* a plain `ResourceNode` set by its prototype — a berry's words on the water, and forageable if it ever has a `yield_prototype`; FP5's `FishingWater` with species, casts and depth — slice 2, and every ground of the shore is alike; FP8's slower regrowth below a floor — BACKLOG *Seasonal supply & population memory*, BLOCKED; the row on the shore's branch — a ground nobody can fish.
- **FID7 — Two gates, a draw, a test; weight by length; SIZ on a doubling ladder.** A species is eligible by the water (`salt`), the season and the angler's skill floor; one is drawn by its abundance; then one bite test, `skill_check(fishing, modifier)`, whose modifier sums its time, its weather and the bait (FP3, FP6). The times and weathers of FD4 are what a species likes, not gates: as gates the autumn has no fish by clear day (§3). *Rough* weather is `raining` or `snowing`, *calm* is `clear` or `foggy` (`world/weather.py:23`). A length is drawn in the species' range, leaning small; the weight is the factor × L³ (FD4); SIZ is a ladder on which the weight doubles each step, anchored on the project's rabbit (SIZ 4, about 2 kg) and roe deer (SIZ 8, about 20 kg): SIZ 1 to 0.25 kg, 2 to 0.5, 3 to 1, 4 to 2, 5 to 4, 6 to 8, 7 to 16, 8 above. The kit's *SIZ 2 or less* (`docs/reference/arms_of_legend.md:256`) is then a fish of half a kilo. The table is `world/fish_data.py`, pure data; the draw is `world/fishing.py`, the one writer of a catch. Abundance, floor, fight and stamina for each species are put at FI-T7's STOPP 0 as starting values, where the ladder is read against the core book's page if Adam gives one (OQ-FI1). *Rejected:* times and weather as gates; a limit in kilograms with no SIZ — the kit's rule lost to slice 2; SIZ from the core book quoted from memory (`CLAUDE.md`); *rough* as rain alone — the autumn's snow, which storms bring, would give no bass. *(Rev 8, 2026-12-25: the core book has the page, 48 of the PDF, under Brawn: one point of SIZ is roughly 3.5 kg. The ladder stands and departs from it, since on the book's line at least 82 in 100 of every species but the conger are SIZ 1 and a line's SIZ has nearly nothing to read; the two meet at SIZ 8, 16 to 32 kg against the book's 28. The kit's SIZ 2 is seven kilos by the book and half a kilo here (§13).)*
- **FID8 — A hand line, a worm from a rotting log, and no rig.** `hand line`: a bone hook on twine, a `bonework` recipe on rung 0 that everyone knows, as `BoneNeedleRecipe` (`world/recipes.py:809`), from one `bone` and one `twine`; one item, a `Tool` on `condition` that wears with use. A fish above its SIZ (about 4, set at FI-T11) or a fumble costs the whole line. Bait is `worms`, from a new forest node, `rotting_log`, foraged with no tool; its row goes under `RESOURCES["forest"]` in FI-T13's map writing, and moves nothing, since each row picks by its own prototype's digest. Worms are not food and have no clock; a take or a nibble uses one, which is their sink. No fishing without a line, which costs a bone and three fibres. FQ3 is answered for slice 1: no rig; attribute or container waits for the rod, the float and the sinker of slice 2. *Rejected:* rung 0, hands or a spear at a penalty — the book gives no penalty, and there are no shallows without the tide; a rod with a `rig` attribute now — three objects and a form for one combination; worms by `forage` with no node, or a `dig` — a command or an exception where a node does it; lugworms on the shore — the strand's finds and the tide (OQ-SH3); no bait in slice 1 — FD4 names the worm, and the bait is what sends the angler into the forest.
- **FID9 — `fish`, `strike`, `reel` and `slack`, always there.** `give` is Evennia's (`evennia/commands/default/general.py:556`) and `hold` is `wield`'s alias (`commands/gear_commands.py:60`), so FP4's play answers are `reel` and `slack`. `fish`, bare, at a ground, refuses with a reason without a ground, a line or a worm; it takes the slot (`world/timed_actions.start`, label *fishing*) and waits in beats as `rest` does (`is_current`), one line a beat to the angler alone. The sign is a nibble or a take, told in one of two wordings by the skill (G2). `strike` in a window of about eight real seconds (FQ2): on a take the fish is hooked and taken from the stock; on a nibble the worm is lost; too late, the bait is spat. The play is one to three rounds by the fish's stamina; each round it *runs* or *rests*, and the angler answers `reel` (gains on a rest; on a run tests the line against the fish's SIZ) or `slack` (saves the line on a run); no answer in the window is `slack`. FP4's *turns* are slice 2. The four commands are always in the character's set and refuse with a reason when no line is out. **FQ7:** a fumble snags the line on the rocks and parts it — the hand line is lost, the situation's harm Legend asks the referee for; the core's 1D3 is not used. **FQ8:** a fish that gets away does not go back to the stock; it was taken when hooked, and there is one path of writing. `damage` (FD3) is set by the fight's worst moment, the rule at FI-T16. The room hears three lines at most: the cast, the strike, a catch worth telling (Fishing §11). *Rejected:* other words for `give` and `hold` through a cmdset merged during the fight — it shadows Evennia's `give` and is more code for the same choice; a fumble as harm — a hook in the hand as a wound to a location is out of tone and calls the wound system for a pricked finger; the escaped fish returned; FP12's standing angler — a new display hook, slice 2 with the journal.
- **FID10 — The `fishing` skill, as FD5 says.** A row `"fishing": ("pow", "con")` in `SKILL_BASE_PAIRS` (`world/chargen.py:71`), a word ladder, `backfill_fishing` beside `backfill_hunting` (`world/character_migrations.py:53`), and `fishing` in `improvable_skills` (`typeclasses/characters.py:1791`), which `tests/test_improvement_engine.py` holds against its call sites, so all go in one commit with the first call site, `attempt_skill_improvement("fishing", …)` at the bite test and in the play. Nothing to choose; recorded. *(Rev 7, 2026-12-25: built in two parts, as FI-T6 and FI-T15 say: `improvable_skills` waits for the first call, and the rest is one commit, since `apply_allocation` refuses a character with a pair and no trait. The ladder's home is `world/skill_base.py`.)*
- **FID11 — Eight fish prototypes, a fill by size, and the fish dried and roasted in slice 1.** One prototype a species, each a `Fish(Food)` with its own description, as each animal has its meat. Length, weight, SIZ and `damage` are written at the catch; the clock starts with `decay.start(obj, used=…)` after the spawn and before the move to the hands, as meat's does (FD3; `commands/hunting_commands.py`). What a fish restores is one of three bands by weight, written at the catch; the numbers at FI-T8. One `dried_fish` with eight rows in `DRIED_FORMS` (`world/prototypes.py:1335`), and one `roast_fish` as a `RoastRecipe` (`world/cooking.py:25`) over one tag, `raw_fish`. ENC 0 as all food (Q6); a large conger that weighs nothing is an annotation at BACKLOG *Ten parts of a wolf weigh nothing*. *Rejected:* one `fish` prototype with the species written at the catch — one description for eight fish, or a path of its own for descriptions; one fill for every fish — a 17 kg conger as filling as a handful of mackerel; drying and roasting in slice 2 — a fish fresh for six real hours (FD3) beside meat that has both; a dried and a roast form per species, sixteen prototypes — a dried fish is a dried fish.
- **FID12 — A catch is a `gather` line, as FD6 says.** `command="fish"`, the ground as `node`, the species as `prototype`, the fish in `yields`, `success=True`, and `species`, `length_cm`, `weight_kg` and `damage`; an attempt that spent a worm or a line and landed nothing writes `success=False` and what was spent. A wait with no take writes nothing. The report's copy of `KINDS` is unchanged; the worms are logged by `forage` as they are. Nothing to choose; recorded.
- **FID13 — Nineteen tasks in five components, in a line.** §6–§11. Cuts after FI-T5 (the shore merged) and FI-T16 (everything fished). The mutants are given out here in blocks (lesson 498). The box is a task of its own (RDD4, VS-T5). *Rejected:* fewer, larger tasks — one commit for the whole loop cannot be read or pointed at; the ground's and the log's rows in two tasks — the maps written twice on one branch; the shore tagged and not deployed — a tag that never goes out; the box folded into the close — RD-T4 and VS-T5 showed what its readings are worth on their own.

---

## 3. The numbers and the words (counted, and briefs)

**The generator's own counts**, with FID2's key (§5): the 152 rooms the function calls `shore` are exactly `plan`'s coast, and none is the square left out.

| | Before | After FI-T2 | After FI-T13 |
|---|---|---|---|
| forest nodes on the peninsula | 829 | 780 | 780 + the logs |
| springs (most steps to one, Coast §2.4) | 51 (10) | 50 (10) | 50 |
| rabbit warrens / roe deer rooms / dens | 82 / 36 / 27 | 79 / 31 / 25 | same |
| fishing grounds | — | — | 52: 8, 7, 8, 16 and 13 on 4114, 4115, 4116, 4117 and 4257 |

From a shore room the nearest ground is a median 1 step and at most 6 through every room, at most 3 along the shore; FD2's 47 and 4 were counted outside the generator. The logs' side is FI-T12's.

**What the box keeps without FID3**, read from the same plans: 132 node rows go, every one on the shore — 28 trees, 25 deadfall, 17 fibre plants, 17 berry bushes, 12 flint scatters, 11 gourd vines, 10 stone outcrops, 9 springs and 3 clay banks — and 83 rows are new inland, so the box would hold 912 nodes. Nineteen creature rooms on the shore lose their row — 10 warrens, 4 deer rooms and **5 dens** — and `_clear_rooms` takes their `spawn_creatures`, flag and range tags while the animals stay with the room for home. Two inland deer rooms become dens, and seven rooms gain a warren, one a deer and one a den. BACKLOG's trigger — *a den that becomes something else leaves a wolf* — is reached.

**The shore's words: the brief FI-T1 writes to (FID4).** SH3's form: the base is the ground (shingle, sand, dunes, rocks, the drift line), `facts.coast` is the sea itself (surf, its colour and sound), five sentences a room. And:

- No line says the tide is in or out: there is no tide until the queue's *moon, stars & tides\**. A line may speak of the wet line, not of where the water stands.
- Driftwood and wrack are ground to be seen, never offered: no line invites taking until OQ-SH3.
- A time line names no sun, moon, stars or sky (BF8). Birds may be in the words, as the forest's are, without being creatures.
- Salt is a smell and a taste, never contradicting SH6.
- Tone Guide §5; `forest`'s five strand lines (driftwood, wrack line, marram, spar, stove-in skiff) are material for the base (SH3).

**Starting values set here:** a ground's stock 6 and `regen_interval` 7200 (FID6); a strike window of about eight real seconds and one to three rounds (FID9); the SIZ ladder (FID7). **Put at the tasks' STOPP 0:** the species' abundance, floor, fight and stamina (FI-T7); the fill bands (FI-T8); the ground's words (FI-T10); the line's SIZ and wear (FI-T11); the log's side, stock and words (FI-T12); the sign wordings and their skill threshold (FI-T14); the `damage` rule (FI-T16).

---

## 4. Verified source anchors (read 2026-12-25, `main` at `dfc0a5c`)

| Need | Where | What it is today |
|---|---|---|
| The block rule | `tools/atlas_maps.py:365` `block_rooms`, `:382` | candidates are rooms whose **cell's** biome is the key, across neighbour cells too |
| A cell's rows | `tools/atlas_maps.py:454` | `key = atlas.land[cell]["biome"]`: one key a cell |
| Coast and refusals | `tools/atlas_maps.py:429–449` | a step into a cell neither land nor lake is refused `sea` and makes the room coast |
| Names | `tools/atlas_maps.py:191–192`, `:548`, `:598–600` | `NAMES = {"forest": "Forest"}`, `COAST_NAMES = {"forest": "Shore"}`; a coast room states `coast` and its name |
| Room data a spawn rewrites | `world/maps/__init__.py:85` `ROOM_OWN_DATA` | holds `biome`, `coast`, `spawn_creatures`, `spawn_wait`; `creature_range` a tag category of its own |
| The seed's clear pass | `world/seeding.py:396` `_clear_room`, `:428` `_clear_rooms`, `:448` `_report_stranded` | clears what a prototype no longer states; names a node whose room left the map; deletes nothing (`:38`, `:574`) |
| The keys | `world/room_fragments.py:63` `BIOME_KEYS`, `:87` `FRAGMENTS` | ten keys; `forest` 20 a state, 380 lines; `tests/test_room_fragments.py:167` pins ten |
| The room's reader | `typeclasses/rooms.py:307`, `:320` `fragment_lines` | reads `biome` and `coast` from the room |
| Water | `world/water.py:90` `source_in` | the first `ResourceNode` with `is_water_source`; the module's docstring names it the one place terrain's water is learned |
| The refusals | `commands/consumption_commands.py:186–189`, `commands/foraging_commands.py:202–205` | *Drink from what?*; *There is no water source here to refill from.* |
| Nodes | `typeclasses/resources.py:40` `ResourceNode`, `:107` `harvest`, `:131` `_availability_phrase` | lazy stock; serialised take; a gatherer's words |
| Forage's nodes | `commands/foraging_commands.py:90` | a node with a `yield_prototype` that is not a source |
| Rows | `world/room_resources.py` `RESOURCES`, `CREATURES` | `forest` alone |
| Timed actions | `world/timed_actions.py:127` `start`, `:204` `is_current`, `:235` `claim` | one slot a character; refuses when busy |
| Taken words | `evennia/commands/default/general.py:556` `give`; `commands/gear_commands.py:60` `hold` | `strike`, `reel`, `slack`, `fish` free |
| Tests | `world/skillcheck.py:60` `skill_check`, `:193` `opposed_check` | d100 |
| The skill's precedent | `world/chargen.py:71–76`, `world/character_migrations.py:53`, `typeclasses/characters.py:1791`, `commands/hunting_commands.py:188` | `hunting`'s row, backfill, set and call |
| Recipes | `world/recipes.py:809` `BoneNeedleRecipe` (`bonework`, ungated, no tool) | the hand line's model |
| Food | `typeclasses/consumables.py:32` `Food`; `world/decay.py:287` `start`; `world/prototypes.py:1264` `RABBIT_MEAT`, `:1335` `DRIED_FORMS`; `world/cooking.py:25` `RoastRecipe` | the fish's models |
| Weather | `world/weather.py:23` `WEATHER_STATES`, `:28` `SEASON_ALLOWED_WEATHER` | four states; snow only in autumn and winter, rain not in winter |
| The book | `docs/reference/arms_of_legend.md:254` fish hook, `:256` fishing kit, `:354` net | no penalty with a hook; +20 and SIZ 2 for the kit |
| Weight | `world/prototypes.py:570`, `:613`, `:661` | rabbit SIZ 4, wolf 10, roe deer 8 |

---

## 5. What was run

1. **A room's key as a function of the atlas** (FID2), in a script in the session's scratchpad, not committed, run with the project's virtualenv: for the five open maps the function's shore is `plan`'s coast exactly, 152 rooms, and no square left out.
2. **`block_rooms` with that key**, the generator's own digest and offsets, one filter changed: the figures of §3. Coast §2.4's *with `shore`* column is reproduced to the node.
3. **What the box keeps** (FID3): the old and new rows and creature rooms compared; §3.
4. **Coverage of the times** (FID7): FD4's table with its times as gates leaves autumn's morning, day, afternoon and evening with the bass alone, which asks for rain.

Not run: no game, no sandbox, no test. How a spawn over a database that holds the rooms rewrites `biome` and a room's name in place was tried at RDD4 for `spawn_creatures` and not for these; FI-T4 and FI-T5 try it at home.

---

## 6. Dependency graph

```
FI-T1  the shore's words
  └── FI-T2  the key by the room (the maps written)
        └── FI-T3  the salt
              └── FI-T4  what the shore no longer holds
                    └── FI-T5  reading, suite, mutants, protocol, merge   ← a cut (feature/shore)
                          └── FI-T6  the skill                      (feature/fishing)
                                └── FI-T7  the species and the draw
                                      └── FI-T8  the fish
                                            └── FI-T9  dried and roast
                                                  └── FI-T10  the ground
                                                        └── FI-T11  the hand line
                                                              └── FI-T12  the log and the worms
                                                                    └── FI-T13  two rows, the maps
                                                                          └── FI-T14  fish
                                                                                └── FI-T15  strike
                                                                                      └── FI-T16  reel, slack, the catch   ← a cut
                                                                                            └── FI-T17  suite, mutants, protocol, merge, tag
                                                                                                  └── FI-T18  the box
                                                                                                        └── FI-T19  the documents
```

Every code task's targeted run is its own test module with the modules that use what it changed and every test that walks the source (`tests/test_names_census.py`, `tests/test_material_registry.py`); the whole suite runs at FI-T5 and FI-T17, in a worktree (`CLAUDE.md`).

**The mutants are given out here in blocks** (lesson 498); each task's STOPP 0 confirms its own: FI-T2 FIM1–FIM5, FI-T3 FIM6–FIM8, FI-T4 FIM9–FIM13, FI-T6 FIM14–FIM16, FI-T7 FIM17–FIM21, FI-T8 FIM22–FIM24, FI-T9 FIM25–FIM26, FI-T10 FIM27–FIM28, FI-T11 FIM29–FIM30, FI-T12 FIM31–FIM32, FI-T14 FIM33–FIM37, FI-T15 FIM38–FIM41, FI-T16 FIM42–FIM47. *(Rev 4, 2026-12-25: FI-T3 has FIM48 too, the first number after the blocks.)* FI-T1 writes words, pressed by the form test; FI-T13 writes data, pressed by the generator's test. *(Rev 5, 2026-12-25: FIM49 and FIM50 are FI-T4's, given at its task; the next free number is FIM51.)* *(Rev 8, 2026-12-25: FIM51 is FI-T7's; the next free number is FIM52.)*

---

## 7. Component FIC1 — The shore (`feature/shore`)

### Task FI-T1 — The shore's words
- **Goal:** `shore` is the eleventh key and is written whole: 335 lines (SH3, FID4).
- **Dependencies:** none.
- **Approach:** `world/room_fragments.py`: `shore` in `BIOME_KEYS` and its comment; `FRAGMENTS["shore"]` with a base of 20, 20 to each of the four seasons, seven times and three weathers, 20 for `coast` and 5 to each river grade. STOPP 0 puts the lines to Adam one layer a reply, from a file to read, to §3's brief. No map states `shore` yet.
- **Testing:** `tests/test_room_fragments.py`: the keys are eleven, `shore` among them; `shore` is written (as `test_forest_is_written`); the form and one-sentence tests read it as they read `forest`. `tests.test_room_layers` and `tests.test_room_refusals` green unedited (`test_the_kinds_are_not_biome_keys`: `shore` is not a refusal kind). *(Rev 2, 2026-12-25: not unedited. `tests/test_room_refusals.py` built its kinds from `world.room_fragments.BIOME_KEYS` and held them at twelve, and `tests/test_atlas_extraction.py`, not named here, held the atlas's keys equal to the same tuple. `test_the_kinds_are_not_biome_keys` is `tests/test_atlas_maps.py`'s and is green unedited, since it asks `tools.atlas_import.BIOME_KEYS`.)*
- **Red before green:** the key count is eleven and `shore` has no words.
- **Mutations:** none (words; the form test presses them).
- **In-game check:** none of its own; the words are read at FI-T5.
- **Commit:** `feat(fragments): the shore's words, an eleventh key (SH3, FID4)`
- **Shipped (Rev 2):** `ce66bd7` on `feature/shore`, tree `b5392d2`, parent `d33fb73`. **STOPP 0** (Adam, 2026-12-25, as recommended): a refused step's kinds are the keys the generator gives a cell, `tools.atlas_import.BIOME_KEYS`, so still twelve, since a refusal names the neighbouring closed cell's biome and no cell is `shore` (*rejected:* thirteen, which would allow refusal words nothing states); the atlas gives every key but `shore`; and each layer keeps to its own matter — the base the ground and the traces of people, `coast` the sea, the season the smells, the plants and the body, the time the light and the animals, the weather the wind and the sky. **The words:** 335, chosen in five replies, base and sea, river mouths, seasons, times, weather. Four lines changed on the way: worm casts in the sand struck, since they ask to be dug before FI-T12 has a worm; a line of the sea's far colour struck, since it is read in fog too; and two time lines that did not fit the game's clock, where `day` ends at noon and `afternoon` begins there. No terns, since a time line is read in every season; no berries on the buckthorn, since the shore has no bush row. `test_shore_is_written` is new. **Red before green:** 2 failures without the words, then the two tests of *Testing*'s note with them. 1,141 tests, `OK (skipped=1)`: the five modules that read the keys or the words and every test that walks the source; and the 86 of `tests.test_atlas_maps` on the commit, in a worktree. The whole suite is FI-T5's, and so is reading the lines in the game: no map states `shore` before FI-T2.

### Task FI-T2 — The key by the room
- **Goal:** the generator gives a room the key `shore` by its own step into the sea, and the five maps say so (SH1, SH2, FID2).
- **Dependencies:** FI-T1.
- **Approach:** `tools/atlas_maps.py`: one function for a room's key, asked in bulk; `block_rooms` reads it; `plan` lays the rows of each key among its rooms; `source` writes `biome` and the name from `NAMES`; `COAST_NAMES` removed with its docstring lines; `Unnamed` reworded. The five modules written by `python3 -m tools.atlas_maps --write`, never mended by hand.
- **Testing:** `tests/test_atlas_maps.py`: a room beside the sea is `shore` and one beside it diagonally is not; a room beside a lake raises as today; the function's shore is `plan`'s coast on the five maps; a shore room states `biome` `shore` and the name *Shore*; no forest row picks a shore room; the counts of §3 (780, 79/31/25), red first, their numbers written in the tests; `test_nothing_moves_when_a_neighbour_is_opened` and the committed-modules test green. `tests.test_room_fragments` `TestEveryMapsKeysHaveWords` reads `shore`. *(Rev 3, 2026-12-25: two modules more. `tests/test_grid_map.py` read `COAST_NAMES` and held one `biome` to a map, and `tests/test_seeding.py` held 4115 at 125 rows, now 121. The lake is asked of the function itself: `plan` raises for a cell beside a lake before it reads a key, so a test of `plan` could not see FIM1.)*
- **Red before green:** the shore room states `forest`; the counts are 829 and 82/36/27.
- **Mutations (FIM1–FIM5):** a lake counts as sea; `block_rooms` reads the cell's biome; `source` writes the cell's biome on a shore room; `plan` lays the cell's key's rows alone; the key is asked only for the cell's own rooms.
- **In-game check:** none of its own; a spawn at home is FI-T5's.
- **Commit:** `feat(atlas): a room's key by its own step into the sea; the maps written again (SH1, SH2, FID2)`
- **Shipped (Rev 3):** `db17af5` on `feature/shore`, tree `0f6c0d6`, parent `ce66bd7`. **STOPP 0** (Adam, 2026-12-25, as recommended): `room_keys` is asked in bulk and gives None for water, and the plan carries each room's key, from which the module takes both `biome` and the name (*rejected:* the module reading `coast`, which would decide what a shore is in two places); a den's range still reaches onto the shore, 16 rooms of it, since SH4 takes the animals' homes from the shore and says nothing of where they walk (*rejected:* a range cut at the shore, a rule nobody asked for); the figures in `world/room_resources.py`'s comments go with the maps, its rows untouched; and the lake is asked of the function. **The counts** are §3's: 780 nodes, 79 warrens, 31 deer rooms and 25 dens, and no spring more than ten steps away; 4115 holds 121 nodes in 109 rooms and its creatures as before. Two warrens are lost to an earlier row where three were, both to the deer: (8, 10) of 4116 and (5, 6) of 4257. **Red before green:** `room_keys` did not exist, the counts were the old ones and 152 rooms stated `forest`. 1,118 tests, `OK`, in three runs: the modules named here, the others that read the maps and every test that walks the source. **Mutants,** in a worktree: FIM1 3, FIM2 12, FIM3 3, FIM4 2, FIM5 5, all killed; FIM1 was foretold at 2 and FIM5 at 3. Fifteen older mutants of the same rules (LSM4–LSM8, LSM17–LSM21, RDM5–RDM9) were run again and killed; LSM13, LSM14, LSM23 and LSM24 still match and were not run. The whole suite and a spawn are FI-T5's. **Until FI-T4** a database that holds the old rooms is neither spawned nor seeded: the seed would lay the 83 new rows beside the 132 that are gone.

### Task FI-T3 — The salt
- **Goal:** at the shore `drink`, `drink sea` and `refill` say the sea is salt (SH6, FID5).
- **Dependencies:** FI-T2.
- **Approach:** `world/water.py`: the line, the sea's words and one function; the two commands call it where they now refuse.
- **Testing:** `tests/test_water.py` and the commands' modules: in a room stating `coast` with no source each of the three is told the line and nothing changes; with a spring in the same room bare `drink` drinks; `drink sea` in a forest room answers as before; a mistyped word at the shore answers as before.
- **Red before green:** *Drink from what?* at the shore.
- **Mutations (FIM6–FIM8):** salt asked before the source; the sea's words not read; `refill` keeps its old line. *(Rev 4, 2026-12-25: and FIM48, the sea answers before the thing the word finds. FIM6 is made in `salt_line`, not in `drink`: the function asks for the source itself, so the order swapped in the command would change nothing.)*
- **In-game check:** FI-T5.
- **Commit:** `feat(water): the sea is salt, and says so (SH6, FID5)`
- **Shipped (Rev 4):** `a3b04de` on `feature/shore`, tree `c2c46da`, parent `db17af5`. **STOPP 0** (Adam, 2026-12-25, as recommended): a word for the sea that also finds a thing means the thing, so `drink water` with a waterskin drinks from it at the shore as anywhere (*rejected:* the sea first, which would refuse a thirsty player with a full skin a word that works everywhere else); `salt_line(room)` in `world/water.py` gives the line or None, and `drink` searches quietly only for one of the sea's words in a room that has the line (*rejected:* a quiet search for every word, more than the task asks); and a fourth mutant for the first of these. **Two things that follow from FID5:** `drink sea` beside a spring on the shore finds no sea, since the source silences the salt, and no spring stands there today; and `refill` with no vessel named says the salt too, since the source is asked before the vessel. **Red before green:** seven of the thirteen new tests, on *Drink from what?*, *Could not find 'sea'.*, *There is no water source here to refill from.* and a function that did not exist; the other six hold what does not change and were green from the start. 1,287 tests, `OK`, in three runs of 36 modules: `tests.test_water`, every module that uses the two commands' modules or `world/water.py`, and every test that walks the source. **Mutants,** in a worktree each: FIM6 2, FIM7 1, FIM8 1, FIM48 1, all killed, each as foretold. Seventeen older mutants aim at the same files; they still match and were not run. The whole suite and the reading in the game are FI-T5's.

### Task FI-T4 — What the shore no longer holds
- **Goal:** the seed names, and on an explicit flag removes, a seeded node whose row is gone and a creature whose home no longer names its species (FID3).
- **Dependencies:** FI-T3.
- **Approach:** `world/seeding.py`, one pass beside `_clear_rooms`, its counts in the receipt; the flag's name and how a Developer calls it set at STOPP 0. Deleting on the home database is Adam's word (`CLAUDE.md`).
- **Testing:** `tests/test_seeding.py`: a node with no row is named and kept without the flag and deleted with it; a node with a row is never touched; a creature of a species the home names is kept; one it does not name is named, and deleted with the flag; an object with no seed tag is never touched; the counts are returned. *(Rev 5, 2026-12-25: a creature carries no seed tag, so for creatures "no seed tag" is read as a home off the map.)*
- **Red before green:** the pass does not exist.
- **Mutations (FIM9–FIM13):** it deletes without the flag; it deletes a node that has a row; it deletes a creature the home names; it reports nothing; it touches an object with no seed tag. *(Rev 5, 2026-12-25: and FIM49, the settlement's nodes read as the map's, and FIM50, what is gone counted but not named.)*
- **In-game check:** FI-T5.
- **Commit:** `feat(seeding): name, and on the word remove, what a room no longer holds (FID3)`
- **Shipped (Rev 5):** `cdbcade` on `feature/shore`, tree `e830e75`, parent `a3b04de`. **STOPP 0** (Adam, 2026-12-25, as recommended): the flag is `seed_world(remove_gone=True)`, by name alone, called by a Developer with the runbook's `@py` line (*rejected:* a command of its own, much for what runs once a deploy; a function of its own, since FID3 has the counts in the seed's receipt); the receipt has a sixth key, `"gone": {"nodes", "creatures", "removed"}`, and the log one line an object, a warning when it is kept (*rejected:* the counts under `maps`, which counts maps and rooms); the pass is held to joined maps, as FID3's note says (*rejected:* the whole database, which would take a creature staff had spawned); and what is in use is deleted all the same, since `forage` is done in one step and a fight ends at its next beat with *What you were fighting is no longer here.* (*rejected:* sparing a creature in a fight, which needs a second run and has the seeder read the fight's code). The setup hook calls the seed without the word, so a start never deletes. **Order:** the pass runs after `_clear_rooms`, so the maps are spawned first; until then a room still names its old creatures. **Read at home, reading only:** 132 nodes without a row and 83 rows not laid, as §3 has it; 31 creatures at home in rooms named *Shore* (22 rabbits, 4 deer, 5 wolves), and 3 rabbits whose home is Limbo. How many creatures go is the dry run's to say. **Red before green:** 2 failures and 9 errors, the pass not there. 1,147 tests, `OK`, in four runs of 31 modules: `tests.test_seeding`, the modules that use the seed, every test that walks the source, and the fight's and the creatures' (that a fight ends when its target is deleted was `tests.test_fight_beat`'s already). **Mutants,** in a worktree each: FIM9 1, FIM10 5, FIM11 3, FIM12 2, FIM13 3, FIM49 5, FIM50 1, all killed by the tests named; FIM13 was foretold 4. Thirteen older mutants aim at the same file; they still match and were not run. The whole suite, the pass on the real maps and the time it takes are FI-T5's.

### Task FI-T5 — Reading the shore, the suite, the mutants, the protocol and the merge
- **Goal:** the shore read in the game at home, the branch merged without a tag (FID1).
- **Dependencies:** FI-T4.
- **Approach:** at home, on Adam's word: the five maps spawned with the server stopped (Alpha Runbook §7), the seed, the pass dry and then with the flag; a walk along the shore in two states of the day and of the weather, and Coast OQ-SH2's measure taken. The whole suite and FIM1–FIM13 in a worktree *(Rev 4, 2026-12-25: and FIM48; Rev 5: and FIM49 and FIM50. The pass is dry when `seed_world()` is called bare, which lays the 83 new nodes all the same, and deletes with `seed_world(remove_gone=True)`.)*. A protocol for Adam: the shore's words, `drink`, `drink sea` and `refill` at the sea, a spring inland unchanged, the old nodes gone. Adam merges.
- **Commit:** none of its own beyond the mutant specs; the *Shipped* lines on `main`.
- **Shipped (Rev 6):** merged as `e21a7ae` by PR #56 with a merge commit (parents `1ac6c54` and `cdbcade`), tree `bc1f19c`, the tree `git merge-tree --write-tree` gave before the PR; no tag (FID1). **STOPP 0** (Adam, 2026-12-25, as recommended): the home database is copied before the spawn, since a deleted node or animal has no other way back; the spawn, the seeds and the deletion are rehearsed first on a copy in a worktree, so that the count is known before anything is deleted; the seeds at home are typed as `@py` in the game, the order the box will use (*rejected:* the deletion without a dry run; the seed in `evennia shell` at home; the merge before the spawn). **The whole suite,** in a worktree: `Found 5603 test(s)`, `Ran 5603 tests in 923.280s`, `OK (skipped=1)`, with the mutants and a spawn running beside it; the two modules that read documents, `tests.test_dev_board` and `tests.test_due`, run again on the merge's tree, 54, `OK`. **Mutants,** in worktrees: FIM1–FIM13, FIM48, FIM49 and FIM50, 16 of 16 killed, each by the tests named, with the counts of the *Shipped* lines above. **At home:** the spawn 402 s, the server down 6 min 59 s; 152 rooms named *Shore* and 2,224 *Forest*, no object added or lost. The bare seed: nodes `created 83, skipped 708`, maps `joined 6, cleared 50, stranded 0`, `gone` 132 nodes and 35 creatures, nothing removed. With `remove_gone=True`: `removed 167`. The bare seed again: 0 throughout, `skipped 791`. **The 35:** 22 rabbits, 5 wolves and 4 roe deer at home on the shore, and inland two rabbits of the roe deer's change, (8, 10) of 4116, and two roe deer whose rooms became dens, (19, 12) of 4114 and (3, 6) of 4116. What went is, object for object, what the warnings named, and the 780 nodes left are the 780 rows of the five modules, so the database holds the nodes a fresh world would; a body and six foods on the shore were not touched. On the copy every one of the grid's 2,388 rooms equalled its prototype in name, key, coast, refused steps and creatures. **The protocol** (Adam, at home): row 20 of `knagoz_4115` from (4, 20) to (10, 20) at night in clear weather and with the morning pinned in fog, the rain falling by itself between them; the salt line at `drink`, `drink sea` and `refill` in (6, 20), whose spring is gone; the spring one step south, in (6, 19), drunk from and a waterskin filled there; the waterskin drunk from at the sea by `drink water` and refused at `refill`. Every answer as foretold. **OQ-SH2's measure** is at OQ-FI2 (§12). **Found reading:** in (7, 20) a morning line of long shadows stood beside a line of thick fog; `forest` has such lines too, so it is BACKLOG's *A time of day's line may speak of light the weather has taken*, and no word was changed. **Older mutants:** 52 aim at the files this branch changed (14 at `tools/atlas_maps.py`, 13 each at `world/seeding.py` and `commands/consumption_commands.py`, 5 at `world/room_resources.py`, 3 each at `world/room_fragments.py` and `world/water.py`, 1 at `commands/foraging_commands.py`); each still matches once, and all but FI-T2's fifteen were not run.

---

## 8. Component FIC2 — The fish (`feature/fishing`)

### Task FI-T6 — The skill
- **Goal:** `fishing` exists, on POW+CON, for every character (FD5, FID10).
- **Dependencies:** FI-T5.
- **Approach:** `world/chargen.py`'s row and ladder; `backfill_fishing` in `world/character_migrations.py` and where `backfill_hunting` is run; `improvable_skills` waits for its call site (FI-T15) — the set and its holder test change in that commit. *(Rev 7, 2026-12-25: the ladder and the trait's table are `world/skill_base.py`'s, and creation reads the table in `typeclasses/characters.py`. No code runs a backfill: each is typed once with `py`.)*
- **Testing:** `tests/test_chargen.py`, `tests/test_combat_skill_migration.py` (or the module that tests `backfill_hunting`, found at STOPP 0): a new character has `fishing` at POW+CON; an old one gains it once; a second run changes nothing.
- **Mutations (FIM14–FIM16):** the pair is INT+CON; the backfill skips a character; a second backfill writes again.
- **Commit:** `feat(skills): fishing, on POW+CON, and its backfill (FD5, FID10)`
- **Shipped (Rev 7):** `1228bc9` on `feature/fishing`, tree `e8710c3`, parent `7dbaf5e`. **STOPP 0** (Adam, 2026-12-25, as recommended): **the six words**, *empty-handed · hopeful · patient · watchful · canny · water-wise* (*rejected:* trades, since Hunting's and Healing's ladders end in one); **a table of its own**, `skill_base.FISHING_TRAITS`, as First Aid has (*rejected:* a row in `COMBAT_SKILL_TRAITS`, which is what combat reads); **the pair's row beside `hunting`'s**, so the menu and `help chargen` name the two together and HLM20's lines still match; **one `_backfill_skill`** that `backfill_first_aid` and `backfill_fishing` share (*rejected:* a copy, which HLM12 would match twice); **run by hand** (*rejected:* at the server's start, code run for ever for what happens once). POW+CON is Survival's pair in the core book (pages 20 and 37 of the PDF). **Red before green:** fourteen of the fifteen new tests in `tests/test_fishing_skill.py`, the fifteenth holding that Fishing is no combat skill; and the lists of skills in `test_chargen`, `test_chargen_menu`, `test_combat_styles`, `test_skill_base` and `test_skill_ladders`. 2,180 tests in 74 modules, `OK`: the modules that read a skill, and every test that walks the source. **Mutants,** in worktrees: FIM14 11, FIM15 1, FIM16 5, all killed, each as foretold; HLM11 11, HLM12 4, HLM13 17 and HLM20 3 run again and killed, HLM13's lines following creation's third table. **At home** (Adam, 2026-12-25): after a `reload`, `backfill_fishing()` changed twelve, every character in the database, and a second run none; `sheet` on `adam` reads *Fishing 20% (hopeful)*, and `progress` *(not yet trainable)*, which stays until FI-T15. The whole suite is FI-T17's.

### Task FI-T7 — The species and the draw
- **Goal:** the eight species of FD4 as data, and the draw that picks one and makes its numbers (FID7).
- **Dependencies:** FI-T6.
- **Approach:** `world/fish_data.py` (pure data) and `world/fishing.py` (eligibility, the draw, the bite modifier, length, weight, SIZ). Numbers at STOPP 0; the SIZ ladder read against the core book's page if Adam gives one (OQ-FI1).
- **Testing:** a new `tests/test_fishing_draw.py`: the season gates; the floor gates; the time, weather and bait move the modifier and never empty the pool; every season and every time has an eligible fish; a length in range; weight = factor × L³; the ladder's bounds; the kit's SIZ 2 is at most 0.5 kg.
- **Mutations (FIM17–FIM21):** the season is not a gate; the floor is not; the time is a gate; weight uses L²; the ladder is one step off. *(Rev 8, 2026-12-25: and FIM51, the draw ignores the abundance, which no mutant pressed.)*
- **Commit:** `feat(fishing): the shore's eight species and the draw (FD4, FID7)`
- **Shipped (Rev 8):** `c312a5c` on `feature/fishing`, tree `39bbd28`, parent `1228bc9`. **STOPP 0** (Adam, 2026-12-25, as recommended): **the doubling ladder kept** against the core book's 3.5 kg a point (FID7's note; *rejected:* the book's line, truer to it, on which the tackle rule reads the conger and little else); **the starting values** as abundance / floor / fight / stamina / worm — mackerel 6 / 0 / 20 / 1 / 0, garfish 5 / 0 / 20 / 1 / 0, cod 5 / 0 / 30 / 2 / +10, flounder 4 / 0 / 10 / 1 / +10, pollack 3 / 20 / 50 / 2 / 0, sea bass 2 / 40 / 40 / 3 / +10, grey mullet 2 / 50 / 40 / 2 / −10, conger 1 / 30 / 70 / 3 / 0 — with the fight in per cent on `flee_skill`'s scale, how it is read being FI-T16's; **the hour or the weather a species likes is +20**, the book's *Simple* (page 40 of the PDF), **and the wrong one 0** (*rejected:* −20, by which an angler at 20% lands about 8 bites in 100 on an autumn day and not 26, nearly the gate FID7 rejected); **a length by `random.triangular` with its mode at the shortest**, in whole centimetres (*rejected:* a curve of its own for each species, more numbers to balance with no sign they are needed): the middle cod is 1.3 kg and the middle conger 3.9. **Adam asked** before the commit why kilograms, when the game has only ENC: every food is ENC 0 (Q6), so ENC cannot tell a flounder from a conger, and the weight is a number behind the SIZ, the fill and the log; no player reads it yet, and what one reads is FI-T8's. **Built:** `world/fish_data.py`, pure data, and `world/fishing.py`, whose caller hands in the season, the time and the weather. Nothing calls it yet. **Red before green:** 24 of the 25 tests in `tests/test_fishing_draw.py` against empty functions; the last looks for words the world does not have, and fell to a misspelt one. With the worm the modifier runs from −10 to +30, and an angler with no skill has a fish in every season. 1,168 tests in 26 modules, `OK`: the task's own, the skill's, and every test that walks the source. **Mutants,** in a worktree: FIM17 5, FIM18 3, FIM19 5, FIM20 4, FIM21 4, FIM51 1, all killed, each as foretold. Not played: there is nothing to play until FI-T14. The whole suite is FI-T17's.

### Task FI-T8 — The fish
- **Goal:** a fish is `Fish(Food)` with its species' prototype, its numbers, its fill and its clock (FD3, FID11).
- **Dependencies:** FI-T7.
- **Approach:** `typeclasses/consumables.py` or a module of its own (STOPP 0); eight prototypes with `raw_fish`; one function in `world/fishing.py` that spawns a fish with its length, weight, SIZ, `damage`, fill band and `decay.start(obj, used=…)` before it moves; the registry's rows and the ledger's. *(Rev 8, 2026-12-25: the numbers come from `fishing.measure`. What a player reads of them is put at STOPP 0: Fishing FP9 shows centimetres and kilograms, which no text in the game does today; FI-T7's leaning is the size in words, and the numbers in the log.)*
- **Testing:** a new `tests/test_fish.py`; `tests.test_material_registry`, `tests.test_names_census`, `tests.test_food_clock`: a whole fish uses nothing, a bruised one a quarter of its fresh span, a torn one half; the fill follows the band; `eat` reads it as food.
- **Mutations (FIM22–FIM24):** `damage` is not read; the band is ignored; the clock starts after the move.
- **Commit:** `feat(fishing): a fish as food, on the clock (FD3, FID11)`

### Task FI-T9 — Dried and roast
- **Goal:** every fish dries on the rack and roasts at the fire (FID11).
- **Dependencies:** FI-T8.
- **Approach:** `dried_fish` and eight rows in `DRIED_FORMS`; `roast_fish` and its `RoastRecipe`; the ledger.
- **Testing:** `tests/test_drying.py`, `tests/test_drying_rack.py`, `tests/test_roast.py`: each species dries to `dried_fish` and roasts to `roast_fish`.
- **Mutations (FIM25–FIM26):** a species missing from `DRIED_FORMS`; the roast's tag not `raw_fish`.
- **Commit:** `feat(cooking): fish dried and roast (FID11)`

---

## 9. Component FIC3 — The grounds, the line and the bait

### Task FI-T10 — The ground
- **Goal:** `FishingGround` and its prototype (FD2, FID6).
- **Dependencies:** FI-T9.
- **Approach:** `typeclasses/resources.py`; the prototype `fishing_ground` with its words, put at STOPP 0. No row yet.
- **Testing:** a new `tests/test_fishing_ground.py`: the phrase reads the stock in words of water and no number; `forage` finds no ground; `harvest()` takes one; it regrows as a node does.
- **Mutations (FIM27–FIM28):** the base phrase is used; the ground has a `yield_prototype`.
- **Commit:** `feat(fishing): the fishing ground (FD2, FID6)`

### Task FI-T11 — The hand line
- **Goal:** a hand line, made by anyone from a bone and twine (FID8).
- **Dependencies:** FI-T10.
- **Approach:** `world/recipes.py` (`bonework`, rung 0, no tool); the prototype a `Tool` with its SIZ; the ledger. *(Rev 8, 2026-12-25: at SIZ 4, two kilos, about 85 congers in 100 are over the line, 35 cod, 22 sea bass, 15 pollack and 6 grey mullet, and none of the other three; drawn 40,000 times a species at FI-T7.)*
- **Testing:** `tests/test_recipe_sources.py` and a new module: everyone knows it; it takes one bone and one twine; it is a `Tool` that wears.
- **Mutations (FIM29–FIM30):** it needs a tool; it is not a `Tool`.
- **Commit:** `feat(fishing): a hand line of bone and twine (FID8)`

### Task FI-T12 — The log and the worms
- **Goal:** `rotting_log` gives `worms` to `forage` (FID8).
- **Dependencies:** FI-T11.
- **Approach:** two prototypes; the log's side, stock and words at STOPP 0; the registry and the ledger.
- **Testing:** `tests/test_forage_tools.py` or a new module: the log forages with no tool; worms are not `Food`.
- **Mutations (FIM31–FIM32):** the log asks for a tool; worms are food.
- **Commit:** `feat(fishing): worms from a rotting log (FID8)`

### Task FI-T13 — Two rows and the maps
- **Goal:** the grounds on the shore and the logs in the forest (SH4, FID6, FID8).
- **Dependencies:** FI-T12.
- **Approach:** `("fishing_ground", 4)` under `RESOURCES["shore"]`, the log's row under `forest`; the five modules written again in the same commit (RDD3).
- **Testing:** `tests/test_atlas_maps.py`: 52 grounds and their split (§3), red first; every other row's rooms unchanged; a row names a prototype that exists.
- **Commit:** `feat(atlas): fishing grounds on the shore, rotting logs in the forest (SH4, FID6, FID8)`

---

## 10. Component FIC4 — Fishing

### Task FI-T14 — `fish`
- **Goal:** `fish` at a ground waits and shows a sign (FID9).
- **Dependencies:** FI-T13.
- **Approach:** `commands/fishing_commands.py`; the beats in `world/fishing.py`; the sign's two wordings and their threshold at STOPP 0.
- **Testing:** a new `tests/test_fishing.py`: refused with a reason without a ground, a line or a worm; the slot taken; a move interrupts; a reload leaves nothing; a novice and a skilled angler read the same sign in two wordings.
- **Mutations (FIM33–FIM37):** no ground passes; no line passes; no worm passes; the slot is not taken; a move does not interrupt.
- **Commit:** `feat(fishing): fish, and the wait (FID9)`

### Task FI-T15 — `strike`
- **Goal:** a strike on a take hooks the fish (FID9, FQ2).
- **Dependencies:** FI-T14.
- **Approach:** the window, the bite test, the stock taken when hooked, the worm used; `fishing` joins `improvable_skills` with its first call.
- **Testing:** `tests/test_fishing.py`, `tests/test_improvement_engine.py`: in the window on a take the stock falls by one; on a nibble the worm is gone and the stock is not; late, the bait is spat; no line out, refused.
- **Mutations (FIM38–FIM41):** the stock taken at the landing; the worm kept on a nibble; the window not read; a late strike hooks.
- **Commit:** `feat(fishing): strike (FID9, FQ2)`

### Task FI-T16 — `reel`, `slack` and the catch
- **Goal:** the play, the landing, the log and the room's lines (FID9, FID12, FQ7, FQ8).
- **Dependencies:** FI-T15.
- **Approach:** the rounds by stamina; the line's test against SIZ; the fumble; the landing through FI-T8's function; the `gather` line; three room lines at most.
- **Testing:** `tests/test_fishing.py`, `tests/test_activity_sites.py`: reel on a rest gains; reel on a run over the line's SIZ parts it; slack on a run saves it; silence is slack; a fumble loses the line; an escaped fish leaves the stock as it was after the strike; a landed fish has `damage` and its log line has the four fields; a spent attempt logs `success=False`.
- **Mutations (FIM42–FIM47):** an escaped fish returned; a fumble keeps the line; reel on a run never tests; `damage` not written; the log's fields missing; no improvement attempt.
- **Commit:** `feat(fishing): reel, slack and the catch (FID9, FID12, FQ7, FQ8)`

---

## 11. Component FIC5 — The close

### Task FI-T17 — The suite, the mutants, the protocol, the merge and the tag
- **Goal:** `feature/fishing` merged and tagged.
- **Approach:** the whole suite and FIM14–FIM47 *(Rev 8, 2026-12-25: and FIM51)* in a worktree; a protocol for Adam from a new character to a roast fish, every line tried on a server first; Adam merges and tags.

### Task FI-T18 — The box
- **Goal:** `pw-alpha` runs the tag: the shore and the grounds, one spawn (SH7, FID1, FID3).
- **Approach:** Alpha Runbook §7's order for a running database: backup, stop, checkout, `evennia xyzgrid spawn`, start, the seed as a Developer, the pass dry (132 nodes, the animals of 21 rooms and RDD4's four rabbits, as counted then) and with the flag; readings before and after. *(Rev 7, 2026-12-25: and FI-T6's `backfill_fishing()`, once, after the start and before the first login, as Alpha Runbook §7 says of `backfill_first_aid()`: until then a character still in its creation menu is refused by `apply_allocation`. The runbook's line is FI-T19's.)* BACKLOG *The seed in `evennia shell`, with the server stopped* is read at its STOPP 0: if the alpha is open, its trigger fires here. On Adam's word.
- **Read at FI-T5 (Rev 6, 2026-12-25):** at home the pass found 132 nodes and 35 creatures, and the deletion held the game for about 90 s. The box's creatures are counted by its own dry run: its two deer rooms that became dens, and its four rabbits, are its own. The new rows of FI-T13 come with the same spawn, so `created` is more than 83 there.

### Task FI-T19 — The documents
- **Goal:** what the documents say of the shore and of fishing now: the Coast and Fishing notes, Biome Fragments, Water, the System Map, the ledger, the registry's rows, the runbook, BACKLOG, roadmap, HANDOFF, README, `docs/board.md`, Lessons and Testing Reference. Split at its STOPP 0 if it is too large for one commit, as FO-T14 was.

---

## 12. Open questions

- **OQ-FI1 — The SIZ ladder against the book.** FID7's ladder is anchored on the project's own animals. *Trigger:* FI-T7's STOPP 0; Adam gives the core book's page, if it has one. *(Rev 8, 2026-12-25: **answered.** Page 48 of the PDF, roughly 3.5 kg a point; the ladder stands beside it, FID7's note.)*
- **OQ-FI2 — Coast OQ-SH2, twenty variants along a band.** *Trigger:* FI-T5's walk. *(Rev 6, 2026-12-25: measured. As OQ-BF8 was, with `lines_for` and the real table in all 112 states of season, time and weather: 11.0% of a shore room's lines had stood in one of the three rooms before it, 0.52 a step at 4.75 lines a room, against `forest`'s 13%; chance with twenty is 14%. The same along the 15 rows and columns of four shore rooms or more as along the whole band, one walk of 208 rooms with 150 of the shore's in it, so a band one room deep repeats no more than a wood does. Twenty stand; Adam walked seven rooms in two states and asked no change. What is left is Coast OQ-SH2's second trigger, the alpha's first players.)*
- **OQ-FI3 — The rig.** FQ3 for slice 2: attribute or container, when there is a rod, a float and a sinker. *Trigger:* slice 2's decomposition.
- **OQ-FI4 — A fisherman's profession.** FD5 left it until fishing had a recipe; the hand line is one, but it is rung 0 and known to all, so no profession needs to grant it. *Trigger:* the first fishing recipe that is learned.
- **OQ-FI5 — A deploy before fishing's tag.** FID1's two spawns. *Trigger:* any deploy needed between FI-T5 and FI-T17.

---

## 13. Handed on

- Slice 2 of the Fishing note: depth, casts, sinkers, floats, the rod and the rig (OQ-FI3), FP4's *turns*, the journal, FP12's standing angler.
- The fishing kit's SIZ, with slice 2's rod: *SIZ 2 or less* is seven kilos by the core book and half a kilo on FID7's ladder, so the kit is weighed again there. *(Rev 8, 2026-12-25.)*
- Slice 3: nets, traps and weirs, FQ4, processing, the exclusives (FD7).
- The strand's finds and the shore's animals (OQ-SH3, OQ-SH4); lugworms there.
- A wind axis that would give the bass its weather: BACKLOG *Weather inertia, and Legend's four independent axes* is annotated.
- What a large fish weighs: BACKLOG *Ten parts of a wolf weigh nothing* is annotated.

---

## 14. Lesson candidates

1. **The seed lays and never takes away.** A row change on a running database leaves every object of the old row where it stood, and the receipt says nothing, since the room is still on the map. Count what the box keeps before a map's rows change (FID3; RDD4 saw it for four rabbits).
2. **A decision's *when* is not its *who*.** SH3 said the lines are chosen at the decomposition's STOPP 0, quoting BF-T2, which chose them at a task's; read what a decision was for before keeping its letter (FID4).

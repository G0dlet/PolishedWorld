# PolishedWorld — Combat Close-out Decomposition (Stage 5, row 14: CO)

> **Rev 2 · 2026-12-13** — docs only, on `main`: the status line, CO-T1's and CO-T2's *Shipped* lines, and OQ-CO3 and OQ-CO4 closed (§11). They are written late, at CO-T3's start, and not in each task's own turn as the character panel's were; BACKLOG and README unchanged. CO-T1's code is on `feature/combat-closeout` as `a09e1f5` and CO-T2's as `90a4d32`, not merged: `tools/check_seams.py` prints, for every symbol in the System Map's seam table, where the code uses it, and `tools/check_mermaid.mjs` says whether the map's Mermaid block parses; both report and neither gates. CO-T3 is next. From CO-T6 on, a code task's *Shipped* line is written in its own turn; CO-T3, CO-T4 and CO-T5 are documents and carry theirs in their own commit.
> **Rev 1 · 2026-12-13** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 37, `docs/PolishedWorld_Combat_Decomposition.md` Rev 43, BACKLOG Rev 163, roadmap Rev 109, `docs/system_designs/HANDOFF.md` Rev 33 and README Rev 150. Decomposes row 14 of Stage 5's slice map, the stage's close-out, from the row itself; it names nothing missing before it can be decomposed, so no design session came first (COD1) and the close-out has no locks of its own in the Combat Design. Seven choices are this document's, COD1–COD7, each taken by Adam on 2026-12-13, one at a time, on the recommendation given. Ten tasks (CO-T1–CO-T10) in five components: the System Map and a tool that reads it, the design notes, the calibration, the fight's module under its own name, and the close. Three of the components write code, on `feature/combat-closeout`: a development tool, one change to how a wolf meets a body it has fought, and a renaming that changes no behaviour. The row's fourth part, BACKLOG *Bank / post office* unblocked, was done at DL's close-out and is no task here; one thing the row does not name is taken, BACKLOG *`world/melee.py` is the fight, and its name says close combat*, whose Trigger is this close-out.
> **Canonical:** `docs/PolishedWorld_Combat_Closeout_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_Combat_Decomposition.md` §1–§2 (row 14, ST2, ST5); `docs/PolishedWorld_Combat_Design.md` §6 *For the decomposition* and §7 *Open after this session* (OQ-DR3, OQ-HL2, OQ-ML4, OQ-DR2, *The rates*); the open questions of the slices' own decompositions that wait for the alpha's data or a calibration (OQ-CE1, OQ-HE3, OQ-DR5, OQ-PJ5, OQ-CL1); BACKLOG *Runnable seam checker for the System Map*, *System Map describes the world as of Stage 4*, *`world/melee.py` is the fight, and its name says close combat*, *Bank / post office* and *When the closed alpha opens — now, or after Stage 5*; `docs/roadmap.md` (*Next*, Stage 5's *After the stage*, *The closed alpha*); `docs/PolishedWorld_System_Map.md` (the seam table and *How to keep it honest*); `tools/sim/README.md`; `docs/PolishedWorld_Character_Panel_Decomposition.md` (the form).
**Status:** **IN PROGRESS** (Rev 2). COD1–COD7 are locked; CO-T1 and CO-T2 are shipped on `feature/combat-closeout` (`a09e1f5`, `90a4d32`), not merged; CO-T3 is next.
**Feature branch:** `feature/combat-closeout` — one branch, one merge (ST2; COD7). Create it with `git switch -c feature/combat-closeout --no-track origin/main`, when CO-T1 writes code. The documentation tasks (CO-T3, CO-T4, CO-T5, CO-T10) go on `main`.
**Rough scope:** ten tasks, of which four write code (CO-T1, CO-T2, CO-T6, CO-T7), four write documents (CO-T3, CO-T4, CO-T5, CO-T10) and two are the suite, the protocol and the merge (CO-T8, CO-T9). CO-T4 and CO-T10 are split in two at their STOPP 0 if they prove too heavy for one chat (Adam, 2026-12-09: rather split than too heavy) — count ten to twelve. About eighteen to twenty-two hours: four sessions at 5 h/week. Two new files in `tools/` and one test file; a change in `world/creature_turn.py` or in a prototype's or a constant's value (CO-T6 chooses); `world/melee.py` and `commands/melee_commands.py` under new names with every importer following. No new command, no new rule of the book, no new item.
**Philosophy:** skynda långsamt — the tool before the map it reads; the register before the one value that is changed; a value changed with the probe run before and the game played after; the renaming last, when nothing else waits to be written against the old name.
**Labels:** CO (the close-out), COD (this document's choices, §2), CO-T (tasks), COM (mutations), OQ-CO (open questions, from OQ-CO1). The components are XC1–XC5. `git grep -n -I -E 'CO-T[0-9]|COD[0-9]|COM[0-9]|OQ-CO[0-9]|\bXC[0-9]+\b'` gave no line at `9a063ba`, before they were used. The earlier slices' rule for a component's prefix — the slice's first letter and C — gives `CC`, which is Character Creation's; the second letter, CL's way out, gives `OC`, which is the opposed test's locks in the Combat Design (OC1–OC3).

---

## 1. What the close-out is

Fourteen rows were drawn on 2026-11-14 and thirteen of them built something a player meets. The fourteenth builds nothing new to meet. It reads what the thirteen left behind and puts four things in order before Stage 6 and the hunting decomposition read the fight: the map that says which module leans on which, the design notes that still say *Stage 5 will decide* about things Stage 5 has decided, the values that were starting values when they were written, and a module whose name stopped being true when the shot moved in.

**What is done by it:** the System Map can be checked by a program and not only by a careful reader (COD6); every design note that names Stage 5 says what Stage 5 did (CO-T4); every calibration constant and every question that waits for players stands in one table with the line of the log that will answer it (COD4); the wolf, the one question Adam has answered before the alpha has, is changed (COD4, CO-T6); and the fight is in `world/fight.py` (COD5).

**What a player notices:** one thing, how a wolf meets a body it has fought before (CO-T6). Everything else is for whoever reads or changes the code.

**What is not done:** any other value changed (COD4) — the Hero Point rate, the wear, the clocks, the den's wait, First Aid's +0 and the rest wait for the alpha's data, each with its reader named; the fight's module split (COD5); a gate in the suite that reads the System Map's table (COD6); the bank or the post office, which the row only unblocks; reconciling `hunt`, which is the hunting decomposition's, after this (roadmap, *After the stage*); the alpha's question, which is Adam's and does not hang on this document.

---

## 2. The source, and seven choices this document makes

**The source, in a line each.** Row 14 carries four things — the calibration pass; the design notes annotated (Combat Design §6); the System Map and BACKLOG *Runnable seam checker for the System Map*; BACKLOG *Bank / post office* unblocked — depends on *all*, and names nothing missing. ST5 placed the seam checker here: a development tool with no dependency on combat, its trigger answered by placing it. Combat Design §6 names the calibration constants and the design notes whose lines name Stage 5, and says of the notes that they *are not annotated in this revision*. BACKLOG *Runnable seam checker* says what the tool reports — call sites and subclasses by AST, and the symbol as a string inside `getattr(...)` — that it reports and does not gate, and that it should parse the map's Mermaid block with the real parser; it turns down a unit test that parses the table.

**Two things the row says otherwise than the repository.** *Bank / post office unblocked* is done: DL's close-out annotated the entry (*the block is gone*) and the Coin Decomposition says so (*the slice map's row 14's task done here*). And the row does not name BACKLOG *`world/melee.py` is the fight, and its name says close combat*, written at PJ's decomposition with this close-out as its Trigger.

**This document's choices.** Each was laid before Adam with what was read, what it costs and what was turned down, and taken as recommended.

- **COD1 — The row is the source; no design session comes first.** The choices are taken here, one at a time, as CL's were. *Why:* the close-out builds no new rule; the calibration changes values of constants that have names, and each value is chosen in its task with the model beside it. If a calibration choice turns out to be a rule and not a value, it is locked in the Combat Design in the commit that makes it, or goes to BACKLOG. *Rejected:* a design session with locks in the Combat Design and the decomposition in a chat of its own, as HL, ML, DR and PJ had — a chat more, worth it only if the calibration were meant to change rules from the start.
- **COD2 — Names and labels.** This document, beside the Combat Design and the Combat Decomposition; `feature/combat-closeout`, made when the first task writes code; CO, COD, CO-T, COM, OQ-CO1 and on; the components XC1–XC5; the commit `docs: decompose the close-out (Stage 5 row 14)`. *Rejected:* `PolishedWorld_Stage5_Closeout_Decomposition.md` — no document carries a stage's number in its name, and the stage is *Combat* in the roadmap and in both sibling documents; and new sections in the Combat Decomposition instead of a document — ST2 gives every row of the map a decomposition of its own, and that file is 468 lines under 42 Rev lines.
- **COD3 — Five components, in this order.** XC1, the map and its tool: the seam checker, then the System Map read against it. XC2, the design notes. XC3, the calibration. XC4, the fight's module under its own name. XC5, the close. *Why the tool first:* it then checks what follows; a later change that touches a seam is tried with the program and not by eye. *Why the calibration before the renaming:* the values are changed in `world/melee.py` and its neighbours before the file moves, so the renaming is a move and nothing else, and the tool can show that it left the map true. *Rejected:* the calibration first, as what players notice and what lies nearest the alpha's question — it asks most of Adam's time at the keyboard, and the tool and the notes are small and do not wait for it; and the renaming first, so that everything after cites the new name — the calibration's patches and every anchor would then be written against a file just moved, before the tool that can check the move exists.
- **COD4 — The calibration pass is a register, and one decision.** (1) A table in this document (CO-T5) of every calibration constant and every waiting question: its value, its file and line, what it asks, and which line of the activity log or which view of the report answers it. (2) Three piles. *Decided now:* the wolf (Combat Design OQ-DR3). *Waiting for the alpha, with its reader named:* OQ-HE3, OQ-DR5, OQ-PJ5, OQ-HL2, OQ-ML4, OQ-DR2, OQ-CL1 and the rates. *Handed on:* OQ-CE1, the rabbit's SIZ, to the hunting decomposition. (3) The wolf's task begins with a STOPP 0 of its own, the probe run and the levers laid out (OQ-CO1). *Why the wolf alone:* Adam has said what he thinks (DR-T26, 2026-12-08: *I think the wolf is too strong*), the finding is concrete — the time to react, for a body the wolf has fought — and there is data: two protocols with a death each (DR-T26, CL-T11a), the models and `tools/sim/probe_dr1.py` on the game's own code. *Rejected:* setting every value by the models now — `tools/sim/README.md` says itself that a model without a probe is a guess with a method, and changing the Hero Point rate or the wear with no player is guessing twice; and the register alone, the wolf waiting for the alpha — the question would stand open though it has an answer, and the first cohort would pay for it. *Adam's to move:* OQ-HL2 (First Aid at about 21 %, 11 % on oneself) stays in the waiting pile, since BACKLOG *Free Skill Points* may close it too.
- **COD5 — The fight's module gets its name, and is not split.** `world/melee.py` becomes `world/fight.py` and `commands/melee_commands.py` becomes `commands/fight_commands.py`; the documents have said *the fight* of the module throughout. Nothing else changes: no function moves, no behaviour, so no mutation run. It is delivered as a script that tries the count of its matches for every rule before it writes anything, with the whole suite once after it. The test files' names and the names in `ndb` are the task's STOPP 0 (OQ-CO2). The finished documents keep their words; the living ones take the new name with a dated note (CO-T10). *Why now:* no branch is open, and the next piece of work is the hunting decomposition, which reads and cites this module line by line; every anchor written after this would otherwise be an anchor to a name that is to go. *Rejected:* leaving it, with a new Trigger — the move grows dearer with every document that cites the old name, and the hunting decomposition is such a document; and the renaming with a split, the lines and the fumble tables in modules of their own — a split changes import paths and the census in ways that want choices and mutants of their own, and stays in BACKLOG under the new name.
- **COD6 — Two small tools that report and never gate.** (1) `tools/check_seams.py`, on the standard library's `ast` alone, importing nothing of the game, so that it runs in any shell with Python 3.10 and without the game's environment. It reads the seam table's *Symbol* and *Defined in* columns and prints, for each symbol, its call sites, its subclasses and its appearances as a string in `getattr(...)`, with file and line. The comparison against *Consumers* is made by eye, as the BACKLOG entry has it. (2) `tools/check_mermaid.mjs`, `mermaid.parse()` under jsdom on the map's block. The packages are not added to the repository: the script installs pinned versions in a temporary directory, and says plainly when Node or the network is missing. (3) The finder has tests, short source strings fed to it — a call, a subclass, a `getattr` string, and a comment that must not count — because the fault of such a tool is to find too little in silence, which is the fault it is built to remove. *Rejected:* growing the census tests to the whole table, in the form the Hero Points row has — a gate for every row, red at a cosmetic edit, which the entry turns down; the census tests that exist stay; and leaving the Mermaid half out and trusting GitHub to draw the diagram — a broken diagram is then found after the push, and the map changes at every slice's close-out.
- **COD7 — Ten tasks, in the order of §6–§10; one branch and one merge for the code.** *Why the register before the wolf (CO-T5, CO-T6):* the register reads every constant once, and the wolf's STOPP 0 points at rows that already stand. *Why the map is read before the renaming (CO-T3, CO-T7):* the map's anchors to `world/melee.py` are moved at CO-T10, and the tool then shows that the move left every row true — its first real trial. *Rejected:* a merge for each of the three components that write code — three runs of the whole suite and three tags for what ST2 counts as one row; and the register written into this document's Rev 1 — each of its rows is a sentence about the code, to be tried in the code before it stands (lesson 745), which is a task's work and not a plan's.

---

## 3. Verified source anchors (read 2026-12-13, `main` at `9a063ba`)

**The map.** `docs/PolishedWorld_System_Map.md`, 330 lines, Rev 16: five sections — *What this is (and what it is not)*, *How to keep it honest (grep-verifiable)*, *The map*, *Load-bearing seams*, *Known gaps / dangling edges* — and one ```` ```mermaid ```` block. The seam table has five columns, `Seam | Symbol | Defined in | Consumers (grep target) | Contract`, and 28 rows. *How to keep it honest* gives a `grep -rn` and asks that a row be mended in the commit that makes it untrue. The file names `timed_actions`, `seeding` and `chargen`; it does not contain `skill_xp`, the first of the four systems BACKLOG *System Map describes the world as of Stage 4* says it lacks.

**The tools.** `tools/` holds `mutate.py` (307 lines), `mutants/` (a `.toml` for a task) and `sim/`: `wolf_sim.py` (324), `party.py` (70), `probe_dr1.py` (337), `archer_sim.py` (294), `probe_pj_stack.py` (88), `probe_pj_edge.py` (593), `probe_pj_shield.py` (252) and a `README.md`, which says that nothing in `world/`, `typeclasses/`, `commands/`, `server/` or `web/` imports them, that the suite's discovery never finds them, that where a model and a probe disagree the probe is right, and that `probe_dr1.py` patches private names of `world/melee.py` and is mended only when someone wants its figures again. The repository has no `package.json`. `world/`, `commands/` and `typeclasses/` hold 125 `getattr(` between them.

**The constants.** `world/melee.py`: `ROUND_SECONDS = 5` (`:828`), `INITIATIVE_TOP = 30` (`:2597`), `AIM_CEILING = 3` (`:2636`). `world/creature_turn.py`: `HOME_WAIT = 300` (`:145`), `WARNING_WAIT = 5` (`:198`). `world/gear.py`: `WEAPON_WEAR_PER_USE = 1` (`:632`). `world/hero_points.py`: `START = 2` (`:32`), `CAP = 4` (`:36`), `GAME_SECONDS_PER_POINT = 24 * 3600` (`:41`). `world/survival_ticker.py`: `STARVE_TICKS_PER_POINT = 2` (`:38`). `world/wounds.py`: `MINUTE = 60` (`:126`), `VITAL_ROUND_SECONDS = 5` (`:130`), `TREATMENT_RECHECK_SECONDS = 5` (`:136`). `world/healing.py`: `FASTEST_HOURS = 12` (`:55`), `SPEED_FACTOR = 12` (`:61`). `world/creature_wounds.py`: `ROUND_SECONDS_AT_ZERO = 5` (`:116`), `ACTION_SECONDS_AT_ZERO = 2.5` (`:117`). `world/seed_data.py`: `"spawn_wait": 21600` (`:254`), the den's six hours. The list is what a search for upper-case assignments of a number gave in these files; CO-T5 reads each file whole and the list is not the register.

**The wolf.** `world/prototypes.py`, `WOLF` (`:520`): `siz` 10, `con` 14, `natural_ap` 2, `evade` 55, `combat_actions` 2, `strike_rank` 12, `athletics` 80, `leaps`, `temper`, a bite at 60 for 1D8 and a claw at 30 for 1D3, `tactics` *aggressive*. `world/creature_turn.py`, 959 lines: `warn` (`:609`) holds the slot for `WARNING_WAIT`; `_met` (`:658`) answers whether the creature has fought the body since the server started, from a list in `ndb` that `_remember` (`:663`) keeps and `_engage` (`:674`) adds to when a fight begins; `_look_about` (`:482`) has a creature with a temper warn the prey it chooses, or engage it at once, with no warning, when the prey attacks it or `_met` answers yes (`:511`). That branch is what Combat Design OQ-DR3's Rev 29 note describes: whoever goes back for their body meets the wolf unwarned.

**The fight's name.** `world/melee.py`, 3 774 lines, and `commands/melee_commands.py`, 665. Forty-one files `tests/test_melee_*.py`. `melee` stands on 1 610 lines of 82 Python files and in 21 Markdown files; 176 lines are imports (`git grep -I -E '^\s*(from|import) .*melee' -- '*.py'`) and 73 strings name `world.melee` or `commands.melee` as a patch's target. `tests/test_melee_census.py` (267 lines) reads the two files by name (`FIGHT`, `:74`) and an import by its alias (`:169`). Three names in `ndb` carry the word: `melee`, `melee_hold_until` and `melee_loaded` (`_LOADED`, `world/melee.py:3086`); each lives in memory alone, so no stored data is moved. `world/fight.py` and `commands/fight_commands.py` do not exist; `combat` is taken by `world/combat_styles.py`.

**The notes.** Nineteen of `docs/system_designs/*_Design.md` have lines that name Stage 5, counted outside their Rev lines: Projectile 23, Foraging 10, Comfort 9, Rest 9, Homunculus 8, Housing 8, Names 6, Hunting 5, Light 5, Pottery 4, Cooking 3, Farming 3, Rendering 3, Fishing 2, Forest 2, Newcomer 2, Temperature 2, Atlas 1, Storage 1 — 106 lines. Eight were revised in a commit of one of Stage 5's slices (Names, Hunting, Temperature, Fishing, Comfort, Housing, Projectile, Pottery); eleven were not, with 47 of the lines: Foraging, Rest, Homunculus, Light, Cooking, Farming, Rendering, Forest, Newcomer, Atlas and Storage.

**The questions.** In Combat Design §7: *The rates*, OQ-HL2, OQ-ML4, OQ-DR2 and OQ-DR3, the last naming *the close-out's calibration*. In the slices' decompositions, found by reading every open question's *Closes at* for the alpha, a calibration or the close-out: OQ-CE1 (Creatures), OQ-HE3 (Hero Points), OQ-DR5 (Dangerous Rooms), OQ-PJ5 (Projectiles) and OQ-CL1 (Character Panel).

---

## 4. What was run

**The catalogue loop,** 76/0 before this document and 77/0 with it.

**The labels' search** (§ *Labels*), no line.

**BACKLOG's search** (lesson 699), in a short `python3` over the entries and not with `grep -o` (lesson 468): every entry that is not DONE and names OQ-DR3, a calibration, the seam checker, the System Map, `melee.py`, row 14, Stage 5's close-out, *Free Skill Points*, or the wolf as *too strong* — sixteen. Five are this close-out's and are annotated (BACKLOG Rev 163); the eleven others were read at the lines that matched and left.

**The counts of §3,** each by the command beside it or by a `python3` over the files, in a clone of `origin/main` of its own; nothing was fetched or written in the working clone (lesson 719).

**Node,** `v22` in the work machine's session shell and in the cloud sandbox; `npm view` on 2026-12-13 gave `mermaid` 12.4.1 and `jsdom` 31.3.0. Nothing was installed, and no model or probe was run: CO-T6 runs them.

---

## 5. Dependency graph

```
XC1  T1 ─> T3      T2 ─> T3
XC2  T4 (none)
XC3  T5 ─> T6
XC4  T6 ─> T7
XC5  T7 ─> T8 ─> T9 ─> T10      T3, T4, T5 ─> T10
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): CO-T1 COM1–COM8, CO-T6 COM9–COM16. CO-T2's script is tried by hand against a block that is broken on purpose; CO-T7 changes no behaviour and has no mutants.

**Between CO-T1 and CO-T9 the tools stand on the branch alone,** and CO-T3 runs them from it against `main`'s map. **Between CO-T3 and CO-T10 the map names `world/melee.py`,** truly until CO-T7 is merged. Nothing is merged before CO-T9.

**The names below are proposals** — the tools' options, the register's columns, the commit subjects. Each is taken at its task's STOPP 0. **Each task's *In-game check* says what is done and what is seen;** only CO-T6 and CO-T8 have one a player could notice.

---

## 6. Component XC1 — The map and its tool

### Task CO-T1 — The seam checker
- **Goal:** a program prints, for every symbol in the System Map's seam table, where the code really uses it (COD6 (1), (3)).
- **Dependencies:** none.
- **Approach:** `tools/check_seams.py`, standard library only. It reads the map, takes each row's *Symbol* and *Defined in* from their backticks, walks `world/`, `commands/`, `typeclasses/`, `server/` and `web/` with `ast`, and prints three lists for each symbol: calls and attribute reads of the name, classes that subclass it, and string constants equal to it inside a `getattr(...)`. A symbol it cannot find anywhere is said so, loudly, and is not an error. It always ends with status 0 unless the map itself cannot be read. STOPP 0 takes: how a row with several symbols or none is read, with the 28 rows laid out; whether a method is matched by its bare name or with its class; whether `hasattr(...)` and `setattr(...)` are swept as `getattr(...)` is; and where the tests stand — in `tests/`, where the suite finds them, or beside the tool (OQ-CO3). The branch is made here.
- **Testing:** source strings fed to the finder — a call; a call through an alias of the import; a subclass; the name as a `getattr` string; the name in a comment and in a docstring, neither counted; a name that is a prefix of another; a file that does not parse, reported and passed over; a table row with two symbols; the real map, every row giving a symbol.
- **Red before green:** the finder does not exist.
- **Mutations (COM1–COM8):** comments counted; the `getattr` sweep left out; subclasses left out; a prefix matched as the name; a file that does not parse ending the run; only `world/` walked; a symbol with no hit left out of the report; the *Consumers* column read as the symbol.
- **In-game check:** none. The tool run on `main`'s map, its report kept for CO-T3.
- **Commit:** `feat(tools): a seam checker for the System Map (COD6)`
- **Shipped (Rev 2):** `a09e1f5` on `feature/combat-closeout`, tree `fd92e46`, parent `c5aa26a`; the branch was made here, and a `git am` on a fresh clone gave the same tree. **Choices at STOPP 0** (Adam, 2026-12-13, each as recommended): **(1)** every backticked word in *Symbol* is a symbol, and the columns are found by their headers; **(2)** a module's symbol is followed through the imports; a method or an attribute is matched by its bare name and printed with its receiver, grouped by receiver; `getattr`, `hasattr` and `setattr` are swept alike; **(3)** the tests stand in `tests/`, plain `unittest` that imports nothing of the game, run by the suite and by `python3 -m unittest tests.test_check_seams` alone (OQ-CO3). **Found in the first run on the map:** a name a function binds itself was counted as a use — the local `damage` in `world/wounds.py`, the parameter `strike` in `_write` — so such a name is never the symbol now, and a test holds it. **Tests:** `tests/test_check_seams.py`, 29, green under Python 3.10 with `unittest` in the work machine's session shell and with `evennia test` (Evennia 6.1.0) in the sandbox; no census in `tests/` reads `tests/` or `tools/`. **Mutations:** `tools/mutants/co_t1.toml`, COM1–COM8, each killed by the tests it predicted; COM8 failed 9 where the file guessed about 10. **The report,** run on `main`'s map at `c5aa26a` (Rev 16) and kept for CO-T3: 28 rows, 122 symbols, 130 files parsed. Six symbols have no use found, each read in the source: `CRAFT_RECIPE_MODULES` (only its definition, in `server/conf/settings.py`; Evennia's crafting contrib reads the setting), `is_hurt` and `hit_points_of` (only defined), `start_distance` (only as a string), `locations` (only as a dict's key) and `CoinPile` (only as a path in a string). And *How to keep it honest* names `world/crafting_base.py:314` for the `getattr` that reaches `attempt_skill_improvement`; it stands at `:422` today.

### Task CO-T2 — The diagram's parser
- **Goal:** a program says whether the System Map's Mermaid block parses (COD6 (2)).
- **Dependencies:** none.
- **Approach:** `tools/check_mermaid.mjs`: the block cut from the file, `mermaid.parse()` under jsdom. STOPP 0 takes the versions pinned, where the packages are put (a temporary directory, removed after), which machine the script is run on, and what it says and returns when Node, the network or a package is missing (OQ-CO4). `tools/README.md`, or a section in `tools/sim/README.md`, says how each of the two tools is run; which, at STOPP 0.
- **Testing:** by hand, recorded in the task's Shipped line: the map's block as it stands; the same with a bracket removed, which must fail with the parser's own message; a file with no block.
- **Red before green:** the broken block is not noticed by anything in the repository.
- **Mutations:** none; the three runs above are the trial.
- **In-game check:** none.
- **Commit:** `feat(tools): the System Map's diagram through its parser (COD6)`
- **Shipped (Rev 2):** `90a4d32` on `feature/combat-closeout`, tree `de09a14`, parent `a09e1f5`; the pushed commit has the tree the patch gave. **Choices at STOPP 0** (OQ-CO4; Adam, 2026-12-13, each as recommended): **(1)** `mermaid@12.4.1` and `jsdom@31.3.0` pinned exactly in the script, with no lock file; **(2)** installed into a fresh temporary directory that is removed in a `finally` and on SIGINT or SIGTERM, npm's own cache the only shortcut; **(3)** the script asks nothing of its machine but Node in jsdom's range (`^22.22.2 || ^24.15.0 || >=26.0.0`) and the registry, and is tried in the work machine's session shell, the sandbox the fallback; **(4)** status 0 when every block parses, 1 when one does not, 2 when nothing could be tried, the file read before anything is installed; no Node at all is the shell's 127; **(5)** the two map tools are described in a new `tools/README.md`. **After the trials** (Adam, as recommended): the parser's *line N* counts the block without its `%%` lines, which Mermaid removes before it parses, so the script prints the line where the block opens and the parser's message unchanged, and turns nothing into a line of the file. **Tried by hand** (Node 22.23.5, the work machine's session shell): the map's block (line 76), status 0, *parses (flowchart-v2, mermaid 12.4.1)*; the same with the first `]` removed (line 79), status 1, *Parse error on line 2: … got 'PIPE'*; `tools/sim/README.md`, which has no block, status 2. Also tried: no file, two arguments, no npm, a registry out of reach (`ECONNREFUSED` shown), a Node too old (in a throwaway copy of the script), SIGINT to the process group in the middle of the install (status 130, the directory gone) and no Node (127); no `check-mermaid-*` directory was left behind. About 6 s a run with npm's cache warm and about 25 s with it empty. **Red before green:** `git grep -i mermaid` in `tests/`, `tools/` and the game's directories gave nothing before the task.

### Task CO-T3 — The map, read against the tool
- **Goal:** every row of the seam table says what the tool finds, and the map names what is built (COD3).
- **Dependencies:** CO-T1, CO-T2.
- **Approach:** docs, on `main`. The tool's report beside the table, row by row: where *Consumers* and the report differ, the row is mended, or the difference is explained in the row (a comment that names a symbol on purpose, a consumer in a test). The diagram through CO-T2's script before and after. BACKLOG *System Map describes the world as of Stage 4* is read against the map as it stands: of the four systems it names, three are in the file and `world/skill_xp.py` is not (§3); what else of Stage 4.5 to Stage 5 the map lacks is found here, by the modules in `world/` that no row or node names (OQ-CO7). *How to keep it honest* gains the tool beside its `grep`. The map's anchors to `world/melee.py` stay until CO-T10.
- **Testing:** the tool run again on the mended map; every line number written is read in the file (lesson 745); the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: the System Map read against the seam checker (CO-T3)`

---

## 7. Component XC2 — The design notes

### Task CO-T4 — The notes say what Stage 5 did
- **Goal:** no design note says of something Stage 5 locked or built that Stage 5 will decide it (row 14; Combat Design §6).
- **Dependencies:** none.
- **Approach:** docs, on `main`. The 106 lines of §3 are read, each in its note: a line whose question Stage 5 answered gains a dated note with the lock or the task that answered it and where it stands; one that is still open says whose it is now; one that only tells the order of things gains nothing. The eleven notes no slice revised come first; the eight others are read for lines their slice's own note did not reach. Each note that changes takes a Rev line. Combat Design §6's paragraph on the notes gains a dated note with the list; `docs/system_designs/HANDOFF.md` is searched as its Rev lines describe (lesson 633) and its anchors dated. STOPP 0 lays out the lines by note with a proposal for each of the three kinds, and takes whether the task is split — (a) the eleven, (b) the eight and the two registers (OQ-CO5).
- **Testing:** every lock, task and page a note is given is found in the document it is attributed to; `grep -n "Stage 5" docs/system_designs/*_Design.md` before and after, the count of lines unchanged but for the notes added; the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: the design notes annotated for Stage 5 (CO-T4)`

---

## 8. Component XC3 — The calibration

### Task CO-T5 — The register
- **Goal:** one table holds every calibration constant and every question that waits for players, each with what will answer it (COD4 (1), (2)).
- **Dependencies:** none.
- **Approach:** docs, on `main`: a new section of this document. The modules of the fight, the body, the wounds, the healing, the creatures, the gear, the Hero Points and the seed are read whole for constants their own comments call starting values or calibration constants; §3's list is where the reading begins. A row for each: name, value, file and line, the lock that set it, what it asks, and its reader — the kind in the activity log (`world/activity_log.py`, `KINDS`, `:60`: `treat`, `death`, `slay` and `sweep` among them) and the view of the report that shows it, or *none yet*, which is itself a finding and a BACKLOG entry. The waiting questions of §3 each get a row and one of the three piles; OQ-CE1 is handed to the hunting decomposition by a dated note where it stands. Combat Design §7 gains a dated note at each question that names its row.
- **Testing:** every value and line read in the file at the commit named; every log kind found in the code that writes it; every question's words found where they are attributed.
- **In-game check:** none.
- **Commit:** `docs: the calibration register (CO-T5)`

### Task CO-T6 — The wolf
- **Goal:** a wolf is no longer too much in the way Adam found it (Combat Design OQ-DR3; COD4 (3)).
- **Dependencies:** CO-T5.
- **Approach:** STOPP 0 first, with OQ-CO1. `tools/sim/probe_dr1.py` is mended if the fight has moved under it and run, with `wolf_sim.py` and `party.py`, for the figures as they stand today; the two protocols' deaths are read again from their documents. Then the levers, each with what it costs and what it leaves: a warning also for a body the wolf has met (`_look_about`'s branch on `_met`, `world/creature_turn.py:511`) — the finding as OQ-DR3's note has it; `WARNING_WAIT`; the wolf's own row in the prototype (the book's, by DR8 (1)); the rooms between the den and the haven; how long a wolf remembers. Adam chooses. If the choice is a rule — who is warned and who is not is one — it is a lock in the Combat Design in the same commit, with a row in §5 there if it departs from the book (COD1). A body that attacks the wolf first is met at once by the same branch (DR-T17), and that half is not this task's unless the choice says so. The models' figures after the change go into `tools/sim/README.md`'s table.
- **Testing:** set at STOPP 0 from the choice. Whatever it is: a body the wolf has fought that walks in again gets what the choice says, and the census of the creature's turn still holds; a body that attacks first is met as before; the warning's own tests unchanged or changed on purpose; `tests/test_wolf.py`.
- **Red before green:** a body the wolf has met walks in and the first blow is on its way with no line to the prey.
- **Mutations (COM9–COM16):** a block held for the choice; given out at STOPP 0.
- **In-game check:** `tester` fights the wolf, leaves, and walks back in — the run DR-T26 made — three times: what is read and how long there is to type.
- **Commit:** set at STOPP 0; `fix(creatures): …` with the lock's label.

---

## 9. Component XC4 — The fight's own name

### Task CO-T7 — `world/fight.py`
- **Goal:** the module that holds the exchange and the shot is named for what it is, and nothing behaves otherwise (COD5).
- **Dependencies:** CO-T6.
- **Approach:** STOPP 0 first, with OQ-CO2 and the hits counted for each: the forty-one test files' names; the three names in `ndb`; the census's own file name and its `FIGHT`; `tools/sim`'s probes, which patch the module by name; `tools/mutants/*.toml`, which are records. Then one script, kept in the patch's message and not in the repository: `git mv` for the files, so their history follows, and a rule for each kind of line — `from world import melee`, `from world.melee import`, `import world.melee`, the commands' module in the command sets, a patch target's string, the census's paths — each tried for the exact count of its matches before anything is written (lesson 754). The name `melee` as a local alias in a file's body follows its import. Comments and docstrings that say *melee* of close combat itself keep the word.
- **Testing:** the whole suite once, in parallel, in Adam's terminal: the same number of tests found and run as before the move, all passing; `git grep -n -I -E '(world|commands)[./]melee'` gives no line outside the documents and the records STOPP 0 names; CO-T1's tool on the map, whose rows now name a file that is gone — the report says so, which is what CO-T10 mends.
- **Red before green:** `import world.fight` fails.
- **Mutations:** none; no behaviour changes.
- **In-game check:** `attack`, `tactics`, `stop`, `shoot`, `load` and `aim` each typed once after a reload.
- **Commit:** `refactor: the fight's module is world/fight.py (COD5)`

---

## 10. Component XC5 — Close-out

### Task CO-T8 — The suite and the protocol
- **Approach:** the whole suite once, in parallel (`ForkTestRunner`), in Adam's terminal, and `node --test tests/js/*.js`; both tools run once more on the branch. The in-game protocol on the work database, written at the task from CO-T6's and CO-T7's *In-game check*: the wolf met for the first time, fled from, and met again; a fight to its end with each of the fight's commands. A fault found is mended on the branch before the merge. A Shipped line here.

### Task CO-T9 — Merge and tag
- **Approach:** a merge commit by pull request, as every slice. STOPP 0 takes the tag (OQ-CO6): the wolf's change is play, so the merge is tagged `alpha-` and its date as the slices' were, unless CO-T6 changed nothing a player meets. The Alpha Runbook's §7 gains what a database made before the tag needs, or says that it needs nothing. The branch is deleted on origin.

### Task CO-T10 — Documentation
- **Approach:** two commits if it is heavy. **(a) The designs:** this document's text follows what was built; Combat Design §6's anchors dated after the merge, under the new name, and its notes at OQ-DR3 and whatever CO-T6 locked; Combat Decomposition row 14 and the Status line — **Stage 5 is DONE**; the roadmap's Stage 5, *Next* (the hunting decomposition) and *The closed alpha*. **(b) The references, the registers and the lessons:** the System Map under the new name, CO-T1's tool run on it and its report clean of files that are gone; the Testing Reference, the Evennia Reference, `AGENTS.md` and the Alpha Runbook, each living document taking `world/fight.py` with a dated note, each finished one keeping its words; BACKLOG — *Runnable seam checker* DONE, *System Map describes the world as of Stage 4* by what CO-T3 found, *`world/melee.py` is the fight* DONE with the split as an entry of its own, the four open entries that cite the module by its old name, *Bank / post office* with its Trigger met, *When the closed alpha opens*; the Source/Sink Ledger if CO-T6 touched a source or a sink; Lessons; `docs/system_designs/HANDOFF.md`; README. With it, the handoff to the hunting decomposition.

---

## 11. Open questions (each with what closes it)

- **OQ-CO1 — What is changed about the wolf.** The levers are named in CO-T6; none is chosen. **Closes at:** CO-T6's STOPP 0, with the probe run.
- **OQ-CO2 — How far the new name reaches.** The test files, the names in `ndb`, the probes and the mutants' records (COD5). **Closes at:** CO-T7's STOPP 0, with the hits counted.
- **OQ-CO3 — Where the finder's tests stand.** In `tests/`, run with the game's suite though they import nothing of the game, or beside the tool with a runner of their own. **Closes at:** CO-T1's STOPP 0. **Closed** at CO-T1's STOPP 0: in `tests/`, plain `unittest` that imports nothing of the game, run by the suite and by `python3 -m unittest tests.test_check_seams` alone (CO-T1's *Shipped* line).
- **OQ-CO4 — The parser's packages.** Their versions, where they are installed, and on which machine the script is run. **Closes at:** CO-T2's STOPP 0. **Closed** at CO-T2's STOPP 0: `mermaid@12.4.1` and `jsdom@31.3.0`, pinned exactly in the script and installed into a temporary directory removed after; run in the work machine's session shell, the sandbox the fallback (CO-T2's *Shipped* line).
- **OQ-CO5 — Which lines of the notes want a note.** Three kinds are named in CO-T4; which line is which is read there. **Closes at:** CO-T4's STOPP 0.
- **OQ-CO6 — Is the close-out's merge tagged?** **Closes at:** CO-T9's STOPP 0, by what CO-T6 changed.
- **OQ-CO7 — What the map lacks besides `world/skill_xp.py`.** **Closes at:** CO-T3, by the modules no row or node names.

---

## 12. Consequences worth reading twice

1. **The close-out writes code,** which row 14 did not promise: a tool, a creature's turn and a renaming. It still builds no slice (COD3).
2. **The System Map's honesty stops resting on a reader's care** (COD6). The tool reports; it does not make the suite red, and a row can still be wrong until someone runs it.
3. **One value is changed and the rest are listed** (COD4). After CO-T5 a constant with no reader in the log is known to have none.
4. **The wolf's answer may be a rule** (COD1, CO-T6). If it is, the Combat Design gains a lock from a decomposition's task, said so where it stands.
5. **`world/melee.py` is gone after CO-T9** (COD5). Every document written before it names a file that no longer exists; the finished ones keep their words, and a reader who searches for the old name finds the dated notes of CO-T10.
6. **A branch that renames a file of 3 774 lines must not live long** beside other work. Nothing else is open, and nothing is to be opened before CO-T9.
7. **The alpha's first data has a reading list** (COD4 (1)): seven questions and the rates, each with the line that answers it.
8. **The hunting decomposition begins from `world/fight.py`,** a map that has been checked, and OQ-CE1 in its hands.
9. **Stage 5 is not DONE until CO-T10** (Combat Decomposition, Status). The alpha's question does not wait for it unless Adam says so.

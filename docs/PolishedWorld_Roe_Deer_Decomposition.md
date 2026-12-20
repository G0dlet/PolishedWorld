# PolishedWorld — Roe Deer Decomposition (Forest Species Design's wave 1a: RD)

> **Rev 2 · 2026-12-20** — one dated note, docs only, in the commit that writes the decay clock's *Shipped* lines (Decay Clock Decomposition Rev 2, DK-T5a), with the Alpha Runbook Rev 37 and README Rev 212: OQ-RD4's half on the decay clock is answered by Decay Clock OQ-DK5 (B) — `alpha-20261220-2` is tagged and not deployed, and this slice's tag takes it to the box. The half on the water vessels, and the tag's name, stay RD-T4's. Nothing else changes; nothing is built.
> **Rev 1 · 2026-12-20** — first version, docs only, with `docs/system_designs/PolishedWorld_Forest_Species_Design.md` Rev 2, BACKLOG Rev 194, roadmap Rev 135, `docs/system_designs/HANDOFF.md` Rev 60 and README Rev 211. Decomposes wave 1a of Forest Species Design §5 — the roe deer: a prototype, a harvest template and a portion of meat, one row in `CREATURES`, and the five generated maps written again — and nothing of waves 1b to 8. Five choices (RDD1–RDD5; Adam, 2026-12-20, each as recommended) and five tasks (RD-T1–RD-T5) in three components. **In short:** the decomposition takes the deer alone and goes all the way to the box, since its tag changes `world/maps/` (RDD1); the deer has a prototype, a template and a meat of its own, *raw venison*, with `flee_skill` 50 written in the prototype (RDD2); the row and the five modules go in one commit, which the drift test demands, with three tests moved to the new counts, one new test that every row names a prototype that exists, and a mutant spec (RDD3); the box takes the tag by the Alpha Runbook's order for a running database, about thirteen minutes down, and the rabbits of the two warrens that become deer rooms are left where they are (RDD4); and the work is five tasks, the box a task of its own (RDD5). Nothing is built.
> **Canonical:** `docs/PolishedWorld_Roe_Deer_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Forest_Species_Design.md` FA3, FA5–FA8, §10 and FAQ1, FAQ2, FAQ4, FAQ13; `docs/PolishedWorld_Large_Surfaces_Decomposition.md` LSD15 and LSD16; `docs/PolishedWorld_Alpha_Runbook.md` §7; BACKLOG *More forest species: the deer, the boar, the badger*.
**Status:** **NOT STARTED** (Rev 2). RDD1–RDD5 are locked; OQ-RD1–OQ-RD4 are open, each with the task whose STOPP 0 takes it (§9); OQ-RD4's half on the decay clock is answered (Rev 2).
**Feature branch:** `feature/roe-deer` — one branch, one merge (RDD5). Create it with `git switch -c feature/roe-deer --no-track origin/main`, when RD-T1 writes code. RD-T5 goes on `main`, and so does RD-T4's paragraph in the runbook.
**Rough scope:** five tasks, of which two write code (RD-T1, RD-T2), one is the suite, the mutants, the protocol, the merge and the tag (RD-T3), one is the box (RD-T4) and one writes documents (RD-T5). About five to seven hours: two sessions at 5 h/week. Two new prototypes, one new harvest template, one new row; no new command, no new typeclass, no new module. The box is stopped once, for the spawn.
**Philosophy:** skynda långsamt — one animal, on the three tables that already hold the rabbit and the wolf, and every number a starting value (FA3).
**Labels:** RD (the slice), RDD (this document's choices, §2), RD-T (tasks), RDM (mutations), RDC (components, RDC1–RDC3), OQ-RD (open questions). `grep -rnE '\b<XX>[0-9-]'` over `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`, `tests/` and `tools/` gave no hit for `RD`, `RDD`, `RDT`, `RDM`, `RDC` or `ROE` at `d603e65`, and none for `OQ-RD`, before they were used. The Forest Species note's own labels are FA and FAQ; neither is reused.

---

## 1. What the slice is

Forest Species Design orders the forest's species by what holds each one back, and nothing holds the roe deer: its three parts — meat, `raw_hide` and `bone` — have sinks today (FA7). This slice builds it: a third creature beside the rabbit and the wolf, on the three tables that hold them, and placed in the five generated cells by the rule that places them (Large Surfaces LSD15).

What the slice changes for a player: in 36 rooms of the peninsula's forest there is a roe deer, one to a room, and one comes back half a real hour after a tick finds it gone. It flees, as the rabbit does; it is the harder quarry (`flee_skill` 50 against the rabbit's 30) and gives twice the rabbit's meat and hides. Two rooms that were warrens are deer rooms.

**What it leaves alone, by decision:**

- **The plants of wave 1b** (hazel, crab apple, cep; FA9–FA11), which need new items of food and answers to FAQ5 and FAQ8 that the deer does not (RDD1).
- **Fat.** The deer's template has the three parts with sinks; fat waits for Decay's step 3 (FA7, FAQ13).
- **`hunt` and `attack` as one** (FAQ2; Adam, 2026-12-20). The deer is hunted with `hunt` as it stands.
- **A room with more than one row** (FAQ4). A room holds one `CREATURES` row, and the deer's row takes two rooms from the rabbit's.
- **The rebalancing** (FAQ1). No number of the rabbit's or the wolf's is changed.
- **A sweep of creatures whose home no longer names them** (RDD4), which goes to BACKLOG.

---

## 2. The source, and five choices this document makes

Each was put as one question with a recommendation and the alternative it rejects, after a probe in the sandbox (§4). Adam's answer to each, 2026-12-20: as recommended.

- **RDD1 — The decomposition takes wave 1a, the roe deer, and goes to the box.** This document, with code on `feature/roe-deer`. Its last code task is the deploy: the tag changes `world/maps/`, so it goes out by the runbook's order for a running database, with the server stopped, and what it does to rooms that already exist is part of the work. The Decay Clock Decomposition ended at its merge and found its deploy afterwards (its OQ-DK5); this one does not. *Rejected:* the whole of wave 1 in one decomposition, the deer with the three plants. It would save a stop of the box, since the plants' nodes change the map modules too; but the plants need new food items and two open questions answered, and the deer would wait for questions that are not its own.
- **RDD2 — A prototype, a template and a meat of the deer's own.** `ROE_DEER` in `world/prototypes.py`, after the wolf: `prototype_key` `roe_deer`, key *roe deer*, alias *deer*, FA5's fields (`siz` 8, `con` 11, `natural_ap` 1, `evade` 70, `combat_actions` 3, `strike_rank` 13), `flee_skill` 50 written in the prototype (FA6), `harvest_template` `roe_deer`, the tag `("roe_deer", "creature")`. No `temper`, no `natural_weapons`, no `tactics`: it flees. A template `roe_deer` in `HARVEST_TEMPLATES` with the wolf's three parts and divisors (FA7). A food `deer_meat`, key *raw venison*, aliases *meat*, *venison* and *deer meat*, `restore_amount` 15 as the rabbit's and the wolf's, `enc` 0. SOURCE: `harvest`, from the deer's template. SINK: eaten. The alias *meat* matches every meat a character carries, as it does for the rabbit's and the wolf's today; *venison* is the word that names this one alone. The three texts — the deer's `desc`, the meat's `desc` and `consume_message` — are RD-T1's STOPP 0 (OQ-RD1). *Rejected:* the deer on the wolf's template, which hands the player *raw wolf meat* from a deer; one `raw_meat` for every species, which changes two items that exist on the box and belongs to FAQ1 or to Cooking; `flee_skill` left to the class's default, which is 30, the value FA6 rejected.
- **RDD3 — The row and the five modules in one commit, after the prototype's.** `("roe_deer", 10, 1, 1800, 0)` between the wolf's row and the rabbit's (FA8), and the modules written by `python3 -m tools.atlas_maps --write`, never mended by hand. `test_every_open_map_is_committed_as_the_generator_writes_it` fails for each of the five maps when the row stands without them (§4, point 4), so the two cannot be two commits. Three tests are moved to the new counts, red first, their numbers still written by hand so that a changed row is a decision and not a drift. One test is new: every row of `CREATURES` names a prototype that can be looked up and whose typeclass is `Creature` — at `d603e65` the row passes every test with no `roe_deer` prototype in the code, and on the box 36 rooms would then ask the spawner for an animal that cannot be made. A mutant spec holds the row. The prose the row makes false is mended in the same commit. *Rejected:* tests that count from the table, which are green whatever the row says; the row in one commit and the modules in the next, which leaves a red commit on the branch; the missing test left to BACKLOG, when the deer is the first row added since the table was written.
- **RDD4 — The box by the runbook's order for a running database; the two warrens' rabbits are left.** The tag takes the merge's date, annotated. The deploy is Alpha Runbook §7's order for a running database without `xyzgrid add`, since no map is new: backup, stop, `git checkout`, `evennia xyzgrid spawn`, start, and the seed line as a Developer after the start, whose receipt is `created 0` throughout and `cleared 0`. The stop is reckoned at the spawn's thirteen minutes (Large Surfaces LS-T10). A spawn over a room that exists keeps the room, writes its `spawn_creatures` anew and adds its `spawn_wait` (§4, point 5). Rabbits whose home is one of the two rooms are counted by no row from then on and removed by nothing: they stay until they are hunted, and are not replaced — four animals at most. The deploy has a line that reads them, as a receipt, and none that deletes them. The general case — a creature whose home no longer names its species — is a BACKLOG entry with a trigger. *Rejected:* a line that deletes the rabbits at the deploy, a writing `@py` on the box for four animals that go by themselves; code in the spawner that clears creatures with no row, the right mechanism in the end, but it touches every tick of every flagged room, and FAQ4 may change what *no row* means; a spawn room by room for the 36 rooms, which shortens the stop by an order the runbook has not run.
- **RDD5 — Five tasks in three components, one branch, one merge.** RD-T1 the animal; RD-T2 the row and the maps; RD-T3 the suite, the mutants, the protocol at home, the merge and the tag; RD-T4 the box; RD-T5 the documents on `main`. The order is a line: the row needs the prototype it names, and the box needs the tag. *Rejected:* RD-T1 and RD-T2 as one task — the animal can be tested and read without the map, and the row brings five modules and a mutant run, too heavy together for one chat; the box inside RD-T3, which mixes the merge at home with a stop of the box in one sitting, where the box's steps go one command at a time; the documents inside RD-T4 — the runbook's paragraph is the deploy's and is written there, but Lessons and the registers read the whole slice.

---

## 3. Verified source anchors (read 2026-12-20, `main` at `d603e65`, tree `3c8c416`)

Forest Species Design read the code at `7b1870b`. The rows this slice reads, as they stand now.

| Need | Where, at `d603e65` |
|---|---|
| The table | `CREATURES`, `world/room_resources.py:79`; the wolf's row `:81`; the rabbit's `:82`; the comment's rule, one row to a room, `:66`; *that happens once* `:68`; *84 and 27* `:76` |
| The creatures' prototypes | `RABBIT`, `world/prototypes.py:480`; `WOLF` `:526` |
| The parts' prototypes | `RABBIT_MEAT` `:1133`; `WOLF_MEAT` `:1153`; `RAW_HIDE` `:1169`; `BONE` `:1186` |
| The templates | `HARVEST_TEMPLATES`, `world/harvest_templates.py:66`; the rabbit's `:67`; the wolf's `:98`; `compute_yield` `:172` |
| The class's defaults | `siz` 8, `typeclasses/creatures.py:107`; `harvest_template` `:109`; `flee_skill` 30 `:110`; `temper` `:133`; `has_temper` `:355` |
| A creature's death | `at_death` `:550`; the body's key, `f"{self.key} corpse"`, `:606` |
| Hit points | `general_hit_points_of`, `world/creature_wounds.py:219`; `critical_rating_of` `:233`; `resilience_of` `:247` |
| The commands | `hunt`, `commands/hunting_commands.py:71`, its search `:110`; `harvest` `:284` |
| The spawner | `CreatureSpawnScript`, `typeclasses/scripts.py:168`; `at_repeat` `:215`; `_count_species`, by home and species, `:233`; `_may_fill`, the wait and its stamp, `:241`; `_spawn_one` `:280`; `SPAWN_WAIT` `:153` |
| The generator | `plan`, `tools/atlas_maps.py:407`; the rows tried in order `:459`, a taken room passed over `:461`; `OPEN` `:177`; `drifted` `:651`; `main` `:660` |
| The tests that hold the maps | `tests/test_atlas_maps.py`: `CREATURE_TABLE` `:214`; `test_the_table_is_read_by_default` `:480`; `test_the_creatures_in_4115_and_on_the_peninsula` `:604`; the drift test `:969`; `test_4115s_module` `:984`; `test_4115s_creatures` `:1007`; `test_main_writes_the_module_where_it_is_told` `:1057`; the docstring's *84 and 27* `:54` |
| The tests that hold a species | `test_every_creature_prototype_carries_its_key_in_the_category_creature`, `tests/test_creature_spawn.py:174`; a second spawn, `tests/test_grid_creatures.py:134` |
| The seed's clearing | `_clear_room`, `world/seeding.py:396`; `_clear_rooms` `:428` |
| The registry | `raw_hide`'s `source`, `world/material_registry.py:200`; `bone`'s `:213` |
| The runbook | §7, `docs/PolishedWorld_Alpha_Runbook.md:709`; the order for a running database `:765`; the peninsula measured `:787`; the peninsula deployed `:801` |

No `roe_deer`, `deer_meat` or `ROE_DEER` exists in `world/`, `commands/`, `typeclasses/` or `tests/` at `d603e65`. Besides the prototype, the template and the table, no file there keeps a table by species.

---

## 4. What was run

In the cloud sandbox, 2026-12-20, Evennia 6.1.0, a fresh clone at `d603e65`; every probe on a scratch branch that was deleted after, with a throwaway test that printed what it found where a database was needed. Nothing was run on the box or on the home machine, and a figure from the sandbox is not promised for the box.

1. **The generator today.** `python3 -m tools.atlas_maps --write` writes the five modules and changes no byte of them. Run as a file, `python3 tools/atlas_maps.py`, it fails: `No module named 'tools'`.
2. **RDD3, the row.** With `("roe_deer", 10, 1, 1800, 0)` between the wolf's row and the rabbit's, all five modules change, 41 lines in and 13 out, and hold 36 deer rooms: 10, 4, 5, 10 and 7 in `knagoz_4114`, `4115`, `4116`, `4117` and `4257` — FA8's count. Two warrens become deer rooms, from `{"rabbit": 2}` with no wait to `{"roe_deer": 1}` with `spawn_wait` 1800: (15, 1) of `knagoz_4114` and (8, 10) of `knagoz_4116`, in the maps' own coordinates. Four deer rooms lie in a wolf's range: (15, 1) of 4114, (3, 6) and (20, 8) of 4116, and (27, 13) of 4117. The peninsula then has 82 warrens, 27 dens and 36 deer rooms; cell 4115 has 12, 3 and 4.
3. **RDD2, the animal.** A trial prototype with FA5's and FA6's fields, a trial `deer_meat` and a template copied from the wolf's: 10 General Hit Points, a Critical Wound rating of 5, Resilience 43; `flee_skill` 50, `has_temper()` False; 4 of meat, 2 hides and 2 bones at SIZ 8. A search for `deer` and for `roe deer` finds it, with a rabbit in the room. Its body is *roe deer corpse*, `creature_type` `roe_deer`, SIZ 8; in a sentence it is *the roe deer*. With a rabbit's meat carried too, `meat` matches both portions and `venison` the deer's alone. The twelve test modules that read the prototypes or the templates — `tests.test_wolf`, `test_creature_spawn`, `test_min_skill_ladder`, `test_material_registry`, `test_containers`, `test_clay_chain`, `test_grid_map`, `test_names_sdesc`, `test_improvement_engine`, `test_grid_room`, `test_seeding`, `test_felling_chain` — ran 294 tests, OK, with the three additions in place.
4. **RDD3, the tests.** `tests.test_atlas_maps` with the row and the modules untouched: seven failures of 85 — the drift test once for each of the five maps, `test_main_writes_the_module_where_it_is_told`, and the peninsula's counts. `tests.test_atlas_maps`, `tests.test_room_refusals` and `tests.test_grid_edges` with the row and the modules written again: three failures of 100, each a number written by hand — `test_the_creatures_in_4115_and_on_the_peninsula` (rabbit (12, 84) becomes (12, 82), and the deer is (4, 36)), `test_4115s_creatures` (four deer rooms beside the twelve warrens and three dens) and `test_4115s_module` (76 becomes 80). The row passed every one of them with no `roe_deer` prototype in the code.
5. **RDD4, a spawn over a room that exists.** `tests.grid_creature_map`'s warren, added and spawned as the runbook does, filled with two rabbits, its prototype then changed to `{"roe_deer": 1}` with `spawn_wait` 1800 and spawned again: the same dbref, the new dict, the wait written, the flag kept; both rabbits still there with the room for home; `_clear_rooms` cleared 0 rooms. The first tick after it stamps the deer missing and fills nothing; 1,799 seconds after the stamp, no deer; at 1,800, one deer and the stamp gone. With the rabbits deleted and two more ticks: no new rabbit, the deer still there.
6. **RDD5, the commands.** With the dice set as `tests/test_hunt_resolution.py` sets them: `hunt roe deer` lost gives *The roe deer breaks away and bolts before you can close in.* and the deer leaves by the exit; won, *You fell the roe deer.*, Hunting is trained, and *roe deer corpse* lies in the room. `harvest`, `harvest roe deer corpse` and `butcher deer corpse` each list meat, hide and bone as available.

**A correction to what was said in the chat:** at RDD2's STOPP the twelve modules of point 3 were called twelve *and* `test_creature_spawn` and `test_wolf`; the two are among the twelve.

**Not run:** `evennia xyzgrid spawn` of the five maps over a database that holds them (point 5 is one room of a test map; RD-T3's protocol or RD-T4 has the whole); a part harvested with a tool through `harvest`; anything on a database with rabbits in the two rooms; and what Forest Species §10 lists as not run — a sling's shot at a deer, and the time to walk between a cell's deer rooms.

---

## 5. Dependency graph

```
RD-T1  the animal
  └── RD-T2  the row and the maps
        └── RD-T3  suite, mutants, protocol, merge, tag
              └── RD-T4  the box
                    └── RD-T5  the documents
```

---

## 6. Component RDC1 — The animal

### Task RD-T1 — A roe deer that can be hunted, harvested and eaten
- **Goal:** `spawn("roe_deer")` makes a roe deer with FA5's and FA6's numbers, whose body gives venison, hides and bones (RDD2).
- **Dependencies:** none.
- **Approach:** `world/prototypes.py`: `ROE_DEER` after `WOLF` (`:526`), each field with a comment that says where its number is from — the book's deer (*Monsters of Legend* p. 109) or the project's own — as the rabbit's and the wolf's have; `DEER_MEAT` after `WOLF_MEAT` (`:1153`), with its SOURCE and SINK comment. `world/harvest_templates.py`: `roe_deer` after the wolf's (`:98`), the three parts with the wolf's divisors, its comment giving the yields at SIZ 8. `world/material_registry.py`: `raw_hide`'s and `bone`'s `source` (`:200`, `:213`) name the templates, the smallest fix of BACKLOG *The registry's `raw_hide` and `bone` name the rabbit alone*, whose trigger — the next species with a template — this task is. STOPP 0 shows the three texts (OQ-RD1) and reads the registry's two lines and their tests before they are written.
- **Testing:** `tests/test_roe_deer.py`, new, each class's note saying which mistake it presses on: the fields as a table, cell by cell, so a number that drifts fails by its name; 10 General Hit Points, Critical Wound 5, Resilience 43; no temper, and `hunt` does not refuse it; `hunt` rolls against 50 (the opposed check spied, as `tests/test_hunt_resolution.py` does); a body named *roe deer corpse* with `creature_type` `roe_deer`; `harvest` of each part through the command, with the counts 4, 2 and 2 and the prototypes `deer_meat`, `raw_hide` and `bone`; `eat venison` restores 15 and deletes the portion; `venison` matches the deer's meat alone beside a rabbit's. Neighbours run: the twelve modules of §4's point 3.
- **Red before green:** `spawn("roe_deer")` finds no prototype.
- **Mutations (RDM1–RDM4):** `flee_skill` removed from the prototype (it falls to 30); `harvest_template` `wolf` (the meat is `wolf_meat`); `siz` 10; the template's meat divisor 4.
- **In-game check:** as a Developer, `@py` spawns a roe deer in the room; `look deer`; `hunt roe deer` until it falls or flees; `harvest` each part; `eat venison`; `inventory`.
- **Multiplayer:** nothing new — `hunt`'s claim and cooldown and `harvest`'s guard are the rabbit's, and the deer adds no state.
- **Commit:** `feat(creatures): the roe deer, its template and its venison (RDD2)`

---

## 7. Component RDC2 — The rooms

### Task RD-T2 — The row, and the five maps written again
- **Goal:** the generated cells hold 36 deer rooms by FA8's row, and the tests hold the row to its numbers and to a prototype that exists (RDD3).
- **Dependencies:** RD-T1.
- **Approach:** `world/room_resources.py`: the row at `:82`, before the rabbit's; the comment above the table says what the deer's row is and whose choice (FA8; Adam, 2026-12-20), and its two sentences the row makes false are mended — *that happens once* (`:68`) and *84 and 27* (`:76`). `world/maps/knagoz_4114.py`, `4115`, `4116`, `4117` and `4257`: written by `python3 -m tools.atlas_maps --write`, and nothing in them by hand. `tests/test_atlas_maps.py`: the three tests of §4's point 4 at the new numbers, with the four new rooms of 4115 in the list of rooms with a wait; the docstring's *84 and 27* (`:54`); a new test, that every row of `CREATURES` names a prototype `search_prototype` finds, with a typeclass that is `Creature` or a child of it and the species tag `_count_species` reads. STOPP 0 reads every other place that writes the peninsula's counts — `tools/atlas_maps.py`'s docstring, `tools/mutants/ls_t7.toml`, `tests/test_grid_creatures.py` — and says which change.
- **Testing:** `tests.test_atlas_maps`, `tests.test_grid_creatures`, `tests.test_grid_map`, `tests.test_seeding`, `tests.test_room_refusals`, `tests.test_grid_edges` and `tests.test_creature_spawn`. The two warrens that become deer rooms are named in a test by their coordinates, so that a later row that moves them is seen.
- **Red before green:** the three tests fail at the new numbers on `main`; the new test fails on a branch with the row and without RD-T1's prototype (shown once, on a scratch commit that is not kept).
- **Mutations (RDM5–RDM9):** the row after the rabbit's (34 deer rooms, 84 warrens); a side of 8; the wait `None`; a count of 2; the row's prototype misspelt (the new test must fail). Each run writes the modules again from the mutated table first, or the drift test kills every mutant and shows nothing; how the spec does that is the task's to find (Testing Reference §41.3).
- **In-game check:** none of its own — the home database's rooms change only when the maps are spawned again, which is RD-T3's protocol (OQ-RD2).
- **Multiplayer:** one deer to a room and one every half hour is the row's intent; two hunters at one deer room meet `hunt`'s claim as they do at a warren.
- **Commit:** `feat(maps): the roe deer's row, and the five cells written again (RDD3)`

---

## 8. Component RDC3 — The close

### Task RD-T3 — The suite, the mutants, the protocol, the merge and the tag
- **Goal:** the branch is merged and tagged with the whole suite green, the mutants killed and the game played (RDD5).
- **Dependencies:** RD-T2.
- **Approach:** the whole suite once on the branch, parallel (`server.test_runner.ForkTestRunner`, `--parallel auto`, `settings.py` stashed), on Adam's machine, its count by `CountRunner` beside the 5,230 counted at the large surfaces' close; RDM1–RDM9 in the cloud sandbox, each `old` counted first and the number of kills predicted from the tests as they stand (lesson 838). The protocol in one sitting, each step with what it proves: if the home database holds the five maps, the runbook's order for a running database run at home first — stop, spawn, start, seed — as the box's rehearsal, with the seed's answer read (OQ-RD2); a walk to a deer room; the wait met as STOPP 0 decides (OQ-RD3); `hunt roe deer`, `harvest`, `eat venison`; a room that was a warren, with its rabbits read by the line RD-T4 will use. A PR merged with **Create a merge commit**, its tree reckoned first with `git merge-tree --write-tree`; the tag, annotated, on the merge.
- **In-game check:** the protocol.
- **Commit:** the merge.

### Task RD-T4 — The box
- **Goal:** `pw-alpha` runs the tag, its 36 rooms spawn deer, and the runbook says how it was done (RDD4).
- **Dependencies:** RD-T3.
- **Approach:** on the box, one command to a STOPP, each with where it is typed, what it answers and what to do if it answers otherwise. `systemctl show evennia -p ActiveEnterTimestamp -p NRestarts -p MainPID` before and after; `ss` for connections, and a `wall` only if there is one; the backup, `chmod 600`; the order of Alpha Runbook §7 for a running database (`docs/PolishedWorld_Alpha_Runbook.md:765`) with no `xyzgrid add`, the spawn in `tmux`; the start; as a Developer, the seed line, read against `created 0` and `cleared 0`; the line that reads the rabbits whose home is one of the two rooms — dbref, room, home — written with no `;` and each `lambda` on its own parameter, and proven through `CmdPy` in a test before it is typed on the box; a deer room read: its `spawn_creatures`, its `spawn_wait`, its stamp, and a deer in it half an hour of the server's runtime after the first tick. Then, docs on `main`: the runbook's new paragraph, *The roe deer on a running database*, with the receipts read off Adam's screen, the spawn's time beside LS-T10's 788.6 seconds, and the tag in §7's opening. STOPP 0 takes where the tag stands against the clock's code and the vessels' (OQ-RD4).
- **In-game check:** on the box, a walk to a deer room and `look`.
- **Commit:** `docs: the roe deer on the box (RD-T4)`

### Task RD-T5 — The documents
- **Goal:** every document that said the forest has two animals says what it has now.
- **Dependencies:** RD-T4.
- **Approach:** docs, on `main`. Forest Species Design: wave 1a *shipped*, with what the build found against FA5–FA8 and §10. BACKLOG: *More forest species: the deer, the boar, the badger* annotated, its status unchanged while the boar and the badger wait; *The registry's `raw_hide` and `bone` name the rabbit alone* closed; *A creature whose home no longer names its species* annotated with what the box showed; every other entry whose *Trigger* the slice reaches read and named — *No census holds a creature's `evade` and `combat_actions` together*, *Spawning a grid map while the server runs*, *A dangerous animal as quarry*, *Seasonal supply & population memory — the simulation reads itself*. The Source/Sink Ledger's rows for food, hide and bone. Creature Harvesting Design, where it lists the templates. The System Map's rows for the creatures and the maps. Lessons, from the slice as it went. Roadmap, `docs/system_designs/HANDOFF.md`, README, and this document DONE.
- **Testing:** every lock, task and line a note names is found where it is attributed (lesson 5); every line number written is read in the file; the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: close out the roe deer (RD-T5)`

---

## 9. Open questions

Each is a task's STOPP 0, not a lock missing from §2.

- **OQ-RD1** (RD-T1) — The deer's `desc`, the meat's `desc` and its `consume_message`, read against the Tone Guide and the rabbit's and the wolf's.
- **OQ-RD2** (RD-T3) — Does the home database hold the five maps spawned? If it does, the running database's order is rehearsed there before the box; if not, what the protocol stands on.
- **OQ-RD3** (RD-T3) — How the protocol meets the half hour's wait: waited out, or the room's stamp read, or written, by a `@py` line.
- **OQ-RD4** (RD-T4) — Where the deer's tag stands against the decay clock's code and the water vessels', neither of which is placed in Adam's order; and the tag's name. *(Rev 2, 2026-12-20: the clock's half is answered by Decay Clock OQ-DK5 (B), Adam's choice at DK-T4's STOPP 0 — the clock is merged as `ccefc03` and tagged `alpha-20261220-2`, not deployed, and this tag carries it to the box in RD-T4's one stop. It needs nothing on the players' database (Decay Clock DKD5; the Alpha Runbook §7, Rev 37). The vessels' half and the name are still this question's. Adam's order since roadmap Rev 136 places both the clock and the deer; the vessels come after the food.)*

Carried from Forest Species Design and not this slice's: FAQ1 (the rebalancing), FAQ2 (`hunt` and `attack` as one), FAQ4 (a room with more than one row) and FAQ13 (the deer's fat), as that note has them. FA5–FA8 are decided there and built here.

---

## 10. Handed on

1. **To the plants' decomposition** (Forest Species wave 1b): their nodes change the five modules again, so their tag is a second stop of the box by the same order; RD-T4's paragraph in the runbook is what it starts from.
2. **To BACKLOG** *A creature whose home no longer names its species*: the sweep RDD4 does not build, with FAQ4 as what it waits for.
3. **To the rebalancing** (FAQ1): the wait of half an hour is the number least believed (FA8), and the time to walk between a cell's deer rooms is still not measured; the alpha's ledger of meat made against hunger reads both.
4. **To the hunting deep dive after Stage 6** (FAQ2; Hunt Reconciliation HRD5): a sling's shot at a deer, not run, and a deer that cannot be clubbed and can be hunted.
5. **To Decay's step 3:** the deer's fat (FAQ13), and the tallow chain that counts the deer as its first.
6. **To the next row in `CREATURES`:** the new test of RD-T2 holds it to a prototype, and each row takes rooms from the rows after it (FAQ4) — the wood pigeon's is the fourth.

# PolishedWorld — World Grid Foundation Decomposition (Stage 6, sub-step 2: XG)

> **Rev 4 · 2026-12-16** — docs only, on `main`, with README Rev 163: the status line, XG-T3's *Shipped* line, a dated note at XG-T7 and two lesson candidates (7, 8). XG-T3's code is on `feature/world-grid-foundation` as `21bc205`, not merged, with its mutant spec in the same commit. **Choices at XG-T3's STOPP 0 and STOPP 1** (Adam, 2026-12-16, each as recommended): the map's size and shape, the list of a room's own data and where it lives, a winter description for every room, no room spawning creatures, the twelve names and descriptions, and no directions in the prose — each in the *Shipped* line. Where the list lives, which XG-T7's STOPP 0 was to take, is taken; what it holds may still change there. No other choice is changed. XG-T4 is next.
> **Rev 3 · 2026-12-16** — docs only, on `main`, with README Rev 162: the status line, XG-T2's *Shipped* line and a sixth lesson candidate, with §10's count of them put right (it said four since Rev 2 added the fifth). XG-T2's code is on `feature/world-grid-foundation` as `48cc121`, not merged, with its mutant spec in the same commit. **One choice at STOPP 0:** the cmdset lives in `commands/grid_commands.py` as `GridCmdSet` (Adam, 2026-12-16, as recommended). No other choice is changed. XG-T3 is next.
> **Rev 2 · 2026-12-16** — docs only, on `main`, with World Grid Design Rev 3 and README Rev 161: the status line, XG-T1's *Shipped* line, and XGD9 locked. XG-T1's code is on `feature/world-grid-foundation` as `8f49ebe`, not merged, with its mutant spec in a commit of its own after it. **XGD9 is locked** (Adam, 2026-12-16, A, as recommended, after Rev 1 was written); Rev 1 put it to him, and the status line, §2's opening and XGD9's own line now say it is taken. The Rev 1 line above is left as it was written. **The minimap is off on the class** (XG-T1's STOPP 0): `GridRoom.map_display = False`, and XG-T3's map says nothing of it; World Grid Design XG8 gains a dated note. No other choice is changed. XG-T2 is next.
> **Rev 1 · 2026-12-16** — first version, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Design.md` Rev 2, Evennia Reference Rev 49, roadmap Rev 115, BACKLOG Rev 173, `docs/system_designs/HANDOFF.md` Rev 39 and README Rev 160. Decomposes the foundation of Stage 6, which World Grid Design XG2 names as the stage's second sub-step and roadmap *Next* named at Rev 114. Nine choices (XGD1–XGD9; Adam, 2026-12-16, XGD1–XGD8 each as recommended at three STOPPs, XGD9 found while this document was written and put to him with it) and ten tasks (XG-T1–XG-T10) in four components. **In short:** the readings and a trial came before the cut (XGD1); a second spawn writes and changes what a prototype says and does not take away what a prototype stops saying, so the seed's grid pass takes it away (XGD2); the builders get the contrib's `teleport`, `open` and `map`, and nobody gets `goto` (XGD3); SciPy is pinned by itself (XGD4); the first map stands north of the Meadow (XGD5); the seed passes a grid that is not spawned and counts it (XGD7); and a grid exit is the project's exit too (XGD9). No code is written by this document.
> **Canonical:** `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_World_Grid_Design.md` XG1–XG9, §6 and OQ-XG3, OQ-XG6, OQ-XG9 and OQ-XG10; `docs/PolishedWorld_Evennia_Reference.md` §14.1–§14.3 and §14.9–§14.12; roadmap *Stage 6* and *Next* (Rev 114); `docs/system_designs/PolishedWorld_Housing_Design.md` §6 (BP4, BG6), read whole; the fourteen other design notes that name the stage, read at the lines that name it (§3).
**Status:** **IN PROGRESS** (Rev 4). XGD1–XGD9 are locked. XG-T1–XG-T3 are on `feature/world-grid-foundation`, at `21bc205`, not merged; XG-T4 is next.
**Feature branch:** `feature/world-grid-foundation` — one branch, one merge. Create it with `git switch -c feature/world-grid-foundation --no-track origin/main`, when XG-T1 writes code. XG-T8's runbook step and XG-T10 go on `main`.
**Rough scope:** ten tasks, of which seven write code (XG-T1–XG-T7), one is the deploy step and what was not tried on a running server (XG-T8), one is the suite, the protocol and the merge (XG-T9) and one writes documents (XG-T10). About twelve to fifteen hours: three sessions at 5 h/week. One new typeclass module, one new map package, one new cmdset, three settings, one pinned package; no stored field changes on anything that exists, and no migration.
**Philosophy:** skynda långsamt — one small map beside the nine rooms, built the way every later map will be built, so that what the large surfaces cost is asked of something that runs.
**Labels:** XG (the stage's design, taken at World Grid Design Rev 1), XGD (this document's choices, §2), XG-T (tasks), XGM (mutations). The components are GF1–GF4. Open questions stay in the design note's series, from OQ-XG11 (XGD8). A short `python3` over `docs/**/*.md` gave no hit for `XGD`, `XG-T`, `XGM` or `GF` before a digit at `8adf19b`, before they were used (lesson 468).

---

## 1. What the foundation is

The smallest thing that is a grid in this game: a room class that is the contrib's room and the project's room at once, an exit class that is both exits, the installation, one hand-drawn map beside the alpha's nine rooms and joined to them by a hand-made exit, the seed laying what stands in its rooms, and the step in the Alpha Runbook that deploys it. The minimap is off (XG8). Nothing is generated, nothing is large, and the alpha's rooms stay where they are (XG3).

What it is not: the atlas spike and the scale (sub-step 3, OQ-XG2), the large surfaces (sub-step 4, OQ-XG1), the frontier, a minimap pane, `goto`, or the nine rooms moved into the grid (OQ-XG5).

---

## 2. The source, and nine choices this document makes

Adam, 2026-12-16, at the home machine. XGD1 at STOPP 0, XGD2–XGD5 at STOPP 1, XGD6–XGD8 at STOPP 2, each as recommended; XGD9 after the document was written, A, as recommended (Rev 2).

- **XGD1 — The readings and a trial come before the cut.** The notes that name the stage (OQ-XG10), the contrib's commands and launcher at `v6.1.0`, and OQ-XG3 tried in the sandbox, all before a component was drawn. *Rejected:* choosing first and trying OQ-XG3 as the first code task — the decomposition would have been written on the assumption the design note flags.
- **XGD2 — What a prototype stops saying, the seed's grid pass takes away.** A second spawn does not remove a tag or an attribute that has left the prototype (§4). For each grid room the pass removes every tag in the category `room_flag`, and every attribute in a named list of the room's own data, that the room's prototype does not hold. A test runs a real second spawn. *Rejected:* a rule that every prototype writes everything out — an absent tag cannot be written out.
- **XGD3 — The builders' commands, and no `goto`.** A cmdset of the project's own holds the contrib's `teleport`, `open` and `map` (`commands.py:28`, `:113`, `:445`), each locked to builders. `goto` and `path` (`:177`, `cmd:all()`, a step every two seconds) are left out, with a BACKLOG entry and OQ-XG11. Leaving them out saves no memory: the path matrix is built at every load of the grid (`xyzgrid.py:174`). *Rejected:* the whole `XYZGridCmdSet` — whether a survival game walks for its player is a design question, not an installation's.
- **XGD4 — SciPy is pinned by itself.** `requirements.txt` gains `scipy==1.17.0`, the pin Evennia's own `extra` names, beside `evennia==6.1.0`. *Rejected:* `evennia[extra]==6.1.0`, which also installs jupyter, boto3, psycopg and nine more on the alpha's box.
- **XGD5 — The first map stands north of the Meadow.** The Meadow has one exit today (`world/seed_data.py`, `alpha.exit.meadow.south`) and lies across the clearing from the wolf's den. Module `world/maps/alpha_north.py`, Z coordinate `alpha_north`. Its size and its rooms are XG-T3's STOPP 0; the names are Adam's to change there. *Rejected:* north of Stony Ridge, two rooms from the Game Trail.
- **XGD6 — Four components, ten tasks.** The room can be tested before a map exists, and the map before the seed touches it. *Rejected:* the map and the seed's pass as one component — XG-T7's test would have stood on a map that changes beside it.
- **XGD7 — The seed passes a grid that is not spawned.** On a fresh database the seed runs at the first start (`server/conf/at_initial_setup.py:57`), and `evennia xyzgrid spawn` cannot run before that start, because it needs Limbo (§4). If no room of a map exists, the grid pass does nothing for that map, counts it in the summary and logs which command is missing. If the map's rooms exist and one the seed names does not, the seed raises as it does today (AD7). *Rejected:* always raising — no fresh database would start; and spawning from `at_initial_setup` in the server's process — one step fewer, and against XG4, which locks spawn as a deploy step with a backup before it.
- **XGD8 — This document.** Its own file, as every decomposition has; open questions continue the design note's series. *Rejected:* a section of the design note.
- **XGD9 — A grid exit is `GridExit(XYZExit, Exit)`** *(found while writing; put to Adam with this document and locked by him after it, A, as recommended — Rev 2)*. World Grid Design §2.1 reads an `XYZExit` as a `DefaultExit` and stops there. The project's `Exit` (`typeclasses/exits.py:17`) carries `at_failed_traverse` (`:28`), which keeps Evennia's *You cannot go there.* from a body that has collapsed, lies senseless or is on the ground, and `ObjectParent.at_object_delete` (`typeclasses/objects.py:16`), which pushes the room's panel when an object is deleted. A bare `XYZExit` has neither; `XYZExit` defines no hook of its own (`xyzroom.py:521`), so nothing collides. Set by `XYZEXIT_PROTOTYPE_OVERRIDE` (`xyzgrid/prototypes.py`), with the same MRO test as the room's (XG7). *The other way:* leave grid exits as the contrib's — a collapsed body at a grid exit is then told a second, wrong reason, the fault Survival Loop S3.4 mended.

---

## 3. Verified source anchors (read 2026-12-16, `main` at `8adf19b`, tree `a2f14ea`; Evennia `v6.1.0` as installed by pip)

**Evennia, `evennia/contrib/grid/xyzgrid/`:**
- `commands.py:28` `CmdXYZTeleport(building.CmdTeleport)` and `:113` `CmdXYZOpen(building.CmdOpen)` keep their parents' keys and locks (`commands/default/building.py:3848`, `:1554`: `perm(teleport) or perm(Builder)`, `perm(open) or perm(Builder)`), so added after the default set they replace `teleport` and `open`. `:445` `CmdMap`, key `map`, `cmd:perm(Builders)`. `:177` `CmdGoto`, key `goto`, alias `path`, `cmd:all()`, `auto_step_delay = 2` (`:201`); it steps with `caller.execute_cmd(exit_name)`, so a step is an ordinary traverse. `:495` `XYZGridCmdSet` adds all four.
- `xyzgrid.py:136` `reload` parses every map and calls `calculate_path_matrix` (`:174`) at each load; the matrix is read from a pickle under `server/.cache` when the map string is unchanged (`xymap.py:600`).
- `xymap_legend.py:346`: a node that exists is updated with `batch_update_objects_with_prototype(..., exact=False)`. `xymap.py:688`: a room whose coordinate is not on the map is deleted.
- `xyzroom.py:39` `filter_xyz` and `:79` `get_xyz` go through `filter_family`, whose list of typeclass paths is the model's subclasses **that are imported** (`evennia/typeclasses/managers.py:787`, `:816`).
- `xyzroom.py:278` `map_display = True`; `:453` a map's `options` are read before the class's value; `:516` the map is sent as `{"type": "xymap"}`.
- `prototypes.py`: `XYZROOM_PROTOTYPE_OVERRIDE` and `XYZEXIT_PROTOTYPE_OVERRIDE` update the parents `xyz_room` and `xyz_exit`.
- `launchcmd.py:294`: `spawn` asks *Do you want to continue? [Y]/N?* on standard input before it does anything.
- `evennia/objects/objects.py:1348` `clear_contents`: what stands in a deleted room is moved to its `home`.
- `evennia-6.1.0.dist-info/METADATA`: `scipy==1.17.0; extra == "extra"`, among thirteen packages.

**The project:**
- `typeclasses/rooms.py:59` `class Room(ObjectParent, ExtendedRoom, DefaultRoom)`; `:382` `at_object_receive`, `:425` `at_object_leave`.
- `typeclasses/exits.py:17` `class Exit(ObjectParent, DefaultExit)`; `:28` `at_failed_traverse`.
- `world/seeding.py:77` `SPAWN_TAG = ("creature_spawn", "room_flag")`; `:85`, `:86` the seed's typeclasses; `:94` `find_seeded`; `:203` `_seed_nodes`; `:304` `seed_world`, whose summary has four keys.
- `server/conf/at_initial_setup.py:57`–`:59`: the seed is run at the first start and its summary logged.
- `commands/default_cmdsets.py:66` `CharacterCmdSet`, `:79` `super().at_cmdset_creation()`.
- `server/conf/settings.py` sets none of `PROTOTYPE_MODULES`, `EXTRA_LAUNCHER_COMMANDS` or an `XYZ…` name. `requirements.txt:5` `evennia==6.1.0`. There is no `world/maps/`.
- `web/static/polishedworld/js/pw_text.js:64` `showInText`: every message type but `room_contents` is shown in the text area, so an `xymap` message would be printed as text.

**The design notes that name the stage (OQ-XG10).** Housing §6 was read whole: BP4 (a plot is an authored room laid by a map module, a house that room's state in an attribute of its own, `db.structure`, which the prototype does not define) and BG6 agree with XG4 and XG6, and with §4 below — attributes a prototype does not name are left alone. Hunting, Projectile, Water, Farming, Fishing, Foraging, Forest, Light, Pottery, Rendering, Rest, Storage, Homunculus and the series handoff were read at the lines that name the stage. None asks anything of the foundation. Eleven of them keep fixtures out of *the wilderness* because a recycled shell keeps its tags and attributes (Evennia Reference §14.5–§14.6); that reason does not reach a grid room, which is still there when it is left (XG9), and whether it reaches the large surfaces is OQ-XG1's. Projectile RWP11 (coordinates replace the distance bands) and Hunting §7 and §9 (records and ranges keyed by coordinate) wait for the Hunting note's sounding. No proposal in any note is changed by this reading.

---

## 4. What was run

In the cloud sandbox, 2026-12-16: a bare `evennia --init` game on Evennia 6.1.0 (Python 3.13, SciPy 1.17.0, sqlite, no server started), a `GridRoom(XYZRoom, ExtendedRoom, Room)` on the bare game's `Room`, and a map of six rooms spawned six times. **A model, not the game:** none of the project's hooks ran. The scripts are outside git.

| At a new spawn | Outcome |
|---|---|
| An attribute, the key or a tag changed by hand on the room | written back from the prototype |
| An attribute changed, or a tag added, in the prototype | written |
| An object lying in the room | untouched |
| An attribute or a tag the prototype does not name | untouched |
| A hand-made exit (not an `XYZExit`) in a grid room, and one leading into it | untouched |
| **A tag or an attribute taken out of the prototype** | **stays on the room** |
| A room taken off the map | deleted; what lay in it is moved to its `home` |

**OQ-XG3 is answered:** XG6's assumption holds for writing and changing and does not hold for taking away (XGD2). XG-T7 holds the answer with a test.

Also seen:
- **The first spawn fell** with `settings.DEFAULT_HOME (= '#2') does not exist`: a database that has never been started has no Limbo (XGD7).
- **`XYZRoom.objects.get_xyz` raised `DoesNotExist` for a room that was there**, in a process that had not imported `typeclasses.gridrooms`; after the import it found it. The launcher's own spawn was not caught by this (a second spawn made no duplicates). Code that looks a grid room up by coordinate goes through `GridRoom.objects`.
- The `from_prototype` tag on a room is replaced at every spawn by one with a new hash; one remains.

**Not run:** a spawn against a running server, and when the grid is parsed after a reload (OQ-XG9; XG-T8). A step through a grid room with the project's hooks (XG-T4). `MapTransitionNode`.

---

## 5. Dependency graph

```
GF1  T1 ─> T2
GF2  T1 ─> T3 ─> T4
GF3  T4 ─> T5 ─> T6 ─> T7
GF4  T7 ─> T8 ─> T9 ─> T10
```

**The order the tasks are taken in is their number.** XG-T2 needs only XG-T1 and may be taken after XG-T4 if a session ends there.

**The mutants are given out here in blocks** (lesson 498): XG-T1 XGM1–XGM5, XG-T2 XGM6–XGM8, XG-T3 XGM9–XGM11, XG-T5 XGM12–XGM15, XG-T6 XGM16–XGM18, XG-T7 XGM19–XGM23. XG-T4 writes tests alone and has none. The runs are made in the cloud sandbox (Adam, 2026-11-24).

**Nothing is merged before XG-T9.** A task's *Shipped* line is written in the task's own turn.

**The names and the lines below are proposals.** Each is taken at its task's STOPP 0.

**The home clone carries an uncommitted change in `server/conf/settings.py`,** and XG-T1 writes in that file: XG-T1's command block says what to do with it before `git am`.

---

## 6. Component GF1 — The room and the installation

### Task XG-T1 — The grid's room, its exit and the installation
- **Goal:** the game can make a grid room and a grid exit that are the project's own (XG7, XGD9), and `evennia xyzgrid` is a command (XGD4).
- **Dependencies:** none.
- **Approach:** `requirements.txt` gains `scipy==1.17.0` with a comment that says why it is not `[extra]`. `server/conf/settings.py` gains `EXTRA_LAUNCHER_COMMANDS["xyzgrid"]`, `PROTOTYPE_MODULES += ["evennia.contrib.grid.xyzgrid.prototypes"]`, `XYZROOM_PROTOTYPE_OVERRIDE` and `XYZEXIT_PROTOTYPE_OVERRIDE`. New `typeclasses/gridrooms.py`: `class GridRoom(XYZRoom, Room)` and `class GridExit(XYZExit, Exit)`, each with a docstring that says which method comes from which parent and why no mixin is written (XG7). STOPP 0 takes the module's name, whether the exit lives in the same module, and where the minimap is turned off — the map's `options` (XG8's words) or the class as well.
- **Testing:** new `tests/test_grid_room.py`. The order is locked by reading which class each method resolves to: `return_appearance` and `get_display_name` from `XYZRoom`, `get_display_desc` from Extended Room, `at_object_receive`, `at_object_leave` and `at_object_creation` from `Room`; `at_failed_traverse` from `Exit` and `at_object_delete` from `ObjectParent` on the exit. The two prototype parents name the project's classes. A `GridRoom` made by `GridRoom.create` carries what `Room.at_object_creation` sets. `scipy` imports at the pinned version. Each class's note says which mistake it presses on.
- **Red before green:** the parent `xyz_room` names the contrib's `XYZRoom`.
- **Mutations (XGM1–XGM5):** the room's bases the other way round; the room's override left out; the exit's override left out; `GridExit`'s bases the other way round; the prototype module not in `PROTOTYPE_MODULES`.
- **In-game check:** in the shell, `pip show scipy` and `evennia xyzgrid help`; nothing to see in the game yet.
- **Commit:** `feat(grid): GridRoom, GridExit and the installation of XYZGrid (XG7, XGD4, XGD9)`
- **Shipped (Rev 2):** `8f49ebe` on `feature/world-grid-foundation`, tree `05b97b8`, parent `ddc7a5e`; the branch was made here, and a `git am` on a fresh clone, with the home clone's uncommitted `TREASURY_DBREF` line stashed and popped round it, gave the same tree. **Choices at STOPP 0** (Adam, 2026-12-16, each as recommended): (1) both classes in `typeclasses/gridrooms.py` — they are the contrib's pair, set by two neighbouring settings, and a family query sees only imported subclasses, so one import registers both. *Rejected:* `gridrooms.py` and `gridexits.py`, as `rooms.py` and `exits.py` are split — two imports to keep for the manager's sake. (2) The minimap off on the class alone, `map_display = False` on `GridRoom`: the contrib reads a kwarg, then the map's `options`, then the class (`xyzroom.py:453`), so a map that says nothing is off and one map can still turn it on. *Rejected:* the map's `options` alone, XG8's words — every new map must repeat it, and one that forgets shows a map the webclient has no pane for; both — the map's wins, and the class's line is dead on that map. (3) XGD9's wording paid in this docs commit with the *Shipped* line. *Rejected:* a patch of its own before the code — the status line touched twice. **Tests:** `tests/test_grid_room.py`, 16 in six classes — `TestGridRoomOrder` (6), `TestGridExitOrder` (4), `TestMinimapOff` (1), `TestPrototypesNameOurClasses` (2, through `search_prototype`, so a missing prototype module fails too), `TestGridRoomCreate` (2: `Room.at_object_creation` ran; `GridRoom.objects.get_xyz` finds it) and `TestScipyPin` (1: one `scipy==` line, no `evennia[` line, and the installed version equal to the pin). **Red before green:** with the prototype module listed and no overrides, the two prototype tests read `evennia.contrib.grid.xyzgrid.xyzroom.XYZRoom` and `…XYZExit`; the pin test failed on a `requirements.txt` without the line. The neighbours — `test_room_look`, `test_seeding`, `test_names_room_messages` and `test_arrival`, with the module — 124 tests, OK, in the sandbox. **Mutations:** `tools/mutants/xg_t1.toml`, XGM1–XGM5, all killed as predicted (1, 1, 1, 1, 2); a sixth, unnumbered, `map_display = True`, killed by `test_off_on_the_class`. The spec was not in `8f49ebe`; it followed in a commit of its own. **On the home machine** (Adam, 2026-12-16, Python 3.14): `pip install -r requirements.txt` installed `scipy-1.17.0` and `numpy-2.5.5` from cp314 wheels, `evennia xyzgrid help` listed the grid's commands, the module ran 16 OK, and `evennia reload` went through. Nothing is seen in the game yet. **Found:** XGM4 is shown by no method — no name is defined both by `XYZExit` and by `Exit` or `ObjectParent` — so only a test that reads the MRO kills it (§10).

### Task XG-T2 — The builders' grid commands
- **Goal:** a builder can `teleport` and `open` by coordinate and see a `map`; nobody has `goto` (XGD3).
- **Dependencies:** XG-T1.
- **Approach:** a cmdset of the project's own with `CmdXYZTeleport`, `CmdXYZOpen` and `CmdMap`, added in `CharacterCmdSet.at_cmdset_creation` after `super()`, so the two replace the defaults of the same key. STOPP 0 reads `CmdXYZTeleport.parse` and `CmdXYZOpen.parse` for what each does with an argument that is not a coordinate (the defaults' behaviour must stand in the nine rooms), and takes where the cmdset lives.
- **Testing:** a character's merged cmdset holds the contrib's classes at `teleport`, `open` and `map`, and nothing at `goto` or `path`; a player without the permission is refused all three; `teleport` by dbref and by name still works between two plain rooms.
- **Red before green:** `teleport` is the default's class.
- **Mutations (XGM6–XGM8):** the whole `XYZGridCmdSet` added; the cmdset added before `super()`; `CmdGoto` added alone.
- **In-game check:** taken with XG-T4's, when there is a map to teleport to.
- **Commit:** `feat(grid): the builders' grid commands, without goto (XGD3)`
- **Shipped (Rev 3):** `48cc121` on `feature/world-grid-foundation`, tree `5235e68`, parent `f344d01`; a `git am` on a fresh clone, with the home clone's uncommitted `TREASURY_DBREF` line in place, gave the same tree — the patch does not touch `settings.py`, so nothing was stashed. **Read at STOPP 0:** both contrib `parse` methods (`commands.py:93`, `:138`) take an argument for a coordinate only when it holds all of `(`, `)` and `,`; otherwise each searches by name or #dbref globally, as the defaults do (`building.py:3851`, `:1642`), and neither overrides `func`. They call `MuxCommand.parse` rather than `super()`, the same here, since the project's `Command` has no `parse` of its own; two of their messages go by `self.caller.msg` rather than `self.msg`. No key in `world/seed_data.py` holds the three characters, so the defaults' behaviour stands in the nine rooms without a wrapper. `CmdMap`'s `perm(Builders)` is read as `Builder` (`lockfuncs.py:130`). **The choice at STOPP 0** (Adam, 2026-12-16, as recommended): `GridCmdSet` in a new `commands/grid_commands.py`, added by `CharacterCmdSet` right after `super()` — the project's `commands/<area>_commands.py` pattern, one class for the tests and mutants to name, and XGM6 a clean swap. *Rejected:* the three commands added straight to `CharacterCmdSet` — no unit for XGD3's *one new cmdset*; the set in `typeclasses/gridrooms.py` — commands among typeclasses. **Tests:** `tests/test_grid_commands.py`, 10 in three classes — `TestTheCharacterSet` (4: the class at `teleport`, `open` and `map`, a test each, and nothing at `goto` or `path`; read from a built `CharacterCmdSet`, as the project's other cmdset tests do), `TestWhoMayUseThem` (2: a player refused all three, a builder admitted, through `Command.access`) and `TestPlainRooms` (4: `teleport` by #dbref and by name, an object teleported by name, `open` by name, between two plain rooms). **Red before green:** the three class tests and both lock tests failed — `teleport` and `open` were the defaults' classes and nothing answered `map`; the four plain-room tests passed on the defaults. The twenty-seven modules that build the character's cmdset, 892 tests, OK in the sandbox; the full suite is XG-T9's. **Mutations:** `tools/mutants/xg_t2.toml`, in the code commit, XGM6–XGM8, all killed as predicted (1, 2, 1). **On the home machine** (Adam, 2026-12-16): the module and XG-T1's ran 26 OK, and `evennia reload` went through. Nothing is seen in the game until XG-T4.

---

## 7. Component GF2 — The map

### Task XG-T3 — The first map
- **Goal:** `world/maps/alpha_north.py` is a map module the contrib can parse, with every room's own data in its prototypes (XG4–XG6, XGD5).
- **Dependencies:** XG-T1.
- **Approach:** new package `world/maps/` and the module, with `MAP`, `PROTOTYPES` and `XYMAP_DATA` (Z coordinate `alpha_north`, `options` with nothing about the minimap, which is off on `GridRoom` — XG8, XG-T1's STOPP 0, Rev 2). A wildcard prototype states every field of the room's own data at its default (`is_haven`, `is_indoor`, `start_distance`, the descriptions), and a room's own prototype states what differs. The node the seed's exit reaches has no link to the south. STOPP 0 takes the map's size and shape (small: of the order of a dozen rooms), the rooms' names and descriptions against the Tone Guide, which seasonal descriptions are written now, and whether any room carries `creature_spawn` (proposed: none in the first map).
- **Testing:** new `tests/test_grid_map.py`, with no database: the module parses with `XYMap`; it is at most 25 × 25 (XG5); every node resolves a prototype that states each field in the list XG-T7 owns; the node of the join exists and has no south link; no room carries `creature_spawn` unless the test names it.
- **Red before green:** the module does not exist.
- **Mutations (XGM9–XGM11):** a field dropped from the wildcard prototype; a south link drawn at the join; a row added that makes the map 26 wide.
- **In-game check:** none; the map is not spawned until XG-T4.
- **Commit:** `feat(grid): the first grid map, alpha_north (XGD5)`
- **Shipped (Rev 4):** `21bc205` on `feature/world-grid-foundation`, tree `2790522`, parent `48cc121`; a `git am` on a fresh clone, with the home clone's uncommitted `TREASURY_DBREF` line in place, gave the same tree, between `git stash` and `git stash pop`, since the patch touches `settings.py` (below). **The choices** (Adam, 2026-12-16, each as recommended). *STOPP 0:* a 4 × 4 map of twelve rooms, with a ring in the middle and three dead ends, the join at (1,0) on the bottom row; `ROOM_OWN_DATA` in `world/maps/__init__.py`, holding `is_indoor`, `is_haven`, `thermal_regime`, `start_distance`, `spawn_creatures`, `spawn_wait` and the four `desc_<season>` — the six attributes the seed writes on the nine rooms (`world/seeding.py` `_seed_rooms`), three more than this task's approach named, and the seasons Extended Room reads; tags are XG-T7's; a `desc_winter` for every room, the other seasons empty, which Extended Room reads as none (`extended_room.py` `get_stateful_desc` takes `desc_<state>` with `or`); no room with `creature_spawn`. *Rejected:* all four seasons now, forty-eight texts in one task; none, which would leave XG-T4's seasonal test without a map to read. *STOPP 1:* an upland someone farmed and left — The Stile, Old Field, Thorn Hedge, Fallen Byre, Dry Pond, Sheepfold, Bracken Slope, Birch Stand, Holloway, Cairn, Open Heath and Shepherd's Lee — checked against the Tone Guide (§5, §8); the pond is dry because water is a node (`world/water.py`), and no text names anything harvestable, so the Birch Stand's trees and the Cairn's and the Old Field's stones are candidates for XG-T6; no directions in the prose but the Stile's south, the Meadow. *Rejected:* exits named in the prose as the nine rooms do — a changed link would make a description false with no test to see it. **Read while building, for Evennia Reference at XG-T10:** a room's own prototype is used *instead of* the wildcard (`xymap.py:521`), so each room names the wildcard as its `prototype_parent`, and flattening merges `attrs` key by key (`spawner.py` `_inherit_attrs`) and moves `desc` into them; flattening searches for a parent named by key (`xyz_room`) without `no_db` (`spawner.py:245`), so the map's tests read the database, read only; `XYMap` given a module path raises in 6.1.0 (`xymap.py:363`, `.get` on the string), and the grid never gives it one — it reads `XYMAP_DATA` and passes a dict (`xyzgrid.py:125`, `:172`). **Also in the commit:** the comment over the XYZGRID settings named a setting, `XYZGRID_MAP_LIST`, that Evennia does not have; it now says that maps are added with `evennia xyzgrid add` and kept by the grid's script (`xyzgrid.py:39`, `db.map_data`). **Tests:** `tests/test_grid_map.py`, 10 in six classes — the module parses as the grid reads it and its Z coordinate (2), at most 25 × 25 (1), prototypes and nodes on the same coordinates (1), every room states every field of the list and is a `GridRoom` (2), the join exists with no south link (1), and every room has its own winter, none spawns creatures and no name holds `(`, `)` and `,` together (3). **Red before green:** `world.maps` did not exist. The module with `tests.test_grid_room`, `tests.test_grid_commands` and `tests.test_seeding`, 73 OK in the sandbox. **Mutations:** `tools/mutants/xg_t3.toml`, in the code commit, XGM9–XGM11, all killed as predicted (1, 2, 3). XGM10 is not seen by the join test: the join is on the bottom row, so a node drawn below it is a new row 0, every row moves up by one, and (1,0) is the new node with its link north alone. The match test and the winter test see it; the spec says so. XGM11's unlinked node at (25,4) has no prototype of its own, so the same two fail beside the size test. **On the home machine** (Adam, 2026-12-16): tree `2790522`, the `TREASURY_DBREF` line in place, 10 OK. Nothing is spawned until XG-T4.

### Task XG-T4 — The map in a database, walked
- **Goal:** the tests can spawn a map, and a step through a grid room runs what a step through a plain room runs.
- **Dependencies:** XG-T3.
- **Approach:** a test helper that makes the grid script, adds a map from a module or a dict and spawns it, as the contrib's own tests do (`xyzgrid/tests.py`), and that imports `typeclasses.gridrooms` before any lookup (§4). No production code is expected; whatever the walk shows to be missing is mended here, in a commit of its own, or handed on with a line.
- **Testing:** new `tests/test_grid_walk.py`: the spawned rooms are `GridRoom` and the exits `GridExit`; a character walks through a grid exit and both rooms push their panels; the creatures' turn is told of the arrival; `world.haven` and `world.distance.start` read the prototype's values; the project's `look` renders the room with no map line; a collapsed character at a grid exit hears one reason and not two (XGD9); the seasonal description follows the season.
- **Red before green:** not applicable to a task of tests; each test is shown to fail against the mutant its note names, by hand, once.
- **In-game check:** on the home machine, after `evennia xyzgrid init`, `add world.maps.alpha_north`, `spawn` and `evennia reload`: a builder `teleport`s to a coordinate, `look`s, walks the map's edge to edge, and `map` shows it. This is the first time the grid is seen in the game; BACKLOG *Webclient: the grid's minimap has no pane* names this moment as its trigger and is not taken here (XG8).
- **Commit:** `test(grid): a spawned map walked with the project's hooks`

---

## 8. Component GF3 — The seed's grid pass

### Task XG-T5 — The seed joins the map to the Meadow
- **Goal:** `seed_world()` lays an exit north from the Meadow into the map and one back, and passes a map that is not spawned (XG3, XGD7).
- **Dependencies:** XG-T4.
- **Approach:** `world/seed_data.py` gains the two exits with a coordinate as one end; `world/seeding.py` gains a grid pass, run last, that resolves a coordinate through `GridRoom.objects`. For a map with no room in the database the pass lays nothing, counts the map under a fifth key of the summary and logs the command that is missing; for a map that is spawned, a coordinate the seed names and cannot find raises. The exits are the project's `Exit`, not `GridExit`: they are not the map's, and a spawn leaves them (§4). STOPP 0 reads who reads the summary (`at_initial_setup`, the tests, the runbook's lines) and takes the key's name and the log line's words.
- **Testing:** `tests/test_seeding.py`, new classes: with the map spawned, both exits exist once and a second seed makes none; with no map spawned, the seed returns, the count says one map passed, and the nine rooms are whole; with the map spawned and the join's node missing, the seed raises; after a second spawn the two exits still stand.
- **Red before green:** the Meadow has one exit.
- **Mutations (XGM12–XGM15):** the lookup through `XYZRoom.objects`; the unspawned map raising; the missing node passed over in silence; the exits made as `GridExit`.
- **In-game check:** from the Meadow, `north` leads into the map and `south` leads back; in the webclient both rooms' panels follow.
- **Commit:** `feat(seed): the grid's first map is joined to the Meadow (XG3, XGD7)`

### Task XG-T6 — The seed lays objects by coordinate
- **Goal:** an object that stands in a grid room is laid by the seed, keyed by its coordinate (XG6, XG9).
- **Dependencies:** XG-T5.
- **Approach:** `world/seed_data.py` gains node rows whose room is a coordinate, with a seed id that carries it; `_seed_nodes` resolves either kind of room. STOPP 0 takes which nodes the first map holds (pillar 1: each a natural source, with its sink named), the seed id's form, and what `home` such an object is given — §4 shows that an object whose room is taken off the map lands at its `home`.
- **Testing:** the nodes stand in their rooms once; a second seed lays none; a second spawn leaves them; `forage` finds one through `location.contents` as in a plain room.
- **Red before green:** the grid rooms hold nothing.
- **Mutations (XGM16–XGM18):** the seed id without its coordinate; the lookup through `XYZRoom.objects`; a node laid again at every seed.
- **In-game check:** `forage` in a grid room with a node, and in one without.
- **Commit:** `feat(seed): resource nodes in grid rooms, keyed by coordinate (XG6, XG9)`

### Task XG-T7 — What the map no longer says is taken away
- **Goal:** after a spawn and a seed, a grid room carries no flag and none of its own data that its prototype does not state (XGD2), which closes OQ-XG3.
- **Dependencies:** XG-T6.
- **Approach:** in the seed's grid pass, for every room of a spawned map: read the room's prototype from the grid (`XYMap.get_node_from_coord`), remove each tag in the category `room_flag` the prototype does not hold, and each attribute in a named list the prototype does not hold. A seeded object whose coordinate is no longer on the map is handled here too. STOPP 0 takes the list (the room's own data XG6 names, and nothing a house, a fight or a sweep writes — Housing BP4 depends on that), where the list lives so XG-T3's test reads the same one *(Rev 4: taken at XG-T3 — `world.maps.ROOM_OWN_DATA`, ten attributes; what it holds may still change here)*, what is done with the stranded object (deleted, or reported), and whether the pass says what it removed.
- **Testing:** in the test database, a real second spawn from a changed map dict: a room that lost `creature_spawn` has lost the tag after the seed; one that lost a winter description has lost the attribute; an attribute outside the list stays; a tag in another category stays; a room that kept its flag keeps it; a second seed removes nothing more.
- **Red before green:** the tag is still on the room — the row in §4, as a test.
- **Mutations (XGM19–XGM23):** the pass skipped; every `room_flag` tag removed, held or not; every attribute outside the list removed too; the prototype read from the wrong coordinate; the list emptied.
- **In-game check:** a room is given `creature_spawn` in the module, spawned and seeded, then the line is taken out, spawned and seeded again; `@py` reads the room's tags after each.
- **Commit:** `feat(seed): the grid pass removes what a prototype no longer states (XGD2, OQ-XG3)`

---

## 9. Component GF4 — Deploy and the close

### Task XG-T8 — The deploy step, and the grid on a running server
- **Goal:** the Alpha Runbook says how a grid is deployed on a fresh database and on one that runs (XG4), and OQ-XG9 has an answer that was measured.
- **Dependencies:** XG-T7.
- **Approach:** docs on `main`, the Alpha Runbook §7: the order on a fresh database (migrate, start, `xyzgrid init`, `add`, `spawn`, reload, the seed once more) and on a running one (backup, `pip install -r requirements.txt`, `spawn`, reload, the seed), the prompt `spawn` asks, and a receipt for each step. Before it is written, in the sandbox on the feature branch with a started server: a spawn beside the running server, what a connected character in a grid room sees across it, and when and for how long the grid is parsed at a reload. STOPP 0 takes whether the server is stopped for a spawn or reloaded after it.
- **Testing:** none of its own; the runbook's lines are run as written, in the sandbox, before they are committed.
- **In-game check:** the protocol for the whole foundation, written here and played at XG-T9.
- **Commit:** `docs: the grid's deploy step (Alpha Runbook; XG4, OQ-XG9)`

### Task XG-T9 — The suite, the protocol and the merge
- **Goal:** the branch is merged and tagged.
- **Dependencies:** XG-T8.
- **Approach:** the whole suite in parallel on the branch; the mutants of XG-T1–XG-T7 killed again; the protocol played in one sitting on the home machine, telnet and webclient; the merge by merge commit; the tag, and whether it is the tag L6.1 deploys, at STOPP 0.
- **Commit:** the merge.

### Task XG-T10 — The documents
- **Goal:** the registers say what was built.
- **Dependencies:** XG-T9.
- **Approach:** docs on `main`. The lesson candidates carried from the design session and from this one (§10) into the Lessons register; World Grid Design (XG6's assumption, the OQs the foundation closed); the System Map (the seed's grid pass, the two classes); Testing Reference (the grid helper); roadmap *Next* (the atlas spike, sub-step 3); BACKLOG searched for what the foundation triggers; a dated line in each of the eleven design notes whose *wilderness* line gives recycling as its reason (§3), saying that a grid room is not recycled (XG9) and changing no proposal; HANDOFF, README and this document **DONE**. `docs/board.md` is Adam's.
- **Commit:** `docs: close out Stage 6's foundation (XG-T10)`

---

## 10. Carried to the close

**Open questions** are in `docs/PolishedWorld_World_Grid_Design.md` §5: OQ-XG11 (`goto` and `path` for players) is new with this document; OQ-XG9 is XG-T8's; OQ-XG3, OQ-XG6 and OQ-XG10 are closed there at Rev 2.

**Lesson candidates,** written into the register at XG-T10. Six from the design session, as its handoff carried them: a source reading made before a stage is read again after it, against what the stage built; a page marked *latest* does not say which version it describes; the questions a session inherits may rest on a shape that is itself a candidate; notes that ask to be read at a session are found by searching for the session's name before the locks; where a state is stored is read in the file before it is said; BACKLOG is searched before a new entry is promised. Four from this session, and after them those its tasks add (5 at XG-T1, 6 at XG-T2, 7 and 8 at XG-T3):
1. A trial of what a tool writes also tries what it takes away: OQ-XG3 asked whether a second spawn writes a prototype's tags, and the fault was in the tag it should have removed.
2. When a contrib's class replaces one of the project's, the project's class is read too: the design note read `XYZExit` as a `DefaultExit` and did not open `typeclasses/exits.py` (XGD9).
3. A manager's family query sees only the subclasses the process has imported: a room that was there was `DoesNotExist` (§4).
4. A step that needs the database's first start is found by running it on a database that has never started (XGD7).
5. A base order that no method shows today is held by a test that reads the MRO: `GridExit`'s two parents define no name in common, so XGM4 changed nothing a method could see (XG-T1, Rev 2).
6. A command that tells a coordinate by the characters it holds reads any name with those characters as one: a room named with `(`, `)` and `,` is reached by #dbref, and the seed's names were read for them before the default's behaviour was said to stand (XG-T2, Rev 3).
7. A mutant a decomposition names is worked through on the shape that was chosen, not the one that was imagined: on a map whose join is on the bottom row, a link south moves the whole map, and the test written for it cannot see it (XGM10, XG-T3, Rev 4).
8. A setting a comment names is searched for in the framework before the comment is written: `XYZGRID_MAP_LIST` stood in `settings.py` from XG-T1 to XG-T3 and does not exist (XG-T3, Rev 4).

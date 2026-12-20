# PolishedWorld — World Grid Design (Stage 6: the three contribs read together, the grid measured, and the decisions the decomposition is built on)

> **Rev 17 · 2026-12-20** — dated notes, docs only, on `main`, in the commit that closes the large surfaces (`docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 14, LS-T12), with README Rev 205. XG10 is built — the peninsula's five cells as five maps, merged as `623268e`, PR #51, tagged `alpha-20261220` and deployed on the alpha's box — §6 says the stage's fourth sub-step is done and its fifth, the frontier, has no decomposition; and OQ-XG11's entry is read and not taken. No lock is changed.
> **Rev 16 · 2026-12-19** — a dated note, docs only, on `main`, with `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 12 (LS-T10), the Alpha Runbook Rev 32 and README Rev 201. §3 gains the peninsula measured on the alpha's box: 2,376 generated rooms over five maps spawned in 788.6 s, about twice the sandbox's, and the six maps read at the first `look` in 4.2 s. No lock is changed.
> **Rev 15 · 2026-12-18** — dated notes, docs only, on `main`, with `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 1 (new), the Atlas note Rev 8, `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 4, Evennia Reference Rev 56, roadmap Rev 125, BACKLOG Rev 184, `docs/system_designs/HANDOFF.md` Rev 50 and README Rev 190. **The large surfaces are decomposed** (LSD1–LSD17, LS-T1–LS-T12). XG10 gains what the decomposition's trials showed: the peninsula rasterised is 2,377 rooms, 2,376 with the settlement's square left out, and **a map's origin is its least room less one step, not the least of its rooms and edge nodes** (Appendix A's finding, held as a rule, would move every room when a neighbour is opened). XG5's note names the test's lines as they stand. §6 says what is next. No lock is changed.
> **Rev 14 · 2026-12-18** — a dated note, docs only, on `main`, with `docs/PolishedWorld_Biome_Fragments_Decomposition.md` Rev 1 (new), `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 2, the Atlas note Rev 7, Evennia Reference Rev 55, roadmap Rev 123, BACKLOG Rev 182, `docs/system_designs/HANDOFF.md` Rev 48 and README Rev 181. §6: the fragment library is decomposed by itself and first; the large surfaces' decomposition follows it. No lock is changed.
> **Rev 13 · 2026-12-18** — dated notes, docs only, on `main`, with `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 1, the Atlas note Rev 6, Evennia Reference Rev 54, roadmap Rev 122, BACKLOG Rev 181, Lessons Rev 42 (813–815), `docs/system_designs/HANDOFF.md` Rev 47 and README Rev 180. The biome fragment library's design session was held before the large surfaces' decomposition, from that decomposition's handoff and at Adam's choice (Biome Fragments Design BF1–BF11). XG10 gains a note: what a generated map writes into a room's prototype is the place's facts, and the room's words are looked up when it is looked at (BF1). XG6 gains a note: five facts join a room's own data when they are built (BF9). §6 gains a note. No lock is changed.
> **Rev 12 · 2026-12-18** — **OQ-XG1 is answered**, docs only, on `main`, with the Atlas note Rev 5, Evennia Reference Rev 53, roadmap Rev 121, BACKLOG Rev 180, Lessons Rev 41 (810–812), `docs/system_designs/HANDOFF.md` Rev 46 and README Rev 179. Stage 6's fourth sub-step was held as a design session from a handoff, one STOPP at a time, each taken by Adam as recommended. **A new lock, XG10:** the large surfaces are grid maps generated from the atlas, one to an open cell, in one world frame, a cell's border crossed anywhere by an edge node — tried in the sandbox (Appendix A). **XG5 is changed:** its ceiling is 625 rooms to a map whatever the map's shape, since what a map costs follows its rooms and not its extent. OQ-XG7 and OQ-XG8 are closed, since no second kind of room is chosen; OQ-XG11, the *Home* line, §1, §3, §6 and §7 gain notes. The room size has a leaning and a trigger, not a lock (Atlas QQ2b). Read against `e455a66` (tree `3de4756`) and Evennia `v6.1.0`.
> **Rev 11 · 2026-12-18** — dated notes, docs only, on `main`, with the Atlas note Rev 4, roadmap Rev 120, BACKLOG Rev 179, `docs/system_designs/HANDOFF.md` Rev 45 and README Rev 177. OQ-XG2 is answered for the scale — 1 km a pixel on Adam's world, Knagoz (Atlas QQ2a) — and its other half, the room size and so the rooms to a cell, moves into OQ-XG1 (Atlas QQ2b). XG2's sub-step 3 is done. No lock is changed.
> **Rev 10 · 2026-12-18** — a dated note, docs only, on `main`, with the Atlas note Rev 3, BACKLOG Rev 178, `docs/system_designs/HANDOFF.md` Rev 44 and README Rev 176. OQ-XG2: the atlas spike's generic half is run in Claude's sandbox, by `tools/atlas_probe.py` (merged as `223eece`, PR #49); the scale stays open and waits for Adam's export. No lock or question is changed.
> **Rev 9 · 2026-12-17** — two dated notes, docs only, on `main`, with the Alpha Runbook Rev 29, Launch Minimum Rev 5, `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 14, roadmap Rev 119, BACKLOG Rev 177, `docs/system_designs/HANDOFF.md` Rev 43 and README Rev 174. `feature/oq-xg12` is merged — `de0419c` (PR #48, tree `5d1ceee`, parents `e046528` and `bce85b8`) — so OQ-XG12's note and §6 no longer say it waits; no new tag, since nothing the game runs changed after `alpha-20261217`. Adam chose L6.1, which was run the same evening on that tag. No lock is changed.
> **Rev 8 · 2026-12-17** — dated notes, docs only, on `main`, with Evennia Reference Rev 51, Lessons Rev 39 (803), `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 13, roadmap Rev 118, `docs/system_designs/HANDOFF.md` Rev 42 and README Rev 173. **OQ-XG12 is closed:** a test holds the deploy path — a map added from its module keeps a room's dict and list through a first and a second spawn, and the creatures' spawner fills the room from them — and `world/maps/__init__.py` lifts its prohibition for maps added from their module, with a test of the form on every map (`feature/oq-xg12`, `bce85b8`, tree `bafe311`, pushed, not merged). XG6's assumption and §6 gain notes. No lock is changed.
> **Rev 7 · 2026-12-17** — two dated notes, docs only, on `main`, with roadmap Rev 117, BACKLOG Rev 176, `docs/system_designs/HANDOFF.md` Rev 41 and README Rev 172. **OQ-XG12 is narrowed by a trial in the sandbox:** a map added from a module keeps a dict and a list in its prototypes through a first and a second spawn, since the grid reads the module again at every load; the fault is a map added as a dict. What is left — a test for the deploy path, and whether the maps package's prohibition is lifted — is next. §6: the atlas spike waits (Adam, 2026-12-17). No lock is changed.
> **Rev 6 · 2026-12-17** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 11 (XG-T10a), after the foundation's merge `3f3fb7c` (PR #47, tagged `alpha-20261217`): XG6's assumption says what was built and where XG6 was built otherwise (the seed id, OQ-XG12); OQ-XG3 held; OQ-XG9 seen on the home machine; §6 says the foundation is built and the atlas spike is next. No lock is changed; OQ-XG12 stays open.
> **Rev 5 · 2026-12-17** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 9 (XG-T8 shipped), the Alpha Runbook Rev 27 and README Rev 168. **OQ-XG9 is answered:** the grid is loaded at the first thing that asks for it after a reload, not at the reload, and holds the reactor while it is (53 ms and 106 ms for `alpha_north` and a 25 × 25 test map). §3 gains a note: its parse figure for 625 rooms (2.4 s) is not reproduced in the sandbox (28–46 ms), and its last bullet's *at a server reload* is not what happens. No lock is changed.
> **Rev 4 · 2026-12-16** — a dated note, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 8 (XG-T7 shipped) and README Rev 167. **OQ-XG12 is added** (a dict or a list in a map's prototype reaches the room empty). No lock is changed.
> **Rev 3 · 2026-12-16** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 2 (XG-T1 shipped) and README Rev 161. XGD9, proposed at Rev 2, is locked (Adam, 2026-12-16, A): §2.1's note says so. XG8 gains a note: the minimap is off on `GridRoom` rather than in each map's options. The Rev 2 line is left as written. No lock is changed.
> **Rev 2 · 2026-12-16** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 1 (the foundation decomposed: XGD1–XGD9, XG-T1–XG-T10), Evennia Reference Rev 49, roadmap Rev 115, BACKLOG Rev 173, `docs/system_designs/HANDOFF.md` Rev 39 and README Rev 160. **OQ-XG3 is answered** in the sandbox: a second spawn writes and changes what a prototype states and does not take away what a prototype stops stating, so XG6 stands with an addition — the seed's grid pass removes it (XGD2). **OQ-XG6 and OQ-XG10 are closed** (XGD3; the fifteen notes read). **OQ-XG11 is added** (`goto` and `path` for players). §2.1 gains a note: the project's `Exit` was not read here, and a grid exit is proposed as `GridExit(XYZExit, Exit)` (XGD9, put to Adam). §6 and §7 gain notes. No lock is changed.
> **Rev 1 · 2026-12-16** — first version, docs only, on `main`, with Evennia Reference Rev 48, roadmap Rev 114, BACKLOG Rev 172, the Atlas note Rev 2, `docs/system_designs/HANDOFF.md` Rev 38 and README Rev 159. Written from Stage 6's design session, the one roadmap *Next* named at Rev 113: its four open questions and a fifth the session put before them, taken by Adam on 2026-12-16, one STOPP at a time, each as recommended. Nine locks, **XG1–XG9**. Read against `c7ce1cc` (tree `7c243e1`) and Evennia `v6.1.0`, the repository's pin (`requirements.txt:5`); measured in a sandbox on a bare game, not on the project's. **In short:** XYZGrid is the base and is built first, with Extended Room by inheritance; the wilderness contrib is not taken up now, because its step runs none of the hooks Stage 5 is built on (§2.4); the grid carries a hand-built frontier and does not carry every coordinate of an atlas cell as a room (§3); so the large surfaces stay open (OQ-XG1), and with them the wilderness half of the shared room base and resources as coordinate data. Nothing is built.
> **Canonical:** `docs/PolishedWorld_World_Grid_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (a stage, before its decomposition), as `docs/PolishedWorld_Combat_Design.md` is for Stage 5.
**Home:** roadmap *Stage 6 — Wilderness / XYZ grid + dynamic world scaling* and the decision log's *[OPEN] Stage 6 world architecture* (*[RESOLVED]* since roadmap Rev 121).
**When to read:** when Stage 6's foundation is decomposed (§6, sub-step 2); when the atlas's scale is decided (Atlas QQ2; OQ-XG2); when the large surfaces are decided (OQ-XG1); when the Hunting note is sounded after this stage (roadmap *Hunting, after this stage*); before anyone proposes the wilderness contrib again (§2.4).
**Source of the earlier reading:** `docs/PolishedWorld_Evennia_Reference.md` §14, read 2026-08-14, before Stage 5. This note does not repeat it; §14.9–§14.11 there hold what this session added.

---

## 1. What the session found, in short

1. **The three contribs work together unevenly.** Extended Room and XYZGrid go together by inheritance, and a grid room is a real room that is moved into with `move_to`, so every hook Stage 5 hangs on a room and on a move runs (§2.1). Extended Room and Wilderness share a hook but not a storage (§2.2). XYZGrid and Wilderness have no bridge (§2.3).
2. **The wilderness contrib walks past Stage 5.** Its step is not a `traverse`, it sets the location with no hook, it recycles a room that holds no account, it keeps a room's data on a shell that serves other coordinates, and it writes its own lines from `key` (§2.4). Each can be mended with classes of the project's own on the map provider; together that is most of the contrib written again.
3. **The grid's limit is the build and the reload, not the step.** A step costs 2–3 ms whatever the map's size. A map of 2,500 rooms takes over eight minutes to spawn, four to spawn again unchanged, ten seconds to parse after a reload, and a pathfinding matrix of 75 MB that grows with the square of the rooms (§3).
4. **So the shape is decided in two parts.** The grid, for what is drawn by hand, is decided and built first (XG1, XG2). What carries the large surfaces is not decided and waits for two things that can be measured: this session's figures and the atlas's scale (OQ-XG1, OQ-XG2). *(2026-12-18, Rev 12: decided — grid maps generated from the atlas, XG10.)*

---

## 2. Source reading: how the three contribs work together

Evennia `v6.1.0`, `evennia/contrib/grid/{extended_room,xyzgrid,wilderness}`; the project at `c7ce1cc`. The contribs' pages on evennia.com are the *latest* documentation and name no version, so the source at the tag is what is cited.

### 2.1 Extended Room and XYZGrid: by inheritance

The project's room is already an Extended Room: `class Room(ObjectParent, ExtendedRoom, DefaultRoom)` (`typeclasses/rooms.py:59`). A grid room is `class GridRoom(XYZRoom, Room)`. The grid's rooms take their typeclass from the prototype parents `xyz_room` and `xyz_exit`, which `settings.XYZROOM_PROTOTYPE_OVERRIDE` and `XYZEXIT_PROTOTYPE_OVERRIDE` extend (`xyzgrid/prototypes.py:21`, `:26`); the contrib's page says the class must inherit `XYZRoom`, and that `BASE_ROOM_TYPECLASS` does not reach a grid room.

- **The description.** `XYZRoom.return_appearance` begins with `super().return_appearance` (`xyzroom.py:447`), which reaches `DefaultRoom`'s and so Extended Room's `get_display_desc`. Evennia Reference §14.7 said so in August and it stands.
- **The hooks.** A grid room is a stored object and an `XYZExit` is a `DefaultExit`, so a step is a `move_to` with `move_type="traverse"`. `Room.at_object_receive` and `at_object_leave` (`typeclasses/rooms.py:382`, `:425`) come by inheritance: the creatures look about, a pursuit is set, the pair's distance rows are struck, the room is pushed to the webclient. `Character.at_pre_move` and `at_post_move` (`typeclasses/characters.py:2614`, `:2700`) run as on any exit. *(2026-12-16, Rev 2: the project's own `Exit` was not read here. It carries `at_failed_traverse` (`typeclasses/exits.py:28`), which keeps Evennia's second reason from a body that has collapsed or lies, and `ObjectParent.at_object_delete`; a bare `XYZExit` has neither. The foundation's decomposition proposes `GridExit(XYZExit, Exit)`, set by `XYZEXIT_PROTOTYPE_OVERRIDE` (XGD9).)* *(2026-12-16, Rev 3: locked by Adam, A, and built in XG-T1, `typeclasses/gridrooms.py`.)*
- **The look reaches the map.** `world/room_text.room_look` sends the description by `char.at_look(room, …)` (`world/room_text.py:199`), which calls the room's `return_appearance`; so `XYZRoom`'s is run, and its map goes out as a message of its own, `{"type": "xymap"}`, from inside that call (`xyzroom.py:516`) — before the description, which `room_look` sends when the call returns. `room_look` takes the grid room for a project room, since it inherits `Room` (`world/room_text.py:196`).
- **The name.** `XYZRoom.get_display_name` (`xyzroom.py:376`) does not call `super()`. `Room.get_display_name` (`typeclasses/rooms.py:281`) adds nothing of its own today, so nothing is lost; a Builder sees `[#id(x,y,z)]` after the name. If the project's room ever names itself, the grid room will not follow without a method of its own.
- **Not read:** how the webclient shows a message whose type it does not know. Nothing under `web/` names `xymap`.

### 2.2 Extended Room and Wilderness: the behaviour, not the storage

`WildernessRoom.get_display_desc` (`wilderness.py:620`) is the hook Extended Room overrides; it answers from `ndb.active_desc` when the map provider set one (`:628`) and otherwise falls through. A room state is a Tag and a seasonal description an Attribute, on a room object that is re-pointed at other coordinates, so they follow the shell and not the place (Evennia Reference §14.5, which stands).

### 2.3 XYZGrid and Wilderness: no bridge

The wilderness is not a Z-map. The grid's page gives a hand-made exit as the way between a grid room and any other room (`open`, in both directions), with a warning: an exit in a grid room that bears one of the grid's direction names is deleted at the next `evennia xyzgrid spawn`. The wilderness's page says there is no command to enter it; `enter_wilderness` is called by the project's own code.

### 2.4 The wilderness contrib against Stage 5

Evennia Reference §14.4–§14.6 were written before Stage 5. Read now against what the stage built:

1. **The step is not a `traverse`.** `WildernessExit.at_traverse` calls `traversing_object.at_pre_move(None)` and `at_post_move(None)` (`wilderness.py:710`, `:724`), with no `move_type`, so the hooks see the default, `"move"`. Every refusal in `Character.at_pre_move` asks `move_type == "traverse"`: the collapsed body (S3.4), the body that lies on the ground (DR10 (4)), and the free exchange a body pays for leaving under attack (SR3). None would run. `Creature.at_pre_move` asks the same (`typeclasses/creatures.py:302`). In `at_post_move` the look is sent, and the fatigue of a step taken overloaded (W3.2) is not charged.
2. **The room's hooks do not run.** `WildernessScript.move_obj` sets `obj.location = None` and then `obj.location = room` (`wilderness.py:332`, `:360`). The field's setter (`evennia/objects/models.py:307`) moves the object between the two contents caches and calls no hook. So `Room.at_object_receive` and `at_object_leave` would not run, whatever class the map provider names: no `creature_turn.came_in`, `look_about_soon` or `left`, no `distance.strike`, no `client_state.push_room_soon`, no sweep of expired corpses.
3. **A room with no account in it is recycled.** `_destroy_room` keeps a room only for an object with `has_account` (`wilderness.py:428`), or for any object when `preserve_items` is set. A statue — a character whose player has logged out (`typeclasses/characters.py:608`) — and a creature alone are neither: their `location` is set to `None` until someone stands on their coordinate. `world/creature_turn.py` reads a `.location` in ten places, a creature's home is a room, and a room counts its creatures by `db_home` (`typeclasses/scripts.py:238`).
4. **A room's own data follows the shell.** `room.db.is_haven` (`world/haven.py:81`) and `room.db.start_distance` (`world/distance.py:23`) are Attributes, the `creature_spawn` flag is a Tag, and the pair's distance table is on the room's `ndb`; none is touched when a shell is re-pointed. It is §14.5's rule, met by four things that did not exist when it was written.
5. **The lines are the contrib's.** `at_traverse` tells the room `"{} leaves to {}"` and `"{} arrives from {}"` with `traversing_object.key` and the coordinates (`wilderness.py:713`, `:720`): a name where the project shows a stranger by description (Names), and a pair of numbers where it names a direction.

**What mending it would take.** The map provider names the room and exit classes (`room_typeclass`, `exit_typeclass`, `wilderness.py:735–736`), so each point has a place to be mended: an exit that passes `move_type="traverse"` and the project's lines, a `move_obj` that calls the room's hooks, a recycling rule that keeps statues and creatures, and the four kinds of room data keyed by coordinate. Together that leaves the contrib's script and its coordinate table and replaces the rest.

---

## 3. The measurement

**A model, not the game.** A bare game made with `evennia --init` on Evennia 6.1.0 (`pip install "evennia[extra]==6.1.0"`, which brought Python 3.13.18, Django 6.0.11 and SciPy 1.17.0), SQLite, two cores, no server running: Limbo made by `initial_setup`, the grid driven from scripts that call `XYZGrid.add_maps`, `reload` and `spawn` and `XYMap.parse` and `calculate_path_matrix` directly. Square maps, every room linked to its four neighbours, rooms and exits from the contrib's `xyz_room` and `xyz_exit` parents. The scripts are outside git.

| Rooms on one map | Exits | First spawn | Spawned again, unchanged | Database growth | Parse | Pathfinding matrix on disk | Peak memory, parse and matrix |
|---|---|---|---|---|---|---|---|
| 100 (10 × 10) | 360 | 10.5 s | 3.1 s | 0.5 MB | not measured | not measured | not measured |
| 625 (25 × 25) | 2,400 | 81 s | 27 s | 3.4 MB | 2.4 s | 4.7 MB | 134 MB |
| 2,500 (50 × 50) | 9,800 | 499 s | 238 s | 13.9 MB | 9.8 s | 75 MB | 322 MB |
| 4,900 (70 × 70) | not spawned | not spawned | not spawned | not spawned | 21.8 s | 288 MB | 875 MB |

- **A step:** 2.1, 2.6 and 2.7 ms on the three spawned maps — a `DefaultCharacter` walked through 18, 48 and 98 exits by `at_traverse`, with 15,789 objects in the database at the last.
- **A room by its coordinate** (`XYZRoom.objects.get_xyz`): 1.0, 1.7 and 4.4 ms.
- **A room costs about 5.6 kB** of database with its exits, and about 4 ms of parsing.
- **The matrix is quadratic.** `calculate_path_matrix` fills a dense `nnodes × nnodes` array (`xymap.py:632`) and keeps Dijkstra's distances and routes for every pair, pickled to a file in the game's cache. Doubling the rooms multiplied the file by four.
- **Every map is parsed and its matrix loaded when the grid is loaded** (`xyzgrid.py:172–174`), which the script's `reload` docstring says is at a server reload. Ten maps of 2,500 rooms would be about a hundred seconds of parsing.

**What was not measured:** a step with the project's hooks on the character and the room; a map of 10,000 rooms; a spawn of the 4,900; a running server, and so whether the grid's loading holds the reactor; PostgreSQL. The step's figure is Evennia's own cost and a floor.

*(Dated note, 2026-12-17, Rev 5 — from World Grid Foundation XG-T8.)* Two lines of this section do not hold on a running server. **The last bullet:** the grid is not loaded at a reload; it is loaded the first time something in the server asks for it (OQ-XG9). **The parse column, for 625 rooms:** in the sandbox the same shape of map — 25 × 25, every room linked to its four neighbours — parsed in 28–46 ms and built its matrix in 32–46 ms, inside the running server and in `evennia shell`, against 2.4 s here; about 0.05 ms a room against *about 4 ms*. With `tracemalloc` running the parse took 0.34 s and peaked at 15 MB, so profiling memory slows it but explains neither the 2.4 s nor the 134 MB. The cause is not known; the scripts that measured this table are outside git, and their machine is not named. The 50 × 50 and 70 × 70 rows were not measured again. The matrix on disk agrees: 4.7 MB for 625.

**What it means.** Hundreds of rooms, and a few thousand over several maps, are within reach. The atlas's own example — 2,500 coordinates to a cell (Atlas QP6) — would make each open cell a map at the table's third row, and a frontier of ten cells some 25,000 rooms and 98,000 exits, with the reload and the build to match. The grid as the contrib stands is not what carries that. *(Dated note, 2026-12-18, Rev 12.)* The atlas's example was a cell of 2,500 coordinates. Knagoz's cells at rooms of 500 m are 404–576 rooms on the peninsula (Atlas QQ4, QQ2b), within one map (XG5, changed), so the grid carries them (XG10). What this section says of 2,500 rooms to a map stands.

*(Dated note, 2026-12-19, Rev 16 — from Large Surfaces Decomposition LS-T10.)* **The peninsula on the alpha's box.** The five generated cells — 2,376 rooms on five maps of 404–579 rooms, with `alpha_north`'s twelve, six maps in all — were measured on `pw-alpha` (Vultr `vc2-1c-1gb`: one vCPU, 950 MB by `free -m`, the live server running beside it) on a restored copy of the night's database, never started: `add` 7.6 s; the spawn with no coordinate **788.6 s**, at a peak of 460 MB; the seed after it 140.8 s; the first `look` in a fresh process, which reads all six maps, 4.2 s; a `look` after that 3.3–4.7 ms. The same steps in the sandbox (two cores) took 387–392 s, 69–71 s and 2.0–2.3 s: the box is about twice as slow, so a figure from the sandbox is not a figure for the box. With `server/.cache` moved aside the sandbox's first look took 2.15 s, as with it: building the six matrices again adds little to what reading the maps costs. The full figures and what they mean for the deploy are in the Alpha Runbook §7, *The peninsula on the box, measured*.

---

## 4. Decisions

Each taken by Adam on 2026-12-16, as recommended. The numbers in brackets are the roadmap's open questions (Stage 6, 1–4); question 0 is the session's own.

### XG1 — XYZGrid is the base; the wilderness contrib is not taken up now (question 0)

XYZGrid carries what is drawn by hand and is built first, with Extended Room by inheritance (§2.1). The wilderness contrib stays a candidate for the large surfaces and no more; it is decided after the grid's measurement (§3, done) and the atlas's scale (OQ-XG2). Until then nothing is written for it. This narrows the working shape the roadmap has carried since Rev 18 — *two contribs side by side* — to one contrib decided and one question open.
*Rejected:* both locked side by side now. Stage 5 would have to be pointed from rooms to coordinates (§2.4) before there was any new ground to walk on.

### XG2 — The order within the stage (question 4)

1. **The grid measured,** in a sandbox, no code in the repository — done in this session (§3).
2. **The foundation:** `GridRoom`, the installation, and one small hand-drawn map that can be walked.
3. **The atlas's spike and the scale** (Atlas QQ2, §16 step 1). It needs a Full export from the generator, which is Adam's to make. *(Rev 11, 2026-12-18: done — the scale is 1 km a pixel; the room size is OQ-XG1's.)*
4. **The large surfaces:** generated grid maps, the wilderness contrib mended, or another way (OQ-XG1), from what 1 and 3 showed.
5. **The frontier:** open cells and the population milestones (Atlas QP22–QP23).

*Rejected:* the foundation first and the measurement later — ground to walk on soonest, but the room base and the building workflow written before it was known whether the grid is the whole answer. *Rejected:* the atlas first — the scale steers much, but it waits for an export and for a note not yet sounded.

### XG3 — The alpha's nine rooms stay ordinary rooms

Old Temple to The Den are `typeclasses.rooms.Room`, laid by the versioned seed with a `seed_id` each (`world/seeding.py:85`, `world/seed_data.py`). They stay so. The first grid map is laid beside them and joined by a hand-made exit, named otherwise than the grid's directions (§2.3). Moving them into the grid is a task of its own, later, with a migration (OQ-XG5).
*Rejected:* drawing them again as a grid map at once. Rooms a living alpha database may hold would change typeclass and gain coordinates in the step in which the tool is first learnt, and `spawn` deletes what is not on the map (`xymap.py:689`).

### XG4 — Grid areas are authored in map modules in the repository (question 3)

A grid area is a map module with its prototypes, under version control, built with `evennia xyzgrid spawn` outside the game. A grid room is never built or described with `dig` or `desc`: `spawn` writes over everything the prototype defines (`xymap_legend.py:346`, `exact=False`) and deletes a room that is no longer on the map. A spawn is a deploy step, with a backup before it, and the Alpha Runbook says so when the first map ships.
*Rejected:* building in the game, or prototypes in the database (`XYZGRID_USE_DB_PROTOTYPES`). The first is undone by the next spawn; the second takes the map's words out of git.

### XG5 — A map holds at most 625 rooms, whatever its shape (question 3) *(until Rev 12: A map holds at most 25 × 25 rooms)*

The ceiling is §3's second row: 81 s to spawn, 2.4 s to parse, 4.7 MB of matrix. A larger area is several maps joined by transition nodes (Evennia Reference §14.3). It is a ceiling on a map, not on the grid: parsing and the database grow with the rooms however they are cut, and only the matrix is saved by cutting.
*Rejected:* one map to an area. At 2,500 rooms it is eight minutes to build and 75 MB.
*(Dated note, 2026-12-18, Rev 12 — changed at OQ-XG1.)* The ceiling is a count of rooms, 625, not a side of 25. §3's maps were square, so their count and their extent were the same number; read at `v6.1.0` they are not the same cost. What grows with the rooms is all that costs: the matrix is `nnodes × nnodes` (`xymap.py:632`), the spawn makes a room for each node and then its exits (`spawn_nodes` and `spawn_links` walk `node_index_map`, `xymap.py:683`, `:692`, `:720`), and the grid parses every map and builds its matrix at its load (`xyzgrid.py:172–174`). What grows with the extent is cheap: the parse's loop over the map's characters, where an empty one is a `continue` (`xymap.py:453`), and `display_map`, a list of spaces (`:509`). So a cell whose rooms fill an irregular shape — cell 4114 of the peninsula, 576 rooms spanning 30 × 34 at 500 m (Atlas QQ4) — is within the ceiling. **What still holds the old wording:** `tests/test_grid_map.py:123–124` asserts each map's side against `MAX_SIDE = 25` (`:69`); the hand-drawn maps pass it either way, and it is changed to count rooms when the first generated map is built (§6). *Rejected:* keeping the side as a second ceiling; nothing it would bound is not bounded by the count. *(2026-12-18, Rev 15: read at `d4b38f2` the test's constant is `tests/test_grid_map.py:80` and its two assertions `:162–163`; it becomes a count at Large Surfaces LS-T4 (LSD11). Cell 4114 rasterised is 579 rooms spanning 29 × 33 with its edge nodes.)*

### XG6 — What is not the map (question 3)

A room's own data — `is_haven`, `start_distance`, the `creature_spawn` tag, the seasonal descriptions — stands in the map's prototypes. Objects in a room — a `ResourceNode`, a scroll — are laid by the seed as today, with the room's coordinate as its key in place of a `seed_id`.
*Rejected:* everything by the seed. A room's data would have two sources, and `spawn` writes over one of them.
**Resting on an assumption:** that a prototype's tags and attributes are written again correctly at a second spawn was read (`batch_update_objects_with_prototype`, `exact=False`) and not tried. It is tried in the foundation (OQ-XG3). *(2026-12-16, Rev 2: tried in the sandbox on a bare game. The assumption holds for what a prototype states — written at the first spawn, written back when changed by hand, changed when the prototype changes — and what the seed laid in the room is left alone. It does not hold for what a prototype stops stating: the tag or the attribute stays on the room. The seed's grid pass takes it away (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` §4, XGD2, XG-T7).)* *(2026-12-17, Rev 6: built and merged at `alpha-20261217` — the pass is `world/seeding.py` `_clear_rooms`, held by XG-T7's ten tests, and seen in the game at XG-T9: `creature_spawn` put on Old Field by its prototype and taken out of the map stayed through a spawn and went at the seed, `cleared 1`. Two things XG6 says were built otherwise: an object's key is a seed id that carries the coordinate, `alpha.node.<zcoord>.<x>.<y>.<prototype>` (XG-T6), not the coordinate in a seed id's place; and a dict or a list among a room's own data, as `spawn_creatures` is, reaches the room empty, so no map states creatures until OQ-XG12 is settled.)* *(2026-12-17, Rev 8: OQ-XG12 is closed. A map added from its module, as the Alpha Runbook §7 adds one, keeps such a value whole, so a map may state creatures; a value is emptied only on a map added as a dict, which only the tests make.)* *(2026-12-18, Rev 13: a generated room's own data gains five fields when the large surfaces are built — `biome`, `atlas_cell`, `height`, `coast` and `river` (Biome Fragments Design BF9). They join `ROOM_OWN_DATA`, so a spawn writes them and the seed's grid pass clears them as it does the others. Not built.)*

### XG7 — The grid room is `GridRoom(XYZRoom, Room)` (question 1, the grid's half)

One class, named in `XYZROOM_PROTOTYPE_OVERRIDE`. A test locks the order: `return_appearance` from `XYZRoom`, `get_display_desc` from Extended Room, `at_object_receive` and `at_object_leave` from the project's `Room`. No shared mixin is written. The roadmap's candidate — a mixin consumed by both sides — waits for a second kind of room to exist (OQ-XG7).
*Rejected:* the mixin now. It would be written for a wilderness side that is not chosen.

### XG8 — The minimap is off in the foundation

`map_display: False` in the map's options. The map is sent before each description as a message the webclient has no place for (§2.1). It is decided when Adam has seen it in telnet and in the webclient; a pane for it is a task of its own (BACKLOG, *Webclient: the grid's minimap has no pane*). *(2026-12-16, Rev 3: off on the class rather than in the map's options — `GridRoom.map_display = False` (XG-T1's STOPP 0). The contrib reads a kwarg, then the map's `options`, then the class (`xyzroom.py:453`), so a map that says nothing is off, and one map can still turn it on in its options when this is decided.)*
*Rejected:* on from the start — a map before every room's description, in a client that does not know what it is.

### XG9 — In a grid room a resource is an object (question 2, the grid's half)

A `ResourceNode` in a grid room is an object in the room, as today, and `CmdForage` finds it through `location.contents` as today. A grid room is still there when it is left, so Evennia Reference §14.6 does not apply to it. Resources as coordinate data are a question of the large surfaces alone (OQ-XG8). The interim placement rule of roadmap Rev 27 is narrowed with this: nodes may be placed in grid rooms, by the seed (XG6); *never in rooms this stage may recycle* stands.
*Rejected:* coordinate data everywhere now, for one system. `CmdForage` and the nodes would be written again before the large surfaces have a shape.

### XG10 — The large surfaces are grid maps generated from the atlas (OQ-XG1)

*Taken by Adam on 2026-12-18, as recommended.* Each open cell of the atlas is a grid map of its own: a map module generated from the frozen atlas and kept in the repository like any other (XG4), spawned when the cell is opened (Atlas QP23) as the Alpha Runbook §7 deploys a map. All the cells' maps stand in one world frame: a map's X and Y are the world's less the map's origin, which its `options` name. A cell's border is crossed anywhere. Where a room's neighbour belongs to another cell, the map has an edge node at the neighbour's coordinate — a subclass of `MapTransitionNode` that finds its target from the map's `options` (the neighbour's map and origin) and that lifts the contrib's one-link check, so that two or three rooms on a stepped border step into the same neighbour (Evennia Reference §14.14). A room on the large surfaces is a `GridRoom`, stored and never recycled: Stage 5's hooks run on its step and in it as they do on `alpha_north`, so §2.4 does not arise; a resource in it is an object (XG9); a creature's home is a room. Fine detail inside a cell is still a function of place (Atlas QP7), worked out when the map is generated and written into its prototypes, never rolled. At rooms of 500 m, Atlas QQ2b's leaning, each of the peninsula's five cells is one map of 404–576 rooms, 2,372 in all — about 13 MB at §3's 5.6 kB a room. *(2026-12-18, Rev 13: *fine detail … written into its prototypes* is read as the place's facts — a biome key, the atlas cell, the raw height, coast and river (Biome Fragments Design BF9) — not as sentences. A room's words are looked up from the fragment library each time it is looked at and are stored nowhere (BF1), so a changed word is a `reload` and not a spawn. The lock is not changed.)* *(2026-12-18, Rev 15 — the large surfaces' decomposition, `docs/PolishedWorld_Large_Surfaces_Decomposition.md`.)* **The counts:** *404–576 rooms* and *2,372 in all* are the cells' areas times four, not a rasterisation. Laid in a world frame whose origin is the atlas's south-west corner, a room's centre deciding its cell, the five cells are 579, 405, 436, 540 and 417 rooms, 2,377 in all, and 2,376 with the one square the hand-drawn rooms stand in left out (LSD3, LSD12). **The origin:** a map's origin is its cell's least room less one step in X and in Y, whether or not an edge node stands there (LSD10), so that a cell's rooms keep their coordinates when a neighbour is opened. **The edge node's target** is data in the map's `options`, the neighbour's map and the room's coordinate on it (LSD9). **Tried again,** on two real cells with the project's `GridRoom` and `GridExit`: 841 rooms, 3,226 exits, 58 of 58 crossings, a first spawn of 134.5 s and an unchanged second of 47.7 s in the sandbox; and a map spawned alone with its neighbour not spawned raised and left its rooms with no exits, so neighbouring maps are spawned together (LSD16; Evennia Reference §14.16). **Where the neighbour is sea or closed land** there is no exit and the room states why (LSD7). The lock is not changed. *(2026-12-20, Rev 17 — built: `world/maps/knagoz_4114.py`, `knagoz_4115.py`, `knagoz_4116.py`, `knagoz_4117.py` and `knagoz_4257.py`, 2,376 rooms, written by `tools/atlas_maps.py` from `world/atlas/knagoz.json` and committed; merged as `623268e`, PR #51, tagged `alpha-20261220` and on `pw-alpha` since 2026-12-20, spawned in 772.3 s with the server stopped (Alpha Runbook §7, *The peninsula deployed*). The edge node is `EdgeNode` in `world/maps/legend.py`, and its target stands in the map's `options["edges"]`, keyed by the node's own (X, Y), as LSD9 has it. The lock is not changed.)*
*Tried* (Appendix A): two cells as two maps with a stepped border, in a bare game on Evennia 6.1.0 — 24 rooms and 76 exits, each of the 14 crossings leading to the room at the right world coordinate, a character walked across and back, and a second spawn that changed nothing. Not tried: a real cell's size, the project's `GridRoom` and hooks, the time a spawn takes.
*Rejected:* the wilderness contrib with §2.4 mended. Of the contrib only its script and its coordinate table would stay; resources, creatures and houses would become coordinate data (OQ-XG7, OQ-XG8, Housing BQ3); and a step costs O(n) in the wilderness's objects (Evennia Reference §14.6). What it buys is finer rooms cheaply, which is the room size's question (Atlas QQ2b), not the carrier's. *Rejected:* a carrier of the project's own — stored rooms made by coordinate at a first visit: new code with no contrib behind it, doing what the grid already does at the size the peninsula needs.

---

## 5. Open questions

- **OQ-XG1 — What carries the large surfaces.** Grid maps generated from the atlas, the wilderness contrib with §2.4 mended, or a third way. §3 says what the first costs per room and §2.4 what the second costs in code. *Decided at sub-step 4.* *(2026-12-18, Rev 11: it carries the room size too, and so the rooms to a cell (Atlas QQ2b). At 1 km a pixel a median land cell of Knagoz is 183 km², about 13.5 km across, and the largest 379 km². A cell fits one map of XG5's 25 × 25 with rooms of about 540 m for the median and 780 m for the largest; finer rooms need a cell cut into several maps, or another carrier. The first open land is five cells, 593 km² (Atlas QQ4).)* *(2026-12-18, Rev 12: **answered** — XG10 (Adam, as recommended). The fit above is read again: a map's ceiling is a count, 625 rooms (XG5, changed), so at 500 m each of the peninsula's cells is one map though their rooms span up to 30 × 34. The room size is not locked: it leans to 500 m, with a trigger (Atlas QQ2b), after a survey of other MUDs' room sizes made at Adam's suggestion; towns and houses keep rooms of their own size on hand-drawn maps.)*
- **OQ-XG2 — The scale** (Atlas QQ2): how many rooms make a cell. The session did not decide it — there was no export to read. *Decided at sub-step 3, after the spike, against Legend's walking day (Atlas QP-L2) and §3's cost per room.* *(2026-12-18, Rev 10: the spike's generic half is run on maps generated in Claude's sandbox (Atlas Rev 3, §16 step 1): the fields and units read again at v1.162.0, the containment rule answered (Atlas QQ5: the nearest cell point, no polygons), and QP2's extraction measured — 372 kB for 3,251 land cells, 1.55 MB for 15,792, parsed in 6–30 ms. The scale is not decided: it waits for Adam's Full export, read by the same `tools/atlas_probe.py`. Two findings bear on it: the distance scale can be set after a world is chosen without changing its geography, and a cell's size follows the map's pixels, point count and scale together (Atlas QQ2's Rev 3 note).)* *(2026-12-18, Rev 11: **answered for the scale** — 1 km a pixel on Adam's world, Knagoz (Atlas QQ2a), which leaves both answers to OQ-XG1 open. The room size moves into OQ-XG1 (Atlas QQ2b).)*
- **OQ-XG3 — Does a second spawn write a prototype's tags and attributes as XG6 assumes,** and does it leave alone what the seed laid in the room? *Tried in the foundation, before the first map ships.* *(2026-12-16, Rev 2: **answered** — it writes and changes, it leaves the seed's objects, and it does not remove what the prototype no longer states (XGD2). Held by a test at XG-T7.)* *(2026-12-17, Rev 6: held — XG-T7 is merged at `alpha-20261217`.)*
- **OQ-XG4 — The minimap** (XG8): on or off, its range, and a pane in the webclient. *After Adam has seen it.*
- **OQ-XG5 — Whether and how the alpha's nine rooms move into the grid** (XG3).
- **OQ-XG6 — The pathfinding.** The matrix is what a large map pays most for, and it serves the contrib's `goto` and `path` commands and the path drawn on the map. Whether the project wants them, and whether `XYZGridCmdSet` is added to the character's cmdset at all, is for the foundation's decomposition. *(2026-12-16, Rev 2: **closed** by XGD3 — a cmdset of the project's own with the contrib's `teleport`, `open` and `map`, for builders; `goto` and `path` are left out (OQ-XG11). The matrix is built at every load of the grid whether or not the commands exist (`xyzgrid.py:174`), so leaving them out saves nothing.)*
- **OQ-XG7 — The shared room base** (question 1, the other half): only if a second kind of room is chosen at OQ-XG1. *(2026-12-18, Rev 12: **closed** — none is chosen (XG10); the base stays `GridRoom`.)*
- **OQ-XG8 — Resources and creatures on the large surfaces** (question 2, the other half): coordinate data made into an object at harvest, and where a creature's home and a spawn count live when a place is not a stored room. Only at OQ-XG1. *(2026-12-18, Rev 12: **closed** — every place on the large surfaces is a stored grid room (XG10), so a resource there is an object as in any grid room (XG9), and a creature's home and a room's spawn count stay where they are.)*
- **OQ-XG9 — The grid's loading on a running server.** Whether parsing holds the reactor, and when after a reload it happens (§3, *not measured*). *(2026-12-17, Rev 5: **answered**, measured in the sandbox on `feature/world-grid-foundation` at `74cf70d` with a started server and a telnet client that sent a command every 0.2 s. **When:** not at a reload or a start — no line of the grid's appeared in `server.log` at either. The grid is loaded the first time something in the server asks for it: the first `look` in a grid room (`XYZRoom.return_appearance` fetches the map before it asks whether to draw it, `xyzroom.py:451`, so the minimap being off (XG8) does not spare it), the seed, `teleport` or `map`; each goes through `get_xyzgrid` or the `grid` property (`xyzgrid.py:304`, `:44`). The docstring's *done on a server reload* (`xyzgrid.py:138`) describes no caller. **Whether it holds the reactor:** yes — it runs in the command that asked, and every player waits. With `alpha_north` and a test map of 25 × 25 (625 nodes, a matrix of 4.7 MB, added and not spawned) the first `look` after a reload took 53 ms, and 106 ms when the test map's matrix had been deleted from `server/.cache/` and was built again; inside the server, the test map's parse took 38–46 ms, its matrix 46 ms built and 3 ms from the cache. **A spawn beside the running server** did not slow it (3–7 ms a command across it, 3–5 ms before), but the server kept the rooms it held in memory until a reload: a description the spawn changed read as before, and a room the spawn deleted stayed for the character standing in it, who looked and walked out of it, while the database had moved them to their `home`; after the reload they stood in the Old Temple, told nothing. So the Alpha Runbook §7 (Rev 27) has the server stopped while a map is spawned (XG-T8's STOPP 0, Adam, as recommended). See §3's note for the figures that disagree with this one.)* *(2026-12-17, Rev 6: seen on the home machine too, at XG-T9's protocol: after `evennia reload` no grid line in `server.log` until the first `look` in Old Field.)*
- **OQ-XG10 — The design notes that name Stage 6.** Sixteen notes under `docs/system_designs/` name the stage — Atlas, Housing, Hunting, Projectile, Water, Farming, Fishing, Foraging, Forest, Light, Pottery, Rendering, Rest, Storage, Homunculus and the series handoff — and the Housing note asks to be read at this session (*where plots stand*, its §6). Only the Atlas note was read before the locks (§7). *Read at the foundation's decomposition, each at the lines that name the stage, as Stage 5's close-out read its nineteen (CO-T4).* *(2026-12-16, Rev 2: **closed** — read before the foundation was cut, the Housing note's §6 whole; none asks anything of the foundation (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` §3). Eleven keep fixtures out of the wilderness because a shell is recycled, which does not reach a grid room (XG9); their own dated lines are XG-T10's.)*
- **OQ-XG11 — `goto` and `path` for players.** The contrib walks a character to a named room, a step every two seconds, through the ordinary exits. Whether this game walks for its player, and what a walk costs a body that tires, is a design question (XGD3; BACKLOG *The grid's `goto` and `path` are not given to players*). *After Adam has walked a grid map.* *(2026-12-18, Rev 12: the contrib's pathfinder does not understand a transition (`xymap_legend.py:462`), so a walk it makes stops at a cell's edge node; the large surfaces make walks longer than one map, the BACKLOG entry's trigger, when their first cells are spawned.)* *(2026-12-20, Rev 17: the cells are spawned and walked across their borders; the entry is read and not taken (Large Surfaces LS-T12's STOPP 1, Adam, as recommended), and its trigger is now the first player who asks, or the bog opened.)*
- **OQ-XG12 — A dict or a list in a map's prototype.** XG6 has a room's own data stand in the map's prototypes, and a room that spawns creatures states `spawn_creatures`, a dict. A dict or a list there reaches the room empty: the grid keeps its maps in an Attribute, so the value comes back a `_SaverDict` or `_SaverList`, and the spawner's `value_to_obj` (`prototypes.py:1235`) rebuilds either without its contents (Evennia 6.1.0; read in the sandbox at XG-T7's STOPP 0, `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` XG-T7). How such a value reaches a grid room — a mend in `GridRoom`, a form that survives the Attribute, the seed writing it by coordinate, or a word to Evennia — is open. *Before any map states creatures in a room (the large areas at the latest); `world/maps/__init__.py` says no map may until then.* *(2026-12-16, Rev 4: added.)* *(2026-12-17, Rev 7: **narrowed by a trial**, in the sandbox on `main` at `f02739e` (Evennia 6.1.0): a map module whose room states `spawn_creatures` `{"rabbit": 2}` and a list, added with `evennia xyzgrid add` and spawned from the shell with the server stopped, as the Alpha Runbook §7 deploys a map, reached the room whole — the dict and the list — and a second spawn with the dict changed to `{"rabbit": 3, "wolf": 1}` wrote the new value whole. The grid stores its maps as a `_SaverDict` but reads a module's map from the module again at every load (`xyzgrid.py:160`), so what the spawner gets is the module's own plain dict. The fault XG-T7 found is a map **added as a dict** — the tests' maps — not a map added from a module. What is left open: a test that holds this for the deploy path, and whether `world/maps/__init__.py`'s prohibition is lifted for module maps. Next on the roadmap (Adam, 2026-12-17).)* *(2026-12-17, Rev 8: **closed** (Adam, 2026-12-17, as recommended). `tests/test_grid_creatures.py` holds the deploy path: the Warren of `tests/grid_creature_map.py`, added from its module and spawned as a new `evennia xyzgrid` process finds the grid (nothing in `ndb`), has its dict and its list whole, `CreatureSpawnScript` fills it from the dict, and a second spawn after the module's value changed writes the new value whole. It also holds the same map added as a dict losing both — Evennia 6.1.0's behaviour, kept so that an upgrade that changes it is seen. With Evennia's `reload` changed by hand to parse the stored value for a module map too, the four deploy-path tests failed. `world/maps/__init__.py` lifts the prohibition for maps added from their module and names the form — a plain dict, `{creature prototype key: count}`, with the `creature_spawn` flag in `room_flag` beside it — which `tests/test_grid_map.py` reads on every map in `GRID_MAPS` and on the Warren's. *Rejected:* a mend in `GridRoom` that rebuilds the value, code for a path the deploy never takes; keeping the prohibition until a second map needs it. One commit on `feature/oq-xg12`, `bce85b8`, tree `bafe311`; mutants XGM24–XGM25 (`tools/mutants/oq_xg12.toml`) killed as predicted; 984 tests green in the neighbour run, 16 in the two files on the home machine.)* *(2026-12-17, Rev 9: merged — `de0419c` (PR #48, tree `5d1ceee`, parents `e046528` and `bce85b8`); the whole suite gave 4947 OK at home. No tag: what changed after `alpha-20261217` is tests and docs, nothing the game runs.)*

---

## 6. What comes next

Roadmap *Next*: the decomposition of the foundation (XG2, sub-step 2) — `GridRoom` and its test (XG7), the installation (the launcher command, the prototype modules, the override), one small hand-drawn map with its prototypes (XG4–XG6) beside the alpha's rooms (XG3), the minimap off (XG8), OQ-XG3 tried, and the Alpha Runbook's deploy step. Code on a feature branch, docs on `main`. *(2026-12-16, Rev 2: decomposed — `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md`, ten tasks in four components on `feature/world-grid-foundation`, not started.)* *(2026-12-17, Rev 6: built — merged as `3f3fb7c`, PR #47, tagged `alpha-20261217`, which L6.1 deploys; the deploy step is the Alpha Runbook §7's *A grid map* (Rev 27). Next in the stage is sub-step 3, the atlas spike (XG2, OQ-XG2), which waits on a Full export.)* *(2026-12-18, Rev 11: sub-step 3 is done — the scale is set and the frontier placed (Atlas Rev 4). Next in the stage is sub-step 4, the large surfaces (OQ-XG1, now with the room size); roadmap *Next* (Rev 120) still names L6.2 and L6.3 first.)* *(2026-12-18, Rev 12: sub-step 4's design is held — XG10. Next in the stage is the large surfaces' decomposition: the generator of a cell's map from the atlas, the edge node, `tests/test_grid_map.py`'s ceiling read as a count (XG5), and the first cell. BACKLOG *Biome fragment library*'s trigger is reached by it. Roadmap *Next* (Rev 121) names L6.2's second half and L6.3 first.)* *(2026-12-18, Rev 13: the fragment library's design session is held — `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md`, BF1–BF11. The decomposition is next, and its first question is whether the library is one of its components or a short decomposition beside it (that note's §5).)* *(2026-12-18, Rev 14: a decomposition beside it, and first — `docs/PolishedWorld_Biome_Fragments_Decomposition.md` (BFD1; Adam, as recommended), not started. It gives the generator two things to do: a room with no words of its own states `"desc": ""` (BFD3), and `atlas_cell` and `height` join `ROOM_OWN_DATA` with it, `biome`, `coast` and `river` having joined with the library (BFD5). The large surfaces' decomposition is next after it, in a chat of its own; what its handoff carries is that document's §10.)* *(2026-12-18, Rev 15: the large surfaces are decomposed — `docs/PolishedWorld_Large_Surfaces_Decomposition.md`, seventeen choices and twelve tasks on `feature/large-surfaces`, not started. LS-T1, the importer and the frozen extraction, is next, in a chat of its own.)* *(2026-12-20, Rev 17: sub-step 4 is done — the large surfaces are built, merged as `623268e`, PR #51, tagged `alpha-20261220`, deployed on the alpha's box, and closed in the docs by LS-T12. Next in the stage is sub-step 5, the frontier (XG2; Atlas QP22–QP23), the bog opened at a population milestone; it has no decomposition. Roadmap *Next* (Rev 129) is L6.3.)*

The Hunting note's sounding still follows this stage (roadmap *Hunting, after this stage*), and its coordinates are now the grid's until OQ-XG1 says otherwise. *(2026-12-17, Rev 7: the atlas spike waits — Adam's choice; OQ-XG12 comes first, then a second hand-drawn map with creatures or the alpha's deploy, L6.1 (roadmap *Next*, Rev 117).)* *(2026-12-17, Rev 8: OQ-XG12 is closed; `feature/oq-xg12` waits for its merge, and then Adam chooses between a second hand-drawn map with creatures and L6.1 (roadmap *Next*, Rev 118).)* *(2026-12-17, Rev 9: the branch is merged as `de0419c`, PR #48; Adam chose L6.1, run that evening on `alpha-20261217` (Alpha Runbook Rev 29); the second hand-drawn map with creatures waits for the instance (roadmap *Next*, Rev 119).)*

---

## 7. Not read

- Evennia `main` against `v6.1.0` for the three contribs. Evennia Reference §14 found them identical on 2026-08-14; that was not done again.
- The Atlas note beyond QP6, QP22–QP23, QP-L2, QQ2 and §16 step 1.
- The other design notes that name Stage 6 (OQ-XG10). The Housing note's eleven lines that name the stage were read after the locks were taken, and none is opened by them: its BP4 — a plot is an authored room and a house that room's state, kept in attributes the map's prototype does not define — agrees with XG4 and XG6, and its BQ3, no house on a recycled shell, with XG1. Where plots stand is not decided here. *(2026-12-16, Rev 2: read at the foundation's decomposition, OQ-XG10 closed.)*
- `XYZGridCmdSet`'s commands, the launcher's `spawn` beyond what `XYZGrid.spawn` calls, and `MapTransitionNode` in use. *(2026-12-16, Rev 2: the commands and the launcher's `spawn` are read (Evennia Reference §14.12); `MapTransitionNode` is still not.)* *(2026-12-18, Rev 12: read and tried — XG10, Appendix A, Evennia Reference §14.14.)*
- The webclient's handling of a message type it does not know (§2.1). *(2026-12-16, Rev 2: read — `pw_text.js:64` shows every type but `room_contents` in the text area, so the map would be printed as text.)*
- *Legend* was not opened: nothing here is a rule of the book's. *(2026-12-18, Rev 12: its walking day, p. 68, was read through Atlas QP-L2 for the room size.)*

---

## Appendix A — The edge-node trial (Rev 12)

Run on 2026-12-18 in Claude's sandbox, so that a figure here can be had again (lesson 812). A bare game (`evennia --init`) on Evennia 6.1.0 with SciPy 1.17.0, Python 3.13.18 and SQLite; `EXTRA_LAUNCHER_COMMANDS["xyzgrid"]` and the contrib's prototypes in `PROTOTYPE_MODULES` (Evennia Reference §14.12); one start with the superuser from the environment, to make Limbo, and the server stopped. The module below was saved as `world/cellmaps.py` and the check as `world/check_trial.py`; then `evennia xyzgrid init`, `evennia xyzgrid add world.cellmaps`, `evennia xyzgrid spawn` and `echo "import world.check_trial" | evennia shell`.

**What it gave.** `rooms: 24  crossings expected 14, ok 14, any-exit faults 0`; the walk went (0,1,cell_a) → (1,1,cell_a) → (1,1,cell_b) → (2,2,cell_a) → (2,2,cell_b) → (3,3,cell_a) and back, each map's local coordinate being the world's less its origin; a second `spawn` left 24 rooms and 76 exits as they were. The first `add` stopped at the module's own assert: cell B's origin had been set at its first room, and its edge nodes to the west lay at −1 — a map's origin is the least of its rooms *and* its edge nodes. **Not measured:** the time a spawn takes, a map the size of a real cell, the project's `GridRoom` and hooks (the trial used the contrib's own room and exit). *(2026-12-18, Rev 15: the last finding is not kept as the rule. An origin that follows the edge nodes moves when a neighbour is opened later, and every room of the map then changes coordinate; the generator's origin is the least room less one step, always (Large Surfaces LSD10).)*

`world/cellmaps.py`:

```python
"""Trial: two atlas cells as two grid maps, crossed anywhere on a staircase border.

Each map has its own local origin in a shared world frame. An `E` node stands
where the neighbouring cell's room is, and resolves to that room's coordinate
on the neighbour's map from the map's own options.
"""
from evennia.contrib.grid.xyzgrid.xymap_legend import MapNode, MapTransitionNode

# World frame: which cell owns each world coordinate (rows y = 0..3).
CELL_ROWS = {          # y: (first x of cell B); A is x < that, B is x >= that, up to x = 5
    0: 3,
    1: 2,
    2: 3,
    3: 4,
}
WIDTH = 6
ORIGINS = {"cell_a": (0, 0), "cell_b": (1, 0)}


def owner(wx, wy):
    if wy not in CELL_ROWS or not 0 <= wx < WIDTH:
        return None
    return "cell_a" if wx < CELL_ROWS[wy] else "cell_b"


class EdgeNode(MapTransitionNode):
    """A crossing into the neighbouring cell's map; several rooms may step into it."""

    symbol = "E"

    def get_spawn_xyz(self):
        ox, oy = self.xymap.options["origin"]
        wx, wy = self.X + ox, self.Y + oy
        z = self.xymap.options["edges"][f"{wx},{wy}"]
        nx, ny = ORIGINS[z]
        return (wx - nx, wy - ny, z)

    def build_links(self):
        # MapNode's scan, without TransitionMapNode's one-link check
        MapNode.build_links(self)


def build(z):
    ox, oy = ORIGINS[z]
    cells = {}   # local (X, Y) -> '#' or 'E'
    edges = {}
    for wy in CELL_ROWS:
        for wx in range(WIDTH):
            if owner(wx, wy) != z:
                continue
            cells[(wx - ox, wy - oy)] = "#"
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = owner(wx + dx, wy + dy)
                if n and n != z:
                    cells[(wx + dx - ox, wy + dy - oy)] = "E"
                    edges[f"{wx + dx},{wy + dy}"] = n
    assert min(x for x, _ in cells) >= 0 and min(y for _, y in cells) >= 0
    mx = max(x for x, _ in cells)
    my = max(y for _, y in cells)
    grid = [[" "] * (2 * mx + 1) for _ in range(2 * my + 1)]
    for (X, Y), ch in cells.items():
        grid[2 * Y][2 * X] = ch
    for (X, Y), ch in cells.items():
        if ch != "#":
            continue
        for dx, dy, link in ((1, 0, "-"), (0, 1, "|"), (-1, 0, "-"), (0, -1, "|")):
            if (X + dx, Y + dy) in cells:
                grid[2 * Y + dy][2 * X + dx] = link
    rows = ["   " + "".join(r).rstrip() for r in reversed(grid)]
    mapstr = "\n".join([" +", ""] + rows + ["", " +"])
    return {
        "zcoord": z,
        "map": mapstr,
        "legend": {"E": EdgeNode},
        "prototypes": {},
        "options": {"origin": [ox, oy], "edges": edges, "map_display": False},
    }


XYMAP_DATA_LIST = [build("cell_a"), build("cell_b")]
```

`world/check_trial.py`:

```python
from evennia.contrib.grid.xyzgrid.xyzroom import XYZRoom
from evennia import create_object, DefaultCharacter
from world.cellmaps import owner, ORIGINS, CELL_ROWS, WIDTH
DIRS = {(1, 0): "east", (-1, 0): "west", (0, 1): "north", (0, -1): "south"}
def room_at(wx, wy):
    z = owner(wx, wy); ox, oy = ORIGINS[z]
    return XYZRoom.objects.get_xyz(xyz=(wx - ox, wy - oy, z))
expected = ok = bad = 0
for wy in CELL_ROWS:
    for wx in range(WIDTH):
        for (dx, dy), d in DIRS.items():
            n = owner(wx + dx, wy + dy)
            if not n:
                continue
            here = room_at(wx, wy); there = room_at(wx + dx, wy + dy)
            ex = [e for e in here.exits if e.key == d]
            cross = n != owner(wx, wy)
            expected += cross
            if len(ex) == 1 and ex[0].destination == there:
                ok += cross
            else:
                bad += 1
                print("BAD", (wx, wy), d, [(e.key, e.destination) for e in ex])
print(f"rooms: {XYZRoom.objects.count()}  crossings expected {expected}, ok {ok}, any-exit faults {bad}")
# walk across the staircase: world (0,1) -> east (1,1) -> east (2,1)=B -> north (2,2)=A -> east (3,2)=B -> north (3,3)=A
ch = create_object(DefaultCharacter, key="walker", location=room_at(0, 1))
path = ["east", "east", "north", "east", "north", "south", "west", "south", "west", "west"]
for d in path:
    ex = [e for e in ch.location.exits if e.key == d][0]
    ex.at_traverse(ch, ex.destination)
    print(d, "->", ch.location.xyz)
ch.delete()
```

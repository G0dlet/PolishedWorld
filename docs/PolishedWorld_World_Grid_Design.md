# PolishedWorld — World Grid Design (Stage 6: the three contribs read together, the grid measured, and the decisions the decomposition is built on)

> **Rev 7 · 2026-12-17** — two dated notes, docs only, on `main`, with roadmap Rev 117, BACKLOG Rev 176, `docs/system_designs/HANDOFF.md` Rev 41 and README Rev 172. **OQ-XG12 is narrowed by a trial in the sandbox:** a map added from a module keeps a dict and a list in its prototypes through a first and a second spawn, since the grid reads the module again at every load; the fault is a map added as a dict. What is left — a test for the deploy path, and whether the maps package's prohibition is lifted — is next. §6: the atlas spike waits (Adam, 2026-12-17). No lock is changed.
> **Rev 6 · 2026-12-17** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 11 (XG-T10a), after the foundation's merge `3f3fb7c` (PR #47, tagged `alpha-20261217`): XG6's assumption says what was built and where XG6 was built otherwise (the seed id, OQ-XG12); OQ-XG3 held; OQ-XG9 seen on the home machine; §6 says the foundation is built and the atlas spike is next. No lock is changed; OQ-XG12 stays open.
> **Rev 5 · 2026-12-17** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 9 (XG-T8 shipped), the Alpha Runbook Rev 27 and README Rev 168. **OQ-XG9 is answered:** the grid is loaded at the first thing that asks for it after a reload, not at the reload, and holds the reactor while it is (53 ms and 106 ms for `alpha_north` and a 25 × 25 test map). §3 gains a note: its parse figure for 625 rooms (2.4 s) is not reproduced in the sandbox (28–46 ms), and its last bullet's *at a server reload* is not what happens. No lock is changed.
> **Rev 4 · 2026-12-16** — a dated note, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 8 (XG-T7 shipped) and README Rev 167. **OQ-XG12 is added** (a dict or a list in a map's prototype reaches the room empty). No lock is changed.
> **Rev 3 · 2026-12-16** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 2 (XG-T1 shipped) and README Rev 161. XGD9, proposed at Rev 2, is locked (Adam, 2026-12-16, A): §2.1's note says so. XG8 gains a note: the minimap is off on `GridRoom` rather than in each map's options. The Rev 2 line is left as written. No lock is changed.
> **Rev 2 · 2026-12-16** — dated notes, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 1 (the foundation decomposed: XGD1–XGD9, XG-T1–XG-T10), Evennia Reference Rev 49, roadmap Rev 115, BACKLOG Rev 173, `docs/system_designs/HANDOFF.md` Rev 39 and README Rev 160. **OQ-XG3 is answered** in the sandbox: a second spawn writes and changes what a prototype states and does not take away what a prototype stops stating, so XG6 stands with an addition — the seed's grid pass removes it (XGD2). **OQ-XG6 and OQ-XG10 are closed** (XGD3; the fifteen notes read). **OQ-XG11 is added** (`goto` and `path` for players). §2.1 gains a note: the project's `Exit` was not read here, and a grid exit is proposed as `GridExit(XYZExit, Exit)` (XGD9, put to Adam). §6 and §7 gain notes. No lock is changed.
> **Rev 1 · 2026-12-16** — first version, docs only, on `main`, with Evennia Reference Rev 48, roadmap Rev 114, BACKLOG Rev 172, the Atlas note Rev 2, `docs/system_designs/HANDOFF.md` Rev 38 and README Rev 159. Written from Stage 6's design session, the one roadmap *Next* named at Rev 113: its four open questions and a fifth the session put before them, taken by Adam on 2026-12-16, one STOPP at a time, each as recommended. Nine locks, **XG1–XG9**. Read against `c7ce1cc` (tree `7c243e1`) and Evennia `v6.1.0`, the repository's pin (`requirements.txt:5`); measured in a sandbox on a bare game, not on the project's. **In short:** XYZGrid is the base and is built first, with Extended Room by inheritance; the wilderness contrib is not taken up now, because its step runs none of the hooks Stage 5 is built on (§2.4); the grid carries a hand-built frontier and does not carry every coordinate of an atlas cell as a room (§3); so the large surfaces stay open (OQ-XG1), and with them the wilderness half of the shared room base and resources as coordinate data. Nothing is built.
> **Canonical:** `docs/PolishedWorld_World_Grid_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (a stage, before its decomposition), as `docs/PolishedWorld_Combat_Design.md` is for Stage 5.
**Home:** roadmap *Stage 6 — Wilderness / XYZ grid + dynamic world scaling* and the decision log's *[OPEN] Stage 6 world architecture*.
**When to read:** when Stage 6's foundation is decomposed (§6, sub-step 2); when the atlas's scale is decided (Atlas QQ2; OQ-XG2); when the large surfaces are decided (OQ-XG1); when the Hunting note is sounded after this stage (roadmap *Hunting, after this stage*); before anyone proposes the wilderness contrib again (§2.4).
**Source of the earlier reading:** `docs/PolishedWorld_Evennia_Reference.md` §14, read 2026-08-14, before Stage 5. This note does not repeat it; §14.9–§14.11 there hold what this session added.

---

## 1. What the session found, in short

1. **The three contribs work together unevenly.** Extended Room and XYZGrid go together by inheritance, and a grid room is a real room that is moved into with `move_to`, so every hook Stage 5 hangs on a room and on a move runs (§2.1). Extended Room and Wilderness share a hook but not a storage (§2.2). XYZGrid and Wilderness have no bridge (§2.3).
2. **The wilderness contrib walks past Stage 5.** Its step is not a `traverse`, it sets the location with no hook, it recycles a room that holds no account, it keeps a room's data on a shell that serves other coordinates, and it writes its own lines from `key` (§2.4). Each can be mended with classes of the project's own on the map provider; together that is most of the contrib written again.
3. **The grid's limit is the build and the reload, not the step.** A step costs 2–3 ms whatever the map's size. A map of 2,500 rooms takes over eight minutes to spawn, four to spawn again unchanged, ten seconds to parse after a reload, and a pathfinding matrix of 75 MB that grows with the square of the rooms (§3).
4. **So the shape is decided in two parts.** The grid, for what is drawn by hand, is decided and built first (XG1, XG2). What carries the large surfaces is not decided and waits for two things that can be measured: this session's figures and the atlas's scale (OQ-XG1, OQ-XG2).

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

**What it means.** Hundreds of rooms, and a few thousand over several maps, are within reach. The atlas's own example — 2,500 coordinates to a cell (Atlas QP6) — would make each open cell a map at the table's third row, and a frontier of ten cells some 25,000 rooms and 98,000 exits, with the reload and the build to match. The grid as the contrib stands is not what carries that.

---

## 4. Decisions

Each taken by Adam on 2026-12-16, as recommended. The numbers in brackets are the roadmap's open questions (Stage 6, 1–4); question 0 is the session's own.

### XG1 — XYZGrid is the base; the wilderness contrib is not taken up now (question 0)

XYZGrid carries what is drawn by hand and is built first, with Extended Room by inheritance (§2.1). The wilderness contrib stays a candidate for the large surfaces and no more; it is decided after the grid's measurement (§3, done) and the atlas's scale (OQ-XG2). Until then nothing is written for it. This narrows the working shape the roadmap has carried since Rev 18 — *two contribs side by side* — to one contrib decided and one question open.
*Rejected:* both locked side by side now. Stage 5 would have to be pointed from rooms to coordinates (§2.4) before there was any new ground to walk on.

### XG2 — The order within the stage (question 4)

1. **The grid measured,** in a sandbox, no code in the repository — done in this session (§3).
2. **The foundation:** `GridRoom`, the installation, and one small hand-drawn map that can be walked.
3. **The atlas's spike and the scale** (Atlas QQ2, §16 step 1). It needs a Full export from the generator, which is Adam's to make.
4. **The large surfaces:** generated grid maps, the wilderness contrib mended, or another way (OQ-XG1), from what 1 and 3 showed.
5. **The frontier:** open cells and the population milestones (Atlas QP22–QP23).

*Rejected:* the foundation first and the measurement later — ground to walk on soonest, but the room base and the building workflow written before it was known whether the grid is the whole answer. *Rejected:* the atlas first — the scale steers much, but it waits for an export and for a note not yet sounded.

### XG3 — The alpha's nine rooms stay ordinary rooms

Old Temple to The Den are `typeclasses.rooms.Room`, laid by the versioned seed with a `seed_id` each (`world/seeding.py:85`, `world/seed_data.py`). They stay so. The first grid map is laid beside them and joined by a hand-made exit, named otherwise than the grid's directions (§2.3). Moving them into the grid is a task of its own, later, with a migration (OQ-XG5).
*Rejected:* drawing them again as a grid map at once. Rooms a living alpha database may hold would change typeclass and gain coordinates in the step in which the tool is first learnt, and `spawn` deletes what is not on the map (`xymap.py:689`).

### XG4 — Grid areas are authored in map modules in the repository (question 3)

A grid area is a map module with its prototypes, under version control, built with `evennia xyzgrid spawn` outside the game. A grid room is never built or described with `dig` or `desc`: `spawn` writes over everything the prototype defines (`xymap_legend.py:346`, `exact=False`) and deletes a room that is no longer on the map. A spawn is a deploy step, with a backup before it, and the Alpha Runbook says so when the first map ships.
*Rejected:* building in the game, or prototypes in the database (`XYZGRID_USE_DB_PROTOTYPES`). The first is undone by the next spawn; the second takes the map's words out of git.

### XG5 — A map holds at most 25 × 25 rooms (question 3)

The ceiling is §3's second row: 81 s to spawn, 2.4 s to parse, 4.7 MB of matrix. A larger area is several maps joined by transition nodes (Evennia Reference §14.3). It is a ceiling on a map, not on the grid: parsing and the database grow with the rooms however they are cut, and only the matrix is saved by cutting.
*Rejected:* one map to an area. At 2,500 rooms it is eight minutes to build and 75 MB.

### XG6 — What is not the map (question 3)

A room's own data — `is_haven`, `start_distance`, the `creature_spawn` tag, the seasonal descriptions — stands in the map's prototypes. Objects in a room — a `ResourceNode`, a scroll — are laid by the seed as today, with the room's coordinate as its key in place of a `seed_id`.
*Rejected:* everything by the seed. A room's data would have two sources, and `spawn` writes over one of them.
**Resting on an assumption:** that a prototype's tags and attributes are written again correctly at a second spawn was read (`batch_update_objects_with_prototype`, `exact=False`) and not tried. It is tried in the foundation (OQ-XG3). *(2026-12-16, Rev 2: tried in the sandbox on a bare game. The assumption holds for what a prototype states — written at the first spawn, written back when changed by hand, changed when the prototype changes — and what the seed laid in the room is left alone. It does not hold for what a prototype stops stating: the tag or the attribute stays on the room. The seed's grid pass takes it away (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` §4, XGD2, XG-T7).)* *(2026-12-17, Rev 6: built and merged at `alpha-20261217` — the pass is `world/seeding.py` `_clear_rooms`, held by XG-T7's ten tests, and seen in the game at XG-T9: `creature_spawn` put on Old Field by its prototype and taken out of the map stayed through a spawn and went at the seed, `cleared 1`. Two things XG6 says were built otherwise: an object's key is a seed id that carries the coordinate, `alpha.node.<zcoord>.<x>.<y>.<prototype>` (XG-T6), not the coordinate in a seed id's place; and a dict or a list among a room's own data, as `spawn_creatures` is, reaches the room empty, so no map states creatures until OQ-XG12 is settled.)*

### XG7 — The grid room is `GridRoom(XYZRoom, Room)` (question 1, the grid's half)

One class, named in `XYZROOM_PROTOTYPE_OVERRIDE`. A test locks the order: `return_appearance` from `XYZRoom`, `get_display_desc` from Extended Room, `at_object_receive` and `at_object_leave` from the project's `Room`. No shared mixin is written. The roadmap's candidate — a mixin consumed by both sides — waits for a second kind of room to exist (OQ-XG7).
*Rejected:* the mixin now. It would be written for a wilderness side that is not chosen.

### XG8 — The minimap is off in the foundation

`map_display: False` in the map's options. The map is sent before each description as a message the webclient has no place for (§2.1). It is decided when Adam has seen it in telnet and in the webclient; a pane for it is a task of its own (BACKLOG, *Webclient: the grid's minimap has no pane*). *(2026-12-16, Rev 3: off on the class rather than in the map's options — `GridRoom.map_display = False` (XG-T1's STOPP 0). The contrib reads a kwarg, then the map's `options`, then the class (`xyzroom.py:453`), so a map that says nothing is off, and one map can still turn it on in its options when this is decided.)*
*Rejected:* on from the start — a map before every room's description, in a client that does not know what it is.

### XG9 — In a grid room a resource is an object (question 2, the grid's half)

A `ResourceNode` in a grid room is an object in the room, as today, and `CmdForage` finds it through `location.contents` as today. A grid room is still there when it is left, so Evennia Reference §14.6 does not apply to it. Resources as coordinate data are a question of the large surfaces alone (OQ-XG8). The interim placement rule of roadmap Rev 27 is narrowed with this: nodes may be placed in grid rooms, by the seed (XG6); *never in rooms this stage may recycle* stands.
*Rejected:* coordinate data everywhere now, for one system. `CmdForage` and the nodes would be written again before the large surfaces have a shape.

---

## 5. Open questions

- **OQ-XG1 — What carries the large surfaces.** Grid maps generated from the atlas, the wilderness contrib with §2.4 mended, or a third way. §3 says what the first costs per room and §2.4 what the second costs in code. *Decided at sub-step 4.*
- **OQ-XG2 — The scale** (Atlas QQ2): how many rooms make a cell. The session did not decide it — there was no export to read. *Decided at sub-step 3, after the spike, against Legend's walking day (Atlas QP-L2) and §3's cost per room.*
- **OQ-XG3 — Does a second spawn write a prototype's tags and attributes as XG6 assumes,** and does it leave alone what the seed laid in the room? *Tried in the foundation, before the first map ships.* *(2026-12-16, Rev 2: **answered** — it writes and changes, it leaves the seed's objects, and it does not remove what the prototype no longer states (XGD2). Held by a test at XG-T7.)* *(2026-12-17, Rev 6: held — XG-T7 is merged at `alpha-20261217`.)*
- **OQ-XG4 — The minimap** (XG8): on or off, its range, and a pane in the webclient. *After Adam has seen it.*
- **OQ-XG5 — Whether and how the alpha's nine rooms move into the grid** (XG3).
- **OQ-XG6 — The pathfinding.** The matrix is what a large map pays most for, and it serves the contrib's `goto` and `path` commands and the path drawn on the map. Whether the project wants them, and whether `XYZGridCmdSet` is added to the character's cmdset at all, is for the foundation's decomposition. *(2026-12-16, Rev 2: **closed** by XGD3 — a cmdset of the project's own with the contrib's `teleport`, `open` and `map`, for builders; `goto` and `path` are left out (OQ-XG11). The matrix is built at every load of the grid whether or not the commands exist (`xyzgrid.py:174`), so leaving them out saves nothing.)*
- **OQ-XG7 — The shared room base** (question 1, the other half): only if a second kind of room is chosen at OQ-XG1.
- **OQ-XG8 — Resources and creatures on the large surfaces** (question 2, the other half): coordinate data made into an object at harvest, and where a creature's home and a spawn count live when a place is not a stored room. Only at OQ-XG1.
- **OQ-XG9 — The grid's loading on a running server.** Whether parsing holds the reactor, and when after a reload it happens (§3, *not measured*). *(2026-12-17, Rev 5: **answered**, measured in the sandbox on `feature/world-grid-foundation` at `74cf70d` with a started server and a telnet client that sent a command every 0.2 s. **When:** not at a reload or a start — no line of the grid's appeared in `server.log` at either. The grid is loaded the first time something in the server asks for it: the first `look` in a grid room (`XYZRoom.return_appearance` fetches the map before it asks whether to draw it, `xyzroom.py:451`, so the minimap being off (XG8) does not spare it), the seed, `teleport` or `map`; each goes through `get_xyzgrid` or the `grid` property (`xyzgrid.py:304`, `:44`). The docstring's *done on a server reload* (`xyzgrid.py:138`) describes no caller. **Whether it holds the reactor:** yes — it runs in the command that asked, and every player waits. With `alpha_north` and a test map of 25 × 25 (625 nodes, a matrix of 4.7 MB, added and not spawned) the first `look` after a reload took 53 ms, and 106 ms when the test map's matrix had been deleted from `server/.cache/` and was built again; inside the server, the test map's parse took 38–46 ms, its matrix 46 ms built and 3 ms from the cache. **A spawn beside the running server** did not slow it (3–7 ms a command across it, 3–5 ms before), but the server kept the rooms it held in memory until a reload: a description the spawn changed read as before, and a room the spawn deleted stayed for the character standing in it, who looked and walked out of it, while the database had moved them to their `home`; after the reload they stood in the Old Temple, told nothing. So the Alpha Runbook §7 (Rev 27) has the server stopped while a map is spawned (XG-T8's STOPP 0, Adam, as recommended). See §3's note for the figures that disagree with this one.)* *(2026-12-17, Rev 6: seen on the home machine too, at XG-T9's protocol: after `evennia reload` no grid line in `server.log` until the first `look` in Old Field.)*
- **OQ-XG10 — The design notes that name Stage 6.** Sixteen notes under `docs/system_designs/` name the stage — Atlas, Housing, Hunting, Projectile, Water, Farming, Fishing, Foraging, Forest, Light, Pottery, Rendering, Rest, Storage, Homunculus and the series handoff — and the Housing note asks to be read at this session (*where plots stand*, its §6). Only the Atlas note was read before the locks (§7). *Read at the foundation's decomposition, each at the lines that name the stage, as Stage 5's close-out read its nineteen (CO-T4).* *(2026-12-16, Rev 2: **closed** — read before the foundation was cut, the Housing note's §6 whole; none asks anything of the foundation (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` §3). Eleven keep fixtures out of the wilderness because a shell is recycled, which does not reach a grid room (XG9); their own dated lines are XG-T10's.)*
- **OQ-XG11 — `goto` and `path` for players.** The contrib walks a character to a named room, a step every two seconds, through the ordinary exits. Whether this game walks for its player, and what a walk costs a body that tires, is a design question (XGD3; BACKLOG *The grid's `goto` and `path` are not given to players*). *After Adam has walked a grid map.*
- **OQ-XG12 — A dict or a list in a map's prototype.** XG6 has a room's own data stand in the map's prototypes, and a room that spawns creatures states `spawn_creatures`, a dict. A dict or a list there reaches the room empty: the grid keeps its maps in an Attribute, so the value comes back a `_SaverDict` or `_SaverList`, and the spawner's `value_to_obj` (`prototypes.py:1235`) rebuilds either without its contents (Evennia 6.1.0; read in the sandbox at XG-T7's STOPP 0, `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` XG-T7). How such a value reaches a grid room — a mend in `GridRoom`, a form that survives the Attribute, the seed writing it by coordinate, or a word to Evennia — is open. *Before any map states creatures in a room (the large areas at the latest); `world/maps/__init__.py` says no map may until then.* *(2026-12-16, Rev 4: added.)* *(2026-12-17, Rev 7: **narrowed by a trial**, in the sandbox on `main` at `f02739e` (Evennia 6.1.0): a map module whose room states `spawn_creatures` `{"rabbit": 2}` and a list, added with `evennia xyzgrid add` and spawned from the shell with the server stopped, as the Alpha Runbook §7 deploys a map, reached the room whole — the dict and the list — and a second spawn with the dict changed to `{"rabbit": 3, "wolf": 1}` wrote the new value whole. The grid stores its maps as a `_SaverDict` but reads a module's map from the module again at every load (`xyzgrid.py:160`), so what the spawner gets is the module's own plain dict. The fault XG-T7 found is a map **added as a dict** — the tests' maps — not a map added from a module. What is left open: a test that holds this for the deploy path, and whether `world/maps/__init__.py`'s prohibition is lifted for module maps. Next on the roadmap (Adam, 2026-12-17).)*

---

## 6. What comes next

Roadmap *Next*: the decomposition of the foundation (XG2, sub-step 2) — `GridRoom` and its test (XG7), the installation (the launcher command, the prototype modules, the override), one small hand-drawn map with its prototypes (XG4–XG6) beside the alpha's rooms (XG3), the minimap off (XG8), OQ-XG3 tried, and the Alpha Runbook's deploy step. Code on a feature branch, docs on `main`. *(2026-12-16, Rev 2: decomposed — `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md`, ten tasks in four components on `feature/world-grid-foundation`, not started.)* *(2026-12-17, Rev 6: built — merged as `3f3fb7c`, PR #47, tagged `alpha-20261217`, which L6.1 deploys; the deploy step is the Alpha Runbook §7's *A grid map* (Rev 27). Next in the stage is sub-step 3, the atlas spike (XG2, OQ-XG2), which waits on a Full export.)*

The Hunting note's sounding still follows this stage (roadmap *Hunting, after this stage*), and its coordinates are now the grid's until OQ-XG1 says otherwise. *(2026-12-17, Rev 7: the atlas spike waits — Adam's choice; OQ-XG12 comes first, then a second hand-drawn map with creatures or the alpha's deploy, L6.1 (roadmap *Next*, Rev 117).)*

---

## 7. Not read

- Evennia `main` against `v6.1.0` for the three contribs. Evennia Reference §14 found them identical on 2026-08-14; that was not done again.
- The Atlas note beyond QP6, QP22–QP23, QP-L2, QQ2 and §16 step 1.
- The other design notes that name Stage 6 (OQ-XG10). The Housing note's eleven lines that name the stage were read after the locks were taken, and none is opened by them: its BP4 — a plot is an authored room and a house that room's state, kept in attributes the map's prototype does not define — agrees with XG4 and XG6, and its BQ3, no house on a recycled shell, with XG1. Where plots stand is not decided here. *(2026-12-16, Rev 2: read at the foundation's decomposition, OQ-XG10 closed.)*
- `XYZGridCmdSet`'s commands, the launcher's `spawn` beyond what `XYZGrid.spawn` calls, and `MapTransitionNode` in use. *(2026-12-16, Rev 2: the commands and the launcher's `spawn` are read (Evennia Reference §14.12); `MapTransitionNode` is still not.)*
- The webclient's handling of a message type it does not know (§2.1). *(2026-12-16, Rev 2: read — `pw_text.js:64` shows every type but `room_contents` in the text area, so the map would be printed as text.)*
- *Legend* was not opened: nothing here is a rule of the book's.

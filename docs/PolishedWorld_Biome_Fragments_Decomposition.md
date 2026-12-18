# PolishedWorld — Biome Fragments Decomposition (the fragment library built: the words' module, the composition, the hook on `Room`: BF-T)

> **Rev 9 · 2026-12-18** — **DONE.** Docs only, on `main`, in the commit that closes the library, after its merge `29ca4da` (PR #50, tagged `alpha-20261218`), with Biome Fragments Design Rev 3, Lessons Rev 43 (816–828), the System Map Rev 22, Testing Reference Rev 43, BACKLOG Rev 183, the Alpha Runbook Rev 31, roadmap Rev 124, `docs/system_designs/HANDOFF.md` Rev 49 and README Rev 189: the status line and BF-T8's *Shipped* line. **Choices at BF-T8's STOPP 0** (Adam, 2026-12-18, each as recommended): the tag, the box left on `alpha-20261217`, and one docs commit — each in the *Shipped* line, tried in the sandbox before it was put to him. One thing was found and mended before the merge: BFM1–BFM3 had been skipped since BF-T2.
> **Rev 8 · 2026-12-18** — docs only, on `main`, with README Rev 188: the status line, BF-T7's *Shipped* line and two lesson candidates (13, 14). BF-T7's one commit is on `feature/biome-fragments` as `ea0bfb2`, not merged. **Choices at BF-T7's STOPP 0 and STOPP 1** (Adam, 2026-12-18, each as recommended): the protocol, how another season and time of day are seen, OQ-BF7's answer, what an indoor room gets, and the human traces — each in the *Shipped* line, tried in the sandbox before it was put to him. The reading changed one thing, an indoor room lays no lines. Two things the handoff read without trying were found otherwise, one mutant was built otherwise than STOPP 1 put it, and a quote in STOPP 1 and in the commit's message is corrected; the *Shipped* line says how. BF-T8 is next.
> **Rev 7 · 2026-12-18** — docs only, on `main`, with README Rev 187: the status line, BF-T6's *Shipped* line and one lesson candidate (12). BF-T6 is on `feature/biome-fragments` as `111384b`, not merged. **Choices at BF-T6's STOPP 0** (Adam, 2026-12-18, each as recommended): how the hook tells which rung of the chain answered, what each rung means for the lines, where the season, the time and the weather are read, and how a look is timed — each in the *Shipped* line, tried in the sandbox before it was put to him. Four things were built otherwise than §8 wrote, and the *Shipped* line says why; the first is `tests/test_grid_room.py`'s owner test, which held that a grid room's description comes from Extended Room. BF-T7 is next.
> **Rev 6 · 2026-12-18** — docs only, on `main`, with README Rev 186: the status line, BF-T5's *Shipped* line and one lesson candidate (11). BF-T5 is on `feature/biome-fragments` as `aa0f433`, not merged. **Choices at BF-T5's STOPP 0** (Adam, 2026-12-18, each as recommended): the new map's shape, how the words' rule reads a room, and where the pass's clearing is tried — each in the *Shipped* line, tried in the sandbox before it was put to him. Four things were built otherwise than §8 wrote, and the *Shipped* line says why; the first is a finding: the rule reads the map's own prototype, since the flattened one gives a room that states no `desc` the contrib's text. BF-T6 is next.
> **Rev 5 · 2026-12-18** — docs only, on `main`, with README Rev 185: the status line, BF-T4's *Shipped* line, Appendix D (the composition trial, verbatim) and two lesson candidates (9, 10). BF-T4 is on `feature/biome-fragments` as `2859478`, not merged. **Choices at BF-T4's STOPP 0** (Adam, 2026-12-18, each as recommended): the fact line kept when a room has both a coast and a river, what the function gives and how it is joined, its signature, and the order the lines give way in under the cap — each in the *Shipped* line, tried in the sandbox before it was put to him. Two things were built otherwise than §7 wrote, and the *Shipped* line says why: the function is given the key's words, not the key; and the room's own words and own season come as the texts the room shows, not as whether it has them. BF-T5 is next.
> **Rev 4 · 2026-12-18** — docs only, on `main`, with README Rev 184: the status line, BF-T3's *Shipped* line, Appendix C (the key trial, verbatim) and one lesson candidate (8). BF-T3 is on `feature/biome-fragments` as `caf294d`, not merged. **Choices at BF-T3's STOPP 0** (Adam, 2026-12-18, each as recommended): the function's signature, the place of a room with no map, and how the score's key is built — each in the *Shipped* line, tried in the sandbox before it was put to him. Nothing was built otherwise than §7 wrote. BF-T4 is next.
> **Rev 3 · 2026-12-18** — docs only, on `main`, with README Rev 183: the status line, BF-T2's *Shipped* line, Appendix B (the pair reading, verbatim) and two lesson candidates (6, 7). BF-T2 is on `feature/biome-fragments` as `0a05acc`, not merged. **Choices at BF-T2's STOPP 0** (Adam, 2026-12-18): five variants in every layer, Adam's number after the recommendation had moved from four base variants and two a state to four in every layer; the 95 lines as drafted; and their layout in the file — each in the *Shipped* line. Nothing was built otherwise than §6 wrote. BF-T3 is next.
> **Rev 2 · 2026-12-18** — docs only, on `main`, with README Rev 182: the status line, BF-T1's *Shipped* line and one lesson candidate (5). BF-T1 is on `feature/biome-fragments` as `f378a3a`, not merged. **Choices at BF-T1's STOPP 0** (Adam, 2026-12-18, each as recommended): the module's names, `facts` one level deep with `river`'s grades as its states, the seasons read from `Room.seasons_per_year`, and what one sentence is — each in the *Shipped* line. Two things were built otherwise than §6 wrote, and the *Shipped* line says why: the test that reads the maps reads the database, read only; and BFM1–BFM3 write a key into the module, which ships with none. No other choice is changed. BF-T2 is next.
> **Rev 1 · 2026-12-18** — first version, docs only, on `main`, with `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 2, World Grid Design Rev 14, the Atlas note Rev 7, Evennia Reference Rev 55, roadmap Rev 123, BACKLOG Rev 182, `docs/system_designs/HANDOFF.md` Rev 48 and README Rev 181. Decomposes the biome fragment library, which Biome Fragments Design §5 left as the large surfaces' decomposition's first question. Nine choices (BFD1–BFD9; Adam, 2026-12-18, each as recommended at three STOPPs) and eight tasks (BF-T1–BF-T8) in four components. **In short:** the library has a decomposition of its own, before the large surfaces' (BFD1); OQ-BF1 was tried before the cut and found a second default text, the contrib's *An empty room.* (BFD2, §4); so a generated room states an empty `desc`, and a room's own words are a `desc` that is not empty (BFD3); three of the five facts join a room's own data now (BFD5); the words come before the hook (BFD7). No code is written by this document.
> **Canonical:** `docs/PolishedWorld_Biome_Fragments_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` BF1–BF11 and OQ-BF1, OQ-BF5, OQ-BF7 and OQ-BF8; `docs/PolishedWorld_World_Grid_Design.md` XG4, XG6 and XG10; `docs/PolishedWorld_Evennia_Reference.md` §2.7 and §14.15; `docs/PolishedWorld_Tone_Guide.md` §5.
**Status:** **DONE** (Rev 9). BFD1–BFD9 are locked. BF-T1–BF-T8 are delivered: merged as `29ca4da` (PR #50), tagged `alpha-20261218`, not deployed; the documents are closed by BF-T8. The large surfaces' decomposition is next, in a chat of its own (§10).
**Feature branch:** `feature/biome-fragments` — one branch, one merge. Create it with `git switch -c feature/biome-fragments --no-track origin/main`, when BF-T1 writes code. BF-T8's documents go on `main`.
**Rough scope:** eight tasks, of which six write code or words (BF-T1–BF-T6), one is played in the game (BF-T7) and one is the suite, the merge and the documents (BF-T8). About eight to ten hours: two sessions at 5 h/week. Two new modules under `world/`, one method on `Room`, three fields in `world.maps.ROOM_OWN_DATA`; no stored field changes on a room that exists, no migration, and no spawn on the alpha's box (BFD5).
**Philosophy:** skynda långsamt — one key's words, read in the game in one room, before any generator writes a fact for 2,372 of them.
**Labels:** BF (the design's locks), BFD (this document's choices, §2), BF-T (tasks), BFM (mutations). The components are FL1–FL4. Open questions stay in the design note's series, OQ-BF. A `grep -rn` for `BFD`, `BF-T`, `BFM` before a digit and `FL` before a digit over `docs/`, `AGENTS.md`, `typeclasses/`, `server/`, `world/`, `commands/`, `tests/` and `tools/` gave no hit at `e87fd0a`, before they were used (lesson 468).

---

## 1. What the library is

The smallest thing that makes a room's text follow its place and its hour: a module of words for one biome key, `forest`; a pure function that picks a variant by the place and lays the layers in order; and one hook on `Room` that asks the contrib's chain first and lays the library's lines after it. A room with no `biome` reads exactly as it does today.

What it is not: the generator that writes a room's facts (the large surfaces' decomposition), BF2's table from the generator's biomes to the keys (the importer's), words for the other nine keys (BF3), the resource tables (BF11), a zone level (BF10), a room's own line for one layer (OQ-BF5), echoes or regional weather.

---

## 2. The source, and nine choices this document makes

Adam, 2026-12-18, at the home machine, from the handoff for the large surfaces' decomposition. BFD1–BFD2 at STOPP 0, BFD3 at STOPP 1, BFD4–BFD9 at STOPP 2, each as recommended.

- **BFD1 — The library has a decomposition of its own, taken before the large surfaces'.** Its tasks need neither the generator nor the atlas's export; the generator's need both. A generated cell with no library is 576 rooms that cannot be read, and BF3's test would keep it from opening. *Rejected:* the library as a component of one decomposition — fifteen to twenty tasks in one document, the library's waiting on questions that are not theirs. *Rejected:* the large surfaces first.
- **BFD2 — OQ-BF1 is tried before the cut.** The design note placed the trial as a task in the decomposition. It was run first (§4), since the hook's tasks are cut by what it shows — as the foundation tried its second spawn before its cut (World Grid Foundation XGD1). *Rejected:* the trial as a task — the hook cut on what was read and not tried.
- **BFD3 — A generated room states `"desc": ""`, and a room's own words are a `desc` that is not empty.** §4: an empty string in a prototype reaches the room empty and stays so at a second spawn, while a prototype that states no `desc` leaves the contrib's *An empty room.* on the room. The hook knows no default text. A test holds that every room of a map in `world.seed_data.GRID_MAPS` that states a `biome` states a `desc`, empty or its own. **A known edge:** a room dug by hand in the game and given a `biome` keeps *You see nothing special.* as its own words until its `desc` is emptied or written. *Rejected:* the hook taking the two default texts for no words — two strings from two owners, one of them the contrib's, and an upgrade that rewords either gives the wrong text with no test to see it. *Rejected:* `Room.at_object_creation` no longer writing a default — the contrib's parent prototype writes its own whatever the hook does, and `tests/test_grid_room.py:166` holds today's.
- **BFD4 — Four components, eight tasks.** The words' module can be tested with no room, the composition with no database, and the hook last. *Rejected:* the composition inside the hook's task — its rules would be tested through a database for no gain.
- **BFD5 — Three facts join a room's own data now: `biome`, `coast` and `river`.** They are the three the library reads (BF9). `atlas_cell` and `height` join when the generator writes them. No spawn is needed on the alpha's box: a room without the fields reads `None`, as a room does where they stand as `None`. *Rejected:* all five now — two fields no code reads or writes and no test can press on.
- **BFD6 — The library is first seen in a room dug for the trial,** in the home machine's development database: a plain room given a `biome` and an empty `desc` from `@py` (BF-T7), deleted afterwards. *Rejected:* a key on `alpha_north` — its rooms have a `desc` of their own, so the base would never be seen (BF6), and a left upland is not `forest`. *Rejected:* a second hand-drawn map of forest — content, not the library.
- **BFD7 — `forest`'s words come before the hook.** The hook's tests and the game's protocol read the words a player will read. How many variants the key starts with is BF-T2's STOPP 0 (OQ-BF8). *Rejected:* the words last — the hook tried on made-up text, and the length (OQ-BF7) not judged until everything else is built.
- **BFD8 — The composition is pure functions in a module of its own, `world/room_layers.py`.** `world/room_fragments.py` owns words and nothing else (BF5). The functions take a room's facts and states and import nothing of the game, so they are tested without a database and share nothing between players. *Rejected:* the functions in `world/room_fragments.py` — two reasons to change one file (BF11's own argument).
- **BFD9 — A key that has any words has all of its words.** BF3's test reads the keys stated on maps in `GRID_MAPS`, and no room there states a `biome` yet, so as written it would pass while testing nothing. The form test also holds every key that has a word in the module to the whole form, so a half-written `forest` fails now. *Rejected:* waiting for the first generated map to give the test something to read.

---

## 3. Verified source anchors (read 2026-12-18, `main` at `e87fd0a`, tree `e551d3d`; Evennia `v6.1.0` as installed by pip)

**Evennia:**
- `evennia/objects/objects.py:1939`: `at_first_save` calls `at_object_creation`, inside the create.
- `evennia/contrib/grid/xyzgrid/xymap_legend.py:327`: a node with no room creates one, `Typeclass.create(self.prototype.get("key", "An empty room"), xyz=xyz)`; `:346`: the prototype is applied afterwards, `batch_update_objects_with_prototype(..., exact=False)`.
- `evennia/contrib/grid/xyzgrid/prototypes.py:35`: the parent `xyz_room` states `"desc": "An empty room."`.
- `evennia/contrib/grid/extended_room/extended_room.py:417`: `return self.attributes.get("desc", self.fallback_desc)` — the fallback answers only when the room has no `desc` Attribute at all; an empty one is shown empty.

**The project:**
- `typeclasses/rooms.py:59` `class Room(ObjectParent, ExtendedRoom, DefaultRoom)`; `:142` `seasons_per_year`; `:158` `times_of_day`; `:187` the comment that names `$timeofday(`; `:203` `room_states`; `:374–375` the default description in `at_object_creation`. `Room` does not define `get_display_desc`.
- `world/gametime_utils.py:46` `TIMES_OF_DAY`; `world/weather.py:23` `WEATHER_STATES`.
- `world/maps/__init__.py:61–72` `ROOM_OWN_DATA`, ten fields; its docstring says `desc` is in neither list because every prototype states it.
- `tests/test_grid_map.py:140`: every room of `alpha_north` states a `desc` that is true, so an empty one fails there today; `:141` every room states each field of `ROOM_OWN_DATA`.
- `tests/test_grid_room.py:166`: a `GridRoom` made by `create` has *You see nothing special.*
- `tests/test_grid_creatures.py:56–76`: `launcher`, `add` and `spawn`, the helpers that add a map from its module and spawn it as a new `evennia xyzgrid` process finds the grid.
- `world/room_text.py:199`: the project's look reaches `return_appearance`, and so the hook.

---

## 4. What was run

In the cloud sandbox, 2026-12-18, on the project's own classes: `main` at `e87fd0a`, Evennia 6.1.0, Python 3.13.18, in the test database (`evennia test --settings settings.py`). A map of five rooms, added from its module and spawned through `tests/test_grid_creatures.py`'s path, each room a `GridRoom`. Appendix A holds the two files.

**The order.** `Room.at_object_creation` ran first and wrote *You see nothing special.*; the prototype was applied to the room after it. Biome Fragments Design OQ-BF1 read it so.

**What a room holds and shows, after a first spawn:**

| The prototype states | `db.desc` | Shown at a look |
|---|---|---|
| no `desc` | `'An empty room.'` | `An empty room.` |
| a `biome` and no `desc` | `'An empty room.'` | `An empty room.` |
| `"desc": ""` | `''` | nothing |
| `desc` as an attribute holding `None` | `None` | nothing |
| `"desc": "Oaks."` | `'Oaks.'` | `Oaks.` |

A second spawn changed none of the five. With the first room's `desc` removed by hand, a third spawn wrote *An empty room.* back.

**OQ-BF1 is answered:** a generated room is not kept free of a default by leaving `desc` out — the contrib's parent prototype writes one over the project's — and it is kept free by stating an empty one (BFD3).

**Not run:** `evennia xyzgrid spawn` as a process of its own against a game's database; anything on a running server.

---

## 5. Dependency graph

```
FL1  T1 ─> T2
FL2  T1 ─> T3 ─> T4
FL3  T2, T4 ─> T5 ─> T6 ─> T7
FL4  T7 ─> T8
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): BF-T1 BFM1–BFM4, BF-T3 BFM5–BFM8, BF-T4 BFM9–BFM13, BF-T5 BFM14–BFM15, BF-T6 BFM16–BFM20. BF-T2 writes words and is pressed by BF-T1's form test; BF-T7 and BF-T8 have none. The runs are made in the cloud sandbox (Adam, 2026-11-24).

**Nothing is merged before BF-T8.** A task's *Shipped* line is written in the task's own turn.

**The names and the lines below are proposals.** Each is taken at its task's STOPP 0.

---

## 6. Component FL1 — The words

### Task BF-T1 — The words' module and its form
- **Goal:** `world/room_fragments.py` exists with the ten keys and the form a key's words take, and a test holds the form (BF5, BF3, BFD9).
- **Dependencies:** none.
- **Approach:** new `world/room_fragments.py`, plain data and no import of the game: the ten keys of BF2 as a tuple, and one mapping from a key to its `base`, `season`, `time`, `weather` and `facts`, each state holding one or more variants. It ships with no key written. STOPP 0 takes the names, how `river`'s three grades stand under `facts`, and where the seasons are read from (`Room.seasons_per_year` is on the typeclass; the form test may import it, the module may not).
- **Testing:** new `tests/test_room_fragments.py`, no database. On the module and on small made-up tables in the test: a key outside the ten fails; a key with any word has a base variant and a line for each season, each time of day (`world.gametime_utils.TIMES_OF_DAY`), each weather state but `clear` (`world.weather.WEATHER_STATES`), `coast`, and each of `river`'s grades; every variant is a non-empty string of one sentence; no variant holds `$`, `|` or `{`, since a line is sent as written and those are markup to the game; a time-of-day line names none of *sun*, *moon*, *star* and *sky* (BF8); every key a room states on a map in `world.seed_data.GRID_MAPS` has words. Each class's note says which mistake it presses on.
- **Red before green:** the module does not exist.
- **Mutations (BFM1–BFM4):** a weather state's line taken from a written key; a time line that names the moon; a variant of two sentences; the test reading only the keys on `GRID_MAPS` (BFD9's hole — killed by the made-up table).
- **In-game check:** none; nothing reads the module yet.
- **Commit:** `feat(fragments): the words' module and its form test (BF5, BF3)`
- **Shipped (Rev 2):** `f378a3a` on `feature/biome-fragments`, tree `f9577fb`, parent `eae31fa`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) The names: `BIOME_KEYS` (the ten of BF2, in its order), `RIVER_GRADES` (`brook`, `stream`, `river`) and `FRAGMENTS`, a key to its five layers; every variant collection is a tuple, since the module is shared by every player in the process and a tuple cannot be changed by mistake. *Rejected:* `KEYS` and `WORDS`, too general once imported. (b) `facts` is one level deep, as the other layers are: `coast` and each river grade are its states, so the form test, BF-T3's choice (a layer and a state) and BF-T4's composition read every layer one way; `RIVER_GRADES` stands in the module, which owns the vocabulary the generator reads (BF5). *Rejected:* `river` as a dict of its own under `facts` — a second shape three readers would each handle; the cost is that `river` names both the fact and its largest grade, which BF9 had already named. (c) The seasons are read from `Room.seasons_per_year`, the key `room_states` knows a pinned season by and `desc_<season>` follows; a plain `unittest.TestCase` imports it, `TIMES_OF_DAY` and `WEATHER_STATES` with no database. *Rejected:* `world.gametime_utils._SEASONS`, a private name and one more copy of the four words. (d) One sentence (BF8): a capital first, one `.`, `!` or `?` at the end and none before it, no line break and no space at either end; a semicolon is allowed. Tried on the Tone Guide's examples (§5.1, §5.2) before it was proposed: each of the twelve single sentences passes and each of the four texts of two or more fails. *Rejected:* splitting where an end mark is followed by a capital, which lets *rain falls on the oaks.*, *Rain falls on the oaks* and *Rain falls...the oaks drip.* through. A time line's sky words are matched as whole words from a list (*sun*, *sunlight*, *moon*, *moonlit*, *star*, *starlight*, *sky*, *skies* and their kin), so *stark* and *start* pass. **Built otherwise than the approach wrote.** The test that every key a map states has words reads the database, read only, as `tests/test_grid_map.py`'s classes do: flattening a room's prototype searches for its parent `xyz_room` among the saved prototypes too. It uses that module's `parsed_map` and `attr_value`. Every other class needs no database. And the module ships with no key, so a weather line cannot be taken from a written one: BFM1–BFM3 write into `FRAGMENTS` a `forest` that is whole but for one mistake, as BF-T2's words could be. **Tests:** `tests/test_room_fragments.py`, 25: `TestTheKeys` (2: BF2's ten keys written out, BF9's grades), `TestTheModulesForm` (1), `TestTheFormOnMadeUpTables` (12: a whole key passes, alone and stated by a map; a key outside the ten, a half-written key with no map stating it (BFD9), a key a map states with no words, a missing line in every layer and state, a missing base or layer, a state the game does not have, `clear`, an unknown layer and variants that are not a non-empty tuple of strings fail), `TestOneSentence` (5), `TestNoMarkup` (1), `TestTimeLinesLeaveTheSkyAlone` (3) and `TestEveryMapsKeysHaveWords` (1, with a guard that the maps were read). **Red before green:** without the module the test module failed to import. With `tests.test_grid_map` as neighbour, 36 OK in the sandbox and on the home machine (Adam, 2026-12-18). **Mutations:** `tools/mutants/bf_t1.toml`, in the code commit: BFM1 2, BFM2 2, BFM3 2 and BFM4 12, killed as predicted; each run reported no tests in parallel and was run again serially, as the harness does. **In-game check:** none; nothing reads the module yet.

### Task BF-T2 — `forest`'s words
- **Goal:** `forest` is written: its base variants and a line for every state the form asks (BF3, BF8).
- **Dependencies:** BF-T1.
- **Approach:** words only, in `world/room_fragments.py`. STOPP 0 takes how many variants the key starts with, for the base and for a state's line (OQ-BF8 stays open until players have walked a cell), and puts the drafts to Adam against the Tone Guide §5: what a cold, tired person would notice, the senses before sight, one sentence a line, a base of one or two sentences (OQ-BF7's leaning). The peninsula's forest is temperate deciduous and temperate rain forest on low ground by the sea (Atlas QQ4).
- **Testing:** BF-T1's form test, which now reads a written key; one test that `forest` is written at all, so that the words cannot be lost without a failure.
- **Red before green:** `forest` has no words.
- **In-game check:** none yet; the words are read in the game at BF-T7.
- **Commit:** `feat(fragments): forest's words (BF3, BF8)`
- **Shipped (Rev 3):** `0a05acc` on `feature/biome-fragments`, tree `0e29f40`, parent `f378a3a`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it (Adam, 2026-12-18). **The choices at STOPP 0** (Adam, 2026-12-18). (a) **Five variants in every layer:** the base and each of the 18 states, 95 lines. The recommendation was four base variants and two a state; Adam asked why not ten or a hundred, since variants cost nothing at a look. The cost is in the words: every line must hold beside every line it can meet, a layer's own words run out before its variants do and a line nearly like another reads worse than the same line, and what tells one room from another is its facts (BF9), not noise — so the count starts small and grows by BF7. Answering the question showed the recommendation itself was skewed: on a walk the season, the time and the weather are the same in every room, and each layer is chosen per room, so a state line of two variants repeats every other step and a base of four every fourth. It was moved to four in every layer, and Adam took five. *Rejected:* one line a state, 22 lines — every step in one state reads alike; ten or more a layer, 190 lines and up — more than can be read at a STOPP, and OQ-BF8 waits for players. (b) **The words as drafted**, put to Adam in two drafts against the Tone Guide §5: a base of one sentence, since BF-T1's form test holds every variant to one sentence, so OQ-BF7's *one or two* is one here and a text is at most five sentences — base, one fact, season, time and weather. Each layer keeps to words of its own — the base the trunks, the oak, the ash, the holly and the moss; the facts the water; the season the ground and the smell, so that it holds at night; the time the light and the birds, with no sky and no shadows; the weather the branches — and every pair of lines that can stand in one text was read (Appendix B). Human traces stand in a fifth of their rooms each (the axe-cut stump, the stepping stones, the slab, the mooring post, the punt); kept, for BF-T7 to judge. (c) **The layout:** within the key the layers in the order a room reads them (BF6), the states in their source's order, and each variant one line with no string split across lines, so a mended word is one line of diff. *Rejected:* `alpha_north`'s strings split over lines. **Tests:** `tests/test_room_fragments.py`, 26: `TestTheModulesForm` gains `test_forest_is_written`, since the form test passes on a module with no key; the test module's docstring no longer says the module ships empty, and the module gains a comment on the layout and on each layer's words. **Red before green:** with the module as BF-T1 left it, `'forest' not found in {}`. With `tests.test_grid_map` as neighbour, 37 OK in the sandbox, before the commit and on the fresh clone. **Mutations:** none (§6); BF-T1's form test presses on the words. **In-game check:** none; BF-T7 reads them. **Carried to BF-T7:** the time lines follow the game's clock, so dusk (18:00–20:00) says the light is nearly gone in summer too, and the evening lines (15:00–18:00) leave the light alone; and whether a fifth of the rooms with a human trace is too many.

---

## 7. Component FL2 — The composition

### Task BF-T3 — The variant a place reads
- **Goal:** a function picks one variant for a place, a layer and a state, the same at every look and after every restart, and a new variant moves only its share of rooms (BF7).
- **Dependencies:** BF-T1.
- **Approach:** new `world/room_layers.py`, standard library alone. The score of a variant is `hashlib.blake2b` over the map's name, the coordinate, the layer, the state and the variant's text; the highest wins. A room with no coordinate gives its dbref in the coordinate's place. STOPP 0 takes the function's signature and what stands for the map's name on a room with no map.
- **Testing:** in `tests/test_room_layers.py`, no database: picks written out for a handful of places, so that a change of hash or of the key's parts is seen; Biome Fragments Design Appendix A's property on 576 rooms — with a fifth variant every room that changes text changes to the new one; one variant is always chosen; no variant gives nothing and does not raise; two layers of one room do not follow each other.
- **Red before green:** the function does not exist.
- **Mutations (BFM5–BFM8):** the choice by modulo; `hash()` in place of `blake2b`; the variant's text left out of the score; the layer left out of the score.
- **In-game check:** none.
- **Commit:** `feat(fragments): the variant a place reads (BF7)`
- **Shipped (Rev 4):** `caf294d` on `feature/biome-fragments`, tree `5ebeea0`, parent `0a05acc`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it (Adam, 2026-12-18). **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended, each tried in the sandbox first; Appendix C). (a) **The signature:** `variant_for(place, layer, state, variants)` gives a `str`, or `None` when `variants` is empty or `None`, and never raises for it. `place` is a tuple: a grid room's `xyz` as Evennia gives it, `(x, y, map's name)` — the map's name is the grid's Z, so the tuple holds both — and BF-T6 passes it untouched, with no reordering to get wrong; BF-T4 carries one argument through five layers. `state` is `None` for `base`, which has no states: `"base"` stands in the key as the layer, and as a state it would say the same thing twice and read as a state the form does not have (Adam's question). BF7 names the key's parts, not their order; the order is the place, the layer, the state and the text. *Rejected:* the map's name and the coordinate as arguments of their own — a room with no map would pass `""` and a dbref as a coordinate. *Rejected:* the function taking the room — its test would need the database (BFD8). (b) **A room with no map** is its dbref alone, `("#123",)`: nothing stands for a map's name. It never gives a grid room's key, since it has one part where a grid room has three and a coordinate holds no `#`. A known edge: a room dug by hand and given a `biome` reads otherwise in the home machine's database and on the alpha's box, where its dbref differs; a grid room reads alike in both. *Rejected:* the room's name — a renamed room would change text, and two rooms of one name would read alike. (c) **The key:** each part as `str(part)` in UTF-8 with its length before it, `<length>:<bytes>`, `None` an empty part; `hashlib.blake2b` with `digest_size=8` (`DIGEST_SIZE`), the highest digest compared as bytes. `1` and `"1"` give one key, so a place read as strings moves no room. *Rejected:* parts joined by `|`, as Appendix A of the design note joins them — `("a|b", "c")` and `("a", "b|c")` give one key. *Rejected:* JSON — no collision, but it tells `1` from `"1"`, and Evennia reads a coordinate's tag as an int. *Rejected:* NUL between the parts — it holds only while no part holds a NUL, and nothing tests a map's name or a dbref for one. Digest sizes 16 and 64 moved 109 and 114 rooms where 8 moved 122, each near a fair share of 115. **Tests:** `tests/test_room_layers.py`, 14, no database, on variants made up in the test so that a mended word in `world/room_fragments.py` moves no test: `TestTheKeysBytes` (5: the key written out as bytes, the dbref alone, a border in a part, `1` and `"1"`, `None`), `TestPicksWrittenOut` (1: five places, three layers, fifteen picks written out from the first run, the same with `PYTHONHASHSEED` 1 and 2), `TestAddingAVariant` (2: the design note's Appendix A rooms and variants — every room that changes changes to the fifth, 122 of 576, and the fifth wins a fair share), `TestOneVariantAlways` (3: one of the variants, the same at a second call, a single variant read, and the variants' order moves no room), `TestNoVariants` (2) and `TestLayersDoNotFollowEachOther` (1: two layers with one state and one set choose alike in 107 rooms of 576). A fair share is held as 86–144 of 576, three standard deviations about 115.2; the function is not random, so a count inside it today is inside at every run. **Red before green:** without the module the test module failed to import. With `tests.test_room_fragments` as neighbour, 40 OK in the sandbox, on the fresh clone and on the home machine (Adam, 2026-12-18). **Mutations:** `tools/mutants/bf_t3.toml`, in the code commit: BFM5 (modulo) 3, BFM6 (`hash()`) 1, BFM7 (the text out of the score) 5 and BFM8 (the layer out of the score) 2, killed as predicted; each run reported no tests in parallel and was run again serially, as the harness does. BFM6 is killed by the fifteen picks alone: a salted `hash()` matches all of them by chance once in 5¹⁵. **Measured:** a look's five layers of five variants cost about 50 µs in the sandbox (Appendix C, line 6). **In-game check:** none.

### Task BF-T4 — The layers in order
- **Goal:** a function turns a room's facts and states into its lines: base, facts, season, time, weather (BF6), within the length the Tone Guide allows (OQ-BF7's leaning).
- **Dependencies:** BF-T3.
- **Approach:** in `world/room_layers.py`. It is given the key, `coast` and `river`, the season, the time of day and the weather, whether the room is indoors, whether the room has words of its own and whether it has a description of its own for the season; it returns the lines. A room's own words stand in the base's place; its own season stands in the season line's place; indoors there is no time line and no weather line; a key with no words gives no lines and never raises at a look. The cap is a named constant, five sentences, and the season line gives way first. STOPP 0 takes which fact line is kept when a room has both a coast and a river, and how the lines are joined to the base.
- **Testing:** in `tests/test_room_layers.py`: the order; each of the four rules above; `clear` gives no weather line; the cap, with a base of one sentence and of two; a key that is not written.
- **Red before green:** the function does not exist.
- **Mutations (BFM9–BFM13):** two layers changed about; the base laid beside a room's own words; a weather line indoors; the season line laid beside a room's own season; the cap taken away.
- **In-game check:** none.
- **Commit:** `feat(fragments): the layers laid in order (BF6)`
- **Shipped (Rev 5):** `2859478` on `feature/biome-fragments`, tree `51300c3`, parent `caf294d`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it (Adam, 2026-12-18). **Found before the choices:** the cap bites on every hand-built room with words of its own, not now and then. Each of `alpha_north`'s twelve rooms has three sentences in its `desc` and three in its `desc_winter`, so with a fact line and three state lines it would read seven; a generated room, whose base is one sentence, never reads more than five over every state and fact (Appendix D, sections 1 and 2, and the recount). So the order the lines give way in after the season was put as a fourth choice. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended, each tried in the sandbox first; Appendix D). (a) **The fact line** of a room with both a coast and a river is the river's: the river runs through the room and is followed from room to room, and the coast's lines speak mostly of a shore nearby. *Rejected:* the coast's — the river would vanish where it meets the sea. *Rejected:* both — six sentences with the base, and Appendix B never read a coast line beside a river line. *Rejected:* chosen by the place — a river seen in every other room of its course. (b) **What it gives:** a tuple of lines, which BF-T6 joins to the contrib's text with one space, in one paragraph, as Tone Guide §5 writes a room and as `alpha_north`'s own words stand. *Rejected:* a line break between them — five facts read as a list, and a room with words of its own read as two texts. *Rejected:* a string — the tests would split it into sentences again. (c) **The signature:** `lines_for(place, words, *, coast, river, season, time, weather, indoors, own_words="", own_season="")`, all after `words` keyword-only, since five of them are strings and a mix-up between them would not show. `words` is the key's words, `FRAGMENTS.get(biome)`, `None` for a key with none, so the module still owns no words and its tests read made-up tables as BF-T3's do. `own_words` and `own_season` are the texts the room shows, `""` or `None` for none, since the cap must count their sentences; a blank text is no words (taken while building, not at the STOPP). A sentence ends at `.`, `!` or `?` before a space or the end, and a run of them is one end: 3, 2 and 2 on the Tone Guide's examples, 3 on each of `alpha_north`'s rooms. *Rejected:* whether the room has own words, as booleans with a count of sentences beside them — two arguments that can disagree. (d) **The cap:** `MAX_SENTENCES = 5`; the room's own words are never cut; the lines give way in `GIVE_WAY`'s order, season, facts, time, weather. With own words of two sentences the season goes, of three the fact too, of four the time too, and of five or more every line (Appendix D, section 4). The weather goes last, since it changes most and is what a player needs to know; the fact goes early, since where the cap bites the room's own words already tell its place, and in a generated room the cap never bites. *Rejected:* the fact last — the one line about the place, but where the cap bites the place is told already. The base is not in `GIVE_WAY`: it is laid only when the room has no words of its own, and is then one sentence. **Built otherwise than the approach wrote.** The function is given the key's words, not the key (c); and the room's own words and own season as texts, not as whether it has them, since a room with three sentences of its own would otherwise be counted as one and read seven (c, d). **Tests:** `tests/test_room_layers.py`, 38, of them 24 new, no database, on made-up words of one line a state, named after it, so a text reads as the layers it laid; `clear` has a line in them, which no written key may have, so that the rule against it is pressed on: `TestTheOrder` (2: the order, and each line the variant its place chooses in its own layer and state), `TestTheFactLine` (4), `TestOwnWords` (2: in the base's place; empty, blank and `None` are no words), `TestOwnSeason` (2), `TestIndoors` (1), `TestTheWeather` (2: `clear` and none), `TestTheCap` (5: the constants, a base of one sentence laying all five, own words of two to six sentences, own season's sentences counted, never more than five but own words never cut), `TestCountingSentences` (3) and `TestNoWords` (3: no words, a missing layer, a state or a grade with no line). **Red before green:** without the function the test module failed to import. While building, a constant of the new tests, `FOUR` (own words of four sentences), took the name of BF-T3's four variants and failed its tests; the new ones are `OWN_TWO`, `OWN_THREE` and `OWN_FOUR`. With `tests.test_room_fragments` as neighbour, 64 OK in the sandbox, on the fresh clone and on the home machine (Adam, 2026-12-18); `tests.test_room_layers` alone the same with `PYTHONHASHSEED` 1 and 2. **Mutations:** `tools/mutants/bf_t4.toml`, in the code commit: BFM9 (the facts and the season changed about) 7, BFM10 (the base beside own words) 4, BFM11 (a weather line indoors) 1, BFM12 (the season line beside own season) 2 and BFM13 (the cap taken away) 3, all killed; each run reported no tests in parallel and was run again serially, as the harness does. BFM10 killed one test more than predicted: the base is not in `GIVE_WAY`, so laid beside own words of six sentences it makes seven that the cap cannot take back, and never more than five fails too; the prediction stands in the file with the run beside it. **In-game check:** none. **Carried to BF-T6:** the own texts are passed as the room shows them, so a `$state()` in a room's words is counted as it reads; and a room with an empty `desc` and a description for the season of its own shows that description in the chain's answer, with the base laid after it, so its season stands before its base — which rung of the chain answered is that task's STOPP 0. **Carried to BF-T7:** whether the order the lines give way in reads well in a hand-built room; and the count reads an ellipsis inside a sentence as two sentences (Appendix D, section 3), which no room's words in `world/maps/` hold today.

---

## 8. Component FL3 — The hook

### Task BF-T5 — The facts in a room's own data
- **Goal:** `biome`, `coast` and `river` are a grid room's own data (BF9, BFD5), and a map can state a room with a key and no words of its own (BFD3).
- **Dependencies:** BF-T2, BF-T4.
- **Approach:** `world/maps/__init__.py`: the three fields join `ROOM_OWN_DATA`, and the docstring's paragraph on `desc` says what an empty one is for. `world/maps/alpha_north.py`: the wildcard states the three at `None`, `False` and `None`. New `tests/grid_fragment_map.py`, a module map as `tests/grid_creature_map.py` is: a room with a key and `"desc": ""`, one on a coast, one on a river, one with a key and words of its own, one indoors, and one that states no `desc`. `tests/test_grid_map.py:140` is changed to its new rule: a room states a `desc` that is true, or states a `biome` and a `desc` that may be empty.
- **Testing:** the rule above on every map in `GRID_MAPS` and on the new map; in `tests/test_grid_fragments.py`, with `tests/test_grid_creatures.py`'s helpers, §4's table held on the new map — the empty `desc` empty after a first and a second spawn, and the room that states none holding *An empty room.*, which is Evennia 6.1.0's behaviour, kept so that an upgrade that changes it is seen; the three facts reach their rooms; the seed's grid pass clears a fact a prototype stops stating.
- **Red before green:** `alpha_north`'s wildcard does not state `biome` (`tests/test_grid_map.py:141`).
- **Mutations (BFM14–BFM15):** a keyed room's `"desc": ""` left out; a fact left out of `ROOM_OWN_DATA`.
- **In-game check:** none; no spawn is asked of any database (BFD5).
- **Commit:** `feat(grid): biome, coast and river are a room's own data (BF9, BFD3)`
- **Shipped (Rev 6):** `aa0f433` on `feature/biome-fragments`, tree `b55fd08`, parent `2859478`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it (Adam, 2026-12-18). **Found before the choices:** the contrib flattens a room's prototype with its parent `xyz_room`, which states `"desc": "An empty room."` (`xyzgrid/prototypes.py`; the settings' override changes only the typeclass), so a room that states no `desc` has one once flattened. `tests/test_grid_map.py`'s `assertTrue(desc)`, the line §8 changes, read the flattened prototype and would have held for a room that states none; the rule had to read the map's own prototype instead. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended, each tried in the sandbox first). (a) **The map:** `tests/grid_fragment_map.py`, six rooms in one row, `ZCOORD = "test_grid_fragments"`, outside `GRID_MAPS` as `tests/grid_creature_map.py` is. Every room states `biome: "forest"` and names `xyz_room` as its parent itself, with no parent of the map's, so that Bare states no `desc` at all: Glade (`""`, no fact), Shore (`""`, `coast` true), Ford (`""`, `river` `stream`), Oakwood (words of its own and nothing more), Hut (`""`, `is_indoor` true and nothing more) and Bare (no `desc`). The map states no other field of `ROOM_OWN_DATA`. *Rejected:* a 3 × 2 grid — it tries nothing a row does not, with more links to read. (b) **The words' rule** reads `desc` from the map's own prototype, following parents the map holds as dicts and stopping at one named by key (`states_desc`), and `biome` from the flattened one (`attr_value`): a room states a `desc`, and it is empty only where the room states a `biome`. BFD3's test is the rule's second half, so one test. On every map in `GRID_MAPS` no room breaks it; on the new map only Bare does, and the test asks for Bare, so the reading is never vacuous (candidate 2). Tried: `alpha_north`'s twelve rooms state a `desc`, the new map's six all but Bare. *Rejected:* comparing the flattened `desc` with *An empty room.* — the contrib's text in a test, as BFD3 rejected it for the hook. (c) **The clearing** is tried in `tests/test_seeding.py`, whose pass reads `ROOM_OWN_DATA` and nothing else: the Lair of `clear_map` states the three facts (`LAIR_FACTS`: `forest`, true, `brook`) in the first version and not in the second, which a dict map carries, since only a dict or a list reaches the room empty. Tried: with the three in the list the class's ten tests passed; with `coast` out of the list the log line's test failed on it. *Rejected:* a test of its own in `tests/test_grid_fragments.py` — it would set up the seed and patch `GRID_MAPS` again, which the class there does already. **Built otherwise than the approach wrote.** The words' rule reads the map's own prototype, not the flattened one (the finding). The fields test, which read `alpha_north` alone, reads every map in `GRID_MAPS`, as §8's *Testing* asks of the rule. Bare breaks the rule on purpose, so the rule is held on the new map as "Bare alone", not as "every room". The clearing is tried in `tests/test_seeding.py`, not in `tests/test_grid_fragments.py` (c). **Built as written:** the three fields in `world.maps.ROOM_OWN_DATA`, after the seasons; the module's docstring names their form as `lines_for` takes them (`None` or one of `BIOME_KEYS`; true or false; `None` or one of `RIVER_GRADES`) and says what an empty `desc` is for and why a room must still state one; `alpha_north`'s wildcard states them at `None`, `False` and `None`. **Tests:** `tests/test_grid_map.py`, 14, of them 3 new in `TestEveryRoomStatesItsWords`: the game's maps keep the rule, on the fragment map only Bare breaks it, and flattening gives Bare the contrib's text (Evennia 6.1.0, held so an upgrade that changes it is seen; it is the STOPP's trial, kept in git as a test, lesson 812). `tests/test_grid_fragments.py`, new, 9, on the map added from its module and spawned through `tests/test_grid_creatures.py`'s helpers: `TestADescAsTheMapStatesIt` (4: §4's table — an empty `desc` empty after a first and a second spawn, own words, and Bare's *An empty room.* after both) and `TestTheFactsReachTheirRooms` (5). `TestTheGridPassRemovesWhatAPrototypeNoLongerStates`, 11, 1 new (the Lair has lost its facts); the receipt and the log line's test read the three too. **Red before green:** with the three fields in the list and `alpha_north`'s wildcard not stating them, each of its twelve rooms failed the fields test. With `tests.test_grid_map`, `tests.test_grid_fragments`, `tests.test_grid_creatures`, `tests.test_seeding` and `tests.test_room_fragments`, 126 OK on the fresh clone and on the home machine (Adam, 2026-12-18); with `tests.test_room_layers`, `tests.test_grid_room`, `tests.test_distance` and `tests.test_haven` beside them, 276 OK in the sandbox. **Mutations:** `tools/mutants/bf_t5.toml`, in the code commit: BFM14 (Glade's `"desc": ""` left out) 3 and BFM15 (`coast` left out of `ROOM_OWN_DATA`) 2, both killed as predicted; each run reported no tests in parallel and was run again serially. **In-game check:** none; no spawn is asked of any database (BFD5). **Carried to BF-T6:** the fragment map is §8's map for *the rooms read as their prototypes say*; Bare holds *An empty room.* and a `biome`, so the hook reads that text as its own words and lays no base, which is BFD3's known edge as a generated room would meet it, and BFM20 is the mutant that presses on it.

### Task BF-T6 — The hook on `Room`
- **Goal:** a room with a `biome` shows the library's lines after the contrib's text, and a room without one reads exactly as before (BF6).
- **Dependencies:** BF-T5.
- **Approach:** `typeclasses/rooms.py`: `Room.get_display_desc` asks `super()` first and, for a room with a `biome`, lays BF-T4's lines after it. The season, the time of day and the weather are read from `room_states`, so a state pinned on the room wins as it does today (`:231–257`). The library's lines are not passed through the funcparser. Nothing is written to the room. The comment at `:187` that names `$timeofday(` is mended (Evennia Reference §2.7). STOPP 0 reads `ExtendedRoom.get_stateful_desc` (`:356–417`) again and takes how the hook tells which rung of the chain answered — the room's `desc`, its season, or a description for another state — since BF6's rules turn on it.
- **Testing:** new `tests/test_room_fragments_hook.py`, with a database. A room with no `biome` gives, character for character, what `ExtendedRoom.get_display_desc` gives — with a plain `desc`, with a winter description in winter, and with `$state()` in its text. A keyed room with an empty `desc` shows the base and its lines; with words of its own, those and the lines; with its own season, no season line; indoors, no time and no weather line; with `foggy` pinned, the fog's line whatever the global weather. A plain `Room` with a key gets the lines, not only a `GridRoom`. A line holding `$state(` in a made-up table is shown as written. Two lookers and two looks read the same text, and a look leaves the room's Attributes as they were. On `tests/grid_fragment_map.py`, spawned, the rooms read as their prototypes say.
- **Red before green:** a keyed room with an empty `desc` shows nothing.
- **Mutations (BFM16–BFM20):** the hook on `GridRoom` alone; lines laid in a room with no `biome`; the global weather read past a pinned state; the library's lines sent through the funcparser; the base laid for a room whose `desc` is the default text and not empty (BFD3's rule broken toward the rejected one).
- **In-game check:** BF-T7's.
- **Multiplayer:** the hook reads and never writes, and holds nothing between looks; ten players looking at once cost ten times one look. What one look costs beside today's is timed in the task and written in its *Shipped* line.
- **Commit:** `feat(rooms): the fragment library's lines at a look (BF6)`
- **Shipped (Rev 7):** `111384b` on `feature/biome-fragments`, tree `ce547de`, parent `aa0f433`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it (Adam, 2026-12-18). **Found at STOPP 0,** reading `get_stateful_desc` again and trying it on a project `Room`: the legacy form for the season, `f"{season}_desc"`, has its `f` (`:413`), so a `winter_desc` answers where a `{roomstate}_desc` never does; a season pinned with no description of its own falls through to the current season's (`:406–413`); and a description for the season that holds the same text as `desc` cannot be told from `desc` by its text. **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended, each tried in the sandbox first). (a) **Which rung answered:** the text still comes from `super()`, and `Room.desc_source(states)` names the rung — a mirror of the chain's order read on the room's cached Attributes, returning the rung (`state`, `season` or `desc`), the state and the Attribute's key. A test holds the mirror to the chain's text in fifteen cases (both legacy forms, a pinned season with and without a text, an empty `desc_winter`, three with no seasons defined), so an upgrade that changes the chain is seen. *Rejected:* comparing the shown text with the Attributes — it reads `desc` where the season answered when the two texts are the same, and lays a season line beside the room's own season (tried). *Rejected:* reading `desc` and `desc_<season>` directly — it misses the state rung, the legacy forms and the pinned season that falls through. (b) **What each rung means:** the text the chain shows is the room's own words whatever rung answered, as it is shown; a season's description is the room's own season too, so no season line; a time of day's or a weather's description takes its own layer's line away; any other state's stands in the base's place alone. So an empty `desc` with a winter text of its own reads that text and no base in winter: a contrib's season text replaces `desc` in the chain (§2.1 of the design note), so it replaces what `desc` stands for, and the season never stands before the base, which BF-T4 had carried here. *Rejected:* the base laid after the season's text — the place's sentence after the season's. *Rejected:* a state's text passed with no rule — *Rain hammers the bark.* followed by the library's rain line (tried). `lines_for` is not changed. (c) **The season, the time and the weather** are each the first of their kind in `room_states`, alphabetically, the chain's own order: a pinned `foggy` reads fog whatever the global weather, a pinned `clear` and a global `clear` both lay no weather line (tried). *Rejected:* `get_current_weather()` and `get_season()` read directly — a pin would lose to the global state (BFM18). A known edge, not measured: `room_states` is read twice in a look, once by the chain and once by the hook, so a weather change between the two can make them read different weathers. (d) **The timing:** `TestTheLooksCost`, which runs only with `PW_TIME_LOOK=1`: four rooms (no `biome` through the contrib's hook and through the project's, a keyed room with an empty `desc` and one with words of its own), winter, dusk and rain held still, one warm-up and 15 rounds of 1,000 looks of `get_display_desc` with the four interleaved in each round, printing the median, the least and the most, the difference from today and the queries. It asserts nothing. *Rejected:* timing a whole `look` — the messages drown the difference; a bound asserted — it differs between machines. A first trial of 5 × 1,000 looks, one room after another, gave +140 µs once and had today's path slower than the hook's at the next run. **Built otherwise than the approach wrote.** `tests/test_grid_room.py:87` held that `GridRoom`'s `get_display_desc` is Extended Room's; it now holds that it is `Room`'s and that the next class `Room` asks is `ExtendedRoom`, and `typeclasses/gridrooms.py`'s docstring says the same. The hook drops the chain's trailing whitespace before a line is laid, so a line never follows a line break. A failure in the library is caught at the look and logged with its trace, and the room's own text stands. And the mirror, first written, skipped the states when no seasons are defined; the chain reads them before that branch (`:392–404`), and three cases hold it. **Tests:** `tests/test_room_fragments_hook.py`, 26, one skipped unless `PW_TIME_LOOK` is set; each line a test expects is taken from `variant_for` and `forest`'s words layer by layer, never from `lines_for`: `TestARoomWithNoBiomeReadsAsBefore` (5: a plain `desc`, a winter text in winter, `$state()` in the text, a `biome` of `None` as `alpha_north` states it, the default it is created with — each against the contrib's hook and a literal), `TestAKeyedRoom` (11: the base and its lines, own words, own words counted as shown, own season, indoors, a pinned fog under three global weathers, a pinned clear, the default text as own words, a line holding `$state(` in a made-up table, one space after a text that ends in a line break, a key with no words), `TestTheChainsAnswer` (6: the mirror in twelve cases and in three with no seasons; a weather's, a time's and another state's description; the same text in `desc` and the season's), `TestEveryLook` (2: two lookers and two looks read alike; a look leaves the room's Attributes and tags as they were), `TestTheMapReadsAsItsPrototypesSay` (1: `tests/grid_fragment_map.py` spawned, its six rooms by their coordinates, Bare reading *An empty room.* as its own words) and `TestTheLooksCost` (1). **Red before green:** a keyed room with an empty `desc` showed `''`. With `tests.test_grid_room`, 45 OK in the sandbox and on the fresh clone; the thirty modules that build or read a `Room`, 1039 OK; `tests.test_room_layers`, `tests.test_grid_fragments`, `tests.test_names_room_messages`, `tests.test_seeding` and `tests.test_time_command`, 157 OK; on the home machine, with `tests.test_room_layers`, `tests.test_room_fragments` and `tests.test_grid_fragments`, 118 OK (Adam, 2026-12-18). **Mutations:** `tools/mutants/bf_t6.toml`, in the code commit: BFM16 (the hook on grid rooms alone) 14, BFM17 (a room with no `biome` read as `forest`) 5, BFM18 (the global weather past a pin) 2, BFM19 (the lines through the funcparser) 1 and BFM20 (the base laid beside a default text) 2, all killed as predicted; each run reported no tests in parallel and was run again serially, as the harness does. A first run, before `test_own_words_are_counted_as_they_are_shown` was written, killed BFM16 with 13 against a prediction of 13. **Measured:** one look of `get_display_desc`, median of 15 rounds of 1,000:

  | Room | Sandbox, three runs | Home machine (Adam) |
  |---|---|---|
  | today, no `biome` | 555–572 µs | 821 µs |
  | the hook, no `biome` | −1 to +9 µs beside today | +7 µs |
  | the hook, keyed, empty `desc` | +129 to +154 µs | +172 µs |
  | the hook, keyed, own words | +131 to +143 µs | +166 µs |

  One database query in each, as today: the Attributes the hook reads come from the room's cache. Ten players looking at once cost ten looks. The alpha's box was not timed. **In-game check:** BF-T7's. **Carried to BF-T7:** a hand-built room with an empty `desc` and a season text of its own reads no base in that season; a `desc` that is only `$state()` markup shows empty when its state is off, and then reads the base; and a room dug by hand keeps *You see nothing special.* as its own words (BFD3's known edge, now held by a test).

### Task BF-T7 — Read in the game
- **Goal:** Adam has read `forest` in the game, in telnet and in the webclient, and OQ-BF7 — how long a composed description may be — is decided.
- **Dependencies:** BF-T6.
- **Approach:** on the home machine, on the branch, after `evennia reload`: a room is dug, given `forest` and an empty `desc` from `@py`, and looked at as a player would see it; then with a coast, with a river, with `foggy` and `raining` pinned, with words of its own, and indoors. The protocol is written at the task's STOPP 0, which also reads what the development database offers for seeing another season and another time of day. The room is deleted afterwards. If the cap or the leaning changes, the change is a commit of its own with its test.
- **Testing:** none of its own.
- **Commit:** none, or `fix(fragments): …` for what the reading changes.
- **Shipped (Rev 8):** read in the game on the home machine, on the branch at `111384b` after `evennia reload`, in telnet and in the webclient (Adam, 2026-12-18). One commit, `ea0bfb2` on `feature/biome-fragments`, tree `5fcf440`, parent `111384b`; a `git am` on a fresh clone gave the same tree, and so did one on the home clone with its uncommitted `settings.py` line stashed around it. **Found at STOPP 0,** each tried in the sandbox or read in the code. `@roomstate` cannot be trusted to pin a state in this game: the contrib's toggle asks `room.room_states`, which `Room` fills with the clock's season, time and weather, so `@roomstate winter` in winter answers *Cleared room state 'winter'* and pins nothing, and so for the time it is and the weather it is; its list, which says it leaves the automatic states out, shows them. And the webclient's location panel does not show the description, as the handoff had it: it shows the room's name, exits, characters and things (`pw_room.js`), and the description goes to the text area as a message of its own (`type: "look"`), so the webclient's question is how the paragraph wraps there. **The choices** (Adam, 2026-12-18, each as recommended). (a) **The protocol** (STOPP 0): one room, `Skogsprov`, changed between readings, so the base stands still and each layer is seen alone. `time` and `weather` first (spring, 08:30, morning, raining); then an empty `desc` and `forest`, a coast, a stream, `foggy` pinned, `raining` pinned in its place, own words of three sentences, indoors, and another season and time pinned (winter, dusk). Each was read with a bare `look`, since `look here` sends one message with the lists in it; all eight were read in telnet and pasted back verbatim (the room was `#520`). The webclient read one text of five sentences in a second room (`#521`: a stream, winter and dusk pinned, the global rain), since both clients get one string and differ only in how it wraps. Both rooms were deleted, their pins removed first and `[]` read back. *Rejected:* a room for each reading — eight bases and eight rooms to delete; every reading in both clients. (b) **Another season and time** (STOPP 0): `@py here.add_room_state(...)` and `remove_room_state(...)`, which pin whatever the clock says; the protocol was run in the sandbox first. *Rejected:* `@roomstate`, for the finding above. (c) **OQ-BF7** (STOPP 1) is decided as its leaning, with no change of code: a base of one or two sentences, at most one fact line, `MAX_SENTENCES = 5`, and `GIVE_WAY` as it is — season, facts, time, weather. Read: a room with an empty `desc` read four or five sentences in one paragraph; own words of three sentences kept the time and the weather, lost the season and the stream, and stood whole. Measured over 576 rooms by dbref, every season, time and weather, and no fact, a coast or a river, a text with no words of its own is 131–365 characters, median 267: two to five lines at 78 columns, most often four. Evennia sends it as one line and the terminal wraps it; the webclient showed it on one line in Adam's wide window. *Rejected:* a cap of four — a room with a fact and a weather would nearly always lose the season, the one line of a generated room that tells it. (d) **Indoors** (STOPP 1): an indoor room lays no lines. Read: indoors with own words, the season and the stream came back once the time and the weather were gone, and *A stream runs between steep banks, loud over its stones.* stood under a roof; the frogs held only because they are heard. The words speak of trunks, banks and a canopy, and the generator makes no indoor room. *Rejected:* the fact and the season dropped indoors and the base kept — the map's Hut would read *An axe-cut stump squats among the oaks, its face split and silvered with age.* under its roof. STOPP 1 and the commit's message name *Holly crowds between the ash trunks* there, a variant put without being computed for the Hut; `variant_for` gives the stump, and it was run on `#520` and `#521` too, which gave the bases read in the game. (e) **The human traces** (STOPP 1) are kept: the mooring post read as a place someone had been, and a fifth of a layer's rooms is rare enough. *Rejected:* taking them out after one of the five was read in the game. **Read and left:** frost beside hard rain (winter pinned under the global rain) comes only of pins, since `SEASON_ALLOWED_WEATHER` rolls no rain in winter. **The commit,** `fix(fragments): an indoor room lays no lines (BF-T7)`: `lines_for` gives `()` indoors, and the time and weather rules lose their `indoors` clauses, now dead; a keyed indoor room with an empty `desc` shows `""`, as a room with neither a key nor a `desc` does. **Tests:** `tests/test_room_layers.py` `TestIndoors` is `test_indoors_lays_no_lines`, in five cases (none, a coast, a brook in fog, own words, own season); `tests/test_room_fragments_hook.py` has `test_indoors_there_are_no_lines` (own words alone, and `""` with none), and the map's Hut reads `""`. **Red before green:** with BF-T6's `lines_for`, both indoor tests and the Hut failed. 64 OK in the two modules in the sandbox and on the home machine (Adam, 2026-12-18); with `tests.test_room_fragments`, `tests.test_room_look`, `tests.test_grid_fragments`, `tests.test_grid_map`, `tests.test_grid_room`, `tests.test_seeding` and `tests.test_names_room_messages` beside them, 258 OK in the sandbox. **Mutations:** `tools/mutants/bf_t7.toml`, in the code commit: BFM21 (the hook reading no `is_indoor`) 2, killed as predicted. **Built otherwise than STOPP 1 put it:** one mutant, indoors laid again, killed by three tests; that is BF-T4's rule, which BFM11 holds, so BFM11 was moved onto the new line in `bf_t4.toml` and BFM21 presses on the hook's side. BF-T4's and BF-T6's mutants were run again: BFM9 6, BFM10 4, BFM11 1, BFM12 2, BFM13 3, BFM16 13, BFM17 5, BFM18 2, BFM19 1 and BFM20 2, all killed as predicted; BFM9 and BFM16 one fewer than before, since the indoor tests hold no lines, which their files say. Each run reported no tests in parallel and was run again serially, as the harness does. **Carried to BF-T8:** OQ-BF7's answer and the indoor rule into Biome Fragments Design (its BF6 says indoors gives no weather line and no time line); `@roomstate`'s toggle into BACKLOG, as found, not mended.

---

## 9. Component FL4 — The close

### Task BF-T8 — The suite, the merge and the documents
- **Goal:** the branch is merged and the registers say what was built.
- **Dependencies:** BF-T7.
- **Approach:** the whole suite in parallel on the branch; the mutants of BF-T1–BF-T6 killed again; the merge by merge commit. STOPP 0 takes the tag and whether the alpha's box is given it — a deploy of this is a `reload`, with no spawn (BF1, BFD5). Then docs on `main`: the lesson candidates (§10) into the Lessons register; Biome Fragments Design (OQ-BF7's answer; what was built otherwise than BF6 says, if anything); the System Map (the two modules and the hook); Testing Reference; BACKLOG *Biome fragment library* and what the library triggers (*Room echoes*, *Regional weather*, *Light & darkness*, each read, none taken); roadmap; HANDOFF, README and this document **DONE**. `docs/board.md` is Adam's.
- **Commit:** the merge, then `docs: close out the fragment library (BF-T8)`
- **Shipped (Rev 9):** the branch at `db9bc0c` (tree `78e8a93`), merged as `29ca4da` by PR #50 with a merge commit, tree `344b5cc` — the tree `git merge-tree --write-tree origin/main origin/feature/biome-fragments` gave before the PR — and tagged `alpha-20261218`, annotated. **The mutants first:** all 21 of `bf_t1`, `bf_t3`–`bf_t7` were run in the sandbox one spec at a time, as predicted from each spec's last run line, and BFM1–BFM3 came back SKIPPED: they wrote a whole key into BF-T1's empty `FRAGMENTS = {}`, which BF-T2 filled, so their `old` had matched nothing since `0a05acc` and no *Shipped* line had said so. Each was made again with the same mistake in `forest` as written — the `foggy` line taken away, a night line naming the moon, a base variant of two sentences — and killed by the two tests that read the module, 2, 2 and 2 as predicted; BFM4 12, BFM5–BFM8 3, 1, 5, 2, BFM9–BFM13 6, 4, 1, 2, 3, BFM14–BFM15 3, 2, BFM16–BFM20 13, 5, 2, 1, 2 and BFM21 2, all killed as predicted. One commit on the branch before the merge, `test(mutants): BF-T1-BF-T7's mutants run again (BF-T8)` (`db9bc0c` at home, `13d12b1` in the sandbox; the same tree on a fresh clone), gives the three their new `old` and each spec its run line; no test reads `tools/mutants/`. **The suite:** counted with `CountRunner`, 5 064 at the tip, and run on Adam's machine on `db9bc0c` with the `settings.py` line stashed: `Found 5064 test(s)`, `Ran 5064 tests in 602.656s`, `OK (skipped=1)`, the skip being BF-T6's timing of a look, which runs with `PW_TIME_LOOK=1` alone. The merge's tree differs from the tip only under `docs/`, which no test reads, so the suite was not run again (lesson 246). **The choices at STOPP 0** (Adam, 2026-12-18, each as recommended). (a) **The tag:** `alpha-20261218` on the merge, annotated, as the convention has it. *Rejected:* no tag, as for OQ-XG12's merge — that was a mend, this a feature the next deploy names. (b) **The box waits** on `alpha-20261217`: no room on it states a `biome` — `alpha_north`'s twelve have words of their own and no key (BFD6) — so no player would read a line of the library there, and L6.2's rehearsal restores the box's tag and the night of 2026-12-19, which a deploy tonight would move. Tried before it was put, in a sandbox server through `evennia shell`: a database made on `alpha-20261217` by the runbook's fresh order, then the merge's code with a start and no spawn, read every look in `alpha_north` as before, twelve of twelve, and the seed `created 0`, `joined 1`, `cleared 0`; a spawn on the merge's code afterwards wrote `None`, `False` and `None` and changed no look. So BFD5 holds, though the tag's diff names `world/maps/`, which the runbook's *A grid map* reads as a tag that changes a map; Alpha Runbook §7 says so (*The fragment library on a running database*). *Rejected:* deploying tonight — no line a player reads, and the rehearsal's tag and night moved. (c) **One docs commit,** in the order Lessons, Design, System Map, Testing Reference, BACKLOG, roadmap, Runbook, HANDOFF, README, this document. *Rejected:* several commits, with registers pointing at each other's Revs between them. **Found while trying (b):** the probe's first read of the old tag looked before its own seed and the merge's after it, so three of twelve looks differed by the seed's join and nodes; read again after the seed, twelve of twelve were alike (lesson 828). **The documents:** Biome Fragments Design Rev 3 (OQ-BF7 answered; BF6's indoor rule built otherwise; what was built beside BF6), Lessons Rev 43 (816–828 from §10's candidates and BF-T8's own; 266, 791 and 500 recurred), the System Map Rev 22 (the two modules and the hook; *The fragment library* seam row; `tools/check_seams.py` and `node tools/check_mermaid.mjs` on the merge's tree), Testing Reference Rev 43 (§40), BACKLOG Rev 183 (*Biome fragment library* DONE; *Light & darkness*, *⛔ Regional weather* and *⚠️ Room echoes cannot start* read, none taken; *`@roomstate` cannot pin the state the clock gives* added), the Alpha Runbook Rev 31, roadmap Rev 124, HANDOFF Rev 49 and README Rev 189. `docs/board.md` is Adam's and is not touched.

---

## 10. Carried to the close, and to the large surfaces

**Open questions** are in `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` §4. OQ-BF1 is answered there at Rev 2 (§4 above). OQ-BF7 is BF-T7's. OQ-BF8 and OQ-BF5 stay open, with their triggers.

**Lesson candidates,** written into the register at BF-T8 as lessons 816–828, with 2, 4 and BF-T8's skipped mutants recurring 266, 791 and 500 (Lessons Rev 43) (5 at BF-T1; 6 and 7 at BF-T2; 8 at BF-T3; 9 and 10 at BF-T4; 11 at BF-T5; 12 at BF-T6; 13 and 14 at BF-T7):
1. A default may have two writers: the project's hook wrote one default description and the contrib's parent prototype wrote another over it, and only the trial found the second (§4).
2. A test that reads a list which is empty today passes and tests nothing; give it a made-up row that it must fail on (BFD9).
3. Where a thing will be seen is read before it is promised: the library was to be seen on `alpha_north`, whose rooms' own words stand in the base's place (BFD6).
4. A save file is read line by line before it is called a source for a field (below).
5. A module of data that ships empty is mutated by writing into it, not by taking from it: BFM1 as §6 first wrote it took a line from a key that did not exist yet, so the mutant writes a key that is whole but for one mistake (BF-T1, Rev 2).
6. Lines chosen apart from each other are read in pairs, not in products: five variants to a layer make 900,375 texts of `forest`, but a clash is between two lines, and the 3,300 pairs that can stand in one text were read by a script for a shared word and then by hand for meaning (BF-T2, Appendix B).
7. How many variants a layer needs is weighed by what repeats on a walk: the season, the time and the weather are the same in every room a player walks through, so a state line repeats as often as its variants are few, and the recommendation of four base variants and two a state had it the wrong way round (BF-T2).
8. A key is chosen by the differences that must not count as much as by those that must: JSON keeps `("a|b", "c")` from `("a", "b|c")` but also `1` from `"1"`, and a coordinate read from its tag as a string would have moved a room; the length before each part keeps the first apart and lets the second be one (BF-T3, Appendix C).
9. A cap is tried on the texts it will meet, not only on those it was made for: BF-T4's handoff weighed the cap in thought on `forest`'s base of one sentence and put it as biting only on own words of two sentences or more, as an edge; every hand-built room on a map today has three, so the order the lines give way in after the season became a choice of its own (BF-T4, Appendix D).
10. A test module's names are one namespace: a constant appended for new classes can take an older class's name and fail its tests, as BF-T4's `FOUR` did BF-T3's (BF-T4).
11. A test that reads a prototype after the contrib has flattened it reads the parent's values too: `tests/test_grid_map.py` held that every room states a `desc` by reading the flattened prototype, where `xyz_room` had given *An empty room.* to any room that states none, so the check could not fail; a rule about what a map states reads the map's own prototype (BF-T5).
12. A rule drawn from one branch of a chain is tried on every branch before it is put: BF-T6's STOPP 0 was first drafted with the base laid after a room's own season text but not after its own state text, and the mirror of `get_stateful_desc` was first written without the states it reads when no seasons are defined; trying each rung in the sandbox found the first before the STOPP, and a test of the second branch found the other while building (BF-T6).
13. A command that toggles by asking whether a state is there asks what the game says is there, not what was stored: `@roomstate` asks `room_states`, which the project fills with the clock's season, time and weather, so pinning the season it is pins nothing and says it cleared it (BF-T7, tried in the sandbox).
14. A rule written layer by layer is read in the game whole: BF-T4 took the time and the weather away indoors, and only the reading found that the fact and the season speak of the outdoors too (BF-T7).

**Carried to the large surfaces' decomposition,** which follows in a chat of its own:
- **The `.map` does not hold the packed cells' points.** Read from `world/atlas/knagoz.map` on 2026-12-18, each of its 57 lines counted but the SVG's, the lines numbered from 0: the grid's 9,975 points are there (line 6, with five lines of 9,975 values), the packed cells have fifteen lines of 8,082 single values (biome among them, line 16), and no line holds a pair for each of the 8,082. How the generator makes the packed points again at a load was **not read**. So the frozen extraction (Atlas QP2) is made from the Full export, which is Adam's to hand over, or by `tools/atlas_probe.py --write-extraction` on his machine (Atlas QQ6's Rev 7 note).
- The handoff's other questions, not taken here: what the generator reads and how it is run; the rasterisation, the world frame's origin and what stops a step at an open cell's edge (Atlas QP22); `coast` and `river` for a room (BF9, OQ-BF2); the edge node's class and tests; `tests/test_grid_map.py`'s ceiling as a count (XG5); the first cell and Atlas QP24; resources in a generated cell (BF11); the deploy and the time a spawn of about 576 rooms takes, not measured.
- **For the generator:** it states `"desc": ""` for a room with no words of its own (BFD3), and it adds `atlas_cell` and `height` to `ROOM_OWN_DATA` (BFD5).

---

## Appendix A — The trial of a spawned room's description (Rev 1)

Run on 2026-12-18 in Claude's sandbox, so that the table in §4 can be had again (lesson 812). In a clone of `main` at `e87fd0a` with `pip install evennia==6.1.0 scipy==1.17.0`, the two files below were saved under `tests/`, run with `evennia test --settings settings.py tests.test_trial_desc`, and removed. Neither is in the repository.

`tests/trial_desc_map.py`:

```python
"""OQ-BF1 trial map (not committed): five rooms, five ways of stating desc."""
ZCOORD = "trial_desc"
MAP = "\n + 0 1 2 3 4\n\n 0 #-#-#-#-#\n\n + 0 1 2 3 4\n"

PROTOTYPES = {
    ("*", "*"): {"prototype_parent": "xyz_room", "key": "Wildcard, no desc"},
    (1, 0): {"prototype_parent": "xyz_room", "key": "desc empty string", "desc": ""},
    (2, 0): {"prototype_parent": "xyz_room", "key": "desc None attr",
             "attrs": [("desc", None, None, "")]},
    (3, 0): {"prototype_parent": "xyz_room", "key": "desc text", "desc": "Oaks."},
    (4, 0): {"prototype_parent": "xyz_room", "key": "biome only",
             "attrs": [("biome", "forest", None, "")]},
}
XYMAP_DATA = {"zcoord": ZCOORD, "map": MAP, "prototypes": PROTOTYPES}
```

`tests/test_trial_desc.py`:

```python
import tempfile
from unittest import mock

from evennia.contrib.grid.xyzgrid import xymap
from evennia.contrib.grid.xyzgrid.xyzgrid import XYZGrid, get_xyzgrid
from evennia.prototypes import spawner
from evennia.utils.test_resources import EvenniaTest

from tests import trial_desc_map as M
from typeclasses import rooms
from typeclasses.gridrooms import GridRoom


def launcher():
    for grid in XYZGrid.objects.all():
        grid.ndb.grid = None
        grid.ndb.loaded = False
    return get_xyzgrid()


class T(EvenniaTest):
    def setUp(self):
        super().setUp()
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        patcher = mock.patch.object(xymap, "_CACHE_DIR", cache.name)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        for grid in XYZGrid.objects.all():
            grid.delete()
        super().tearDown()

    def show(self, label):
        print("\n==", label)
        for x in range(5):
            r = GridRoom.objects.get_xyz(xyz=(x, 0, M.ZCOORD))
            print(f"  ({x},0) {r.key!r:24} has_desc={r.attributes.has('desc')!s:5} "
                  f"db.desc={r.db.desc!r:28} shown={r.get_display_desc(self.char1)!r}")

    def test_trial(self):
        order = []
        orig = rooms.Room.at_object_creation

        def spy(room):
            order.append(("at_object_creation:before", room.attributes.get("desc")))
            orig(room)
            order.append(("at_object_creation:after", room.attributes.get("desc")))

        real = spawner.batch_update_objects_with_prototype

        def spy2(prototype, *a, **k):
            objs = k.get("objects") or []
            if objs and isinstance(objs[0], GridRoom) and len(order) < 12:
                order.append(("batch_update:before", objs[0].key, objs[0].attributes.get("desc")))
            return real(prototype, *a, **k)

        with mock.patch.object(rooms.Room, "at_object_creation", spy), \
             mock.patch.object(spawner, "batch_update_objects_with_prototype", spy2):
            g = launcher()
            g.add_maps(*g.maps_from_module("tests.trial_desc_map"))
            g.reload()
            launcher().spawn()
        print("\norder (first rooms):")
        for o in order[:9]:
            print("  ", o)
        self.show("after first spawn")
        launcher().spawn()
        self.show("after second spawn, unchanged")
        r = GridRoom.objects.get_xyz(xyz=(0, 0, M.ZCOORD))
        r.attributes.remove("desc")
        launcher().spawn()
        self.show("wildcard room's desc removed by hand, then a third spawn")
```

Its output, trimmed to the first room's order and the first spawn (the other rooms' order read the same, and the second and third spawn printed the same five lines):

```
order (first rooms):
   ('at_object_creation:before', None)
   ('at_object_creation:after', 'You see nothing special.')
   ('batch_update:before', 'Wildcard, no desc', 'You see nothing special.')

== after first spawn
  (0,0) 'Wildcard, no desc'      has_desc=True  db.desc='An empty room.'             shown='An empty room.'
  (1,0) 'desc empty string'      has_desc=True  db.desc=''                           shown=''
  (2,0) 'desc None attr'         has_desc=True  db.desc=None                         shown=''
  (3,0) 'desc text'              has_desc=True  db.desc='Oaks.'                      shown='Oaks.'
  (4,0) 'biome only'             has_desc=True  db.desc='An empty room.'             shown='An empty room.'
```

---

## Appendix B — The pair reading of `forest`'s words (Rev 3)

Run at BF-T2's STOPP 0 in the sandbox, on `world/room_fragments.py` with the drafts written in, as `python3 -I clash.py <clone>`. Every pair of lines that can stand in one composed text is read once: the base with each fact, season, time and weather line; a fact with each season, time and weather line; a season with each time line and with the weather its season allows (`world.weather.SEASON_ALLOWED_WEATHER`, so rain never meets winter nor snow spring or summer); a time line with each weather line. A pair is a clash when the two lines share a content word, crudely stemmed. The stop list gained *their*, *they* and *them* after the first run, as below. **The figures:** 3,300 pairs; on the first draft of 95 lines, 75 clashes; after three rounds of rewording, 0. Then the lines were read by hand for meaning, which the script cannot see, and six were reworded — a rustle that carries far beside fog that dulls every noise, still winter air beside snow driven sideways, leaves rattling in the wind in the fog, a quiet midday beside hard rain, a swollen river in summer, and a night line about the viewer's way ahead — after which the script found one clash more (`make`), reworded, and 0. A first draft of 40 lines (four base variants and two a state) had been read the same way by an earlier script that composed every text, 22,176 of them; that script is not in git.

```python
"""Every pair of forest's lines that can stand in one composed text; flag shared content words.
Pairs, not products: a clash is between two lines, so every pair that can meet is read once."""
import re, sys, itertools
sys.path.insert(0, sys.argv[1])
from world.room_fragments import FRAGMENTS
from world.weather import SEASON_ALLOWED_WEATHER
F = FRAGMENTS["forest"]
STOP = set("""a an the and of in on to it its is as at by from under over with every one ones for are be
up off out into through there here somewhere among between has have that what each all but nothing
something more than only still now any their they them""".split())
def stem(w):
    for suf in ("ing", "ies", "ed", "es", "ly", "s", "y"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w
def words(t):
    return {stem(w) for w in re.findall(r"[a-z']+", t.lower().replace("'s", "")) if w not in STOP and len(w) > 2}
def lines(layer, state=None):
    v = F[layer] if layer == "base" else F[layer][state]
    return [(f"{layer}.{state}" if state else layer, t) for t in v]
groups = [lines("base")]
pairs = set()
B = lines("base")
facts = [lines("facts", f) for f in F["facts"]]
seasons = {s: lines("season", s) for s in F["season"]}
times = [lines("time", t) for t in F["time"]]
weathers = {w: lines("weather", w) for w in F["weather"]}
def meet(a, b):
    for x in a:
        for y in b:
            pairs.add((x, y))
for f in facts: meet(B, f)
for s in seasons.values(): meet(B, s)
for t in times: meet(B, t)
for w in weathers.values(): meet(B, w)
for f in facts:
    for s in seasons.values(): meet(f, s)
    for t in times: meet(f, t)
    for w in weathers.values(): meet(f, w)
for s, allowed in SEASON_ALLOWED_WEATHER.items():
    for t in times: meet(seasons[s], t)
    for w in allowed:
        if w != "clear": meet(seasons[s], weathers[w])
for t in times:
    for w in weathers.values(): meet(t, w)
hits = []
for (la, a), (lb, b) in sorted(pairs):
    common = words(a) & words(b)
    if common:
        hits.append((sorted(common), la, a, lb, b))
print("pairs that can meet:", len(pairs), " clashes:", len(hits))
for c, la, a, lb, b in hits:
    print(c, f"\n   {la}: {a}\n   {lb}: {b}")
```

---

## Appendix C — The key trial (Rev 4)

Run at BF-T3's STOPP 0 in the sandbox, before the key was put to Adam (lessons 812, 814), as `python3 -I key_trial.py <clone>/world/room_fragments.py`, on `feature/biome-fragments` at `0a05acc`; nothing of the game is imported. Its `variant_for` is the trial's, written before the module; the module's own, built after it, gives the same 122 rooms on the same rooms and variants (`TestAddingAVariant`). **The figures.** Section 1 asks of four pairs of keys whether they give the same bytes: `("a|b", "c")` against `("a", "b|c")`; `base` with the state `None` against `""`; a dbref alone against an empty map name and the dbref; and `(1, 0, "x")` against `("1", "0", "x")`. The length prefix keeps the first and the third apart and gives the second and the fourth one key, which is what (c) asks; `|` gives the first one key as well. Sections 2–4: the design note's Appendix A rooms and variants, with each way of building the key and each digest size; `forest`'s five base variants and a made-up sixth; two layers given one state and one set. Section 6 is a time and varies by run: 52 µs at STOPP 0, 53 µs on the run below. Section 7 was the same with `PYTHONHASHSEED` unset, 1 and 99.

```python
"""BF-T3 STOPP 0: how the score's key is built, tried before it is proposed.

Nothing here imports the game. Run: python3 -I key_trial.py <path to world/room_fragments.py>
"""
import collections
import hashlib
import importlib.util
import json
import sys
import timeit

spec = importlib.util.spec_from_file_location("room_fragments", sys.argv[1])
rf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rf)
FOREST = rf.FRAGMENTS["forest"]


# --- three ways to turn the key's parts into bytes -------------------------
def by_bar(parts):  # Appendix A's way
    return "|".join("" if p is None else str(p) for p in parts).encode()


def by_json(parts):
    return json.dumps(list(parts), ensure_ascii=False, separators=(",", ":")).encode()


def by_length(parts):  # each part as <length>:<utf-8 bytes>
    out = b""
    for p in parts:
        b = ("" if p is None else str(p)).encode("utf-8")
        out += b"%d:" % len(b) + b
    return out


def variant_for(place, layer, state, variants, encode=by_length, size=8):
    if not variants:
        return None
    head = (*place, layer, state)
    return max(variants, key=lambda v: hashlib.blake2b(encode((*head, v)), digest_size=size).digest())


# 1. Collisions: two different keys that give the same bytes
pairs = [
    (("a|b", "c"), ("a", "b|c")),
    ((("alpha_north", 1, 0), "base", None), (("alpha_north", 1, 0), "base", "")),
    ((("#12",), "base", None), (("", "#12"), "base", None)),
    (((1, 0, "x"), "time", "dawn"), (("1", "0", "x"), "time", "dawn")),
]
print("1. collisions (same bytes for different parts?)")
for name, enc in (("bar", by_bar), ("json", by_json), ("length", by_length)):
    hits = []
    for a, b in pairs:
        pa = (*a[0], *a[1:]) if isinstance(a[0], tuple) else a
        pb = (*b[0], *b[1:]) if isinstance(b[0], tuple) else b
        hits.append(enc(pa) == enc(pb))
    print(f"   {name:6} {hits}")

# 2. Appendix A's property on 576 rooms, with the proposed key
ROOMS = [(x, y, "cell_a") for x in range(24) for y in range(24)]
FOUR = [f"Variant text number {i}, with oaks." for i in range(4)]
FIVE = FOUR + ["A newly written variant under the beeches."]
print("2. 576 rooms, four variants then a fifth (moved / to the new one / spread over four)")
for name, enc in (("bar", by_bar), ("json", by_json), ("length", by_length)):
    for size in (8, 16, 64):
        if name != "length" and size != 8:
            continue
        f = lambda r, vs: variant_for(r, "base", None, vs, enc, size)
        moved = sum(f(r, FOUR) != f(r, FIVE) for r in ROOMS)
        new = sum(f(r, FIVE) == FIVE[-1] for r in ROOMS)
        spread = sorted(collections.Counter(f(r, FOUR) for r in ROOMS).values())
        print(f"   {name:6} size {size:2}: moved {moved}, to new {new}, spread {spread}")

# 3. forest's real base, and a sixth variant
base = FOREST["base"]
six = base + ("A made-up sixth variant under the alders.",)
f = lambda r, vs: variant_for(r, "base", None, vs)
moved = sum(f(r, base) != f(r, six) for r in ROOMS)
new = sum(f(r, six) == six[-1] for r in ROOMS)
spread = sorted(collections.Counter(f(r, base) for r in ROOMS).values())
print(f"3. forest base: spread over five {spread}; a sixth: moved {moved}, to new {new}")

# 4. Two layers with the same state and the same variants: how often the same pick
same = sum(variant_for(r, "season", "x", FIVE) == variant_for(r, "weather", "x", FIVE) for r in ROOMS)
print(f"4. two layers, same state and variants: same pick in {same} of 576 (a fair share is ~115)")

# 5. A room with no map, by dbref; and the grid room beside it
print("5. picks:", variant_for(("#123",), "base", None, base)[:40], "|",
      variant_for((1, 0, "alpha_north"), "base", None, base)[:40])

# 6. A look: five layers, five variants each
t = timeit.timeit(lambda: [variant_for((3, 4, "cell_a"), l, s, base) for l, s in
                           (("base", None), ("facts", "coast"), ("season", "winter"),
                            ("time", "dawn"), ("weather", "raining"))], number=2000) / 2000
print(f"6. five layers of five variants: {t * 1e6:.0f} µs a look")

# 7. Picks written out, for the stability check across processes
print("7.", [variant_for((x, y, "alpha_north"), "time", "dawn", FOREST["time"]["dawn"])[:12]
             for x, y in ((0, 0), (1, 0), (2, 3))])
```

Its output:

```
1. collisions (same bytes for different parts?)
   bar    [True, True, False, True]
   json   [False, False, False, False]
   length [False, True, False, True]
2. 576 rooms, four variants then a fifth (moved / to the new one / spread over four)
   bar    size  8: moved 111, to new 111, spread [128, 138, 153, 157]
   json   size  8: moved 117, to new 117, spread [139, 140, 144, 153]
   length size  8: moved 122, to new 122, spread [137, 137, 145, 157]
   length size 16: moved 109, to new 109, spread [130, 135, 153, 158]
   length size 64: moved 114, to new 114, spread [138, 143, 144, 151]
3. forest base: spread over five [114, 114, 115, 116, 117]; a sixth: moved 98, to new 98
4. two layers, same state and variants: same pick in 107 of 576 (a fair share is ~115)
5. picks: Holly crowds between the ash trunks, sti | Ivy wraps the ash trunks in hairy cables
6. five layers of five variants: 53 µs a look
7. ['A wood pigeo', 'The dark thi', 'A robin sing']
```

---

## Appendix D — The composition trial (Rev 5)

Run at BF-T4's STOPP 0 in the sandbox, before the choices were put to Adam (lesson 812), as `python3 -I trial.py <clone>`, on `feature/biome-fragments` at `caf294d`, with the draft of the function beside it as `draft.py`; it imports `variant_for`, `forest`'s words, `RIVER_GRADES` and `WEATHER_STATES`, and nothing that needs the database. The draft is the trial's, written before the function. The module's own, built after it, gave the same lines as the draft in each of 774,144 cases, compared once after the commit: 36 rooms on `forest`'s words, every fact, season, time and weather, indoors and out, own words of none, one, two, three, four and six sentences, and an own season of one sentence or none. It differs in that it holds a blank own text as none, which the comparison did not try. **The figures.** Section 1: over every fact, season, time, weather and indoors, on forty rooms, a generated room — no own words, a base of one sentence — lays at most five lines. Section 2 counts the `desc` texts in `world/maps/alpha_north.py`: thirteen, the wildcard's one sentence and twelve rooms' three each; `recount.py`, run while the module's docstring was checked against the source (lesson 5), counts `desc_winter` apart, and its twelve rooms have three too, the wildcard's none. Section 3 is the count on the Tone Guide's examples and on two made-up texts: *Rain falls... the oaks drip.* counts two, one more than a reader would. Section 4 is what the cap keeps with a river, summer, dusk and rain, as own words grow from one sentence to five. Section 5: a coast and a brook lay the brook's line. Section 6: no words, and words with every layer empty, give no lines and do not raise. Section 7 is a text joined with one space, with no own words and with `alpha_north`'s second `desc`, cut at 60 characters in the print. Both runs gave the same output at the STOPP and again at `caf294d` for this appendix.

`draft.py`:

```python
"""Draft of BF-T4's function, for the STOPP 0 trial. Not the repo's code."""
import re
import sys

sys.path.insert(0, sys.argv[1])
from world.room_layers import variant_for  # noqa: E402

MAX_SENTENCES = 5
GIVE_WAY = ("season", "facts", "time", "weather")
_END = re.compile(r"[.!?]+(?=\s|$)")


def sentences(text):
    return len(_END.findall((text or "").strip()))


def lines_for(place, words, *, coast, river, season, time, weather,
              indoors, own_words="", own_season=""):
    if not words:
        return ()
    laid = {}
    if not own_words:
        laid["base"] = variant_for(place, "base", None, words.get("base"))
    fact = river or ("coast" if coast else None)
    if fact:
        laid["facts"] = variant_for(place, "facts", fact, words["facts"].get(fact))
    if not own_season and season:
        laid["season"] = variant_for(place, "season", season, words["season"].get(season))
    if not indoors:
        if time:
            laid["time"] = variant_for(place, "time", time, words["time"].get(time))
        if weather and weather != "clear":
            laid["weather"] = variant_for(place, "weather", weather, words["weather"].get(weather))
    laid = {k: v for k, v in laid.items() if v}
    room = sentences(own_season or own_words)
    for layer in GIVE_WAY:
        if room + len(laid) <= MAX_SENTENCES:
            break
        laid.pop(layer, None)
    return tuple(laid[k] for k in ("base", "facts", "season", "time", "weather") if k in laid)
```

`trial.py`:

```python
"""BF-T4 STOPP 0 trial: lengths over forest's states, the sentence count on
real own words, and what the cap keeps. Run: python3 -I trial.py <clone>"""
import ast
import itertools
import sys

sys.path.insert(0, sys.argv[1])
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from draft import lines_for, sentences  # noqa: E402
from world.room_fragments import FRAGMENTS, RIVER_GRADES  # noqa: E402
from world.weather import WEATHER_STATES  # noqa: E402

W = FRAGMENTS["forest"]
SEASONS = tuple(W["season"])
TIMES = tuple(W["time"])
ROOMS = [(x, y, "cell_a") for x in range(24) for y in range(24)]

# 1. A generated room (empty desc): the longest text over every state and fact.
longest = 0
for coast, river, s, t, w, ind in itertools.product(
        (False, True), (None,) + RIVER_GRADES, SEASONS, TIMES, WEATHER_STATES, (False, True)):
    for r in ROOMS[:40]:
        n = len(lines_for(r, W, coast=coast, river=river, season=s, time=t,
                          weather=w, indoors=ind))
        longest = max(longest, n)
print("1. generated room, most lines:", longest)

# 2. The sentence count on alpha_north's own words (desc and desc_winter).
src = open(sys.argv[1] + "/world/maps/alpha_north.py").read()
texts = []
for node in ast.walk(ast.parse(src)):
    if isinstance(node, ast.Dict):
        for k, v in zip(node.keys, node.values):
            if isinstance(k, ast.Constant) and k.value in ("desc", "desc_winter"):
                try:
                    texts.append((k.value, ast.literal_eval(v)))
                except ValueError:
                    pass
by_hand = {}
for kind, text in texts:
    by_hand.setdefault(sentences(text), []).append(kind)
print("2. alpha_north own texts by sentence count:",
      {n: len(v) for n, v in sorted(by_hand.items())}, "of", len(texts))
print("   shortest:", min(texts, key=lambda kt: len(kt[1]))[1][:80])

# 3. Tone Guide examples, counted as the cap would count them.
tone = [
    "Wind pushes snow through the gaps in the shutters. The hearth holds only grey ash and the smell of old smoke. Frost has crept along the inside of the door.",
    "Steam rises from a row of drying boots by the fire. Someone laughs, low, over a dice game.",
    "The pines stand too close together. Something has stripped the bark from one trunk, high up.",
    "Rain falls... the oaks drip.",
    "Is it raining? No!",
]
print("3. tone examples:", [sentences(t) for t in tone])

# 4. What the cap keeps: own words of 1..5 sentences, river, summer, dusk, raining.
one = "Oaks stand here."
for n in range(1, 6):
    own = " ".join([one] * n)
    got = lines_for(ROOMS[0], W, coast=True, river="stream", season="summer",
                    time="dusk", weather="raining", indoors=False, own_words=own)
    kept = [k for k, layer in (("fact", "facts"), ("season", "season"), ("time", "time"), ("weather", "weather"))
            if any(v in got for v in (W[layer].get({"facts": "stream", "season": "summer", "time": "dusk", "weather": "raining"}[layer]) or ()))]
    print(f"4. own words {n}: {n + len(got)} sentences, kept {kept}")

# 5. The fact kept with both a coast and a river: the river's line, never the coast's.
both = lines_for(ROOMS[0], W, coast=True, river="brook", season=None, time=None,
                 weather=None, indoors=False)
print("5. coast and brook:", both[1] in W["facts"]["brook"], both[1] in W["facts"]["coast"])

# 6. No words, a state with no line: no raise.
print("6.", lines_for(ROOMS[0], None, coast=False, river=None, season="winter", time="dusk",
                      weather="raining", indoors=False),
      lines_for(ROOMS[0], {"base": (), "facts": {}, "season": {}, "time": {}, "weather": {}},
                coast=True, river="river", season="winter", time="dusk", weather="raining",
                indoors=False))

# 7. Joined to a generated room's empty text and to own words.
g = lines_for(ROOMS[5], W, coast=False, river=None, season="winter", time="night",
              weather="foggy", indoors=False)
print("7a. space:", " ".join(g))
print("7b. own words + space:", texts[1][1][:60] + "... " + " ".join(
    lines_for(ROOMS[5], W, coast=False, river=None, season="winter", time="night",
              weather="foggy", indoors=False, own_words=texts[1][1])))
```

Its output:

```
1. generated room, most lines: 5
2. alpha_north own texts by sentence count: {1: 1, 3: 12} of 13
   shortest: Open upland climbs under the wind.
3. tone examples: [3, 2, 2, 2, 2]
4. own words 1: 5 sentences, kept ['fact', 'season', 'time', 'weather']
4. own words 2: 5 sentences, kept ['fact', 'time', 'weather']
4. own words 3: 5 sentences, kept ['time', 'weather']
4. own words 4: 5 sentences, kept ['weather']
4. own words 5: 5 sentences, kept []
5. coast and brook: True False
6. () ()
7a. space: A toppled trunk sprawls sunk in moss, its heart rotted to red powder. The air is bitter, and every breath smokes in it. A fox barks once, somewhere off in the dark. Fog drips from the branches and dulls each noise to a murmur.
7b. own words + space: A dry-stone wall runs across the slope, its top stones furre... A fox barks once, somewhere off in the dark. Fog drips from the branches and dulls each noise to a murmur.
```

`recount.py`:

```python
"""BF-T4, lesson 5's check of the module's docstring: sentences in alpha_north's
own words, `desc` and `desc_winter` apart. Run: python3 -I recount.py <clone>"""
import ast
import collections
import re
import sys

src = open(sys.argv[1] + "/world/maps/alpha_north.py").read()
end = re.compile(r"[.!?]+(?=\s|$)")
c = collections.defaultdict(collections.Counter)
for n in ast.walk(ast.parse(src)):
    if isinstance(n, ast.Dict):
        for k, v in zip(n.keys, n.values):
            if isinstance(k, ast.Constant) and k.value == "desc":
                c["desc"][len(end.findall(ast.literal_eval(v)))] += 1
    if (isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant)
            and n.args[0].value == "desc_winter"):
        c["desc_winter"][len(end.findall(ast.literal_eval(n.args[1])))] += 1
print(dict(c))
```

Its output:

```
{'desc': Counter({3: 12, 1: 1}), 'desc_winter': Counter({3: 12, 0: 1})}
```

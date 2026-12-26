# PolishedWorld — Coast Design Notes (the shore as rooms of its own: an eleventh biome key, `shore`, on the 152 rooms with a step into the sea; words of its own in the fragment library; the fishing ground its one row; a sea that still refuses; salt water that says why)

> **Rev 5 · 2026-12-26** — three dated notes, docs only, on `main`, in the commit that closes FI-T18 (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 22), with the Alpha Runbook Rev 43 and README Rev 252: `alpha-20261226` runs on `pw-alpha` since 2026-12-26. No choice changes.
> **Rev 4 · 2026-12-26** — dated notes, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): **the note is built whole.** SH1, SH3, SH4, SH6, §5 and §6 say how, and what the build added to them: a source and a carried thing go before the sea (SH6), and a player reads the ground as *feeding ground* (SH4). OQ-SH1 and OQ-SH3 to OQ-SH5 stay open, and OQ-SH2 waits for the first players. No choice changes.
> **Rev 3 · 2026-12-25** — a dated note, docs only, on `main`, with `docs/PolishedWorld_Fishing_Decomposition.md` Rev 6 and README Rev 236. **The shore is built** (FI-T1–FI-T5, merged as `e21a7ae`, PR #56, without a tag) and read in the game at home; the box waits for FI-T18. **OQ-SH2** has its measure, and waits for the first players. No choice changes.
> **Rev 2 · 2026-12-25** — dated notes, docs only, with `docs/PolishedWorld_Fishing_Decomposition.md` Rev 1 (new), Fishing Design Rev 11, BACKLOG Rev 207, roadmap Rev 144, `docs/system_designs/HANDOFF.md` Rev 69 and README Rev 231. **The note is decomposed** as Fishing's first component, FIC1 (FID1–FID5). SH3, SH4, §5 and §6 carry a note: the shore's lines are chosen at FI-T1's STOPP 0, to a brief the decomposition locks (FID4); the generator's own count is 52 grounds; and what the box keeps on the shore when the maps change — 132 nodes and the animals of 19 rooms — is named and removed by a seed pass (FID3). No choice changes.
> **Rev 1 · 2026-12-25** — first version, docs only, on `main`, with Biome Fragments Design Rev 7, Fishing Design Rev 10, the Atlas note Rev 10, Water Design Rev 8, Forest Species Design Rev 4, Large Surfaces Decomposition Rev 15, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230. The sixth step of Adam's order of 2026-12-20, a note of the one-system series and not a decomposition, the twenty-sixth: Adam wants the coast as rooms of its own with texts of its own (roadmap Rev 136). Written from one session in Claude Code, one STOPP per reply, each choice taken by Adam as recommended (2026-12-25). Seven decisions, SH1–SH7, and five open questions, OQ-SH1–OQ-SH5. Source read at `main` `652ed25`. One thing said at the session's first STOPP was wrong and is not carried here: `forest`'s base has no line written twice — two excerpts read for it overlapped.
> **Canonical:** `docs/system_designs/PolishedWorld_Coast_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one feature, before its decomposition).
**Home:** `docs/roadmap.md` *Next*, step (6) of Adam's order of 2026-12-20; the queue's *shore, strand & beachcombing\** in `docs/system_designs/HANDOFF.md`, of which this note takes the shore as rooms and words and leaves the strand's finds (SH4).
**When to read:** when Fishing's decomposition is written — the shore is its first component (SH7); before any words are written for `shore` (SH3; Biome Fragments BF8; `docs/PolishedWorld_Tone_Guide.md` §5); when the queue's *shore, strand & beachcombing\** is designed (SH4, OQ-SH3); when the sea becomes rooms, or swimming is designed (SH5); when Water's slice 3 is taken up (SH6); when a coast cell of another climate is to be opened (OQ-SH1).
**Labels:** decisions are SH1–SH7, open questions OQ-SH1–OQ-SH5. `SH` followed by a digit or a hyphen had no hit in `docs/`, `AGENTS.md`, `CLAUDE.md`, `world/`, `commands/`, `typeclasses/`, `server/`, `tools/` or `tests/` on 2026-12-25.

---

## 1. The idea in one paragraph

Where the peninsula meets the sea there is a band of rooms one deep that a player can walk the whole way round. Today they are forest rooms that know the sea is near: each is named *Shore*, reads a line about old oaks, and then one line about salt. This note makes them a place of their own. A room with a step into the sea states the biome `shore`, reads words written for a strand — shingle, sand, wrack and the water itself — in every season, time and weather, and holds what a shore holds: in time a fishing ground, and nothing of the forest's. The sea beyond still refuses a step, and its water says, when someone tries to drink it, that it is salt.

---

## 2. Source reading

The project at `main` `652ed25`.

### 2.1 The coast today

- **152 rooms state `coast`**, all `Shore`, in one unbroken band: 25 in `knagoz_4114`, 25 in `knagoz_4115`, 23 in `knagoz_4116`, 42 in `knagoz_4117` and 37 in `knagoz_4257` (`world/maps/knagoz_*.py`). Every one states `("coast", True)` beside the map's wildcard, which gives every room of the map `("biome", "forest")`.
- **The rule is the generator's** (`tools/atlas_maps.py` `plan`): a room is coast when a step in one of the four directions lies in a water cell that is neither land nor a lake; the same step is refused with the kind `sea` (`:448–449`; Large Surfaces LSD5, LSD7). A coast room's name is `COAST_NAMES` by the cell's biome (`:192`, `{"forest": "Shore"}`; Adam, LS-T4's STOPP 0).
- **A coast room reads `forest`'s words.** `lines_for` (`world/room_layers.py:149`) lays the base, at most one fact line — a river's when the room has one, else the coast's — then season, time and weather, at most five sentences (`:95`). Adam read Shore (11, 20) of `knagoz_4115` at night on 2026-12-20: *An old blaze notched into one trunk…*, a coast line, a summer line, a night line and a fog line (Biome Fragments OQ-BF8). The coast's twenty lines are `FRAGMENTS["forest"]["facts"]["coast"]` (`world/room_fragments.py:123`).
- **A step into the sea** reads one of three lines (`world/room_refusals.py:64`), e.g. *The shore ends in cold, heaving water too deep to wade.*

### 2.2 What reads `coast`

One place in the code: `Room.fragment_lines` (`typeclasses/rooms.py:342`). The resource and creature rows (`world/room_resources.py:42`, `:87`) are keyed by a biome alone, and the generator picks a block's room among the rooms whose **cell's** biome is the row's key (`tools/atlas_maps.py:382`, `:454`). So no row can ask for a coast: Fishing FD2 said its ground needs that widening, and Forest Species FAQ16 asks the same for animals.

### 2.3 The water at the shore

`drink` and `refill` both ask `world/water.py` `source_in` (`:90`), which finds a `ResourceNode` with `is_water_source` in the room — today the spring alone. A shore room has none, so a player standing at the sea is told `Drink from what?` (`commands/consumption_commands.py:188`) or `There is no water source here to refill from.` (`commands/foraging_commands.py:204`). The module's docstring names `source_in` as the one function that learns of terrain's water (Water VP8). Water VP3 has the kind `brine`, VP1 has a brine source refuse `drink`, and slice 3 (VP5) makes salt from a brine spring.

### 2.4 Counted

`tools/atlas_maps.plan_map` over the five open maps, and its block rule run again with one change: `forest`'s rows choose among the rooms that are not coast, and a `shore` row among the 152. The *before* column equals what `world/room_resources.py` states, so the rule was run as the generator runs it.

| | Before | With `shore` (SH1, SH4) |
|---|---|---|
| springs (most steps to one) | 51 (10) | 50 (10) |
| trees / deadfall | 173 / 172 | 161 / 162 |
| fibre / berries / gourds | 118 / 116 / 55 | 110 / 111 / 50 |
| stone / flint / clay | 54 / 53 / 37 | 50 / 50 / 36 |
| warrens / roe deer / dens | 82 / 36 / 27 | 79 / 31 / 25 |

Today 132 nodes and 19 creature rooms stand on the 152; with `shore` a block that still holds a forest room picks it, and only a block with none left loses its node. A fishing ground under `shore`, one to a block of 4 × 4, gives **52 grounds**; from a shore room the nearest is a median 1 step and at most 6, walked by the four directions through every room. Rooms beside the sea only diagonally are 59 more (211, as LSD5 counted); rooms one step inland of a shore room are 150. The scripts are not committed.

### 2.5 Prior art

Little that is written about shores in text games: the MUD threads found warn of generic and repeated text over large natural areas, which BF7 and OQ-BF8 already answer. The nearest lineage is Wurm Online, where what a tile holds follows its kind — sand gives sand, and its resource nodes are dune grass and mineral debris, seaweed and flotsam where it lies under water (Wurmpedia, *Sand* and *Resource nodes*). It supports a key whose rows are its own (SH1, SH4). No series' "Achaea lesson" was found for the shore; the slot goes to Wurm's tile-keyed nodes.

---

## 3. Decisions

Each was put to Adam at a STOPP on 2026-12-25 and taken as recommended.

### SH1 — The coast is a key of its own, `shore`; `coast` stays a fact

A room with a step into the sea states `biome: "shore"`. It still states `coast: True`, since Fishing FD1 reads it as fishing water and the refused step agrees with it (LSD5). The key gives the shore all that is keyed by a biome, with no new mechanism:

- words of its own, `FRAGMENTS["shore"]` (SH3);
- rows of its own, `RESOURCES["shore"]` and `CREATURES["shore"]` (SH4) — the widening FD2 and FAQ16 asked for is not needed;
- its name from `NAMES["shore"]`, so `COAST_NAMES` has no further use.

**This reopens Biome Fragments BF4**, which said a forest by the sea is `forest` with a coast line, so that keys folding facts in would not multiply. It does not multiply here: one `shore` serves a shore of every climate, as one `forest` serves two of the generator's biomes (BF2). A shore that must read otherwise from this one is the zone level's (BF10; OQ-SH1). `river` and `height` stay facts beside the key, as BF4 says.

*Rejected:* `forest` kept, and shore words laid in the base's place when `coast` is true — a key in all but name, two mechanisms for one thing, and FD2's widening still needed. *Rejected:* a description of its own on each of the 152 rooms — against BF1, and a mended word would be a spawn. *Rejected:* `forest`'s coast lines rewritten and nothing more — the shore would still read oaks, and would not be rooms of its own.

**Cost, the decomposition's:** the generator states the key by the room and not only by the cell, the five maps are written again, the tests that pin the peninsula's counts (`tests/test_atlas_maps.py`) are given SH4's figures, and the maps are spawned again on the box with the server stopped (Alpha Runbook §7). *(Rev 4, 2026-12-26: built, FI-T1 and FI-T2. `tools.atlas_maps.room_keys` gives a world room its key from the atlas, room by room, and `tools.atlas_import.BIOME_KEYS` has no `shore`: the generator's own twelve biomes give the ten keys they gave before. The home database has the maps; the box has not, FI-T18.)* *(Rev 5, 2026-12-26: the box has them, FI-T18.)*

### SH2 — The shore is the 152 rooms with a step into the sea

LSD5's rule stands: the same room is named *Shore*, reads the shore and refuses the step, and FD1 fishes there. A room behind the shore is not marked.

*Rejected:* the 59 rooms beside the sea only diagonally (211) — shore rooms from which no step leads to the water, where the refusal and the words would disagree; LSD5 weighed and left them. *Rejected:* a sixth fact for the 150 rooms behind the shore, a forest that hears the sea — it would soften the step from strand to oak, but it is a new field in every generated room (BF9) for a transition nobody has asked for.

### SH3 — The shore's words are the fragment library's: an eleventh key, whole

The answer to the roadmap's second question. `shore` joins `BIOME_KEYS` and `FRAGMENTS` in `world/room_fragments.py` with all five layers in BF5's form, chosen by BF7 and written by BF8 and Tone Guide §5:

- **The base is the ground** — shingle, sand, dunes, rocks, the drift line. **`facts.coast` is the sea itself** — surf, tide, the water's colour and sound. Every shore room states `coast`, so each reads one line of each, and five sentences in all with a season, a time and a weather (OQ-BF7).
- **Twenty variants to every state a room reads**, as `forest` has (OQ-BF8): a strand is walked along its length, the measure OQ-BF8 took along rows and columns (OQ-SH2).
- **Five to each river grade.** No shore room states a river until BACKLOG *Rivers and lake shores on a generated map* is built; the form asks for every state (`tests/test_room_fragments.py`), and the river mouth's lines grow to twenty when that entry is.
- **`forest`'s twenty coast lines stay**, read by no room, as its river lines are today; the form stays one rule for every key, and no forest room moves (BF7). Those that suit a strand — the driftwood, the wrack line, the marram, the spar and the stove-in skiff — are material for the shore's base.
- **`shore` is the first key that is not one of the generator's biomes:** the generator gives it from the `coast` fact (a dated note at BF2).
- **The lines are written in the decomposition**, offered at its STOPP 0 and chosen by Adam, as `forest`'s were at BF-T2. 380 lines less 45 unwritten river lines: 335. *(Rev 2, 2026-12-25: chosen by Adam at the task that writes them, FI-T1's STOPP 0, one layer a reply, as BF-T2 did, and not at the decomposition's; the decomposition locks their brief — no tide stated, nothing offered to be taken, salt a smell and a taste (Fishing Decomposition FID4, §3).)* *(Rev 4, 2026-12-26: written, FI-T1: 335 lines, chosen by Adam in five replies. FI-T18 reads them on the box.)* *(Rev 5, 2026-12-26: they are on the box; one shore room was read there, (12, 19) of `knagoz_4115`, in rain at night.)*

*Rejected:* a module of its own for the shore's words — two vocabularies and two places to change, against BF5's one owner. *Rejected:* a base and a sea of its own and `forest`'s season, time and weather borrowed — 280 lines fewer, but `forest`'s weather speaks of branches and its times of the wood's birds, a lie on a strand as `forest`'s words are under a roof (BF-T7). *Rejected:* fewer than twenty — Adam read five as repeating far too often.

### SH4 — The shore holds one row, the fishing ground; no animals; the strand's finds wait

`RESOURCES["shore"]` is `("fishing_ground", 4)`, laid when Fishing builds the prototype; until then the shore holds no node, as a key with no row holds none (`world/room_resources.py`). `CREATURES["shore"]` is empty. Driftwood, kelp, shells and a wreck's salvage are the queue's *shore, strand & beachcombing\**: each is a new item with a source and a sink (`docs/PolishedWorld_SourceSink_Ledger.md`), not invented here (OQ-SH3). *(Rev 4, 2026-12-26: laid, FI-T10 and FI-T13: 52 grounds, as counted, and nothing else on the shore. A player reads one as `feeding ground`, since a search matches the start of any word in a name and `eat fish` would find a *fishing ground* beside a dried fish; the prototype keeps the key `fishing_ground`.)*

**Fishing FD1 and FD2, read again.** FD1 stands as written: the water is read from the room's own `coast`. FD2 stands, lighter: its row is an ordinary row under `shore`, and the generator's own rule gives 52 grounds where FD2's count outside it gave 47 — the nearest a median 1 step away and at most 6, walked, where FD2's 4 was a sum of coordinate differences (§2.4). Forest Species FAQ16 is answered for the coast; a river and a height stay its question.

*(Rev 2, 2026-12-25: the generator's own count, with the key by the room, is 52 grounds — 8, 7, 8, 16 and 13 on the five maps — the nearest a median 1 step away and at most 6, at most 3 along the shore; it equals §2.4's (Fishing Decomposition §3). The forest's rows that stand on the shore on a running database are not taken away by the seed: the decomposition names and removes them, and the animals of the 19 rooms that lose their row, by a pass of the seed's (FID3).)* *Rejected:* stone and flint on the shore too, one to a block of 8 — 28 and 26 more nodes, about 45 % more of each on the peninsula, a balance change nobody asked for, and the prototypes' words speak of soil and a chalky bank. *Rejected:* `forest`'s rows kept on the shore — trees and a charcoal ring on a strand, the lie SH1 takes away. *Rejected:* rabbits in the dunes — true of a shore, but an animal's decision, the queue's *wildlife ranges & seasonal movement\** (OQ-SH4).

### SH5 — The sea still refuses; this is not the note water a character can enter waits for

The answer to the roadmap's third question. The shore is the land's edge, and the step into the sea is refused as LSD7 says, with its three lines. What this note adds is where that water begins: a shore room's refused step is the place an edge node to the sea is laid when the sea is rooms (LSD7), and the key makes the shore's rooms easy to find. BACKLOG *Swimming* still waits for a design note of its own, and *The sea as rooms, with boats* for boats; each gains a dated note.

*Rejected:* shallows a character may wade — a strip at low water needs the tide (the queue's *moon, stars & tides\**) and what cold water does to a body (Temperature Design); without them it is a room where nothing happens. *Rejected:* swimming taken into this note — Legend's Swim skill, fatigue, what is carried and the cold are a system of their own, and there is no water to swim in until the sea or a river is rooms.

### SH6 — Salt water says why; the salt waits for Water's slice 3

In a shore room `drink` and `refill` refuse and say why: the sea is salt, and would only make the thirst worse. The line is `world/water.py`'s, the module that owns where water is, and it reads the room's `coast`. Filling a vessel with brine waits for Water's slice 3 (VP5): brine in a vessel has no reader until there is salt, and a source with no sink breaks the ledger's rule. Water VQ7 and VQ10 gain a dated note each: sea salt has a place now, the 152 shore rooms, to be weighed when the first brine source is placed. Who owns salt stays VQ7's, with roadmap *Food professions*. *(Rev 4, 2026-12-26: built, FI-T3: `salt_line(room)` and `SEA_WORDS` in `world/water.py`, read by `drink` and `refill`. A source in the room goes before the sea, so a spring on the shore is fresh water; and a word for the sea that also finds a thing means the thing, so `drink water` drinks from a carried waterskin at the shore as anywhere. What that costs with a sea bass in the pack is BACKLOG* `drink sea` finds a sea bass in the pack*.)*

*Rejected:* the shore as a source of kind `brine` now, VP8's helper built — Water's slice 3, and nothing to use the brine for. *Rejected:* sea salt in the brine spring's place — VQ7's decision, not this note's. *Rejected:* a pointer and no refusal — a player at the sea is told there is no water here (§2.3).

### SH7 — The shore is the first component of Fishing's decomposition

Adam's order stands: step (7), Fishing's decomposition and then its code, opens with the shore as a component of its own — the key and the generator, the words (chosen at its STOPP 0), the refusal at `drink` and `refill`, and a reading in the game. The shore and the fishing grounds each write the five maps again (`python3 -m tools.atlas_maps --write`), and each would be a spawn on the box with the server stopped; built together they are one. The fishing ground's row stands under `shore` (SH4), so fishing needs the shore first in any case. The component can be read in the game before fishing's own tasks begin.

*Rejected:* a decomposition and code of its own before fishing — an eighth step in Adam's order and two spawns on the box. *Rejected:* the shore after fishing — the ground would first stand under `forest` with the widened row SH4 does without.

---

## 4. Open questions

- **OQ-SH1 — A shore of another climate.** `shore`'s words are written for the peninsula's temperate strand. A cold shore, or a tropical one, that must read otherwise is the zone level's (Biome Fragments BF10, OQ-BF4; BACKLOG *A zone level between a room and its biome*), as a second forest is. *Trigger:* the first coast cell outside the temperate band that is to be opened.
- **OQ-SH2 — How many variants a shore needs.** Twenty to a state, as `forest` (SH3); whether that holds along a band one room deep is for a walk along it, measured as OQ-BF8 measured `forest` (the share of a room's lines that stood in one of the three rooms before it). *Trigger:* the shore component's reading in the game, then the alpha's first players. *(Rev 3, 2026-12-25: read and measured at Fishing Decomposition FI-T5. 11.0% of a shore room's lines had stood in one of the three rooms before it, along the band as along rows and columns, against `forest`'s 13% with the same twenty. Adam walked seven rooms in two states and asked no change. Twenty stand until the first players say otherwise.)*
- **OQ-SH3 — The strand's finds.** What the tide line leaves — driftwood, kelp, shells, now and then something from a wreck — and shellfish at low water, as rows under `shore`, each item with its source and sink. *Trigger:* the queue's *shore, strand & beachcombing\** (with *moon, stars & tides\** for the low water).
- **OQ-SH4 — The shore's animals.** `CREATURES["shore"]` is empty: gulls, seals, crabs and rabbits in the dunes are an animal's decisions, each with a reason to exist in play. *Trigger:* the queue's *wildlife ranges & seasonal movement\**, or the first animal of the shore.
- **OQ-SH5 — A lake's shore.** `shore`'s words speak of the sea, so a lake's shore may not read them (LSD5, LSD8); whether it is a key of its own or a fact beside `forest` is BACKLOG *Rivers and lake shores on a generated map*'s. *Trigger:* that entry's.

---

## 5. What comes next

Fishing's decomposition, step (7) of Adam's order (roadmap *Next*), with the shore as its first component (SH7). Its STOPP 0 reads SH1–SH6 against the source as it then stands, sets the field the generator states the key by, offers the shore's lines (SH3), and counts the grounds with the generator itself (SH4). *(Rev 2, 2026-12-25: written — `docs/PolishedWorld_Fishing_Decomposition.md`, FIC1, FI-T1–FI-T5 on `feature/shore`, merged without a tag and taken to the box with fishing's (FID1). The key is a function of the atlas room by room (FID2); the lines are FI-T1's (FID4).)* *(Rev 4, 2026-12-26: built and merged, the shore as `e21a7ae` and the fish as `d84f6ec`, tagged `alpha-20261226`, not deployed: the box waits for FI-T18.)* *(Rev 5, 2026-12-26: deployed, FI-T18.)*

---

## 6. Not read, not tried

- Nothing was built or tried in the game. The counts (§2.4) are the block rule run outside the generator with one filter changed; the generator's own figures are the decomposition's.
- Legend's core book was not read: no rule of play is decided here. Its Swim skill is *Swimming*'s.
- How an XYZGrid spawn changes a room's `biome` and `key` in place on a database that holds the rooms, and what a player standing on the shore during it sees, was not tried: the decomposition's, with Alpha Runbook §7. *(Rev 2, 2026-12-25: still not tried; it is FI-T5's at home and FI-T18's on the box. What the seed does was read: it never deletes, so the 132 nodes whose rows go would stay (Fishing Decomposition FID3).)* *(Rev 4, 2026-12-26: tried at home at FI-T5, with the server stopped as the runbook has it, so that no player stands anywhere during it: 152 rooms changed name and key in place, and no object was added or lost. The seed's pass then named and removed 132 nodes and 35 creatures.)*

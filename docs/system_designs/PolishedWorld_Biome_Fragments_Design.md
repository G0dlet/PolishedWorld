# PolishedWorld — Biome Fragments Design (the library a room's words come from: ten biome keys, facts in the prototype and words at the look, layers for season, time of day and weather)

> **Rev 8 · 2026-12-26** — dated notes at BF2, BF3 and BF11, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): **the eleventh key, `shore`, is built**, with words of its own, 335 lines, and a row of its own. No lock is changed.
> **Rev 7 · 2026-12-25** — dated notes, docs only, on `main`, with `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 1 (new), Fishing Design Rev 10, the Atlas note Rev 10, Water Design Rev 8, Forest Species Design Rev 4, Large Surfaces Decomposition Rev 15, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230. **BF4 is reopened for the coast** by the Coast note's SH1 (Adam, 2026-12-25): a room with a step into the sea states `biome: "shore"`, an eleventh key, and keeps `coast: True`; `river` and `height` stay facts. Dated notes at BF2, BF4, BF9 and BF11. Nothing is built; no other lock is changed.
> **Rev 6 · 2026-12-20** — dated notes, docs only, on `main`, in the commit that closes the large surfaces (Large Surfaces Decomposition Rev 14, LS-T12), with README Rev 205. The first rooms with a key are the large surfaces' 2,376, all `forest`, on the alpha's box since 2026-12-20 (§5); Adam has read them at night, and his reading at dusk waits (OQ-BF8); the flux figures §6 named are read (OQ-BF2). No lock is changed.
> **Rev 5 · 2026-12-19** — a dated note, docs only, on `main`, with Large Surfaces Decomposition Rev 8, BACKLOG Rev 185 and README Rev 197. **OQ-BF8's count** is twenty variants to a `forest` state for now, after LS-T5's walk (Adam); whether `forest` is one key stays open.
> **Rev 4 · 2026-12-18** — dated notes, docs only, on `main`, with `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 1 (new), World Grid Design Rev 15, the Atlas note Rev 8, Evennia Reference Rev 56, roadmap Rev 125, BACKLOG Rev 184, `docs/system_designs/HANDOFF.md` Rev 50 and README Rev 190. The large surfaces are decomposed. **OQ-BF2 stays open,** with Knagoz's rivers read and a trigger: the first generated cells have no river, and `river` is not built with them. BF9 says who writes each fact, BF11 how the nodes are laid, and OQ-BF8 the count it names. No lock is changed.
> **Rev 3 · 2026-12-18** — dated notes, docs only, on `main`, in the commit that closes the fragment library (Biome Fragments Decomposition BF-T8, Rev 9; merged as `29ca4da`, PR #50, tagged `alpha-20261218`). **The library is built.** **OQ-BF7 is answered** as its leaning, read in the game in telnet and in the webclient (BF-T7): a base of one or two sentences, at most one fact line, at most five sentences, and the lines giving way in the order season, facts, time, weather. **Built otherwise than BF6 says:** an indoor room lays no lines at all, not only no time and no weather line, since the fact and the season speak of the outdoors too (BF-T7); and three things BF6 does not say are written beside it — a room's own words are counted as the room shows them, own words are never cut, and a failure in the library is logged while the room's own text stands. §5 and §6 gain dated notes. No lock changes otherwise.
> **Rev 2 · 2026-12-18** — dated notes, docs only, on `main`, with `docs/PolishedWorld_Biome_Fragments_Decomposition.md` Rev 1 (new), World Grid Design Rev 14, the Atlas note Rev 7, Evennia Reference Rev 55, roadmap Rev 123, BACKLOG Rev 182, `docs/system_designs/HANDOFF.md` Rev 48 and README Rev 181. The library is decomposed in a document of its own, before the large surfaces' (BFD1–BFD9, BF-T1–BF-T8). **OQ-BF1 is answered** by a trial on the project's own grid room: `Room.at_object_creation` runs before the prototype is applied, and a prototype that states no `desc` leaves the contrib's *An empty room.* on the room, so a generated room states an empty `desc` and a room's own words are a `desc` that is not empty (BFD3). BF6, BF9, §5 and §6 gain notes. No lock is changed.
> **Rev 1 · 2026-12-18** — first version, docs only, on `main`, with `docs/PolishedWorld_World_Grid_Design.md` Rev 13, the Atlas note Rev 6, Evennia Reference Rev 54, roadmap Rev 122, BACKLOG Rev 181, Lessons Rev 42 (813–815), `docs/system_designs/HANDOFF.md` Rev 47 and README Rev 180. Written from the design session BACKLOG *Biome fragment library for dynamic room descriptions* asks for, held on 2026-12-18 from the handoff for the large surfaces' decomposition, before that decomposition and at Adam's choice, one STOPP at a time, each taken by Adam as recommended. Eleven locks, BF1–BF11, and eight open questions, OQ-BF1–OQ-BF8. Two things the chat told Adam were found otherwise while this note was written and are written here as found: the choice of a variant uses `hashlib.blake2b` and not `zlib.crc32` (BF7, Appendix A), and a comma in `$state()` text is kept, with only the space after it made regular (§2.3). Read against `8c75135` (tree `3d10d1d`) and Evennia `v6.1.0`. No code is written.
> **Canonical:** `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one feature, before its decomposition).
**Home:** `docs/BACKLOG.md`, World & Rooms, *Biome fragment library for dynamic room descriptions* — the entry's four open questions are answered here (the storage format, BF5; how the fragments meet Extended Room's chain and `$state()`, BF6; a zone level, BF10; how far the key reaches into resources, BF11).
**When to read:** when the large surfaces are decomposed (roadmap Stage 6; World Grid Design XG10) — the generator writes BF9's facts, and the library is a component or a neighbour of that decomposition; when the atlas's importer is written (Atlas §16 step 2; BF2's table); before any words are written for a key (BF3, BF8, OQ-BF8; `docs/PolishedWorld_Tone_Guide.md` §5); when the queue's *biomes & regional resources\** is designed (BF11); when a hand-drawn room is given a `biome` (BF6); when the bog opens (`wetland`'s words, OQ-BF6).
**Labels:** locks are BF1–BF11, open questions OQ-BF1–OQ-BF8. `BF` had no hit in `docs/`, `AGENTS.md`, `typeclasses/`, `server/`, `world/`, `commands/`, `tests/` or `tools/` on 2026-12-18.

---

## 1. The idea in one paragraph

A room states a few facts about its place — a biome key, and whether it lies on a coast or a river — and a library turns them into words each time someone looks. The words are layers: a base sentence for the biome, then a line for the season, the time of day and the weather. So the same forest room reads otherwise on a foggy winter evening than on a summer morning, and nobody wrote that room. A room that has words of its own keeps them. A room with no key reads exactly as it does today.

---

## 2. Source reading

Evennia `v6.1.0`, `evennia/contrib/grid/extended_room/extended_room.py`; the project at `8c75135`.

### 2.1 Extended Room shows one description

`ExtendedRoom.get_display_desc` (`:462`) is three calls: `get_stateful_desc` (`:475`), the legacy `<morning>` markup, and the funcparser (`:479`). `get_stateful_desc` (`:356`) answers with one text:

1. the first room state, in alphabetical order, that is not a season and has a `desc_<state>` (`:392`);
2. else a season pinned as a room state;
3. else the current season's `desc_<season>` (`:412–413`);
4. else `desc`, and `"You see nothing special."` when there is none (`:417`, `:145`).

Two things follow. **A description for a state replaces the whole text**: a `desc_raining` hides the season's description, and of `desc_foggy` and `desc_night` the first in the alphabet wins. Whole descriptions per state do not add up; only lines laid beside a base do. And **the chain reads the database** (`:386–390`, a query on the room's stored Attributes), so a text that lives in a module is not seen by it unless the project's code puts it there.

### 2.2 What the project's room adds

`class Room(ObjectParent, ExtendedRoom, DefaultRoom)` (`typeclasses/rooms.py:59`) overrides `room_states` (`:203`). Besides the room's own state tags it answers with the current time of day, the current season and the global weather, each unless one of its kind is pinned by hand (`:231–257`); `clear` is never put in (`:251–255`). The times of day are seven — `night`, `dawn`, `morning`, `day`, `afternoon`, `evening`, `dusk` (`:158`; `world/gametime_utils.py:46`) — the seasons four, and the weather states `raining`, `snowing` and `foggy` beside `clear` (`world/weather.py:23`).

**Nothing reads the weather into a description today.** No room in the seed's data or in a map states a `$state(` or a description for a weather state or a time of day; the only `$state(` under `world/`, `typeclasses/`, `commands/` and `server/` are the examples in `Room`'s docstring (`typeclasses/rooms.py:96–105`). `world/maps/alpha_north.py` states a `desc` and a `desc_winter` for each of its twelve rooms and nothing more. The library is the weather's first reader in a room's text.

### 2.3 `$state()`

`$state(x, text)` is the only overlay the contrib has: the text is shown when `x` is among the room's states or is the current time of day (`:103`). It is the one function the room's funcparser knows (`_get_funcparser`, `:191–196`).

*Tried* in a bare interpreter on Evennia 6.1.0, with the stock `FuncParser` and a stand-in callable that joins its arguments as `func_state` does (`:97`):

| In the description | Shown |
|---|---|
| `$state(raining, Rain drips, slow and cold, from the oaks.)` | `Rain drips, slow and cold, from the oaks.` |
| `$state(raining, Rain drips,slow)` | `Rain drips, slow` |
| `$state(night, The owl (unseen) calls.)` | `The owl (unseen) calls.` |
| `A. $timeofday(night, Lanterns flicker.) B.` | `A. $timeofday(night, Lanterns flicker.) B.` |

A comma splits the text into arguments and `", "` joins them again, so prose with a comma and a space is kept as written, and only the space after a comma is made regular. **`$timeofday()` is not a function at `v6.1.0`**: the source names it in a comment (`:169`) and registers only `state`, so a description that uses it shows the markup to the player. Evennia Reference §2.1 and §2.4 named it as working and are corrected at its Rev 54; a comment in `typeclasses/rooms.py` (`:187`) names it too, and is mended when the hook is built.

### 2.4 A grid room's own data

A grid room's own data is what `world/maps/__init__.py` lists in `ROOM_OWN_DATA` (`:61–72`): every map's wildcard prototype states each field, a spawn writes them, and the seed's grid pass takes away one a prototype no longer states (World Grid Design XG6). `desc` is in neither list, since every prototype states it. A string in a prototype reaches the room as written; a dict or a list does when the map is added from its module (World Grid Design OQ-XG12, closed).

### 2.5 The land the first words are for

Read from `world/atlas/knagoz.map` (the packed cells' biome, 8,082 cells, 5,975 of them land):

| Generator's biome | Land cells | Share |
|---|---|---|
| Taiga | 1,086 | 18.2 % |
| Tropical seasonal forest | 1,074 | 18.0 % |
| Temperate deciduous forest | 773 | 12.9 % |
| Savanna | 739 | 12.4 % |
| Grassland | 719 | 12.0 % |
| Temperate rainforest | 389 | 6.5 % |
| Tropical rainforest | 354 | 5.9 % |
| Wetland | 326 | 5.5 % |
| Tundra | 267 | 4.5 % |
| Glacier | 150 | 2.5 % |
| Hot desert | 67 | 1.1 % |
| Cold desert | 31 | 0.5 % |

All twelve of the generator's land biomes are on the map; the thirteenth, Marine, is the sea. The open land at the start is a peninsula of five cells of temperate deciduous and temperate rain forest at height 22–35, and behind it four cells of wetland (Atlas QQ4).

---

## 3. Decisions

Each was put to Adam at a STOPP on 2026-12-18 and taken as recommended.

### BF1 — A room's facts are in its prototype; its words are looked up at the look

The generator of a cell's map writes what is true of each room's place into the room's prototype (BF9). The library turns those facts into words when someone looks, and stores nothing. World Grid Design XG10 says fine detail is *worked out when the map is generated and written into its prototypes*; that detail is the place's facts, not its sentences, and XG10 carries a note saying so (its Rev 13). BACKLOG *Biome fragment library* says a generated room *carries only a biome key and the library does the rest*; that stands, with the facts beside the key.

- **A changed word is a `reload`.** With the words in the prototypes a changed word is a new generation and a spawn of 2,372 rooms with the server stopped (Alpha Runbook §7).
- **The map modules stay small and can be diffed** (World Grid Design XG4).
- **The alpha's nine rooms and a hand-drawn map get the same layers**, which is what the BACKLOG entry was written for.
- **Many players at once cost nothing more.** The lookup is a function of the room's facts and states; it shares no state and writes nothing. The contrib already makes one query for each look (§2.1).

*Rejected:* everything written into the prototypes — each changed word is a deploy, a cell's module grows toward a megabyte, and a room outside a generated map gets nothing. *Rejected:* the base sentence in the prototype and the layers looked up — the words would have two writers, and *why does this room read so* two answers.

### BF2 — Ten keys

| Generator's biome | Key |
|---|---|
| Temperate deciduous forest, Temperate rainforest | `forest` |
| Tropical seasonal forest, Tropical rainforest | `jungle` |
| Taiga | `taiga` |
| Grassland | `grassland` |
| Savanna | `savanna` |
| Wetland | `wetland` |
| Tundra | `tundra` |
| Glacier | `ice` |
| Hot desert | `desert` |
| Cold desert | `barrens` |

The table covers all twelve land biomes now, since Atlas QP12's test asks a key of every biome in the extraction and Knagoz has all twelve (§2.5). The table lives with the importer (QP12). A hand-drawn room may need a key the atlas never gives — `meadow` is the first candidate — and it is added to the library when a map needs it, not before. *(Rev 7, 2026-12-25: an eleventh key is decided, `shore`, the first that is none of the generator's biomes: the generator gives it to a room with a step into the sea, from the `coast` fact, whatever the cell's biome (Coast Design SH1, SH3). Not built; it is the first component of Fishing's decomposition (SH7).)* *(Rev 8, 2026-12-26: built, FI-T1 and FI-T2, and `BIOME_KEYS` has eleven. The generator asks the atlas for a room's key, room by room (`tools.atlas_maps.room_keys`), and does not read it from the `coast` fact; a test holds the two equal.)*

**A cost, said plainly:** the peninsula's deciduous cells and its rain-forest cells read as one forest. What tells one room from the next is the coast, a river and the variant its place chooses (BF7, BF9). If players who have walked there find it monotonous, the key is split, which is a new generation and a spawn (OQ-BF8).

*Rejected:* twelve keys, one to a biome — twice the writing for forest and for jungle, with no difference a player would read that the facts do not already give. *Rejected:* four coarse keys (forest, open, cold, wet) — taiga and jungle would read alike.

### BF3 — Words are written when the land opens, and a test keeps a cell from opening mute

Words are written for `forest` now, for the peninsula, and for `wetland` before the bog opens (Atlas QP23). The other eight keys have a row in BF2's table and no words until land of their kind is to be opened. *(Rev 8, 2026-12-26: `shore` has its words, the second key that has: twenty to every state a room reads and five to a river's grade, which no shore room states yet.)*

A test holds that every key stated by a room of a map in `world.seed_data.GRID_MAPS` has words: at least one base variant, and a line for each season, each time of day and each weather state but `clear`, the states read from the modules that define them (§2.2) so that a new weather state fails the test until it has a line; and a line for every fact a room of the map states (BF9).

### BF4 — Coast, river and height are facts beside the key, and height does not make a key now

A forest by the sea is `forest` with a coast line, not a key of its own; keys that folded such facts in would multiply. Atlas QQ13 — does height make a mountain whatever the climate — **is not decided here**. The peninsula lies at height 22–35, far from any mountain, and a threshold with no cell to try it on is a guess. The room's raw height is stored (BF9), so nothing is lost by waiting. The trigger is the first cell to be opened that is high enough to raise the question (OQ-BF3; BACKLOG *A `mountain` key from height*).

*Rejected:* `mountain` locked now, at a band — the bands are not fixed (Atlas QP2).

*(Rev 7, 2026-12-25: **reopened for the coast**, at Adam's word that the coast is rooms of its own with texts of its own (roadmap Rev 136). A forest by the sea is now `shore`, a key of its own, and keeps `coast` as a fact, since Fishing FD1 reads it (Coast Design SH1). The multiplication this lock guarded against does not follow: one `shore` serves a shore of every climate, as one `forest` serves two of the generator's biomes, and a shore that must read otherwise is BF10's zone level (Coast OQ-SH1). `river` and `height` stay facts, and QQ13 is untouched.)*

### BF5 — The library is a module of plain data: `world/room_fragments.py`

The same shape as `world/material_registry.py`: one module owns the vocabulary, and generators read it and never write it. For each key:

- `base` — the base text, in several variants;
- `season` — lines by season;
- `time` — lines by time of day;
- `weather` — lines by weather state;
- `facts` — lines by fact (`coast`; `river` by its grade).

Every layer may hold several variants for a state (BF7). The module can be diffed, tested and loaded again by a `reload`. It owns words and nothing else (BF11).

*Rejected:* YAML or JSON — one more parser and nothing gained, since the module is data already. *Rejected:* the fragments in the database — they could not be diffed and would not be in the repository.

### BF6 — The layers are laid after the base, by one hook on `Room`

`Room.get_display_desc` first asks the contrib's chain as today, and then lays the library's lines after it. The hook is on `Room`, not on `GridRoom`, so that every room can use it.

- **A room with no `biome` reads exactly as today.** The alpha's nine rooms and `alpha_north` do not change until someone gives them a key. A test holds it.
- **A room's own words win, layer by layer.** A room that states a `desc` of its own shows it in place of the biome's base. A room that states a description for the current season shows that, and the biome's season line is left out. The time, the weather and the facts come from the biome (OQ-BF5). *(2026-12-18, Rev 2: a room's own words are a `desc` that is not empty. A generated room states `"desc": ""`, which reaches the room empty and stays so at a second spawn; a room that states none is given the contrib's *An empty room.*, which would read as its own words (Biome Fragments Decomposition BFD3, §4).)*
- **The order is fixed:** base, facts, season, time, weather.
- **Indoors the library gives no weather line and no time line.** `is_indoor` is on every room (`ROOM_OWN_DATA`). An indoor room's own `$state(raining, …)` works as before, since it is the room's text and the contrib parses it (Comfort EP16; Tone Guide §5). *(2026-12-18, Rev 3: **built otherwise — an indoor room lays no lines at all.** Read in the game, an indoor room with words of its own got back the season and *A stream runs between steep banks, loud over its stones.* once the time and the weather were gone; the base speaks of trunks and the season of a canopy too. The generator makes no indoor room. An indoor room's own `$state()` works as before (Biome Fragments Decomposition BF-T7, `ea0bfb2`).)*
- **The library's words do not go through the funcparser.** They are plain strings chosen in Python; nothing in them is markup, so there is nothing to parse and no markup of a player's or a builder's making can reach a line. A room's own `$state()` is untouched.
- *(2026-12-18, Rev 3: **as built.** A room's own words and its own season text are counted as the room shows them, so own words of three sentences count three; own words are never cut, and the library's lines give way under the cap in OQ-BF7's order. The hook drops the chain's trailing whitespace before a line is laid. A failure in the library is caught at the look and logged with its trace, and the room's own text stands. `GridRoom` inherits the hook from `Room`, and the next class `Room` asks is `ExtendedRoom` (Biome Fragments Decomposition BF-T4, BF-T6).)*

*Rejected:* a whole description for each state — §2.1; they do not add up. *Rejected:* the library building `$state()` markup for the contrib to parse — a detour through a parser for text that needs none.

### BF7 — The variant is chosen by the place, and a new variant moves only its share

For each layer the room reads the variant with the highest score, the score being `hashlib.blake2b` over the map's name, the room's coordinate, the layer and its state, and the variant's own text. A room with no coordinate uses its dbref in the coordinate's place. The same room reads the same in the same state, at every look and after every restart (Atlas QP7), and nothing is stored.

*Tried* (Appendix A), 576 rooms, four variants and then a fifth:

| Chosen by | Rooms that changed text | Of them to the new variant |
|---|---|---|
| hash modulo the count | 450 | 116 |
| highest score, `zlib.crc32` | 63 | 63 |
| highest score, `hashlib.blake2b` | 120 | 120 |

A choice by modulo moves four rooms in five when one variant is added: the whole forest would read otherwise after an update. The highest score moves only the rooms the new variant wins, about one in five of them here. `zlib.crc32` is not used for the score: it is linear, and the scores of two variants in one room are tied to each other — its spread over four variants came out in pairs (142, 142, 146, 146) and its new variant won 63 rooms where a fair share is 115.

Python's own `hash()` is not used for anything here: it is salted anew for each process, so a room would read otherwise after every restart.

**A consequence:** a variant's text is part of its score, so mending a typo in a variant is, to the choice, one variant taken away and one added. The rooms that read it may read another afterwards.

### BF8 — Two rules for whoever writes the words

- **A time-of-day line never names the sun, the moon, the stars or the sky.** The layers are chosen apart from each other, so a night line with stars would shine through the fog. The time line speaks of light and of sound; the weather line owns the sky.
- **A line is one sentence.** `docs/PolishedWorld_Tone_Guide.md` §5 holds for every line as for any description: what a cold, tired person would notice, concrete things, few adjectives. How many sentences the layers may add up to is OQ-BF7.

### BF9 — Five facts in a generated room's prototype

| Attribute | Value | Read by |
|---|---|---|
| `biome` | one of BF2's keys | the library; the resource tables (BF11) |
| `atlas_cell` | the cell's id in the extraction | the *what is here* helper (Atlas QP13); a zone level, if one comes (BF10) |
| `height` | the generator's raw height | Atlas QQ13, later (BF4) |
| `coast` | true or false | the coast line; Water (Atlas QP14) |
| `river` | `None`, `brook`, `stream` or `river` | the river line; Fishing (Atlas QP14) |

*(2026-12-18, Rev 2: `biome`, `coast` and `river`, the three the library reads, join with the library (Biome Fragments Decomposition BFD5, BF-T5); `atlas_cell` and `height` join with the generator.)* All five join `ROOM_OWN_DATA` when they are built, so that a spawn writes them and the seed's grid pass clears them like a room's other own data (§2.4). The height is stored raw, since a band can always be worked out from it and the other way cannot. Where the flux divides `brook` from `stream` from `river` is the generator's, in the decomposition (OQ-BF2). *(2026-12-18, Rev 4: the generator writes `biome`, `atlas_cell` and `height` in a map's wildcard, since they are the cell's, `coast` on a room with a step into the sea, and `river` as `None` in every room for now (Large Surfaces LSD5, LSD6, LSD8). `atlas_cell` and `height` join `ROOM_OWN_DATA` at LS-T4, with a field for the reason a step is refused (LSD7).)* *(Rev 7, 2026-12-25: a room with a step into the sea states `biome` `shore`, not the cell's key, and `coast` stays `True` (Coast Design SH1, SH2). `coast` is then read by the fact line and by fishing, and `biome` is no longer the cell's alone.)*

*Rejected:* a height band in place of the raw height — it locks a threshold QQ13 has not set.

### BF10 — No zone level now

The chain stays room → biome → nothing. A level between them is needed when two places with one key are to read differently — the peninsula's forest and the mainland's — and there is no second place yet. A room's `atlas_cell` (BF9) is what a zone would be keyed by, so the level can be added later by a `reload`, with no spawn (OQ-BF4; BACKLOG *A zone level between a room and its biome*).

### BF11 — Resources are keyed by the same ten keys, in a module of their own

What grows, swims and lies where (Atlas QP15) is keyed by `biome`, so that words and resources never have a vocabulary each. The tables are not in `world/room_fragments.py`, which owns words alone: two owners in one file are two reasons to change it. What the tables hold, and how nodes are laid in a generated cell, is not decided here — it is the queue's *biomes & regional resources\** and the large surfaces' decomposition. World Grid Design XG9 stands: a resource is an object. *(2026-12-18, Rev 4: how the nodes are laid is decided (Large Surfaces LSD14). `world/room_resources.py` holds, for a key, a node prototype and a block's side; the world frame is cut into blocks and the place's hash picks one room in each; the generator writes the nodes into the map module and the seed lays them. Springs are one to a block of 8 × 8. What `forest`'s other rows hold is LS-T6's.)* *(Rev 7, 2026-12-25: `shore` has rows of its own — `RESOURCES["shore"]` the fishing ground alone, one to a block of 4 × 4, and `CREATURES["shore"]` none — and `forest`'s rows choose among the rooms that are not shore (Coast Design SH4, its §2.4 for the counts).)* *(Rev 8, 2026-12-26: built, FI-T2 and FI-T13: 52 grounds on the shore. `forest` gained a row of its own, `("rotting_log", 8)`, another 52 nodes.)*

---

## 4. Open questions

- **OQ-BF1 — The default description at a spawn.** `Room.at_object_creation` writes `"You see nothing special."` when a room has no `desc` (`typeclasses/rooms.py:374–375`), and BF6 reads a room's `desc` as its own words. Whether that hook runs before or after a prototype's `desc` is applied at `evennia xyzgrid spawn`, and so how a generated room is kept free of the default, was **read and not tried**. *Trigger:* a task of its own, with a trial in a bare game, in the decomposition. *(2026-12-18, Rev 2: **answered**, tried before the decomposition's cut on the project's `GridRoom` in the test database (Biome Fragments Decomposition §4, Appendix A). The hook runs first and writes its default; the prototype is applied after it. A prototype that states no `desc` does not leave the project's default: the contrib's parent `xyz_room` states *An empty room.* (`xyzgrid/prototypes.py:35`) and it is written over the project's. A prototype that states `"desc": ""` leaves the room's `desc` empty, at a first and a second spawn. So a generated room states an empty `desc` (BFD3; Adam, as recommended). *Rejected:* the hook taking the two default texts for no words; `Room.at_object_creation` writing no default.)*
- **OQ-BF2 — Where `brook`, `stream` and `river` divide.** The generator's flux is the measure (Atlas QP14); the thresholds are set against Knagoz's rivers in the decomposition. *(2026-12-18, Rev 4: **not set, and not built with the first cells** (Large Surfaces LSD8). Knagoz has 308 rivers over 1,231 land cells; a river cell's flux runs from 30 — the generator's own threshold for a river — to 900, with a median of 74 and a 90th percentile of 233. Thresholds at 75 and 200 would make 624 cells `brook`, 448 `stream` and 159 `river`; they were weighed and not taken, since no river cell lies within 40 km of the peninsula and none could be read in the game. A course is a list of cells, and laying it at 500 m has three edge cases that document names. *Trigger:* the first cell with a river, or beside a lake, that is to be opened; BACKLOG *Rivers and lake shores on a generated map*.)*
- **OQ-BF3 — A `mountain` key from height (Atlas QQ13).** Not decided (BF4). *Trigger:* the first cell to be opened that is high enough to raise it. BACKLOG *A `mountain` key from height*.
- **OQ-BF4 — A zone level.** Not built (BF10). *Trigger:* the second place with a key already in use that is to read differently from the first. BACKLOG *A zone level between a room and its biome*.
- **OQ-BF5 — A room's own line for one layer.** A room with a key takes its time, weather and fact lines from the biome; it cannot yet state one of its own for a single layer, and a keyed room that wrote `$state(raining, …)` in its own text would show two rain lines. No room needs it today. *Trigger:* the first room that needs a weather or a time line of its own together with a key. BACKLOG *A room's own line for one layer, beside a biome key*.
- **OQ-BF6 — Borders that blend (Atlas QP8).** A line borrowed from a neighbouring biome — *the trees thin toward open heath*. The peninsula's only such border is the bog's. *Trigger:* written with `wetland`'s words, before the bog opens.
- **OQ-BF7 — How long a composed description may be.** Tone Guide §5 says three to five sentences for a room. A base of two sentences with a coast line, a river line and all three state lines is seven. *Leaning:* a base of one or two sentences, at most one fact line, and the season line gives way first when the text would pass five, since it is the layer a player has read longest. *Trigger:* decided when `forest`'s words are written and read in the game, in telnet and in the webclient. *(2026-12-18, Rev 3: **answered as the leaning**, with no change of code — `world/room_layers.py` `MAX_SENTENCES = 5` and `GIVE_WAY = ("season", "facts", "time", "weather")`. Read in the game at BF-T7: an empty `desc` read four or five sentences in one paragraph; own words of three sentences kept the time and the weather, lost the season and the stream, and stood whole. Over 576 rooms by dbref, every state and no fact, a coast or a river, a text with no words of its own is 131–365 characters, median 267 — two to five lines at 78 columns. *Rejected:* a cap of four, under which a room with a fact and a weather would nearly always lose the season, the one line of a generated room that tells it (Biome Fragments Decomposition BF-T7).)*
- **OQ-BF8 — How many variants, and whether `forest` is one key.** How many base variants keep 2,372 rooms of one key from reading alike is a question for players who have walked them, as the room size is (Atlas QQ2b). *Trigger:* with QQ2b's, once the alpha's first players have walked a generated cell. *(2026-12-18, Rev 4: the count is 2,376 rooms — the peninsula rasterised, less the settlement's square (Large Surfaces §4). The first reading in the game is LS-T5's.)* *(2026-12-19, Rev 5: Adam read five variants on LS-T5's walk as repeating far too often. Measured along every row and column of `knagoz_4115` in every state, 43% of a room's lines had stood in one of the three rooms before it; ten variants gave 23% (`53e117c`) and twenty 13% (`ae9fc8a`), each step's variants after the last's so that a room an older one still wins reads as before (BF7). Adam, after walking twenty: good enough for now, and more if players complain. The count's trigger is unchanged; the key's half of the question is not touched (Large Surfaces Decomposition §12).)* *(2026-12-20, Rev 6: LS-T11's protocol read the time-of-day layer at evening and at dusk, at home and on the box. Adam read a coast room at night on the home server on 2026-12-20 (a screenshot of the webclient): Shore (11, 20) of `knagoz_4115` at 23:56, in summer fog, read a base line (*An old blaze notched into one trunk…*), the coast's skiff, a summer line (*Grass seed gets into every sock.*), the night's *The dark presses in close from every quarter.* and the fog's *Fog makes everything dank.*, each from `world/room_fragments.py`; he asked for no change. His reading at dusk waits, and is carried here with the count's trigger, the alpha's first players.)*

**Not this note's:** echoes chosen by a room's states (Comfort EP18 names the library as their condition; BACKLOG *⚠️ Room echoes cannot start* comes first), and weather that differs by place (BACKLOG *⛔ Regional weather*, blocked on the biome layer being built, not designed).

---

## 5. What comes next

The large surfaces' decomposition (roadmap Stage 6; World Grid Design §6). The library is small enough to be a component of it or a short decomposition beside it — the module and its form test (BF5, BF3), the hook and its tests (BF6, BF7, OQ-BF1), and `forest`'s words (BF8, OQ-BF7) — and which of the two is that session's first question. The generator writes BF9's five facts; the importer carries BF2's table. *(2026-12-18, Rev 2: a decomposition of its own, taken first — `docs/PolishedWorld_Biome_Fragments_Decomposition.md`, eight tasks in four components on `feature/biome-fragments`, not started. The large surfaces' decomposition follows it.)* *(2026-12-18, Rev 3: **built and merged** — `29ca4da` (PR #50), tagged `alpha-20261218`; the decomposition is DONE. No room on any map states a `biome` yet: the first are the large surfaces' generated cells, whose decomposition is next, in a chat of its own.)* *(2026-12-20, Rev 6: the large surfaces are built — 2,376 rooms on five maps, each stating `forest`, merged as `623268e`, PR #51, tagged `alpha-20261220`, and on the alpha's box since 2026-12-20 (`docs/PolishedWorld_Large_Surfaces_Decomposition.md`, DONE). They are the first rooms that read the library.)*

---

## 6. Not read, not tried

- The order of `at_object_creation` and a prototype's `desc` at a spawn (OQ-BF1). *(2026-12-18, Rev 2: tried — OQ-BF1.)*
- The library's hook on a running server: nothing was built. §2.3's table and Appendix A are trials of the parser and of a choice, not of the game. *(2026-12-18, Rev 3: read in the game on the home machine, `forest` in a dug room (Biome Fragments Decomposition BF-T7).)*
- How long a composed description reads in the webclient's room pane. *(2026-12-18, Rev 3: read — the location panel does not show the description; it goes to the text area as a message of its own (`type: "look"`) and wraps there, so both clients get one string (BF-T7).)*
- The generator's flux figures for Knagoz's rivers (OQ-BF2). *(2026-12-20, Rev 6: read at the large surfaces' decomposition — OQ-BF2's Rev 4 note, and that document's §4 and Appendix D.)*

---

## Appendix A — The variant trial (Rev 1)

Run with `python3 -I variant_trial.py`, Python 3.13, nothing of the game imported. The script, verbatim:

```python
"""Which variant a room reads, and what adding one variant moves.

576 rooms (24 x 24) on one map, four variants of a layer, then a fifth.
Three ways of choosing are compared; nothing here imports the game.
"""
import collections
import hashlib
import zlib

ROOMS = [("cell_a", x, y) for x in range(24) for y in range(24)]
FOUR = [f"Variant text number {i}, with oaks." for i in range(4)]
FIVE = FOUR + ["A newly written variant under the beeches."]


def place(room, layer):
    return f"{room[0]}|{room[1]}|{room[2]}|{layer}"


def by_modulo(room, variants, layer="base"):
    return variants[zlib.crc32(place(room, layer).encode()) % len(variants)]


def highest_crc32(room, variants, layer="base"):
    return max(variants, key=lambda v: zlib.crc32(f"{place(room, layer)}|{v}".encode()))


def highest_blake2b(room, variants, layer="base"):
    def score(v):
        return hashlib.blake2b(f"{place(room, layer)}|{v}".encode(), digest_size=8).digest()
    return max(variants, key=score)


for choose in (by_modulo, highest_crc32, highest_blake2b):
    moved = sum(choose(r, FOUR) != choose(r, FIVE) for r in ROOMS)
    to_new = sum(choose(r, FIVE) == FIVE[-1] for r in ROOMS)
    spread = sorted(collections.Counter(choose(r, FOUR) for r in ROOMS).values())
    print(f"{choose.__name__}: rooms {len(ROOMS)}, moved {moved}, to the new one {to_new}, "
          f"spread over four {spread}")
```

Its output, the same on two runs and with `PYTHONHASHSEED` set otherwise:

```
by_modulo: rooms 576, moved 450, to the new one 116, spread over four [144, 144, 144, 144]
highest_crc32: rooms 576, moved 63, to the new one 63, spread over four [142, 142, 146, 146]
highest_blake2b: rooms 576, moved 120, to the new one 120, spread over four [122, 137, 157, 160]
```

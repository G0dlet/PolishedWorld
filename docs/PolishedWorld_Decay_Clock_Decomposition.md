# PolishedWorld — Decay Clock Decomposition (Decay Design's step 1: DK)

> **Rev 1 · 2026-12-20** — first version, docs only, with `docs/system_designs/PolishedWorld_Decay_Design.md` Rev 2, BACKLOG Rev 193, roadmap Rev 134, `docs/system_designs/HANDOFF.md` Rev 59 and README Rev 210. Decomposes step 1 of Decay Design §11 — the clock: two counters on `WeatherScript`, the shared module `world/decay.py`, and the corpse moved onto it — and nothing of steps 2 to 4. Six choices (DKD1–DKD6; Adam, 2026-12-20, each as recommended) and five tasks (DK-T1–DK-T5) in three components. **In short:** the decomposition takes the clock alone, because step 2 is Cooking's slice 1 with its fire and its drying rack and must ship whole (DKD1); the counters are kept by one writer, `advance()`, at rates frozen at the last stamp, read lazily, with one setter for the weather (DKD2); an item carries one record with its place frozen in it, and three functions start, read and settle it (DKD3); the corpse reads the counter its room's `is_indoor` names, keeps the cellar's 0.25 and does not take the open sky's factor (DKD4); a body from before the clock is adopted at its first reading, and `decay.age_by` is the one expression that ages a thing in a test and in play (DKD5). It closes BACKLOG *⚠️ Decay time can run backwards when the weather turns* when it is built. Nothing is built.
> **Canonical:** `docs/PolishedWorld_Decay_Clock_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Decay_Design.md` DKP3, DKP4, DKP5, DKQ3, DKQ10 and §11; `docs/system_designs/PolishedWorld_Cooking_Design.md` CP8, E5, CQ9 and §16; `docs/system_designs/PolishedWorld_Storage_Design.md` DP1–DP3, DQ7 and §16; `docs/system_designs/PolishedWorld_Fishing_Design.md` FD3; BACKLOG *⚠️ Decay time can run backwards when the weather turns* and *Food spoilage*.
**Status:** **NOT STARTED** (Rev 1). DKD1–DKD6 are locked; OQ-DK1–OQ-DK5 are open, each with the task whose STOPP 0 takes it (§9).
**Feature branch:** `feature/decay-clock` — one branch, one merge (DKD6). Create it with `git switch -c feature/decay-clock --no-track origin/main`, when DK-T1 writes code. DK-T5 goes on `main`.
**Rough scope:** five tasks, of which three write code (DK-T1–DK-T3), one is the suite, the mutants, the protocol and the merge (DK-T4) and one writes documents (DK-T5). About six to eight hours: two sessions at 5 h/week. One new module (`world/decay.py`), three new Attributes on the weather script, one new Attribute on a corpse; no new command, no new typeclass, and no migration step on any database (DKD5).
**Philosophy:** skynda långsamt — the clock under the one thing that already decays, shaped for the food that comes next, and no sink a player meets before its craft.
**Labels:** DK (the slice, the Decay note's own stem), DKD (this document's choices, §2), DK-T (tasks), DKM (mutations), OQ-DK (open questions). The components are DKC1–DKC3. `grep -rnE '\b<XX>[0-9-]'` over `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`, `tests/` and `tools/` gave no hit for `DKD`, `DKC`, `DKM` or `OQ-DK` at `eeab16d`, and none for `DK-T`, before they were used. `DC` was tried first and is taken: `DC1`–`DC5` are Dangerous Rooms' components, forty hits. The Decay note's own labels are DKG, DKP and DKQ; none of them is reused.

---

## 1. What the slice is

Decay Design gives every item one clock (DKP3) and orders its build in four steps (§11). This slice is the first: the clock itself, with the corpse as its one reader. A corpse is the only thing in the game that decays today, and it does so by a formula that can run backwards — the whole span since death times the modifier as it is now (`typeclasses/corpse.py:143`). The slice puts a monotone clock under it and leaves everything else where it is.

What the slice changes for a player: a body no longer looks fresher when the rain stops; a body indoors is not reached by rain or snow; and nothing else. The death line and `help death` keep their words and their numbers (§4, point 4).

**What it leaves alone, by decision:**

- **Food.** Step 2 is BACKLOG *Food spoilage* (1)–(3), which that entry says land with at least one recipe from (4) or not at all, and which Cooking §16 lists as its slice 1: the clock and stages on `Food`, meat inheriting its corpse's time, `eat`, the widened sweep, the fire, `cook`, and the drying rack. It gets a decomposition of its own (DKD1). `world/decay.py` is written for it from the start — an item can be born with hours used — and only the corpse reads it here.
- **The open sky's factor** (DKP5, DKQ3), which would break the death contract (DKD4).
- **The cellar flag's walk** over a room's contents when the flag changes (Storage DP2), which has no caller until the flag has a writer (DKD3).
- **A weather history** for the hunt's `track` (Cooking CQ9; Hunting Design §7), which has no reader yet (DKD2).
- **`condition`.** Nothing here writes it. How a class's clock and `REFILL_WEAR` meet on a leather vessel is step 3's (`docs/PolishedWorld_Water_Vessels_Decomposition.md` §10, point 1).
- **The sweep.** `Room.sweep_expired_corpses` stays a sweep of corpses; widening it is *Food spoilage* (3).

---

## 2. The source, and six choices this document makes

Each was put as one question with a recommendation and the alternative it rejects, after a probe in the sandbox (§4). Adam's answer to each, 2026-12-20: as recommended.

- **DKD1 — The decomposition takes step 1, the clock, and no more.** This document, with code on `feature/decay-clock`. Step 2 is larger than Decay §11 makes it sound: *Food spoilage* binds (1)–(3) to a preservation recipe, so it is Cooking's slice 1 with Storage's slice 0, and it is decomposed after this one, as the thing Fishing's slice 1 waits for. Step 1 stands alone: the corpse's clock has three readers outside `typeclasses/corpse.py` — the room's sweep (`typeclasses/rooms.py:613`), `harvest` (`commands/hunting_commands.py:320`, `:369`, `:506`) and the death contract (`world/death_contract.py:44`) — and all of them read `is_expired`, `decay_stage` or the fastest modifier, a surface that can stay. It ships no sink, so *together or not at all* does not bind it. The roe deer is not held by it: meat, `raw_hide` and `bone` have sinks today (Forest Species FA7). *Rejected:* steps 1 and 2 in one decomposition — the fire, `cook` and the rack beside the clock, some twelve tasks against five; step 1 with the food's clock and no recipe — against the entry's own condition.
- **DKD2 — One writer, `advance()`, at frozen rates; a lazy read; one setter for the weather.** Cooking CP8 has `WeatherScript` add *factor × interval* at each wake. Read against the code that does not hold: the weather has two writers, the ticker (`typeclasses/scripts.py:145`) and the admin command `weather` (`commands/admin_commands.py:40`); the season is no event, being worked out of the game time at every call (`world/gametime_utils.py:132`); and the script counts real seconds (`server/conf/settings.py:104`) where the corpse counts game seconds (`world/gametime_utils.py:88`), which stand still while the server is down. So: the script holds the two counters in effective game hours, a stamp in game seconds, and the two rates that held at the stamp. `advance()` books the span since the stamp at the *frozen* rates, then reads the rates anew; the ticker calls it at every wake, whether or not the weather changes. A read is counter + span × frozen rate: pure, O(1), exact between two wakes. The weather gets one setter that calls `advance()` first, and both writers use it. **An adaptation, named:** a change of season takes effect at the next wake, at most two game hours late. *Rejected:* CP8 to the letter — the counter stands still between wakes, and the wake's real interval becomes the measure, so a reload that moved the wake would move an age; splitting the span exactly at the season's boundary — calendar arithmetic in `advance()` to win two game hours against a corpse's 144. The weather history is not built: it has no reader before `track`, and the setter is the seam it hooks into.
- **DKD3 — An item carries one record, with its place frozen in it.** `db.decay` holds the hours used, the counter's name, the place's factor, and the counter's value at the anchor. `world/decay.py` has `start(obj, used=0.0)`, which makes the record and is the seam for meat and fish born with an age (Cooking E3; Fishing FD3); `age(obj)`, a pure read; and `settle(obj)`, which books the age to now and reads the place again, and is the one writer of a record after its start. The corpse's event is `at_post_move`, which calls `settle`; creation needs no hook of its own, since Evennia calls `at_post_move(None)` at an object's first save (§4, point 3). The cellar flag, `is_cold_storage`, has no writer in the code (`typeclasses/corpse.py:114` is its one reader), so its walk is not built: a flag set by hand holds for bodies that arrive after it, and the walk ships with the flag's first writer (Storage DP4) — which answers Storage DQ7, since the corpse is on the index before any writer exists. A raw assignment of `location` is a known hole, the trade's (Decay DKP15); a corpse is locked against `get` (`typeclasses/corpse.py:91`) and is not reached by it today. *Rejected:* the place read live at every reading — today's fault in small, the span since the anchor counted again at the new place's pace, an age that can fall at a move or a flag; building the walk now — it would have no caller.
- **DKD4 — The corpse reads the counter its room names, with the cellar's 0.25 and without the sky.** Indoors (`is_indoor`, `world/thermal.py:68`) the *sheltered* counter, season alone; outdoors the *exposed* one, season × weather — Decay DKP4 as it stands. A cellar is factor 0.25 as today, and no place is above 1. **The open sky's ×2 is not taken in step 1** (DKP5, DKQ3): the death contract derives its promise from the tables — 288 hours (`typeclasses/corpse.py:302`) over the fastest rate, 3.0, is 96, *at least 4 in-game days* — and with the sky's factor the floor is 48 hours, below the owner's grace of 72 (`:316`), so a body could crumble while only its owner may take from it, against the invariant `tests/test_death_contract.py:380` holds. The food's decomposition takes DKQ3 with what it means for those two numbers. The tables move to `world/decay.py` with a `fastest_rate()`, which the death contract reads, so the promise is still derived and never typed; a frozen rate is a rate that has held, so the floor stands. **Three changes of behaviour, kept:** rain does not reach a body indoors (summer rain 2.0 against 3.0 today); snow does not slow one there (winter snow 0.5 indoors against 0.25 outdoors — a body keeps longer in the snow than in the temple, as DKP5 says); and a body that lay through changes of weather reads their sum. *Rejected:* the sky's factor now — it halves a promise to the player and breaks the grace's invariant in a slice that touches nothing else a player reads; one counter now and two with the food — every lying body would change pace a second time, and the record needs the counter's name from the start.
- **DKD5 — A body from before the clock is adopted at its first reading; `decay.age_by` ages a thing.** A corpse with no record gets one the first time its age is read: hours used = the unscaled span since death × the rate at its place at that moment, which is what today's formula reads then, so it looks as it did the moment before and goes only forward after. The adoption lives in the corpse's own `_elapsed_game_hours()`; `age()` stays pure. `death_time` stays, as the grace's unscaled clock reads it (`typeclasses/corpse.py:118`). **`decay.age_by(obj, hours)`** settles and adds hours used; it replaces `corpse.db.death_time = 1` in the three fixtures (`tests/test_corpse_expiry.py:90`, `tests/test_sweeper.py:71`, `tests/test_harvest_guard.py:53`) and in the protocol line of `docs/PolishedWorld_Testing_Reference.md:1168`, so that a test and the game say one thing, and the food inherits it. The Haven decomposition's protocol is a record of its day and is left. *Rejected:* a one-off migration by `@py` — three databases to run it on, and a body missed would fail in `age()`; `death_time` still driving the age — two truths about one age; adopting at the neutral rate — a body in summer rain would look three times fresher the moment the code changed.
- **DKD6 — Five tasks, one branch, one merge.** DK-T1–DK-T3 on `feature/decay-clock`, each one commit; DK-T4 the suite, the mutants, the protocol and the merge; DK-T5 the documents on `main`. The order is a line, since the record reads the counters and the corpse reads the record. *Rejected:* the counters and the record as one task — two writers to move and four functions, past ninety minutes together, and a fault in the counters would hide behind the record's tests; a deploy to the box as a task here — when the code is written is not placed in Adam's order, as the water vessels' is not, so the document ends at the merge and the documents (OQ-DK5).

---

## 3. Verified source anchors (read 2026-12-20, `main` at `eeab16d`, tree `aa026e7`)

Decay Design §4 was read before the large surfaces were merged. The rows this slice reads, as they stand now.

| Need | Where, at `eeab16d` |
|---|---|
| The weather script | `WeatherScript`, `typeclasses/scripts.py:114`; `at_repeat` `:137`; the roll `:142`; the write `:145` |
| The second writer | the admin command, key `weather`, `commands/admin_commands.py:23`; the write `:40` |
| The roll and the read | `SEASON_ALLOWED_WEATHER`, `world/weather.py:28`; `roll_weather` `:44`; `get_current_weather` `:96` |
| The game's clock | `get_absolute_gametime`, `world/gametime_utils.py:88`; `get_season` `:132`; `TIME_FACTOR = 4`, `server/conf/settings.py:55`; the wake, 1800 real seconds, `:104` |
| The corpse's tables | `_SEASON_MODIFIERS`, `typeclasses/corpse.py:59`; `_WEATHER_MODIFIERS` `:60`; `_CORPSE_EXPIRY_HOURS` `:52` |
| The corpse's birth | `death_time` `:81`; `at_object_creation` `:85`; the `get` lock `:91`; the default time of death `:97` |
| The corpse's clock | `decay_modifier` `:102`; the cellar `:114`; `_raw_elapsed_game_hours` `:118`; `_elapsed_game_hours` `:134`, its product `:143`; `decay_stage` `:146`; `is_expired` `:163`; `crumble` `:176` |
| The player's body | `_PLAYER_EXPIRY_HOURS = 288` `:302`; `_PLAYER_GRACE_HOURS = 72` `:316`; `grace_active` `:382`; `is_expired` `:393`, its reading `:395` |
| Who makes a corpse | a creature's death, `typeclasses/creatures.py:612`; a character's, `typeclasses/characters.py:2333` |
| Readers outside the corpse | the sweep, `typeclasses/rooms.py:593`, `:613`, from `at_object_receive` `:521`; `harvest`, `commands/hunting_commands.py:320`, `:369`, `:506` |
| The death contract | `fastest_decay_modifier`, `world/death_contract.py:44`, reading the tables `:51`, `:52`; `shortest_keep_game_hours` `:56` |
| Indoors | `is_indoor`, `world/thermal.py:68`; the one seeded indoor room, the Old Temple, `world/seed_data.py:117` |
| The tests' ageing | `corpse.db.death_time = 1`: `tests/test_corpse_expiry.py:90`, `tests/test_sweeper.py:71`, `tests/test_harvest_guard.py:53`; by hours, `tests/test_death_contract.py:122`; by a mock of `decay_modifier`, `:286`, `:387` |

`world/decay.py` does not exist at `eeab16d`. Three more test files write `current_weather` raw — `tests/test_room_fragments_hook.py`, `tests/test_client_state.py`, `tests/test_time_command.py` — and read no decay; they are run as neighbours and not changed unless a task finds a reason.

---

## 4. What was run

In the cloud sandbox, 2026-12-20, Evennia 6.1.0, a fresh clone at `eeab16d`; every probe on a scratch branch that was deleted after, with a throwaway test that printed what it found, the game's clock and season mocked at `world.gametime_utils`. Nothing was run on the box or on the home machine, and a figure from the sandbox is not promised for the box (lesson 840).

1. **The baseline.** `tests.test_corpse_expiry`, `tests.test_death_contract`, `tests.test_sweeper` and `tests.test_harvest_guard`: 98 tests, OK. They are the net the corpse is moved against.
2. **DKD2, the counters.** A hundred hours of summer rain, then clear — the BACKLOG entry's case: the exposed counter reads 300, still 300 when the rain stops, and 320 ten hours on; the sheltered one 220. Read 1.75 hours after the last stamp: 3.5 by the lazy read, where CP8 to the letter adds nothing until the next wake. The season turning from summer to autumn between two wakes: with the rate read live the reading falls from 3.0 to 1.5; with the frozen rate it stays 3.0, and after the next wake an hour of autumn adds 1.0. A raw write of the weather six minutes before a wake: 2.00 against a true 2.05. The clock set back fifty hours: the reading does not fall. The counters come back from the database as floats and the stamp as an int. `GLOBAL_SCRIPTS.weather` exists inside a test.
3. **DKD3, the record.** `create_object(..., location=room)` runs `at_object_creation` with the location set, and then Evennia calls `at_post_move(None)`. A corpse lying 20 hours in summer rain in a field reads 60; moved to an indoor cellar it reads 60; 20 hours later, 70 — where today's formula reads 30 after the move. A staff `tel` fires the hook and the record changes counter. A raw `obj.location = room`: 75 against a true 95. The cellar flag cleared under a lying body, half way through 20 hours: 10 against a true 25. An object started with 30 hours used reads 36 after two hours of summer rain. With the corpse reading the record and the fixtures untouched, 33 of the 98 failed, as expected.
4. **DKD4, the death contract.** Today: fastest modifier 3.0, shortest keep 96 hours, *4 in-game days*, 24 real hours. With the sky's ×2: 48 hours, *2 in-game days*, 12 real hours, under the grace's 72; a creature's body, 144 hours, would last 24 in summer rain against 48.
5. **DKD5, adoption and `age_by`.** A player's body with no record, dead 90 hours in summer rain: 270 by today's formula, 270 at its first reading with the record made; the rain stops and five hours pass: 280, where today's formula reads 190. `age_by(corpse, 1000)` on a fresh creature's body: expired and *skeletal*, with the unscaled clock at 0. With the three fixtures moved to `age_by` and the three mocks in `TestGraceClockIsUnscaled` replaced by a start with hours used: 98 tests OK, thirteen lines in and six out across the four test files.

**Found by point 5, and the task's to mend:** `test_corpse_in_fastest_decay_is_open_before_it_expires` (`tests/test_death_contract.py:387`) passed without being changed. Its mock of `decay_modifier` no longer reaches the age, so its body is fresh and the test holds nothing. DK-T3 rewrites it with `age_by` and a mutant shows that it bites.

**Not run:** a real `WeatherScript` waking on its timer (the probes called `advance()` by hand); a reload between two wakes; anything on a database with bodies in it (DK-T4's protocol has the steps).

---

## 5. Dependency graph

```
DK-T1  the counters
  └── DK-T2  the record
        └── DK-T3  the corpse
              └── DK-T4  suite, mutants, protocol, merge
                    └── DK-T5  the documents
```

---

## 6. Component DKC1 — The clock

### Task DK-T1 — Two counters that only go forward
- **Goal:** `world/decay.py` keeps a sheltered and an exposed counter on the weather script, written by one function and read lazily (DKD2).
- **Dependencies:** none.
- **Approach:** `world/decay.py`, new: the two tables, moved from `typeclasses/corpse.py:59–60` with their values; `fastest_rate()`; the counters' names; `rates()`, the pair as season and weather stand; `advance()`; the lazy read; the state seeded at first use, so that a weather script that already exists on a database needs nothing run on it. `typeclasses/scripts.py`: the three Attributes named in `WeatherScript`'s docstring; a setter for the weather that calls `advance()` first and keeps `previous_weather` as today; `at_repeat` (`:137`) calls `advance()` at every wake and uses the setter. `commands/admin_commands.py`: the `weather` command uses the setter (`:40`). The corpse is not touched: it keeps its own tables until DK-T3, and for one commit the values stand in two places, which the task's test pins equal. STOPP 0 reads whether a fault in `advance()` may stop the roll, or is caught apart from it — `at_repeat` has one `try` around everything today (OQ-DK1) — and where the setter lives.
- **Testing:** `tests/test_decay.py`, new, one class per row of §4's point 2: the entry's hundred hours; a read between two wakes; many reads and one give the same; a season turning between two wakes does not lower a reading; the admin command's write goes through the setter and loses nothing; a clock set back does not lower a reading; the state survives a fetch from the database; a weather script with no state is seeded at first use and reads 0. Each class's note says which mistake it presses on.
- **Red before green:** `world.decay` cannot be imported.
- **Mutations (DKM1–DKM5):** `advance()` books at the rates read now, not the frozen ones; the lazy read drops the span since the stamp; the setter does not call `advance()`; the admin command writes the Attribute raw again; the span's floor at 0 removed.
- **In-game check:** `weather raining` in summer, wait, `weather clear`; `@py` prints both counters before and after, and neither has fallen.
- **Commit:** `feat(decay): two counters on the weather script, one writer (DKD2)`

### Task DK-T2 — An item's record
- **Goal:** an object can be started, read, settled and aged on the counters, with its place frozen in its record (DKD3, DKD5).
- **Dependencies:** DK-T1.
- **Approach:** `world/decay.py`: the place of an object — the counter from its room's `is_indoor`, the factor from `is_cold_storage` — `start`, `age`, `settle` and `age_by`, and the rate at a place, which DK-T3's adoption reads. Nothing calls them yet. The module's docstring says what an event is and that a raw assignment of `location` is not one (Decay DKP15). STOPP 0 takes what an object with no room reads — the probe took *exposed* at factor 1 (OQ-DK2) — and whether the record is one dict or four Attributes, read against how the webclient and the activity report treat a dict on an object, if they read one.
- **Testing:** `tests/test_decay.py`, on a plain `typeclasses.objects.Object`: §4's point 3 without the corpse — started in a field and settled into a cellar, the age does not fall and the pace changes; a flag cleared under a lying object is not read until it is settled; born with hours used; `age_by` adds and leaves the place right; `age` writes nothing (the record is equal before and after a reading); two settles in a row book the span once.
- **Red before green:** `decay.start` does not exist.
- **Mutations (DKM6–DKM9):** `age` reads the place live; `settle` keeps the old anchor; `start` ignores `used`; the cellar's factor read as 1.
- **In-game check:** none of its own; DK-T3's uses every function.
- **Commit:** `feat(decay): an item's record on the counters (DKD3)`

---

## 7. Component DKC2 — The corpse

### Task DK-T3 — The corpse reads the clock
- **Goal:** a corpse's age comes from its record, cannot fall, and the death contract's words are unchanged (DKD4, DKD5).
- **Dependencies:** DK-T2.
- **Approach:** `typeclasses/corpse.py`: `at_object_creation` (`:85`) starts the record; `at_post_move` settles it; `_elapsed_game_hours()` (`:134`) adopts a body with no record and returns `decay.age`; `decay_modifier` (`:102`) and the two tables (`:59–60`) go, with the module docstring and the comments that describe the old product, each read first. `PlayerCorpse.is_expired` (`:393`) and the grace are not changed: the grace reads `_raw_elapsed_game_hours` as before. `world/death_contract.py`: `fastest_decay_modifier` (`:44`) reads `decay.fastest_rate()`, and its docstring and the module's say where the tables live. The tests: the three fixtures and the `make_corpse` of `tests/test_death_contract.py` (`:122`) on `age_by`; `TestGraceClockIsUnscaled`'s mocks (`:286`) replaced; `test_grace_below_the_fastest_expiry` (`:380`) reading the tables where they now are; the hollow test (`:387`) rewritten. `docs/PolishedWorld_Testing_Reference.md:1168` is changed in DK-T5, not here. STOPP 0 reads every reader of `decay_modifier` at the branch's tip (OQ-DK3), and BACKLOG *`typeclasses/objects.py` points at a corpse line that moved*, whose trigger is a commit to that file — this task does not touch it.
- **Testing:** the four modules of §4's point 1 green with the fixtures moved; and new, in `tests/test_decay.py` or beside the corpse's tests as the task finds cleaner: the entry's case on a real corpse, `decay_stage` never stepping back across a change of weather and `is_expired` never going True to False; a body indoors not reached by rain; a body moved with `move_to` and by a staff `tel` changing pace and not age; adoption — a body with its record removed reads what the old product read, then only more; a second reading adopts nothing; `death_message` and `help_text` equal to what they are at `eeab16d`, as strings.
- **Red before green:** the entry's case fails on `main`: the age falls when the rain stops.
- **Mutations (DKM10–DKM15):** adoption at rate 1.0; adoption at every reading; `at_post_move` not settling; `fastest_rate()` returning the season's maximum alone; the hollow test's body left fresh (the test must fail); the corpse reading the exposed counter indoors.
- **In-game check:** a rabbit killed outdoors in rain, `look` at its body, `weather clear`, `look` again — not fresher; `tel` the body into the temple and back; `help death` reads as before.
- **Commit:** `fix(corpse): a body's age reads the decay clock and cannot fall (DKD4, DKD5)`

---

## 8. Component DKC3 — The close

### Task DK-T4 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is merged with the whole suite green, the mutants killed and the game played (DKD6).
- **Dependencies:** DK-T3.
- **Approach:** the whole suite once on the branch, parallel (`server.test_runner.ForkTestRunner`, `--parallel auto`, `settings.py` stashed), on Adam's machine, and its count by `CountRunner` beside the 5,230 counted at the large surfaces' close; DKM1–DKM15 in the cloud sandbox, each `old` counted first (Testing Reference §41.3) and the number of kills predicted from the tests as they stand (lesson 838); the in-game protocol in one sitting, each step with what it proves: a body through a change of weather; a body moved by `tel`; a body in the temple while it rains; **a body from before the clock, on a database that has one** — the claim that no migration is needed — or, where none lies, a body whose record is removed by `@py` (OQ-DK4); a reload between two wakes, with both counters printed before and after; `decay.age_by` as the protocol's own expression; `help death`. A PR merged by merge commit, the tree given first by `git merge-tree --write-tree`; the branch deleted on origin. STOPP 0 takes the tag and the deploy, which wait for the code's place in Adam's order (OQ-DK5).
- **In-game check:** the protocol.
- **Commit:** the merge.

### Task DK-T5 — The documents
- **Goal:** every document that said the corpse's clock can run backwards says what it does now.
- **Dependencies:** DK-T4.
- **Approach:** docs, on `main`. BACKLOG: *⚠️ Decay time can run backwards when the weather turns* closed, with which of its options was taken — (A), integrated, as one global history in two numbers — and the sighting's body named as what the protocol could not reach again; *Food spoilage* annotated: its (1) has its module and its clock, for the corpse, and (2)–(4) stand; every other entry whose *Trigger* the slice reaches is read and named — *Weather inertia, and Legend's four independent axes*, *⛔ Regional weather (per-area rather than global)*, *Decay for an item that lies*, *⚠️ Corpse expiry fires only on direct interaction — and its two writers disagree*, *`typeclasses/objects.py` points at a corpse line that moved*. Decay Design: §4's corpse row, §11's step 1 *shipped*, DKQ10 decided. Cooking Design: CP8 and E5 with a dated pointer to what was built, CQ9's first half answered. Storage Design: DQ7 answered. Hunting Design §7: the setter as the history's seam. The System Map's seam rows for the corpse and the weather, read against `tools/check_seams.py`. Testing Reference `:1168`'s protocol line on `age_by`, and the Evennia Reference on `at_post_move(None)` at first save if it does not say so already. The Alpha Runbook where it says what a body does. The twelve documents that name the corpse's clock outside BACKLOG and Lessons are each read; a historical record is left as it stood. The lesson candidates into the Lessons register; README's row; roadmap's *Next*; `docs/system_designs/HANDOFF.md`; this document **DONE**. Split in two at its STOPP 0 if it is too heavy for one chat.
- **Testing:** every lock, task and line a note names is found where it is attributed (lesson 5); every line number written is read in the file; the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: close out the decay clock (DK-T5)`

---

## 9. Open questions

Each is a task's STOPP 0, not a lock missing from §2.

- **OQ-DK1** (DK-T1) — May a fault in `advance()` stop the weather's roll? `at_repeat` wraps the whole wake in one `try` today, so a fault in the counters would also keep the weather from changing. And where the setter lives: a method of `WeatherScript`, or a function beside `get_current_weather`.
- **OQ-DK2** (DK-T2) — What an object with no room reads, and the record's shape, one dict or four Attributes.
- **OQ-DK3** (DK-T3) — Every reader of `decay_modifier` and of the two tables at the branch's tip, tests and prose included.
- **OQ-DK4** (DK-T4) — How the protocol gets a body from before the clock on a database that already runs the code.
- **OQ-DK5** (DK-T4) — The tag's name and the deploy's order on the box, when the code's place in the order is said.

Carried from Decay Design and not this slice's: DKQ1, DKQ2, DKQ4–DKQ9 and DKQ11–DKQ14, as that note has them. DKQ10 is decided by DKD1 and DKD5: the corpse moves in the clock's own change. DKQ3, the sky's factor, is handed to the food's decomposition with §4's point 4.

---

## 10. Handed on

1. **To the food's decomposition** (Decay §11 step 2; Cooking §16 slice 1; Storage §16 slice 0), which Fishing's slice 1 waits for: `start(obj, used=…)` for meat that inherits its corpse's hours and a fish born older (Fishing FD3); the place as counter and factor, where the container's and the holder's factors join the room's (Storage DP1); the statue's factor 0 at unpuppet and the anchor at puppet (Decay DKP6); the open sky's ×2 with the player body's 288 hours and the grace's 72 (DKD4); and the sweep widened from corpses.
2. **To Storage's cellars** (DP4): the walk that settles a room's contents when `is_cold_storage` changes, with the flag's first writer (DKD3).
3. **To the hunt's `track`** (Hunting Design §7): a weather history appended in the weather's one setter (DKD2).
4. **To Decay's step 3:** the classes, decay written to `condition`, and how a class's clock meets `REFILL_WEAR` on the gourd, the leather waterskin and the leather bucket (`docs/PolishedWorld_Water_Vessels_Decomposition.md` §10, point 1). This slice writes no `condition`.
5. **To weather by place** (BACKLOG *⛔ Regional weather*): the counters are global, on the one script. A region with weather of its own needs counters of its own, and a record already names which counter it reads.

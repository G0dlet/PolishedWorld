# PolishedWorld — Food Decomposition (Decay Design's step 2, Cooking's slice 1: FO)

> **Rev 4 · 2026-12-24** — docs only, on `main`, with BACKLOG Rev 198 and README Rev 220: the status line, the *Shipped* lines of FO-T10 and FO-T11, the answers to OQ-FO7 and OQ-FO8 (what was left of them), OQ-FO11, OQ-FO12 and OQ-FO13, §3's words for the fire and the roasts, §5's points 9 and 10, and five lesson candidates (§13). FOC3 is built: `1feec9c` and `6a48459` on `feature/food`; nothing is merged, and every task that writes code is done. **FOD6 is amended in two ways** (§2; Adam, 2026-12-23 and 2026-12-24): rain and snow put an outdoor fire out when the weather turns, and not only when someone reads the fire; and `craft roast rabbit` with no *from* takes the oldest portion that is not off, since the *from* this document's own check used is refused as soon as two alike pieces are carried.
> **Rev 3 · 2026-12-23** — docs only, on `main`, with README Rev 219: the status line, the *Shipped* lines of FO-T7, FO-T7b, FO-T8 and FO-T9, the answers to OQ-FO7 (the rack's half), OQ-FO8 (the rack's), OQ-FO9 and OQ-FO10, a new question, OQ-FO13, and six lesson candidates (§13). FOC2 is built: `7a7848a`, `da0922c`, `216941a` and `6e40bb4` on `feature/food`; nothing is merged. **FOD5 is amended in two ways** (§2, §3; Adam, 2026-12-23): a piece needs **twelve** drying hours and not twenty-four, since the margin was reckoned under a clear sky and the game rolls new weather every two game hours; and the racks are read at the weather script's wake as well as at a look and a `get`. **Found building, and changed from Rev 2:** a counter's missing frozen rate is 0 and not *the rate now*, which let a reading fall when a rain began (FO-T7); a container that is moved settled nothing it held, a fault from FOC1 mended in a task of its own, FO-T7b; and `put` on a rack takes the oldest piece that may hang (FO-T8). FO-T6's SHA is filled in.
> **Rev 2 · 2026-12-21** — docs only, on `main`, with README Rev 218: the status line, the *Shipped* lines of FO-T1–FO-T6, the answers to OQ-FO1–OQ-FO6 (§11), the meat's fresh line (§3) and five lesson candidates (§13). FOC1 is built: FO-T1–FO-T5 are on `feature/food` as `fcee195`, `1104911`, `d5bcf90`, `87320cd` and `6015654`, and FO-T6 is delivered with tree `965ee92`; nothing is merged. **Found building, and changed from Rev 1:** the death moves the pack into the body with `move_hooks=False`, so FO-T3 settles the body's contents too (a mutant of its own, FOM51); FO-T4's FOM16 is *every part started*, since the start after the move gives the same record and no test can tell; FOD4 names `look` as a reading that ends a food and no task built it, so FO-T6 does; the meat's fresh line is not of smell. Each was put to Adam at its task's STOPP 0 and taken as recommended (2026-12-21).
> **Rev 1 · 2026-12-21** — first version, docs only, on `main`, with `docs/system_designs/PolishedWorld_Cooking_Design.md` Rev 5, `docs/system_designs/PolishedWorld_Decay_Design.md` Rev 4, `docs/system_designs/PolishedWorld_Storage_Design.md` Rev 5, BACKLOG Rev 197, roadmap Rev 139, `docs/system_designs/HANDOFF.md` Rev 64 and README Rev 217. Written from a decomposition chat of eight questions (STOPP 0–7), each put with a recommendation and what it rejects; Adam's answer to each: as recommended. Source anchors read against `main` at `f8f6c30` (tree `b79b5e3`, Evennia 6.1.0); seven probes run in the cloud sandbox (§5). Committed on `01e5e92`, the roe deer's close, two commits later that change documents only. Nothing is built.
> **Canonical:** `docs/PolishedWorld_Food_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Cooking_Design.md` §6 (E1–E3, E6–E8), CP1–CP3, CP5, CP7–CP9, CP11, CP14, CQ1, CQ2, CQ4, CQ6–CQ8, CQ11, CQ12 and §16; `docs/system_designs/PolishedWorld_Decay_Design.md` DKP5, DKP6, DKP13–DKP15 and §11; `docs/system_designs/PolishedWorld_Storage_Design.md` DP1–DP3 and §16 (slice 0); `docs/system_designs/PolishedWorld_Fishing_Design.md` FD3; `docs/PolishedWorld_Decay_Clock_Decomposition.md` §10, point 1; BACKLOG *Food spoilage* and *`eat` asks which of several identical portions*.
**Status:** **IN PROGRESS** (Rev 4). FOD1–FOD8 are locked (§2), FOD5 as amended 2026-12-23 and FOD6 as amended 2026-12-23 and 2026-12-24; OQ-FO1–OQ-FO13 are answered (§11). FOC1 is built: FO-T1–FO-T6 on `feature/food` as `fcee195`, `1104911`, `d5bcf90`, `87320cd`, `6015654` and `4859c2a`. FOC2 is built: FO-T7, FO-T7b, FO-T8 and FO-T9 as `7a7848a`, `da0922c`, `216941a` and `6e40bb4` (tree `89b7f55`). FOC3 is built: FO-T10 and FO-T11 as `1feec9c` and `6a48459` (tree `156be23`). Nothing is merged. FO-T12–FO-T14 are not started. FO-T12 is next, in a new chat (the cut after FO-T11).
**Feature branch:** `feature/food` — one branch, one merge (FOD8). Create it with `git switch -c feature/food --no-track origin/main`, when FO-T1 writes code. FO-T14 goes on `main`.
**Rough scope:** fourteen tasks (and FO-T7b, added 2026-12-23), of which eleven write code (FO-T1–FO-T11), one is the suite, the mutants, the protocol and the merge (FO-T12), one is the box (FO-T13) and one writes documents (FO-T14). About eighteen to twenty-two hours: four or five sessions at 5 h/week. Two new typeclasses (`DryingRack`, `Fire`), two new commands (`build fire`, `feed fire`), one new craft discipline (`cooking`), four new recipes, seven new prototypes, one new counter on the weather script, and no migration step on any database (FOD2, FOD5).
**Philosophy:** skynda långsamt — the sink and its two answers in one merge: food that ends, a rack that keeps it and a fire that makes it worth more, and nothing a player loses before the craft that saves it exists.
**Labels:** FO (the slice), FOD (this document's choices, §2), FO-T (tasks), FOM (mutations), OQ-FO (open questions). The components are FOC1–FOC4. `grep -rnE '\b<XX>[0-9-]'` over `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`, `tests/` and `tools/` gave no hit for `FO`, `FOD`, `FOM`, `FOC`, `OQ-FO` or `FO-T` at `f8f6c30`, before they were used. `FD` was tried first and is taken: thirty-seven hits, Fishing Design's choices (FD3 stands in BACKLOG *Food spoilage*). `FP` is taken, thirty-one hits. `CK` is free and was not used: it would name the Cooking note, which owns half of the slice. Cooking's own labels are CG, CP, CQ and E; none of them is reused.

---

## 1. What the slice is

Decay Design orders its build in four steps (§11). The first, the clock under the corpse, is built and on the box (`alpha-20261221`). This slice is the second: food on the clock, and with it what BACKLOG *Food spoilage* binds to it — parts (1)–(3) land with at least one recipe from part (4) or not at all — which Cooking §16 lists as its slice 1.

What the slice changes for a player:

- **Food ends.** Raw meat is fresh for a game day, turning for the next and off after that, and then it is gone. Berries last twice as long. `look` says which, in words.
- **Meat is as old as its body.** Meat cut from a body that has lain a day and a half is nearly off.
- **Stone does not rot.** What a logged-out character carries does not age (Adam, 2026-12-19; Decay DKP6).
- **`eat` reads the food.** It takes the oldest portion that is still good, gives half for one that is turning, and refuses one that is off.
- **A drying rack** of sticks and twine, stood outdoors: meat hung fresh, in clear weather, becomes dried meat that keeps for game months.
- **A fire** of wood, lit with flint, and three roasts cooked over it, worth twice the raw meat.

**What it takes in that Cooking §16 put later:** the statue (CP9; §16's slice 2). Storage's slice 0 and the clock's §10, point 1, both hand it to the food, and without it raw meat — six real hours of freshness — would rot through every night's sleep (FOD1).

**What it leaves alone, by decision:**

- **The open sky's factor** (Decay DKP5, DKQ3). It is the corpse's question, not the food's: at ×2 the death contract's floor is 288 / (3 × 2) = 48 hours, under the owner's grace of 72 (`typeclasses/corpse.py:338`, `:352`). Left to Decay's step 3 (FOD1).
- **The queasy buff and `eat <food> anyway`** (Cooking CP14, CQ4). Foraging RP11 owns the disease; a buff with no decided effect is not built, and forced eating with no price would make off food free food (FOD4).
- **Dried berries.** Berries get the clock and no rack (FOD1); BACKLOG.
- **The cellar flag's walk and the flag's first writer** (Storage DP4; cold storage is Cooking's slice 2).
- **A container's and a dressing's factors** (Storage DP3; Decay DKP11). The holder's is the only new term (FOD2).
- **The end of food inside a container** that nobody takes it from (Decay DKQ8) — it ages there, and ends when it is next read by itself (OQ-FO6).
- **Quality in the restore, and well fed** (Cooking CP15, CP16): slice 2.
- **Smoke to neighbouring rooms, warmth and light from a fire** (CP2's second half, CP4). The object is shaped so that they can read it; no reader is built.
- **`condition`, the classes, and decay on anything that is not food:** Decay's step 3. `raw_hide` and `bone` get no record here.
- **`AGENTS.md`, HTP3 and the ledger's *idle*:** they change in step 3, class by class (Decay §11).

---

## 2. The source, and eight choices this document makes

Each was put as one question with a recommendation and the alternatives it rejects. Adam's answer to each, 2026-12-21: as recommended.

- **FOD1 — The slice is Cooking §16's slice 1 whole, with the statue taken in, the sky left out, and three meats.** One document, code on one branch, in the order *the clock on the food, the rack, the fire, the close* — the rack before the fire, so that there is a cut if the slice grows too heavy: BACKLOG's condition names a recipe from (4), which is preservation, and the rack is that recipe; the fire and the roasts are §16's addition. The clock and its stages go on every `Food` — four prototypes today: `berries`, `rabbit_meat`, `wolf_meat` (Dangerous Rooms DRD9) and `deer_meat` (Roe Deer RDD2) — since a food with no clock is a food that never rots beside three that do. Roast and dried exist for all three meats, from one table: six prototypes and their texts. Berries get the clock alone. *Rejected:* §16 to the letter, rabbit and berries only with the statue later — the roe deer gives the most portions and they could only rot; the clock and the rack now and the fire in a decomposition of its own — smaller, and it meets BACKLOG's condition, but raw meat's restore of 15 was left low for cooking's sake (`world/prototypes.py:1182`) and §16 binds them.
- **FOD2 — `Food` carries the clock's record; what is carried has a place of its own.** `Food.at_object_creation` starts the record and `Food.at_post_move` adopts and settles, both guarded as the corpse's are, so that a fault is logged and never stops a move (`typeclasses/corpse.py:87`, `:110`). **A finding:** the record freezes its place until the thing itself moves (Decay Clock DKD3). A body lies still; food is carried, and a carrier who walks from rain in under a roof runs no hook on what it carries (§5, point 2). So `decay.place()` gains one step: a thing whose way out to its room passes a character reads the *sheltered* counter at factor 1 — rain does not reach food in a pack, no event is needed when the carrier walks, and a cellar counts once the food is put down. That is Storage DP1's holder term. A `Food` with no record is adopted at its first reading with no hours used: it has no time of birth to count from, so food that lies on a database today is fresh from that moment. One number per prototype, `shelf_life`, the hours it is fresh; *turning* to twice that, *off* to three times, and past that it has ended. The stage is a line on `look <food>`, three lines per prototype (`stage_lines`) with a default on the class, and is not in the name: stacking and `eat meat` work as today. All numbers are starting values (§3's table). *Rejected:* a settle of the whole pack at every step — a write per piece of food per room for every player who walks; reading the place anew at every `age()` — the whole span since the anchor at the new place's pace, the fault the record was built against; `made_at` and a live modifier, BACKLOG's own words — a clock that can run backwards, already answered (BACKLOG *Food spoilage*, 2026-12-20); the stage in the name — it splits stacks and changes what `eat meat` matches.
- **FOD3 — Meat inherits its body's age one for one; the statue is read in `place()`.** `harvest` gives every `Food` it spawns the body's age on the clock — `decay.start(obj, used=…)` after the spawn (`commands/hunting_commands.py:405`) and before the move to the hands (`:419`). The body gets a public reader of its age. The gate lets soft parts through while the body is no worse than *stale*, under 48 hours (`world/harvest_templates.py:72`, `:103`, `:131`; `typeclasses/corpse.py:52`), and raw meat is *off* from 48: the two bounds meet with no new number. Hide and bone inherit nothing. **The statue:** `is_statue` is a reading and not a flag (`typeclasses/characters.py:1118`), so the holder's term in `place()` is 0 when the holder is a statue and 1 otherwise, and the statue's two events — `turn_to_stone` (`:634`) and `at_post_puppet` (`:668`) — only book: both call one new function, `decay.settle_carried(char)`, which settles everything carried that has a record, containers included. O(pack), on events that already run hooks. Three things follow with no code of their own: food given to a statue stops, since the food's own move reads `is_statue`; a wounded body that has not yet turned to stone ages its food; food in a player's corpse is reached through the corpse and not a character, and rots at the room's pace. The walk takes everything with a record, not `Food` alone, so the classes of step 3 join it unwritten (DKP6 is for every item). *Rejected:* inheritance from `death_time` — since the clock it is not the body's age, and a body in a cellar would give meat older than it looks; a discount for meat cut late — a number with no source, and late harvest would pay; the factor written only at the two events — food given to a statue would rot in stone; a stamp of time away on the character — `made_at` in a new coat, and a statue is not stamped (HL10).
- **FOD4 — `eat` chooses the portion and reads its stage; one sweep for everything that ends.** When every match is a `Food` of one key, `eat` takes the oldest that is not yet off; when the word matches unlike foods (`eat meat` with rabbit and venison) it asks, as today (§5, point 6: two alike are asked about today; BACKLOG *`eat` asks which of several identical portions*, whose trigger is FO-T5). Fresh eats as today; turning gives half the restore, rounded down, and a line after the food's own; off is refused and kept. The `consume` line gains `stage`. `Room.sweep_expired_corpses` is renamed `sweep_expired` and takes whatever in the room has `is_expired` and `crumble()`; its thirteen hits in four files change in the same commit. `Food.crumble()` follows the corpse's shape: `pk` first, a `crumble` line with the stage and the place, then `delete()`. Three readings end a food: the sweep, for what lies on a floor; `look <food>` and `eat`, for the one piece; `inventory`, for the pack. Nothing ends in `at_post_move`: `get` calls `at_get` after the move, on an object that would be gone (lesson 615). The bearer alone is told of what rots in a pack; a room gets one line for a sweep, not one for each berry; and at `inventory` a food that has turned since it was last told of is told of once (Decay DKP14). *Rejected:* the freshest first — the old is left until it cannot be eaten; always asking — three portions of three ages bear one name, so the list says nothing; the sweep's name kept and its reach widened — the name would be false, and its callers are counted, not guessed (lesson 183); food in a container on a floor ended when someone looks in — Storage's *a container remembers what it lost* (DKQ8), OQ-FO6.
- **FOD5 — The rack is a made thing; drying is a third counter; rain needs no index of its own.** `drying rack` is a recipe in `woodwork`, of sticks and twine; set down with `drop`, it works standing in a room outdoors, and cannot be taken up with anything hanging. No `build` and no room flag. Hanging and taking are `put <meat> in rack` and `get <meat> from rack`: the rack is a `Container` (`typeclasses/containers.py:32`) that refuses what cannot be dried, what is not fresh, and a seventh portion. A third counter, `drying`, in `decay.advance()`: it runs at the *exposed* counter's rate in clear weather, at half of it in fog, and stands still in rain and snow, so the season scales drying and rot alike. A piece needs 24 drying hours. Meat on a rack keeps rotting on the exposed counter, where rain is already ×1.5: hung at its freshest it has 24 hours' margin to *off*, some sixteen hours of rain, and a wet week spoils the batch with no new mechanism. The change is made at a reading — a look at the rack, or a take from it: each piece that is done and not off becomes its dried prototype, born fresh; a spoiled piece hangs until it falls. No ticker. Anyone may take from a rack in this slice (Cooking CQ12), and the line says who hung and who took. *Rejected:* Cooking's wet index, a fourth counter compared at a reading — two knobs for one job; drying at a pace with no season — in summer rot runs double and meat would never dry in time; the rack as a fixture of an authored room — it waits for a builder or Housing, and BACKLOG's condition would have no recipe a player owns; a batch per rack — a late piece would move the batch's clock; an owner's lock — nothing owns a thing on a floor yet, and that is Housing's. **Amended (FO-T9, Adam, 2026-12-23, as recommended):** a piece needs **twelve** drying hours. The margin above holds under a clear sky; the game rolls its weather afresh every two game hours, evenly among the season's (`world/weather.py`), so that it rains a third of the time in spring and summer, and meat two hours old got dry before it went off 16 times in 100 in spring, 25 in summer, 5 in autumn and 94 in winter. At twelve it is 96, 90, 90 and 100 (§5, point 8). And there is a **third reading**, the weather script's own wake, every two game hours: a reading knows a piece's age and not the age it had when it got dry, so that rain which fell after counted against it, and a rack hung before a night's sleep in summer was dry in time and rotten in the morning. The wake was there; no script and no ticker is added. Hours past dry are taken off the age. *Rejected then:* eight hours — the weather hardly matters; a slower rot on the rack — two knobs for one job; a history of the weather to reckon back in — exact, and much code for two game hours.
- **FOD6 — A fire is an object; a roast is an ordinary recipe.** `Fire`, one to a room, not to be taken, with `burns_until` in absolute game seconds and its state worked out at a reading (Cooking CP1, CQ1). `build fire` is a small command of its own: two `wood`, a flint carried and not used up, no roll (CQ7), and refused outdoors in rain or snow; a cold fire in the room is lit again by the same command. Each `wood` is two game hours, `feed fire` adds, the cap is twelve (CQ8). An outdoor fire read in rain or snow goes out and stays out (CP3) — a shower that comes and goes between two readings is missed, which is accepted and written down. The room shows one line by what is left, and a fire cold for six hours has `is_expired` and goes by FOD4's sweep. **Roasting is three recipes run by `craft`** in a new discipline, `cooking`: one portion an act, the meats tagged, a `pre_craft` that asks for a lit fire in the room and refuses meat that is off, and an act broken off with the meat untouched if the fire goes out. A roast is born at the share of its life its meat had used, so turning meat makes a turning roast (CP6's last line). `shelf_life` 72 and restore 30, fixed. *Rejected:* the fire as a recipe — `craft` puts what it makes in the hands (`typeclasses/characters.py:2874`); a roll to light it — Survival is no skill here, and `hunting` or `craft` would be borrowed; Cooking's batch, `cook rabbit` for all that the fire holds — a recipe uses up a fixed list of tags, and N portions would be a second way to make things beside `craft`, which already gives the timed act, the interruption, the mastery and the line (the word `cook` and a fire's capacity are OQ-FO11); a freshness term in the roll and quality in the restore — slice 2. **Amended 2026-12-23 (FO-T10's STOPP 0, OQ-FO13; Adam, as recommended):** the rain puts a fire out **when it begins**. Both writers of the weather, the script's wake and the admin's `weather`, read the outdoor fires after the weather's own line, and the room is told. With a reading alone it was the looking that put a fire out: one fed to the cap in spring was alight at its twelfth hour 9 times in 100 for whoever sat by it, and 67 in 100 for whoever came only then (§5, point 9). A reading still does it, for a fire the turn missed. The cap and the wood stand. *Rejected then:* a reading alone; a lower cap outdoors — a rule more, for what a player can choose not to lay on; rain that only shortens a fire — against CP3. **Amended 2026-12-24 (FO-T11's STOPP 0; Adam, as recommended):** `craft <roast>` may be typed with no *from*, and then takes the oldest portion that is not off, chosen again when the act ends, as `eat` takes one (FOD4). A carcass gives two portions or more, and a name in *from* that matches two is refused as ambiguous (§5, point 10). *Rejected then:* *from* alone; every recipe choosing among alike materials — a task of its own (BACKLOG *A craft asks which of several identical materials*).
- **FOD7 — What the slice writes for the eye: every new text is read against Tone Guide §5.** The stage lines, the turning and refusal lines, the room's and the bearer's lines, the rack's and the fire's descriptions and states, and seven prototypes. The words in §3's tables are proposals that each task's STOPP 0 confirms; none carries a number or a percentage (`docs/PolishedWorld_Tone_Guide.md:153`).
- **FOD8 — Fourteen tasks, one branch, one merge, and a task for the box.** FO-T1–FO-T11 on `feature/food`, each one commit; FO-T12 the suite, the mutants, the protocol and the merge; FO-T13 the box; FO-T14 the documents on `main`. The order is a line. The chat may be cut after FO-T6, FO-T9 and FO-T11; the branch stays unmerged until FO-T12, since FOC1 alone on `main` is the sink without its recipe. *Rejected:* a merge per component, for that reason; FO-T1 and FO-T2 as one — `place()` changes what the corpse's tests read and is its own commit to point at; no box task, as the clock had none — this slice changes data that lives on the box, food with no record and a counters dict of two keys, and the roe deer's RD-T4 showed what that reading is worth; the fire before the rack — the cut would fall on the wrong side of the condition.

---

## 3. The numbers and the words (starting values, FOD2–FOD7)

**Food.** `shelf_life` is the hours a food is fresh; it is turning to 2×, off to 3×, and ended past that. Effective game hours; at the neutral rate a game day is six real hours.

| Food | `shelf_life` | turning from | off from | ended at | restore |
|---|---|---|---|---|---|
| raw rabbit, raw wolf, raw venison | 24 | 24 | 48 | 72 | 15 (as today) |
| berries | 48 | 48 | 96 | 144 | 10 (as today) |
| roast rabbit, roast wolf, roast venison | 72 | 72 | 144 | 216 | 30 |
| dried rabbit, dried wolf, dried venison | 672 | 672 | 1,344 | 2,016 | 20 |
| `Food`, the class's default | 24 | 24 | 48 | 72 | 20 (as today) |

672 hours is a game month, a real week (`server/conf/settings.py:55–63`); Cooking CQ2 asks that a kept food outlast a trade between two players who log in on different days.

**Stage lines** (proposals; *FO-T2, Adam, 2026-12-21: the meat's fresh line is* The flesh is firm. *— the wolf's description already has a rank smell — and the class's default is* It looks fresh. / It has begun to turn. / It has gone off.). Meat: *It smells clean.* — *It has begun to turn; the smell is sweetish.* — *It has gone off and stinks.* Berries: *They are plump and firm.* — *They are soft and bruised.* — *They have gone to mould.* Dried meat (FO-T9): *It is hard and dry.* — *It has gone soft and smells stale.* — *It is furred with mould.* The roasts (FO-T11): *It smells of smoke and fat.* — *The fat has gone dull, and it smells stale.* — *It has gone off and stinks.*

**`eat`.** Turning: the food's own `consume_message`, then *It has begun to turn, and sits badly.*; half the restore, rounded down. Off: *It stinks. You would be sick.*; nothing eaten, nothing deleted.

**The place** (`decay.place()` after FO-T1):

| Where the thing is | Counter | Factor |
|---|---|---|
| in a room, indoors | sheltered | 1, or 0.25 in a cellar (as today) |
| in a room, outdoors | exposed | 1, or 0.25 in a cellar (as today) |
| in no room | exposed | 1 (as today, OQ-DK2) |
| carried by a character with a player | sheltered | 1 |
| carried by a statue | sheltered | 0 |

**Drying.** The `drying` counter's rate is the exposed rate × 1 in `clear`, × 0.5 in `foggy`, × 0 in `raining` and `snowing` (`world/weather.py:23`). A piece needs **12** hours on it (24 until Rev 3; FOD5 as amended): at the median three real hours in summer, six in spring, seven and a half in autumn and twelve in winter. A weather with no row dries nothing. A rack holds six pieces, whole portions and not ENC. The rack itself: four `stick` and two `twine`, 20 seconds, floor 0, no tool, nothing to learn, ENC 2 (OQ-FO8).

**Fire.** Two `wood` to build; two game hours a piece; a cap of twelve, and a piece that would not all fit is refused and not spent; cold for six, and it is swept. States, as its name in the room (FO-T10): *a blazing fire* with more than two hours left, *a fire burning low* to half an hour, *a bed of embers* below that, which still counts as lit, and *a patch of cold ash*. Refusal outdoors in rain or snow: *The wood will not catch in this rain.* (*snow*). As the weather turns: *The rain beats down on the fire and puts it out.*, *The snow smothers the fire.*

**A roast's birth.** `used_out = used_in × shelf_out / shelf_in`: meat at 30 of 24 hours gives a roast at 90 of 72.

**The roasts** (FO-T11). 20 seconds, floor 0, no tool, nothing to learn. Every tier gives a roast worth the same, so each tier's line may say that it looks bad and never that it feeds less: *You turn it at just the right moments. The … is browned evenly all over.* — *You turn it over the fire until the … is done.* — *The … is charred on one side, but it is cooked through.* — *It drops in the ashes and you fish it out. The … is gritty, but it will fill you.* Refusals: *You need a fire here to roast meat over.*, *The fire here is cold. The meat is as raw as it was.*, *It stinks. No fire will mend it.*

---

## 4. Verified source anchors (read 2026-12-21, `main` at `f8f6c30`, tree `b79b5e3`)

Cooking §17 was read at `6c07785`, before the clock, the wolf and the roe deer. The rows this slice reads, as they stand now. Each task reads its own again at its STOPP 0 (live source wins).

| Need | Where, at `f8f6c30` |
|---|---|
| The clock's tables and names | `SEASON_RATES`, `world/decay.py:76`; `WEATHER_RATES` `:77`; `COUNTERS` `:82`; `COUNTERS_ATTR` `:85`; `COLD_STORAGE_FACTOR` `:94` |
| The clock's writer and reads | `fastest_rate` `:99`; `rates` `:109`; `advance` `:127`; `counter` `:150` |
| The place and the record | `room_of` `:163`; `place` `:176`; `rate_at` `:189`; `start` `:198`; `age` `:203`; `settle` `:210`; `age_by` `:215`; `_write` `:220`; `_seed` `:243` |
| The weather script | `WeatherScript`, `typeclasses/scripts.py:115`; `set_weather` `:146`, its `advance` `:157`; `at_repeat` `:161`, its `advance` `:167` |
| The weathers | `WEATHER_STATES`, `world/weather.py:23` |
| Food | `Food(Object)`, `typeclasses/consumables.py:20`; `restore_amount` `:24`; `consume_message` `:26` |
| The four foods | `berries`, `world/prototypes.py:95`; `rabbit_meat` `:1174`; `wolf_meat` `:1194`; `deer_meat` `:1212` |
| The rack's and the fire's materials | `stick`, `world/prototypes.py:204`; `twine` `:249`; `flint` `:329`; `wood` `:385` |
| `eat` | `CmdEat`, `commands/consumption_commands.py:21`; the search `:40`; the `Food` test `:44`; the full gauge `:54–55`; the restore `:60`; the delete `:65`; the `consume` line `:69` |
| Harvest | the decay gate, `commands/hunting_commands.py:369`; the spawn `:405`; into the hands `:419`; the listing `:506` |
| The templates' gates | meat at `STALE`, `world/harvest_templates.py:72`, `:103`, `:131` |
| The corpse on the clock | `_DECAY_THRESHOLDS_HOURS`, `typeclasses/corpse.py:52`; `at_object_creation` `:87`; `at_post_move` `:110`; `_adopted` `:135`; `_elapsed_game_hours` `:168`; `decay_stage` `:182`; `is_expired` `:199`; `crumble` `:212`; `return_appearance` `:301` |
| The death contract's two numbers | `_PLAYER_EXPIRY_HOURS = 288`, `typeclasses/corpse.py:338`; `_PLAYER_GRACE_HOURS = 72` `:352` |
| The sweep | `Room.at_object_receive`, `typeclasses/rooms.py:521`; its call `:562`; `sweep_expired_corpses` `:593`; the sweeper's call, `typeclasses/npcs.py:129` |
| The sweep's every hit | `typeclasses/rooms.py` 3, `typeclasses/npcs.py` 2, `tests/test_corpse_expiry.py` 5, `tests/test_sweeper.py` 3: thirteen |
| The statue | `at_post_unpuppet`, `typeclasses/characters.py:608`; `turn_to_stone` `:634`; `at_post_puppet` `:668`; `is_statue` `:1118` |
| Into the hands | `receive_or_set_down`, `typeclasses/characters.py:2874` |
| Containers | `Container(ContribContainer)`, `typeclasses/containers.py:32`; `ObjectParent.at_pre_put_in`, `typeclasses/objects.py:111` |
| The pack's commands | `CmdInventory`, `commands/inventory_commands.py:108`; `CmdGet` `:179`; `CmdPut` `:288`; `CmdDrop` `:467`; `CmdGive` `:541` |
| Recipes | `discipline`, `world/crafting_base.py:119`; `pre_craft` `:317`; `TwineRecipe`, `world/recipes.py:128`; `DISCIPLINES`, `world/recipe_mastery.py:81`, `woodwork` `:86` |
| `craft` | `CmdCraftGated`, `commands/crafting_commands.py:174`; its usage, *craft \<recipe\> from \<ingredient\>, …* `:179` |
| Timed acts | `start`, `world/timed_actions.py:127`; `claim` `:235`; `interrupt` `:267` |
| Shelter | `is_indoor`, `world/thermal.py:68` |
| The log | `crumble` in `KINDS`, `world/activity_log.py:70`; `RESERVED` `:79` — `stage` is not in it |
| The trade's assignment | named at `world/barter.py:719` (Decay DKP15) |

---

## 5. What was run

In the cloud sandbox, 2026-12-21, Evennia 6.1.0 (Django 6.0.11), a fresh clone at `f8f6c30`; one throwaway test module that printed what it found and was deleted after, the tree clean again. Nothing was run on the box or on the home machine, and a figure from the sandbox is not promised for the box (lesson 840).

1. **The baseline.** `tests.test_decay`, `tests.test_corpse_clock`, `tests.test_corpse_expiry`, `tests.test_sweeper`, `tests.test_harvest_guard` and `tests.test_full_gauges`: 99 tests, OK. They are the net FOC1 is built against.
2. **A carrier's walk runs no hook on what it carries.** A `Food` in a character's hands, `Food.at_post_move` counted: the character's `move_to` to another room, 0 calls; the food's own `move_to`, 1. This is FOD2's finding.
3. **A spawned food is born nowhere.** `spawn("rabbit_meat")`: `at_object_creation` runs with `location` None, and `at_post_move` is not called at the spawn. So a record started at creation reads *exposed* at factor 1 until the move to the hands settles it — and `harvest` writes the body's age between the two (FOD3).
4. **A food in a container in a pack is reached.** `decay.room_of` gives the carrier's room; `decay.place` gives `('exposed', 1.0)` in an outdoor room today — the row FO-T1 changes.
5. **A third counter is not there.** `decay.counter("drying")` on a script seeded with two: `KeyError: 'drying'`. FO-T7 reads a missing counter as 0 and a missing rate as 0 too (*the rate now* until Rev 3), so that the box needs nothing run on it.
6. **Two alike are asked about.** `eat twin` with two `Food` of one key: *More than one match for 'twin' (please narrow target)*, a list of two. The roe deer's finding, and FOD4's first point.
7. **A character with no session reads as a statue.** `is_statue` is False with a session and True without.
8. **Drying against the weather the game rolls** (2026-12-23, FO-T9's STOPP 0). A simulation of 20,000 pieces a row, in steps of two game hours, each with a weather drawn evenly from `SEASON_ALLOWED_WEATHER` and the rates of `world/decay.py`; the share that gets dry before it goes off, by the hours needed and by the piece's age when it is hung, with the racks read at every wake:

| Needed | Hung at 2 h: spring, summer, autumn, winter | Hung at 12 h: spring, summer, autumn, winter |
|---|---|---|
| 24 | 16, 25, 5, 94 % | 1, 6, 0, 9 % |
| 16 | 80, 73, 62, 100 % | 44, 45, 25, 99 % |
| **12** | **96, 90, 90, 100 %** | **81, 74, 66, 100 %** |
| 8 | 99, 97, 99, 100 % | 97, 92, 94, 100 % |

   With twelve hours needed, no reading at the wake and the age taken as it is read, a rack in summer first looked at after eight real hours has no dried piece at all, and one in spring 91 in 100; with the hours past dry taken off, 16 and 91. A model and not the game: nothing was measured on a running world.
9. **The outdoor fire against the weather the game rolls** (2026-12-23, FO-T10's STOPP 0). A simulation of 60,000 fires a row on the game's own `roll_weather`, each lit in dry weather at an even moment between two rolls; the share that burns to its end, and the share that is alight at its end if no one looked before then and only a look puts it out:

| Fire | Burns out by itself: spring, autumn, winter | Alight at its end, first looked at then: spring, autumn, winter |
|---|---|---|
| 1 h | 83, 75, 84 % | 83, 75, 84 % |
| 4 h, two `wood` | 45, 25, 45 % | 67, 50, 67 % |
| 12 h, the cap | 9, 2, 9 % | 67, 50, 67 % |

   Summer rolls among spring's three weathers. The sixth length laid on outdoors in spring gives thirteen game minutes in the mean, so the cap is there for a fire under a roof. A model and not the game.
10. **Two alike pieces and `craft … from`** (2026-12-24, FO-T11's STOPP 0). With two portions of rabbit carried, `craft … from raw rabbit meat` answers *More than one match*, and `from meat` lists the venison beside them; the `N-` form names one and does not tell which is older. The harvest templates give two portions of a rabbit, five of a wolf and four of a roe deer.

---

## 6. Dependency graph

```
FO-T1  the holder's place
  └── FO-T2  Food on the clock
        └── FO-T3  the statue
              └── FO-T4  the body's age
                    └── FO-T5  eat
                          └── FO-T6  the sweep and the pack        ← a cut
                                └── FO-T7  the drying counter
                                      ├── FO-T7b  a container that moves (added)
                                      └── FO-T8  the rack
                                            └── FO-T9  dried      ← a cut
                                                  └── FO-T10  the fire
                                                        └── FO-T11  the roasts   ← a cut
                                                              └── FO-T12  suite, mutants, protocol, merge
                                                                    └── FO-T13  the box
                                                                          └── FO-T14  the documents
```

Every code task's targeted run is its own test file with `tests.test_decay`, `tests.test_corpse_clock` and the neighbours it names; the whole suite runs once, at FO-T12 (the test-suite policy of 2026-10-30).

---

## 7. Component FOC1 — The clock on the food

### Task FO-T1 — The holder's place
- **Goal:** a thing carried reads the sheltered counter, at factor 0 when its carrier is a statue, and a pack can be settled in one call (FOD2, FOD3).
- **Dependencies:** none.
- **Approach:** `world/decay.py`: the walk out to the room also answers whether it passed a character, and which; `place()` gains the two carried rows of §3's table, read from `is_statue`; `settle_carried(char)` settles every object with a record in `char`'s contents, containers included, bounded as `room_of` is (`_MAX_DEPTH`), and settles nothing that has none. The module's docstring names the holder's term and what it does to *a thing carried indoors*. No typeclass is touched and nothing calls `settle_carried` yet.
- **Testing:** `tests/test_decay.py`, new classes: a thing carried outdoors in rain ages at the season's rate alone; carried by a statue it does not age; given a carrier that turns to stone and back, with a settle at each, the age never falls and the span as stone adds nothing; `settle_carried` reaches a thing in a container in the pack and leaves a thing with no record alone; a corpse's place is unchanged (`tests.test_corpse_clock` green, unedited).
- **Red before green:** `decay.settle_carried` does not exist; the carried-in-rain class reads the exposed rate.
- **Mutations (FOM1–FOM4):** the carried row reads the exposed counter; the statue's factor is 1; `settle_carried` stops at the first level; `settle_carried` raises on a thing with no record.
- **In-game check:** none of its own — nothing reads it until FO-T2.
- **Commit:** `feat(decay): what is carried has a place of its own (FOD2, FOD3)`
- **Shipped (Rev 2):** `fcee195` on `feature/food`, tree `b9b8825`, parent `4a90321`; the branch made at `4a90321` with `--no-track`. **The choices at STOPP 0** (Adam, 2026-12-21, each as recommended): OQ-FO1, the walk asks `is_body()` of each location and never its class, so `world/decay.py` imports no typeclass, and a creature that carries is a holder at factor 1 (none carries today: no `move_to` or `location =` into one), pinned by a test; `TestThePlace`'s carried test, the one expected value the row changed among 867 tests in 31 modules (a throwaway prototype, lesson 183), re-aimed at a chest in the cellar so that DKM9 still has a test, its name followed in `tools/mutants/dk_t2.toml`; the board's food card moved to *In progress* on `main` with FO-T1 (`a54a90c`). `settle_carried` returns its count, and a location with no `is_body` carries nothing. FOM1–FOM4 killed, 7, 2, 1, 2 as predicted.

### Task FO-T2 — Food on the clock
- **Goal:** every `Food` has a record, a stage read in words, and an end (FOD2, FOD4).
- **Dependencies:** FO-T1.
- **Approach:** `typeclasses/consumables.py`: `shelf_life` and `stage_lines` as AttributeProperties beside the two that are there; `at_object_creation` starts the record and `at_post_move` adopts and settles, each in a `try` that logs (the corpse's two hooks are the shape); `_adopted()`, with no hours used; `age_hours`, `stage` (0–2) and `is_expired`, each adopting first; `return_appearance` appends the stage's line; `crumble()` — `pk` first, the `crumble` line with `stage` and where it lay, then `delete()`, and no line to anyone yet (FO-T6 writes them). `world/prototypes.py`: `shelf_life` and `stage_lines` on the four foods. The class's docstring and the module's say what a food is now.
- **Testing:** `tests/test_food_clock.py`, new, the game's clock pinned as `tests/test_decay.py` pins it and every age moved with `decay.age_by`: a food made in a pack is fresh; the three stages at their bounds, one hour each side; `look` shows the line of its stage and no number; a food with no record is adopted fresh at its first reading and only once; a food dropped in a cellar ages at a quarter; `crumble()` twice ends it once; a fault in `decay.start` leaves a food that can still be made and read. The four prototypes' numbers are transcribed in the test, not imported.
- **Red before green:** `Food` has no `stage`.
- **Mutations (FOM5–FOM10):** the adoption gives hours used; `at_post_move` does not settle; the turning bound at 3×; `is_expired` at 2×; `crumble()` without the `pk` check; berries with the meat's `shelf_life`.
- **In-game check:** `@spawn rabbit_meat`, `look meat`; `@py` with `decay.age_by` past 24 and past 48, a `look` after each.
- **Commit:** `feat(food): a record, three stages and an end on every Food (FOD2)`
- **Shipped (Rev 2):** `1104911`, tree `87640ab`, parent `fcee195`. **STOPP 0:** OQ-FO3, the trade's raw assignment left, since both packs read sheltered at 1 after FO-T1 and the frozen record is right, written in `at_post_move`'s docstring; one set of lines for the three meats (§3); *still cool to the touch* struck from the rabbit's description; the `crumble` line's fields `stage` and `in_room` (the outermost room: the reserved `room` names the pack), with no new kind. Found: `tests/test_activity_log.py`'s `SITES` census gained `typeclasses/consumables.py: 1`, the one expected value changed among 1681 tests in 56 modules, and not predicted at STOPP 0. FOM5–FOM10 killed, 2, 2, 2, 1, 1, 1 as predicted. Testing Reference's `crumble` row names the corpse alone (FO-T14).

### Task FO-T3 — The statue
- **Goal:** what a logged-out character carries does not age, and ages again from the moment its player is back (FOD3; Decay DKP6).
- **Dependencies:** FO-T2.
- **Approach:** `typeclasses/characters.py`: `turn_to_stone` and `at_post_puppet` call `decay.settle_carried(self)`, each in a `try` that logs — a fault in the clock must stop neither a log-out nor a log-in. The call's place in each is OQ-FO2. The two docstrings say so, and `turn_to_stone`'s *nothing is stamped here* is read against it: a settle is not a stamp of time away.
- **Testing:** `tests/test_food_statue.py`, new: a food carried through an unpuppet, a span and a puppet has the age it left with; a food on the floor beside the statue has aged; a food given to a statue (`CmdGive`, lesson 224) does not age from the gift on; a body a wound holds ages its food until it turns to stone; a food in a player's corpse ages at the room's pace; `tests.test_names_statue_body` green, unedited.
- **Red before green:** the food carried through the span has aged.
- **Mutations (FOM11–FOM13):** `turn_to_stone` does not settle; `at_post_puppet` does not settle; the settle in `at_post_unpuppet` before the wound's hold is asked.
- **In-game check:** with a second account: a food aged to one hour short of turning, log out, wait, log in, `look` — fresh; the same food dropped first — turning.
- **Commit:** `feat(food): stone does not rot (FOD3, DKP6)`
- **Shipped (Rev 2):** `d5bcf90`, tree `20bdf07`, parent `1104911`. **STOPP 0:** OQ-FO2, the settle first in `turn_to_stone` and in `at_post_puppet`, each in its own `try`; `is_statue` reads True on all three roads (the unpuppet has no session and has asked the hold; `_stone_if_released` asks the same two things; a death has emptied the pack). **Found:** `at_character_death` moves the pack into the body with `move_hooks=False` (`typeclasses/characters.py:2362`), so food in a player's body kept the pack's place, against FOD3; one `settle_carried(corpse)` after the move loop, killed by its own mutant, numbered FOM51 at FO-T4. No expected value changed among 1184 tests in 37 modules; `test_names_statue_body` unedited. FOM11–FOM13 killed, 2, 1, 1 as predicted. In the game the pack held its age through 27 real minutes as a statue, and a food on the floor beside it aged 1.77 hours in ten.

### Task FO-T4 — The body's age
- **Goal:** meat is born as old as the body it is cut from (FOD3; Cooking E3).
- **Dependencies:** FO-T2.
- **Approach:** `typeclasses/corpse.py`: a public reader of the body's age on the clock, over `_elapsed_game_hours`. `commands/hunting_commands.py`: after the spawn loop and before `receive_or_set_down`, every spawned object that is a `Food` is started with the body's age, read once, before the loop; a fault there takes the spawn-failure road that is already written (`:406–414`). Step 8's comment and the three meat prototypes' comments say where the age comes from.
- **Testing:** `tests/test_food_inheritance.py`, new: meat from a body aged 0, 30 and 47 hours is fresh, turning, and an hour from off; a hide and a bone from the same body have no record; a critical's extra portions all carry the age; meat set down past the ceiling carries it too; `tests.test_harvest_guard` green, unedited.
- **Red before green:** meat from a body aged 30 hours is fresh.
- **Mutations (FOM14–FOM16):** `used` dropped at the start; the age read from `death_time`; the start after the move to the hands (the record's place is then the pack's, and the age the same — the mutant that shows whether a test reads the place).
- **In-game check:** kill a rabbit, `@py` the body's age by 30 with `decay.age_by`, `harvest meat`, `look meat` — turning.
- **Commit:** `feat(food): meat is as old as its body (FOD3, E3)`
- **Shipped (Rev 2):** `87320cd`, tree `f1f4412`, parent `d5bcf90`. **STOPP 0:** the reader named `age_hours`, as `Food`'s is, read once inside the spawn's `try` so that a fault takes the refund road; `Food` known by its path (`_FOOD`). FOM16 is *every part started* in place of *the start after the move*, which gives the same record and which no test can tell from the code; FO-T3's death mutant renumbered FOM51, since FOM14–FOM16 are this task's. The gate (`max_stage: STALE`, under 48 hours) and raw meat's *off* at 48 meet, so meat is never born off. No expected value changed among 1068 tests in 40 modules; `test_harvest_guard` unedited. FOM14–FOM16 killed, 4, 4, 1 as predicted.

### Task FO-T5 — `eat` reads the food
- **Goal:** `eat` takes the oldest good portion, gives half for a turning one and refuses one that is off (FOD4; Cooking CP14).
- **Dependencies:** FO-T2.
- **Approach:** `commands/consumption_commands.py`: the search asked quietly; when every match is a `Food` of one key, the choice is the oldest whose stage is not off, or the refusal when all are; any other set of several goes to the game's multimatch as today. The four pack commands take one of identical things by searching stacked (`commands/inventory_commands.py:238`); `eat` cannot, since its portions are alike in name and unlike in age. A food past its end is crumbled and the eater told (the line is FO-T6's). The refusal comes before the full-gauge test or after it: OQ-FO4. The `consume` line gains `stage`; `delta` stays what the gauge gained. `help eat` says the three things.
- **Testing:** `tests/test_eat_stage.py`, new: three alike of three ages, and the turning one is eaten before the fresh; three alike, all off, and none is eaten or deleted; rabbit and venison under `meat` are asked about; a turning portion gives 7 of 15 and both lines; the `consume` line's `stage` and `delta`; `tests.test_full_gauges` and `tests.test_activity_sites` green — a `Food` made by a test has a record, by FO-T2.
- **Red before green:** `eat` with two alike answers *More than one match*.
- **Mutations (FOM17–FOM20):** the freshest chosen; off food eaten; the half rounded up; `stage` missing from the line.
- **In-game check:** `inventory` first (lesson 71); three portions aged apart, `eat meat` three times, the order read from the lines.
- **Commit:** `feat(eat): the oldest good portion, half for turning, none for off (FOD4, CP14)`
- **Shipped (Rev 2):** `6015654`, tree `46db98e`, parent `87320cd`. **STOPP 0:** OQ-FO4 (a), the food read before the gauge, so an off food is refused to a full eater for what it is; (b) a piece past its end ended at the reading with *There is nothing left of {name} but rot.* (`Food.END_LINE`), once for all the alike pieces ended; the search asked quietly and, for no match or unlike things, again aloud for the game's own list. No expected value changed among 594 tests in 20 modules. FOM17–FOM20 killed, 1, 3, 3, 1 as predicted. In the game the protocol was run as `eat 1-venison`, which names a portion and so passes the choice by: the log's two `consume` lines read *fresh*, then *turning*. The plain `eat venison` was run in the sandbox with a real `get` (turning, fresh, refused) and is the first step of FO-T6's in-game check. BACKLOG's *`eat` asks which of several identical portions* is answered; the entry is closed at FO-T14.

### Task FO-T6 — The sweep and the pack
- **Goal:** one sweep ends whatever is past its end, and a bearer is told once of what turns or rots in the pack (FOD4; Decay DKP13, DKP14).
- **Dependencies:** FO-T5.
- **Approach:** `typeclasses/rooms.py`: `sweep_expired_corpses` becomes `sweep_expired` — whatever in the room has `is_expired` and `crumble()`, re-checked as today (`pk`, location, expiry); the food it ends is gathered into one room line; the receipt it returns is OQ-FO5. `typeclasses/npcs.py` and the two test files follow: thirteen hits, and `grep` gives none for the old name after. `typeclasses/consumables.py`: `crumble()` tells the bearer alone when it is carried; a field for the stage last told. `commands/inventory_commands.py`: `inventory` ends what is past its end in the pack and tells once of what has turned, before the list. The sweeper's and the room's docstrings name the new reach.
- **Testing:** `tests/test_food_sweep.py`, new: a puppeted arrival ends ten berries with one line; a creature's arrival ends none; a corpse and a food in one room both go, and the corpse's line is its own; `inventory` tells of a turning once and not twice; the room hears nothing of a pack; a food in a chest on the floor is not ended by the sweep (OQ-FO6, pinned). `tests.test_corpse_expiry` and `tests.test_sweeper` green after the rename and nothing else.
- **Red before green:** `Room.sweep_expired` does not exist.
- **Mutations (FOM21–FOM25):** the sweep takes corpses alone; a line for each food; the bearer's line sent to the room; the told-once field never written; the sweep run for an arrival with no account.
- **In-game check:** drop three berries, `@py` them past 144 with `decay.age_by`, walk out and in.
- **Commit:** `feat(decay): one sweep for whatever has ended; the pack read at inventory (FOD4, E7)`
- **Shipped (Rev 2):** `4859c2a`, tree `965ee92`, parent `6015654`. **STOPP 0:** OQ-FO5, `sweep_expired` returns an int of everything ended, corpses and food, and the room's line is *What food lay here has rotted away.* with no names; `crumble(tell=True)` tells a carried food's bearer alone, and the readers that end several at once (`eat`, `inventory`, the sweep) end quietly and say one line; FOD4's `look` built here, as a look ends a player's body; OQ-FO6 pinned by a test. `read_pack` reads containers in the pack too, and tells a stage once (`stage_told`) in one line per stage with the names listed. The old name stood on 13 lines in four files (15 occurrences). No expected value changed among 757 tests in 27 modules; `test_corpse_expiry` and `test_sweeper` changed in the name alone. FOM21–FOM25 killed; FOM25 was predicted 1 and is 3, since `create_object` into the field is an arrival. The sweeper's stored `Script.desc` still says corpses: it is written at creation.

---

## 8. Component FOC2 — The drying rack

### Task FO-T7 — The drying counter
- **Goal:** the weather script keeps a third counter that goes forward only in drying weather, on a database that has two (FOD5).
- **Dependencies:** FO-T6.
- **Approach:** `world/decay.py`: `DRYING` in `COUNTERS`; its rate in `rates()` from a small table by weather (§3); `advance()` and `counter()` read a counter that is missing as 0 and a frozen rate that is missing as the rate now, and `advance()` writes all three. `fastest_rate()` is not touched — the death contract's bound is the two tables'. `place()` never answers `DRYING`: no record reads it. `WeatherScript`'s docstring names the counter.
- **Testing:** `tests/test_decay.py`, new classes: a hundred hours of each weather in each season; a script seeded with two counters reads the third as 0 and loses nothing of the two at the next `advance()`; the counter never falls when the weather turns; `tests.test_death_contract` green, unedited.
- **Red before green:** `decay.counter("drying")` raises `KeyError` (§5, point 5).
- **Mutations (FOM26–FOM29):** the rain's rate not 0; the fog's rate 1; the season left out; the missing counter raised on.
- **In-game check:** `weather clear`, wait, `weather raining`, wait; `@py` prints the three counters before and after each.
- **Commit:** `feat(decay): a drying counter that stands still in rain (FOD5)`
- **Shipped (Rev 3):** `7a7848a`, tree `6159745`, parent `4859c2a`. **STOPP 0:** a missing frozen rate is 0 and not the rate now. `set_weather` writes the new weather before it calls `advance()`, so the rate now is the new weather's: on a script with two counters, two clear summer hours read 4, and 0 once the rain began, against this task's own test. The cost is that drying on an old database starts at the next wake, once. The table names all four weathers and a test holds it to `WEATHER_STATES`; one with no row dries nothing. 304 tests in 36 modules go through the clock, found by a tap on it in a run and not by name; no expected value changed among the 1055 tests of those modules, `test_death_contract` unedited. FOM26–FOM29 killed, 2, 2, 3, 2, and three of its own, FOM52–FOM54, 2, 1, 2, all as predicted. FO-T6's in-game check was run with this one, its berries' step corrected: the prototype's key is `handful of berries`.

### Task FO-T7b — A container that moves (added at FO-T8's STOPP 0)
- **Goal:** what lies in a container keeps the clock of the place it is in when the container is moved.
- **Dependencies:** FO-T3 (`settle_carried`).
- **Found:** probing the rack. Evennia runs no hook on what lies in a container that moves (§5, point 2, says it of a carrier's walk), so food in a sack kept the place the sack had left: a sack of meat set down in a cellar rotted on at the open's pace, and meat laid in a sack in a cellar kept four times as long after the sack was carried out.
- **Approach:** `Container.at_post_move` calls `decay.settle_carried(self)`, in a `try` that logs.
- **Commit:** `fix(decay): a container settles what it holds when it moves (FO-T7b)`
- **Shipped (Rev 3):** `da0922c`, tree `f27c56b`, parent `7a7848a`. Four tests in `tests/test_food_clock.py`, all four red before. No expected value changed among 291 tests in eleven modules. FOM55 killed, 4 as predicted.

### Task FO-T8 — The rack
- **Goal:** a player can make a drying rack, stand it outdoors and hang fresh meat on it (FOD5; Cooking CP11).
- **Dependencies:** FO-T7.
- **Approach:** `typeclasses/` (the module is OQ-FO7): `DryingRack(Container)` — refuses a put when it is carried or indoors, when the thing has no dried form, when it is not fresh, and at a seventh piece; stamps the hung piece with the `drying` counter now and who hung it; refuses to be taken up while anything hangs. `world/prototypes.py`: `drying_rack`. `world/recipes.py`: `DryingRackRecipe` in `woodwork`; its count of sticks and twine, its duration and its floor are OQ-FO8. Each refusal says why in a line of its own (Adam's stance on lines that explain an outcome).
- **Testing:** `tests/test_drying_rack.py`, new: the craft at each tier; a put outdoors, indoors, carried, of a turning piece, of berries, of a seventh; a `get` of the rack loaded and empty; a piece taken back before it is done is the raw meat it was, with the age it has now; `put` and `get … from` run as commands, since their locks and hooks are the contrib's (`.call()` runs no lock).
- **Red before green:** `craft drying rack` knows no such recipe.
- **Mutations (FOM30–FOM34):** the indoor refusal removed; turning meat hung; the cap at seven; a loaded rack taken up; the stamp taken from the exposed counter.
- **In-game check:** `inventory`; craft, `drop rack`, `put meat in rack`, `look rack`, `get rack`.
- **Commit:** `feat(food): a drying rack of sticks and twine (FOD5, CP11)`
- **Shipped (Rev 3):** `216941a`, tree `2732a71`, parent `da0922c`. **STOPP 0:** OQ-FO7, a module of its own, `typeclasses/drying_rack.py`; OQ-FO8, floor 0 and twenty seconds, since food rots for everyone; `put` takes the oldest piece that may hang — a name does not tell an age, and the turning piece on top of the pack was refused with a fresh one under it — by a `put_order` that a container may have, as it may have a `put_line` (*You hang …*); the stamp set when the piece has arrived and taken off when it leaves. `DRIED_FORMS` in `world/prototypes.py` is a tuple of pairs: Evennia reads every dict at that module's level as a prototype, seen by trying one. Two counts of the recipes went from 36 to 37 (`test_min_skill_ladder`, `test_recipe_mastery`); no other expected value changed among 2581 tests in 91 modules. FOM30–FOM34 killed, 1, 2, 1, 1, 1 as predicted; of its own FOM56–FOM60, FOM56 and FOM60 were predicted 2 and are 3, since a test leaves its refused piece in the pack ahead of the next.

### Task FO-T9 — Dried
- **Goal:** a piece that has hung 24 drying hours (twelve, as built) and is not off becomes dried meat at the next reading of the rack (FOD5).
- **Dependencies:** FO-T8.
- **Approach:** `DryingRack`: one method that reads every piece — ended, it crumbles; off, it hangs; done, it is replaced by its dried prototype, started fresh, in the rack — called from the rack's `return_appearance` and before a `get … from` (the hook is OQ-FO9). The raw-to-dried table lives beside the prototypes. `world/prototypes.py`: `dried_rabbit`, `dried_wolf`, `dried_venison`, with §3's numbers. A `craft` line for each piece dried, with who hung it (OQ-FO10). One expression moves a rack's pieces along in a test and in play, as `decay.age_by` does for an age. The ledger's rows for the three meats gain their second sink.
- **Testing:** `tests/test_drying.py`, new: 24 clear hours in spring; 48 of fog; summer, where rot and drying both run double and the piece is done turning; a wet spell that takes a piece past off before it is done, and it is never dried; a piece hung at 20 hours used; two pieces hung a day apart are done a day apart; a dried piece is fresh and keeps a month; the line.
- **Red before green:** a piece hung 24 clear hours is still raw.
- **Mutations (FOM35–FOM39):** an off piece dried; the dried piece born with the raw one's hours; the need read on the exposed counter; the whole rack done when one piece is; the read on `look` alone.
- **In-game check:** hang three, `weather clear`, move the pieces along 24 with the one expression, `look rack`, `get dried from rack`, `look dried`.
- **Commit:** `feat(food): dried meat, made at a reading of the rack (FOD5, CP11)`
- **Shipped (Rev 3):** `6e40bb4`, tree `89b7f55`, parent `216941a`. **STOPP 0:** FOD5 as amended — `NEEDED = 12`, and `read_all()` at the weather script's wake, before the weather turns; hours past dry taken off the age; OQ-FO9, a container's `before_get_from`, asked by `CmdGet` before it searches; OQ-FO10, a `craft` line by who hung it, with `in_room`; the rack's look in place of *You see*: *Still wet*, *Half dry*, *Nearly dry*, *Dry*, *Gone off*, what the weather does, and *Nothing hangs on it.* The wake ends nothing, so that what has rotted away is told to whoever comes: *What hung here has rotted away.*, or *Some of what hung here has rotted away.* when something is left (the second added in the building). `dried meat` is an alias and `meat` and `venison` are not, so `eat venison` takes the raw and saves the dried. The one expression is `drying_rack.dry_by(piece, hours)`. The census of the log's call sites gained a row; no other expected value changed among 2607 tests in 92 modules, `test_death_contract` unedited. FOM35–FOM39 killed, 1, 1, 6, 2, 4, and FOM61–FOM65, 19, 1, 3, 1, 1, all as predicted. The ledger's rows are left to FO-T14, with the rest of the documents.

---

## 9. Component FOC3 — The fire and the roasts

### Task FO-T10 — The fire
- **Goal:** a player can build a fire, feed it, see how much is left of it, and lose it to rain (FOD6; Cooking CP1–CP3).
- **Dependencies:** FO-T9.
- **Approach:** `typeclasses/` (OQ-FO7): `Fire` — `burns_until`, `is_lit` worked out at a reading, the one-way *out* written when an outdoor fire is read in rain or snow, the state's word, `is_expired` six hours cold, `crumble()`; locked against `get`. A command module (OQ-FO7): `build fire` — two `wood` by tag, a flint carried, one fire to a room, a cold one lit again, refused outdoors in rain or snow; `feed fire` — a `wood` adds two hours, up to twelve, in one synchronous write, so that two feeds both count. Each a line to the room. `help` for both. The room's text shows the fire's line where it shows what lies there (OQ-FO12).
- **Testing:** `tests/test_fire.py`, new: built with two and with one; with no flint; a second in the room; in rain outdoors and indoors; fed to the cap and past it; the four words at their bounds; rain at a reading puts it out and clear weather after does not light it; cold for six hours it is swept by FO-T6's sweep; the flint is still carried.
- **Red before green:** `build fire` is no command.
- **Mutations (FOM40–FOM45):** the flint used up; an indoor fire put out by rain; the cap not held; a fire that is out lit by fair weather; two fires in a room; the wood not used up.
- **In-game check:** `inventory`; `build fire`, `look`, `feed fire`, `weather raining`, `look`.
- **Commit:** `feat(fire): a fire of wood, fed and lost to rain (FOD6, CP1-CP3)`
- **Shipped (Rev 4):** `1feec9c`, tree `7e57e2c`, parent `6e40bb4`. **STOPP 0:** OQ-FO13, FOD6 as amended — `fire.read_all()` after the weather's own line, in `WeatherScript.at_repeat` and in the admin's `weather`; OQ-FO7, `typeclasses/fire.py` and `commands/fire_commands.py`; OQ-FO12, the state in the fire's display name, its key `fire` throughout, so that the room's list and the browser's panel follow it with no field of their own; the log, with no new kind — `craft` for a build, `consume` with `verb="feed"` for a feed, and `crumble` for the ash with `put_out_by` and `hours_lost`, so that the alpha can show whether OQ-FO13 was weighed right (a fire lit again tells of its last burning alone); both commands act at once, so that what is asked for and what is spent are one step and two builders cannot make two fires. The tag `wood` stands on one prototype and `flint` on one. A fire that burns down by itself changes its name with no push, so the panel can show the old word until something else happens in the room. The one expression is `fire.burn_by(fire, hours)`. Two censuses gained rows, the log's call sites and the panel's pushes; no other expected value changed in the whole suite, 5441 tests in the sandbox (1 skipped, `PW_TIME_LOOK`'s). 36 of the first 38 tests red before. FOM40–FOM45 killed, 1, 2, 2, 1, 2, 4, and of its own FOM66–FOM72, 1, 1, 1, 2, 1, 1, 1, all as predicted. In the in-game check `get fire` took the fire: a superuser passes every lock, and after `quell` it was refused.

### Task FO-T11 — The roasts
- **Goal:** raw meat is cooked over a lit fire into a roast that restores twice as much and is as far gone as the meat was (FOD6; Cooking CP5, E8).
- **Dependencies:** FO-T10.
- **Approach:** `world/recipe_mastery.py`: `cooking` in `DISCIPLINES`, with its label. `world/prototypes.py`: a tag on each of the three meats, and `roast_rabbit`, `roast_wolf`, `roast_venison`. `world/recipes.py`: three recipes from one base — `pre_craft` asks for a lit fire in the crafter's room and refuses meat that is off, each with its own line; the meat's share of life used is read before the contrib deletes it and written on the roast; the completion asks the fire again, and a fire that has gone out breaks the act off with the meat as it was. Duration and floor are OQ-FO8. The ledger's rows; the three raw prototypes' *it would sit far better cooked* is now true.
- **Testing:** `tests/test_roast.py`, new: each recipe at each tier; no fire, a cold fire, a fire in the next room; off meat; turning meat makes a turning roast, at §3's sum; the fire out before the act ends; a roast eaten gives 30; every recipe names a discipline that is in `DISCIPLINES`; `tests.test_craft_command` and the mastery's tests green.
- **Red before green:** `craft roast rabbit` knows no such recipe.
- **Mutations (FOM46–FOM50):** the fire not asked for; a cold fire accepted; the roast born fresh; off meat cooked; the fire not asked again at the end.
- **In-game check:** `inventory`; `build fire`, `craft roast rabbit from meat`, `look roast`, `eat roast`; then the same with meat aged to turning.
- **Commit:** `feat(cooking): three roasts over a lit fire (FOD6, CP5)`
- **Shipped (Rev 4):** `6a48459`, tree `156be23`, parent `1feec9c`. **STOPP 0:** FOD6 as amended — `choose_inputs`, a hook a recipe may have, asked at the start and again at the end, and `CmdCraftGated.parse`, which takes a recipe alone when it has one; no other recipe has it, and `craft twine` still gets the usage line. OQ-FO8: 20 seconds, floor 0, no tool. **Every roll gives a roast worth 30**, and the roll shows in the line alone: a new character stands near 20 in Craft, and if a failure ate the meat a portion would give six in the mean against the raw one's fifteen, so that roasting would not pay before Craft 50; quality in the restore is slice 2's (CP16). OQ-FO11, neither. The base is `RoastRecipe` in `world/cooking.py` and not in `world/recipes.py`, where the contrib registers every recipe class it finds defined; the fire and the meat are asked for in `pre_craft`, which runs at both ends of the act, so that the fire asked again is no code of its own. The card says what is needed and not carried (`card_needs`). The title is *Cook*. `roast` is an alias and `meat` and `venison` are not. Meat from before the commit bears no tag and cannot be roasted; it rots away. The registry has a row for each meat; the ledger's rows are left to FO-T14. The count of recipes went from 37 to 40 in two tests; no other expected value changed among 2381 tests in 86 modules, chosen by a search in the tests and not by a tap. 27 of 29 tests red before. FOM46–FOM50 killed, 5, 2, 1, 3, 2, and of its own FOM73–FOM77, 1, 1, 1, 5, 3, all as predicted.

---

## 10. Component FOC4 — The close

### Task FO-T12 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is proved whole and merged.
- **Dependencies:** FO-T11.
- **Approach:** the whole suite once on the branch, parallel (`server.test_runner.ForkTestRunner`, `--parallel auto`), on Adam's machine, its count beside a static count of `def test_`; FOM1–FOM50 and what the tasks added, in the sandbox, by index range, each harness seen to kill before it is believed (lesson 70), restored from a backup copy; one in-game protocol at home that walks the slice in order — a hunt, a late harvest, a log-out, a rack through a clear day and a wet one, a fire, a roast, a sweep — with `decay.age_by` and the rack's one expression where a test has them; the activity report read before and after, in every view a new line shows in (lesson 235). Then the PR, a merge commit, and an annotated tag.
- **Commit:** none of its own; the merge.

### Task FO-T13 — The box
- **Goal:** the tag runs on the box, and the data that was there before it reads right.
- **Dependencies:** FO-T12.
- **Approach:** small STOPPs, each command with where it is typed and what it should print. Before the deploy: a count of `Food` on the box and of those with no record, and the weather script's counters. After: the same two readings — every food adopted at its first reading, fresh; three counters, the two old ones not lower. A rack and a fire made on the box by hand. The runbook gains the stanza.
- **Commit:** `docs: the food on a running database` on `main`.

### Task FO-T14 — The documents
- **Goal:** the documents say what was built.
- **Dependencies:** FO-T13.
- **Approach:** this document's *Shipped* lines and status; BACKLOG *Food spoilage* — (1)–(3) and (4)'s first recipe; Cooking Design (E1–E3, E6–E8, CP1–CP3, CP5, CP7–CP9, CP11, CP14 and the questions answered); Decay Design §11, step 2; Storage Design, slice 0; Fishing Design FD3's seam; the System Map; the Source/Sink Ledger; the Testing Reference; the Evennia Reference where a hook was learned; the Lessons register; roadmap, README, `docs/system_designs/HANDOFF.md` and the board. Split into commits at its STOPP 0 if it is too heavy for one, as DK-T5 was.
- **Commit:** `docs: the food's close`

---

## 11. Open questions

Each is a task's STOPP 0, not a lock missing from §2.

- **OQ-FO1** (FO-T1) — How the walk tells a character from a container: `is_body()` (`typeclasses/objects.py:60`), which a creature also answers, or the character's class. And whether a creature that carries is a holder. **Answered (FO-T1, Adam, 2026-12-21):** `is_body()`; a creature that carries is a holder at factor 1.
- **OQ-FO2** (FO-T3) — Where in `turn_to_stone` and `at_post_puppet` the settle stands, and whether `is_statue` already reads True at each of `turn_to_stone`'s three roads — the unpuppet, the wound's hold ending, and a death with no player (`:608`, `world/wounds.py:1076`, `typeclasses/characters.py:2434`). **Answered (FO-T3, Adam, 2026-12-21):** first in each hook, each in its own `try`; True on all three roads, and the death settles the body it fills, since that move runs no hooks.
- **OQ-FO3** (FO-T2) — The trade's raw assignment (`world/barter.py:719`; Decay DKP15, DKQ9): left as the known hole, or both sides' offered food settled when a trade is finished. *Leaning: left, and written down — both parties are logged in and both places are a pack.* **Answered (FO-T2, Adam, 2026-12-21):** left; after FO-T1 both packs read sheltered at 1, so the frozen record is already right.
- **OQ-FO4** (FO-T5) — The order of the refusals in `eat`: *You aren't hungry.* before the food is read, or after. And what `eat` says when the one piece named is past its end. **Answered (FO-T5, Adam, 2026-12-21):** the food first; *There is nothing left of {name} but rot.*, once, and `eat` goes on with the rest.
- **OQ-FO5** (FO-T6) — What `sweep_expired` returns, now that the sweeper's receipt counts more than corpses (`typeclasses/npcs.py:125`), and the room's one line for food. **Answered (FO-T6, Adam, 2026-12-21):** an int of everything ended; *What food lay here has rotted away.*
- **OQ-FO6** (FO-T6) — Food in a container that nobody takes it from: it ages, and ends at its own next reading. Whether a look into the container reads its contents waits for Storage (Decay DKQ8). Pinned by a test so that it is a choice and not an accident. **Pinned (FO-T6):** `test_a_food_in_a_chest_on_the_floor_is_not_swept`.
- **OQ-FO7** (FO-T8, FO-T10) — The modules: `DryingRack` and `Fire` in `typeclasses/consumables.py`, or a module each; `build fire` and `feed fire` in `commands/consumption_commands.py` or a module of their own. **Answered for the rack (FO-T8, Adam, 2026-12-23):** `typeclasses/drying_rack.py`. **For the fire (FO-T10, Adam, 2026-12-23):** `typeclasses/fire.py` and `commands/fire_commands.py`.
- **OQ-FO8** (FO-T8, FO-T11) — The four recipes' durations, floors and counts of materials, read against the rung that follows `craft_duration` (`world/recipes.py:33`) and against Adam's open thought on recipe balance (2026-11-27). **Answered for the rack (FO-T8, Adam, 2026-12-23):** four sticks and two twine, 20 seconds, floor 0, no tool. **For the three roasts (FO-T11, Adam, 2026-12-24):** one portion, 20 seconds, floor 0, no tool.
- **OQ-FO9** (FO-T9) — Which hook a `get … from` gives a container before the search, so that a piece dried at that reading can be named in the same command; and whether a rack dropped in a `GridRoom` lies there over an `evennia xyzgrid spawn`. **Answered (FO-T9, Adam, 2026-12-23):** `before_get_from`, a method a container may have; and it lies there, read in the contrib's source and not tried: a node whose room exists updates that room (`xymap_legend.py`, `MapNode.spawn`).
- **OQ-FO10** (FO-T9) — The dried piece's line: `craft` with the reader as actor and who hung it as a field, and what that does to each view of the activity report (lesson 235). **Answered (FO-T9, Adam, 2026-12-23):** the actor is who hung it, since the weather's wake has no reader, or the rack when no one did; `recipe` is the dried piece's key, so the report counts it among the crafted, and nothing is earned in Craft.
- **OQ-FO11** (FO-T11) — The word `cook` as a second name for the three recipes, and a fire's capacity when several cook at it (Cooking CQ8, CQ11). *Leaning: neither in this slice.* **Answered (FO-T11, Adam, 2026-12-24):** neither. `craft roast rabbit` is short enough, and a portion takes 80 game seconds of a fire that burns four hours.
- **OQ-FO12** (FO-T10) — Where the room shows a fire's state: the fire's own display name, or a line of the room's text (`world/room_text.py`), and what the webclient's room list shows. **Answered (FO-T10, Adam, 2026-12-23):** its display name, which both read.
- **OQ-FO13** (FO-T10; added Rev 3) — The outdoor fire against the weather the game rolls, as §5, point 8, does for the rack. FOD6 puts a fire out when it is *read* in rain or snow; with rain one roll in three in spring and summer, a fire of two pieces, four game hours, meets no rain 44 times in 100, and one fed to the cap of twelve 9 times in 100. FOD6 accepts that a shower between two readings is missed; it also means that looking at a fire is what puts it out. Whether the cap and the wood are worth it outdoors, and whether the wake that reads the racks reads the fires, is that task's STOPP 0. **Answered (FO-T10, Adam, 2026-12-23):** the turn of the weather puts them out, at the wake and by the admin's command, and a reading stays as the net; the cap and the wood stand (FOD6 as amended; §5, point 9).

---

## 12. Handed on

1. **To Fishing's slice 1:** a `Food` born with hours used (`decay.start(obj, used=…)`, as FO-T4 uses it; Fishing FD3), `shelf_life` and `stage_lines` per prototype, the rack's raw-to-dried table, and a fire to bake over.
2. **To Cooking's slice 2:** cold storage's first writer and its walk (Storage DP4; Decay Clock DKD3), quality in the restore (CP16), well fed (CP15), the freshness term in the roll, the word `cook` and a fire's capacity (OQ-FO11).
3. **To Foraging:** off food eaten by force as a source of the flux (RP11), which `eat`'s refusal leaves room for; fresh herbs on the food's clock (RP6).
4. **To Decay's step 3:** the open sky's ×2 with the death contract's two numbers (DKP5; Decay Clock DKD4); the classes, which `settle_carried` and `sweep_expired` already take; the rack and the fire's ash as things that weather.
5. **To Storage and Housing:** a container that remembers what it lost (DKQ8; OQ-FO6); who may take from a rack (Cooking CQ12); a hearth as the same `Fire` in a house's part (Housing BP7).
6. **To *Temperature & exposure* and *Light & darkness*:** a lit fire in a room as a term (Cooking CP4), and smoke to the rooms beside it (CP2).
7. **To BACKLOG:** *Dried berries* and *Sticks as fuel*, two entries added with this document (Rev 197).

---

## 13. Lesson candidates

For the Lessons register at FO-T14.

1. A step that names one of several alike things with its `N-` form passes by the choice the step was written to test: the protocol's `eat 1-venison` ate the fresh portion first, as asked, and only the log's `stage` field showed which (FO-T5).
2. A move with `move_hooks=False` leaves whatever its hooks keep as it was: the death's move into the body left each food's record at the pack's place, and a grep for `move_hooks=False` belongs to any task whose state is kept in a move hook (FO-T3).
3. Before a mutant is named, the record it leaves is compared with the record the code leaves: a start before the move and a start after it give the same record, and a mutant no test can kill measures nothing (FO-T4).
4. A guard on a hook is passed by every creation into the room, not only by the test that names it: FOM25's count was 3, not 1, because `create_object` into the field is an arrival (FO-T6).
5. A label range a decomposition gives a task is the task's: a mutant added beyond the plan takes a number after the range, not the next free one in it (FOM51, FO-T3 and FO-T4).
6. A margin is reckoned against the conditions the game makes and not against the best of them: the rack's 24 hours held under a clear sky, was carried from the design through a task's STOPP 0 (FO-T7) unasked, and failed about four times in five in spring and summer against `roll_weather`. A number that rests on a random table is run against the table before it is locked (FO-T9).
7. A lazy reading knows what a thing is now and not what it was when it crossed a bound. When two clocks race, a late reading can give the race to the wrong one; the question at the design is *what does a reading a week late say?* (FO-T9).
8. *The rate as it is now* is read after the change when the setter writes before it books: a default for something missing is tried on both sides of the call that will meet it (FO-T7).
9. What moves with a thing gets no hook of its own: a state kept in a move hook is settled for everything inside whatever moves, and not only for what a character carries (FO-T7b; beside 2).
10. A protocol's line that filters on a key is run before it is handed on: `o.key == "berries"` matches nothing, since the prototype's key and the object's are two names, and a step that touches nothing looks like a step that passed (FO-T6's in-game check, run at FO-T7).
11. A module Evennia reads for prototypes takes every dict at its top level as one: a table there is a tuple (FO-T8).
12. A change that happens at a reading makes the looking its cause. Beside *what does a reading a week late say?* (7) stands a second question at the design: *who is worse off for having looked?* A fire that rain put out only when it was seen paid the player who turned away (FO-T10).
13. A lock is tried as a player. A superuser passes every one, so a protocol's step that waits for a refusal says `quell` first, or it reads as a fault that is not there (FO-T10).
14. A check that names one thing is run with two of it carried: the name that finds one portion is refused with two, and the game hands them out in twos (FO-T11; beside 1).
15. Before a failure is given a price, the price is reckoned at a new character's skill and beside what the player had without the act (FO-T11).
16. A mutation run stopped from outside leaves its mutant in the file: the harness restores between mutants and not when it is killed. A long run goes in the background, the file's checksum is taken before it, and the file is read after a run that did not print its summary (FO-T11).

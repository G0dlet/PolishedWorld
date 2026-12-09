# PolishedWorld — Projectiles Decomposition (Stage 5, slice 12: PJ)

> **Rev 1 · 2026-12-09** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 31, `docs/PolishedWorld_Combat_Decomposition.md` Rev 39, BACKLOG Rev 142, roadmap Rev 105, `docs/system_designs/HANDOFF.md` Rev 29 and README Rev 136. Decomposes Stage 5's slice 12, PJ, from the twelve locks of Combat Design Rev 30 (§4.19, PJ1–PJ12), which this document opens none of and adds to in two places, saying so (PJ7 (3), PJD9; PJ7's *Why*, PJD10). Eighteen choices are this document's, PJD1–PJD18, each taken by Adam on 2026-12-09, one at a time, on the recommendation given; PJD9's second half is his own proposal. Twenty-three code tasks, two probes, a protocol with the merge, and a close-out in two halves (PJ-T1–PJ-T27) on `feature/projectiles`, in five components: what the older modules owe, a thin shot that can be played after PJ-T12, the distance, the layers on it, and the close. Anchors read at `main` `6cccdcf`. **Run for this document:** a probe of twenty identical bullets on the game's own commands (`tools/sim/probe_pj_stack.py`), a new row of the session's model for a shield in a slinger's other hand (`tools/sim/archer_sim.py shield`), the opening waits worked out from the fight's own formula, a read of Evennia 6.1.0's `get`, `drop`, `give` and the containers contrib from the wheel, and the catalogue loop. **Found while reading, and decided here:** the game's `get` is the containers contrib's and never searches stacked, so twenty bullets on a floor cannot be picked up but one at a time by number, where PJ7 leaned on Evennia's own `get` (PJD10); a `slay` whose `how` is `shot` would fall outside the report's pair, which is the view OQ-DR3 is read from (PJD16); a creature that is shot during its round of warning does not answer until the warning falls due, so the edge of a range is kinder to a shooter than PJ6 reckoned (PJD12); `creature_turn.came_in` already stamps a body's arrival in a room, which the pair's table can carry (PJD4); the rule book calls stone and lead bullets easily retrieved, on the page that counts them in tens (PJD8, PJD9); and `world/melee.py` is by now the fight and not close combat alone, its name the last thing about it that says otherwise (PJD3).
> **Canonical:** `docs/PolishedWorld_Projectiles_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_Combat_Design.md` §4.19 (PJ1–PJ12, *What the slice is*, *The model*, *For the decomposition, from the session*), §4.1 (CT1–CT7), §4.2 (PV1–PV2), §4.6 (PD1), §4.8 (HB1–HB3), §4.10 (CS3), §4.12 (SR1–SR3), §4.16 (ML1–ML21), §4.18 (DR1–DR13), §5, §7 (OQ-PJ1–OQ-PJ4, OQ-DR3); `docs/PolishedWorld_Combat_Decomposition.md` §2 (row 12); `docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` (the form; DRD3, DRD4, DRD6, DRD7, DRD8, DRD10) and `docs/PolishedWorld_Close_Combat_Decomposition.md` (MLD1, MLD2, MLD6, MLD7, MLD8); `docs/PolishedWorld_Gear_Decomposition.md` (GR16, GR19, GR21, GR24); `docs/system_designs/PolishedWorld_Projectile_Design.md` Rev 3 (§17, read once more at `6cccdcf`); `docs/PolishedWorld_Tone_Guide.md` (§7, §8); `docs/PolishedWorld_Alpha_Runbook.md` §7; `tools/sim/README.md`; BACKLOG *Arrows: a feather, a bird, a fletcher*, *Counted goods*, *Magic on a projectile*, *Shots between rooms, once a creature follows*, *A dangerous animal as quarry*, *Decay for an item that lies*, *A multimatch lists every candidate as 1- and hides the caller*; *Legend* core pp. 86, 109–110, 127–128, 131 and 139–143, as the locks read them, and p. 110 read again for the ammunition table.
**Status:** **NOT STARTED** (Rev 1). PJ1–PJ12 and PJD1–PJD18 are locked; PJ-T1 is next.
**Feature branch:** `feature/projectiles` — one branch, one merge (ST2). Create it with `git switch -c feature/projectiles --no-track origin/main`, when PJ-T1 writes code.
**Rough scope:** twenty-three code tasks, two probes, a protocol with the merge, and a close-out; twenty-seven tasks, of which PJ-T9, PJ-T11, PJ-T14 and PJ-T20 are the heavy ones and are split at their STOPP 0 if they prove too much for one chat (Adam, 2026-12-09: rather split than too heavy) — count twenty-seven to thirty-one. About thirty to thirty-eight hours of code: six to eight sessions at 5 h/week. One new module (`world/distance.py`); no new command module; three new commands (`shoot`, `load`, `aim`) and one help topic. Changes in `world/melee.py`, `world/gear.py`, `world/creature_turn.py`, `world/creature_wounds.py`, `world/crafting_base.py`, `world/recipes.py`, `world/prototypes.py`, `world/seed_data.py`, `world/seeding.py`, `world/activity_report.py`, `world/help_entries.py`, `typeclasses/characters.py`, `typeclasses/creatures.py`, `typeclasses/rooms.py`, `commands/melee_commands.py`, `commands/inventory_commands.py` and `commands/default_cmdsets.py`. `commands/hunting_commands.py` is not touched (PJ11).
**Philosophy:** skynda långsamt — what an older module owes before what leans on it; a shot that can be played before the distance that gives it its reason; the distance, where the slice's risk is, before the layers; the probe of the edge before anything is built on it.
**Labels:** PJ (locks, in the Combat Design §4.19), PJD (this document's choices, §2), PJ-T (tasks), PJM (mutations), OQ-PJ (open questions: OQ-PJ1–OQ-PJ4 in the Combat Design §7, OQ-PJ5 on here). `git grep -n -I -E 'PJ-T[0-9]|PJD[0-9]|PJM[0-9]|OQ-PJ[5-9]|OQ-PJ[1-9][0-9]'` gave no line at `6cccdcf`, before they were used. The components are PC1–PC5 (`git grep -n -I -E '\bPC[0-9]+\b'` gave no line; `PC` and `PCs` as words for a player character stand nowhere in `docs/` or `AGENTS.md`).

---

## 1. What the slice is

A player with a sling in the hand and a pouch of clay bullets types `shoot wolf`. A moment's wait set by the Initiative, and the bullet is in the air: the wolf twists aside or it does not, and the bullet is gone either way. The wolf comes on, a step for each of its Combat Actions; the slinger fits another bullet and looses it, a beat for each; then the wolf is there, and it leaps. Beside a friend who holds the wolf with a shield, the slinger stands a step away and keeps shooting. Alone, a slinger has a shot or two and then a close fight with nothing but the body's own Evade — or a shield in the other hand.

**What play reaches for the first time:** a second way to hurt — `shoot`, with `load` and `aim` — on the same exchange, the same door and the same lines as a blow (PJ5, PD1); distance, a step between a pair of bodies, which a room sets and a body closes for a Combat Action, a blow too (PJ2, PJ3); ammunition that is made in batches and spent by the shot (PJ7, PJ9); a launcher that wears at every shot, and the book's fumble table for one (PJ10); `slay` with `how: shot` (PJ12); and four commands that at last count identical things (PJD10).

**What a slinger meets, on the figures run** (§4; Combat Design §4.19, *The model*): alone against the wolf it falls in 97 to 99 fights in a hundred, with one or two shots loosed before the wolf is on it; beside a shield-bearer at 50 the wolf goes down in about half the fights where the shield-bearer alone wins 13 in a hundred. A sling is a party's weapon (PJ3), and it does not answer OQ-DR3.

**What is not built:** the hunting shot — `hunt` is not touched, and knows nothing of a sling (PJ1, PJ11); throwing and magic (PJ1); a shot between rooms (PJ6, SR1); a third step and with it a Range term (OQ-PJ3); firing into a crowd (OQ-PJ1); a launcher as an improvised weapon (OQ-PJ2); an arrow, so the bow shoots nothing (PJ8); recovery of anything (PJ9); a bundle (PJ7; BACKLOG *Counted goods*); a creature that shoots (PJ10 (5)).

---

## 2. The locks, and eighteen choices this document makes

**The locks (Combat Design §4.19), in a line each.** They are not opened here.

| Lock | What it locks |
| --- | --- |
| PJ1 | The slice is the shot in the fight; `hunt` is not touched; throwing and magic are outside. |
| PJ2 | Distance belongs to a pair of bodies, in steps, in `ndb`; the room says where a pair begins; pairs are independent. |
| PJ3 | A shot begins a fight; a creature with a temper closes a step for a Combat Action; two steps, *close* and *open*; a pair's distance never grows inside a room. |
| PJ4 | `shoot` is the fight with another act in its beat: a beat loads, a beat looses; loaded is a mark in `ndb`; `load` outside a fight; `aim` before the opening shot only, to three beats. |
| PJ5 | A shot is the exchange a blow is, with three differences; three groups of p. 141; no Range term; no hit on another body. |
| PJ6 | SR1 stands; a pursuer arrives *close*; a creature whose attacker leaves its range goes home at once; the free attack needs reach; a creature's home begins *close*. |
| PJ7 | A projectile is an object; weight does not change; a recipe gives a batch; a shot takes from what the body carries itself. |
| PJ8 | The sling carries the slice; a launcher's row says which ammunition it takes; the bow waits for a feather. |
| PJ9 | A clay bullet is spent by every shot, as its own property; no recovery. |
| PJ10 | Every shot loosed wears the launcher; a fumbled shot rolls the book's table (p. 131); *Lose Weapon* is a condition of 0; `attack` with a launcher in the hand strikes Unarmed; a creature never shoots. |
| PJ11 | `commands/hunting_commands.py` is not changed; OQ-DR3 stays open. |
| PJ12 | `slay` gains `how: shot`, by a word in the damage call; no line for each shot. |

**This document's choices.** Each was laid before Adam with what was read, what it costs and what was turned down, and taken as recommended.

- **PJD1 — Names and labels.** This document; `feature/projectiles`, made when the first task writes code; PJD, PJ-T, PJM, PC1–PC5, OQ-PJ5 and on; the commit `docs: decompose projectiles (Stage 5 slice PJ)`. The components' prefix follows the earlier slices' rule — the slice's first letter and C: MC, HC, DC. *Weighed:* `PC` reads as *player character*; a search found the word nowhere in the project's own texts. *Rejected:* *Shooting* or *Ranged* in the document's name (the slice map and the design say *projectiles*); the branch now (a branch with no code is one more thing to keep level).
- **PJD2 — Five components, in this order.** PC1, what the older modules owe: what needs nothing of the slice — the door's word, the report, the ammunition's data, the batch, four commands that count, a room's start. PC2, the thin shot: `shoot` at a wolf in a room, a beat to load and a beat to loose, the bullet spent and the sling worn, with no distance yet. PC3, the distance: the pair's table, the step, reach, the pursuer, the walk home at once, and the probe of the edge. PC4, the layers: `load` outside a fight, `aim`, the terms of p. 141, the fumble table, the lines and the help. PC5, the close. *Why the shot before the distance:* `_beat` does one thing a beat today, an exchange; the shot adds *load or loose* to that beat and touches the fight alone, and can be played at once. The distance changes `_beat`, `creature_turn`, `attack` and the free attack together, and PJ6 found its two gaps late: it is built against a shot that already exists and gives it its meaning. *What it costs:* between PJ-T12 and PJ-T14 a sling on the branch is what PJ1 turned down, a club that cannot parry, the wolf beside the shooter after the first shot; nothing is merged between them. *Rejected:* the distance first (with no `shoot` it shows only as an `attack` that is slower); the shot first with no PC1 (its first task would carry fields, a recipe and a log word besides); ammunition as a component of its own (three fields and a recipe).
- **PJD3 — The shot lives in `world/melee.py`, and the distance in a module of its own.** (1) The exchange and the beat stay where they are: `exchange` is told that the act is a shot and makes PJ5's three differences in place; `_beat` gains *load or loose*. (2) The loaded mark and the aim are `ndb` marks of the fight, beside `_HOLD` and `_INTENT` (`world/melee.py:2115`). (3) The distance is a new module, `world/distance.py`: the steps as data, a room's start, one writer and one reader. It imports nothing of the fight; `world/melee.py` and `world/creature_turn.py` import it, as they import `world/haven.py`. (4) The ammunition is read in `world/gear.py`, beside `held` and the weapon rows. (5) `shoot`, `load` and `aim` go in `commands/melee_commands.py`. *Why:* PJ5 turned down a resolver beside `exchange`, and the code says why — `exchange` writes the wear, the hold, the fumbles and what is learned before the door, and what fells a body after it (`:1816–1990`), which is ML6's guarantee; a shot on the same road inherits the order. The distance is not the fight's alone: `creature_turn.left` and `_pursue` need it at a change of room, and the seed sets a room's start; and PJ2 (4)'s one writer and one reader are held most easily where they stand alone. The census follows for nothing in the two files it already names (`tests/test_melee_census.py:74`); the new module is added by name. *What it costs:* `world/melee.py` is 2 811 lines and grows by some hundreds. **The file's name no longer says what it holds** (Adam, 2026-12-09: a shot is not *melee*): it holds the exchange and the beat, which a shot shares, and a split and a new name are a cleaning of their own after Stage 5 (BACKLOG *`world/melee.py` is the fight, and its name says close combat*). *Rejected:* `world/shooting.py` that the fight calls (it needs `spend`, `_defence`, `modifiers` and the door from the fight while `_beat` calls it: a cycle, or the fight's private names made public); everything in the fight, the distance too (the creature's turn and the seed would go through the fight for what is no fight); a command file of its own (`shoot` refuses in `attack`'s order, MLD2, by the same helpers).
- **PJD4 — A pair's distance is a table on the room.** (1) `room.ndb` holds one table, a pair to its step; a pair with no row stands at the room's start. (2) The key is the pair's two ids with no order, so a pair has one value. (3) One function writes, and three callers go through it: a step closed, a pursuer that arrives *close* (PJ6 (2)), and a body that leaves the room, whose rows are struck. (4) One function reads, and it counts a pair only while both stand in the room (PJ2 (4)). *Why the room:* PJ2 says it — the room says where a pair begins and the distance holds only while both stand in one room, so the distance is the pair's *in that room*; a reload empties `ndb` and every pair stands at its room's start (CT7); and a change of room sets a pair at the new room's start with nothing done, which is PJ6's rule, the pursuer's *close* being written. *What it costs:* a row must be struck when a body walks out, or a pair that meets in the same room an hour later still stands *close*. That leans on `Room.at_object_leave` (`typeclasses/rooms.py:424`), the hook the pursuit already trusts, and on DRD6's census of the ways into a room that run no hook. **Found at PJD7's reading:** `creature_turn.came_in` stamps each body's arrival in a room already (`world/creature_turn.py:418`); a row that carries the two stamps is never counted when it is old, hook or no hook — taken at PJ-T13's STOPP 0. *Rejected:* on the attacker's `Intent`, which dies with the slot (`attack`, `stop`, `shoot` would hand the shooter its distance back with nobody having moved, against PJ3 (5)); on each body (two copies and two writers); on the body that closed (the same striking, and a reader that asks two bodies and not one room).
- **PJD5 — The room's field is `start_distance`, and only the den is close.** (1) `start_distance` in the seed and as the Attribute `room.db.start_distance`; the name was free in code and documents at `6cccdcf`. (2) Its value is a step's name, `"close"`; it is written only where the seed gives it, and a room without it is *open* (PJ2 (3)), as `is_haven` is written on the haven alone (`world/seeding.py:160`). (3) The Den alone has it (PJ6 (5)); the other eight rooms have none. (4) A database that exists gets a `py` line in the Alpha Runbook's §7, as the haven's flag did, the seeder never touching a room it finds; staff use `@set`. *Why a step's name and not a flag:* the steps are ordered data (PJ2 (2)) and OQ-PJ3 waits for a third; a field that carries the name takes a new value with nothing changed. *Why the den alone:* a room is *close* only where its text says two bodies cannot stand apart — *a shelf of rock … a low opening under the stone* — and no other room's does. It gives PJ6 its tactic: the wolf leaves the den only in pursuit and arrives *close* to its prey, while an archer who waits in The Hollow or on the Game Trail stands *open* to it. *Weighed:* the Game Trail's *a narrow trail*; narrow is not short, a trail being a shooting lane, and with it *close* The Hollow would be the one room in the range where a shot has its distance, against a wolf Adam already finds too strong. *What it costs:* whoever walks into the den alone never has a shot at a distance, which is PJ6's intent and which no text says before `help shooting` (PJD14). *Rejected:* the Old Temple *close* for being indoors (no fight begins in a haven, so nothing reads it, and a value nothing reads is never tried); the field written on all nine rooms.
- **PJD6 — The step is the beat's, the same for both kinds of body, and the leap waits.** (1) Where the beat would have struck and the pair does not stand *close*, the body closes a step instead: a Combat Action spent, the pair moved a step by the distance's writer, the lines said, the next beat set as always; no exchange that beat. (2) `intent.leap` is read and written False on the beat at which the pair stands *close*, not at the first beat that acts, as it is today (`world/melee.py:2789`). (3) The step obeys what a blow obeys: the tactics (`_may_attack`, `:2451`) and the hold, so a wolf that has Evaded a shot closes a beat later. (4) `world/creature_turn.py` is not changed for the step: a creature does not choose to close, and there is no new decision and no new slot. (5) No free blow from a third body when one closes: pairs are independent (PJ2 (5)). *Why in the beat:* PJ3 (4) has a player close the same way, so it is one rule in one place and the fight asks no class (MLD8); the slot and the Initiative stand, the fight having begun when the shot was loosed (PJ3 (1)). *Why (2):* without it a wolf spends its leap on the step and arrives with a plain bite. *In time:* a wolf — two Combat Actions, *aggressive*, a beat of 2.5 seconds (`world/prototypes.py:539–557`) — closes at its first beat and leaps at its next; a shooter needs a beat to load and one to loose, which is the model's 1.0 shots for one who walks in loaded. *What it costs:* a wolf held by a shield-bearer can close on the archer and the shield-bearer has no free blow for it; and a player on *guarded* with a pool of two closes only when the pool is full, as it strikes. *Rejected:* the step as an act of its own in `creature_turn`, as the pursuit is (the fight broken off and begun again with a new Initiative, and a player needing a road of its own); a step that costs no Combat Action (SR2); the leap covering the step (PJ3 (2)). *Left to PJ-T14's STOPP 0:* the order against a body that lies and gets up.
- **PJD7 — The loaded mark is the body's, and an aim is an `Intent`.** (1) The loaded mark stands on the body and names the launcher; it counts only while that body holds that launcher, usable, read through `gear.held` (`world/gear.py:781`); it is never cleaned. (2) An aim is an `Intent` in the fight's slot (PJ4 (1)), so a body that aims is not surprised by a blow: `_surprise` reads `intent_of` as *a body that sees the blow coming* (`world/melee.py:1726`), and nothing there changes. A blow that lands breaks the aim (PJ4 (5)). (3) The target is told at the opening shot and not at `aim`: `at_attacked` is called when the shot is loosed. *Why (1):* a mark on the launcher goes with it — the one who takes a loaded sling would have a shot without its beat — and an `ndb` mark on an item can end on a floor or in a body; on the body it dies by being read, as ML8 has every state of the fight. *Why (3):* a rabbit flees at `at_attacked` (`world/creature_turn.py:185`); told at `aim`, it would be gone before the shot, at the one quarry where PJ4 says the aim pays. *What it costs:* **one who aims counts as an attacker from its first beat**, `attackers_of` reading the `Intent` (`:2214`): a wolf that looks about goes for it with no round of warning (`_look_about`, `world/creature_turn.py:380`), and a target that walks out gives it its free shot when the launcher is loaded (SR3, PJ6 (4)). A sling given away and taken back is loaded again, the mark naming it and the body holding it — slower than loading, and no gap. *Rejected:* `wield` and `unwield` cleaning the mark (`world/gear.py` would know the fight); `aim` beginning the fight whole (simpler, and the rabbit gone); an exception in `_surprise` for a body that stands with its weapon raised.
- **PJD8 — A launcher's row names a kind of ammunition, the ammunition has a table of its own, and the bow's refusal comes from the data.** (1) A weapon row gains `ammunition`, the name of a *kind*: `"bullet"` for the sling, `"arrow"` for the bow, None for every other (`world/gear.py:170`). (2) The ammunition has a small table in `world/gear.py`, looked up on the item's prototype tag as the weapon rows are (GR16; `_prototype_key`, `:277`): `sling_bullet` is of the kind `"bullet"` and is spent by its shot. PJ9 (2)'s *field of its prototype* lives here. (3) No row of the table is of the kind `"arrow"`, so no item can fit the bow: `shoot` and `load` with a bow say a line of their own, that there is nothing yet for it to loose. (4) Two lines, then: one for a body that carries none of the kind, one for a kind no item is of. *Why a kind and not a prototype's key:* PJ9 has a fired bullet answer otherwise than a sun-dried one — and core p. 110 calls stone and lead bullets *retrieved rather easily*, which is a row that is not spent; either is a second row of the same kind, and the sling takes both with its own row unchanged. *Why a table in `gear`:* GR16 locked the item's schema as a table there, not fields about the prototypes; the lock's words are kept at PJ9 with a dated note. *Why the refusal from the data:* the code gets no `if bow`, and the day an arrow has its row the refusal is gone; and *you have no arrow* would be true and would send a player to look for what cannot be made. *What it costs:* `BowRecipe` stands (`world/recipes.py:643`), so a bow can still be made and not used (PJ8); the line and a word in the help are all that say so. *Rejected:* the field as a prototype's key (enough today, and it ties the sling to one bullet); `spent` as a field in the prototype's dict (a second place for an item's data); taking away or gating `BowRecipe`. *Left to PJ-T3 and PJ-T12:* the lines' wording, and the comment in `SLING_BULLET` that still says *SINK: none* (`world/prototypes.py:466`).
- **PJD9 — Ten bullets from a lump of clay at a success, and the number follows the quality (an addition to PJ7 (3)).** (1) `SlingBulletRecipe` gives ten bullets at an ordinary success (`world/recipes.py:799`): core p. 110 counts *Sling bullets (10)*, the one figure with a source. (2) **Adam's proposal, 2026-12-09:** the number follows how well the craft went, as the quality does. A bullet for every ten points of the quality the outcome stamps (`QUALITY_BY_TIER`, `world/crafting_base.py:144`; `_quality_for`, `:261`), rounded down: a fumble 2, a failure 5, a success 10, a critical 10 and one more for every hundred of the skill — so no new number. (3) It is built as a hook in `crafting_base` that answers which products an outcome gives; its default is the list as written, so no other recipe changes, and `BandageRecipe` still gives two (`world/recipes.py:204`). (4) The time, the difficulty and the tool do not change; the twenty seconds are a starting value (OQ-PJ5). *Why ten:* a fight won takes four or five bullets, seven or eight in one fight in ten (Combat Design §4.19), so a lump serves the bad case and two fights in the usual one; at one bullet a lump a single fight costs more than the clay bank holds — four lumps, a new one a game hour (`world/prototypes.py:450`); twenty bullets are 1 ENC (PJ7 (2)); and a sling lasts about a hundred shots (PJ10), ten lumps. *Why the number and not the quality:* a bullet's quality is read by nothing — the recipe yields at every attempt, so the roll moves a stamp no code asks for — and a number needs no reader. *What it costs:* clay does not grow scarce, the sink being steady and small (PJ9: *whose reach is the alpha's to show*); ten rows a craft, which `inventory` groups; a poor craftsman needs two lumps for the bad case; and PJ7 (3) says a batch is spawned whole, which gains a dated note. *Rejected:* one, as today (five crafts a fight); five (short in the bad case, and no source); twenty (level with the weight, and the bank would serve sixteen fights); numbers of its own for each outcome (each without a source); the same rule on every recipe now (the craft's decision, not the shot's — BACKLOG *A batch that follows the craft's outcome*). **Adam, at the same choice:** the quality grows interesting with ammunition that comes back, an arrow; GR21 already has quality set a weapon's first condition, and BACKLOG *Arrows* carries it.
- **PJD10 — Four commands count identical things (an addition to PJ7's *Why*).** What was run is in §4. (1) `get` and `put` take a number, in both forms: `get 5 bullet`, `get 5 bullet from sack`, `put 5 bullet in sack`. (2) With no number one is taken, where every match is identical — in all four, so `drop bullet` drops one bullet and does not list twenty; unlike things under one word give the list as today. (3) The bullet gains its plurals as aliases, `bullets` and `sling bullets`. (4) PJ7's *Why* gains a dated note with what the probe found. *Why here:* PJ makes twenty identical objects common for the first time, and with ten bullets a lump every slinger meets the list the first time bullets go into a sack or come out of a body. It is not the bundle: each bullet is an object still, nothing is merged or split, and what changes is how four commands search; Evennia's `get_stacked_results` stacks only what is truly identical (`objects/objects.py:656`), so (2) leans on the engine. *What it costs:* two tasks more in PC1 — `get` and `put` need a `func` of their own, the contrib's passing the number over; `drop` and `give` a small subclass each. *Rejected:* leaving it to BACKLOG *Counted goods* (the sling would ship with a `get` that cannot pick up its ammunition); opening PJ7 for the bundle (the probe shows a fault in a search, not that an object is the wrong form).
- **PJD11 — A shield in a slinger's other hand stands as the code has it, and the document says so.** (1) The shield parries for a slinger — a blow, and a shot by its `parries_ranged` — at the body's best style that names a shield; `from_hands` is not changed (`world/melee.py:689`). (2) No Combat Action for it: the sling's style has no second hand (`world/combat_styles.py:105`; ML11). (3) A shot has a reader of its own for what a body shoots with: the first usable launcher, the right hand before the left; `fighting_with` answers for close combat as today. (4) Two dated notes in the Combat Design: PJ4 (6)'s *cannot parry* is of a body with nothing to parry with, and PJ10 (4)'s *strikes Unarmed* of one that holds no shield, a slinger with a shield striking with the shield. *Why:* the model shows no gap (§4) — a shield buys a slinger alone a shot or two more and not the fight; it is the book's rules as they stand, the sling one-handed and no rule taking a parry from whoever also holds one; and it is no new code. *What it costs:* a slinger with a shield on *guarded* hardly ever shoots once the wolf is there, keeping its Combat Action to parry with, which `help shooting` must say or it reads as a fault; and the shield's style is another skill than the sling's. *Rejected:* forbidding the parry with a launcher in the hand (no source); *Sling and Shield* as a style with a Combat Action (a style the book has not, and the party's figures in §4.19 move). The figures are a model's first; PJ-T24 runs the same on the game's own code (OQ-PJ6).
- **PJD12 — The edge of a range: its times are written now, and its probe is PC3's last task.** (1) §4 has the times, worked out from the fight's own formula and constants, with what the reading found. (2) `tools/sim/probe_pj_edge.py` is written on the game's own code when PJ6's rules exist, as PJ-T18, and shows OQ-PJ4's three things: that a body which steps in, looses and steps out gains nothing a second time; that a pursuer's arrival *close* leaves no shot to whoever runs inside the range; and what a wolf put off by Evade's price owes a body that walks out. (3) OQ-PJ4 stays open, narrowed, with that task as what closes it. *Why not a probe now:* OQ-PJ4 says it closes at this decomposition, and what is to be shown is PJ6's rules, which are not written; a probe today would put `attack` in the shot's place against a wolf that stands beside the shooter — another fight, whose figures say nothing of the edge. *What it costs:* PJ6 goes into the build not tried in code; were the probe to find a gap it comes late, before the merge and after the distance is built. So it stands before PC4 and not in the close. *Rejected:* closing OQ-PJ4 on the times alone (worked out, not run); the probe in PC5 (a fault found after the layers are built on it).
- **PJD13 — The lines: five principles.** (1) A shot takes the fight's lines as they stand: a launcher's row gains its two words (`_words`, `world/melee.py:2644`; DRD7 (1)), drafts *shoot* and *shot*, and `MISS` reads *You shoot at the wolf and miss*, `DODGED` *The wolf twists aside from your shot* — no new line for an exchange. (2) The loading is heard by the shooter alone: a line every other beat to the target and the room is noise, and changes nothing for them. (3) A step closed is heard by the two; the room is told nothing, pairs being independent. (4) `aim` is heard by the room once, when it begins, as `BEGUN` is (`:2130`): one who aims counts as an attacker from then (PJD7); the beats between are the shooter's alone. (5) `attack` with a launcher as the only thing in the hands gives the attacker alone one line, once, when the fight begins, that it is the hand that strikes and not the sling; it names no command (DRD7 (4)). No numbers in any line (ML5). The wording is each task's, against the Tone Guide's checklist (§8). *Why (1):* the slots were built so that the next weapon would cost two words, and the shot is the next weapon. *Why (5):* OQ-PJ2 closes, by its own words, at the alpha's first report of a slinger who typed `attack` and did not know what struck; the line is so that the report need not come, and OQ-PJ2 stays open, the improvised weapon not being built. *What it costs:* the sling and the bow share their words; a shooter in a long fight reads a line of loading every other beat, the pace a parry's lines have today. *Rejected:* lines of its own for a shot (a second set to keep level with the first); the step heard by the room; no line at `attack`. *Left to the tasks:* what the beat says and does when the bullets are gone.
- **PJD14 — The help: three docstrings and one topic.** (1) `shoot`, `load` and `aim` have their help as a docstring, in *Combat*, in `attack`'s voice (`commands/melee_commands.py:133`). (2) A new help topic, `shooting`, built as `help death` is — by a function in the fight's module that reads its words from the constants (`world/help_entries.py:33–37`) — says what no single docstring can carry: that there is distance, that a room says where one begins and that an animal with a temper closes; that a sling takes bullets of clay and that a bow has no arrow yet; that a shield on *guarded* leaves hardly a shot once the animal is there (PJD11); that in a tight den everything stands close (PJD5); and that `hunt` knows nothing of a sling and is the surer way to a rabbit (PJ11). (3) `help attack` gains a sentence: a target that stands off costs a step first (PJ3 (4)). (4) `hunt`'s own help is not changed (PJ11 (1)). *Why a topic:* PJ11 wrote its own cost — *the first is the better tool, and nothing in the game says so* — and the one place that may say it without a line of `hunt`'s file changing is a topic beside it; and three choices of this document left something for the help. *What it costs:* a task in PC4 and a test that holds the topic to the constants; and the module's known weakness, in its own comment — one import that fails and Evennia skips *every* topic — so the topic's test shows that it loads. *Rejected:* the word on `hunt` in `hunt`'s docstring; everything in `help shoot` (three times `help attack`'s length, and whoever types `help aim` does not find the den); figures in the help (the fight's other commands have none, and each is one more place to change at a calibration).
- **PJD15 — The damage call's word is `how`, on both kinds of body, and left out it is a blow.** (1) `how`, keyword-only, on `Character.apply_health_damage` and `Creature.apply_health_damage` alike (`typeclasses/characters.py:2036`, `typeclasses/creatures.py:479`): the name `at_death` already takes (`:516`) and the log's field has. (2) Left out, each door reads it as its own *blow* (PJ12 (2)). (3) A new value, `HOW_SHOT = "shot"`, beside the three (`world/creature_wounds.py:128–130`). (4) The creature's door hands the word on to `at_death` where it has `HOW_BLOW` written in. (5) Only the exchange gives it, the exchange alone knowing that the act was a shot; `world/treatment.py:273` and `world/survival_ticker.py:204` are not changed. (6) The test that holds the two bodies' answers to one form gains the word. *Why the same word on both:* the fight never asks which kind of body it holds (MLD8); were the creature alone to take it, `exchange` would have to know whom it strikes before it calls the door. *Why left out and not a default:* the words live in the creature's wound module, and a default of `HOW_BLOW` in a character's signature would have the character import it for one word. *What a character does with it:* a creature never shoots (PJ10 (5)) and player against player is closed, so the one shot that can kill a character in PJ is its own *Misfire*; the character takes the word now, and what its `death` line writes of it is PJ-T1's STOPP 0 (OQ-PJ7). *What it costs:* PJ12's own — a wolf shot to pieces that dies of its wounds a minute later is `wounds`. *Rejected:* a door of its own for a shot (two roads to one door, against PD1); reading what the attacker holds when the creature dies (a fumble in the same exchange can have dropped the sling, and the line would lie); the word inside `made` (which is the roll).
- **PJD16 — The report: `shot` in the pair, and what was crafted, by recipe.** (1) `PAIR_HOW` gains `"shot"` (`world/activity_report.py:85`): a creature shot dead is slain in a fight. (2) The view by species and `how` is not changed; it counts by the word, so `shot` has its column for nothing. (3) One new view, *crafted, by recipe*: the crafts and the products of each recipe, from the `craft` lines (`world/crafting_base.py:486`). *Why (1) is a finding:* with `PAIR_HOW` as it stands, `{"blow", "wounds"}`, every wolf shot dead falls outside the pair — and the pair is the view OQ-DR3 is read from. A sling would have made the wolf look stronger in the report the more it was shot. *Why (3):* PJ12 (3) turned down a line for each shot and read the clay spent from the `craft` lines; PJ9 left the sink's reach to the alpha; and the report shows nothing of what was crafted today. With the number following the outcome (PJD9), the length of the products' list is the one place the number of bullets stands. The view is general, so the report need not know what ammunition is and stays free of the game's modules. *What it costs:* the report sees how many bullets were made, not how many were shot away, the difference lying in packs and bodies, which the view's heading says; a task in PC1. *Rejected:* `shot` outside the pair with a fourth view (two figures to add for one question); a view for bullets alone (the report would know a prototype's name); `PAIR_HOW` alone.
- **PJD17 — The probes are in git.** (1) `tools/sim/probe_pj_stack.py` and `archer_sim.py`'s new row go with this document's commit on `main`, each with a row in `tools/sim/README.md` and a docstring in the folder's form. (2) `archer_sim.py`'s docstring no longer says that a shield in a slinger's other hand is left out. (3) `probe_pj_edge.py` is put on `feature/projectiles` at PJ-T18, the code it tries standing only there, and reaches `main` with the merge. (4) §4 names each script with the line that runs it and the commit it was read at. *Why:* a figure belongs to the commit it was read at (`tools/sim/README.md`), so the script that gave it lies in the history of the document that cites it; and the form is PJ's design commit's, which carried `archer_sim.py`. Nothing in the game imports the folder and the suite does not find it. *What it costs:* `probe_pj_stack.py` shows otherwise as soon as `get` takes a number, which is meant: PJ-T5 and PJ-T6 run it again. *Rejected:* the scripts outside git with their figures in the document (DR's probe was so, and nobody can run it again); the edge's probe on `main` as an empty shell.
- **PJD18 — Twenty-seven tasks, PJ-T1–PJ-T27,** as §6–§10 have them. The door's word comes first because the exchange hands it on (PJ-T9), and the report beside it because a `shot` line must never be read by a report that does not know it. The four commands (PJ-T5, PJ-T6) come before the shot so that a protocol can lay bullets down and take them up. The probe of the edge is the distance's last task (PJD12). The two probes carry no mutants. *Said at the approval:* a task that proves too heavy for one chat is split, with a letter, at its own STOPP 0. *Rejected:* `load` outside a fight in PC2 (the thin shot loads inside its fight, and needs no third command to be played); the fumble table before the distance (a fumbled shot is a plain miss until PJ-T22, which costs nothing while nothing is merged); the help with the commands (the topic says what PC3 and PC4 build).

---

## 3. Verified source anchors (read 2026-12-09, `main` at `6cccdcf`; Evennia 6.1.0 from the wheel)

**The fight.** `world/melee.py`, 2 811 lines: `ROUND_SECONDS` 5 (`:631`); `_close_style` (`:645`) passes over every ranged style, so `from_hands` (`:689`) finds none for a launcher, and with a shield beside it answers the shield as the main item at `_best_shield_style`; `fighting_with` (`:675`); `pool_size` (`:740`) adds one for the style's second hand alone; `beat_seconds` (`:757`); `actions_left` (`:771`); `spend` (`:808`); the rows of `modifiers` (`_ROWS`, `:929`; `modifiers`, `:932`) take `(attacker, defender, weapon, parry)`; `FUMBLES` (`:1411`) and `NATURAL_FUMBLES` (`:1424`), rows of `FumbleRow`; `_roll_fumble` (`:1458`); `_skill_value` (`:1657`); `_parry_with` (`:1677`) and `_defence` (`:1701`), which ask nothing of what kind of blow comes; `_surprise` (`:1726`); `_damage_modifier` (`:1787`), added to every hit today; `exchange` (`:1816`), which wears the weapon at a hit and at a parry made and calls the door with `source` and `made`; `_may_leap` (`:2037`), `leap` (`:2054`); `INITIATIVE_TOP` 30 (`:2107`), `OPENING_FLOOR` 0.5 (`:2108`); the `ndb` names (`:2115`); the lines (`:2130–2164`), with `{verb}` and `{noun}` in `MISS`, `DODGED`, `PARRIED` and `STRIKE`; `Intent` (`:2180`) — marker, target, leap; `intent_of` (`:2194`); `attackers_of` (`:2214`); `_may_strike_free` (`:2240`), which a hold refuses; `disengage` (`:2256`); `opening_wait` (`:2292`); `_put_off` (`:2332`); `lies` (`:2345`); `tactics_of` (`:2413`); `_may_attack` (`:2451`); `begin` (`:2469`), which tells the target last, `at_attacked`; `turn_to` (`:2510`); `_words` (`:2644`); `_say` (`:2652`); `_beat` (`:2739`), with the leap's flag read and written at `:2789`. `commands/melee_commands.py`, 327 lines: `CmdAttack` (`:133`), `CmdStop` (`:195`), `CmdTactics` (`:257`). `tests/test_melee_census.py`: the two files it reads by name (`FIGHT`, `:74`), the slot's (`:230`).

**The slot.** `world/timed_actions.py`: `start` (`:127`), `is_current` (`:204`), `claim` (`:235`), `interrupt` (`:267`).

**A creature's turn.** `world/creature_turn.py`, 780 lines: `HOME_WAIT` 300 (`:120`), `WARNING_WAIT` 5 (`:154`), `RANGE_CATEGORY` (`:177`); `attacked` (`:185`) starts nothing while the creature's slot holds anything — *a warning stands, and the attacker comes first when it falls due*; `going_home` (`:262`), `arrived` (`:292`); `look_about_soon` (`:353`); `_look_about` (`:380`), which goes at once for prey that attacks it; `came_in` (`:418`), the arrival's stamp, a room and a count; `choose_prey` (`:449`); `warn` (`:486`); `_after_warning` (`:503`); `_engage` (`:550`); `next_target` (`:569`); `range_of` (`:601`), `_inside` (`:618`); `left` (`:625`), called by `Room.at_object_leave`; `_pursue` (`:674`), which chooses again on arrival and engages with a new Initiative.

**Gear.** `world/gear.py`: `_weapon_row` (`:170`), fourteen fields, none writable; the rows (`:231`) with `target_shield` (`parries_ranged`), `bow` and `sling` (`:249–259`), both with `damage_modifier`, `range_m` and `load` 1, the sling one-handed and the bow two; `_prototype_key` (`:277`); `weapon` (`:308`); `WEAPON_WEAR_PER_USE` 1 (`:505`); `wear_weapon` (`:522`); `damage_weapon` (`:542`); `usable` (`:575`); the line in `look` (`:645`), with Range and Load; `held` (`:781`). `world/combat_styles.py`: `STYLES` (`:79`), `style_bow` (`:101`) and `style_sling` (`:105`), each `second: None` and `ranged: True`; `RANGED_PAIR` (`:117`).

**Goods and the craft.** `world/prototypes.py`: `CLAY_BANK` (`:450`), four lumps, one every 3 600 game seconds; `SLING_BULLET` (`:466`), aliases `bullet`, `enc` 0, its comment saying *SINK: none*; `WOLF` (`:518`), two Combat Actions, Strike Rank 12, *aggressive*, `leaps` (`:539–557`); `SLING` (`:1022`), repair data (`:1034–1035`); `BOW` (`:1073`). `world/recipes.py`: `BandageRecipe` (`:189`), two outputs (`:204`); `BowRecipe` (`:643`); `SlingBulletRecipe` (`:799`), one lump, one bullet, twenty seconds, a product at every attempt. `world/crafting_base.py`: `consume_policy` (`:96`); `QUALITY_BY_TIER` (`:144`) — critical 100, success 100, failure 50, fumble 25; `_quality_for` (`:261`), a critical adding `crit_score`; `spawn(*self.output_prototypes)` (`:435`); `post_craft` (`:452`); the `craft` line (`:486`), whose `product` lists every product's key. `world/material_registry.py:232`: `feather`, no source. `world/encumbrance.py`: `SMALL_ITEMS_PER_ENC`.

**Commands that move things.** `commands/inventory_commands.py`: `CmdInventory` (`:59`); `CmdGet` (`:130`), **a subclass of the containers contrib's `CmdContainerGet`**, wrapping its `func`; `CmdPut` (`:166`). `commands/default_cmdsets.py:223` adds it. `drop` and `give` are not replaced: the character cmdset has Evennia's.

**Rooms and the seed.** `world/seed_data.py`: nine rooms (`:95–242`), Game Trail (`:194`), The Hollow (`:210`), The Den (`:226`), the fields listed in the module's docstring (`:50–72`). `world/seeding.py`: `_seed_rooms` (`:150`) skips a room it finds and writes `is_haven` only where it is True (`:160`). `typeclasses/rooms.py`: `at_object_receive` (`:381`), `at_object_leave` (`:424`). `world/haven.py:64`: `is_haven`, the one reader of the Attribute.

**The bodies and the log.** `typeclasses/creatures.py`: `fighting_with` (`:216`), `at_pre_move` (`:290`), `at_attacked` (`:354`), `fumble_table` (`:428`), `apply_health_damage` (`:479`) with `HOW_BLOW` written in (`:513`), `at_death` (`:516`), the `slay` line (`:598–607`). `typeclasses/characters.py`: `get_search_result` (`:850`), `fighting_with` (`:1224`), `at_attacked` (`:1357`), `may_be_surprised` (`:1392`), `fumble_table` (`:1421`), `apply_health_damage` (`:2036`), `at_pre_move` (`:2562`). `world/creature_wounds.py`: `HOW_BLOW`, `HOW_WOUNDS`, `HOW_HUNT` (`:128–130`), the alarm's death (`:543`). `world/activity_log.py`: fourteen `KINDS` (`:60–77`). `world/activity_report.py`: `PAIR_HOW` (`:85`), `aggregate` (`:228`), `render` (`:335`); no Evennia and no game module imported. `world/help_entries.py`: three topics built by functions of their own modules (`:33–37`). `commands/hunting_commands.py`: `NO_QUARRY` (`:38`), `CmdHunt` (`:41`); not to be changed.

**Evennia 6.1.0.** `commands/default/general.py`: `NumberedTargetCommand` (`:384`) parses a leading number into `self.number`; `CmdGet` (`:422`) searches with `stacked=self.number` (`:445`); `CmdDrop` (`:485`) and `CmdGive` (`:545`) likewise. `objects/objects.py:656`: `get_stacked_results` stacks only when `stacked` is above 0 and there are several results, and checks that they are identical. `contrib/game_systems/containers/containers.py`: `CmdContainerGet` (`:152`) inherits Evennia's `CmdGet`, so the number is parsed, and its own `func` searches `caller.search(self.lhs, location=location)` (`:189`) — **no `stacked`**; `CmdPut` (`:227`). `contrib/game_systems/crafting/crafting.py:873`: `spawn(*self.output_prototypes)`, which the project's `do_craft` replaces with its own call.

**The Projectile note's §17,** read row by row: its rows for the hunt (`commands/hunting_commands.py:26`, `:84–106`, `:152`), the creature (`typeclasses/creatures.py:48`, `:61–112`), the timed actions, the damage chokepoint (`typeclasses/characters.py:1184`), the goods and the recipes have all moved, as its Rev 3 note says; the anchors above are where each stands now. Its row *Seeded rooms: six* is nine since DR.

**The book.** Core p. 110, *Ranged Weapon Ammunition*: *Sling bullets (10)*, AP/HP 1/1, ENC —, 5 CP; and above the table, of stone or lead bullets, that they *can be retrieved rather easily*. In the project's extracted text the page number stands before the page.

**Not read:** `Room.at_object_leave` for a body that is deleted, and whether a death's move runs it; the order of two delayed calls due at the same time (OQ-DR7); `world/treatment.py` beyond its one call of the door; the Tone Guide's §8 against any draft line here; `typeclasses/characters._cause_of`, which PJ-T1 reads for what a `death` line can say.

---

## 4. What was run

**The catalogue loop,** 74/0 before this document and 75/0 with it.

**Twenty identical bullets, on the game's own commands** (PJD10). `tools/sim/probe_pj_stack.py`, at `6cccdcf`, Evennia 6.1.0 installed from `requirements.txt`: `evennia test --settings settings.py tools.sim.probe_pj_stack`. The game's `CmdGet`, `CmdPut` and `CmdInventory`, Evennia's `CmdDrop` and `CmdGive`, the `sling_bullet` and `sack` prototypes; the probe's own are the loop that spawns and the prints.

| Typed | What happened |
| --- | --- |
| `inventory`, twenty carried | *20 sling bullets*, one row; *Carrying 1/20 ENC* |
| `drop 5 bullet`, `drop 5 sling bullet` | five dropped |
| `drop 5 bullets`, `drop 5 sling bullets` | one dropped, or *You aren't carrying sling bullets.* |
| `give 5 bullets to …` | *You aren't carrying bullets.* |
| `drop bullet` | a list of twenty, nothing dropped |
| `get bullet`, `get 5 bullet`, twenty on the floor | a list of twenty, nothing taken |
| `get bullet from sack`, `put bullet in sack` | a list, nothing moved |
| `get 1-bullet` | one taken |
| Evennia's own `get 5 bullet` | five taken |

So the engine's stacked search works in the game, through `drop` and `give`, with a number and in the singular; the game's `get` and `put` never use it; and no command takes one of twenty with no number. `caller.search("bullet", stacked=5)` from a character answers five, so the project's search (`get_search_result`) does not stand in the way.

**A shield in a slinger's other hand** (PJD11). `python3 -I tools/sim/archer_sim.py . shield`, on `wolf_sim.py`'s bodies and the project's dice, 8 000 fights a cell, read at `6cccdcf`. **A model, not the game's code.** A slinger alone, loaded, a step from the wolf; she parries the bite with the shield at her best style that names one and shoots at the sling's; no Combat Action for the shield. The first run had her on *guarded* alone and showed the shield *worse* than none, and was traced before it was believed: keeping a Combat Action to parry with, at a pool of two, she almost never has the two a shot's beat asks for. Both tactics were then run. The wolf goes down, in fights in a hundred:

| Sling | No shield | Shield, *guarded* | Shield, *aggressive*, the shield at 22 / 50 / 75 |
| --- | --- | --- | --- |
| 22 | 0.2 | 0.1 | 0.2 / 0.3 / 0.5 |
| 50 | 1.5 | 0.3–0.5 | 1.8 / 2.7 / 4.1 |
| 75 | 4.3–4.9 | 1.0–1.4 | 5.5 / 8.8 / 13.6 |

Shots loosed in a fight: 1.8 to 1.9 on *guarded*, 2.7 to 3.9 on *aggressive*. The best cell, 13.6 for a slinger at 75 with a shield at 75, is what a shield-bearer at 50 alone has with a club (Combat Design §4.19: 13). The model has no fumbles, no terms of p. 141 and no aim; PJ-T24 runs the same on the game's own code.

**The opening waits, from the fight's own formula** (PJD12). `opening_wait` is `ROUND_SECONDS × (INITIATIVE_TOP − (1D10 + Strike Rank)) / INITIATIVE_TOP`, never under `OPENING_FLOOR` and never before the body's hold (`world/melee.py:2292`). Worked out, not run:

| Body | Least | Mean | Most |
| --- | --- | --- | --- |
| The wolf, Strike Rank 12 | 1.33 s | 2.08 s | 2.83 s |
| A character, INT 11 and DEX 11, no armour | 1.50 s | 2.25 s | 3.00 s |

A slinger who walks loaded into an open room where a wolf stands, and types `shoot` after two seconds, looses at about 4.3 seconds. The wolf saw her at the arrival and stands in its round of warning, five seconds. **The shot does not end the warning:** `creature_turn.attacked` starts nothing while the slot holds anything, so the wolf answers when the warning falls due, then waits its opening — never before the hold the Evade wrote — then closes a step, at about 7 seconds, and leaps at about 9.5. PJ6 reckoned *its Initiative and a beat*; the edge is some seconds kinder to the shooter than that. PJ6's rules do not lean on the time: they say what the wolf does once the shooter is gone.

**Not run:** PJ6's three rules, there being no code for them (PJD12; PJ-T18); anything of `shoot`, `load` or `aim`; a slinger and a shield on the game's own code (PJ-T24); the batch at each outcome (PJ-T4).

---

## 5. Dependency graph

```
PC1  T1 ─> T2      T3      T4      T5 ─> T6      T7        (none needs another slice's task)
PC2  T3 ─> T8 ─> T9 (T1) ─> T10 ─> T11 ─> T12
PC3  T7 ─> T13 ─┬─> T14 (T11) ─> T15 (T12)
                ├─> T16
                └─> T17            T14–T17 ─> T18
PC4  T12 ─> T19    T13, T12 ─> T20    T9 ─> T21    T9, T10 ─> T22    T12 ─> T23    T14 ─> T24    T20, T17 ─> T25
PC5  T26 ─> T27a ─> T27b
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): PJ-T1 PJM1–PJM4, T2 PJM5–PJM9, T3 PJM10–PJM14, T4 PJM15–PJM20, T5 PJM21–PJM26, T6 PJM27–PJM30, T7 PJM31–PJM35, T8 PJM36–PJM40, T9 PJM41–PJM48, T10 PJM49–PJM53, T11 PJM54–PJM61, T12 PJM62–PJM67, T13 PJM68–PJM74, T14 PJM75–PJM81, T15 PJM82–PJM85, T16 PJM86–PJM88, T17 PJM89–PJM92, T19 PJM93–PJM96, T20 PJM97–PJM104, T21 PJM105–PJM109, T22 PJM110–PJM116, T23 PJM117–PJM118, T25 PJM119–PJM121. PJ-T18 and PJ-T24 are probes and have none.

**Between PJ-T12 and PJ-T14 a sling is a club that cannot parry:** there is no distance, the wolf stands beside the shooter after the first shot, and every room is as the den will be (PJD2). **Between PJ-T12 and PJ-T22 a fumbled shot is a plain miss.** **Between PJ-T12 and PJ-T19 a sling is loaded only inside a fight.** **A shield's parry of a shot is built at PJ-T9 and reached by no play:** no creature shoots (PJ10 (5)) and player against player is closed (PV1), so `parries_ranged` is proven by tests and `py`, as the player's defence was in ML until DR. Nothing is merged between them.

**The names below are proposals** — the functions, the fields, the Attributes, the constants, the lines' own wording. Each is taken at its task's STOPP 0, the wording against the Tone Guide. **Each task's *In-game check* says what is done and what is seen; the whole line is written and tried through `CmdPy` in the sandbox at the task** (lessons 502, 509, 553, 554). **A *Shipped* line is written in the task's own turn.**

---

## 6. Component PC1 — What the older modules owe

### Task PJ-T1 — The door's word
- **Goal:** `apply_health_damage` takes `how` on both kinds of body, and a creature that dies at the door of a shot's damage is logged `how: shot` (PJ12, PJD15).
- **Dependencies:** none.
- **Approach:** `HOW_SHOT` beside the three in `world/creature_wounds.py`. `how=None`, keyword-only, on both doors; the creature's reads None as `HOW_BLOW` and hands the word to `at_death`; the character's takes it, and what its `death` line writes of it is this task's STOPP 0 (OQ-PJ7; `_cause_of` read first). No caller gives the word yet. The test that holds the bodies' answers to one form gains it.
- **Testing:** the door with no word, with `shot`, with a word it does not know; the `slay` line's `how` each way; a death by the alarm still `wounds`; the two signatures equal; `treatment` and the survival ticker unchanged.
- **Red before green:** the door called with `how="shot"` raises `TypeError`.
- **Mutations (PJM1–PJM4):** the word dropped before `at_death`; None read as `shot`; the character's door refusing the keyword; `HOW_SHOT` equal to `HOW_BLOW`.
- **In-game check:** a creature killed through `py` with the word, and its `slay` line read from the log.
- **Commit:** `feat(wounds): the damage call says how (PJ12)`

### Task PJ-T2 — The report: `shot` in the pair, and what was crafted
- **Goal:** the activity report counts a creature shot dead as slain in a fight, and shows the crafts and the products of each recipe (PJD16).
- **Dependencies:** PJ-T1.
- **Approach:** `"shot"` in `PAIR_HOW`. A view *crafted, by recipe* in `aggregate` and `render`, from each `craft` line's `recipe` and the length of its `product`; its heading says that it counts what was made and not what was used. Fields read defensively, as the module's notes have it; no import added.
- **Testing:** a `slay` line with `shot` in the pair and in its own column; a `hunt` still outside; craft lines with one, ten and no product; a malformed `product`; the subprocess test that the module loads neither framework.
- **Red before green:** a log with one wolf shot dead, and the pair reading *slain 0*.
- **Mutations (PJM5–PJM9):** `shot` left out of `PAIR_HOW`; `hunt` let in; products counted as crafts; a craft with no product not counted as a craft; a malformed line raising.
- **In-game check:** the report run on the work database's log, the new view read against the `craft` lines.
- **Commit:** `feat(report): a shot in the pair, and what was crafted (PJ12)`

### Task PJ-T3 — The ammunition's table, and a launcher's row
- **Goal:** `world/gear.py` says which kind of ammunition a launcher takes and what an item of ammunition is, and reads what a body carries of a kind (PJ8, PJ9 (2), PJD8).
- **Dependencies:** none.
- **Approach:** `ammunition` on `_weapon_row`, `"bullet"` for the sling and `"arrow"` for the bow; the two words of a launcher's row (PJD13 (1)). A table of ammunition by prototype key, `sling_bullet` of the kind `"bullet"` and spent; readers for an item's row, for whether a kind has any row at all, and for the items of a kind among what a body carries itself — not in a container it carries (PJ7 (4)). The line in `look` for a launcher says what it takes. The comment in `SLING_BULLET` corrected when PJ-T10 makes the shot its sink.
- **Testing:** every weapon row has the field; the sling's kind has a row and the bow's has none; a bullet in the hand, in the pack and in a sack the body carries; a deleted item; the `look` line.
- **Red before green:** `gear.weapon(sling)["ammunition"]` raises `KeyError`.
- **Mutations (PJM10–PJM14):** the bow's kind given a row; a bullet in a carried sack counted; the kind compared with the prototype's key; a row writable; the `look` line showing the kind for a club.
- **In-game check:** `look sling` and `look bow`.
- **Commit:** `feat(gear): what a launcher takes, and what a bullet is (PJ8, PJ9)`

### Task PJ-T4 — The batch
- **Goal:** a lump of clay gives ten sling bullets at a success, and the number follows the quality the outcome stamps (PJ7 (3), PJD9).
- **Dependencies:** none.
- **Approach:** a hook in `world/crafting_base.py` that answers the products for an outcome, its default `output_prototypes` as written; `do_craft` spawns what it answers. `SlingBulletRecipe` answers one bullet for every ten points of `_quality_for`, rounded down and never under one. The bullet's aliases gain `bullets` and `sling bullets` (PJD10 (3)). The recipe's docstring says what it now does. The craft's line of text for ten of a thing read against `output_phrase`.
- **Testing:** the four outcomes — 2, 5, 10, and a critical at a skill of 50 and of 100; every other recipe's products unchanged, the bandage's two among them; the `craft` line's `product` as long as the batch; a batch set down when the crafter is overloaded.
- **Red before green:** a lump crafted at a success, and one bullet in the hand.
- **Mutations (PJM15–PJM20):** the default hook answering one; a fumble giving none; the rounding up; the quality read before the critical's bonus; the bandage following the hook's rule; the alias on the prototype's key and not its aliases.
- **In-game check:** `craft sling bullet` four times on the work database, the counts and the `craft` lines read.
- **Commit:** `feat(crafting): a batch that follows the craft's outcome (PJ7)`

### Task PJ-T5 — `get` and `put` take a number
- **Goal:** `get` and `put` move a number of identical things, in both of `get`'s forms, and one where no number is given and every match is identical (PJD10).
- **Dependencies:** none.
- **Approach:** the game's `CmdGet` and `CmdPut` get a `func` of their own, in the contrib's order — the container's `get_from` lock, the item's `get` lock and `at_pre_get`, `at_pre_get_from`, the move — searching with `stacked`, the number given or one; the ceiling's refusal and its dropped line kept (W2.2 Q3, W4.2 Q2). Each object is moved for itself, so a load that fills stops the rest, and the line says how many moved. `tools/sim/probe_pj_stack.py` run again.
- **Testing:** twenty on a floor: none, 5, 25, 0; from a sack and from a corpse inside its grace; unlike things under one word; an item's refusal in the middle of a stack; the ceiling met at the third of five; the lines' numbers and plurals.
- **Red before green:** `get 5 bullet` and a list of twenty.
- **Mutations (PJM21–PJM26):** the number ignored; none taken as all; a lock asked of the first of a stack alone; the ceiling's refusal said five times; `put` stacking unlike things; `get … from` searching the room.
- **In-game check:** twenty bullets through `py`, then `get 5 bullet`, `put 5 bullet in sack`, `get bullet from sack`.
- **Commit:** `feat(inventory): get and put take a number (PJ7)`

### Task PJ-T6 — `drop` and `give`: one of many
- **Goal:** `drop` and `give` with no number move one of identical things, and never list them (PJD10 (2)).
- **Dependencies:** PJ-T5.
- **Approach:** a subclass of each of Evennia's two, in `commands/inventory_commands.py` and the character cmdset, that reads no number as one; nothing else of theirs is changed. BACKLOG *A multimatch lists every candidate as 1- and hides the caller* read against it. The probe run a last time, every row now a move.
- **Testing:** `drop bullet` among twenty; `give bullet to` another; unlike things under one word; a number still honoured; a worn thing and a held thing as today.
- **Red before green:** `drop bullet` and a list of twenty.
- **Mutations (PJM27–PJM30):** no number read as all; unlike things stacked; `give` left on Evennia's; a held launcher dropped with its bullets.
- **In-game check:** `drop bullet`, `give bullet to Tester2`, `drop 5 bullets`.
- **Commit:** `feat(inventory): drop and give take one of many (PJ7)`

### Task PJ-T7 — A room's start
- **Goal:** `world/distance.py` exists with the steps and a room's start, the seed has `start_distance`, and The Den is *close* (PJ2 (2), (3), PJ6 (5), PJD5).
- **Dependencies:** none.
- **Approach:** the module with its docstring: the steps as ordered data, *close* and *open*, and one reader of `room.db.start_distance` that answers *open* for no room, no Attribute and a word that is no step, the last logged. The seed's field in `world/seed_data.py`'s docstring and on The Den; `_seed_rooms` writes it where it is given. A census, in `haven`'s form, that no other module reads the Attribute. No table and no writer yet.
- **Testing:** the reader on each of the nine seeded rooms; a room made by hand; a word that is no step; the seeder on an empty database and on one that has the rooms; the census with a planted line.
- **Red before green:** `distance.start(den)` answers *open*.
- **Mutations (PJM31–PJM35):** a missing Attribute read as *close*; the steps' order turned; the field written on every room; an unknown word raising; the reader asking the room's key.
- **In-game check:** the reader through `py` on The Den and on The Hollow, on a database seeded fresh.
- **Commit:** `feat(distance): a room says where a pair begins (PJ2)`

---

## 7. Component PC2 — The thin shot

### Task PJ-T8 — What a body shoots with
- **Goal:** the fight can ask a body what it shoots with, apart from what it fights with (PJD11 (3)).
- **Dependencies:** PJ-T3.
- **Approach:** a reader in `world/melee.py`, in `from_hands`'s form: the first usable launcher the hands hold, the right before the left, its ranged style (`combat_styles.STYLES`), and the next item of its kind the body carries; None for a body with none. A creature's body answers None (PJ10 (5)), by the same name on both (MLD8). `from_hands` and `fighting_with` are not changed.
- **Testing:** a sling alone; a sling and a shield, each hand; a broken sling; a bow, whose kind has no item; a useless arm; a creature; `from_hands` answering as before in every case.
- **Red before green:** a slinger asked what it shoots with, and no such reader.
- **Mutations (PJM36–PJM40):** a broken launcher answered; the left hand first; the shield answered as the launcher; `from_hands` changed for a sling; a creature answering its bite.
- **In-game check:** the reader through `py` with a sling, with a sling and a shield, with a bow.
- **Commit:** `feat(melee): what a body shoots with (PJ8)`

### Task PJ-T9 — The exchange takes a shot
- **Goal:** `exchange` resolves a shot as it resolves a blow, with PJ5's three differences, and tells the door (PJ5 (1), (2), PD1, PJ12, PJD3).
- **Dependencies:** PJ-T1, PJ-T8.
- **Approach:** `exchange` is told the act. For a shot: the attacker's skill is the launcher's style, made a trait at its first use; the defence parries only with an item whose row has `parries_ranged`, else Evades, else none (`_parry_with`, `_defence`); the Damage Modifier is added only where the row says so; the door is called with `how` the shot's. Everything else is the road as it stands — the manoeuvres, the location, the armour, the hold, what is learned. The launcher's two words reach the lines (PJD13 (1)). No projectile is taken and nothing is worn yet. **Heavy: split at its STOPP 0 if the defence and the damage do not fit one chat.**
- **Testing:** a shot at a creature that Evades, at one with no Combat Action, at a helpless body; a shield-bearer with a target shield and one with a plain parrying weapon, by `py`'s road; the Damage Modifier with and without; the sling's style improving; the `slay` line; a blow resolving as before in every test of the exchange.
- **Red before green:** a shot through the exchange, and the attacker's roll made on Unarmed.
- **Mutations (PJM41–PJM48):** the shot rolled on the close style; a club parrying a shot; the target shield refused; the Damage Modifier added to every shot; the word not handed to the door; the manoeuvres skipped for a shot; Evade's price not written; a blow's defence read by the shot's rule.
- **In-game check:** a shot at the wolf through `py`, the lines read by both and the room.
- **Commit:** `feat(melee): the exchange takes a shot (PJ5)`

### Task PJ-T10 — A bullet spent, a launcher worn
- **Goal:** every shot loosed deletes its bullet, where the bullet's row says so, and wears the launcher, hit or miss (PJ9, PJ10 (1), PJ4 (4)).
- **Dependencies:** PJ-T3, PJ-T9.
- **Approach:** at the moment of loosing, inside the one synchronous call and before the door (ML6): the projectile read again and taken, a shot with none being no shot and costing nothing; the launcher worn one use whatever the roll says — an addition to ML13 for a launcher, the weapon's wear at a hit not counted a second time. `SLING_BULLET`'s comment names its sink. A launcher at a condition of 0 is held and not usable, as today.
- **Testing:** a hit, a miss, an Evade won and a fumble each spend one bullet and one use; the last bullet; a bullet dropped between the load and the shot; a row that is not spent, planted; a sling worn to 0 in the shot; a club's wear unchanged.
- **Red before green:** ten shots, and ten bullets still carried.
- **Mutations (PJM49–PJM53):** the bullet kept at a miss; the launcher worn at a hit alone; the wear counted twice at a hit; the bullet deleted after the door; a row not spent deleted.
- **In-game check:** ten shots through `py`, the bullets counted and the sling's condition read.
- **Commit:** `feat(melee): a bullet is spent and a sling wears (PJ9, PJ10)`

### Task PJ-T11 — Loaded, and the beat that loads or looses
- **Goal:** a fight whose act is a shot does one thing a beat, loads or looses, on the loaded mark (PJ4 (1)–(4), PJD7 (1)).
- **Dependencies:** PJ-T10.
- **Approach:** the `Intent` carries its act. The loaded mark in `ndb`, with one writer and one reader that counts it only while the body holds the launcher it names, usable. In `_beat`, where the act is a shot and the beat may act (`_may_attack`): not loaded, a Combat Action spent and the mark written, a line to the shooter alone (PJD13 (2)); loaded, the shot, the mark cleared. A body that carries none of the kind: the fight ends with its line, as `GONE` ends one — the wording and whether the last shot's beat says it are this task's STOPP 0. A reload empties the mark by being `ndb`. **Heavy: the mark and the beat may be two.**
- **Testing:** the two beats of a shot; the tactics' gate at each; the hold; the launcher changing hands, dropped, broken, given away and taken back; the bullets ending at the load and at the loosing; a blow's fight beating as before; the census.
- **Red before green:** a fight with a shot as its act, and a shot at every beat.
- **Mutations (PJM54–PJM61):** a shot at every beat; the load free of a Combat Action; the mark kept after the shot; the mark counted for another launcher; the mark counted in the other body's hand; the fight going on with no bullet; the loading said to the room; `_may_attack` not asked at the load.
- **In-game check:** a fight begun through `py` with a shot as its act, timed by the lines.
- **Commit:** `feat(melee): a beat loads and a beat looses (PJ4)`

### Task PJ-T12 — `shoot`
- **Goal:** a player types `shoot <target>`, and a fight begins whose act is the shot (PJ3 (1), PJ4, PJ8, CS3).
- **Dependencies:** PJ-T11.
- **Approach:** `CmdShoot` in `commands/melee_commands.py`, asking MLD2's questions in `attack`'s order by the same helpers, each refusal spending nothing: the body's own, the search, the room, the guard, then what it shoots with — no launcher, a launcher whose kind no item is of (the bow's line, PJD8 (3)), none of the kind carried — then the slot. It begins as `attack` does (`melee.begin`), the target told; a running fight turned to another target keeps its act, and `shoot` in a fight of blows, or `attack` in a fight of shots, changes the act at the next beat. Its docstring is its help. Added to the character cmdset.
- **Testing:** each refusal and that it spends nothing; a rabbit that flees the shot; a wolf that turns on the shooter; the bow; no bullet; a haven; the act changed in a running fight; `stop`.
- **Red before green:** `shoot wolf`, and Evennia's *Command not available*.
- **Mutations (PJM62–PJM67):** the slot taken before the launcher is asked; the bow's line said for a sling with no bullet; the target not told; `shoot` in a haven; the act not changed by `attack`; a refusal spending a Combat Action.
- **In-game check:** `shoot wolf` in The Den with a sling and ten bullets: the lines, the bullets, the sling's condition — a slunga that shoots a wolf in a room.
- **Commit:** `feat(melee): shoot (PJ3, PJ4)`

---

## 8. Component PC3 — The distance

### Task PJ-T13 — The pair's table
- **Goal:** `world/distance.py` holds a pair's distance in its room, with one writer and one reader (PJ2 (1), (4), (5), PJD4).
- **Dependencies:** PJ-T7.
- **Approach:** a table in `room.ndb`, the pair's two ids to a step; the reader answers the room's start for a pair with no row and counts a row only while both stand in the room; the writer moves a pair a step nearer, sets it *close*, and strikes a body's rows. Whether a row carries the two arrival stamps of `creature_turn.came_in` — so that an old row is never counted — and where the stamp then lives, is this task's STOPP 0 (PJD4's finding); `Room.at_object_leave` strikes a leaver's rows either way. The census: one function writes the table. Nothing reads the distance yet.
- **Testing:** a pair with no row in an open room and in the den; a step nearer, and never past *close*; three bodies at three distances; a body that leaves and comes back, by the hook and by a move with no hook; a body deleted; a reload, by emptying `ndb`.
- **Red before green:** a pair asked for its distance, and no such reader.
- **Mutations (PJM68–PJM74):** the pair keyed with an order; a row counted with one body gone; a step past *close*; a leaver's rows kept; the writer moving every pair in the room; an old row counted after a return; the reader writing.
- **In-game check:** the reader and the writer through `py` on two bodies in The Hollow.
- **Commit:** `feat(distance): a pair's distance, in its room (PJ2)`

### Task PJ-T14 — The step, and the leap that waits
- **Goal:** a body whose act is a blow closes a step for a Combat Action where it would have struck, and a creature's leap comes when it is there (PJ3 (2)–(5), PJD6).
- **Dependencies:** PJ-T11, PJ-T13.
- **Approach:** in `_beat`, after the hold and `_may_attack`: an act that is a blow and a pair not *close* is a step — a Combat Action, the writer, a line to the two (PJD13 (3)), no exchange. `intent.leap` is read and written False only on a beat at which the pair stands *close*. A shot asks for no step. The order against a body that lies is this task's STOPP 0. `help attack` gains its sentence (PJD14 (3)). **Heavy: the step and the leap may be two.**
- **Testing:** the wolf closing on a shooter in an open room, then leaping; in the den, no step; a player's `attack` across an open room; *guarded* with a pool of two; a wolf put off by Evade's price; a wolf that lies; a third body that has no free blow; a rabbit's flight unchanged.
- **Red before green:** a wolf shot in The Hollow, and its bite at its first beat.
- **Mutations (PJM75–PJM81):** the step free of a Combat Action; an exchange in the step's beat; the leap spent on the step; a step taken in the den; a shot made to close first; the step said to the room; the tactics not asked.
- **In-game check:** `shoot wolf` in The Hollow, the wolf lured there first: the step, the leap, the shots between.
- **Commit:** `feat(melee): a step closed, and a leap that waits (PJ3)`

### Task PJ-T15 — The free attack needs reach
- **Goal:** a body that walks out is struck free only by an attacker that reaches it: a close attacker strikes, a loaded shooter shoots, a wolf a step away has nothing (PJ6 (4), SR3).
- **Dependencies:** PJ-T12, PJ-T14.
- **Approach:** `_may_strike_free` asks the pair's distance and the attacker's act: a blow needs *close*; a shot needs the loaded mark, and is a shot — the bullet spent, the mark cleared. `disengage` hands the act to the exchange. The pending call is not moved, as today.
- **Testing:** a leaver with a wolf *close* and with one a step away; a loaded slinger and an unloaded one as the attackers; a slinger whose target walks out while she aims (PJD7); the hold still refusing; a leaver felled by the free shot.
- **Red before green:** a rabbit walks out of an open room past a player who attacks it from a step away, and is struck.
- **Mutations (PJM82–PJM85):** a blow struck free from a step away; an unloaded shooter shooting; the free shot keeping its bullet; the mark kept after the free shot.
- **In-game check:** a rabbit shot as it flees, and one that flees an `attack` begun across an open room.
- **Commit:** `feat(melee): the free attack needs reach (PJ6)`

### Task PJ-T16 — A pursuer arrives close
- **Goal:** a creature that arrives in pursuit stands *close* to its prey (PJ6 (2)).
- **Dependencies:** PJ-T13.
- **Approach:** `creature_turn._pursue`, arrived and before it chooses, sets the pair *close* through the distance's writer; to any other body in the room it stands at the room's start.
- **Testing:** a wolf that follows its prey from the den into The Hollow, *close* to the prey and *open* to a second player who waits there; a pursuit that does not arrive; a prey that has walked on.
- **Red before green:** a wolf follows a slinger into The Hollow and stands *open* to her.
- **Mutations (PJM86–PJM88):** *close* to every body in the room; the row written before the move; the prey's row written for a creature that stayed.
- **In-game check:** a slinger walks from the den to The Hollow, a second player waiting there: who has a shot at a distance.
- **Commit:** `feat(creature_turn): a pursuer arrives close (PJ6)`

### Task PJ-T17 — A creature that cannot reach its attacker goes home
- **Goal:** a creature whose attacker leaves its range goes home at once, not after `HOME_WAIT` (PJ6 (3); an addition to DR7 (4)).
- **Dependencies:** PJ-T13.
- **Approach:** in `creature_turn.left`, for an attacker of a creature with a temper whose exit leads out of its range: the creature's fight is given up and its walk home set with no wait, where today it stands until its beat finds the target gone and the look sets the wait. One with other prey in the room turns to it, as today. A creature that is home stays, having nothing to walk.
- **Testing:** a wolf on the Game Trail whose attacker steps east out of the range; the same with a second player in the room; a wolf in the den; a lame wolf; the walk's one move and the room's lines; the wait unchanged for a wolf that only lost its prey to a death.
- **Red before green:** a wolf stands on the Game Trail for five minutes after its attacker stepped out.
- **Mutations (PJM89–PJM92):** the walk set for an exit inside the range; a wolf with other prey sent home; the wait kept; a creature with no temper sent home.
- **In-game check:** a wolf lured to the Game Trail, its attacker stepping out and in.
- **Commit:** `feat(creature_turn): a creature that cannot reach its attacker goes home (PJ6)`

### Task PJ-T18 — The edge of a range, run (a probe)
- **Goal:** OQ-PJ4 is closed on the game's own code (PJD12).
- **Dependencies:** PJ-T14–PJ-T17.
- **Approach:** `tools/sim/probe_pj_edge.py` in `probe_dr1.py`'s form, on `feature/projectiles`: the game's `shoot`, the beat, the distance, `creature_turn.left` and `_pursue`, driven by a clock the probe moves; what is the probe's is said in its docstring. Three questions, each with its figures: a body that steps in, looses and steps out, a second and a third time; a body that runs from room to room inside the range with a loaded sling; a wolf put off by Evade's price and a body that walks out. A row in `tools/sim/README.md`. A gap found is a task before PC4, by a STOPP of its own.
- **Testing:** none of its own; it is not a test, and the suite does not find it.
- **Red before green:** not applicable.
- **Mutations:** none.
- **In-game check:** the first question done by hand on the work database, the wolf lured to the Game Trail.
- **Commit:** `test(sim): the edge of a range on the game's own code (PJ6)`

---

## 9. Component PC4 — The layers

### Task PJ-T19 — `load`, outside a fight
- **Goal:** a body can load its launcher with no fight running, and walk in loaded (PJ4 (3)).
- **Dependencies:** PJ-T12.
- **Approach:** `CmdLoad`, refusing as `shoot` refuses for the launcher and the ammunition, and in a running fight saying that the fight loads for itself; it writes the loaded mark through its one writer, takes no slot and no time, and tells the loader alone. Its docstring is its help.
- **Testing:** loaded and then `shoot`, the first beat a shot; loaded twice; the bow; no bullet; in a fight; the mark after a reload, a drop, a give.
- **Red before green:** `load`, and Evennia's *Command not available*.
- **Mutations (PJM93–PJM96):** `load` taking the slot; `load` spending a bullet; the mark written with no bullet carried; `load` in a fight writing the mark at once.
- **In-game check:** `load`, a walk into The Hollow, `shoot wolf`: the first line.
- **Commit:** `feat(melee): load (PJ4)`

### Task PJ-T20 — `aim`
- **Goal:** a body aims before its opening shot, a beat at a time to three, at the book's bonus (PJ4 (5), PJD7 (2), (3)).
- **Dependencies:** PJ-T12, PJ-T13.
- **Approach:** `CmdAim` begins a fight whose act is an aim: the slot and the `Intent`, the room told once (PJD13 (4)), the target *not* told. Each beat that may act counts one, to the ceiling of three, a line to the aimer alone; the beat never aims by itself, and `shoot` at the same target turns the aim into the shot, the bonus the critical range for each beat counted (p. 140), the target told as the shot is loosed. Walking and a blow that lands break it, the count gone; a second aim after the opening shot is refused. What an aim costs in Combat Actions is this task's STOPP 0, with the model's row beside it. Its docstring is its help. **Heavy: the command and the bonus may be two.**
- **Testing:** one, two, three and a fourth beat; the bonus at each; a rabbit that does not flee the aim and flees the shot; a wolf that looks about and goes for the aimer with no warning; a blow that lands, a blow that is parried; a walk; an aim after a shot; `stop`; the free shot at a target that walks out (PJ-T15).
- **Red before green:** `aim rabbit`, and Evennia's *Command not available*.
- **Mutations (PJM97–PJM104):** the target told at `aim`; a fourth beat counted; the bonus kept after the shot; a parried blow breaking the aim; a blow that lands not breaking it; the aim heard by the room at every beat; an aim allowed after the opening shot; the count kept through a walk.
- **In-game check:** `aim rabbit` in the Meadow, three beats, `shoot rabbit`.
- **Commit:** `feat(melee): aim, for the opening shot (PJ4)`

### Task PJ-T21 — Three groups of p. 141
- **Goal:** a shot's situational modifiers are the book's, for the three groups PJ5 builds (PJ5 (3)).
- **Dependencies:** PJ-T9.
- **Approach:** rows in `_ROWS`'s form that apply to a shot alone: the target's size; the target's condition, helpless +10 % and prone −20 %; the shooter's, prone −20 %. Within a group the worst term applies (Projectile RWP-L6). A blow's rows for a body that lies do not apply to a shot, and a shot's do not apply to a blow: `modifiers` is told the act. A helpless body is no automatic critical to a shot (HB1 is a blow's), the book's own difference.
- **Testing:** a rabbit's size and a wolf's; a helpless target, a prone one, both; a prone shooter; a blow's modifiers unchanged; the helpless body's automatic critical for a blow and not for a shot.
- **Red before green:** a shot at a rabbit at the same chance as at a wolf.
- **Mutations (PJM105–PJM109):** two terms of one group summed; a blow's prone bonus given to a shot; the size's term given to a blow; a helpless body an automatic critical to a shot; the shooter's prone term read from the target.
- **In-game check:** the modifiers through `py` for a shot at a rabbit and at a wolf that lies.
- **Commit:** `feat(melee): a shot's situational modifiers (PJ5)`

### Task PJ-T22 — The book's fumble table for a shot
- **Goal:** a fumbled shot rolls the Ranged Weapon Fumbles (PJ10 (2), (3)).
- **Dependencies:** PJ-T9, PJ-T10.
- **Approach:** a third table in `FUMBLES`'s form, chosen by the act and not by the body: *Disoriented* — no attack at the next Combat Action, the load and the aim lost; *Drop Weapon*, on the ground (MLD1); *Snare Weapon*, 1D3 Combat Actions; *Lose Weapon*, the launcher's condition 0; *Damage Weapon*, the shot's damage to the launcher past its Armour Points; *Hit Ally*, rolled again while PV1 holds; *Misfire*, the shot's damage to the shooter, through its door with the shot's word; *Bedevilled* and *Damned* as the close table's 19 and 20. The table's bands read on p. 131 at the task. A blow's fumble rolls its own table as before.
- **Testing:** each row forced by the die; a row that cannot apply rolled again; a sling at 0 mended by `repair`; a *Misfire* that kills the shooter, and its `death` line (OQ-PJ7); a blow's fumble unchanged; a creature's.
- **Red before green:** a fumbled shot, and a row of the close table.
- **Mutations (PJM110–PJM116):** the table chosen by the body; *Lose Weapon* deleting the sling; *Hit Ally* striking another; *Misfire* on the target; *Disoriented* keeping the load; *Snare* holding a round and not a count of Combat Actions; *Damage Weapon* taking the Armour Points off twice.
- **In-game check:** a fumble forced through `py` at each of three rows, the lines read.
- **Commit:** `feat(melee): a fumbled shot rolls the book's table (PJ10)`

### Task PJ-T23 — `attack`, with a launcher in the hand
- **Goal:** a body that begins a fight of blows with nothing in its hands but a launcher is told what strikes (PJ10 (4), PJD13 (5)).
- **Dependencies:** PJ-T12.
- **Approach:** one line to the attacker alone, once, when `attack` begins a fight and what it shoots with is a launcher while what it fights with is nothing; no command named. A slinger with a shield is told nothing, the shield striking. The line `attack` says of what is held outside the style read against it (`commands/melee_commands.py`).
- **Testing:** a sling alone; a sling and a shield; a bow; a sling and a club; the line once in a fight and again in the next.
- **Red before green:** `attack wolf` with a sling in the hand, and no word of what struck.
- **Mutations (PJM117–PJM118):** the line said to the room; the line said with a shield in the other hand.
- **In-game check:** `attack rabbit` with a sling alone in the hand.
- **Commit:** `feat(melee): what strikes when the hand holds a sling (PJ10)`

### Task PJ-T24 — A slinger and a shield, run (a probe)
- **Goal:** PJD11's figures are read on the game's own code (OQ-PJ6).
- **Dependencies:** PJ-T14.
- **Approach:** the model's `shield` row again as a probe on the branch, in `probe_dr1.py`'s form or as rows of `probe_pj_edge.py`: a slinger alone a step from the wolf, with no shield, with one on *guarded* and on *aggressive*. Where it and the model disagree the probe is right (`tools/sim/README.md`), and what it finds for *guarded* is what `help shooting` says. A figure that shows a gap is a STOPP of its own.
- **Testing:** none of its own.
- **Red before green:** not applicable.
- **Mutations:** none.
- **In-game check:** one fight by hand with a sling and a target shield, on each tactics.
- **Commit:** `test(sim): a slinger and a shield on the game's own code (PJ8)`

### Task PJ-T25 — The help
- **Goal:** `help shooting` says what the slice's commands cannot, and the three docstrings agree with what was built (PJD14).
- **Dependencies:** PJ-T17, PJ-T20.
- **Approach:** a function in the fight's module, in `death_contract.help_entry`'s form, that builds the topic from the constants — the steps' names, the ceiling of the aim, whether the bow's kind has an item — and `world/help_entries.py` lists it. Its five things as PJD14 (2) has them, no figure in it. The three docstrings and `help attack` read once more against the code. The wording against the Tone Guide.
- **Testing:** the topic loads, and the other three with it; its text follows a constant that is changed; the bow's sentence gone when a row of the kind `"arrow"` is planted; no line of `commands/hunting_commands.py` changed, by `git diff`.
- **Red before green:** `help shooting`, and no such topic.
- **Mutations (PJM119–PJM121):** the bow's sentence kept when an arrow has a row; the steps' names written in and not read; an import that fails, taking `help death` with it.
- **In-game check:** `help shooting`, `help shoot`, `help load`, `help aim`, `help attack`, `help death`.
- **Commit:** `feat(help): shooting (PJ11)`

---

## 10. Component PC5 — Close-out

### Task PJ-T26 — Protocol, suite and merge
- **Approach:** the whole suite once, in parallel (`ForkTestRunner`); the in-game protocol on the work database, written at the task from each task's *In-game check*: a slinger alone and a slinger beside a shield-bearer, the den, The Hollow and the edge. The Alpha Runbook's §7 gains one entry for a database made before the tag, written and tried through `CmdPy`: The Den's `start_distance` (PJD5 (4)); nothing is needed for the ammunition, the batch or the commands, which are code. The merge by a merge commit through a PR; whether it is tagged is asked at the task, as OQ-ML7 was.

### Task PJ-T27 — Documentation
- **Approach:** two commits, as DR-T27 was. **(a) The designs:** this document's text follows what was built; Combat Design §4.19, §5 and §7 dated; Combat Decomposition row 12 and the Status line; the Projectile note. **(b) The references, the registers and the lessons:** Testing Reference, Evennia Reference (the containers contrib's `get` and the stacked search), System Map, Source/Sink Ledger (clay's sink, the bullet), `AGENTS.md`, the material registry's `sling_bullet`, BACKLOG, roadmap, README, HANDOFF, and the lesson candidates not yet in the register.

---

## 11. Open questions (each with what closes it)

- **OQ-PJ1** (a shot into a close fight), **OQ-PJ2** (a launcher as an improvised weapon) and **OQ-PJ3** (a third step) stand as the Combat Design §7 has them. PJD13 (5) gives OQ-PJ2 a line and does not close it.
- **OQ-PJ4 — The edge of a range, in the game's own code.** Narrowed by PJD12: its times are worked out (§4), and its three questions are PJ-T18's. **Closes at:** PJ-T18.
- **OQ-PJ5 — Are ten bullets a lump, and twenty seconds, right?** Starting values (PJD9). **Closes at:** the alpha's `craft` and `slay` lines, read in the report's new view; or the rebalancing of the craft's times.
- **OQ-PJ6 — A slinger and a shield on the game's own code.** The model's first figures (PJD11). **Closes at:** PJ-T24.
- **OQ-PJ7 — What a character's `death` line writes of a shot.** The one shot that can kill a character is its own *Misfire* (PJD15). **Closes at:** PJ-T1's STOPP 0, with `_cause_of` read.
- **OQ-PJ8 — What the beat says and does when the bullets are gone.** Left by PJD13. **Closes at:** PJ-T11's STOPP 0.
- **OQ-PJ9 — Does a row of the pair's table carry the arrival's stamps?** Found at PJD7's reading (PJD4). **Closes at:** PJ-T13's STOPP 0.

---

## 12. Consequences worth reading twice

1. **From the merge a creature can be hurt from a step away,** and a party has a tactic: one holds, one shoots. Alone, a sling changes little (§4).
2. **Every room but the den is *open*.** A rabbit in the Meadow has a shot coming before it flees; a player's `attack` across an open room costs a step first, which it did not before the merge.
3. **A wolf held by a shield-bearer can close on the archer, and nobody has a free blow for it** (PJD6): pairs are independent, and no geometry is kept.
4. **One who aims is an attacker,** to a wolf that looks about and to a target that walks out (PJD7).
5. **A shot during the warning does not hurry the wolf** (§4): it answers when the warning falls due.
6. **A slinger with a shield on *guarded* hardly shoots once the wolf is there** (PJD11). `help shooting` says so.
7. **A bow can be made and not used** (PJ8), and `shoot` says why.
8. **Clay has a sink, and a craft's outcome is a number for the first time** (PJD9): the first recipe whose roll shows in the hand.
9. **`get`, `put`, `drop` and `give` behave otherwise for identical things** (PJD10), for every item in the game and not for bullets alone: a number moves that many, and no number moves one.
10. **The report's pair now counts a shot** (PJD16); a report run on an older log is unchanged, no older line saying `shot`.
11. **`hunt` knows nothing of any of it** (PJ11): a sling in the hand does nothing for a hunt, and the two ways to a rabbit are reconciled after Stage 5 (roadmap Rev 104).
12. **`world/melee.py` is the fight** (PJD3), and whoever reads *melee* as close combat alone will look for the shot elsewhere.
13. **A database that exists needs one line** (PJD5 (4)): until it is run, its den is an open room.

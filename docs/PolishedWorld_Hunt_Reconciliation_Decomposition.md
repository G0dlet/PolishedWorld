# PolishedWorld — Hunt Reconciliation Decomposition (after Stage 5: HR)

> **Rev 1 · 2026-12-15** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 42, BACKLOG Rev 170, roadmap Rev 112, `docs/system_designs/PolishedWorld_Hunting_Design.md` Rev 5, `docs/PolishedWorld_Hunting_Decomposition.md` Rev 3, `docs/system_designs/HANDOFF.md` Rev 36 and README Rev 152. Decomposes the reconciliation of `hunt` with the fight, which Combat Design HQ2 and §7 *Reconciling `hunt`* have held for a hunting decomposition since Rev 1 and roadmap Rev 104 placed after Stage 5's close-out and before Stage 6. Nine choices (HRD1–HRD9; Adam, 2026-12-15, each as recommended) and five tasks (HR-T1–HR-T5) in three components. **In short:** no design session came first, and the document is the reconciliation alone — the Hunting note's own layers are sounded after Stage 6 (HRD1); `hunt` stays one opposed test and reads the body (HRD3); a quarry that lies senseless is taken with no roll, and one that is hurt and on its feet flees as a whole one does, which is the book's rule and the fight's (HRD4); the hunting shot waits whole (HRD5); a species that fights is still no quarry (HRD6); the hunt's flight goes through the exit with its hooks (HRD7); the rabbit keeps SIZ 4 (HRD8). No task writes in `world/fight.py`. **And a direction, Adam's, which is not a lock:** in the end there is one way to fell an animal, the fight, and `hunt` is how one comes near it (§1).
> **Canonical:** `docs/PolishedWorld_Hunt_Reconciliation_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_Combat_Design.md` HQ2, CE10 and §7 *Reconciling `hunt`* and OQ-CE1; roadmap *After the stage* (Rev 104); `docs/PolishedWorld_Combat_Closeout_Decomposition.md` §12, point 8, and §13, row 23; BACKLOG *A dangerous animal as quarry*, *Webclient: a quarry that flees stays in the location panel* and *`world/fight.py` is 3 774 lines, and whether it is split*; `docs/system_designs/PolishedWorld_Projectile_Design.md` RWP8, RWP16, RWP23 and Y1, with Combat Design PJ1 and PJ11; `docs/system_designs/PolishedWorld_Hunting_Design.md` §6, §16 and §18, read for what this document leaves alone.
**Status:** **NOT STARTED** (Rev 1). HRD1–HRD9 are locked; HR-T1 is next.
**Feature branch:** `feature/hunt-reconciliation` — one branch, one merge (HRD9). Create it with `git switch -c feature/hunt-reconciliation --no-track origin/main`, when HR-T1 writes code. HR-T5 goes on `main`.
**Rough scope:** five tasks, of which three write code (HR-T1, HR-T2, HR-T3), one is the suite, the protocol and the merge (HR-T4) and one writes documents (HR-T5). About seven to nine hours: two sessions at 5 h/week. No new command, no new module, no new Attribute and no migration.
**Philosophy:** skynda långsamt — `hunt` is made honest about the body it meets while it is still a roll of its own; the model that joins it to the fight is not guessed at before the stalk exists.
**Labels:** HR (the reconciliation), HRD (this document's choices, §2), HR-T (tasks), HRM (mutations), OQ-HR (open questions, from OQ-HR1). The components are RC1–RC3. A short `python3` over `docs/**/*.md` gave no hit for `HR`, `HRD`, `HR-T`, `HRM`, `OQ-HR` or `RC` before a digit at `ff18ce7`, before they were used (lesson 468: not `git grep -o`). `HC` was tried first for the components and has nine hits.

---

## 1. What the reconciliation is

Stage 5 built a fight around a command that was older than it. `hunt` is one opposed test of Hunting against a quarry's `flee_skill`, written in Stage 0, when a creature had no Hit Points and no states. HQ2 kept it unchanged through the stage and named the price: from CE on a creature can be hurt and `hunt` does not see it. Combat Design §7 counted what that costs — a rabbit at 1 Hit Point is as hard to hunt as a whole one, one lying senseless still rolls its `flee_skill` and can bolt, and `hunt` kills past the door — and four slices added to the list: a haven's guard asked by a command that is not an attack (HV6), a species that fights refused (DR8), a flight that sets the walk home by hand, its move running no hook (DR7), and a second way to go for a rabbit that knows nothing of the first (PJ1).

**What is done by it:** a quarry that lies senseless or dying is taken with no roll (HRD4, HR-T1); the hunt's flight is the walk through an exit that every other flight is, so both rooms' panels are pushed (HRD7, HR-T2); the help of `hunt` and of `shoot` says what each rolls against, so that the choice between them is a player's and not an accident (HRD5, HR-T3); and every entry of §7's list is answered, each with a lock or with the name of what holds it now (HR-T5).

**What a player notices:** a rabbit knocked senseless by a blow or a shot can be taken by `hunt` without a test; a rabbit that bolts from a hunt leaves the location panel at once; and two help texts say more.

**What is not done:** a modifier for a hurt quarry (HRD4); the hunting shot — a launcher's terms in `hunt` and the stalk setting the distance (HRD5); `hunt` at a species that fights (HRD6); a change to the rabbit's SIZ or to any yield (HRD8); `stalk` as a command of its own, tracks, wind, stock, or a quarry met at the end of a stalk, which are the Hunting note's (HRD1); a line written in `world/fight.py`, so BACKLOG *`world/fight.py` is 3 774 lines, and whether it is split* is not triggered here.

**Where this is going (Adam, 2026-12-15; a direction, not a lock).** `attack` and `hunt` do nearly the same thing to the same animal, and in the end they are to be one: an animal is felled in the fight — a blow or a shot, against its Evade and its Hit Points — and `hunt` is how a hunter comes near it, the stalk giving something the fight then uses. That is the alternative HRD3 turned down *for now*, since the stalk that would give it does not exist. It goes further than the Hunting note, whose TP7 keeps an opposed test for the shot and says the shot is not combat; the sounding of the note after Stage 6 (HRD1) starts from this direction and reads the note against it. What this document builds is the state between: the abstraction, honest about the body.

---

## 2. The source, and nine choices this document makes

**The source, in a line each.** HQ2: `hunt` does not change in Stage 5, and reconciling it belongs to a hunting decomposition afterwards. CE10: the wounded quarry is the damage and nothing else, so `hunt` does not see it. §7 *Reconciling `hunt`*: the three prices, the haven's caller, the refusal of a species that fights, `shoot` as a second way, and the Projectile note's hunting shot waiting. OQ-CE1: the rabbit's SIZ of 4 against the book's scale, handed here by the close-out (§13, row 23). BACKLOG holds three entries whose *Trigger* is this document or a change to `hunt`.

**Two notes that propose more than the source asks.** The Hunting note (Rev 4) proposes nine departures from the shipped loop and fourteen open questions, none locked; it says a hunting decomposition locks or rejects each. The Projectile note hands over four proposals for a hunting shot, three of which stand on a stalk with tiers. Neither is a reconciliation; HRD1 and HRD5 say what is done with them.

**This document's choices.** Each was laid before Adam with what was read, what it costs and what was turned down, and taken as recommended, on 2026-12-15.

- **HRD1 — No design session comes first, and the document is the reconciliation alone.** The locks are taken here, one at a time, as CE's, HV's and CL's were; HQ2 and the Hunting note both place them with a decomposition. In: what Stage 5 handed over (roadmap *After the stage*). Out: the Hunting note's layer 1 and on — tracks, wind, the encounter, stock. **Adam's placing, 2026-12-15:** the note is sounded in depth after Stage 6, when the wilderness and its coordinates exist. *Why after Stage 6:* the passage log lives on rooms and the note itself re-keys it by coordinate at Stage 6 (§16, layer 7), so layer 1 built now is built twice; a quarry spawned at the end of a stalk (TQ1) is meant for a wilderness with nothing standing in it; and stock (layer 2) already waits for the alpha's ledger by its own *Trigger*. *What it costs:* the alpha's players meet the hunt of Stage 0 with its edges mended, one command and one roll. *Rejected:* a design session first, as before PJ — PJ needed a model for distance, and here the rules are built and the question is which of them `hunt` reads; and the reconciliation together with the note's layer 1 — nine departures redone while Stage 6 waits, and a quarry that is no longer standing in the alpha's authored rooms, which is a decision of its own.
- **HRD2 — Names and labels.** This document, a new one, beside the Combat Design; `feature/hunt-reconciliation`, made when the first task writes code; HR, HRD, HR-T, HRM, OQ-HR1 and on; the components RC1–RC3; the commit `docs: decompose the hunt's reconciliation (HQ2)`. `docs/PolishedWorld_Hunting_Decomposition.md` (Rev 2, H1–H7, `feature/hunting`) stays what delivered Stage 0 and gains a dated pointer. No card on `docs/board.md`: a card is an epic a player would name. *Rejected:* a Rev 3 of the old document — two works of two forms, languages and branches in one, its status line meaning two things, and the name *Hunting* taken when the sounding after Stage 6 needs a decomposition of its own.
- **HRD3 — `hunt` stays an abstraction, one opposed test, and reads the body.** It is not a fight and does not begin one. Felling past the door stands, as a decision and no longer as a price: a quarry is a creature with no temper (DR8 (5)), the rabbit has 4 Hit Points and no armour, and *felled* is a fair shortening of what a won hunt does to it; the species whose armour and Hit Points matter are the ones `hunt` refuses. The door keeps its two words (`DOOR_HOWS`), and `hunt` its own (`HOW_HUNT`), so `slay` goes on telling the truth. *What it costs:* two models for one animal remain — `hunt` against `flee_skill` 30 and `shoot` against Evade 90 — honest about each other and not one (§1, *Where this is going*). *Rejected:* `hunt` opening a fight through `fight.begin`, the stalk giving the first blow — with Evade 90 and a quarry that flees when attacked (DR9) a rabbit is all but out of reach of a club, and the rabbit is the alpha's source of meat and hide; it needs a model, writes in `world/fight.py`, and stands on a stalk that does not exist; and `hunt` removed, for the same reason, with the Hunting skill left without a use.
- **HRD4 — What `hunt` reads of the body is the book's line and the fight's.** (1) A quarry that lies senseless or dying (`Creature.is_helpless`: `OUT` or `DYING`) is taken with no roll, as a blow at it is a critical with no roll (HB1). The cooldown is set as for any resolved hunt; no roll is no test, so nothing trains (the improvement is given a test's outcome, and there is none). (2) A quarry that is hurt and on its feet — `HURT`, `BADLY_HURT`, or `STANDING` at 0 or below — rolls its `flee_skill` unmodified. The book: a Minor Wound does not slow or hamper (core p. 145, said of a location; read here for General Hit Points, whose rule, p. 146, has a Resilience test at 0 and no penalty before it). The fight: `Creature.physical_modifier()` is 0 (MLD8), so the same rabbit Evades a blow at 90 whole or hurt. (3) The line says why: a helpless quarry has a line of its own, not the line of a won test (the stance that a game line explains its outcome). (4) A lame quarry stays in the room, as built (DR11 (3)). *So §7's three prices:* the senseless quarry that bolts is closed by (1); felling past the door is HRD3's decision; the rabbit at 1 Hit Point is the book's rule, written down. *What it costs:* nothing is gained in `hunt` by wounding first, short of felling. If the alpha shows that this is missed, it is the sounding's (Hunting TP12). *Rejected:* a modifier of the project's own on the quarry's side (two constants with no page behind them and no reader before the alpha's data, and `hunt` seeing a hurt the fight does not see in the same animal); and a quarry at 0 or below counted helpless while it stands — CE6 and CE8 tell the two apart and `look` shows it (CE12), so `hunt` would contradict what the player sees.
- **HRD5 — The hunting shot waits whole.** `hunt` with a launcher in the hand is `hunt` (PJ11 stands). Projectile RWP8, RWP16 (its `hunt` half), RWP23 and Y1 go to the sounding after Stage 6, three of them standing on a stalk with tiers, which is Hunting TP6 and TP7. What PJ11 named as its cost — `hunt` is the better tool for a rabbit *and nothing in the game says so* — is mended in words: the help of `hunt` and of `shoot` says what each rolls against (HR-T3). **So no task writes in `world/fight.py`,** and the first *Trigger* of BACKLOG *`world/fight.py` is 3 774 lines, and whether it is split* is not met; its second stands. *What it costs:* a sling does nothing for the hunt in the alpha; its use is the fight, beside a shield. *Rejected:* a small hunting shot now — the launcher's style against `flee_skill`, a bullet spent, the sling worn: a sink, but with no stalk nothing sets the distance, the model is invented here and replaced at the sounding, and it needs the shot's inner parts out of `world/fight.py`; and `hunt` with a launcher handing over to `shoot` — whoever holds a sling then hunts worse than whoever does not.
- **HRD6 — A species that fights is still no quarry.** DR8 (5) and `NO_QUARRY` stand. BACKLOG *A dangerous animal as quarry* asks what the stalk gives against a wolf; its *Trigger* moves to the sounding after Stage 6, where a stalk exists to give it (and §1's direction is where it is answered). *Rejected:* `hunt` at a wolf opening a fight now — against HRD3, in `world/fight.py`, and with a stalk that has nothing to give.
- **HRD7 — The hunt's flight goes through the exit with its hooks.** Today there are two flights: `creature_turn._flee`, of a creature that is attacked, moves as a traverse with its hooks, so both rooms push their panels, the walk home is set and the room it reaches looks about; `CmdHunt._flee` moves with `move_hooks=False` and calls `creature_turn.arrived` and `creature_turn.look_about_soon` by hand, and pushes no panel. The hunt's flight becomes a traverse, and the two calls by hand go. HR-T2's STOPP 0 reads first what `Creature.at_pre_move` does for a quarry nobody fights (OQ-HR1). This closes BACKLOG *Webclient: a quarry that flees stays in the location panel*. *Rejected:* two `push_room_soon` by hand in `_flee`, the entry's smallest fix — two flights that still differ, and a third call by hand where two already stand for hooks that were turned off.
- **HRD8 — The rabbit keeps SIZ 4, and OQ-CE1 closes as a calibration row.** The book's rabbit-sized bodies are SIZ 1D3, 2 on average; 4 is its medium dog (*Monsters of Legend* p. 110). At SIZ 2 the rabbit's meat goes from 2 to 1 (`yield_divisor` 2), its hide and bone stay 1, and its General Hit Points go from 4 to 3. SIZ 4 stands as the project's value, said so at the prototype (HR-T3), and the question becomes a row whose reader is the alpha's ledger: meat produced against hunger. Where the row stands is HR-T5's (OQ-HR4). *Why:* the rabbit is the alpha's only source of meat, and halving it before the first measurement is a guess. *Rejected:* SIZ 2 now, by the book — the meat halved, a rabbit that takes one blow less, a one-off line in the runbook for rabbits already in a database, and no data behind any of it.
- **HRD9 — Three components and five tasks, in the order of §6–§8; one branch and one merge.** RC1, the body: HR-T1. RC2, the flight: HR-T2. RC3, the words and the close: HR-T3, HR-T4, HR-T5. *Why the body before the flight:* both write in `commands/hunting_commands.py`, so they are taken in turn; the body is the smaller and reads only what exists. *Why the flight is a task of its own:* it turns on hooks that give free exchanges and refuse a walk, and wants its own STOPP 0. *Rejected:* all of it in one task (Adam, 2026-12-09: rather split than too heavy).

---

## 3. Verified source anchors (read 2026-12-15, `main` at `ff18ce7`, tree `e622d2b`)

**The command.** `commands/hunting_commands.py`, 491 lines. `NO_QUARRY` (`:38`). `CmdHunt` (`:41`), `aliases = ["stalk"]` (`:56`), `func` (`:60`): the body's own bars; the cooldown; the name; the search among `Creature`s in the room; the haven's guard (`haven.attack_refusal`, `:102`); the refusal of a creature with a temper (`:110`); the claim (`target.ndb.hunted_by = caller`, `:123`); `opposed_check(hunting_value, flee, attacker_mod=caller.physical_modifier())` (`:133`); the cooldown set for every resolved outcome (`:141`); on a win the improvement (`:152`) and `target.at_death(caller, how=creature_wounds.HOW_HUNT)` (`:155`); on a loss `_flee`; a stalemate says so; the claim released in a `finally` while the creature has a `pk`. `_flee` (`:187`): a lame creature breaks away and stays (`:200`); else `move_to(..., quiet=True, move_hooks=False)` (`:215`), `creature_turn.arrived` (`:216`), `creature_turn.look_about_soon` (`:219`); with no exit, `creature.delete()` (`:221`). The command reads none of `is_hurt`, `is_helpless`, `state_of` or `hurt_of`.

**The body.** `world/creature_wounds.py`, 686 lines: `HOW_HUNT` (`:131`), `DOOR_HOWS = frozenset({HOW_BLOW, HOW_SHOT})` (`:137`), `is_hurt` (`:323`), `is_lame` (`:365`), `state_of` (`:381`), `hurt_of` (`:393`), which answers `UNHURT`, `HURT`, `BADLY_HURT`, `STANDING`, `DYING` or `OUT`. `typeclasses/creatures.py`, 642 lines: `at_pre_move` (`:302`) refuses a traverse for a creature that lies (`fight.lies`) or that `fight.disengage` does not let go, and its docstring says the hunt's flight *never reaches this*; `at_post_move` (`:318`) calls `creature_turn.arrived`, and says the hunt's flight *calls it itself*; `is_helpless` (`:328`), True for `OUT` and `DYING`; `has_temper` (`:355`); `at_attacked` (`:366`); `physical_modifier` (`:419`), 0; `at_death` (`:550`), `how` required.

**The other flight.** `world/creature_turn.py`, 994 lines: `attacked` (`:236`); `_flee` (`:288`), which returns for a creature that is helpless or lame, picks among `_passable` exits and moves with `move_type="traverse"` and `exit_obj` (`:311`), telling the room left once the walk is made; `arrived` (`:388`); `look_about_soon` (`:462`). `typeclasses/rooms.py`: `at_object_receive` (`:382`) pushes the room (`:412`) and, for a body, calls `creature_turn.came_in` and `look_about_soon`; `at_object_leave` (`:425`) pushes the room left (`:448`).

**The rabbit.** `world/prototypes.py`, `"rabbit"` (`:481`): `siz` 4 (`:491`), `con` 4 (`:496`), `evade` 90 (`:502`), `flee_skill` left to the typeclass's 30. `world/harvest_templates.py`, 197 lines: the rabbit's `yield_divisor` 2 for meat, 3 for hide, 4 for bone; `compute_yield` (`:172`), `base = max(1, int(siz) // divisor)` (`:194`), called at `commands/hunting_commands.py:355` with the corpse's `creature_siz`.

**The other commands.** `commands/fight_commands.py`, 665 lines: `CmdAttack` (`:262`), `CmdShoot` (`:339`), `CmdLoad` (`:412`), `CmdAim` (`:463`). `world/fight.py`, 3 774 lines: `begin(attacker, target, leap=False, how=HOW_BLOW, aim=False)` (`:3182`).

**The tests.** `tests/test_hunt_resolution.py`, 211 lines, ten tests. `tests/test_client_state.py`, `TestPushCensus` (`:1062`). Sixteen files under `tests/` name `CmdHunt` or `hunting_commands`.

**The book.** Core p. 145, *Minor Wound*: cuts and bruises, *not significant enough to slow down or hamper the victim*. Core p. 146, *General Hit Points*: at zero a Resilience test to remain conscious, and one every round after. *Monsters of Legend* p. 110 for the rabbit's size (as Combat Design OQ-CE1 read it; not read again here).

---

## 4. What was run

**The catalogue loop,** 77/0 before this document and 78/0 with it.

**The labels' search** (§ *Labels*), no hit.

**`python3 tools/check_seams.py`** on `main`: 32 rows, 135 symbols. `node tools/check_mermaid.mjs` was not run; this commit does not touch the map.

**The counts of §3,** each by `grep -n` or `wc -l` in a clone of the work machine's clone under the session's own home; nothing was fetched or written in the working clone (lesson 719), which stood clean on `main`.

**Nothing of the game was run:** the session shell has no Evennia (Testing Reference §38.2). No model was run; HRD3–HRD8 change no odds but the helpless quarry's, which goes from a roll to none.

---

## 5. Dependency graph

```
RC1  T1 (none)
RC2  T1 ─> T2
RC3  T2 ─> T3 ─> T4 ─> T5
```

**The order the tasks are taken in is their number.** HR-T1 and HR-T2 write in the same file and are not taken side by side.

**The mutants are given out here in blocks** (lesson 498): HR-T1 HRM1–HRM6, HR-T2 HRM7–HRM10. HR-T3 changes words and has none. The runs are made in the cloud sandbox (Adam, 2026-11-24).

**Nothing is merged before HR-T4.** A task's *Shipped* line is written in the task's own turn (as from CO-T6).

**The names and the lines below are proposals.** Each is taken at its task's STOPP 0.

---

## 6. Component RC1 — The body

### Task HR-T1 — A helpless quarry is taken
- **Goal:** `hunt` at a quarry that lies senseless or dying takes it with no roll (HRD4 (1), (3)).
- **Dependencies:** none.
- **Approach:** `commands/hunting_commands.py`, in `CmdHunt.func`, after the claim and before the test: if `target.is_helpless()`, the cooldown is set, the creature dies by `at_death(caller, how=creature_wounds.HOW_HUNT)` and the hunter is told in a line of its own; no `opposed_check`, no `attempt_skill_improvement`. The bars, the cooldown's read, the haven's guard, the refusal of a temper and the claim stand before it in their order, so a haven still speaks first and two hunters still cannot take one animal. A quarry that is hurt and on its feet reaches the test as today (HRD4 (2)); nothing is written for it but a test that holds it. STOPP 0 takes the line's words against the Tone Guide, and whether the room is told anything `at_death`'s own lines do not already say (OQ-HR2).
- **Testing:** `tests/test_hunt_resolution.py`, new cases beside the ten: a quarry `OUT` is taken, with `opposed_check` patched to raise; the same for `DYING`; the cooldown is set; no improvement is attempted; the corpse is there; the line is the helpless one and not the won test's; a quarry `STANDING` at 0 or below rolls, with `defender_mod` 0; a quarry `HURT` rolls, with `defender_mod` 0; in a haven the helpless quarry is refused and nothing is set; a second hunter meets the claim. Each class's note says which mistake it presses on.
- **Red before green:** a senseless rabbit rolls its `flee_skill` and can bolt.
- **Mutations (HRM1–HRM6):** the helpless branch never taken; taken for `STANDING` too; the cooldown not set on it; the improvement attempted on it; the branch moved above the haven's guard; the branch moved above the claim.
- **In-game check:** a rabbit is struck senseless (a builder sets its state, the expression the unit test uses), `look` shows it lying, `hunt rabbit` takes it with the new line, a corpse lies there, `hunt` is on cooldown and `skills` shows no gain; a second rabbit, hurt and standing, is hunted and rolls.
- **Commit:** `feat(hunt): a helpless quarry is taken with no roll (HRD4)`

---

## 7. Component RC2 — The flight

### Task HR-T2 — The hunt's flight walks through the exit
- **Goal:** a quarry that bolts from a hunt leaves as every other creature leaves a room, so both rooms' panels are pushed (HRD7).
- **Dependencies:** HR-T1.
- **Approach:** `commands/hunting_commands.py`, `CmdHunt._flee`: the move becomes a traverse through the chosen exit with its hooks and without its announcements, as `creature_turn._flee` moves; the calls by hand to `creature_turn.arrived` and `creature_turn.look_about_soon` go, the hooks making them (`Creature.at_post_move`, `Room.at_object_receive`). The hunt's own lines, the lame quarry that stays and the delete where there is no exit stand. The two docstrings in `typeclasses/creatures.py` that say the hunt's flight moves with `move_hooks=False` are mended in the same commit. STOPP 0 reads `Creature.at_pre_move`, `fight.lies` and `fight.disengage` for a quarry nobody fights and for one that somebody does, and `creature_turn.came_in` for a creature walking in; and takes whether the hunt's flight calls one mover shared with `creature_turn._flee` or keeps its own few lines, and which exits it may take (`ex.access(creature, "traverse")` today, `_passable` there) (OQ-HR1).
- **Testing:** the dice pinned to a flight: the creature is in the room beyond; `push_room_soon` is called for the room left and the room reached; `creature_turn.arrived` is called once and not twice; the room reached looks about once; a refused walk (`at_pre_move` False) leaves the creature in the room with the claim released and no line that says it bolted; a lame quarry stays; with no exit the creature is deleted. A row in `TestPushCensus` only if a push is a new site (it should not be: the rooms push).
- **Red before green:** after a flight the room left pushes nothing.
- **Mutations (HRM7–HRM10):** `move_hooks=False` put back; `arrived` called by hand as well; the bolting line said when the walk was refused; the delete taken although an exit stood.
- **In-game check:** in the webclient, two rooms and two sessions: a rabbit is hunted with the dice left to chance until it bolts; the hunter's location panel loses it at once, the watcher's in the next room gains it; the rabbit walks home after its wait, as after a flight from `attack`.
- **Commit:** `fix(hunt): the quarry's flight is a walk through the exit (HRD7)`

---

## 8. Component RC3 — The words and the close

### Task HR-T3 — The help says what each rolls
- **Goal:** a player can read, in `help hunt` and `help shoot`, what each command tests and against what (HRD5), and the rabbit's prototype says its SIZ is the project's (HRD8).
- **Dependencies:** HR-T2.
- **Approach:** the docstrings of `CmdHunt` and `CmdShoot`, in each command's own voice: `hunt` is Hunting against the animal's wariness, and fells; `shoot` is the launcher's style against the animal's Evade, and wounds; a helpless animal is simply taken; a beast that fights is no quarry. No number of the game's is printed that a player could not otherwise meet. The comment at `world/prototypes.py`'s `siz` gains the book's figure and HRD8. STOPP 0 takes the wording, and the alias `stalk`: whether it stays on `hunt` until the sounding makes `stalk` a command (Hunting D3), or goes now so that no player learns a word whose meaning will change (OQ-HR3).
- **Testing:** the help renders for both commands (the suite's help test, if one reads every command's docstring); no behaviour is changed, so no mutants.
- **In-game check:** `help hunt`, `help shoot`.
- **Commit:** `docs(hunt): the help of hunt and shoot says what each rolls (HRD5)`

### Task HR-T4 — The suite, the protocol and the merge
- **Goal:** the branch is merged with the whole suite green and the game played (HRD9).
- **Dependencies:** HR-T3.
- **Approach:** the whole suite once on the branch, parallel (`server.test_runner.ForkTestRunner`, `--parallel`), on Adam's machine; the mutation runs of HR-T1 and HR-T2 in the cloud sandbox; the in-game protocol, the three checks above in one sitting, each step with what it proves; a PR merged by merge commit, the branch deleted on origin; the merge tagged in GitHub Desktop. STOPP 0 takes the tag's name and what Alpha Runbook §7 says for a database made before it — nothing is migrated, so the expectation is a line that says so (OQ-HR5).
- **In-game check:** the protocol.
- **Commit:** the merge.

### Task HR-T5 — The documents
- **Goal:** every document that said the reconciliation was to come says what it was, and what is handed to the sounding after Stage 6 is named where it will be looked for.
- **Dependencies:** HR-T4.
- **Approach:** docs, on `main`. Combat Design: HQ2 and §7 *Reconciling `hunt`* gain the built note, each of §7's prices with its lock; OQ-CE1 closed, with the calibration row where OQ-HR4 puts it. The Projectile note: dated notes at RWP8, RWP16, RWP23 and Y1 (HRD5). The Hunting note: TP12 and D3 gain what was built and what waits. BACKLOG: *Webclient: a quarry that flees stays in the location panel* DONE; the two annotated at Rev 170 read again. System Map: the seam rows `hunt` touches read against `tools/check_seams.py`, and the diagram through `tools/check_mermaid.mjs` if the map changes. The lesson candidates into the Lessons register; README's row (the close-out's candidate, carried in its handoff: a task that changes a decomposition's status line reads README's row as well); roadmap *Next*; `docs/system_designs/HANDOFF.md`; this document **DONE**. Split in two at its STOPP 0 if it proves too heavy for one chat.
- **Testing:** every lock, task and page a note names is found in the document it is attributed to; every line number written is read in the file (lesson 745); the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: close out the hunt's reconciliation (HR-T5)`

---

## 9. Open questions

- **OQ-HR1 — What the hooks do to the hunt's flight.** `Creature.at_pre_move` refuses a traverse for a creature that lies and asks `fight.disengage`, which gives each attacker a free exchange; `Room.at_object_receive` stamps the arrival and makes the room look about. What each does for a quarry nobody fights, and for one that a second player is fighting while the first hunts it; whether the two flights share one mover; which exits the hunt's flight may take. **Closes at:** HR-T2's STOPP 0.
- **OQ-HR2 — The helpless quarry's lines.** The hunter's line, and whether the room needs one beyond `at_death`'s *fells*. **Closes at:** HR-T1's STOPP 0.
- **OQ-HR3 — The alias `stalk`.** It stays until the sounding, or goes now. **Closes at:** HR-T3's STOPP 0.
- **OQ-HR4 — Where OQ-CE1's calibration row stands.** The close-out's §13 holds row 23 as *handed on*, in a document that is DONE; the row is amended there with a dated note, or stands here with a pointer there. **Closes at:** HR-T5's STOPP 0.
- **OQ-HR5 — The tag and the runbook's line.** **Closes at:** HR-T4's STOPP 0.

---

## 10. Handed to the sounding of the Hunting note, after Stage 6

Not this document's, and named here so that the sounding finds them in one place:

1. **The direction** (§1): one way to fell an animal, the fight; `hunt` as the way to come near. The note's TP7 is read against it.
2. **What the stalk must give.** A rabbit Evades at 90 and flees when attacked (DR9); a model, as `tools/sim/archer_sim.py` was PJ's, says what a stalk has to give for a rabbit to be within a hunter's reach in the fight, before any of it is locked.
3. **The hunting shot:** Projectile RWP8, RWP16 (its `hunt` half), RWP23 and Y1 (HRD5).
4. **A species that fights as quarry:** BACKLOG *A dangerous animal as quarry* (HRD6).
5. **The hurt quarry in the hunt:** Hunting TP12, if the alpha shows it is missed (HRD4).
6. **The Hunting note's own:** D1–D9, TQ1–TQ14, its layers 1–7; stock keeps its own *Trigger* (BACKLOG *Seasonal supply & population memory*).
7. **`stalk`** as a command of its own (Hunting D3, TP6), with whatever OQ-HR3 did to the alias.

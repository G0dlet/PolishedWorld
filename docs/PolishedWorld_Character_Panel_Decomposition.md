# PolishedWorld — Character Panel Decomposition (Stage 5, slice 13: CL)

> **Rev 3 · 2026-12-12** — docs only, on `main`: the status line and CL-T2's *Shipped* line, written in the task's own turn; BACKLOG and README unchanged. CL-T2's code is on `feature/character-panel` as `13cfe10`, not merged: `wounds.locations_of` gives each of a body's seven locations as data (CLD3), and `wounds.report` is built on it, so what `status` prints and what the panel is sent cannot differ (STOPP 0, A). Nothing was found that changes a choice. From CL-T2 the whole test suite is run at the slice's end, not at each task; each task runs its ring (Adam, 2026-12-12).
> **Rev 2 · 2026-12-12** — docs only, on `main`: the status line, CL-T1's *Shipped* line, OQ-CL2 closed (§10) and a dated note at CLD9 (2), written in the task's own turn; BACKLOG and README unchanged. CL-T1's code is on `feature/character-panel` as `70c2b42`, not merged: each treatment rule pushes `char` once, after its last write, so the mark is read at the push. **Found at CL-T1's STOPP 0, and changing how CLD9 (2) is built, not what it decides:** the push census reads a door's *direct* caller, so the two ways OQ-CL2 named were not two — with `push_soon` in `_mend` alone, the seven rows under `first_aid` and `surgery` failed the census (7 of 8 tests, run in the sandbox); either way the rules push themselves. **Found in the build:** `test_every_current_write_is_known` reads the three tables as one set, so a row left in `NOT_PANEL` and in `DOOR_WRITES` passed it; CL-T1 wrote the test that sees it. The System Map (Rev 11's note at *Damage chokepoint*) and the Testing Reference (*The censuses HL changed*) say `_mend` pushes and the four stand in `NOT_PANEL`; both are CL-T12 (b)'s.
> **Rev 1 · 2026-12-12** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 35, `docs/PolishedWorld_Combat_Decomposition.md` Rev 41, BACKLOG Rev 159, roadmap Rev 107, `docs/system_designs/HANDOFF.md` Rev 31 and README Rev 144. Decomposes Stage 5's slice 13, CL, from BACKLOG *Character panel: Legend combat state*; the slice map's row names nothing missing before it can be decomposed, so no design session came first and the slice has no locks of its own in the Combat Design. Ten choices are this document's, CLD1–CLD10, each taken by Adam on 2026-12-12, one at a time, on the recommendation given; at CLD2 he named the picture the panel is to follow, `art/reference/webclient_03.webp`. Ten code tasks, a protocol with the merge, and a close-out (CL-T1–CL-T12) on `feature/character-panel`, in four components: what the server owes, a thin panel that can be seen after CL-T5, the layers on it, and the close. The slice changes one earlier lock, saying so (HE7: the `char` snapshot gains Hero Points, as HE7 left to CL), and builds no new rule of the game.
> **Canonical:** `docs/PolishedWorld_Character_Panel_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** BACKLOG *Character panel: Legend combat state* (the entry and its five annotations); `docs/PolishedWorld_Combat_Decomposition.md` §2 (row 13); `docs/PolishedWorld_Art_Style_Guide.md` §3 (the palette's `health`, `warning`, `serious`, `critical`), §5 (the zone masks), §6 (*Mongoose Legend UI rules*), §7 (no state by colour alone), §9 (the reference mockups, and that the guide wins where a mockup disagrees); `art/reference/webclient_03.webp`; `docs/PolishedWorld_Webclient_Decomposition.md` (WC5, WC8, WC10, WC12, WC14; W5.1's and W5.2's locks); `docs/PolishedWorld_Combat_Design.md` (WN2, WN11, OQ-WN8 (a), WO1, HE7, HP4, ML8, ML11, PJ2, PJ4); `docs/PolishedWorld_Projectiles_Decomposition.md` and `docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` (the form); `docs/PolishedWorld_Testing_Reference.md` §22.1, §27.2.
**Status:** **IN PROGRESS** (Rev 3). CLD1–CLD10 are locked; CL-T1 and CL-T2 are shipped on `feature/character-panel` (`70c2b42`, `13cfe10`); CL-T3 is next.
**Feature branch:** `feature/character-panel` — one branch, one merge (ST2). Create it with `git switch -c feature/character-panel --no-track origin/main`, when CL-T1 writes code.
**Rough scope:** ten code tasks, a protocol with the merge, and a close-out; twelve tasks, of which CL-T5 and CL-T8 are the heavy ones and are split at their STOPP 0 if they prove too much for one chat (Adam, 2026-12-09: rather split than too heavy) — count twelve to fourteen. About twelve to sixteen hours of code: three or four sessions at 5 h/week. No new module, no new command, no new OOB name (§2, after CLD8). Changes in `world/wounds.py`, `world/client_state.py`, `world/treatment.py`, `world/survival_ticker.py`, `world/melee.py`, `typeclasses/characters.py` (if CL-T8 puts the fight's answer on the body), `web/templates/webclient/webclient.html`, `web/static/polishedworld/css/webclient.css`, `web/static/polishedworld/js/pw_char.js` and `pw_survival.js`, and their tests in `tests/` and `tests/js/`. No new art: the seven zone masks are published.
**Philosophy:** skynda långsamt — the push a door owes before the field that shows what it writes; the server before the client that draws it; the words before the colour; the fight's two pushes, where the slice's risk is, in a task of their own.
**Labels:** CLD (this document's choices, §2), CL-T (tasks), CLM (mutations), OQ-CL (open questions, from OQ-CL1: no design session used any). The components are LC1–LC4. `git grep -n -I -E 'CL-T[0-9]|CLD[0-9]|CLM[0-9]|OQ-CL[0-9]|\bLC[0-9]+\b'` gave no line at `f57502a`, before they were used. The earlier slices' rule for a component's prefix — the slice's first letter and C — gives `CC`, which is Character Creation's (CC9 and on); CL takes its second letter.

---

## 1. What the slice is

A player in the browser is bitten in the right arm. Until now the panel beside the text moved one number: *Health 87/100 hurt*. After the slice the arm on the figure turns the colour of a Serious Wound, the table beside the figure reads *right arm −1/4 serious wound, useless*, and a chip under it says *useless right arm*. When a friend bandages it the row gains *tended*. While the wolf is on the player a row *Combat Actions 3* stands under the table, and goes when the fight ends; *Hero Points 2/4* stands there always, and loses a square when a blow that should have broken a limb only wounds it. In the panel below, six chips name Legend's fatigue levels and the one the body is in is lit.

**What the panel shows for the first time:** the seven hit locations, each with its Hit Points, its wound level and what else is true of it (CLD3); the same levels as colour on the figure, through the published zone masks (CLD2); a limb's uselessness as words of its own (Art Style Guide §6); Hero Points (CLD4); Combat Actions while a fight holds the body (CLD5); the six fatigue levels as a row (CLD7).

**What the picture is.** `art/reference/webclient_03.webp` is what the panel is to look like (Adam, at CLD2). It is a reference and not a specification (Art Style Guide §9), and three things in it are not followed, the guide and the locks winning: its head is drawn at a Minor Wound's colour beside a row that reads *5/5*; its Hero Points are *2/3*, where the cap is four (HP4); and its words are Swedish, where the client's are English.

**What is not built:** the Combat Actions left at this moment (OQ-CL1); the shot's state — loaded, aim, distance (CLD6; BACKLOG *Character panel: the shot's state*); a bleeding clock's minutes (CLD3 (4)); the *Glancing Blow* switch (CLD4 (3)); the portrait, profession, culture and homeland of the reference's head block, and the temperature and the conditions of its last block, none of which is Legend's combat state (BACKLOG *Webclient: players and NPCs apart, and active conditions*); any new art, command, help topic, rule or OOB name.

---

## 2. The source, and ten choices this document makes

**The source, in a line each.** BACKLOG *Character panel: Legend combat state* asks for the silhouette's seven zones coloured by wound level, the useless-limb state as its own symbol and text, Combat Actions while in combat, and Hero Points, in the `char` snapshot with no new OOB name. Its annotations say where each is read: `wounds.report(char)`, `body.derived(char)`, `hero_points.points(char)` and `hero_points.CAP`; and that HE left a debt — once Hero Points are in `char`, the survival tick must push `char` when a point lands, and `hero` when the switch moves. The Art Style Guide §6 fixes the seven locations, the four levels (at a boundary the more severe), the useless limb as a state of its own, the six fatigue levels, Combat Actions only where the mechanics justify it, and Hero Points as *n/4*.

**This document's choices.** Each was laid before Adam with what was read, what it costs and what was turned down, and taken as recommended.

- **CLD1 — Names and labels.** This document; `feature/character-panel`, made when the first task writes code; CLD, CL-T, CLM, LC1–LC4, OQ-CL1 and on; the commit `docs: decompose the character panel (Stage 5 slice CL)`. *Weighed:* `CC` for the components, by the earlier slices' rule, has 286 hits as Character Creation's; `CLC` was free too and is longer. *Why OQ-CL1:* PJ began at OQ-PJ5 because its design session had used four; CL has had no session.
- **CLD2 — Four components, in this order.** LC1, what the server owes: the push a door owes, the reader, the field. LC2, the thin panel: the table of seven rows, then the zones' colour. LC3, the layers: the states, Hero Points, Combat Actions, the fatigue levels. LC4, the close. *Why the server first:* the panel shows only what the server holds (WC12), and a client built first is tested against fields that do not exist. *Why the zones are the thin part:* they are the slice's centre, they need markup the page does not have (the figure is one `<img>`), and they can be seen in play — a wound, and an arm changes. *Rejected:* a component for each row of the panel, each with its server and its client: `char_snapshot` and the census would be opened four times. *The reference,* named by Adam at this choice, makes LC2 the figure **and** the table beside it.
- **CLD3 — `char` carries `locations`.** A new reader in `world/wounds.py`, called by `char_snapshot`, and a field `locations`: a list of seven entries in `body.LOCATIONS`' order, each `{"key", "name", "hp", "max", "level", "state", "bleeding", "tended"}`. (1) Always seven; an unhurt location reads `level: "intact"`, so the client never needs to know what locations a body has. (2) The server gives the level (`wounds.level`): the boundary rule stands in one place. (3) `state` is `STATE_WORDS`' word — *useless*, *maimed* — the word `status` prints, or None. (4) `bleeding` and `tended` are true or false; a clock's minutes are not sent. `hp` is the book's figure, below 0 if so, as `status` has it (*−1/4*). *Why (4):* the minutes move with no write, so a panel that showed them would need a push a minute or a countdown of its own; `status` keeps them. *Rejected:* `wounds.report`'s lines sent as they are — the client would read text to choose a colour, and `report` has no line for a location with nothing worth saying.
- **CLD4 — Hero Points.** (1) `char["hero_points"] = {"current", "max"}`, from `hero_points.points(char)` and `hero_points.CAP`: the keys `health` and the survival gauges have. (2) A row *Hero Points 2/4* with four squares, always shown. (3) The *Glancing Blow* switch is not in the panel, so `hero` owes no push and that half of HE7's debt falls away. (4) One new push: the survival tick pushes `char` when `hero_points.accrue` says a point landed, and not at every tick. *Read:* a point spent is already pushed — `wounds.damage` takes it (`take_for_glancing`), and `Character.apply_health_damage`, its caller, pushes `char` after the death check; nobody chose that, so CL-T7 pins it with a test. *HE7* said no meter and an unchanged snapshot, and left the panel to CL: the squares show the points held and never the way to the next one, which stays unshown (Art Style Guide §6, Rev 10). *Rejected:* the switch as a mark beside the row — a push site, a census row and an element the reference does not have; it can be added without changing the field.
- **CLD5 — Combat Actions: the pool's size, while a fight holds the body.** (1) `char["combat_actions"]` is None outside a fight and `{"max": n}` in one, `n` from `melee.pool_size`; the row is hidden while it is None. (2) *In a fight* is a body with an intent (`melee.intent_of`) or one that is somebody's target (`melee.attackers_of`): a defender spends from its pool too. (3) `char` is pushed when a fight begins and when it ends, to the attacker and to its target; which doors those are is CL-T8's STOPP 0 (OQ-CL3). (4) The number left at this moment is OQ-CL1. *Read:* a round is five seconds and a pool of three refills one every 1.67 s; the refill is worked out when somebody reads (`actions_left`), nothing is written as time passes, and the pool is spent at ten sites, all inside the exchange and the beat; the fight runs by itself, the player choosing `tactics` and not each act. So the number left cannot be acted on and is old within a second, where the size can be changed — a shield adds one (ML11), fatigue takes away. *Rejected:* B, the number left pushed after every exchange — a push each 1.67 s for each fighter, each building the whole of `char` with its inventory lists, for a number that is untrue before it is read; C, the same with the client counting the refill between pushes — the refill's rule in Python and in JavaScript, and a panel that shows what the server has not said (WC12). *What it costs:* the reference's *3/3* is *3* and its squares.
- **CLD6 — The shot's state stays in the text.** Loaded, aim and distance are not in the panel. *Read:* loaded is a mark that counts only while the launcher it names is held and usable (`melee.loaded`), so it changes at `wield`, `unwield`, `drop` and `give` with nothing written about the load; aim is a field of the intent, raised inside `_beat`; distance is the pair's (PJ2), a row for each pair in a table on the room, so a body has one for every body it fights and a panel has one row. The reference has none of them, and the lines say each when it happens (PJD13). BACKLOG gains *Character panel: the shot's state*, with this reading. *Rejected:* loaded alone as a chip — the one of the three with the most silent changes.
- **CLD7 — The fatigue levels are six chips, their words sent by the server.** `survival["fatigue"]` gains `levels`: the six words of `world.fatigue.LEVELS`, the best first. The client draws a chip for each and lights the one equal to `desc`, which is `char.fatigue_desc()` and already the level's word. (1) The server owns the words, as `_calendar()` owns the months (W5.3). (2) The gauge stays: it says how far the next level is, the chips which one holds. (3) The chips stand in the survival panel, where fatigue's own push is, and not under the figure as the reference has them: in `char` they would need the tick to push `char` every time (CLD4 (4)). No new push: every write to the gauge already pushes `survival`. *Rejected:* A, nothing — the word alone does not say that the levels are six or where in them a body stands; B, the six words written in JavaScript — a second copy that no test holds to the first. *What it costs:* the slice touches a second panel; the task is LC3's last and can be struck.
- **CLD8 — `health` keeps its three keys, and its row stays.** *Why:* the row answers another question than the table — how near the body is to what kills, in one figure and one word — and it is `status`' own line, which the panel has matched since W5.1 (lock 4). The form is the one Hero Points now take and the survival gauges have. *Rejected:* B, the row taken out as the reference has it — one line of CSS later, if wanted; C, a new form — tests rewritten for nothing a player sees.
- **CLD9 — The push comes after the last write, and the debt is paid before the field.** (1) Seven rows of the census's `NOT_PANEL` — the writes of `stop_clock`, `restore_use`, `cure_maimed` and `mark_tended` — are untrue once `locations` shows `bleeding`, `state` and `tended`, and move under their caller, as `mend`'s stand. (2) In `treatment.first_aid` the mark is written after `_mend` has pushed; the order is deliberate (a location made whole is not marked), so the push moves and the lines do not. How is CL-T1's STOPP 0 (OQ-CL2). *(Rev 2, CL-T1: the push at the end of each rule; `_mend` stays `mend`'s one caller and pushes nothing, a relay in the census (OQ-CL2, closed).)* (3) CL-T1 comes before the field, so no commit shows `locations` beside a door that does not push. (4) Nothing in `locations` moves by time alone (CLD3 (4)); a test holds it. (5) The slice's new pushes are two: the point that lands (CLD4) and the fight's beginning and end (CLD5).
- **CLD10 — Twelve tasks, in the order of §6–§9.** *Why the table before the colour (CL-T4, CL-T5):* text carries the state and colour strengthens it (Art Style Guide §7), so after CL-T4 the panel is whole for a reader who sees no colour, and CL-T5 cannot become the one place a level shows. *Why Combat Actions is two tasks:* the server half holds the slice's one hard question. *Why the fatigue levels are last:* the one task that touches another panel.

**No new OOB name,** as the BACKLOG entry asks: `locations`, `hero_points` and `combat_actions` join `char`, `levels` joins `survival`, and `DOMAINS` stays `("char", "survival", "world", "room")`. It follows from CLD3–CLD7 and is no choice of its own.

---

## 3. Verified source anchors (read 2026-12-12, `main` at `f57502a`)

**The snapshot.** `world/client_state.py`, 411 lines: `DOMAINS` (`:61`), `SURVIVAL_GAUGES` (`:63`), `_gauge` (`:75`), `inventory_lists` (`:95`), `char_snapshot` (`:119`; `name`, `health`, `encumbrance`, `inventory`), `survival_snapshot` (`:147`; fatigue's `desc` is `char.fatigue_desc()`), `_calendar` (`:167`), `push` (`:270`), `push_soon` (`:375`). It imports `encumbrance`, `gametime_utils`, `room_text`, `weather` and `wounds`, and not `melee`.

**The body.** `world/wounds.py`, 1 313 lines: `level` (`:167`), `health_shown` (`:227`), `LEVEL_WORDS`, `STATE_WORDS`, `BLEEDING`, `TENDED` (`:252`–`:256`), `report` (`:265`; a location with nothing to say has no line), `maxima_of` (`:327`), `damage_of` (`:341`), `health_of` (`:353`), `states_of` (`:378`), `tended_of` (`:653`), `mark_tended` (`:670`), `restore_use` (`:753`), `cure_maimed` (`:789`), `clocks_of` (`:1046`), `start_clock` (`:1076`), `stop_clock` (`:1220`); `damage` takes a Hero Point at `:559`. `world/body.py`: `combat_actions` (`:67`), `LOCATIONS` (`:211`), `derived` (`:297`). `world/fatigue.py`: `LEVELS` (`:68`), six, *debilitated* first. `typeclasses/characters.py`: `combat_actions_max` (`:1320`), `health_desc` (`:1499`), `fatigue_desc` (`:1519`), `apply_health_damage` (`:2052`), whose push of `char` is at `:2134`.

**Hero Points.** `world/hero_points.py`, 188 lines: `START` (`:32`), `CAP` 4 (`:36`), `points` (`:51`), `accrue` (`:85`), `set_glancing` (`:134`), `take_for_glancing` (`:163`). `world/survival_ticker.py`: `hero_points.accrue` at `:125`, under a comment that leaves the push to CL; the tick's push, `survival` and `world`, at `:130`. `commands/character_commands.py`: `sheet`'s row at `:441`.

**The treatment.** `world/treatment.py`, 434 lines: `_mend` (`:215`) pushes `char` at `:232`; in `first_aid` (`:236`) `stop_clock` at `:282`, `restore_use` at `:284`, `_mend` at `:298`, `mark_tended` at `:300`; in `surgery`, `cure_maimed` at `:429` and `_mend` at `:431`. The four writers have no other caller in `world/`, `commands/` or `typeclasses/`.

**The fight.** `world/melee.py`, 3 697 lines: `ROUND_SECONDS` 5 (`:825`), `pool_size` (`:997`), `actions_left` (`:1028`), `spend` (`:1065`), `forfeit` (`:1083`), `intent_of` (`:2728`), `attackers_of` (`:2748`), `loaded` (`:3047`), `begin` (`:3117`), `_end` (`:3565`), `_beat` (`:3578`). `spend` and `forfeit` are called at ten sites, all in this file. The module imports nothing that imports `client_state`, and does not import it.

**The census.** `tests/test_client_state.py`, 1 505 lines: `TestPushCensus` (`:989`), `SITES` (`:997`), `WOUND_ATTRIBUTES` (`:1120`), `DOOR_WRITES` (`:1122`), `NOT_PANEL` (`:1190`), `DOORS` (`:1260`).

**The client.** `web/templates/webclient/webclient.html`: `#pw-char` at `:58`–`:67`, the figure one `<img>` of `body_base.png` at 128 × 256 (`:60`); the fatigue row at `:80`–`:84`. `web/static/polishedworld/js/pw_char.js`, 100 lines: `charView` (`:44`), `writeChar` (`:66`), the renderer on `pw_state.on("char")` (`:85`); it writes text and attributes and never markup (W5.1 lock 1A). `pw_survival.js`, 89 lines. `web/static/polishedworld/css/webclient.css`: `--pw-health`, `--pw-warning`, `--pw-serious`, `--pw-critical` (`:38`–`:42`), `.pw-figure` (`:239`). `web/static/polishedworld/characters/body/`: `body_base.png` and seven masks, each 32 × 64 RGBA in two colours — white where the zone is, transparent elsewhere (Art Style Guide §5).

---

## 4. What was run

**The catalogue loop,** 75/0 before this document and 76/0 with it.

**The client's tests,** `node --test tests/js/*.js` at `f57502a` (Node 22): 146 tests, 146 pass.

**Today's client against tomorrow's snapshot** (CLD2). `charView` from `pw_char.js`, given today's `char` and the same with `locations`, `hero_points` and `combat_actions` added: the two views are equal. LC1 can ship before LC2 and the panel does not change. CL-T3 keeps the run as a test.

**The mark at the push** (CLD9 (2)). On the game's own code, Evennia installed from `requirements.txt`: `tests/test_treatment.py`'s fixture, a left leg with 3 damage, a won First Aid test with the row's die at 2, and `client_state.push` made to record what `wounds.tended_of` and `wounds.damage_of` read as it is called. One push, of `char`; at it the damage reads `{'left_leg': 1}` and the marks read empty; after the rule returns the marks read `{'left_leg'}`. A panel that showed `tended` today would show a bandaged leg unmarked until something else pushed. The probe is not kept: it is CL-T1's red test.

---

## 5. Dependency graph

```
LC1  T1 ─> T2 ─> T3
LC2  T3 ─> T4 ─> T5
LC3  T4 ─> T6      T3 ─> T7      T3 ─> T8 ─> T9      T10 (none)
LC4  T11 ─> T12
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): CL-T1 CLM1–CLM4, T2 CLM5–CLM11, T3 CLM12–CLM15, T4 CLM16–CLM20, T5 CLM21–CLM26, T6 CLM27–CLM31, T7 CLM32–CLM37, T8 CLM38–CLM45, T9 CLM46–CLM48, T10 CLM49–CLM53. A mutant of the JavaScript is made and run by hand against `node --test`.

**Between CL-T3 and CL-T4 the server sends what no client draws** (§4). **Between CL-T4 and CL-T6 a useless limb reads as its wound level alone.** **Between CL-T7's server half and its client half nothing is merged:** they are one task. Nothing is merged between any of them.

**The names below are proposals** — the functions, the fields' keys, the element ids, the classes, the panel's own words. Each is taken at its task's STOPP 0, the wording against the Tone Guide and `status`' own words. **Each task's *In-game check* says what is done and what is seen; the whole line is written and tried through `CmdPy` in the sandbox at the task** (lessons 502, 509, 553, 554), and what the browser shows is read from Adam's screenshot. **A *Shipped* line is written in the task's own turn.**

---

## 6. Component LC1 — What the server owes

### Task CL-T1 — The push after the last write
- **Goal:** every write the panel will show stands under a caller that pushes `char` after it, and the census says so (CLD9).
- **Dependencies:** none.
- **Approach:** in `treatment.first_aid` the push must follow `mark_tended`. Two ways, chosen at STOPP 0 (OQ-CL2): `_mend` schedules with `push_soon`, so the snapshot is built once the rule has returned; or the push leaves `_mend` for the end of each rule. The census keeps one caller for each door, so the choice is read against `DOOR_WRITES` and `SITES` first. The seven rows of `stop_clock`, `restore_use`, `cure_maimed` and `mark_tended` leave `NOT_PANEL` for the table that names their caller; `_come_to`, `note_source` and the skills stay.
- **Testing:** §4's probe as a test — at the push after a won Injured row the mark is read; a won Major row and the clock; a won Serious row and the limb's use; a won operation and *maimed*; a lost and a fumbled test, which push as they do today; the census with each of the seven rows put back.
- **Red before green:** the mark reads empty at the push.
- **Mutations (CLM1–CLM4):** the push before the mark; no push after a won operation; a row left in `NOT_PANEL`; the push sent to the healer.
- **In-game check:** none that a player sees before CL-T4; `py` with a spy on `push`, in the sandbox.
- **Commit:** `fix(treatment): the push follows the mark (CLD9)`
- **Shipped (Rev 2):** `70c2b42` on `feature/character-panel`, tree `eac1035`, parent `e8e61cb`; the sandbox's commit (`50904d7`) and a `git am` on a fresh clone of `origin` (`3a8925b`) gave the same tree. BACKLOG read before STOPP 0 for every entry naming `NOT_PANEL`, `_mend`, `DOOR_WRITES`, `mark_tended` or `tended`: none is about the push, and no entry changes. **Read at STOPP 0:** `test_every_door_has_one_caller_and_it_pushes` counts the calls made in a function's own body and asks that same function to push, so a door's caller is the function that calls it, not one above it; from CL-T1 those are `first_aid` (`stop_clock`, `restore_use`, `mark_tended`), `surgery` (`cure_maimed`) and `_mend` (`mend`). OQ-CL2's first way, run in the sandbox — `push_soon` in `_mend`, the four in `DOORS`, the seven rows under the rules — failed 7 of the census's 8 tests, one per moved row. `push_soon` is written *for hook sites only* (`world/client_state.py:375`). Choices at STOPP 0 (Adam, 2026-12-12, as recommended): **B1** — the push leaves `_mend` for the end of each rule, after `mark_tended` in `first_aid` and after `_mend` in `surgery`, once per won row or won operation; `_mend` stays `mend`'s one caller (HL-T12a's shared mender) and pushes nothing; the census gains `RELAYS`, a door's caller that leaves the push to the callers it names, and the door test asks those callers to push its domain; *rejected:* A2, `push_soon` in all three, coalesced into one send (three calls for one, a deferred push where every other door's caller pushes at once, and the rules' push-counting tests run on the fake reactor, where a `delay` run at once would hide the bug); B2, `_mend` gone and `mend` with two callers (against HL-T12a's choice, and `DOOR_WRITES` with more than one caller to a row). **Built:** `DOORS` gains the four; their seven writes leave `NOT_PANEL` for `DOOR_WRITES`; `SITES` loses `_mend`'s push and gains one in each rule; `RELAYS` holds `_mend` → `first_aid`, `surgery`, with a test that it is called once by each and by no other, stands as a caller in `DOOR_WRITES`, and pushes nothing; and a test that no door's write stands in `NOT_PANEL`, the one this task's *Testing* line called *the census with each of the seven rows put back*. `_come_to` and `note_source` stay `NOT_PANEL`. The census's comment block gains a dated paragraph; `world/wounds.py`'s module docstring and those of `mark_tended`, `restore_use` and `cure_maimed`, and `commands/healing_commands.py`'s note on `operate`, said `NOT_PANEL` or *`_mend` pushes* and follow the code. **Tests:** `TestThePushFollowsTheLastWrite` in `tests/test_treatment.py` (five: a won Injured, Major, Serious and unconsciousness row each read at the one push, to the patient, of `char`; a lost test pushes nothing and a fumble only the writer's push) and in `tests/test_surgery.py` (two: *maimed* taken, and the critical's point landed, at the push). Red: the three won rows that mark read the mark empty at the push. Two census tests added, ten in `TestPushCensus`. CLM1–CLM4 killed as predicted (3, 5, 1, 5; `tools/mutants/cl_t1.toml`, baseline 85 OK). Targeted run, nine modules (`test_treatment`, `test_surgery`, `test_client_state`, `test_treat_command`, `test_operate_command`, `test_wound_mend`, `test_first_aid`, `test_wound_treatment_hold`, `test_bandage`): 329 OK. In-game check: none, as written; nothing a player sees changes before CL-T4.

### Task CL-T2 — Seven locations, as data
- **Goal:** `world/wounds.py` answers what each of a body's seven locations is, for a panel (CLD3).
- **Dependencies:** CL-T1.
- **Approach:** a reader beside `report`, built from the same readers — `maxima_of`, `damage_of`, `level`, `states_of`, `clocks_of`, `tended_of` — and returning seven dicts in `LOCATIONS`' order; an empty list for an object with no body, as `report`. `name` is the key with its underscore as a space, as `report` writes it. Whether `report` is then rebuilt on the new reader, so the two cannot differ, is STOPP 0's. Only reads.
- **Testing:** an unhurt body, seven *intact*; each level at its boundary, the more severe; a negative `hp`; *useless* and *maimed*; a running clock and a stopped one; a mark; a starving body's seven Minor Wounds, which `report` leaves out and this does not; an object with no body; that every line `report` gives has its entry here with the same words.
- **Red before green:** the reader does not exist.
- **Mutations (CLM5–CLM11):** a location left out when intact; the stored damage's order kept; the boundary taken as the milder level; `state` given the stored key (*disabled*) and not `status`' word; `bleeding` true for a stopped clock; `tended` read from the states; `hp` floored at 0.
- **In-game check:** `py` on `tester` before and after a blow through the door.
- **Commit:** `feat(wounds): seven locations as data (CLD3)`
- **Shipped (Rev 3):** `13cfe10` on `feature/character-panel`, tree `67927a6`, parent `70c2b42`; the sandbox's commit (`236a8f3`) and a `git am` on a fresh clone of `origin` gave the same tree, as did Adam's `git am`. **Read at STOPP 0:** `report` lists a location only when it has something to say — a level word (Serious or Major), a state, a running clock or a mark — so a starving body's seven Minor Wounds have no line, where the reader gives all seven; a stopped clock leaves `wound_clocks` (`stop_clock` deletes its key), so `bleeding` is the key's presence in `clocks_of`. On the branch `report` stands at `world/wounds.py:269`, CL-T1 having added seven lines above it. Choices at STOPP 0 (Adam, 2026-12-12, as recommended): **A** — `report` is rebuilt on the reader: its lines are made from the entries, one with nothing to say skipped as before, and only a clock's minutes are read beside them, so what `status` prints and what a panel is sent cannot differ; *rejected:* B, two loops over the same readers held together by one test. The reader is **`locations_of`**, beside `maxima_of`, `damage_of`, `states_of`, `clocks_of` and `tended_of`; *rejected:* `locations`, which would read like the imported `LOCATIONS`. **Built:** `wounds.locations_of(char)`, seven dicts with CLD3's eight keys, `state` from `STATE_WORDS` and no clock; `report`'s docstring says it is built on it. **Tests:** `tests/test_wound_locations.py`, ten, on `test_wound_report`'s fixture: an unhurt body, seven *intact*; the body's order when the stored damage keeps another; each level at its boundary, the more severe; a negative `hp`; *useless* and *maimed*; a running clock and a stopped one; a mark; a starving body's seven Minor Wounds, which `report` leaves out; an object with no body; and every line `report` gives with its entry and the same words, and every entry with something to say with its line. Red: no `locations_of` (10 errors). `tests/test_wound_report.py` is unchanged and green (18). The ring — the two modules and `TestPushCensus` — 38 OK; the census is unchanged, the reader writing nothing (lesson 745). CLM5–CLM11 killed as predicted (4, 3, 9, 3, 2, 11, 9; `tools/mutants/cl_t2.toml`, baseline 28 OK); since `report` is built on the reader, `test_wound_report` kills each of the seven as well. The whole suite waits for the slice's end (Adam, 2026-12-12). **In-game check** (Adam's screenshot): `locations_of` on `tester` `#168` gave seven entries in the body's order — head 4/4, chest 2/6 *minor*, abdomen 5/5, right arm 0/3 *serious*, *useless*, left arm 3/3, right leg 3/4 *minor*, left leg 0/4 *serious*, *useless*, none bleeding or tended — and after `apply_health_damage(2, location="left_arm")` the left arm read 1/3 *minor* and the other six were unchanged.

### Task CL-T3 — `locations` in `char`
- **Goal:** the `char` snapshot carries `locations` (CLD3).
- **Dependencies:** CL-T2.
- **Approach:** one key in `char_snapshot`, from CL-T2's reader. The snapshot's own tests (`test_keys_and_types`) gain the key. §4's run of today's `charView` against the new snapshot is kept in `tests/js/test_pw_char.js`. `health` is not touched (CLD8).
- **Testing:** the keys and their types; an object with no body; the list equal to the reader's; JSON-safe (no set, no tuple); the Node test.
- **Red before green:** `test_keys_and_types` with the new key.
- **Mutations (CLM12–CLM15):** the key left out; `health` built from `locations`; the reader called twice with a write between; the list sent in another order.
- **In-game check:** the browser's console, `pw_state`'s last `char`, after a wound: seven entries, the struck one changed. The panel looks as it did.
- **Commit:** `feat(client): the seven locations in char (CLD3)`

---

## 7. Component LC2 — The thin panel

### Task CL-T4 — The table
- **Goal:** the panel lists the seven locations, each with its Hit Points and its level in words (CLD2, CLD10).
- **Dependencies:** CL-T3.
- **Approach:** static markup in `webclient.html` — seven rows, each a name, the numbers and a word — beside the figure; `charView` gains `locations`, each row's text made from the entry (the level's word for Serious and Major as `LEVEL_WORDS` has it, sent or mapped is STOPP 0's); `writeChar` copies. A snapshot with no `locations` hides the table (an older server, or an object with no body). Where the table stands when the panel is narrow is STOPP 0's (OQ-CL5), read against the page at the widths the layout has.
- **Testing:** Node — seven rows from seven entries; a negative figure; no `locations`; the words; the template's tests for the new ids, and that the script is still no Evennia plugin.
- **Red before green:** `charView(snapshot).locations` is undefined.
- **Mutations (CLM16–CLM20):** the rows in the snapshot's order reversed; `hp` shown floored; the word left out for a Major Wound; the table shown empty for no `locations`; markup written from the script.
- **In-game check:** `tester` struck in an arm; the row read in Adam's screenshot against `status`.
- **Commit:** `feat(webclient): the hit locations' table (CLD2)`

### Task CL-T5 — The zones
- **Goal:** the figure's seven zones take the colour of their wound level (CLD2).
- **Dependencies:** CL-T4.
- **Approach:** seven elements over `body_base.png`, each masked by its zone's file with CSS `mask-image` (and the `-webkit-` form), sized as the figure (128 × 256, `image-rendering: pixelated`, WC10); each carries its level as an attribute the script writes, and the stylesheet colours by it: `--pw-health`, `--pw-warning`, `--pw-serious`, `--pw-critical`. The key under the table names the four levels with their colours. The figure's `alt` says in words what the colours say (*name, health word: location level, state*), so nothing is told by colour alone (Art Style Guide §7). The figure's right and left follow the guide's convention, read before the masks are placed. A browser without `mask-image` shows the untinted figure and the table.
- **Testing:** Node — each zone's level from its entry; the `alt` for an unhurt body, one wound, two; the theme's tests for the four classes and the masks' paths; the template's for seven zones.
- **Red before green:** `charView(snapshot).zones` is undefined.
- **Mutations (CLM21–CLM26):** right and left exchanged; a Minor Wound given the intact colour; the `alt` without the wounds; a zone keeping its last level when the next snapshot has it intact; the masks stretched (no `pixelated`); the key's order against the levels'.
- **In-game check:** a wound in each of two locations; the figure, the table and the key in Adam's screenshot, at the client's real size.
- **Commit:** `feat(webclient): the figure's zones by wound level (CLD2)`

---

## 8. Component LC3 — The layers

### Task CL-T6 — The states
- **Goal:** a useless or maimed limb, a bleeding location and a tended one show as words of their own, on the row and as chips (Art Style Guide §6).
- **Dependencies:** CL-T4.
- **Approach:** the row's last cell takes the entry's `state`, `bleeding` and `tended`; under the key a list *Active states* gets a chip for each state and each bleeding location (*useless right arm*, *bleeding chest*). The mark is text and CSS, as the reference's square is; whether it is a letter, a word or a pixel icon is STOPP 0's (OQ-CL4) — an icon is a brief for the art and not this task. The list is hidden when empty.
- **Testing:** Node — each of the four alone and together; the chips' order, `LOCATIONS`'; none; a state the client does not know shown as its own word.
- **Red before green:** a useless arm's row reads as its level alone.
- **Mutations (CLM27–CLM31):** *tended* given a chip; *maimed* shown as *useless*; the chips kept from the last snapshot; the bleeding chip without its location; the list shown empty.
- **In-game check:** a limb made useless through the door with a lost Resilience test, then bandaged by `Tester2`: the row and the chip, then *tended*.
- **Commit:** `feat(webclient): a limb's state in words (CLD3)`

### Task CL-T7 — Hero Points
- **Goal:** the panel shows *Hero Points n/4*, and moves when a point lands or is spent (CLD4).
- **Dependencies:** CL-T3.
- **Approach:** `char["hero_points"]` from `points` and `CAP`. In `survival_ticker._deplete_character`, `char` joins the push when `accrue` is true, and only then; the comment at `:122` goes, and the census's `SITES` follows. A test pins that a *Glancing Blow* pushes `char` with the point gone. The row and its four squares in the markup; `charView` gives the text and how many squares are full.
- **Testing:** the field at 0, 2 and 4, and with nothing stored (`START`); a tick that lands a point, one push of `char` with the new number; a tick that lands none, no push of `char`; a Glancing Blow; `hero glancing off`, no push; Node — the text, the squares, no field.
- **Red before green:** a tick that lands a point pushes `survival` and `world` alone.
- **Mutations (CLM32–CLM37):** `char` pushed at every tick; pushed before `accrue`; `max` read as `START`; a stored 0 read as `START`; the squares counted from `max`; the row hidden at 0.
- **In-game check:** `py` to set the stamp a game day back and wait for the tick: the line, and the square. A blow through the door that would be a Major Wound.
- **Commit:** `feat(client): Hero Points in the panel (CLD4)`

### Task CL-T8 — Combat Actions, on the server
- **Goal:** `char` says the pool's size while a fight holds the body, and is pushed when that begins and ends (CLD5).
- **Dependencies:** CL-T3.
- **Approach:** STOPP 0 first, with OQ-CL3: `begin`, `_end`, a change of target, a body that leaves the room, a creature's own beginning against a player, a death and a reload are each read for whether the answer of *in a fight* changes there, for the attacker and for its target. The import: `client_state` reading `melee` and `melee` pushing through `client_state` is a circle; the body's own answer on `Character` (as `combat_actions_max`), or an import at the call as `world/weather.py` has, breaks it. `tests/test_melee_census.py` is read first for what the fight's module may call. The field is None, or `{"max": melee.pool_size(char)}`.
- **Testing:** the field outside a fight; as an attacker; as a target with no intent; with a shield's one more; Exhausted; the pushes at each door STOPP 0 names, to both bodies, and none inside a beat; a creature gets no push; a reload ends the fight and the field reads None at the next push.
- **Red before green:** an attacker's `char` has no `combat_actions`.
- **Mutations (CLM38–CLM45):** the target not counted as in a fight; the size without the shield; `actions_left` sent for the size; no push at the end; a push at every beat; the push to the attacker alone; the field kept after the target has left; a creature pushed.
- **In-game check:** `tester` attacks the wolf, or a rabbit; the console's `char` at the beginning and at the end.
- **Commit:** `feat(client): the pool's size while a fight holds (CLD5)`

### Task CL-T9 — Combat Actions, in the panel
- **Goal:** the row *Combat Actions n*, with a square for each, shown only in a fight (CLD5).
- **Dependencies:** CL-T8.
- **Approach:** static markup under the table, a block *Combat* that holds this row and CL-T7's; the row hidden while the field is None or absent; the squares written by count.
- **Testing:** Node — None, absent, 3, 4; the row's hidden state; the squares.
- **Red before green:** a snapshot in a fight shows no row.
- **Mutations (CLM46–CLM48):** the row shown for None; the squares one short; the row left shown after a snapshot without the field.
- **In-game check:** a fight begun and ended, with and without a shield in the other hand; Adam's screenshot of each.
- **Commit:** `feat(webclient): Combat Actions in a fight (CLD5)`

### Task CL-T10 — The fatigue levels
- **Goal:** the survival panel shows Legend's six fatigue levels and lights the body's own (CLD7).
- **Dependencies:** none.
- **Approach:** `survival["fatigue"]["levels"]`, the words of `world.fatigue.LEVELS`, *fresh* first; None for a body with no gauge stays None. Six chips in the markup's fatigue block, their words written from the snapshot; the one equal to `desc` marked, in shape or weight as well as colour (Art Style Guide §7). No new push.
- **Testing:** the list, its order and its length; hunger and thirst without the key; Node — the lit chip at each level; a `desc` that is none of the six lights none; no `levels`, the chips hidden.
- **Red before green:** `survival["fatigue"]` has three keys.
- **Mutations (CLM49–CLM53):** the list in `LEVELS`' own order, worst first; a seventh word; the lit chip chosen by the gauge's number in the script; two lit; the gauge's row removed.
- **In-game check:** `py` to lower the gauge a level at a time; the chips in Adam's screenshot against `status`.
- **Commit:** `feat(client): the six fatigue levels (CLD7)`

---

## 9. Component LC4 — Close-out

### Task CL-T11 — Protocol, suite and merge
- **Approach:** the whole suite once, in parallel (`ForkTestRunner`), and `node --test tests/js/*.js`; the in-game protocol on the work database, written at the task from each task's *In-game check*: a wound by a shot or through the door, a bandage, a fight with the wolf, a point landing, a level of fatigue — each read in the browser beside `status`, `sheet` and `hero`. The Alpha Runbook needs no entry for an older database: the slice stores nothing. The merge by a merge commit through a PR; whether it is tagged is asked at the task, as OQ-ML7 was.

### Task CL-T12 — Documentation
- **Approach:** two commits if it is heavy, as PJ-T27 was. **(a) The designs:** this document's text follows what was built; Combat Design's dated notes at HE7 and WN11; Combat Decomposition row 13 and the Status line; the Webclient Decomposition's WC12 and the Art Style Guide §6, dated. **(b) The references, the registers and the lessons:** Testing Reference (§22.1, §27.2), System Map, `AGENTS.md`, BACKLOG (the entry DONE), roadmap, README, HANDOFF, and the lesson candidates not yet in the register.

---

## 10. Open questions (each with what closes it)

- **OQ-CL1 — The Combat Actions left at this moment.** Not shown (CLD5). The field has room for `current` beside `max`. **Closes at:** the alpha's reports — players asking why a blow was not parried — or the first rule that lets a player spend a Combat Action by choice.
- **OQ-CL2 — How the push follows the mark.** `push_soon` in `_mend`, or the push at the end of each rule (CLD9 (2)). **Closes at:** CL-T1's STOPP 0, with the census read. **Closed** at CL-T1's STOPP 0: the push at the end of each rule, since the census asks a door's own caller to push and the rules call four doors themselves; `_mend` stays and pushes nothing, named in the census's `RELAYS` (CL-T1's *Shipped* line).
- **OQ-CL3 — The fight's doors, and who imports whom.** Where *in a fight* changes for an attacker and for a target, and how `client_state` and `melee` meet without a circle (CLD5 (3)). **Closes at:** CL-T8's STOPP 0.
- **OQ-CL4 — The mark for a limb's state.** A letter, a word or an icon (CL-T6). **Closes at:** CL-T6's STOPP 0; an icon would be a brief and a BACKLOG entry.
- **OQ-CL5 — The table in a narrow panel.** Beside the figure or under it (CL-T4). **Closes at:** CL-T4's STOPP 0, on the page.

---

## 11. Consequences worth reading twice

1. **The panel says where a body is hurt,** and `status` is no longer the only place that does. The two use the same words.
2. **`char` is larger,** by seven small entries and two fields, at every push of it. No push is added but two (CLD9 (5)).
3. **The census's `NOT_PANEL` loses seven rows** (CLD9): from CL-T1 a new writer of a wound state or a mark must stand under a caller that pushes.
4. **A bandage shows at once,** which it could not have before CL-T1 (§4).
5. **Combat Actions show a size and not a count** (CLD5): a player sees that a shield gives one more and that exhaustion takes them, and does not see the pool drain.
6. **A target is in a fight** (CLD5 (2)): the row appears for a player a wolf has chosen, before the player has typed anything.
7. **Hero Points are seen unasked for the first time** (CLD4), where HE7 showed them in `sheet` and `hero` alone. The way to the next point is still not shown.
8. **The shot has no place in the panel** (CLD6): a slinger reads *loaded* in the text.
9. **The fatigue chips stand in the survival panel,** not under the figure as the picture has them (CLD7 (3)).
10. **The picture is followed where the guide allows** (§1): four squares for Hero Points, English words, and a head that is green when it is whole.
11. **An older client is not broken by a newer server** (§4), so LC1 could be deployed alone; nothing is, the slice having one merge.

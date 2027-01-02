# PolishedWorld — Hearth Magic Decomposition (Magic Design's slice 1: MH)

> **Rev 5 · 2027-01-02** — docs only, on `main`, with BACKLOG Rev 245 and README Rev 309: the status line, MH-T4's *Shipped* line, and dated notes at MH-T5, MH-T12 and MH-T13. `feature/hearth-magic` holds four commits, `2a59bf3`, `b0346be`, `736b0e5` and `a17c029`; nothing is merged. No choice of §2 changes. MH-T5 is next, and the next free mutant is MHM75.
> **Rev 4 · 2027-01-02** — docs only, on `main`, with README Rev 308: the status line, MH-T3's *Shipped* line, OQ-MH2 and OQ-MH3 closed, and dated notes at MH-T5, MH-T7 and MH-T12. `feature/hearth-magic` holds three commits, `2a59bf3`, `b0346be` and `736b0e5`; nothing is merged. No choice of §2 changes. MH-T4 is next, and the next free mutant is MHM56.
> **Rev 3 · 2027-01-02** — docs only, on `main`, with README Rev 307: the status line, MH-T2's *Shipped* line, OQ-MH1 closed, and dated notes at MH-T11 and MH-T12. `feature/hearth-magic` holds two commits, `2a59bf3` and `b0346be`; nothing is merged. No choice of §2 changes. MH-T3 is next, and the next free mutant is MHM32.
> **Rev 2 · 2027-01-02** — docs only, on `main`, with README Rev 306: the status line, MH-T1's *Shipped* line and a dated note at MH-T2. `feature/hearth-magic` holds one commit, `2a59bf3`; nothing is merged. No choice of §2 changes. MH-T2 is next, and the next free mutant is MHM17.
> **Rev 1 · 2027-01-02** — first version, docs only, with `docs/system_designs/PolishedWorld_Magic_Design.md` Rev 2, BACKLOG Rev 244, roadmap Rev 167, `docs/system_designs/HANDOFF.md` Rev 82 and README Rev 305. Decomposes magic's first slice, the hearth. Nineteen choices (MHD1–MHD19), all taken by Adam on 2027-01-02, each as recommended, and thirteen tasks (MH-T1–MH-T13). **In short:** Magic Points are one stored number that sleep gives back; spells travel by the four commands recipes travel by; `cast` takes the points when its time is out; and *Ignite*, *Warmth* and *Cauterise* are the three forms later spells use again.
> **Canonical:** `docs/PolishedWorld_Hearth_Magic_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Magic_Design.md` §5, 1: MG2–MG14, MG16 and MG18, under MG17's three rules; `docs/PolishedWorld_Sleep_Decomposition.md` §8, 1; `docs/PolishedWorld_Tone_Guide.md` §5 for every line; `docs/roadmap.md`, *Next* and *Stage 7*.
**Status:** in progress (Rev 5). MHD1–MHD19 are locked (§2). MH-T1–MH-T4 are done, on `feature/hearth-magic`, not merged. **MH-T5 is next.**
**Feature branch:** `feature/hearth-magic`, one branch and one merge (MHD19). Create it with `git switch -c feature/hearth-magic --no-track origin/main` when MH-T1 writes code. MH-T13 goes on `main`.
**Labels:** MH (the slice, for *magic, hearth*), MHD (choices, §2), MH-T (tasks), MHM (mutations), OQ-MH (open questions, §7). `MH` followed by a digit, a hyphen or one of these letters had no hit in `docs/`, `AGENTS.md`, `CLAUDE.md`, `world/`, `commands/`, `typeclasses/`, `server/`, `web/`, `tools/` or `tests/` on 2027-01-02. The design's own labels are MG.

---

## 1. What the slice is

Nobody in the game can do magic, and nothing says that there is any. After the slice, three scrolls more lie in the Old Temple. Who reads one can light wood with no flint, keep off some of the cold for a quarter of an hour, or steady their hands for a wound. About one casting in four succeeds at first, each costs strength, and the strength comes back in sleep. After five that succeed they can teach it, write it down or bind it in a book.

Comfort's three questions (EP2) are answered in the design note, its §4.

**What it leaves alone, by decision:**

- **Spell foci** (MG15), a slice of their own.
- **Anything aimed at someone else:** resistance, Persistence and the pace of a fight (Magic §5, 4).
- ***Heal*, *Endurance* and *Repair*,** which have no price yet (MG17, OQ-MG5), and *Light*.
- **Meditation** (MG4) and any other way to points than one's own body (MG7).
- **The webclient's panel** (MHD13; §8, 1).
- **The half of BACKLOG *A trade or a lesson can be finished with a sleeper* that is a trade.**

---

## 2. The choices

Put to Adam at five STOPPs on 2027-01-02 and taken as recommended.

### The body

- **MHD1 — One module writes the points, and no record means full.** `world/magic_points.py` is the one writer of one Attribute: how much is left, and the game second it was last reckoned. The ceiling is POW, read each time (MG3). From empty to full takes 12 game hours whatever the POW, so a game second gives POW parts of 43,200 to a point, and what is stored is whole parts: nothing is lost to rounding however often it is reckoned. Whole points are what is shown, spent and compared. A body that never cast has nothing stored and needs no backfill. *Rejected:* a gauge among the traits, which stores a ceiling of its own; a float, as `awake_seconds` is; points written by `cast` and by sleep, two writers.
- **MHD2 — Sleep hands its hours to that module, as it does to `world/fatigue.py`.** `world/sleep.py` learns that a body has points and nothing of spells. As a sleep begins, the hours awake are settled. At each `reckon` the hours just slept are handed over with whether there was bedding: at the book's double rate on bedding and its plain rate on the ground (MG4), and since those hours are the book's already, the twelve times at the keyboard comes with them. `lie_down`, `_wait` and `_is_over` ask how many hours are left to full, which is the third reason to lie down and to go on (MG5). Every road goes through `reckon`: a waking, a step, a log-out, a login, a crash, a reload. Between two reckonings a reading counts the awake rate, so it can be thirty seconds short and never too high. **A consequence:** a tired caster on the bare ground may sleep fifteen minutes and not ten; `wake` is open all the while. *Rejected:* a points module that reads sleep's record, which is gone when the sleep is, so the hours must be handed over anyway; a register where systems announce reasons to sleep, machinery for one.
- **MHD3 — A body that has emptied itself lies as a wound would lay it** (closes OQ-MG7): `wounds.knock_out` with no location and (21 − CON) / `TIME_FACTOR` real minutes, two minutes and fifteen seconds at CON 12 (MG6). The design note thought that it did not fit. It does: the minutes are converted at the call, and nothing asks for a location (§3). What is missing is lines of its own, since those of a wound speak of pain. What it gives unbuilt: a stored time that a reload keeps, *senseless* in the short description, the one refusal, helplessness, and First Aid's unconsciousness row, so that a friend with a bandage can wake it. A won Resilience test costs a level of tiredness instead (core p. 154). *Rejected:* the collapse, which lets go as soon as tiredness has left 0, so a rested body would wake at the first reckoning, and which gives points at the rate of sleep, so that it would pay to empty oneself; a third state, which every reader of helplessness would have to learn.

**OQ-MG6** was answered by Adam before this session, as the note leaned: a `rest` at the keyboard gives points at the rate of being awake, and only sleep is faster. `_rest_tick` is not touched.

### Knowledge

- **MHD4 — A list of spells of its own, and one place that looks a word up.** `world/spells.py` holds the spells. `world/knowledge.py` gets one lookup that answers for both kinds: what it is called, whether this body knows it, whether it may pass it on, and how it is learned. `teach`, `learn`, `inscribe` and `scribe` ask there and no longer the recipe registry. `craft`, `recipes` and the crafts' titles read the registry and so never see a spell (MG8). *Rejected:* a branch in each of the four commands; `teach spell ignite`, since the player is to learn no new form.
- **MHD5 — A whole name goes before a shortened one, and no spell may be called what a recipe is.** A test holds the second. Exact in either kind, then the start of a name in both, then a part of one; more than one fit is no fit, as for recipes today. None of the three meets one of the 45 recipes. **Who does not know a spell gets the answer a made-up word gets,** or the commands would say which spells there are (MG7). A recipe is answered for as before.
- **MHD6 — What is known is a tag, and what has succeeded is counted by `cast` alone.** Tags in a category of their own beside `known_recipe`; the count in an Attribute of its own. The counter shares its code with `RecipeMasteryHandler` and not the handler whole, whose `all()` is the recipe registry's and whose `modifier()` is a bonus to the roll that magic does not have. Five give the right to pass a spell on (MG8).
- **MHD7 — A scroll carries a recipe or a spell, a book may carry both.** The scroll costs the same cloth, and says what the spell does, so that a buyer knows what is bought. The book still wants Craft 50, which is the binding's. *Rejected:* books of magic alone, one rule more that gives nothing.
- **MHD8 — Two faults in the code this changes are mended with it.** (1) `learn` takes any crafted thing for a scroll: a thing says by a method what it teaches, and only a scroll and a book have one. BACKLOG has the entry, new with this document. (2) A sleeping, fallen or senseless teacher finishes no lesson (BACKLOG, whose trigger is this change; magic makes it commoner). *Rejected:* mending `learn` by itself first, since MH-T4 writes the same lines anew.

### Casting

- **MHD9 — Nothing is taken before the time is out.** At the start: is the spell known, do the points reach, is there anything for it to do. Then the slot, and a line to the caster and one to the room. When the time is out: the slot is claimed first; the same questions are asked again, and one that fails now costs nothing and rolls nothing; the roll; the points; the effect; the count and the skill; the log's line (MG18); the lines; and last what it costs to be emptied. An effect that raises gives the points back. So of two who light one fire the second is told that it burns, and pays nothing. *Rejected:* points taken at the start, which every interruption would have to give back.
- **MHD10 — Without a number a spell is cast at Magnitude 1,** so that nobody pays more than they asked. *Ignite* has one strength in the book (core p. 166), and another number is refused. *Rejected:* the strongest one can, which empties a caster by mistake.
- **MHD11 — The last point is asked for by a word.** A casting can empty its caster in one case, when its Magnitude is all the points that are left. Then nothing begins, and the line says why and what to type: `cast ignite anyway`. *Rejected:* a warning while it runs, five seconds being too short to read it and type `stop`; a yes-or-no question, which `pay` and `@economy mint` turned down for the whole code (`commands/currency_commands.py:47`).
- **MHD12 — Who may cast.** The sleeping, the fallen and the senseless are refused by the one refusal, with a line of its own for the fallen, since no hands are needed. One whose Major Wound bleeds may cast: `treat` is open to it, and *Cauterise* would else be closed when it is wanted most. BACKLOG *A running wound's clock does not forbid every handwork* is not settled by this. In a fight the slot answers: an attacker is already attacking, and a blow ends a casting and finds the caster surprised, as it does a craft.
- **MHD13 — Text shows it, and the panel waits.** `status` has a row for the points, only for one who knows a spell (MG7). A new command, `spells`, says what one knows, how strongly one can cast it and whether one may teach it; who knows none gets a short answer that hints at nothing. Common Magic stands in the skill lists and is made there the first time, as Healing is (MG9). *Rejected:* the points on everybody's `status`, which would tell that magic is there.

### The three

- **MHD14 — *Ignite* and `build fire` light a fire by one door** in `typeclasses/fire.py`, and the one difference is whether a flint is asked for. The log keeps the fire's own `craft` line beside the casting's, so that fires are still counted. *Rejected:* a copy for magic, which the next change to a fire's rules would miss.
- **MHD15 — *Warmth* is added to what a fire gives.** A fire takes three steps of cold and the spell one a point; if only the stronger counted, a beginner's one would be worth nothing beside a fire. It dries nobody, and it heats nobody, since it takes from the cold alone. A new casting renews the time, and one weaker than what is there is refused and costs nothing. The fifteen minutes run on through a log-out and end at a death. It is a buff, as *Death's Chill* is: a reload keeps it, and its end reckons the cold anew and is told. *Rejected:* a time that stands still while one is away, by which warmth is saved up by logging out.
- **MHD16 — *Cauterise* must be awake when the work begins, and then holds until the test.** MG14 gave it five real minutes because a treatment takes up to three. `treat` does; `operate` takes two and a half, five or seven and a half, and tests last, so the spell would have gone out under the longer operations. The test uses it up, won or lost. Work that is broken off leaves it there for what is left of its five minutes, as it leaves the bandage. A reload ends the work, as today, and keeps the spell and its time. *Rejected:* ten minutes, by which it is laid long beforehand, and which is wrong again the day operations change; a spell used up as the work begins, by which a patient who walks away costs the healer the points.
- **MHD17 — The room gets a line as a casting begins and one when it succeeds.** A failure and a fumble read alike to the room, and only the caster is told what it cost (MG16). Names go through `$You()`. A caster who faints gets the wounds' own room line. The words are each task's, and these are the direction:

  | | Begins | Succeeds |
  |---|---|---|
  | *Ignite* | *bends over the wood and speaks to it, low.* | *The wood catches, though no flint was struck.* |
  | *Warmth* | *breathes slow words into cupped hands.* | *stops hunching against the cold.* |
  | *Cauterise* | *holds both hands out and speaks over them.* | *The hands have stopped shaking.* |

  Not succeeded: *Nothing comes of it.* *Rejected:* the next room hearing it. The book's ten metres a point (p. 156) have nothing to be measured by between two rooms.

### The whole

- **MHD18 — Three rows more in `SCROLLS`, and no backfill.** All three in the temple (MG11). The seed's ledger lets `seed_world()` lay out the three new ones alone where the others have been laid. `reseed_scroll` takes a spell's name too. A test holds that every spell has a source, as one does for recipes. Points, the skill and the count are made when they are needed, and the scrolls and books that exist are read as before.
- **MHD19 — One branch and one merge.** With the knowledge merged first, someone could read a scroll and have nothing to do with it. *Rejected, for the order:* `cast` before the points, by which it is built without a price and then again.

---

## 3. Verified source anchors (read 2027-01-02, `main` at `bb43e53`)

| Need | Where |
|---|---|
| Sleep begins, goes on and ends | `world/sleep.py`: `lie_down` `:420`, `stamp` `:643`, `come_back` `:659`, `reckon` `:690`, `_write` `:740`, `_wait` `:810`, `_has_all` `:838`, `_is_over` `:844`, `_close` `:959`. Each begin goes through `_write` and each end through `_close`, which calls `reckon` |
| A rested body is refused | `lie_down`: the gauge at the place's ceiling and under an hour awake |
| How one woke | `_waking_line` and `_has_all` read the gauge alone |
| The body the sleep does not stamp | `stamp` writes nothing for a body with no gauge, and `at_post_unpuppet` none for one a wound holds: both get the awake rate |
| The wound's unconsciousness | `knock_out` `world/wounds.py:937` stores `{"location", "until"}` and computes `until` by a multiplication, so a part of a minute is allowed; `_unconscious_record` `:972` asks for `until` alone; `knocked_out_by` `:1029` answers the location and First Aid compares it with the treated one, so None matches none; `_come_to` `:1065` and `COME_TO` `:106` speak of pain. `_now` `:926` stands still while the server is down |
| Waking it | `row_for(patient, None)` in `world/treatment.py` answers `UNCONSCIOUS`, and a won test calls `wounds.revive` |
| A log-out while out | `holds_body` keeps the body from turning to stone until the time has passed |
| A level of tiredness | `LEVEL_POINTS` `world/fatigue.py`; the survival tick takes one at `world/survival_ticker.py:129`. No function lowers by a level |
| One refusal | `refuse_if_collapsed` `typeclasses/characters.py:2762`; the lists in `tests/test_refused_alike.py` |
| The slot and a blow | `world/timed_actions.py`; `_surprise` in `world/fight.py` interrupts a slot that holds anything but an attack |
| What is known | `knows_recipe`, `learn_recipe`, `known_recipes` `typeclasses/characters.py:2151`, tags in `KNOWN_RECIPE_CATEGORY` `:164` |
| The right to pass on | `_can_transmit` `world/knowledge.py:192`; `MASTERY_TRANSMIT_THRESHOLD` in `world/recipe_mastery.py` |
| The four commands | `commands/crafting_commands.py`: `_resolve_recipe` `:151`, `CmdInscribe` `:916`, `CmdScribe` `:1032`, `CmdTeach` `:1221`, `CmdLearn` `:1342`, `_learn_from_teacher` `:1486`, `_learn_from_book` `:1610` |
| `learn` takes anything | `CmdLearn.func` reads `target.db.recipe` at `:1428` and does not ask what the target is; `world/crafting_base.py:496` writes the same Attribute on every crafted thing, for `disassemble` |
| What is written on | `Scroll.stamp` `typeclasses/scroll.py:37`, `Book.stamp` `typeclasses/books.py:50` |
| A skill made when it is needed | `ensure_healing` `world/skill_base.py:318`, `HEALING_TRAITS`; `improvable_skills` `typeclasses/characters.py:1905` |
| A fire | `CmdBuildFire.func` holds the rules and the making; `wet_over_fire` `typeclasses/fire.py:80`; `shelter.end_fallen` first |
| The cold | `comfort_of` `world/thermal.py:255` takes `radiant_warmth(room)` from the cold; `apply_thermal_stress` sets the buffs and tells |
| A buff with an end | `DeathWeakness` `world/survival_buffs.py`; in the contrib `add` stacks on what is there, so `remove` comes first, and sets a persistent `delay` to `cleanup`, which takes only what has expired (`contrib/rpg/buffs/buff.py`). Its clock is `time.time()`, which runs while the server is down |
| The treatments | `treat` `TREAT_SECONDS` 60 × 1D3; `operate` `OPERATE_SECONDS` 150 × 1D3 (`commands/healing_commands.py`). `modifier_for` `world/treatment.py:206`, `first_aid` `:240`, `surgery` `:376` |
| The seed | `SCROLLS` `world/seed_data.py:445`, `_scroll_row` `world/seeding.py:611`, `_place_scroll` `:623`, `_seed_scrolls` `:645`, `reseed_scroll` `:658` |
| The log | `KINDS` `world/activity_log.py:60`, and the report's own table in `world/activity_report.py` |
| The tests that walk the source | `tests/test_refused_alike.py` (every command in one list), `ROLL_SITES` in `tests/test_encumbrance.py`, `TestImprovementCallSiteCensus` in `tests/test_improvement_engine.py`, the push census in `tests/test_client_state.py`, `tests/test_names_census.py`, `tests/test_recipe_sources.py` |

**The book, read again:** *Legend* p. 154, Magic Points: at zero a Resilience test, won a level of Fatigue, lost 21 − CON minutes unconscious; all points back in 12 hours, or 6 *if they are fully resting, such as sleeping*. P. 159, the traits: *Progressive* is what lets a spell be cast stronger, and two castings of one spell do not stack. *Ignite* (p. 166) is not Progressive; *Cauterise* (p. 161) and *Warmth* (p. 170) are.

**What `tools/due.py` says** of the 21 files the slice touches: reached by it are BACKLOG *A trade or a lesson can be finished with a sleeper* (MHD8), *A running wound's clock does not forbid every handwork* (MHD12, not settled), *`look <scroll>` collapses the recipe block's column padding* (MH-T5's to weigh), and *Limbo greets a new player as an Evennia developer* (`world/seeding.py`; MH-T5's to weigh). Ten older mutants aimed here do not match once, and each task reads its own.

---

## 4. What was run

2027-01-02, in a script outside the repository with a test database. The home database was not opened.

1. **`learn` on a shirt.** A linen shirt with the stamp every craft gives it, carried by one who did not know the recipe: `learn` answered *You study the linen shirt and commit the linen shirt recipe to memory*, the recipe was known after it, and the shirt was gone. No roll was made.
2. **The three names** against the registry: no recipe holds one of them or is held by one.

**Worked out and not run.** At 24 %, the base of POW 12 and CHA 12, `skill_check` gives of a hundred rolls 3 criticals, 21 successes, 74 failures and 2 fumbles, and at Magnitude 1 every one costs a point. So five successes take about 21 castings and 21 points, a little under two full bodies. With a sleep on bedding between them that is **under ten real minutes to the right to teach**; *Ignite* spends ten lengths of wood on the way, and the other two nothing. OQ-MG1 asks whether a beginner is too weak; this asks the opposite of the five. Both are for the playing at home (MH-T12).

**Not run:** anything in the game; a reload under a casting or a buff.

---

## 5. Dependency graph

```
MH-T1  the points
  └── MH-T2  sleep gives them back
MH-T3  spells known, counted, and the skill
MH-T4  one lookup, and the two faults
  └── MH-T5  spells travel, and three scrolls   (and MH-T3)
MH-T6  one way to light a fire
  └── MH-T7  cast, and Ignite                   (and MH-T1, MH-T3)
        ├── MH-T8   the last point
        ├── MH-T9   Warmth
        └── MH-T10  Cauterise
MH-T11  what is shown, and the help             (and all above)
  └── MH-T12  suite, mutants, protocol, merge
        └── MH-T13  the documents
```

MH-T4 and MH-T6 change what is there and add no magic, so what they break is seen before magic is in it. MH-T8, MH-T9 and MH-T10 may change places.

---

## 6. The tasks

Each begins with its own STOPP 0 and `python3 tools/due.py` over its files, and is one session or less.

### Task MH-T1 — The points
- **Goal:** one module answers how many Magic Points a body has, and is the only one that writes them (MHD1).
- **Dependencies:** none.
- **Approach:** `world/magic_points.py`: the ceiling from POW; the whole points now; `take`, which refuses more than there is; `give_back`; a settling to now at the awake rate; the hours slept, on bedding or not; and the hours to full at either rate. Whole parts of a point are stored, 43,200 to one, with the game second (`gametime_utils.get_absolute_gametime`). A reading writes nothing. A full body's record is taken off. Imports nothing of spells, sleep or typeclasses.
- **Testing:** each row of MG4's table for POW 8, 12 and 18; the same sum reckoned once and a thousand times; a POW that falls and rises; no record; a faulty record reads as full and is logged; a clock that runs backwards; a body without POW; `take` at the edge; `give_back` never past the ceiling.
- **Red before green:** no such module.
- **Mutations:** the remainder lost at a settling; the ceiling stored; a reading that writes; bedding's rate on the ground.
- **Commit:** `feat: Magic Points, reckoned when they are asked for (MG3, MG4)`
- **Shipped (Rev 2):** `2a59bf3` on `feature/hearth-magic`, tree `a6821eb`, parent `9941d66`. **STOPP 0** (Adam, 2027-01-02, as recommended): the record is `db.magic_points`, `{"left", "at"}`, written whole; what is handed over and answered is whole game seconds and not hours as above, since `world/sleep.py` counts in them and they make whole parts; the hours slept stand in place of the time since the record and are not added to it; a POW that falls cuts the answer and leaves the record, and the time since a record is counted by the POW there is at the reading; a body without POW, or with none left, has no points and keeps its record; less than nothing taken or given raises `ValueError`. *Rejected:* storing what is missing, by which a lowered POW would eat points; a record scaled as POW changes, which something would have to watch for; a faulty record mended by a reading, which writes nothing (MHD1). **Seen in the source:** a static trait's value is a float (its `mult` is 1.0), so the ceiling is made whole; and the game's clock can go backwards after a crash, since Evennia stores its runtime once a minute and Attributes at once. **Built:** `world/magic_points.py` with `ceiling`, `points`, `seconds_to_full`, `take`, `give_back`, `settle` and `slept`. Nothing in the game calls it yet. A test reads the source and fails if anything else touches the Attribute. **Tests:** seen to fail for want of the module; 48 in `tests/test_magic_points.py`, OK; 913 with the modules that walk the source, OK. Not run: the whole suite, and nothing in the game. MHM1–MHM16 killed, each by a test predicted.

### Task MH-T2 — Sleep gives them back
- **Goal:** sleep returns points at its own rates, and spent points are a reason to sleep (MHD2; MG4, MG5).
- **Dependencies:** MH-T1.
- **Approach:** `_write` settles the hours awake, `reckon` hands over the hours slept and the bedding, and `lie_down`, `_wait` and `_is_over` ask for the hours to full. The refusals keep their words for a body that is full. A fault in the points must not keep a body asleep: `_close` takes the record off whatever happens, and the same holds here. `_rest_tick` is left alone (OQ-MG6). **OQ-MH1.** *(Rev 2, 2027-01-02: `settle` must be called as a sleep begins, or the hours awake are lost at the first `slept`. `slept` takes the whole seconds of `_since`, multiplied already, and not hours. `seconds_to_full(body, bedded)` answers in the book's game seconds, so `_wait` divides by `HOUR` before `real_seconds`; 0 is full, and a body without POW always gets 0. A faulty record raises nothing.)*
- **Testing:** rested and spent on pallets and on the ground, from empty to full in 7.5 and 15 minutes; the body wakes by itself when both are mended, whichever is last; a full body sleeps exactly as before; a night away on both beds; a log-out out of a sleep, ten seconds and two hours; a crash's record; a reload in the middle, by emptying the slot and calling the hook; a wound that holds the body; a collapse; a `rest`; death in sleep.
- **Red before green:** an empty and rested body is told *You are not tired.*
- **Mutations:** the awake hours not settled; the hours counted twice at a log-out; the twelve times applied twice; `_is_over` that does not ask.
- **In-game check:** spend with `py`, `sleep` in the temple, and wake full.
- **Commit:** `feat: sleep gives Magic Points back, and lack of them is a reason to sleep (MG5)`
- **Shipped (Rev 3):** `b0346be` on `feature/hearth-magic`, tree `c5b5b62`, parent `2a59bf3`. **STOPP 0** (Adam, 2027-01-02, as recommended): no line and no log speaks of points (OQ-MH1); the least part of a point missing is reason enough to lie down; a fault in the points is logged and reads as full; a collapse waits for its first point of tiredness alone. *Rejected:* *You have not slept your fill* for missing points, which reads as tiredness; a threshold as the clock's hour; trusting `_close`, which guards only a sleep's end. **Built:** `_write` settles, `reckon` hands over, and `lie_down`, `_wait` and `_is_over` ask `_to_full`; all go through `_of_points`, which contains a fault. **Known:** after a reload a sleep for points can end up to 30 seconds late, and if the handing over alone fails, the points come at the awake rate and the body can sleep up to three real hours, with `wake` open. **Tests:** seen to fail on *You are not tired.*; 41 in `tests/test_sleep_and_points.py`; 1,638 in 38 modules, OK. MHM17–MHM31 killed, with 22 older ones, each by a test predicted; NIM70 aimed anew. Played on a sandbox server: from empty to full on pallets in 455 seconds with a reload in the middle. Not run: the whole suite, and nothing on the home server.

### Task MH-T3 — Spells known, counted, and the skill
- **Goal:** a body can know a spell, count what has succeeded, and have Common Magic (MHD6; MG9, MG10).
- **Dependencies:** none.
- **Approach:** `world/spells.py` with a row for each of the three: name, what it does in words, whether it can be cast stronger. On `Character`: knows, learns and lists spells, as the three for recipes, and a lazy counter. The counter's shared half is lifted out of `RecipeMasteryHandler`, which behaves as before. In `world/skill_base.py` a table and an `ensure_` in Healing's form, POW + CHA, called where Healing's is; the key in `improvable_skills`. The highest Magnitude is a function of the skill and INT. **OQ-MH2, OQ-MH3.**
- **Testing:** knowing twice; names whatever the case; the skill absent before the first spell and at its base after; a trained value never written over; the table of MG10 and the ceiling by INT at 8, 9 and 18; the recipe counter's tests unchanged; no spell shares a recipe's name; character creation does not ask for the new skill.
- **Red before green:** no such skill.
- **Mutations:** the skill for everyone; rounding of INT / 3 down; a count under the recipes' Attribute.
- **Commit:** `feat: spells can be known, and bring Common Magic with them (MG9, MG10)`
- **Shipped (Rev 4):** `736b0e5` on `feature/hearth-magic`, tree `720ef41`, parent `b0346be`. **STOPP 0** (Adam, 2027-01-02, as recommended): the six words (OQ-MH2); nothing passing moves the highest Magnitude (OQ-MH3); the counter's shared half is a class in a module of its own; the skill is made by the three skill lists, as Healing's is, and not by learning; the key joins `improvable_skills` in MH-T7 and not here as above, since the source holds that the label and the call move together, as they did for First Aid, Healing and Fishing; and creation says of CHA *No skill you start with reads it.*, since *Nothing reads it yet.* would be untrue. *Rejected:* the ladder *dabbler, mumbler, charmer, hedge-wise, cunning, wise*; the shared half left in the recipes' module; the skill made in `learn_spell`, which a tag set by hand would miss. **Built:** `world/spells.py` with `SPELLS`, `highest_magnitude` and `highest_for`; `world/completion_counter.py`; on `Character` `knows_spell`, `learn_spell`, `known_spells` and `spell_mastery`; `COMMON_MAGIC_TRAITS` and `ensure_common_magic`. `world/recipe_mastery.py` no longer says that nothing reads it. The three BACKLOG entries that `tools/due.py` named belong elsewhere and are left. **Tests:** seen to fail for want of the module and the words; 32 in `tests/test_spells.py`; 2,542 in 81 modules, in six parts, OK. MHM32–MHM55 killed, with HLM17, HLM18 and FIM83, each by a test predicted. Played on a sandbox server. Not run: the whole suite, and nothing on the home server.

### Task MH-T4 — One lookup, and the two faults
- **Goal:** the four commands ask one place what a word means, still for recipes alone, and the two faults are mended (MHD4, MHD5, MHD8).
- **Dependencies:** none.
- **Approach:** the lookup in `world/knowledge.py`, built so that a second kind is a second row. `Scroll` and `Book` answer by a method what they teach, and `learn` asks the thing: one without the method teaches nothing and is not touched. `_learn_from_teacher` asks the teacher's `is_helpless()` beside the room and the login. No word a player reads today changes but for those two.
- **Testing:** the four commands' older tests unchanged; a crafted shirt, a worn one and a tool are neither learned from nor used up; a stamped scroll and a book from before; a teacher asleep, fallen, senseless and awake again within the offer's time; a shortened name, an ambiguous one.
- **Red before green:** the shirt teaches and is gone (§4, 1).
- **Mutations:** the method on every object; the teacher's state asked at the offer alone; a shortened name before a whole one.
- **In-game check:** `learn` on a crafted garment, and on a scroll.
- **Commit:** `fix: only a scroll or a book is learned from, and only a waking teacher teaches`
- **Shipped (Rev 5):** `a17c029` on `feature/hearth-magic`, tree `e4580d0`, parent `736b0e5`. **STOPP 0** (Adam, 2027-01-02, as recommended): a class for each kind of knowledge in `KINDS`, and a lookup that is told who asks, so that an unknown spell cannot be given away by making a word ambiguous; `craft` and `recipes` keep `_resolve_recipe`, which sees recipes alone and borrows the rule; the method is `teaches()`, a list of names, empty when blank, read from the Attributes there were; *There's nothing written there to learn from.* for a shirt and a stone alike, since the older line would be untrue of what `disassemble` can teach; *… is in no state to teach.*, `pay`'s form, and the offer stands until its time is out. *Rejected:* a branch in each command; the rule written twice; an answer on every object; *That lesson has lapsed*, which gives no reason. **Built:** `look_up`, `look_up_exact`, `match_name` and `RecipeKnowledge` in `world/knowledge.py`; `teaches` and `holds_many` on `Scroll` and `Book`; the help of `learn` says that both must be awake. A scroll inscribed on 2026-07-17 or 18, before the class `Scroll`, teaches nothing now. A book stamped with an empty list, which `scribe` cannot make, reads as a blank one. **Older tests changed, two:** a patch in `tests/test_names_teach_arrival.py` aims at the module the gate moved to, and the scroll of `test_learn` in `tests/test_refused_alike.py` was a plain object with a recipe's name, the fault itself, and is a real one. **Tests:** seen to fail, the shirt taught and gone and a lesson given by a teacher asleep, collapsed and senseless; 42 in `tests/test_one_lookup.py`; 47 modules OK, `test_refused_alike` after that change. MHM56–MHM74 killed, each by a test predicted, and NIM118, RGM1–RGM4 and DWM1–DWM10. Played on a sandbox server. Not run: the whole suite, and nothing on the home server.

### Task MH-T5 — Spells travel, and three scrolls
- **Goal:** a spell is taught, inscribed, scribed and learned as a recipe is, and the temple has the three (MHD4–MHD7, MHD18; MG8, MG11).
- **Dependencies:** MH-T3, MH-T4.
- **Approach:** the lookup's second row. A scroll is stamped with the one or the other in an Attribute apart, so that `disassemble` finds nothing in a spell's; its text says what the spell does and what it costs. A book lists both. The commands' words say *spell* where it is one, and their help says that both can be passed on without naming any. Learning a spell makes the skill. The `knowledge` line carries `spell` in place of `recipe`. `SCROLLS` gets its three rows, and `_scroll_row` and `reseed_scroll` read either. The two BACKLOG entries of §3 are weighed. *(Rev 4, 2027-01-02: the skill is made by `skills`, `progress` and `sheet` for one who knows a spell, so learning one need not make it. What a spell does stands in `SPELLS`, under `does`, and what has succeeded in `Character.spell_mastery`, by the canonical name.)* *(Rev 5, 2027-01-02: the second row is a class in `KINDS` with `RecipeKnowledge`'s answers; its `names_for` gives only what the body knows. `_Song` in `tests/test_one_lookup.py` is such a class, made up. The commands' words and the log's line still say* recipe*, and `kind` is there to choose by. BACKLOG has two entries on the same lines, new with MH-T4, to weigh here.)*
- **Testing:** each command with a spell, at four and at five successes; one who does not know it, answered word for word as for nonsense; a mixed book; a book of spells alone; the scroll's look; a seed on a fresh database, on one whose ledger has the twenty-two, and twice; `reseed_scroll` by a spell's name; every spell has a source; `recipes` and `craft` know of none of them.
- **Red before green:** `inscribe ignite` knows no such name.
- **Mutations:** a refusal that names the spell; the spell stamped as a recipe; the ledger not written.
- **In-game check:** seed, read a scroll, see the skill, teach a second character.
- **Commit:** `feat: spells are taught, written down and learned as recipes are (MG8, MG11)`

### Task MH-T6 — One way to light a fire
- **Goal:** what a fire asks and how it is lit stands in `typeclasses/fire.py` (MHD14).
- **Dependencies:** none.
- **Approach:** two functions: why not, with whether a flint is asked for, and the lighting, which makes or relights, spends the wood, writes the log and reckons the cold for the room. `CmdBuildFire` keeps its refusal of the collapsed, its words and its room line. Nothing a player reads changes.
- **Testing:** the older tests of `build fire` unchanged; the flint asked for and not; two who ask in one turn; a fault in the making spends no wood; a shelter past its life.
- **Red before green:** none in play; the new functions' own tests.
- **Mutations:** the wood spent first; the shelter not ended; a lit fire relit.
- **Commit:** `refactor: a fire is lit by one door`

### Task MH-T7 — `cast`, and *Ignite*
- **Goal:** a caster lights wood with no flint, and pays for it (MHD9, MHD10, MHD12, MHD14; MG12, MG13, MG18).
- **Dependencies:** MH-T1, MH-T3, MH-T6.
- **Approach:** the rule apart from the command, as treatment is: a module in `world/` that asks, rolls, takes, does, gives back, counts and logs, with an effect for each spell that answers *why not* and *do*; and `cast <spell> [magnitude]` around it. Seconds: five for each whole or half pair of Magnitude. The test is Common Magic with the whole `physical_modifier()` (MG13). One kind more in the log, `cast`: the spell, the Magnitude, the outcome, the cost. **Until MH-T8 the last point costs nothing,** so the branch is not for playing. **OQ-MH4.** *(Rev 4, 2027-01-02, from MH-T3: `common_magic` goes into `improvable_skills` with the call that teaches it; `test_progress_says_that_nothing_teaches_it_yet` is then turned about, MHM47 goes, and the sets in `tests/test_improvement_engine.py` learn of the skill. `cast` calls `ensure_common_magic` before its roll and is the one writer of `spell_mastery`. `highest_for` does not ask whether a spell is progressive; `cast` does.)* *(Rev 4, 2027-01-02, from MH-T2: nothing may call `take` or `give_back` in `world/magic_points.py` on a body that sleeps. Both settle the time since the record at the awake rate, and the sleep then gives the same hours again.)*
- **Testing:** each outcome's cost at Magnitude 1 and 3, the critical at 1; an unknown spell as nonsense; too strong for the skill, for the points, and a number for *Ignite*; no wood, rain, a lit fire, each at the start and at the end; two on one fire; a step, `stop`, a blow, a log-out and a reload under way, none of which costs; a fault in the effect gives the points back and frees the slot; a failure leaves the wood; the lines to caster and room; the collapsed, the sleeping, the senseless and the bleeding; the four censuses.
- **Red before green:** `cast` is no command.
- **Mutations:** the points taken at the start; a failure that is free; the second caster pays; a count for a failure; the room told of a fumble.
- **In-game check:** *Ignite* until it succeeds, a fire in the rain, a step away.
- **Commit:** `feat: cast, and Ignite lights wood with no flint (MG12, MG13)`

### Task MH-T8 — The last point
- **Goal:** emptying oneself is warned of, and costs (MHD3, MHD11; MG6).
- **Dependencies:** MH-T7.
- **Approach:** the word `anyway`; the Resilience test after the casting's own lines; a level of tiredness by a function in `world/fatigue.py`; `wounds.knock_out` with no location, and lines by what laid the body out, in the record, for the fall, the waking and the refusal. `knock_out` pushes nothing to the panel; its caller does, and here that is the casting. **OQ-MH5.**
- **Testing:** warned only when the Magnitude is what is left, and nothing begun; `anyway` where it is not needed; won and lost; the minutes at CON 8, 12 and 18; a reload and a log-out while out; `treat` wakes it, and First Aid on a hurt arm does not; a wound on top of it, shorter and longer; the gauge at a level and under one; points still none at the waking, and no second test for it; a wound's own lines unchanged.
- **Red before green:** the last point goes and nothing happens.
- **Mutations:** the minutes not divided; the test before the effect; the wound's line of pain.
- **In-game check:** `cast` at one point, with and without the word, and a friend with a bandage.
- **Commit:** `feat: the last Magic Point costs, and is warned of (MG6)`

### Task MH-T9 — *Warmth*
- **Goal:** a caster carries some of the cold away with them for a quarter of an hour (MHD15; MG14).
- **Dependencies:** MH-T7.
- **Approach:** a buff whose stacks are the Magnitude, 900 real seconds; `comfort_of` takes them from the cold after the fire. `apply_thermal_stress` and a push of `survival` as it comes and as it goes, only for a body with a player. A weaker casting is refused at the start. A death takes it off.
- **Testing:** each step of cold with each Magnitude, with a fire and without, bare and soaked; in comfort and in heat, where it changes nothing and says so; renewed, stronger, weaker; its end at the keyboard, away and after a reload; the next tick's hunger; death; what others read of a shivering body; a creature and a body without buffs.
- **Red before green:** no such spell does anything.
- **Mutations:** the stronger of fire and spell; heat given; the time begun anew by a weaker one; stacks added.
- **In-game check:** winter by `py`, cast, `status`, beside a fire, and its end with the time moved.
- **Commit:** `feat: Warmth takes the edge off the cold (MG14)`

### Task MH-T10 — *Cauterise*
- **Goal:** a healer's next test is ten points better for each point of Magnitude (MHD16; MG14).
- **Dependencies:** MH-T7.
- **Approach:** a buff of 300 real seconds. `treat` and `operate` read it as the work begins and hand the number to their last step, which hands it to `first_aid` and `surgery`; the test takes the buff off. The healer is told that it is in the work. The `treat` line in the log says what it gave.
- **Testing:** both commands; an operation of 450 seconds begun at 299; begun at 301; broken off, and begun again within the time and after it; refused at the end; won, lost and fumbled; on oneself; two healers; a second test without it; a reload before and during; cast while bleeding.
- **Red before green:** the modifier is the same with it and without.
- **Mutations:** read at the end; taken as the work begins; left after the test; given to another skill.
- **In-game check:** cast and treat; cast, wait five minutes, treat.
- **Commit:** `feat: Cauterise steadies the next treatment (MG14)`

### Task MH-T11 — What is shown, and the help
- **Goal:** a caster can read how they stand, and nobody else is told that there is anything to read (MHD13; MG7).
- **Dependencies:** MH-T1–MH-T10.
- **Approach:** the row in `status`; `spells`; a help text in a module of its own, as `help sleep`'s, built from the constants. Whether the topic is shown to one who knows no spell is **OQ-MH6**. Every line of the slice is read beside the others, against the Tone Guide. `help sleep` says that points come back. *(Rev 3, 2027-01-02: a rested body that wakes with points missing reads* You are rested. *(OQ-MH1), so the row in `status` and `help sleep` are the only places that tell a caster of it.)*
- **Testing:** both with no spell, one and three; the numbers against the constants; `status` while asleep; the lists of `tests/test_refused_alike.py`.
- **Red before green:** no such command.
- **Mutations:** the row for everyone; a number typed.
- **Commit:** `feat: spells, and a caster's own row in status (MG7)`

### Task MH-T12 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is tried whole, played and merged.
- **Dependencies:** MH-T1–MH-T11.
- **Approach:** the whole suite and the mutants in a worktree, the older specs that aim at the changed files among them. The protocol first on a sandbox server and then by Adam, with the points, the gauge, the season and the times set by `py`. *(Rev 3, 2027-01-02: MH-T2's check is played here and not before, by Adam's word. On the sandbox one point took 38 seconds on pallets, ending in* You are rested.*, and 75 on the ground, ending in* The ground has left you stiff.*; from empty to full on pallets took 455.)* *(Rev 4, 2027-01-02: MH-T3's check is played here too, by Adam's word: `skills` before; `py me.learn_spell("ignite")`, True and then False; `skills` with Common Magic at POW + CHA; `py me.spell_mastery.add("ignite")`, and its `count` after a `reload`. Afterwards the tag `ignite` in `known_spell`, the skill `common_magic` and the Attribute `spell_mastery` are taken off, so that the scrolls are read by one who knows nothing.)* *(Rev 5, 2027-01-02: MH-T4's check is played here too, by Adam's word, with two characters. `learn linen shirt` on one made by `py evennia.spawn({"prototype_parent": "linen_shirt", "location": me, "attrs": [("recipe", "linen shirt")]})[0]`, refused and kept; `learn scroll of hood` on one made by `py evennia.spawn({"prototype_parent": "scroll", "location": me})[0].stamp("hood")`, learned and spent; then `teach cloth to` the second, `sleep`, the second's `learn` refused, `wake`, and the same line again within the minute, learned. The teacher needs five of cloth, `py [me.learn_recipe("cloth"), me.recipe_mastery.add("cloth", 5)]`, and a gauge at 40.)*
- **To see in the protocol:** the three scrolls laid out by the seed on the home database and the others left alone; a scroll read; `skills`, `spells` and `status` before and after; each spell failed and succeeded; two at one fire; a step, `stop` and a reload under a casting; the last point, with and without the word, and a friend who wakes the caster; sleep to full on pallets and on the ground; a night away; *Warmth* by a fire, in the wet and over a log-out; *Cauterise* in `treat` and in a long `operate`; a fifth success, `teach`, `inscribe` and `scribe`; what a second character who knows no spell is shown.
- **To weigh with Adam:** whether a beginner is too weak (OQ-MG1), and whether five is too few (§4).
- **Commit:** none of its own unless something is mended. Adam merges and tags. A `reload` and the seed on the home database.

### Task MH-T13 — The documents
- **Goal:** what the documents say of magic now that it is built.
- **Dependencies:** MH-T12.
- **Approach:** the Magic Design note; the roadmap's *Next* and Stage 7; HANDOFF; the board's card; the Source–Sink Ledger; the System Map; `AGENTS.md`; Combat Design HL3, whose *Rejected* the design answered; the Housekeeping of BACKLOG; Lessons and Testing Reference; the Alpha Runbook's stanza (§8, 4); OQ-MG4, the public word *low-fantasy*. Two commits if it is too much for one. *(Rev 5, 2027-01-02: MH-T4 moved the line that the System Map cites twice as `world/knowledge.py:233`; it is `return char.recipe_mastery.count(…)` in `_can_transmit`.)*
- **Commit:** `docs: what the documents say of magic now`

---

## 7. Open questions

Each is its task's STOPP 0.

- **OQ-MH1** (MH-T2) — **Is a caster told of points at a waking and at the login?** The line of a waking reads the gauge, so a rested body that wakes before it is full of points is told that it is rested. *Leaning:* no line; `status` says it. **Closed (Rev 3, 2027-01-02, Adam): as it leaned.** A waking speaks of tiredness, as it does already when only the clock is left.
- **OQ-MH2** (MH-T3) — **The six words of Common Magic's ladder.** They follow the Tone Guide §5, as the surgeon's trades do. **Closed (Rev 4, 2027-01-02, Adam):** *unheard, faltering, heard, answered, heeded, obeyed*: whether anything listens to what is said.
- **OQ-MH3** (MH-T3) — **Does a passing bonus to the skill raise the Magnitude?** *Leaning:* no: the highest is read from the permanent value, as `routine_for` reads Craft, and the roll from the effective one. **Closed (Rev 4, 2027-01-02, Adam): as it leaned.** The skill is read at `.current` and INT at `.base`.
- **OQ-MH4** (MH-T7) — **What the fallen are told,** and the busy word of the slot.
- **OQ-MH5** (MH-T8) — **Does the Resilience test of an emptied body teach Resilience?** A wound's does when it is won. *Leaning:* no: it is the one of the two that a player can bring about at will.
- **OQ-MH6** (MH-T11) — **Is the help topic shown to one who knows no spell?** MG7 hides points and spells; `cast` and `spells` stand in the command list for everyone.

Closed by this document, of Magic Design's: **OQ-MG6** and **OQ-MG7**. OQ-MG1 and OQ-MG4 are this slice's to answer as it ends; the others stand.

---

## 8. Handed on

1. **To the webclient:** a row for the points, seen only by one who knows a spell, a form the panel does not have yet. A small task after the slice, if the playing shows that it is missed.
2. **To spell foci** (MG15): a term in the casting's modifier.
3. **To every later spell:** an effect answers *why not* and *do*; one that lasts is a buff with an end; one that waits for a test is read as the work begins.
4. **To the Alpha Runbook** (MH-T13): on `pw-alpha` a `reload`, then `reseed_scroll` once for each spell and not a whole seed, which held the server for 149.7 seconds at LS-T11. No backfill.
5. **To *A trade or a lesson can be finished with a sleeper*** (BACKLOG): the trade is left.

---

## 9. Lesson candidates

- **A length is right for the act it was measured against.** Five minutes were chosen for a treatment of three, and the same test ends an operation of seven and a half (MHD16).
- **Why something does not fit is a claim about the source too.** The design note ruled out the wound's unconsciousness by two properties; one was a unit and the other a field nobody requires (MHD3).

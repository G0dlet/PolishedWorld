# PolishedWorld — Cold and Heat Decomposition (Temperature Design's words and its fire: TH)

> **Rev 9 · 2026-12-27** — docs only, on `main`, in TH-T8b, with Lessons Rev 51, Testing Reference Rev 56, roadmap Rev 156, `docs/system_designs/HANDOFF.md` Rev 74, `docs/board.md`, BACKLOG Rev 221 and README Rev 267: the status line, TH-T8b's *Shipped* line, and where each lesson candidate went (§9). **The slice is DONE;** its tag is not deployed. No choice of §2 changes. The next free mutant is THM59.
> **Rev 8 · 2026-12-27** — docs only, on `main`, in TH-T8a, with Temperature Design Rev 7, BACKLOG Rev 220, the System Map Rev 30, the Alpha Runbook Rev 46 and README Rev 266: the status line, TH-T8 split in TH-T8a and TH-T8b, and TH-T8a's *Shipped* line. **Wet (KP7) is the next slice,** with a decomposition of its own (Adam, 2026-12-27). No choice of §2 changes. TH-T8b is next.
> **Rev 7 · 2026-12-27** — docs only, on `main`, with BACKLOG Rev 219 and README Rev 265: the status line, TH-T7's *Shipped* line and a dated note at TH-T8's *Approach*. The branch is merged as `b2d40de` (PR #60) and tagged `alpha-20261227-2`; it is not deployed. No choice of §2 changes. TH-T8 is next, and the next free mutant is THM59.
> **Rev 6 · 2026-12-27** — docs only, on `main`, with README Rev 264: the status line, TH-T6's *Shipped* line, dated notes at TH-T7 and at TH-T8's *Approach*, and a third lesson candidate. `feature/cold-and-heat` holds a sixth commit, `45855aa`; nothing is merged. No choice of §2 changes. TH-T7 is next, and the next free mutant is THM59.
> **Rev 5 · 2026-12-27** — docs only, on `main`, with README Rev 263: the status line, TH-T5's *Shipped* line, the answers to OQ-TH3 and OQ-TH4 in §7, and dated notes at TH-T7 and at TH-T8's *Approach*. `feature/cold-and-heat` holds a fifth commit, `2f4b8e7`; nothing is merged. No choice of §2 changes. TH-T6 is next, and the next free mutant is THM43.
> **Rev 4 · 2026-12-27** — docs only, on `main`, with README Rev 262: the status line, TH-T4's *Shipped* line, and dated notes at TH-T6's *Approach* and in TH-T7's protocol. `feature/cold-and-heat` holds a fourth commit, `b15fed5`; nothing is merged. No choice of §2 changes. TH-T5 is next, and the next free mutant is THM36.
> **Rev 3 · 2026-12-27** — docs only, on `main`, with README Rev 261: the status line, TH-T3's *Shipped* line, and the answers to OQ-TH1 and OQ-TH2 in §7. `feature/cold-and-heat` holds a third commit, `7650d91`; nothing is merged. No choice of §2 changes. TH-T4 is next, and the next free mutant is THM25.
> **Rev 2 · 2026-12-27** — docs only, on `main`, with README Rev 260: the status line, the *Shipped* lines of TH-T1 and TH-T2, and a dated note at TH-T3's *Approach*. `feature/cold-and-heat` holds two commits, `ea3e5f2` and `3f15a42`; nothing is merged. No choice of §2 changes. TH-T3 is next, and the next free mutant is THM15.
> **Rev 1 · 2026-12-27** — first version, docs only, with `docs/system_designs/PolishedWorld_Temperature_Design.md` Rev 6, BACKLOG Rev 218, roadmap Rev 155, `docs/system_designs/HANDOFF.md` Rev 73 and README Rev 259. Decomposes the part of Temperature Design the roadmap's *Next* puts first: the cold and the heat get words (KP1, KP2), and the fire warms (KP8). Eight choices (THD1–THD8), all taken by Adam on 2026-12-27, each as recommended, and eight tasks (TH-T1–TH-T8). **In short:** the state is a word read when it is asked for, never a stored one; the drains it speaks of are first made real, since a gauge rounds them away today; the fire takes away cold and never adds heat; the reserve that can run out, and its harm (KP3, KP4), are not here.
> **Canonical:** `docs/PolishedWorld_Cold_And_Heat_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Temperature_Design.md` KP1, KP2, KP8, KG1–KG8, J1 and §16; `docs/roadmap.md`, *Next*; BACKLOG *A `rate` multiplier below ×1.5 is lost to the gauges' rounding* and *Armour's warmth in the comfort bands*.
**Status:** **DONE** (Rev 9). THD1–THD8 are locked (§2). TH-T1 to TH-T7 are done: the branch is merged as `b2d40de` (PR #60) and tagged `alpha-20261227-2`, and it is not deployed; the deploy is the Alpha Runbook's (§7, *Cold and heat on a running database*) and no task of this document. TH-T8, the documents, is done in two commits. What comes after is in `docs/roadmap.md`, *Next*.
**Feature branch:** `feature/cold-and-heat`, one branch and one merge. Create it with `git switch -c feature/cold-and-heat --no-track origin/main`, or in a worktree, when TH-T1 writes code. TH-T8 goes on `main`.
**Rough scope:** eight tasks, of which six write code (TH-T1–TH-T6), one is the suite, the protocol and the merge (TH-T7) and one writes documents (TH-T8). No new command, trait, typeclass, recipe or item, and no migration. Two small Attributes, written only when there is a fraction to carry (TH-T1).
**Philosophy:** skynda långsamt — players meet the words before anyone decides whether the cold may kill.
**Labels:** TH (the slice), THD (choices, §2), TH-T (tasks), THM (mutations), OQ-TH (open questions). None of them had a hit before a digit in `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`, `tests/`, `tools/` and `web/` at `3939a50`.

---

## 1. What the slice is

Clothing, season and weather already make a body cold or hot: `world/thermal.py` sets worn warmth against a band and turns the gap into stacks of `ColdStress` or `HeatStress`. Nothing in the game says so. A player in armour thirsts and is not told why; one who sews a hood cannot see that it helped.

After the slice, `status` names the state and what it costs, a line comes when it gets worse, others can see who shivers, the panel shows the same word, and a fire is an answer to the cold.

**What it leaves alone, by decision:**

- **The reserve and *Exposed*** (KP3, KP4). A decision of its own, after players have met the words (roadmap Rev 150). So nobody is harmed by cold or heat in this slice, and the words that warn of harm are kept for it (THD1).
- **A direction** (*getting colder*, KP1). It says which way the reserve is going, and there is no reserve. It comes with KP3.
- **Night and the summer day** (KP5), **wet** (KP7), **wind** (KP9) and **shelter's two halves** (KP6).
- **The numbers:** the bands, the multipliers and every garment's warmth stay. BACKLOG *Survival loop tuning* owns them, and it wants players' data.
- **Sticks as fuel** (BACKLOG). Its trigger comes with TH-T4, since the fire is then warmth and not only a cooking place; it is annotated and not taken.

---

## 2. The source, and eight choices this document makes

THD1–THD6 were put to Adam at STOPP 0 on 2026-12-27, and THD7 and THD8 with this document the same day. All eight were taken as recommended.

- **THD1 — Three words a side, from the stacks.** Cold: *chilly* at 1, *cold* at 2, *very cold* at 3 and over. Heat: *warm*, *hot*, *sweltering*. None: *comfortable*. *Rejected:* *freezing*, *heat-sick* and *exposed* now. They are the reserve's words (KP1), and a word that has meant discomfort cannot warn of harm later.
- **THD2 — The word is read when it is asked for.** `status`, the panel and a look compute it from the room and the clothes, and say what it costs. The buffs stay as they are: the survival tick sets them first and reads them after, so what a reading says is what the next tick will charge. *Rejected:* reading the buff. It is set at the tick, at `wear`, `remove` and `repair`, and not at a step through a door, so it can be ten minutes old.
- **THD3 — The drains are made real first.** A gauge rounds on read, so a fraction is lost at every write (§4, 1): cold has never made anyone hungrier, and heat begins at three stacks. The remainder is carried from tick to tick, as `db.heal_progress` carries healing's. This is what BACKLOG's entry names this slice for. *Rejected:* saying only *you tire faster*, which leaves the code claiming more than it does; and larger multipliers, which tune a number to hide a fault.
- **THD4 — The fire takes away cold and never adds heat.** A lit fire takes up to three stacks of cold from everyone in its room. **Departs from KP8,** which adds +3 to the worn warmth: by that, a character in four pieces of clothing who cooks in spring is *sweltering* beside the pot, and a naked one in summer is *hot* (§4, 3). Everyone in the room, since a room has no distances outside a fight. As long as it is lit, embers and all.
- **THD5 — A garment worn to nothing warms nothing.** `worn_warmth` reads `garment.db.condition or 100`, so a condition of 0 counts as whole. Mended in the function that is opened anyway. A garment with no condition at all still counts as whole, which is what the `or` was for.
- **THD6 — Others see the two ends alone.** A look at someone has one more line from *very cold* or from *sweltering*. *Rejected:* a line for every state, which would put one under most people one looks at.
- **THD7 — One line when it lets go.** KP1 sends a line only when the word gets worse. Then a player who builds a fire in the snow is never told that it helped. So a return to *comfortable* has a line of its own, as hunger's and thirst's conditions have when they end; a step to a milder word on the way there has none. *Rejected:* a line at every change, which speaks twice as often and says less.
- **THD8 — The panel hears of a step and of a turn in the weather.** The panel gets its `survival` snapshot at the tick today. With THD2 that would leave it up to ten minutes behind `status` after a walk indoors. So `survival` is sent as well when a character has moved, when a garment goes on or off, when a fire is lit or put out, and when the weather turns, by the pushes that are there already. **No line of text** is sent from a move (KP1): an exception in `at_post_move` tells a player who did walk that they could not. `push_soon` never raises. *Rejected:* leaving the panel to the tick, which makes two places say two things.

---

## 3. Verified source anchors (read 2026-12-27, `main` at `3939a50`)

Temperature Design §16 was read at `764ac79`, before Stage 5. The rows this slice reads, as they stand now:

| Need | Where |
|---|---|
| Bands, regime, stress, worn warmth | `world/thermal.py`: `COMFORT_BANDS` `:38`, `thermal_regime` `:46`, `thermal_stress` `:83`, `worn_warmth` `:104`, the `or 100` `:124` |
| Applying it | `apply_thermal_stress` `:129`, `_set_stress` `:148` |
| Who applies it | the tick, `world/survival_ticker.py:99`; `wear` and `remove`, `typeclasses/clothing.py:119` and `:138`; `repair`, `commands/repair_commands.py:196` |
| The buffs | `ColdStress` `world/survival_buffs.py:51` (hunger 8 %, tiredness 8 % a stack), `HeatStress` `:75` (thirst 10 %, tiredness 4 %) |
| The drain | `BASE_RATES` `world/survival_ticker.py:24`, `trait.current -= rate` `:105` |
| The rounding | `GaugeTrait._update_current`, `evennia/contrib/rpg/traits/traits.py`: `round(current)` when `base` is an int |
| The warnings' pattern | `_check_survival_warnings` `world/survival_ticker.py:212`, baseline in `ndb.survival_buckets` |
| `status` | `CmdStatus`, `commands/character_commands.py:62` |
| The fire | `typeclasses/fire.py`: `fire_in` `:66`, `read_all` `:81`, `is_lit` `:161`, `kindle` `:187`; `CmdBuildFire`, `commands/fire_commands.py:28` |
| A look at someone | `Character.get_display_desc` `typeclasses/characters.py:1048`, `_lying_line` `:1112` as the form |
| A step | `Character.at_post_move` `typeclasses/characters.py:2781` |
| The panel | `SURVIVAL_GAUGES` `world/client_state.py:63`, `survival_snapshot` `:182`, `push_online` `:339`, `push_soon` `:410`; `web/static/polishedworld/js/pw_survival.js`; `web/templates/webclient/webclient.html`, `#pw-survival` |
| The weather's turn | `broadcast_weather_change`, `world/weather.py:76` |

**`pw_survival.js` waits for this slice by name:** its header says that the panel may not show the stacks because no command prints them, and that the worded state is this design's.

**`fire.is_lit` can write.** A reading puts out a fire that rain or snow falls on (`Fire.read`), and says nothing. So a `status` can put out a fire the turn of the weather missed, exactly as a look at it does today. That is the fire's own rule and stays.

---

## 4. What was run

At home, 2026-12-27, outside the game and its database: Evennia's own `GaugeTrait` and the live functions of `world/thermal.py`.

1. **The drain.** Survival ticks for a gauge to go from 100 to 0, today and with the remainder carried:

   | Stacks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
   |---|---|---|---|---|---|---|---|---|---|
   | Hunger today | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 50 | 50 |
   | Hunger, carried | 100 | 93 | 87 | 81 | 76 | 72 | 68 | 65 | 61 |
   | Thirst today | 50 | 50 | 50 | 34 | 34 | 34 | 34 | 34 | 25 |
   | Thirst, carried | 50 | 46 | 42 | 39 | 36 | 34 | 32 | 30 | 28 |

   Cold reaches four stacks at the most, so cold has never touched hunger. **Two things follow.** A whole kit of armour in spring is two stacks, and empties thirst in 42 ticks where it takes 50 today. And at three, four and eight stacks of heat the drain is a little *gentler* than now, since there the rounding went the other way.
2. **The words a wardrobe gives,** by worn warmth:

   | Worn warmth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
   |---|---|---|---|---|---|---|---|---|
   | Winter, or snow | very cold | very cold | cold | chilly | comfortable | comfortable | comfortable | comfortable |
   | Spring, autumn, indoors | chilly | comfortable | comfortable | comfortable | comfortable | warm | hot | sweltering |
   | Summer, outdoors | comfortable | comfortable | warm | hot | sweltering | sweltering | sweltering | sweltering |

   A new character wears nothing, and so is *chilly* in the temple from the first tick. That is true today and unsaid.
3. **The fire at +3 worn warmth, as KP8 has it,** against THD4. Spring, four pieces worn: three stacks of heat, against none. Summer, nothing worn: two stacks, against none. Winter, nothing worn: one stack of cold by both.
4. **The seasons on the box,** counted from its fresh database of 2026-12-17 at `TIME_FACTOR` 4, if it has run without a break: summer from about 2027-01-07, autumn from about 2027-02-04 and winter from about 2027-02-25. **Players meet the heat before the cold.**

**Not run:** anything in the game; the panel; the cost of reading the room's contents at each tick.

---

## 5. Dependency graph

```
TH-T1  the remainder of a drain is carried
TH-T2  the reading, and `status`
  ├── TH-T3  the line when it changes, and the help
  ├── TH-T4  the fire warms
  ├── TH-T5  others see it
  └── TH-T6  the panel
        └── TH-T7  suite, mutants, protocol, merge
              └── TH-T8  the documents
```

TH-T1 stands alone and comes first, so that no word is said before it is true. TH-T4 comes after TH-T3, so that the fire's effect has the line that tells of it.

---

## 6. The tasks

### Task TH-T1 — The remainder of a drain is carried
- **Goal:** a hunger or thirst multiplier takes what it says, whatever its size (THD3).
- **Dependencies:** none.
- **Approach:** `world/survival_ticker.py`, `_deplete_character`: the rate and the gauge's carried fraction are added, the whole points are taken, and the rest is kept in an Attribute per gauge, removed when it is 0, so a body in comfort has none and nothing is written. The gauge is written with whole points only.
- **Testing:** the hunger of one, two and four stacks after a run of ticks is §4's; no stack drains as today, tick for tick, and leaves no Attribute; a fraction survives a tick in comfort; a float's error never costs a point (ten times 0.1 is one). `tests.test_fatigue`, `tests.test_survival_death` and `tests.test_client_state`'s census of writers.
- **Red before green:** twenty ticks at four stacks take 20 hunger, where 26 are due.
- **Mutations:** the remainder dropped; the remainder of one gauge read by the other; the Attribute never removed.
- **In-game check:** none of its own; TH-T7's.
- **Commit:** `fix: a drain's fraction is carried to the next tick (THD3)`
- **Shipped (Rev 2):** `ea3e5f2` on `feature/cold-and-heat`, tree `e90f44a`, parent `6b77d94`. **STOPP 0** (Adam, 2026-12-27, as recommended): `db.hunger_remainder` and `db.thirst_remainder`, gone at 0 and rounded to six decimals; food, drink and death leave them alone, since they are under a point. *Rejected:* gauges with a decimal base, which asks for a migration; a rounding by chance, right on average and different for two alike players. **Built:** `survival_ticker._whole_points`. Seven tests, red before; the ring 822 OK. THM1–THM6 killed; THM6's first form changed nothing and was rewritten. HEM9 (`he_t2.toml`), which had matched nothing since `c1b5a0f`, is aimed again.

### Task TH-T2 — The reading, and `status`
- **Goal:** `status` says how warm the body is and what that costs (THD1, THD2, THD5).
- **Dependencies:** TH-T1.
- **Approach:** `world/thermal.py`: one reading of a character that gives the side, the stacks and the word, from the room and the clothes; `apply_thermal_stress` uses it, so the word and the buffs have one source. The words in one table there. `worn_warmth` reads a condition of 0 as 0. `CmdStatus`: a row *Warmth* under *Fatigue*, with the word and, unless comfortable, the cost in words (*you hunger and tire faster*; *you thirst and tire faster*). No number (KQ6).
- **Testing:** §4's table of words, all of it; an indoor room and a pinned one; no room at all; a garment at condition 0, at 50 and with none; the row in `status` for each side; the reading writes nothing and leaves the buffs alone; the word after a step differs from the buff until the tick, and the tick then agrees.
- **Red before green:** `status` has no such row; a garment at 0 warms as new.
- **Mutations:** a threshold moved by one, each side; the `or 100` back; `apply` and the reading fed from two sums.
- **In-game check:** `status` naked and dressed in a room pinned *cold*, *temperate* and *hot*.
- **Commit:** `feat: status says how warm you are and what it costs (THD1, THD2, THD5)`
- **Shipped (Rev 2):** `3f15a42` on `feature/cold-and-heat`, tree `1609a2a`, parent `ea3e5f2`. **STOPP 0** (Adam, 2026-12-27, as recommended): the cost stands in a parenthesis, as fatigue's does; no number and no bar. Whether *Warmth: warm* reads as a comfort is looked at in TH-T7's protocol. **Built:** `thermal.comfort_of(character)`, which gives `Comfort(word, side, stacks)` with a `cost`, and which `status` and `apply_thermal_stress` both read; `WORDS` and `COSTS` beside it. Eleven tests, red before; 1,203 tests in the modules around it OK. THM7–THM14 killed, each by the tests predicted.

### Task TH-T3 — The line when it changes, and the help
- **Goal:** the player is told when it gets worse, and when it lets go (KP1, THD7).
- **Dependencies:** TH-T2.
- **Approach:** the last word told is kept in `ndb`, as the gauges' buckets are; an empty one reads as *comfortable*, so a body that is cold after a reload is told once more and not never. `apply_thermal_stress` says the line, so that it comes from the tick, `wear`, `remove` and `repair` and from no other place. From cold straight to heat is worse, and is told as heat. A `help warmth` entry, aliases `cold` and `heat`: what makes it, what it costs, and the answers there are. *(Rev 2, 2026-12-27: `apply_thermal_stress` has the reading in its hand already, as `comfort`; the line is said from that and not from a second one.)*
- **Testing:** each worsening has its line, once; an easing to a milder word has none; a return to *comfortable* has its own; the same word tick after tick is silent; after a reload; from cold to heat; no line from a step, nor to a character without a session; the help names no number.
- **Red before green:** nothing is said.
- **Mutations:** the line at every change; the baseline not written; the relief said from *comfortable* to *comfortable*.
- **In-game check:** `remove` and `wear` in a room pinned *cold*.
- **Commit:** `feat: the cold and the heat are told when they change (KP1, THD7)`
- **OQ-TH1, OQ-TH2.**
- **Shipped (Rev 3):** `7650d91` on `feature/cold-and-heat`, tree `c87fa9a`, parent `3f15a42`. **STOPP 0** (Adam, 2026-12-27, as recommended): two of the eight lines changed and a newcomer is told (§7, OQ-TH1 and OQ-TH2); yellow for worse and green for over, as hunger's are; the help in a module of its own, with its words and costs read from `thermal`. **Three things this task's *Approach* had missed,** read in the source, the first two tried in a throwaway copy: a death takes the clothes off one by one, so a body dressed for the cold was to read three lines before *You have died*; `ndb` outlives a logout, so one who came back would hear nothing, or yesterday's cold let go; and the tick reaches a character still in the creation menu. The dying and the unmade are not told, and nothing counts as told; `at_post_puppet` empties the baseline. **Left as it is:** at `drop` and `give` the line comes before the deed's own, since the garment's move is what takes it off; and a garment put on after a step out into the snow is answered by *You are shivering*, since a step says nothing (KP1). **Built:** `thermal._tell_change`, `WORSE`, `RELIEF` and `Comfort.step`; `ndb.comfort_told`; `world/warmth_help.py`. 17 tests, 15 of them red before (the other two ask for silence); 2,578 tests in the 85 modules around it OK. THM15–THM24 killed, each by the tests predicted; THM11 (`th_t2.toml`) mended, since the new call would have killed it for the wrong reason. **For TH-T4:** `help warmth` does not name the fire, and TH-T4 adds it when it warms. **Not tried in the game:** TH-T7's.

### Task TH-T4 — The fire warms
- **Goal:** a lit fire takes away cold (THD4).
- **Dependencies:** TH-T3.
- **Approach:** `typeclasses/fire.py`: `radiant_warmth()`, 3 while it is lit and 0 when not. `world/thermal.py`: the strongest `radiant_warmth` of what stands in the room, asked with a default, so that a thing without one or without its class answers nothing, and taken from the cold alone. The strongest and not the sum (**departs from KP8**): two fires do not dress anyone. A hearth in a house (Housing Design BP7) gives the same answer later, with no change here. `build fire` applies the stress to those in the room when it has caught, so the builder reads at once that the cold lets go; so does a fire's end by rain or snow, which already speaks to its room.
- **Testing:** §4's third point as tests; embers warm and ash does not; two fires as one; a thing with no class in the room; a fire in the next room does nothing; the line at `build fire` and at the rain; outdoors in snow no fire burns, so nobody is warmed.
- **Red before green:** a naked body by a fire in winter is *very cold*.
- **Mutations:** the warmth added to the worn; the sum of two; ash that warms.
- **In-game check:** `build fire` in a room pinned *cold*.
- **Commit:** `feat: a fire keeps the cold off (THD4)`
- **Shipped (Rev 4):** `b15fed5` on `feature/cold-and-heat`, tree `8523b2e`, parent `7650d91`. **STOPP 0** (Adam, 2026-12-27, as recommended): built as above; the helps of `warmth`, `build fire` and `status` name the fire. *Rejected:* four stacks, so that a naked body is told too, which would leave no use for clothes beside a fire; the reckoning inside `kindle()`, which would tell of the cold before the fire; sticks as fuel, noted at TH-T8. **What the *Approach* had not said:** a naked body in the winter goes from *very cold* to *chilly* by a fire, and an easing is silent (THD7), so *The cold lets go of you* wants one garment; only one with a player is reckoned anew, since a creature has no buffs and a statue does not tick; and `comfort_of` can now put out a fire that rain falls on, as any reading of a fire does (§3). A fire that burns out by itself tells nobody: the next tick does. **Built:** `Fire.radiant_warmth`, `thermal.radiant_warmth` and `thermal.apply_to_room`. The reading of a room with some forty things took under a millisecond. 15 tests, 13 of them red before; one test of the fire's own changed, since a naked body whose fire the snow takes now hears of the cold; 3,534 tests in the 112 modules around it OK, one skipped (it times a look, on request). THM25–THM35 killed, THM33 by one test more than predicted. **Not tried in the game:** TH-T7's.

### Task TH-T5 — Others see it
- **Goal:** a look at someone shows who shivers and who swelters (KP2, THD6).
- **Dependencies:** TH-T2.
- **Approach:** `Character.get_display_desc`: one more line in `_lying_line`'s form, from *very cold* or *sweltering* alone. A statue never reaches it.
- **Testing:** the line at each end and at no other word; a statue; a name as the looker knows it; the line in the body's own look.
- **Red before green:** the look says nothing.
- **Mutations:** the threshold one lower; the statue's guard is `return_appearance`'s and is held by a test.
- **In-game check:** two characters, one of them naked in a room pinned *cold*.
- **Commit:** `feat: a shivering body is seen (KP2, THD6)`
- **OQ-TH3, OQ-TH4.**
- **Shipped (Rev 5):** `2f4b8e7` on `feature/cold-and-heat`, tree `3fff9ef`, parent `b15fed5`. **STOPP 0** (Adam, 2026-12-27, as recommended): the two lines as proposed (§7, OQ-TH3); the line stands right after the clothes, so that the cause and what it does are read together, before what the hands hold, the fight and the ground; a body a wound keeps senseless still shivers; one's own look has it in the third person, as the lines beside it are. *Rejected:* the line in the room's list or in the short description. **Built:** `thermal.SEEN`, `Comfort.seen` and `Character._warmth_line`, which reads `comfort_of` as `status` does, so a body that has stepped in from the snow no longer shows it. 8 tests, 5 of them red before (the other three ask for no line); 3,289 tests in the 112 modules around it OK, one skipped (it times a look, on request). THM36–THM42 killed, each by the tests predicted. MLM115e (`ml_t25.toml`) aimed again and killed, in a copy with its module's new name: the spec still names `tests.test_melee_look`, and its MLM114 matches nothing, both since COD5's renaming. BACKLOG *The mutant specs' `old`s that match other than once* asks a task that runs such a spec to mend it first; that is owed, and TH-T7 does it. **Not tried in the game:** TH-T7's, with two characters.

### Task TH-T6 — The panel
- **Goal:** the survival panel says the word `status` says, when it says it (THD8).
- **Dependencies:** TH-T2, TH-T4.
- **Approach:** `survival_snapshot` gets `warmth`, a word and a side, beside the gauges and not among them: it has no number and no bar. `pw_survival.js` writes it to a row of its own under *Fatigue*; the header's lock 1 gets a dated line. The pushes of THD8. The module docstring of `world/client_state.py` is mended in the same commit, as BACKLOG *`world/client_state.py`'s docstring names three of `char`'s fields* asks of the next branch that opens it. *(Rev 4, 2026-12-27: a trap at the turn of the weather. `broadcast_weather_change` pushes before `fire.read_all` is called, by both writers of the weather. A `survival` snapshot built there reads the fire through `comfort_of`, which puts it out in silence, and `read_all` then finds nothing to tell: tried in a throwaway copy, the room never heard the rain take its fire. So that push goes after `read_all`, and a test holds the room's line.)*
- **Testing:** the snapshot's word is `status`'s, for each side; the pushes at a step, a garment, a fire and a turn of the weather, by the census in `tests/test_client_state.py`; a step with a fault in the snapshot still moves the body; `node --test tests/js/*.js`; the markup's ids in `tests/test_webclient_template.py`; the row's words have the contrast the theme's tests ask.
- **Red before green:** the snapshot has no such key.
- **Mutations:** each push removed, one at a time.
- **In-game check:** the panel beside `status`, through a door between two rooms.
- **Commit:** `feat(webclient): the survival panel says how warm you are (THD8)`
- **Shipped (Rev 6):** `45855aa` on `feature/cold-and-heat`, tree `d989b8f`, parent `2f4b8e7`. **STOPP 0** (Adam, 2026-12-27, as recommended): the row has the word alone, grey in comfort, blue for cold and orange for heat, so that *warm* does not read as a comfort; the cost is left to `status`, as fatigue's penalty is; no bar, and no icon until one is drawn. *Rejected:* the cost in the row, which takes two lines; a stronger colour for a worse word. **Departs from the *Approach*'s Rev 4 note:** the weather's push is not a call after `read_all` at each of the two writers but one in `broadcast_weather_change`, sent on the next reactor turn, when both have read the fires. Tried in a throwaway copy: the room hears the snow take its fire by either writer, and one who stands there gets one frame and not two. **What the *Approach* had not said:** `repair` of a worn garment moves the word too, and pushes; an overloaded step pushed `survival` at once already, and that call is gone, since the step's one frame has both; and only one with a player is pushed at a step. **Left to the tick,** ten minutes at the most, and named in the module's docstring: clothes that wear thin, a new season, a fire that burns out by itself, and a builder who changes the room. **Built:** `warmth` in `survival_snapshot`, `client_state.push_online_soon`, the pushes, the row, and `pw_survival.js`, which ignores a missing key and an older page's missing row; an older script ignores the new key. The docstring's list of `char`'s fields is mended. `tests/test_warmth_panel.py` has 14 tests, and the panel's own were changed and added to; what is new was seen to fail first. 4,017 tests in 132 modules around it OK, one skipped; Node 221 of 221. THM43–THM54 (`th_t6.toml`) and THM55–THM58 (`th_t6_node.toml`, by hand) killed, each by the tests predicted. **Seen in a browser,** on a sandbox server with a database of its own: the panel and `status` agreed after each of eight deeds, and again after the snow. **Not tried:** `repair` in the browser, and the panel on a phone.

### Task TH-T7 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is tried whole, played and merged.
- **Dependencies:** TH-T1–TH-T6.
- **Approach:** the whole suite and the mutants in a worktree; the protocol first on a sandbox server and then by Adam. **The protocol pins its rooms** (`db.thermal_regime`), since the season decides otherwise, and takes the pins off at the end. Adam merges and tags. A `reload` is enough: no migration, no seed, no spawn.
- **To see in the protocol:** the row in `status`, naked and dressed; the line down and the line back; the fire; the look; the panel through a door; and a whole kit of armour in spring, which will say *hot* for the first time. *(Rev 4, 2026-12-27: at the fire, wear one garment in the room pinned* cold*; naked, the fire helps and says nothing, TH-T4.)*
- *(Rev 5, 2026-12-27: before the mutants, mend `tools/mutants/ml_t25.toml`: its module's name and MLM114, see TH-T5's* Shipped *line; then run it whole.)*
- *(Rev 6, 2026-12-27: `tools/mutants/th_t6_node.toml` is not for `mutate.py`: run it by hand in a copy, as its header says. In the protocol, the panel is also to be seen when a worn garment is mended and, in the narrow layout, on a phone; TH-T6 tried neither.)*
- **Shipped (Rev 7):** merged as `b2d40de` by PR #60 with a merge commit (parents `c8ea63b` and `425d19b`), tree `d5cf080`, the tree `git merge-tree --write-tree` gave before the PR and the one the suite ran on; tagged `alpha-20261227-2`, annotated (`3a34a81`), on the merge commit. The tag carries PR #59 (`75d1b88`) too. Not deployed. **STOPP 0** (Adam, 2026-12-27, as recommended): 83 mutants are run; `main`, which had two documents the branch lacked, is not merged into it, and the suite runs on the merge's tree instead. *Rejected:* all 98 older mutants that aim at the branch's files, since several of their specs must be mended first (BACKLOG *The mutant specs' `old`s that match other than once*). **Mended:** `ml_t25.toml` (`425d19b`), its module's name and MLM114. **The whole suite,** in two worktrees of the merge's tree, side by side: `Ran 2986 tests in 1118.701s`, `OK`, and `Ran 2982 tests in 1094.448s`, `OK (skipped=1)`; 5,968 together, the number a count of `tests` gives. The one skipped times a look, on request. **Mutants,** in copies: 83 of 83 killed, each by the tests its spec names: THM1–THM54, THM55–THM58 by hand in Node, `fo_t10`'s 13, `he_t2`'s 6 and `ml_t25`'s 6. Node 221 of 221. **The protocol was typed by Claude and not by Adam:** on a sandbox server with a database of its own, two characters and the panel in a browser, while Adam watched; every answer was read there, `repair` of a worn shirt and a window 375 pixels wide among them. Adam then ran the branch in the game at home, read *chilly* in one character's `status` and in another's panel, and judged that enough. *Warmth: warm* keeps its word until a player misreads it (Adam). **Found:** (1) `disassemble` takes a garment that is worn, and then the panel keeps the old word until the tick, ten minutes at the most, since a deletion pushes `char` alone; the word in `status` is right at once. Adam's rule: it must be taken off first. BACKLOG has it. (2) At home one browser showed no *Warmth* row though `status` had it and the server sent the new page and script, while another browser had it. The likely cause is an old `pw_survival.js` in the browser's cache, since the server sends no `Cache-Control`; a forced reload was advised, and its result was not reported. **Not tried:** the panel on a real phone, and the fire, the armour and the mending in the game at home.

### Task TH-T8 — The documents
- **Goal:** the documents say what is built.
- **Approach:** this document's *Shipped* lines and status; Temperature Design (J1 shipped, KP8's departure, §15's order); BACKLOG (the rounding DONE; *Armour's warmth in the comfort bands*, whose buff is no longer silent; *Sticks as fuel*, whose trigger has come; *Webclient: mockup elements without server data*, part 4, whose trigger is J1; *What a looker reads of a dressed and armed body*, see the note); the System Map; Testing Reference; Lessons; roadmap; the board; README. *(Rev 5, 2026-12-27: the entry of OQ-TH4 is annotated with what TH-T5 made worse, a body's name read up to five times in one look, and with its trigger having come and passed for the third time. Adam then says whether it becomes a small task of its own after the slice.)* *(Rev 6, 2026-12-27: BACKLOG* `world/client_state.py`'s docstring names three of `char`'s fields *is DONE by `45855aa`. The panel's row of warmth has no icon, and BACKLOG gets an entry for one. The Testing Reference gets the trap of TH-T6: `ClockMixin` in `tests/test_decay.py` mutes `broadcast_weather_change` for both writers, so a test of the weather's turn built on it must put the real one back.)* *(Rev 7, 2026-12-27: BACKLOG* The mutant specs' `old`s that match other than once *is annotated with the two specs this slice mended, `he_t2.toml` and `ml_t25.toml`. The Testing Reference and the Alpha Runbook say that a browser may keep an old script after the shell's `evennia reload`, and that a forced reload fetches the new one (TH-T7,* Found *(2)).)*
- **Split (Rev 8, 2026-12-27):** in two, as FI-T19 was: **TH-T8a**, what the documents say now, and **TH-T8b**, the close: Lessons, Testing Reference, roadmap, HANDOFF and the board.
- **Shipped (Rev 8), TH-T8a:** this commit, on `main`, after `043e158`. **STOPP 0** (Adam, 2026-12-27, as recommended): two commits (*rejected:* one, too large to read); **the slice closes without the box**, since no task of it is a deploy (*rejected:* open until the tag is on `pw-alpha`); and **the order after it:** the first account on Adam's word, with the tag on the box before two invited players play at the same time; two small code tasks, `disassemble` refusing a worn garment and `look` at a body made one sentence; wet, decomposed on its own; then the decision on the reserve and harm. `look` comes before wet since TH-T5 took the names in one look to five, and wet may want a line there. **Written:** dated notes in Temperature Design, with what wet has to weigh at KP7; two BACKLOG entries DONE, seven annotated, *Survival loop tuning* for §8's second point among them, and one added; a seam row, three edges and eighteen line numbers in the System Map; and the runbook's stanza, for a deploy that is not run. **Checked:** `tests.test_dev_board` and `tests.test_due`, 54 tests, OK; the directory-vs-list loop, 91/0; `tools/check_seams.py`, 40 rows, 177 symbols and the same eight with no use found; `tools/check_mermaid.mjs`, the diagram parses (mermaid 12.4.1); each new line number read against its line; and the mutants' `old`s counted at `75d1b88` and `b2d40de`. **Not run:** the runbook's stanza, which is the deploy's to try.
- **Shipped (Rev 9), TH-T8b:** this commit, on `main`, after `0e94214` (tree `cf9fe5b`). **STOPP 0, the lessons** (Adam, 2026-12-27, as recommended): of three candidates two get a number and one is noted at the lesson it repeats, as §9 says. **Written:** Lessons 882–883; Testing Reference §48, with dated notes in §22 and §44.3; roadmap's *Next*, in the order of TH-T8a's STOPP 0, and *Temperature & exposure*; HANDOFF; and the board's first card under *Done*, which says *cold and heat* where it said *warmth*. The slice gets no card of its own: the board holds twenty, its limit (`tests/test_dev_board.py`, `test_card_count_is_lock_b`), so the next larger piece wants two cards made one. **Corrected:** two of TH-T8a's annotations in BACKLOG, against §4's table (its Rev 221). **Checked:** `tests.test_dev_board` and `tests.test_due`, 54 tests, OK; the directory-vs-list loop, 91/0.

---

## 7. Open questions

Each is its task's STOPP 0.

- **OQ-TH1** (TH-T3) — The lines. Proposed, to be read against the Tone Guide §5:

  | Word | To the body |
  |---|---|
  | chilly | *A chill settles on your skin.* |
  | cold | *The cold has found its way in, and your fingers are stiff.* |
  | very cold | *You are shivering, and you cannot stop.* |
  | warm | *You are too warm in what you wear.* |
  | hot | *Sweat runs down your back.* |
  | sweltering | *The heat sits on your chest, and every breath is heavy.* |
  | comfortable, from cold | *The cold lets go of you.* |
  | comfortable, from heat | *The heat lets go of you.* |

  **Answered** (Rev 3, 2026-12-27, TH-T3): as proposed but for two. *Chilly* is *Gooseflesh rises on your arms.*, since a body back from its death is often naked and has just read of *Death's Chill*. *Cold* is *The cold has found its way in, and you hunch against it.*, since stiff fingers promise a cost to the hands that no rule takes.

- **OQ-TH2** (TH-T3) — A new character is *chilly* at the first tick, in the temple, dressed in nothing (§4, 2). *Leaning:* say it. It is the first thing that tells a newcomer that clothes matter, and the weaver's trade begins there. The alternative, a silent first reading, hides the state from everyone who logs in cold. **Answered** (Rev 3, 2026-12-27, TH-T3): said, at the first tick after the creation menu is done and not inside it.
- **OQ-TH3** (TH-T5) — The two lines others read. Proposed: *… is shivering, blue about the lips.* and *… is flushed and running with sweat.* **Answered** (Rev 5, 2026-12-27, TH-T5): as proposed.
- **OQ-TH4** (TH-T5) — BACKLOG *What a looker reads of a dressed and armed body* names the next change to `get_display_desc` as its trigger. *Leaning:* not taken here. It wants a choice of form for four things, and this task adds one line in the form that is there. **Answered** (Rev 5, 2026-12-27, TH-T5): not taken; TH-T8 annotates it.

Carried from Temperature Design and not this slice's: KQ1–KQ5 and KQ7–KQ11. KQ6 is closed by THD1 and THD2: words, and no number.

---

## 8. Handed on

1. **To the reserve's decision** (KP3, KP4): the words *freezing*, *heat-sick* and *exposed*, and the direction, are free for it. What it can read first is what players did with the words: whether anyone sewed, or built a fire, because of one.
2. **To *Survival loop tuning*:** after TH-T1 the multipliers do what they say for the first time, so any figure for hunger or thirst read from the alpha before this slice's tag is another game's.
3. **To Housing's hearth** (BP7): `radiant_warmth()` is the one method it needs.

---

## 9. Lesson candidates

For the Lessons register at TH-T8, read against the register first. *(Rev 9, 2026-12-27: read against 1–881 in TH-T8b. The first is lesson 882, the second 883; the third repeats 185 and is noted there, and its trap is in Testing Reference §48.2.)*

1. A document's claim about an effect is measured and not read: roadmap and code both said that cold speeds hunger, and a gauge's rounding had kept it from ever happening (§4, 1).
2. A term taken from a design note is run through the table it joins before it is locked: +3 worn warmth answered the cold, and overheated every cook in spring (§4, 3).
3. A fixture that mutes a function lets a test of that function pass for the wrong reason: the test that the room hears the snow take its fire was green while `broadcast_weather_change` was a mock (TH-T6). Such a test wants a receipt that the function ran, here the weather's own line.

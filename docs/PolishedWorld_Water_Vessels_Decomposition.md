# PolishedWorld — Water Vessels Decomposition (Water Design's slice 2: VS)

> **Rev 4 · 2026-12-24** — docs only, on `main`, with BACKLOG Rev 202 and README Rev 225: the status line, the *Shipped* lines of VS-T3, VS-T3b, VS-T4 and VS-T4b, the answers to OQ-VS3 and OQ-VS4 (§9), the anchors VS-T6 is owed (§8) and eight lesson candidates (§11). **Every task that writes code is done:** `feature/water-vessels` holds eight commits, its tip `ffbbf42`, tree `d63839a`; nothing is merged. **VSD2 is amended** (§2; Adam, 2026-12-24): the bucket is drunk from after all, and spills three draughts for each one swallowed. **Two tasks are added,** each with a STOPP of its own: VS-T3b, the spill, and VS-T4b, `look` saying how full a vessel is. VS-T5 is next, in a new chat.
> **Rev 3 · 2026-12-24** — docs only, on `main`, with BACKLOG Rev 201 and README Rev 224: the status line, the *Shipped* lines of VS-T1 and VS-T2, the answers to OQ-VS1 and OQ-VS2 (§9), and a list of what VS-T6 is owed (§8). `feature/water-vessels` holds four commits, `ec91b19`, `b0b5bca`, `8702f39` and `f5c323b`; nothing is merged. **Found building:** a fourth command reads a vessel, `repair`, through `mendable` (VS-T1). No choice of §2 changes. VS-T3 is next.
> **Rev 2 · 2026-12-24** — three dated notes, docs only, in the commit that writes FO-T12's *Shipped* line (Food Decomposition Rev 5, FO-T14a), with the Alpha Runbook Rev 40 and README Rev 221: **this slice's tag takes the food to the box** (Adam, 2026-12-24) — `alpha-20261224` is tagged and not deployed, and VS-T5 makes the food's readings beside its own (OQ-VS5, VS-T5); the suite's count to stand beside is 5,470 (VS-T5). No choice changes; nothing is built.
> **Rev 1 · 2026-12-20** — first version, docs only, with `docs/system_designs/PolishedWorld_Water_Design.md` Rev 5, BACKLOG Rev 192, roadmap Rev 133, `docs/system_designs/HANDOFF.md` Rev 58 and README Rev 209. Decomposes Water Design's slice 2 — the leather waterskin, the leather bucket and `pour` (VP4, §17 point 2) — which the roadmap's *Next* (Rev 132) names as what is left of *water and fishing*. Seven choices (VSD1–VSD7; Adam, 2026-12-20, each as recommended) and six tasks (VS-T1–VS-T6) in four components. **In short:** a vessel that carries water and a vessel that is drunk from become two classes, `WaterVessel` and `Drink` beneath it, so that the bucket is refused by `drink` with no new check (VSD2); a vessel's ENC stays one number, read as the full vessel's (VSD3, closing VQ1 for this slice); the leather skin is the *leather waterskin* and the gourd keeps `waterskin` (VSD4, closing VQ2); both leather vessels are learned recipes at rung 40, each with a scroll in the temple, holding 8 and 20 draughts when serviceable and wearing as the gourd does (VSD5); `pour <vessel> into <vessel>` moves what fits between two carried vessels and wears the one filled as a refill does (VSD6). The seams of Water Design §18 that the slice reads were read again against `main` at `82ab92b`; eight of them had moved (§3). Nothing is built.
> **Canonical:** `docs/PolishedWorld_Water_Vessels_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Water_Design.md` VP4, VG5, VQ1, VQ2, §17 point 2 and §18; `docs/PolishedWorld_Survival_Loop_Decomposition.md` SL2–SL5 (slice 1's locks, which this slice builds on); `docs/system_designs/PolishedWorld_Decay_Design.md` §11, read for what this slice leaves to it; BACKLOG *Survival loop tuning* and *Recipe invention — rediscover a gated recipe by experiment (the knowledge floor)*.
**Status:** **IN PROGRESS** (Rev 4). VSD1–VSD7 are locked, VSD2 as amended; OQ-VS1–OQ-VS4 are answered and OQ-VS5 is open, VS-T5's (§9). VS-T1–VS-T4, with VS-T3b and VS-T4b, are built on `feature/water-vessels`, tip `ffbbf42`, not merged; VS-T5 is next, in a new chat; that OQ-VS5's deploy carries the food too is decided (Rev 2).
**Feature branch:** `feature/water-vessels` — one branch, one merge (VSD7). Create it with `git switch -c feature/water-vessels --no-track origin/main`, when VS-T1 writes code. VS-T6 goes on `main`.
**Rough scope:** six tasks, of which four write code (VS-T1–VS-T4), one is the suite, the protocol and the merge (VS-T5) and one writes documents (VS-T6). About eight to ten hours: two sessions at 5 h/week. One new command (`pour`), one new typeclass (`WaterVessel`), two recipes, two prototypes and two scrolls; no new module, no new Attribute and no migration.
**Philosophy:** skynda långsamt — two vessels and one command on the shape slice 1 left, and nothing that decay's classes or a vessel's weight would have to take down again.
**Labels:** VS (the slice), VSD (this document's choices, §2), VS-T (tasks), VSM (mutations), OQ-VS (open questions). The components are VC1–VC4. A short `python3` over `docs/**/*.md` gave no hit for `VS`, `VSD`, `VS-T`, `VSM`, `OQ-VS` or `VC` before a digit at `82ab92b`, and `grep -rnE '\b<XX>[0-9-]'` over `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`, `tests/` and `tools/` gave none either, before they were used. `WV` was tried first and is the visual pass's.

---

## 1. What the slice is

Water Design's ladder of vessels (VP4) has five rungs. The first, the gourd waterskin, shipped before the note; slice 1 (Stage 4.6) gave it the kind of water it holds, `empty`, and its wear on `condition`. This slice builds the two rungs that wait for nothing — the leather waterskin and the leather bucket — and the command that moves water between vessels. The clay jug waits for the kiln and the barrel for planks and a cooper; neither is touched.

What the slice changes for a player: a tanner's leather has two more things to become; a character can carry twenty draughts away from a spring in a vessel that is not drunk from, and fill a skin from it where there is no water; and a second, larger skin exists beside the gourd, which stays the one anybody can make.

**What it leaves alone, by decision:**

- **Decay.** A leather vessel built here is born before the material classes of Decay Design §11 step 3 (*Everything else*: the classes, decay on `condition`). It wears on refill only, as the gourd does; when step 3 gives leather its class, these two vessels take it there, and nothing here anticipates it (VSD5).
- **A vessel's weight when full** (VSD3), which goes to BACKLOG.
- **Water as a crafting input** (VP2, registry open decision 6, `world/material_registry.py:514`), which ships with its first reader (Water Design §17 point 3). The bucket is that reader's vessel; no recipe reads it yet.
- **Salt.** Fishing Design Rev 6 found 152 coast rooms on the peninsula, so sea salt is no longer far off; VQ7 and VP5 are read again with that when slice 3 is taken up, not here.

---

## 2. The source, and seven choices this document makes

Each was put as one question with a recommendation and the alternative it rejects, after a probe in the sandbox where a probe could say something (§4). Adam's answer to each, 2026-12-20: as recommended.

- **VSD1 — A decomposition of its own.** This document, with code on `feature/water-vessels`, in four components: the vessel's shape, the two recipes, `pour`, the close. *Rejected:* new tasks in `docs/PolishedWorld_Survival_Loop_Decomposition.md`, which is DONE (Rev 14); reopening it would make its *Shipped* lines untrue.
- **VSD2 — Two classes: `WaterVessel`, and `Drink` beneath it.** `WaterVessel(DurableObject, Object)` holds the draughts, the kind, `refill()`, `pour_out()`, `REFILL_WEAR` and `mendable = False`; `Drink(WaterVessel)` adds `restore_amount` and `consume_message`. The bucket is a plain `WaterVessel`. `empty` and `refill` ask for the base class; `drink` is not changed and refuses the bucket by the check it already has (`commands/consumption_commands.py:122`). A stored object keeps its typeclass path, `typeclasses.consumables.Drink`, so nothing is migrated. *Rejected:* one field, `drinkable`, on `Drink` — six lines against twenty, and it ran green; but it makes `Drink` a name that no longer means *drunk from*, every reader that asks for a `Drink` must remember the field itself, and forgetting it fails silently: one drinks from the bucket and no test falls unless that very test was written. **Amended 2026-12-24 (Adam, after VS-T3 was played):** the bucket is not refused. `drink bucket` gives one draught and spills three (`WaterVessel.DRINK_SPILL`, 0 on `Drink`), so that a bucket drunk from straight lasts 6 / 5 / 4 / 3 draughts by band, exactly as a gourd of the same make, and `pour` into a skin saves four times as much. The two classes stand; what `Drink` now means is *made to be drunk from*, and `drink` asks for `WaterVessel`. *Rejected:* all of it spilled for one draught, Adam's first thought — one mistyped line would cost twenty draughts, and anyone in the room could empty a bucket set down; the refusal, which says no to a thing one can plainly do; a spill by chance, which cannot be planned by. A barrel that stands in a room sets its own number.
- **VSD3 — ENC is one number per vessel, the full vessel's (VQ1, for this slice).** Leather waterskin ENC 1, leather bucket ENC 2 (VP4). *An adaptation, named:* Arms of Legend tells full from empty — *Water Flask (full)*, ENC 1, beside *Spare water skin (empty)*, no ENC (`docs/reference/arms_of_legend.md:102–105`) — so in the game it is the empty vessel that is too heavy. The reason is the weight system's shape: an item's ENC is one Attribute with one reader (`item_enc`, `world/encumbrance.py:83`), and a character is told of crossing the limit only in the move hooks (`typeclasses/characters.py:2802`, `:2828`); a vessel that grew heavier in place crossed the limit with no line and no push (§4). *Rejected:* two weights per vessel — nearer the book and nearer Water Design's rule that the carrying is what costs, but it needs a road through a closed system (Weight, DONE) for one or two ENC against a limit of about twenty. BACKLOG gains *A vessel's weight follows what it holds*.
- **VSD4 — The leather skin is the *leather waterskin*; the gourd is not renamed (VQ2).** Keys `leather waterskin` and `leather bucket`; prototypes `leather_waterskin` and `leather_bucket`; recipes of the same names as the keys; aliases `skin` and `leather skin` on the skin, `bucket` on the bucket. A character carrying both skins who writes `skin` gets Evennia's numbered list and chooses — a vessel is never chosen for a player (SL2) — while `waterskin` alone stays the gourd, its exact key (§4). *Rejected:* renaming the gourd so that the leather skin is the `waterskin` Arms of Legend means (`docs/reference/arms_of_legend.md:512`) — cleaner against the book, but gourds already on the box keep their key until a data migration is run there, and a recipe name, two help texts and the tests follow.
- **VSD5 — The numbers.** All are starting values, BACKLOG *Survival loop tuning*'s to move.

  | | Leather waterskin | Leather bucket |
  |---|---|---|
  | Consumed | leather, twine | leather ×2, stick ×2, twine |
  | Tool (optional; improvised −20) | needle | needle |
  | `craft_duration` | 40 | 40 |
  | `min_skill` | 40 | 40 |
  | `requires_knowledge` | True | True |
  | `discipline` | leatherwork | leatherwork |
  | Draughts by band (superior / serviceable / poor / shoddy) | 10 / 8 / 6 / 5 | 24 / 20 / 16 / 12 |
  | Start `condition` by band | 96 / 80 / 48 / 24 | 96 / 80 / 48 / 24 |
  | Refills before it splits | 12 / 10 / 6 / 3 | 12 / 10 / 6 / 3 |
  | ENC | 1 | 2 |
  | Drunk from | yes | no |

  The draughts are the gourd's table (6 / 5 / 4 / 3, `world/recipes.py:60`) times 1.6 and times 4, which keeps VP4's 8 and 20 for a serviceable make. **What *two days* is in the game:** thirst falls 2 a tick (`world/survival_ticker.py:24`), a tick is 600 real seconds (`server/conf/at_server_startstop.py:29`), 40 game minutes at `TIME_FACTOR = 4`, and a draught restores 15 (`world/water.py:16`) — 72 thirst a game day, 4.8 draughts. Arms of Legend's two days (`docs/reference/arms_of_legend.md:512`) are 9.6 draughts, so VP4's 8 *(AoL's two days)* is 1.7 days, and it is the superior skin's 10 that reaches the book. Rung 40 follows the ladder's rule for 40 seconds (`world/recipes.py:31–40`), as shoes (one leather, `:411`) and the backpack (`:372`) stand, and no product sits below leather's 20. Learned, by the partition (`:13–29`): survival and tools are free, refined goods are learned, and the gourd stays the free road to carried water, so nobody is locked out. **Two scrolls in the temple**, two rows in `seed_data.SCROLLS` (`world/seed_data.py:431`), because no profession grants either recipe and `tests/test_recipe_sources.py` fails a learned recipe with no source — as Gear added four for its armour. The wear is the gourd's: `REFILL_WEAR` 8 a fill and the gourd's start conditions, so what leather buys is how much it holds, not how long it lasts. *Rejected:* wear as a field per vessel, 4 a fill for leather, which would answer the price better — a leather skin costs two hunted hides against one gourd — but is a first mechanism for a material's lifetime, which is what Decay §11 step 3 owns. **A consequence, known:** the leather waterskin is dear for what it gives until decay exists; the bucket, which no cheaper vessel competes with, carries the slice's economy.
- **VSD6 — `pour <vessel> into <vessel>`.** Both vessels are carried by whoever pours. It moves as much as the vessel filled has room for, or all the other holds, with no number in the command. The vessel filled must be empty or hold the same kind, refused in `refill`'s words (*Empty it first.*). The vessel filled wears `REFILL_WEAR`, as at a source; the vessel poured from wears nothing, as `empty` wears nothing (SL3). A vessel already spent splits when it is poured into, and the water stays where it was — `refill`'s rule at the source, that the last fill was still drunk. No line in the activity log and no push, as `empty` (water from a source is free). Synchronous; a collapsed character is refused as in `drink` and `empty`. **Why the vessel filled must wear:** without it the bucket is a free refill — fill it at the source, pour into skins that then never wear — against VG5, that every vessel wears. With it the road by the bucket costs more than walking to the source (the bucket wears there, the skin here), and what it buys is distance. **A consequence, kept:** topping up two draughts wears as a whole fill does; `refill` already does so (`typeclasses/consumables.py:85–92`). *Rejected:* wear in proportion to the draughts moved, which would give `pour` and `refill` two rules for one act — if the rule changes it changes for both, in *Survival loop tuning*; `refill <vessel> from <vessel>` in place of a new command, since VP4 and the barrel reckon with `pour` and `refill` means *at a source*; pouring into another character's vessel or one standing in the room, which comes with the barrel.
- **VSD7 — Six tasks, one branch, one merge.** VS-T1–VS-T4 on `feature/water-vessels`, each one commit; VS-T5 the suite, the mutants, the protocol, the merge and the tag; VS-T6 the documents on `main`. *Rejected:* the skin and the bucket as one task — they share a pattern, but each fits 30–90 minutes and they make two clean commits; decay's decomposition in the same patch — it is next in Adam's order and has a chat of its own.

---

## 3. Verified source anchors (read 2026-12-20, `main` at `82ab92b`, tree `28767db`)

Water Design §18 was read at `2f2b02f`, before Stage 5 and Stage 6. The rows this slice reads, as they stand now; §18 itself is left as the record of its day.

| Need | Where, at `82ab92b` | Water Design §18 said |
|---|---|---|
| The vessel typeclass | `Drink(DurableObject, Object)`, `typeclasses/consumables.py:29`; `REFILL_WEAR = 8` `:35`, `mendable = False` `:36`, `restore_amount` `:39`, `charges` `:41`, `max_charges` `:42`, `refillable` `:44`, `consume_message` `:45`, `water_kind` `:49`, `is_empty` `:51`, `held_kind` `:55`, `pour_out` `:67`, `refill` `:72`, the wear `:92` | `:28–57`, a refill count in `db.durability` |
| Drinking | `CmdDrink`, key at `commands/consumption_commands.py:96`; the import `:18`; the `Drink` check `:122`; the collapse's refusal `:101` | `:67`, `:88`, `:100–111` |
| Emptying | `CmdEmpty`, key `:212`; the `Drink` check `:229`; the refusal `:217` | not there: `empty` is slice 1's |
| Refilling | `CmdRefill`, key `commands/foraging_commands.py:192`, alias `fill` `:193`; the source `:202`; the `Drink` check by path `:217`; the kind `:227`; the split `:238`; the fill `:252` | `:178`, `:198–202`, `:227–235`, `:243` |
| Where water is | `world/water.py`: `DRAUGHT` `:16`, `SOURCE_DRAUGHTS` `:20`, `kind_word` `:30`, `is_source` `:43`, `source_in` `:58` | not there: slice 1's |
| The gourd's recipe and bands | `WaterskinRecipe`, `world/recipes.py:140`; `_WATERSKIN_STATS_BY_BAND` `:60` | `:126–156`, `:57–62` |
| Leather | `LeatherRecipe`, `world/recipes.py:218` | `:174` |
| The gourd's prototype | `WATERSKIN`, `world/prototypes.py:259–271`, ENC 1, alias `skin` | holds |
| Materials | prototypes `STICK` `:203`, `TWINE` `:248`, `LEATHER` `:1201`; registry `stick` `world/material_registry.py:129`, `twine` `:246`, `leather` `:273` | `:245`, `:265` |
| Fixture lock | `get:false()`, `typeclasses/resources.py:63` | `:61` |
| The cmdset | `commands/default_cmdsets.py:25–26` (imports), `:116` (`CmdEmpty`), `:120` (`CmdRefill`) | not listed |
| Scrolls | `SCROLLS`, `world/seed_data.py:431`, twenty rows; `seed_world` `world/seeding.py:593`, `reseed_scroll` `:566`; the count pinned at `tests/test_seeding.py:745–798` | not listed |
| The band alias | `band_alias`, `world/crafting_quality.py:65`: *superior <key>* only | not listed |
| Wear | `apply_wear`, `typeclasses/durable.py:49`; `is_broken` `:79` | `:43` |

`pour` is free as a command name: no command's `key` or alias is `pour` in `commands/` at `82ab92b`. `hold` is not (Fishing Design Rev 3's note); it is not used here.

**Found, not mended here:** `CmdRefill` has no `refuse_if_collapsed` of its own, where `CmdDrink` and `CmdEmpty` have (`commands/consumption_commands.py:101`, `:217`). Whether something above it refuses a collapsed character was not read; VS-T4's STOPP 0 reads it before `pour` copies either (OQ-VS4).

---

## 4. What was run

In the cloud sandbox, 2026-12-20, Evennia 6.1.0, a fresh clone at `82ab92b`; every probe on a scratch branch that was deleted after. Nothing was run on the box or on the home machine, and a figure from the sandbox is not promised for the box (lesson 840).

1. **The baseline.** `tests.test_water` and `tests.test_full_gauges`: 55 tests, OK.
2. **VSD2, both shapes.** The field (`drinkable` on `Drink`, a new refusal in `drink`): six lines in two files; 64 tests OK — three probe tests with `tests.test_water`, `tests.test_full_gauges` and `tests.test_activity_sites` — among them a skin created without the field that is still drunk from, and a prototype that sets the field. The base class: twelve lines in and eight out, in three files; 63 tests OK, with `drink` unchanged and the bucket answered *You can't drink from leather bucket.*
3. **VSD3.** A character with a limit of 20 carrying 20, two of it a vessel whose `enc` was then written to 4 in place: `carried_enc` 22, state *overloaded*, and `_announce_enc_crossing` called zero times.
4. **VSD4.** `drink` with the gourd, a leather waterskin and a piece of leather carried, under three alias sets, and with the leather waterskin alone under two. With `skin` and `leather skin` as aliases: `waterskin` → the gourd; `leather waterskin` and `leather skin` → the leather one; `skin` → *More than one match*; `leather` → the piece of leather, whose alias it is (*You can't drink from piece of leather.*). Alone: every one of `waterskin`, `skin`, `leather skin` and `leather` finds it; without the alias, `skin` is *Could not find 'skin'.* `_resolve_recipe` gives `waterskin` and `leather` their exact recipes as today.
5. **VSD6.** A throwaway `pour` over `Drink`: a full bucket (20) into a skin holding 3 of 8 moves 5, the bucket holds 15 and the skin's `condition` goes 80 → 72; again, *already full*; a gourd holding 2 into an empty skin moves 2 and the gourd is left with no kind; brine into fresh and fresh into brine are both refused; a full bucket into a spent skin splits the skin and the bucket keeps its 15; a vessel into itself, a vessel not carried and a missing *into* are refused; a skin at `condition` 80 filled only from the bucket splits on the eleventh pour, as on the eleventh dip at a source.

**Not run:** the two recipes (VSD5's table is arithmetic on the code's constants); anything against a database that existed before the base class (VS-T5's protocol has the step).

---

## 5. Dependency graph

```
VS-T1  WaterVessel, Drink beneath it
  ├── VS-T2  the leather waterskin ──┐
  └── VS-T3  the leather bucket ─────┤
                                     └── VS-T4  pour
                                           └── VS-T5  suite, mutants, protocol, merge
                                                 └── VS-T6  the documents
```

VS-T3 needs VS-T1 (the bucket is a plain `WaterVessel`); VS-T2 does not strictly, but is written after it so that its tests name the classes as they will stand. VS-T4 is tested against the two real prototypes.

---

## 6. Component VC1 — The vessel's shape

### Task VS-T1 — A vessel that carries water, and one that is drunk from
- **Goal:** `WaterVessel` holds the water and `Drink` is the vessel one drinks from, with no change a player can read (VSD2).
- **Dependencies:** none.
- **Approach:** `typeclasses/consumables.py`: `WaterVessel(DurableObject, Object)` takes `REFILL_WEAR`, `mendable`, `charges`, `max_charges`, `refillable`, `water_kind`, `is_empty`, `held_kind`, `pour_out` and `refill`; `Drink(WaterVessel)` keeps `restore_amount` and `consume_message`, with a docstring that says what each class means. `commands/consumption_commands.py`: `CmdEmpty` asks for `WaterVessel` (`:229`); `CmdDrink` is not touched. `commands/foraging_commands.py`: `CmdRefill` asks for `typeclasses.consumables.WaterVessel` (`:217`). The comments that say *a refillable Drink* where they mean a vessel are mended in the same commit (`typeclasses/resources.py:23`, `:119`; `commands/foraging_commands.py:216`, `:250`; `world/recipes.py:61`, `:153`; `typeclasses/healers_kit.py:9`), each read first. STOPP 0 reads every reader of `Drink` at the branch's tip, and what the webclient's panels and the activity report say of a vessel, if anything (OQ-VS1).
- **Testing:** `tests/test_water.py`, a new class: a plain `WaterVessel` is filled at the spring, wears 8, is refused by `drink` with `drink`'s own line and loses nothing, and is emptied; a `Drink` created by its path is a `WaterVessel`; a `Drink` still drinks, fills, empties and splits as before (the existing classes, unchanged, are that test). `tests/test_water.py`'s pin of `water.DRAUGHT` to `restore_amount` is read: it must still build a `Drink`.
- **Red before green:** a `WaterVessel` cannot be created — the class does not exist.
- **Mutations (VSM1–VSM4):** `CmdEmpty` asks for `Drink` again; `CmdRefill` asks for `Drink` again; `CmdDrink` asks for `WaterVessel`; `refill`'s wear left behind on `Drink` alone.
- **In-game check:** a gourd waterskin made before the commit is filled, drunk from and emptied, with the same lines as before; `@py` creates a plain `WaterVessel` in the inventory, and `refill`, `drink` and `empty` answer as the tests say.
- **Commit:** `refactor(water): a vessel that carries water, and Drink beneath it (VSD2)`
- **Shipped (Rev 3):** `b0b5bca` on `feature/water-vessels`, tree `022a928`, parent `ec91b19`. **Before it, on the branch:** `ec91b19`, tree `63b25f7`, `tools/due.py` (BACKLOG *Three searches at a task's STOPP 0, in one tool*, whose trigger this STOPP 0 was), and on `main` the board's card to *In progress* (`1cf125b`). **STOPP 0** (Adam, 2026-12-24, as recommended): OQ-VS1 — no panel, no line of the activity report and nothing in `inventory` reads what a vessel holds, as expected, but `repair` reads `mendable` (`commands/repair_commands.py:104`), so `mendable = False` stands on `WaterVessel` with a test and a mutant beyond this document's, VSM4b. No line a player reads changed. Six tests, `TestAVesselNotDrunkFrom`; red before green, 6 errors; VSM1–VSM4 and VSM4b killed, 1 each as predicted. 294 tests in 12 modules, no expected value changed. **No migration, on a real database:** a skin made and filled with the code before the split was drunk from, emptied and filled after a `reload`, in the sandbox and at home (`#13304`, the class above it read *DurableObject* before and *WaterVessel* after).

---

## 7. Component VC2 — The two recipes

### Task VS-T2 — The leather waterskin
- **Goal:** a tanner's leather and a length of twine become a skin of eight draughts that is learned from a scroll (VSD4, VSD5).
- **Dependencies:** VS-T1.
- **Approach:** `world/prototypes.py`: `LEATHER_WATERSKIN`, a `Drink`, key `leather waterskin`, aliases `skin` and `leather skin`, crafted empty, ENC 1, beside `WATERSKIN`. `world/recipes.py`: a band table beside `_WATERSKIN_STATS_BY_BAND` and `LeatherWaterskinRecipe` — `name = "leather waterskin"`, `consumable_tags = ["leather", "twine"]`, `tool_tag = "needle"`, the rest as VSD5 — whose `_finalize_item` is the gourd's with the new table; whether the two share one helper is the task's to see in the code, not decided here. The partition and the ladder in the module docstring gain the recipe (`:13–40`). `world/material_registry.py`: the recipe among `leather`'s and `twine`'s sinks, and the vessel's own row as the registry's tests ask (`tests/test_material_registry.py`, read at STOPP 0). `world/seed_data.py`: a row in `SCROLLS`, `alpha.scroll.leather_waterskin`, in the temple. STOPP 0 takes the description's words and the craft's lines against the Tone Guide (OQ-VS2).
- **Testing:** the recipe's bands give VSD5's draughts and conditions, and the conditions divide by `REFILL_WEAR` into 12 / 10 / 6 / 3; crafted empty; the superior alias is *superior leather waterskin*; a character who has not learned it is refused, and one who has makes it; `tests/test_recipe_sources.py` and `tests/test_material_registry.py` pass; `tests/test_seeding.py`'s scroll counts move from 20 and 19 to 21 and 20 (`:745–798`). VSD4's search cases, as tests: `waterskin` is the gourd, `skin` with both carried is a multimatch, `leather skin` is the leather one.
- **Red before green:** `craft leather waterskin` finds no recipe.
- **Mutations (VSM5–VSM9):** the band table's serviceable draughts read the gourd's; the start condition not written; `requires_knowledge` False; the alias `skin` dropped; the scroll's row removed.
- **In-game check:** the scroll is learned in the temple; `craft leather waterskin from leather, twine using needle`; `refill leather skin` at the spring; `drink skin` with the gourd also carried shows the two to choose from.
- **Commit:** `feat(water): the leather waterskin (VSD4, VSD5)`
- **Shipped (Rev 3):** `f5c323b`, tree `8dc22b2`, parent `8702f39`. **Before it, on the branch:** `8702f39`, tree `58c3323`, the test of the recipes' visibility gate, which a learned recipe added to the catalogue makes due (BACKLOG *The recipe visibility gate has no test*; found by `tools/due.py`). **STOPP 0** (Adam, 2026-12-24, each as recommended): OQ-VS2 — the description names what the recipe consumes and no bone spout, though Arms of Legend has one, since the recipe takes no bone; the craft's lines are the inherited ones; the gourd's finish becomes `_apply_vessel_quality`, which takes a band table, for the gourd, this skin and VS-T3's bucket. Ten tests in the new `tests/test_leather_vessels.py`, which VS-T3 builds on, and one in `tests/test_seeding.py`; the recipes counted 41 and the scrolls 21, and the test of a database seeded before the healer's kit is held at the twenty rows of its day. Red before green, 8 failures and 13 errors. VSM5–VSM9 killed, 1, 3, 2, 1, 7; VSM8 was predicted 2 and is 1, since one skin carried is found by `skin` through *leather skin* too. 344 tests in 12 modules. In the game the scroll was placed by `reseed_scroll`, not `seed_world()`, which holds the home server for about two minutes; the serviceable skin held 8 and went 80 → 72 at its first fill, and `drink skin` with both carried asked which.

### Task VS-T3 — The leather bucket
- **Goal:** two pieces of leather, two sticks and twine become a bucket of twenty draughts that is filled, carried and poured, and not drunk from (VSD2, VSD5).
- **Dependencies:** VS-T1; VS-T2 for the pattern.
- **Approach:** as VS-T2: `LEATHER_BUCKET`, a plain `WaterVessel`, key `leather bucket`, alias `bucket`, ENC 2; `LeatherBucketRecipe`, `consumable_tags = ["leather", "leather", "stick", "stick", "twine"]`; the registry's sinks for `leather`, `stick` and `twine`; a second scroll, `alpha.scroll.leather_bucket`. `drink bucket` is answered by `CmdDrink`'s existing refusal. STOPP 0 takes whether that line is enough or the bucket's own says what to do with it — a line that tells a player why a command did less than asked (OQ-VS3) — and the description's words.
- **Testing:** the bands, 24 / 20 / 16 / 12 and the conditions; crafted empty; `drink bucket` restores nothing and spends nothing; `refill bucket` fills twenty and wears 8; `empty bucket` empties; the bucket has no `restore_amount`; the registry and the sources tests; the scroll counts move to 22 and 21.
- **Red before green:** `craft leather bucket` finds no recipe.
- **Mutations (VSM10–VSM13):** the prototype's typeclass is `Drink`; the serviceable draughts are the skin's 8; one stick consumed; ENC 1.
- **In-game check:** learn, craft, `refill bucket`, `drink bucket` (refused), `inventory` shows the load two heavier, `empty bucket`.
- **Commit:** `feat(water): the leather bucket (VSD2, VSD5)`
- **Shipped (Rev 4):** `83e403a`, tree `15a6cf1`, parent `f5c323b`. **STOPP 0** (Adam, 2026-12-24, as recommended): OQ-VS3, `drink bucket` with a line of its own (replaced by VS-T3b the same evening) and the description, which shows all the recipe takes and no wax; `help refill` speaks of a vessel. Nine tests; the recipes counted 42 and the scrolls 22. The registry's sinks for `leather`, `stick` and `twine` gained the bucket and three the recipes already had: the drying rack's stick and twine, the bone helm's leather. VSM10–VSM13 killed, 3, 1, 3, 1 as predicted. 372 tests in 14 modules. **Found:** the recipe's two pairs of alike materials must be typed `from 1-leather, 2-leather, 1-stick, 2-stick, twine` (BACKLOG *A craft asks which of several identical materials*); this section's own in-game line would have been refused.

### Task VS-T3b — What a bucket drunk from straight costs
- **Goal:** `drink bucket` gives a draught and spills three, and says so (VSD2, amended).
- **Dependencies:** VS-T3. Added 2026-12-24, on Adam's question after VS-T3 was played.
- **Commit:** `feat(water): a bucket drunk from straight spills most of it (VSD2, amended)`
- **Shipped (Rev 4):** `85a0257`, tree `d1ad9e7`, parent `83e403a`. `WaterVessel.take_draught` takes the draught and what goes with it; no more is spilled than there is, one who is not thirsty spills nothing, and drinking wears nothing. A draught from a vessel that is no `Drink` is worth `water.DRAUGHT`. *The* now stands before the name where a vessel is empty or runs dry. The test that holds the number is the comparison with the gourd, band by band. VSM22–VSM27 (numbered after this document's range) killed, 6, 4, 3, 1, 3, 2, VSM26 predicted 2; VSM3 and two of VS-T3's extra mutants aimed at the refusal that is gone and were taken out of their specs. 322 tests in 11 modules. In the game a full bucket gave five draughts.

---

## 8. Component VC3 — `pour`, and component VC4 — the close

### Task VS-T4 — `pour <vessel> into <vessel>`
- **Goal:** water moves between two carried vessels by VSD6's rules.
- **Dependencies:** VS-T2, VS-T3.
- **Approach:** `commands/consumption_commands.py`, `CmdPour` beside `CmdEmpty`, in `help_category` *survival*, added to the cmdset where `CmdEmpty` is (`commands/default_cmdsets.py:116`). The order of the refusals is the probe's (§4, point 5): the syntax; each vessel found among what is carried; each a `WaterVessel` that is `refillable`; not the same vessel; the one poured from not empty; the kind; room in the one filled; then the split of a spent vessel, before anything moves; then the move, the kind stamped, the kind cleared on a vessel left empty, and the wear. The move and the wear belong on `WaterVessel`, in one method beside `refill`, so that the command holds no arithmetic; its name and what it returns are the task's. The help says in the command's own voice what is poured and that the vessel filled wears. STOPP 0 takes the lines' words — to the one who pours, and to the room — against the Tone Guide, and reads the collapse's refusal above `CmdRefill` (OQ-VS4).
- **Testing:** `tests/test_water.py`, a new class, one test for each row of §4's point 5, against the spawned prototypes: what fits is moved; a vessel left empty has no kind; the vessel filled takes the kind; the vessel filled wears 8 and the other nothing; unlike kinds are refused both ways and nothing moves; a spent vessel splits and the other keeps its water; a full vessel is refused with no wear; itself, not carried, not a vessel, a bucket into a bucket (allowed), and each malformed argument; a collapsed character is refused; no activity line is written and no push is made. Each class's note says which mistake it presses on.
- **Red before green:** `pour` is not a command.
- **Mutations (VSM14–VSM21):** the wear not applied; the wear applied to the vessel poured from; the kind check dropped; the kind not cleared on the vessel left empty; the split after the move; `min` taken as the room alone; a full vessel worn; the search widened to the room.
- **In-game check:** fill the bucket at the spring, walk a room away, `pour bucket into leather skin`, `drink leather skin`; pour until the bucket is dry; `pour bucket into bucket`; with a builder's help a skin at `condition` 0 is poured into and splits.
- **Commit:** `feat(water): pour moves water between two carried vessels (VSD6)`
- **Shipped (Rev 4):** `7117c82`, tree `f88d91f`, parent `85a0257`. **STOPP 0** (Adam, 2026-12-24, as recommended): OQ-VS4 (§9); `in` is read as `into`, as `put` has it; `pour bucket` alone asks *into what?* and names `empty`; no number of draughts in a line. The move, the kind and the wear are `WaterVessel.pour_into`. 26 tests in the new `tests/test_pour.py`, two in `tests/test_names_room_messages.py`, and `tests/test_names_census.py`'s `KNOWN` gained the command's two room lines — found by the census after the patch had been put in the download folder, and the patch replaced before it was applied. VSM14–VSM21 killed, 3, 3, 2, 1, 1, 2, 1, 1, with VSM28 (the collapse) 1 and VSM29 (the kind stamped) 2, all as predicted. 857 tests in 24 modules. In the game a bucket filled at the brook filled a skin twice and a quarter a room away, and a skin at `condition` 0 split with the water kept.

### Task VS-T4b — `look` says how full a vessel is
- **Goal:** a player can read what a vessel holds, and of what kind.
- **Dependencies:** VS-T4. Added 2026-12-24: nothing a player could type told it, and every protocol of this slice had read it with `py`.
- **Commit:** `feat(water): look says how full a vessel is, and of what (VS-T4b)`
- **Shipped (Rev 4):** `ffbbf42`, tree `d63839a`, parent `7117c82`. **STOPP 0** (Adam, 2026-12-24, as recommended): seven steps in words with the water's kind named, since unlike kinds are not mixed; between the description and the condition, through a hook, `DurableObject.contents_line`, that answers nothing for everything else; `inventory` and the panel left alone. *Rejected:* figures (Tone Guide §7), and three steps, by which 6 and 14 draughts of 20 read alike. The words are `water.fullness_line`, for Water Design's barrel too. Six tests, one of them every draught of a vessel of 5, 8 and 20; VSM30–VSM34 killed, 1, 3, 2, 3, 1 as predicted. `GRM40` (`gr_t11.toml`) stopped matching and was re-pointed in the same commit, found by `tools/due.py` before it. 703 tests in 21 modules.

### Task VS-T5 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is merged with the whole suite green, the mutants killed and the game played (VSD7).
- **Dependencies:** VS-T4.
- **Approach:** the whole suite once on the branch, parallel (`server.test_runner.ForkTestRunner`, `--parallel auto`, `settings.py` stashed), on Adam's machine, and its count by `CountRunner` beside the 5,230 counted at the large surfaces' close (`docs/PolishedWorld_Large_Surfaces_Decomposition.md`); VSM1–VSM21 in the cloud sandbox, each `old` counted first (Testing Reference §41.3) and the number of kills predicted from the tests as they stand (lesson 838); the in-game protocol, the four checks above in one sitting, each step with what it proves, and one step more: **a gourd waterskin that existed in the database before VS-T1 is filled, drunk from and emptied** — the claim that no migration is needed, on a real database (§4, *Not run*). A PR merged by merge commit, the tree given first by `git merge-tree --write-tree`; the branch deleted on origin; the merge tagged in GitHub Desktop. STOPP 0 takes the tag's name and the deploy's order on the box for a running database: the two new scrolls are placed by the next `seed_world()`, whose ledger knows the twenty (Alpha Runbook §4 and §7; BACKLOG *The seed in `evennia shell`, with the server stopped*) (OQ-VS5). *(Rev 2, 2026-12-24: the deploy is this task's and carries the food's `alpha-20261224` with it, so Food Decomposition FO-T13 is run here: the runbook's §7, *The food on a running database*, has the line to read before the checkout and after the reload, and a rack and a fire made by hand end it. The receipts go into that stanza, and FO-T13 gets its *Shipped* line in the Food Decomposition. The suite's count to stand beside is now 5,470, the food's at FO-T12, and not 5,230.)* *(Rev 4: VSM1–VSM34 are each run in the sandbox at their own task, and `CountRunner` collects 5,569 tests at the branch's tip `ffbbf42` against 5,470 on `main`, the same +99 as a static count of `def test_`.)*
- **In-game check:** the protocol.
- **Commit:** the merge.

### Task VS-T6 — The documents
- **Goal:** every document that said slice 2 was to come says what it was.
- **Dependencies:** VS-T5.
- **Approach:** docs, on `main`. Water Design: §17 point 2 *shipped*, VP4's table with what shipped and under which lock, the departure rows of §6 if `pour` or the bucket is one, VQ1 and VQ2 as decided. BACKLOG: every entry whose *Trigger* the slice reaches is read — *Survival loop tuning*, *A vessel's weight follows what it holds*, *Tanning upgrade — bark and water as `LeatherRecipe` inputs*, *Recipe invention* — and annotated or left, each named. The System Map's seam rows that the vessels touch, read against `tools/check_seams.py`. The Alpha Runbook, if VS-T5 changed what a deploy does. The lesson candidates into the Lessons register; README's row; roadmap's water entry and *Next*; `docs/system_designs/HANDOFF.md`; this document **DONE**. Split in two at its STOPP 0 if it is too heavy for one chat.
- **Owed, found on the way (Rev 4):** the System Map's gear row cites `typeclasses/durable.py:134`, which is `:145` on the branch, and its large surfaces row `commands/default_cmdsets.py:94`, which is `:95`; Water Design's barrel (*Rain in the barrel*) has its words in `water.fullness_line`; `AGENTS.md`'s table and VSD2's amendment; §11's candidates.
- **Owed, found on the way (Rev 3):** the System Map's haven row cites `typeclasses/corpse.py:424` and `:464`, and `grace_active` stands at `:428` on `main` since the food (`tools/due.py`); `AGENTS.md`'s typeclass table has `Drink` and not `WaterVessel`; `tools/due.py`'s and the visibility gate's BACKLOG entries close with the merge.
- **Testing:** every lock, task and line a note names is found where it is attributed (lesson 5); every line number written is read in the file; the catalogue loop.
- **In-game check:** none.
- **Commit:** `docs: close out the water vessels (VS-T6)`

---

## 9. Open questions

Each is a task's STOPP 0, not a lock missing from §2.

- **OQ-VS1** (VS-T1) — What reads a vessel besides the three commands: the webclient's panels, the activity report, `inventory`. Read at the branch's tip; the expectation is nothing, since `empty` pushes nothing because no panel shows what a vessel holds (`CmdEmpty`'s own comment, `commands/consumption_commands.py`). **Answered (VS-T1, 2026-12-24):** nothing reads what a vessel holds, as expected; `repair` reads `mendable`, a fourth command, and the bucket is refused by it.
- **OQ-VS2** (VS-T2) — The leather waterskin's description and the craft's lines, against the Tone Guide. **Answered (VS-T2, Adam, 2026-12-24):** *A pouch of tanned leather, folded over and stitched close, its neck bound shut with twine. Water carried in it tastes a little of the hide.* The craft's lines are the inherited ones.
- **OQ-VS3** (VS-T3) — `drink bucket`: `CmdDrink`'s own *You can't drink from …*, or a line of the bucket's that says to pour it into something one drinks from. And the bucket's description. **Answered (VS-T3, Adam, 2026-12-24):** a line of its own that said why and what to do instead; and the same evening the bucket was made drinkable at a price (VSD2, amended; VS-T3b): *You tip the leather bucket and drink. Most of it goes down your front. Pour it into something smaller and you would lose none.* The description: *Two pieces of leather stitched into a deep pail. One stick is bent round the mouth to hold it open, another lashed across it for a handle. Full, it drags at the arm.*
- **OQ-VS4** (VS-T4) — `pour`'s lines, to the one who pours and to the room; and whether a collapsed character can `refill` today, which §3 found unread. **Answered (VS-T4, Adam, 2026-12-24):** yes, a collapsed character refills, forages and drops, tried in a throwaway test: nothing above the command refuses. It is one of the commands BACKLOG *A collapsed body's instant commands* owns, so `refill` is left to that entry and `pour` is refused as `drink` and `empty` are. The lines say what ended the pour: *… until it is full.*, *The leather bucket runs dry.*, or both.
- **OQ-VS5** (VS-T5) — The tag's name, and the order on the box that places the two scrolls. *(Rev 2, 2026-12-24: one half is decided by Adam at the food's close — the tag takes the food to the box as well, `alpha-20261224` being tagged and not deployed. The food needs a backup and a `reload` and nothing more; the scrolls need the seed after it. Whether the two make one sitting, the order of their readings, and the tag's name are still this question's.)*

Carried from Water Design and not this slice's: VQ3–VQ5 and VQ7–VQ11, as that note has them. VQ6 was closed by slice 1 (SL4, SL5). VQ1 is closed for this slice by VSD3 and lives on in BACKLOG; VQ2 is closed by VSD4.

---

## 10. Handed on

1. **To decay's decomposition** (Decay Design §11, next in Adam's order): the leather waterskin and the leather bucket are leather items with `condition`, born before step 3's classes. When leather gets its class they take it; `REFILL_WEAR` and a class's clock then both write `condition`, and that decomposition says how the two meet. The gourd is in the same place.
2. **To Water Design's slice 3** (salt): VQ7 and VP5 read again beside Fishing Design Rev 6's 152 coast rooms. `pour` already refuses to mix kinds, and `kind_word` names a kind it has no entry for by its stored word.
3. **To the first water-using craft** (VP2): the bucket is its vessel, and `WaterVessel` is the class to ask for.
4. **To the barrel:** `pour` into and out of a vessel that stands in a room, which VSD6 leaves out; and VQ4's wilderness water, which stands as Water Design has it; the peninsula has its 51 springs since the large surfaces (`docs/PolishedWorld_Large_Surfaces_Decomposition.md`, Appendix F).

---

## 11. Lesson candidates

For the Lessons register at VS-T6, read against 1–869 first.

1. A test that loops until something is empty hangs when the code takes nothing, and takes the whole suite with it: the loop is bounded by what there was to take (VS-T3b).
2. The neighbours of a task are not only the modules that import what it changed. A census that walks the code reads every file, so any new line to a room, call or command is run against all of them before a patch leaves the sandbox (VS-T4; `tests/test_names_census.py`).
3. A patch is put in the download folder after its last test and not beside it: VS-T4's was put there first and had to be replaced (beside 2).
4. A step the decomposition writes for the game is typed as a player before it is handed on: `from leather, leather` is refused with two alike pieces carried, though the document had it (VS-T3; recurs, Food Decomposition §13, 14).
5. A price in the game is set beside what the player had without it: three draughts spilled was chosen because it makes a bucket exactly a gourd, and the test holds the comparison and not the number (VS-T3b).
6. A protocol that reads a state with `py` at every step is saying that the player cannot read it (VS-T4b).
7. `tools/due.py` paid for itself on its first slice: a backlog entry due at VS-T2, and a mutant of another slice moved at VS-T4b and mended in the same commit.
8. A command that waits for input from a file it was not given hangs without a word: a `grep` whose file name came from a command that failed stood for six minutes (VS-T1).

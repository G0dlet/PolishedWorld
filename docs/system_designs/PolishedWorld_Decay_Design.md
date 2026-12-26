# PolishedWorld — Decay Design Notes (everything ends unless it is cared for: one clock for every item, two counters and the open sky, decay on `condition`, classes of material, three kinds of care, the ledger's *idle*, one way out of the world)

> **Rev 7 · 2026-12-26** — one dated note in §11, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the fish's merge `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): Fishing's slice 1 no longer waits, and a fish is on the clock. No proposal changes.
> **Rev 6 · 2026-12-25** — three dated notes, docs only, in VS-T6a (`docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 6), with BACKLOG Rev 204 and README Rev 227: steps 1 and 2 of §11, the clock and the food, are on the box, since 2026-12-21 and 2026-12-25. The *Status* line says so too; it had stopped at step 1. No proposal changes.
> **Rev 5 · 2026-12-24** — **step 2 of §11 is built**, docs only, in FO-T14b, with BACKLOG Rev 199, Food Decomposition Rev 6 and README Rev 222, after the food's merge `39b8b11` (PR #54, tagged `alpha-20261224`, not deployed). Dated notes at §4's line on raw materials and food, at DKP5, DKP6, DKP13, DKP14 and DKP15, at §11, step 2, and at DKQ3, DKQ8, DKQ9 and DKQ14. No proposal is rewritten. Step 3 finds three things ready: `settle_carried`, `Room.sweep_expired` and the holder's term each take whatever has a record or an end.
> **Rev 4 · 2026-12-21** — step 2 of §11 is decomposed, docs only, with `docs/PolishedWorld_Food_Decomposition.md` Rev 1 (new), `docs/system_designs/PolishedWorld_Cooking_Design.md` Rev 5, `docs/system_designs/PolishedWorld_Storage_Design.md` Rev 5, BACKLOG Rev 197, roadmap Rev 139, README Rev 217 and `docs/system_designs/HANDOFF.md` Rev 64. No proposal is rewritten; two dated notes are added, at §11 and at DKQ3. One thing it found belongs here: a record freezes its place until the thing itself moves, and what is carried does not move when its carrier walks, so a carried thing reads the sheltered counter by a holder's term of its own (its FOD2). DKP14's pointer for *no numbers*, `docs/PolishedWorld_Tone_Guide.md:134`, is the checklist's line `:153` today; the pointer is left as written.
> **Rev 3 · 2026-12-20** — step 1 of §11 is built, docs only, in DK-T5b (`docs/PolishedWorld_Decay_Clock_Decomposition.md` Rev 3), with BACKLOG Rev 195 and README Rev 213. No proposal is rewritten; four dated notes are added — at the status, at §4's corpse, at §11's step 1 and at DKQ10. The clock is merged into `main` as `ccefc03` (PR #52) and tagged `alpha-20261220-2`, not deployed; the roe deer's RD-T4 takes it to the box. BACKLOG *⚠️ Decay time can run backwards when the weather turns* is DONE.
> **Rev 2 · 2026-12-20** — step 1 of §11 is decomposed, docs only, with `docs/PolishedWorld_Decay_Clock_Decomposition.md` Rev 1 (new), roadmap Rev 134, BACKLOG Rev 193, README Rev 210 and `docs/system_designs/HANDOFF.md` Rev 59. No proposal is rewritten; four dated notes are added — at the status, at §11, at DKQ3 and at DKQ10. The decomposition takes the clock and the corpse (its DKD1) and reads this note's §4 again against `main` at `eeab16d` (its §3). Two things it found belong here: DKP4's counters are kept at rates frozen at the last stamp, so a season takes effect at the next wake of the weather script (its DKD2); and DKP5's factor for the open sky, taken now, would put the death contract's floor at 48 hours, under the owner's grace of 72 (its DKD4).
> **Rev 1 · 2026-12-19** — first version, docs only, with roadmap Rev 126, BACKLOG Rev 186, README Rev 202 and the series handoff `docs/system_designs/HANDOFF.md` Rev 51. Written from a design chat, the twenty-fourth note in the one-system series and, like Biome Fragments, written outside the method, one STOPP per reply. It began as the design pass BACKLOG *More forest species: the deer, the boar, the badger* asks for: Adam asked for as many species as the forest could hold, plants and fungi with the animals, and the reading found that the list was not what held them back. A raw material is not added because nothing consumes it, and nothing that consumes it is written because the material is not there. Adam's answer (2026-12-19): the sink that already belongs to the world is that everything rots or weathers away unless it is cared for. Each choice below is his, taken as recommended; the numbers are starting values and stand as open questions (§12). Code was read at `main` `997dec6`; nothing is built.
> **Canonical:** `docs/system_designs/PolishedWorld_Decay_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one rule and the mechanism under it, before its decomposition).
**Home:** `docs/BACKLOG.md`, *Decay for an item that lies* — its trigger, *the design of weather on items*, is this note. *Food spoilage* owns the clock for food and *⚠️ Decay time can run backwards when the weather turns* the fault the clock must not copy; both are annotated (Rev 186). No entry is added.
**When to read:** when *Food spoilage* or *Decay for an item that lies* is decomposed; before any harvest template or `RESOURCES` row names a part or a node whose use is not built (DKP1, DKP2); when Cooking's index (CP8), Storage's place factor (DP1–DP3) or Rendering's leather dressing (ZP7) is decomposed; when the forest's species are designed (the parts a body may give, §8); when the queue's *tool care: sharpening, whetstones & grinding*, *resin, pitch & glue* or *oils & pressing* is designed (§7).
**Status:** designed, not decomposed, nothing built. Its build comes after `feature/large-surfaces` is merged. *(Rev 2, 2026-12-20: step 1 of §11 is decomposed — `docs/PolishedWorld_Decay_Clock_Decomposition.md` — and not built; steps 2 to 4 are not decomposed. `feature/large-surfaces` is merged, `623268e`.)* *(Rev 3, 2026-12-20: step 1 is built — merged into `main` as `ccefc03` (PR #52) and tagged `alpha-20261220-2`, not deployed; steps 2 to 4 are not decomposed.)* *(Rev 6, 2026-12-25: step 1 was deployed on 2026-12-21, inside `alpha-20261221`; step 2, the food, is built and was deployed on 2026-12-25, inside `alpha-20261225`; steps 3 and 4 are not decomposed.)*

---

## 1. The sentence

Nothing in the world lasts unless someone looks after it, and looking after it is work that uses something up.

## 2. What this note does not repeat

Food's clock, the places things are kept and the fat chain are designed. This note points at them and owns what they leave open.

| Question | Where it stands | State |
|---|---|---|
| A clock that never runs backwards (one global index) | Cooking CP8, CG7 (`docs/system_designs/PolishedWorld_Cooking_Design.md:192`, `:75`) | proposal |
| Food in three stages, read in words | Cooking CP7, CG1 (`:180`, `:69`) | proposal |
| A logged-out character's belongings do not age | Cooking CG2, CP9 (`:70`, `:194`); Storage DP16 (`docs/system_designs/PolishedWorld_Storage_Design.md:194`) | proposal — **decided here** (DKP6) |
| Food left in the world ages while its owner is away | Cooking CG2; Storage DP16 | proposal — **decided here** (DKP6) |
| The place factor, room × container × holder | Storage DP1–DP3 (`:120`–`:124`) | proposal — a row and a term are added (DKP5, DKP11) |
| Drying, smoking and salting as recipes | Cooking CP11–CP13 (`:204`–`:208`) | proposal |
| Fat spoils on the index and tallow keeps | Rendering ZG2, ZG4, ZP4 (`docs/system_designs/PolishedWorld_Rendering_Design.md:76`, `:142`) | proposal |
| Wear by use, on `condition` | `typeclasses/durable.py:41`, `world/gear.py`, `world/garment_wear.py:49` | built |
| An item that only lies | BACKLOG *Decay for an item that lies* | open, no design until this note |

## 3. Goals

- **DKG1 — Everything ends.** Nothing in the world lasts without care. Currency is the exception: gold does not weather away (`docs/PolishedWorld_Economic_Philosophy.md:94`).
- **DKG2 — Care is a craft.** What holds decay back is a recipe or an act that uses something up. This is Cooking CG4 (`:72`), carried from food to every item.
- **DKG3 — An end is not a use.** Decay removes what nobody wants; it makes nothing wanted. Rendering's lesson stands: a product with no consumer that matters is not made, however complete its chain (`docs/system_designs/PolishedWorld_Rendering_Design.md:35`).
- **DKG4 — One clock, nothing ticks, never backwards.** Cooking CG7 and Storage DG5 (`docs/system_designs/PolishedWorld_Storage_Design.md:80`), for every item.
- **DKG5 — Nobody is called.** A store that rots says nothing to an owner who is elsewhere: *upkeep that calls* is a tone breaker (`docs/PolishedWorld_Tone_Guide.md:128`). The Tone Guide names the answer as comfort: *mending worn leather, oiling a blade* (`:29`).

## 4. What the code has

- **`condition`, 0–100,** on everything that inherits `DurableObject` (`typeclasses/durable.py:41`): `apply_wear` takes from it (`:49`), `repair` gives back, and a class may refuse mending (`mendable`, `:47`).
- **Two triggers of wear:** use, and a garment being worn (`world/garment_wear.py`). A garment worn indoors wears at the *protected* rate, which is 0 (`:50`).
- **A raw material and a food have no clock at all.** `berries` and `rabbit_meat` keep forever (BACKLOG *Food spoilage*). *(Rev 5, 2026-12-24: food has one, FO-T2; a raw material still has none.)*
- **The corpse's clock** multiplies the whole span since death by the modifier as it is now (`typeclasses/corpse.py:134–143`), with summer ×2, winter ×0.5, rain ×1.5, snow ×0.5 (`:59–60`) and cold storage ×0.25 (`:114`). It can run backwards (BACKLOG *⚠️ Decay time can run backwards*). *(Rev 3, 2026-12-20: no longer. The corpse reads `world/decay.py` — the two counters on `WeatherScript` and a record, `db.decay`, with its place frozen in it — and the tables and the cellar's 0.25 live there (`SEASON_RATES`, `WEATHER_RATES`, `world/decay.py:76–77`); the open sky's factor is not taken (Decay Clock DKD4). Built by DK-T1–DK-T3; the line numbers above are `997dec6`'s.)*
- **The weather** is one global state, rolled every 1800 real seconds (`typeclasses/scripts.py:114`, `server/conf/settings.py:104`), uniformly among the states the season allows (`world/weather.py:28`, `:58`). A room knows whether it is indoors (`is_indoor`, `world/thermal.py:68`).
- **A floor only gathers.** Since DL1 a crumbled body leaves what it held, and nothing ends an item that lies (`docs/PolishedWorld_SourceSink_Ledger.md:195`).

## 5. The rule

**DKP1 — The rule, and when it takes effect.** Pillar 1 is written in four places with one meaning: an item needs a source and a sink (`AGENTS.md:168`); a part is not an item until something consumes it, and enters no template before its sink (Creature Harvesting HTG2, HTP3, `docs/system_designs/PolishedWorld_Creature_Harvesting_Design.md:70`, `:173`); every link ships with a consumer that bites (Rendering ZG1, `:75`); and a source with no sink is an *orphan*, *inflation / dead-end clutter* (`docs/PolishedWorld_SourceSink_Ledger.md:21`). The ledger names two harms, heaping and clutter, and Rendering a third, a thing nobody wants. Decay answers the first two and not the third (DKG3).

HTP3's new wording: *a part may enter a template when something consumes it, or when it perishes of itself and stands as idle in the ledger (DKP2).* The same reading applies to a node in `RESOURCES`.

**The new wording takes effect in the commit that builds the clock for the part's class of material, not before.** `AGENTS.md`, HTP3 and the docstring of `world/room_resources.py` (on `feature/large-surfaces`) are not changed by this note. Until the clock is built nothing perishes, and a relaxed rule would let real orphans onto a floor that already only gathers.

**DKP2 — *Idle*, a fourth word in the ledger.** Beside *orphan*, `[SINK BLOCKED]` and *fountain*: an item with a source and an end by decay, and no use yet, is **idle**. It is not a bug against pillar 1; it stands on a list of its own, as a debt. Only the short-lived classes may be idle — A to C of DKP9, a life of one game year or less (DKQ13). The registry has no orphan today (`orphan_materials()`, `world/material_registry.py:582`); two materials have no sink, `tusk` (`:226`) and `feather` (`:232`), both DATA. A feather may be idle. A tusk lasts too long and waits for its carver.

## 6. The clock

**DKP3 — One clock for every item.** An item that is not food reads the index Cooking CP8 proposes for food: the effective hours it had used, plus the index's growth since its anchor, times its place factor. No second mechanism is built.

**DKP4 — Two counters on the one script.** *Sheltered* grows by the season's factor; *exposed* grows by season × weather. An item reads the counter of the room it lies in (`is_indoor`), and a change of counter is an event that advances the anchor first (Storage DP2, `:122`). Rain no longer reaches food in a house. **This amends Cooking CP8,** which proposes one counter; CP8 is a proposal, and Cooking takes a pointer when it is next revised.

**DKP5 — The open sky, ×2.** With the corpse's constants and the uniform roll, a game year averages 1.19 on the sheltered counter and 1.31 on the exposed one: ten percent faster outdoors, and slower outdoors than indoors in snow. Proposed: Storage DP1's room factor gains a row — under the open sky 2, indoors 1, cellar 0.25. With it a year averages 2.2 times faster outdoors: 2.3 in summer, 1.7 in winter (§10). *(Rev 5, 2026-12-24: still not built: step 2 left it to step 3, DKQ3.)*

**DKP6 — Stone does not rot; the world does (decided).** Adam, 2026-12-19: what a logged-out character carries does not age, since the character and what it carries are a statue; a chest stays in the world, so what is in it ages while its owner is away. These are Cooking CG2 and CP9 and Storage DP16, for every item. At log-out everything carried advances its anchor and takes holder factor 0; at log-in it is anchored again at the current index. *(Rev 5, 2026-12-24: built for everything that has a record, FO-T3; today that is food and corpses.)*

**DKP7 — Where `condition` exists, decay writes to it.** A sword that lies loses `condition` through `apply_wear`, in whole points, with the fraction kept between readings. The player reads one number, and `repair` is the care. The life of its class (DKP9) is the span from 100 to 0. At 0 the item is broken, not gone: it lies broken for a further quarter of that life, mendable, and then it ends (DKQ5). **Where `condition` does not exist,** the item reads in three stages over its life, as Cooking CP7's food does, and then ends.

**DKP8 — A worn garment is on the index too.** `garment_wear` gives a garment worn indoors no wear at all, so a garment worn in a house would never age while the same garment in a chest did. The index's part is small beside use: 0.12 points to a wear tick outdoors for a class D item, where the tick takes 2 (§10).

## 7. Classes, and care

**DKP9 — Seven classes by life.** The life is for an item lying loose in an indoor room in spring or autumn. A game month is seven real days and a game year ninety-one.

| Class | From the registry and the designs | Life | Indoors, real days | Outdoors, real days |
|---|---|---|---|---|
| A fresh | raw meat, fish, berries | Cooking CP7's table, one to three game days | — | — |
| B green | `raw_hide`, fat, fresh herbs, `sinew` | 1 game week | 1.5 | 0.7 |
| C soft | `fiber`, `straw`, `feather`, `fur`, `twine`, `bandage`, `oak_bark` | 1 game year | 76 | 35 |
| D worked organic | `wood`, `stick`, `leather`, `cloth`, `gourd`, garments, bows | 3 game years | 229 | 104 |
| E hard organic | `bone`, `tusk`, horn, tooth | 6 game years | 458 | 208 |
| F metal | iron, steel, copper, tin | 12 game years | 916 | 416 |
| G mineral | `stone`, `flint`, `clay`, `sand`, `ochre`, ore | 50 game years | 3816 | 1731 |

The days are a year's average (§10); a cellar multiplies the indoor span by four. Two anchors hold the table: Cooking CQ2's leaning for class A, with its rule that nothing rots between two players who log in on different days (`docs/system_designs/PolishedWorld_Cooking_Design.md:309`); and *Arms of Legend*'s armour in storage, AP × 10 weeks between repairs for AP 1–2 (`docs/reference/arms_of_legend.md:1450`, *Protected Wear* `:1473`). The book is harder than class D — about twenty game weeks against three game years — and measures the time to a first repair, not to ruin; taking it whole would end a leather garment in a chest in five real weeks. Classes B to G are this note's starting values and rest on nothing else (DKQ1, DKQ2).

**DKP10 — Three kinds of care.**

| Kind | What it does | Mechanism | State |
|---|---|---|---|
| **Prepare** | makes a new item of a longer-lived class | a recipe (Cooking CG4) | the pattern is designed |
| **Mend** | gives `condition` back | `repair` (`commands/repair_commands.py`) | built |
| **Dress** | halves the pace while the dressing lasts | a fourth term beside room, container and holder (DKP11) | new |

A hide dried on Cooking's rack (CP11) is class C and can still be tanned; a tanned hide is leather, class D, and that recipe is shipped. `repair` is already data-driven: an item names its own materials and tool, and falls back to cloth, twine and a needle (`:35`, `:122`), so a weapon or a tool needs data, not code.

**DKP11 — A dressing is a budget of hours, and it halves.** Dressing an item gives it a budget of effective hours — proposed three game months (DKQ4) — spent at the pace the item ages; while it lasts, every hour counts half. It never stops the clock (Storage DG1, `:76`): a pot of tallow that gave a thing endless life would end the demand for the next one. This note owns the mechanism and no recipe. Rendering ZP7's leather dressing (`:157`) moves a garment's wear level and stands beside it.

**DKP12 — What care uses up.** Each recipe stays in its own note.

| Material | Care | Owner |
|---|---|---|
| `stick`, `twine` | the drying rack | Cooking CP11 |
| wood | smoking | Cooking CP12 |
| salt | salting meat and hide | Water VP5, a salt pan at a brine spring (`docs/system_designs/PolishedWorld_Water_Design.md:172`) |
| `oak_bark` | tanning | BACKLOG *Tanning upgrade* |
| fat → tallow | dressing leather | Rendering ZP7 |
| fat or oil | dressing iron | the queue's *oils & pressing* |
| resin → tar | dressing wood and rope | the queue's *resin, pitch & glue* |
| beeswax | dressing cloth; sealing a jar | Storage DP7 |
| `cloth`, `twine` | mending a garment | built |
| stone | a whetstone | the queue's *tool care: sharpening, whetstones & grinding* |

## 8. The end

**DKP13 — One way out.**

1. Everything that decays has a `crumble()`, and the room's sweep widens from corpses (`typeclasses/rooms.py:595`) to whatever is past its end, as *Food spoilage* (3) asks. `Corpse.crumble()` (`typeclasses/corpse.py:176`) is the shape. *(Rev 5, 2026-12-24: built, FO-T6: `Room.sweep_expired` takes what has `is_expired` and `crumble()` — corpses, food and a fire's cold ash.)*
2. An item is read at three moments: a player enters its room, someone looks at it or into its container, or it is moved. Between them nothing happens.
3. A container that ends leaves what it held where it stood, as the body does (DL1).
4. Coin is never deleted (BACKLOG *⚠️ `CoinPile` vs the corpse's atomic content delete*).
5. Nothing is left behind: no heap of rust, no mould (DKQ7).
6. What is fixed in place is outside: nodes, work stations, a house's parts, creatures and characters. A house's decay is Housing's.
7. Every end writes a `crumble` line (`world/activity_log.py:70`) with the class and the place, so the sink can be measured.

**What this opens for the forest.** With the clock built, the parts of a body that are short-lived may enter a template before their use: fat (class B), fur and feather (class C). Antler, tusk, tooth and claw (class E) still wait for a recipe. Fat, oak bark and beeswax are used up by care itself (DKP12), so they have a use the day the care is built. Meat, `raw_hide` and `bone` have uses today and wait for nothing.

## 9. The text

**DKP14 — Read in words; told the cause once.**

- **Without `condition`:** three stages per class, one sentence, no numbers (`docs/PolishedWorld_Tone_Guide.md:134`). Proposed words: B *fresh / turning / rank*; C *sound / musty / mouldering*; D *sound / weathered / rotten through*; E *clean / weathered / crumbling*. Class G shows none.
- **With `condition`:** the shipped line stays (`typeclasses/durable.py:88`). It shows a percentage, which the Tone Guide keeps out of prose; the code calls the line's bands locked (`:83`). Not reopened here (DKQ6).
- **The cause, once.** When decay takes an item across a threshold, whoever holds it is told why at the next reading, as a garment's wearer is today (`world/garment_wear.py:60`): *Rust has crept along the edge of your iron knife where it lay.* — *The leather of your boots has dried and begun to crack.* — *The raw hide in your pack has turned; it will not keep much longer.*
- **Dressed or not, in words:** *freshly greased*, *the grease is wearing thin*, or nothing.
- **A container remembers what it lost** and says so once, to whoever opens it: *Something has rotted away here: two raw hides.* (DKQ8).
- **A room is told nothing of what someone carries.** Decay in a pack is said to its bearer alone. *(Rev 5, 2026-12-24: built so for food, FO-T6: the bearer alone is told, once for each stage; a sweep gives the room one line for all its food.)*

**DKP15 — A known hole.** The trade moves an offered object by assigning its location, with no move hook (`world/barter.py:719`). An item that changes hands so is not advanced first, and the span since its last reading is counted at its new place's pace. Both parties are logged in, so the error is small (DKQ9). *(Rev 5, 2026-12-24: for food the hole is closed by the place and not by the trade: both packs read the sheltered counter at factor 1, so the frozen record is already right, and the assignment is left as it is (FO-T2, OQ-FO3). It is still open for a thing whose factor differs between two holders.)*

## 10. Measured

In Claude's cloud sandbox, a model in plain Python outside Evennia, with the corpse's constants. It shows that the arithmetic holds; it is no code of the game's.

| Trial | Result |
|---|---|
| 100 raw hours of summer rain, then clear | the corpse's formula reads 300, then 200; the index stays at 300 |
| 4000 steps of random weather, read often or once | the same age (9810.5) and the same `condition` (29) |
| A rainy summer month, 672 raw hours, before the sky's factor | outdoors 2016, indoors 1344, cellar 336, statue 0 |
| Carried 20 hours, a statue for 1000, carried 20 | the age is 40 |
| A dressing read in 5000 small steps or one | the same age |

The year's averages, from `world/weather.py:28` and `world/gametime_utils.py:56`: spring and summer weather 7/6, autumn 1, winter 5/6; sheltered 15.5 / 13 = 1.192; exposed 1.314. A class D item indoors: 229 real days bare, 458 kept dressed, at 5.2 dressings a game year; six leather pieces kept dressed use 31 tallow a game year, 2.4 a real week for one player, and a little over twice that outdoors. What a body gives in fat is Rendering's, so whether that is much is not known (DKQ12).

## 11. Order

1. **The clock.** The two counters on `WeatherScript`, the shared module BACKLOG *Food spoilage* (1) asks for (`world/decay.py`), and the corpse moved onto it, which closes *⚠️ Decay time can run backwards* (Cooking CQ9; Storage DQ7). *(Rev 3, 2026-12-20: **shipped** — DK-T1–DK-T3, merged into `main` as `ccefc03` (PR #52) and tagged `alpha-20261220-2`, not deployed; the BACKLOG entry is DONE.)* *(Rev 6, 2026-12-25: the decay clock is on the box since 2026-12-21, inside `alpha-20261221`.)*
2. **Food.** *Food spoilage* (1)–(3) with Storage's slice 0, the place factor, and the sky's row. *(Rev 4, 2026-12-21: **decomposed** — `docs/PolishedWorld_Food_Decomposition.md`, FOD1–FOD8 and FO-T1–FO-T14 on `feature/food`, not started. It takes the place factor's holder term, the statue's 0 among it (DKP6), and not the sky's row, which it hands on to step 3 with the death contract's two numbers. `settle_carried` and the widened sweep take whatever has a record or an end, so step 3's classes join them unwritten.)* *(Rev 5, 2026-12-24: **shipped** — FO-T1 to FO-T12, merged into `main` as `39b8b11` (PR #54) and tagged `alpha-20261224`, not deployed. It brought a third counter, `drying`, on the same script, and found that a container which is moved settles nothing it holds unless it is told to; `Container.at_post_move` does it now, FO-T7b.)* *(Rev 6, 2026-12-25: the food is on the box since 2026-12-25, inside `alpha-20261225`.)*
3. **Everything else.** The classes, decay on `condition`, the widened sweep, and the hide dried on the rack. The new wording of HTP3, `AGENTS.md` and the ledger's *idle* land here, class by class.
4. **Dressing,** with Rendering's tallow.

None of it starts before `feature/large-surfaces` is merged. The forest's species follow step 3.

*(Rev 2, 2026-12-20: step 1 is decomposed by itself, `docs/PolishedWorld_Decay_Clock_Decomposition.md`. Step 2 is larger than its line here: BACKLOG *Food spoilage* binds (1)–(3) to a recipe from (4), and Cooking §16 lists that as its slice 1 — the fire, `cook` and the drying rack beside the clock — so it is decomposed apart, after step 1, and Fishing's slice 1 waits for it.)* *(Rev 7, 2026-12-26: it waits no longer. A fish is a `Food` with the clock's record, started at the catch with no hours used, a quarter of its fresh span or half of it, by how hard the catch was on it (Fishing Decomposition FI-T8, FI-T16). The clock itself was not changed.)*

**Performance and many players.** Reading is O(1) and nothing ticks per item (DKG4). The sweep walks one room's contents at a puppeted arrival, as it does for corpses; `crumble()` is the one writer, and it re-checks `pk` and location before it acts, so two arrivals in one moment end a thing once. The reactor is single-threaded, so `apply_wear`'s read-and-write cannot interleave (`typeclasses/durable.py:49`).

## 12. Open questions

- **DKQ1** — Raw hide's life. *Leaning: one game week. In a pack it ages only while its bearer is logged in — 42 real hours of play in spring, 21 in summer — and in a chest it lasts a real day and a half, which drying answers. Adam and Claude both hold this the least certain number; tuned when there are players to measure.*
- **DKQ2** — The lives of classes B to G. *Leaning: as tabled.*
- **DKQ3** — The sky's factor. *Leaning: 2.* *(Rev 2, 2026-12-20: not taken with step 1. With the corpse's tables the fastest rate is 3.0 and a player's body is promised 96 hours; at ×2 under the open sky the floor is 48, below the owner's grace of 72. The food's decomposition takes this question with those two numbers — Decay Clock Decomposition DKD4.)* *(Rev 4, 2026-12-21: not taken with step 2 either. It is the corpse's question and not the food's — the floor of 48 hours under a grace of 72 is a player's body's — so the food's decomposition leaves it to step 3, Food Decomposition FOD1 and §12, point 4.)* *(Rev 5, 2026-12-24: built without it, as said.)*
- **DKQ4** — A dressing's span and what it does. *Leaning: three game months, half pace.*
- **DKQ5** — How long a broken thing lies. *Leaning: a quarter of its class's life.*
- **DKQ6** — The condition line shows a number, against the Tone Guide. *Open; the line is shipped and its bands are called locked.*
- **DKQ7** — A residue (compost, scrap) as a later source for the fields. *Leaning: none — every residue is a new item that needs an end of its own.*
- **DKQ8** — How much a container remembers of what it lost. *Leaning: a short list, cleared when it is shown.* *(Rev 5, 2026-12-24: not taken with step 2. Food in a container that nobody opens ages there and ends at its own next reading; pinned by a test, Food Decomposition OQ-FO6.)*
- **DKQ9** — The trade's assignment (DKP15). *Leaning: advance both sides' offered items when a trade is finished.* *(Rev 5, 2026-12-24: answered for food: left, DKP15's note.)*
- **DKQ10** — Does the corpse move onto the index in the clock's own change? *Leaning: yes (§11, step 1); it is Cooking CQ9 and Storage DQ7.* *(Rev 2, 2026-12-20: decided, yes — Decay Clock Decomposition DKD1, DKD5; a body from before the clock is adopted at its first reading.)* *(Rev 3, 2026-12-20: built so — DK-T3, `efd3897`; DK-T4's protocol adopted a body from before the clock at home at the old code's own reading, with no step on the database.)*
- **DKQ11** — Where an item's class lives: a field in the registry, or an attribute of the prototype. *Open.*
- **DKQ12** — Is 2.4 tallow a real week, for six dressed pieces, much or little? *Open until Rendering's yields are set.*
- **DKQ13** — The limit for *idle*. *Leaning: classes A to C.*
- **DKQ14** — What an item carried by a logged-in character reads. *Leaning: the sheltered counter at factor 1, the pack being a container.* *(Rev 5, 2026-12-24: built so, for a character with a player and for a creature that carries, FO-T1.)*

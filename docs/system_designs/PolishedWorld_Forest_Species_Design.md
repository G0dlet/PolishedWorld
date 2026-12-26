# PolishedWorld — Forest Species Design Notes (the forest's animals, plants and fungi in the order of what holds each one back: the roe deer, three plants that feed, the wood pigeon and the first arrow, the oak and its bark, and six waves that wait)

> **Rev 5 · 2026-12-26** — two dated notes, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): `shore` is a key now (FAQ16), and the earthworm has its use (Appendix A). No decision is rewritten.
> **Rev 4 · 2026-12-25** — a dated note at FAQ16, docs only, with `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 1 (new), Biome Fragments Design Rev 7, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230: the coast is a biome key of its own, `shore`, so an animal of the coast is a row under it (Coast Design SH1, SH4). No decision is rewritten.
> **Rev 3 · 2026-12-21** — **wave 1a, the roe deer, is built and on the box**, docs only, in the commit that closes it (`docs/PolishedWorld_Roe_Deer_Decomposition.md` Rev 3, RD-T5), with BACKLOG Rev 196, roadmap Rev 138, `docs/system_designs/HANDOFF.md` Rev 63 and README Rev 216: merged as `f8f6c30` (PR #53), tagged `alpha-20261221` and deployed on `pw-alpha`. No decision is rewritten; the status line and one dated note at the end of §5 say what the build found against FA5–FA8 and §10.
> **Rev 2 · 2026-12-20** — wave 1a, the roe deer, is decomposed, docs only, with `docs/PolishedWorld_Roe_Deer_Decomposition.md` Rev 1 (new), roadmap Rev 135, BACKLOG Rev 194, README Rev 211 and `docs/system_designs/HANDOFF.md` Rev 60. No decision is rewritten; three dated notes are added — at the status, at the end of §5 and at §10. The decomposition reads FA5–FA8 again against `main` at `d603e65` (its §3) and runs FA8's row through the generator once more (its §4): the same 36 rooms. Three things it found belong here: the two warrens the row takes are named; a row passes every test today with no prototype behind it; and on a database that holds the rooms, the rabbits of those two warrens stay until they are hunted (its RDD3, RDD4).
> **Rev 1 · 2026-12-20** — first version, docs only, with roadmap Rev 131, BACKLOG Rev 190, README Rev 207 and the series handoff `docs/system_designs/HANDOFF.md` Rev 56. Written from a design chat, the twenty-fifth note in the one-system series and, like Decay, written outside the method, one STOPP per reply. It is the design pass BACKLOG *More forest species: the deer, the boar, the badger* asks for, begun on 2026-12-19, when it became the Decay note instead. Adam asked then for as many species as the forest could hold, plants and fungi with the animals, and for the note to be ordered by what blocks each species rather than by kind of species. Each choice below is his, taken as recommended on 2026-12-20; where he said more than yes, the note says so. Code read at `main` `7b1870b`. Nothing is built.
> **Canonical:** `docs/system_designs/PolishedWorld_Forest_Species_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (a list of species with their numbers, before any of them is decomposed).
**Home:** `docs/BACKLOG.md`, *More forest species: the deer, the boar, the badger* — annotated (Rev 190). *Arrows: a feather, a bird, a fletcher*, *Tanning upgrade — bark and water as `LeatherRecipe` inputs* and *A dangerous animal as quarry* are annotated with it. No entry is added.
**When to read:** when a species is decomposed, the roe deer first; before a row is added to `CREATURES` or `RESOURCES` in `world/room_resources.py`; when the Decay note's clock is built (§8's third wave opens with it); when a node gets a season, a creature a third temper, or a row a sub-habitat (§8); when the bow's ammunition or the tanning recipe is taken up (§7).
**Status:** designed, not decomposed, nothing built. Every number is a starting value (FA3). *(Rev 2, 2026-12-20: wave 1a, the roe deer, is decomposed — `docs/PolishedWorld_Roe_Deer_Decomposition.md` — and not built; waves 1b to 8 are not decomposed.)* *(Rev 3, 2026-12-21: wave 1a is built, merged as `f8f6c30` and deployed on `pw-alpha` in `alpha-20261221` (Roe Deer Decomposition, DONE); waves 1b to 8 are not decomposed.)*

---

## 1. The sentence

A species enters the forest when what holds it back is gone, and this note sorts the forest by what that is: nothing, a new item of food, one recipe, the clock, a temper, a place, a season, a skill, or a word in the registry.

## 2. What this note does not repeat

- **The rule that lets a part in.** Decay DKP1 and DKP2 (`docs/system_designs/PolishedWorld_Decay_Design.md`): a part or a node needs a use, or, once the clock for its class is built, an end by decay and a place on the ledger's *idle* list. Its classes by life are DKP9.
- **What a species is.** BACKLOG *A second species worth fighting*: a prototype with `con`, `evade` and `combat_actions`, a temper, a harvest template whose parts have sources and sinks, a range, and its text.
- **How a body is taken apart.** `docs/system_designs/PolishedWorld_Creature_Harvesting_Design.md` (HT).
- **How a generated room gets a node or a creature.** Large Surfaces Decomposition LSD14 and LSD15, and the docstring of `world/room_resources.py`.
- **Herbs, identification and the flux.** `docs/system_designs/PolishedWorld_Foraging_Design.md`: *few herbs, each with a different job* (RP4, `:165`).
- **Seasons for what grows.** `docs/system_designs/PolishedWorld_Forest_Design.md` and Farming's growing index.
- **The bow and its arrow.** `docs/system_designs/PolishedWorld_Projectile_Design.md` RWP22, and BACKLOG *Arrows: a feather, a bird, a fletcher*.

## 3. What the code has

Read at `main` `7b1870b`.

- **Two creatures.** `rabbit` (`world/prototypes.py:480`) and `wolf` (`:526`), and a harvest template for each with the same three parts, meat, hide and bone, at a yield of SIZ over 2, 3 and 4 (`world/harvest_templates.py:66`, `compute_yield` at `:172`, never less than one).
- **A temper is yes or no.** `temper` is a boolean, false by default (`typeclasses/creatures.py:133`). A creature without one that is attacked leaves the room after a wait of its own Initiative, and each attacker has a free exchange as it goes (`world/creature_turn.py:13`; `world/fight.py:2860`). One with a temper chooses prey, warns and attacks. There is no creature that only defends itself, and no herd or pack.
- **`hunt` reads one number.** It refuses a creature with a temper (`commands/hunting_commands.py:126`) and otherwise rolls Hunting against the creature's `flee_skill` in one opposed test (`:165`), with thirty real seconds between attempts (`:31`). `flee_skill` is 30 unless a prototype says otherwise (`typeclasses/creatures.py:110`). It reads no SIZ, no Evade and no Combat Actions.
- **Only a character is prey.** `is_prey` is false for everything else (`typeclasses/objects.py:86`), so a wolf does not hunt a deer.
- **A `CREATURES` row** is (prototype, block's side, count, wait, range) under a biome key, and only `forest` has rows (`world/room_resources.py:79`). A room holds one row at most, the rows are tried in order, and the rarer row stands first (`:65`). A row cannot ask for a coast, a river or a height.
- **A `RESOURCES` row** is (node prototype, block's side) (`:42`). The docstring says each prototype is one of the nine node prototypes, so that every source has its sinks already.
- **The spawn script** ticks every 300 real seconds and fills one creature per species per room per tick (`server/conf/settings.py:115`); a room's `spawn_wait` makes it wait that long first.
- **A node has one yield and no season.** `yield_prototype` is one prototype (`typeclasses/resources.py:47`), a node may require a tool (`:50`), and a node regrows at one pace all year (Forest Design §6, U1).
- **Food has one number.** Berries are a `Food` prototype with `restore_amount` 10, eaten (`world/prototypes.py:94`); raw meat has 15.
- **The room's text is seasonal and names species already.** Wild garlic and young nettle tops in spring, bilberries in summer, hazelnut shells, windfall apples and the smell of mushrooms in autumn (`world/room_fragments.py:214`, `:227`, `:253`, `:263`, `:266`, `:274`). It names oak eleven times, and neither pine nor spruce.
- **Materials that wait.** `oak_bark` (`world/material_registry.py:114`), `fur` (`:203`) and `feather` (`:232`) are DATA; `feather` and `tusk` (`:226`) have no sink. `tinder`, `resin`, `beeswax`, `tallow` and `ink` are in the list of words not ratified (`:489`–`:491`). A `fur_cloak` prototype exists (`world/prototypes.py:662`).
- **The bow has nothing to shoot.** Its row names the ammunition kind `"arrow"` (`world/gear.py:290`), and `AMMUNITION` holds the clay bullet alone, with `spent=True` (`:332`). `BowRecipe` makes the bow (`world/recipes.py:643`).
- **Leather** is two raw hides and no bark (`LeatherRecipe`, `world/recipes.py:218`).

## 4. The order

**FA1 — Sorted by what holds a species back.** The note's waves are not kinds of species and not a build order. A wave opens when its blocker is built, whenever that is (Adam, 2026-12-19).

**FA2 — What a species has before it is written out in full.** A job no other species in the note does, a source, a sink, a class of material from Decay DKP9 for each thing it gives, and its numbers. Waves 1a, 1b and 2 are written so. Waves 3 to 8 have one row to a species and no numbers.

**FA3 — Every number is a starting value.** Adam, 2026-12-20: all of it will need rebalancing later, the creature's row as much as its skills. The numbers below were run in the sandbox (§10) so that the first build starts somewhere reasoned, and for no more than that.

**FA4 — Sources.** Legend's books are OGL and are cited by page. *Forest Generator Handbook*, *The Forager's Handbook* and *Ultimate Wilderness* were read for ideas only: no sentence and no invented name from them is in the repository (Adam, 2026-12-19). The place is the peninsula's temperate broadleaf forest, the key `forest`.

## 5. Wave 1a — nothing holds it back: the roe deer

**FA5 — The roe deer's numbers are the project's own.** *Monsters of Legend*'s deer (p. 109) is a stag of SIZ 3D6+12, and a hind 3D6+9; a roe deer is a third of that.

| Field | Value | From |
|---|---|---|
| `prototype_key`, key, alias | `roe_deer`, *roe deer*, *deer* | — |
| `siz` | 8 | the project's own |
| `con` | 11 | the book's deer, CON 3D6 |
| `natural_ap` | 1 | the book's deer |
| `evade` | 70 | the book's deer |
| `combat_actions` | 3 | the book's deer |
| `strike_rank` | 13 | the book's deer |
| `temper` | none | it flees |

That gives 10 General Hit Points, a Critical Wound rating of 5 and Resilience 43 (`world/creature_wounds.py:219`, `:233`, `:247`).

**FA6 — `flee_skill` 50, and the deer is hunted, not fought.** On the sim's model a club does not bring a deer down (§10): it has left before a second blow. Its Evade and Combat Actions move that by a few points at most. What decides the deer is `hunt`, which reads `flee_skill` alone. At the default 30 a deer is exactly as easy as a rabbit and gives twice of everything. At 50 a hunter of 30 gets about a rabbit's meat for each animal she goes after, and a hunter of 75 not quite twice that (§10): the deer is the trained hunter's quarry and the rabbit keeps its place. Rejected: 30, which empties the warrens of purpose, and 60, at which a beginner does worse on a deer than on a rabbit and never learns it.

**FA7 — The template is the rabbit's and the wolf's.** Meat, `raw_hide` and `bone` at SIZ over 2, 3 and 4: four of meat, two hides, two bones. Meat is class A, `raw_hide` B and `bone` E (DKP9). All three have sinks today. Fat waits for the clock (§8, wave 3), though BACKLOG's tallow chain counts the deer as its first fat.

**FA8 — The row is `("roe_deer", 10, 1, 1800, 0)`, between the wolf's and the rabbit's.** A block of ten, one animal to a room, a wait of half a real hour, and no range. Counted with the generator on the peninsula's five cells (§10): 36 deer rooms, four of them in cell 4115, about one to three warrens; two warrens become deer rooms, and four deer rooms lie inside a wolf's range, which is a danger to the hunter and nothing to the deer. A room with no wait would give 48 of meat a real hour, twice a warren. With the wait it gives 8 at most, so a hunter walking between the rooms of a cell does about as well in meat as one who stands at a warren, and better in hides. Rejected: no wait; a wait of an hour or more, at which the round never pays; a side of 8, 55 rooms, too common for the trained hunter's quarry; the row after the rabbit's, which keeps every warren and breaks the docstring's rule. The wait is the number least believed: the time to walk between rooms was not measured.

*(Rev 2, 2026-12-20: FA5–FA8 are decomposed as they stand, `docs/PolishedWorld_Roe_Deer_Decomposition.md` RDD1–RDD5 and RD-T1–RD-T5 on `feature/roe-deer`. What it adds to them: the deer has a harvest template and a meat of its own, `deer_meat`, *raw venison* (RDD2); the row and the five map modules go in one commit, with a new test that a row names a prototype that exists (RDD3); and the tag reaches the box by the Alpha Runbook's order for a running database, the server stopped for the spawn (RDD4).)*

*(Rev 3, 2026-12-21: **wave 1a is built** — the prototype, template and meat at RD-T1 (`7dd27ab`), the row and the five maps at RD-T2 (`34f640d`), merged as `f8f6c30`, tagged `alpha-20261221` and deployed on `pw-alpha` at RD-T4. What the build found against the four: **FA5** stands field for field in `ROE_DEER` (`world/prototypes.py:570`), each with a comment naming its source, and its test reads the 10 General Hit Points, Critical Wound 5 and Resilience 43. **FA6** stands, and showed itself in the game: seven `hunt roe deer` at Adam's Hunting gave flights and stalemates and no kill, so each protocol raised Hunting for one hunt and put it back — a number for the rebalancing (FAQ1), not changed here. **FA7** stands: four of meat, two hides and two bones at SIZ 8; seen in play as 4, 2 and 3 (a critical) and as 4, 2 and 2; the meat is `deer_meat`, *raw venison*, *Lean and chewy raw*. **FA8** stands: 36 deer rooms, 82 warrens and 27 dens; a deer came to Shore (15, 1) of 4114 at home about half an hour after the start, and to Forest `#1036` (8, 18) of 4115 on the box within 34 minutes of its stamp; the two warrens that became deer rooms kept two rabbits each, on both databases, as RDD4 left them (BACKLOG *A creature whose home no longer names its species*). §10's *not run* is still not run: the time to walk between a cell's deer rooms, and a sling's shot at a deer.)*

## 6. Wave 1b — a new item of food: three plants

The handoff's first wave held seven plants as *nothing holds them back*. That is true of none of them in the way it is of the deer. A node has no season while the text that names these plants has one, and food has one number, so a nut, an apple and a mushroom are today berries by another name and another figure. What would give each a job of its own is not built: the clock, the season, and Cooking's categories of dish.

**FA9 — Three species are written out: hazel, crab apple and the cep.** Each is a node and a `Food` prototype, built as the berry bush is, harvested all year until a node has a season. Eating is the sink, as it is the berries'. The text names all three already.

**FA10 — Their numbers.**

| Species | Node, food | Side | `max_yield` | `regen_interval` | `restore_amount` | Class (DKP9) |
|---|---|---|---|---|---|---|
| Hazel | `hazel`, `hazelnuts` | 8 | 4 | 7200 | 10 | not tabled (FAQ8) |
| Crab apple | `crab_apple_tree`, `crab_apples` | 8 | 6 | 1800 | 5 | A |
| Cep | `cep_patch`, `cep` | 10 | 2 | 14400 | 10 | A |

`regen_interval` is game-seconds for one unit, as on the other nodes. With the three rows cell 4115 goes from 125 nodes in 112 rooms to 148 in 130, and the peninsula from 829 to 972; two rooms of 4115 hold three nodes, where none does today (§10). The rows change the `RESOURCES` docstring's count of nine.

**FA11 — The note says what they are today.** The three do the berries' job. What gives each its own: the clock for the nut, which keeps where a berry does not; the season for the apple, which the text has as autumn's windfall; the categories of dish for the cep. Rejected: all seven as nodes now, 164 nodes in cell 4115 and four more ways to do what a berry does; and no plant at all until season and clock are built, the strictest reading of Decay DKG3, which leaves the ground with one kind of food and the lock Adam wanted out of still closed for plants.

**FA12 — Nettle, bilberry and bramble are not nodes of their own.** The fibrous plant and the berry bush stay generic, as Alpha Content AD2 left `wood`. Whether they take a species' name is FAQ6.

**FA13 — Wild garlic moves to wave 6.** Its job is the pair it makes with lords-and-ladies, which needs a season and a way to tell two plants apart.

## 7. Wave 2 — one recipe: the wood pigeon and the oak

**FA14 — The wood pigeon is the first bird.** It borrows the hawk's row as the rabbit did (*Monsters of Legend* p. 113): `con` 4, `evade` 90, `combat_actions` 4, `strike_rank` 19, with the project's own `siz` 2 and `flee_skill` 40, and no temper. Three General Hit Points. Its template names two parts, meat at SIZ over 2 and `feather` at SIZ over 1: one of meat and two feathers. Meat is class A, `feather` C. The first bird species is the trigger of BACKLOG *Arrows: a feather, a bird, a fletcher*. Its `CREATURES` row is set when it is decomposed (FAQ4). The 40 stands between the rabbit's 30 and the deer's 50 and was not run by itself.

**FA15 — The first arrow is spent by every shot.** One prototype, one recipe of `stick` and `feather`, and one row in `AMMUNITION` of the kind `"arrow"` with `spent=True`, as the clay bullet has. That makes `feather` a material with a source and a sink and takes the bow out of the ledger's `[SINK BLOCKED]`. The arrow is class D. The arrow that survives its shot, lies after a miss, is found again and is carried in a quiver stays with the BACKLOG entry and waits for the clock, since nothing clears a floor before it. Rejected: that arrow now.

**FA16 — The oak is a node of its own.** A node `oak` that requires a knife and gives `oak_bark`, class C. Rejected: bark as a second yield of the tree node, which Foraging proposes (`:182`) and which needs code, a node having one `yield_prototype`; a node of its own is data.

**FA17 — Bark tanning is a second recipe.** One raw hide and one bark give one leather. `LeatherRecipe` stays as it is, so nothing made on the alpha's box changes, and the bark saves a hide. Water is left out until DECISION #6 is taken (BACKLOG *Tanning upgrade*). Rejected: bark as a requirement of the recipe there is, which makes all leather dearer for those already playing. Read against the recipe, not tried as a recipe in the sandbox.

## 8. Waves 3 to 8 — what waits, and for what

**FA18 — Six waves, one to a blocker.** One row to a species, no numbers. The handoff's three last waves became six: a species that waits for a season, for Foraging's unbuilt parts or for a word in the registry fits none of the three.

| Wave | Waits for | Species, and what each is for |
|---|---|---|
| 3 | the clock (Decay §11, step 3), which lets a short-lived part be *idle* | red fox (`fur`, for the `fur_cloak` and lining); red squirrel (a winter skin); the fat of the deer and of the badger, toward tallow and Decay's dressing (DKP12) |
| 4 | a third temper, *defends itself* | badger, the temper's small and harmless trial; then wild boar on the book's row (*Monsters of Legend* p. 106); elk and brown bear (p. 104) only after those |
| 5 | a sub-habitat in the `CREATURES` and `RESOURCES` rows, or a new biome key | by water: beaver, otter, mallard, and the greylag goose, whose feather is the fletcher's real one; under a `taiga` key: capercaillie, lingonberry, pine |
| 6 | a season on a node | wild garlic with lords-and-ladies; birch sap; sloe; nettle tops as a spring green; bilberry and bramble as species' names |
| 7 | Foraging's unbuilt parts, a herbalist's skill and identification | yarrow, chamomile, willow bark; the funnel chanterelle with the deadly webcap; the death cap |
| 8 | a word in the registry, or another note's vat | tinder fungus (`tinder`); crottle lichen (Textiles' dye vat, WP8); oak galls (`ink`); wild bees (`beeswax`); resin (`resin`); lime bast (a rope, which is no material today) |

Wave 4 touches Hunt Reconciliation HRD6 and BACKLOG *A dangerous animal as quarry*, and Adam's wish of 2026-12-20 is written there: `hunt` and `attack` are to be tried as one thing (FAQ2).

## 9. What is neither a creature nor a node

**FA19 — Signals and events.** The raven, the jay and the tawny owl are signals in the hunt's tracking text and no bodies. Voles are an event in a store, a sink for kept food. A wasps' nest and an adder are events in a room and wait for a system of poison. None of them takes a `CREATURES` row.

## 10. Measured

Run in the sandbox on 2026-12-20 at `7b1870b`, on `tools/sim/wolf_sim.py`'s model and the project's own dice (`world/skillcheck.py`). The model is not the game's code, and a figure from the sandbox is not promised for the box.

**A club against a creature that flees** (1D6, no shield; the creature leaves at its Initiative and the attacker has the free exchange). Falls in one attack, and within three:

| | style 22 | style 50 | style 75 |
|---|---|---|---|
| rabbit, one attack | 4.2 % | 11.2 % | 22.3 % |
| roe deer, one attack | 0.0 % | 0.1 % | 0.4 % |
| roe deer, within three | 0.5 % | 3.1 % | 11.9 % |

With `evade` 55 the deer falls within three attacks in 15.7 % at style 75; with two Combat Actions, in 11.4 %.

**`hunt`.** The share of animals caught in the end, the hunter trying until it is caught or has fled, and the meat that is for each animal gone after:

| Hunting | rabbit, flee 30 | deer, flee 30 | deer, flee 50 | deer, flee 60 |
|---|---|---|---|---|
| 30 | 50.0 %, 1.0 | 50.0 %, 2.0 | 30.2 %, 1.2 | 22.9 %, 0.9 |
| 50 | 70.2 %, 1.4 | 70.2 %, 2.8 | 49.8 %, 2.0 | 40.4 %, 1.6 |
| 75 | 85.6 %, 1.7 | 85.6 %, 3.4 | 71.8 %, 2.9 | 64.0 %, 2.6 |

**The deer's row,** by `tools/atlas_maps.plan` on the five open cells, 2,376 rooms, 84 warrens and 27 dens today. The row before the rabbit's:

| Side | Deer rooms | In cell 4115 | Warrens left | Deer rooms in a wolf's range |
|---|---|---|---|---|
| 6 | 81 | 12 | 82 | 11 |
| 8 | 55 | 9 | 80 | 5 |
| 10 | 36 | 4 | 82 | 4 |
| 12 | 26 | 3 | 83 | 2 |

After the rabbit's row a side of 10 gives 34 deer rooms and leaves all 84 warrens.

**The bow against the sling,** by `tools/sim/archer_sim.py party`, an archer behind a shield-bearer of style 50 with no armour, against one wolf: the wolf falls in 51.8 % of fights to a sling at 50 and in 39.8 % to a bow at 50. With armour 2 on the shield-bearer, 73.6 % and 63.7 %.

**Not run:** a sling's shot at a deer from a distance; the pigeon's `flee_skill`; the bark-tanning recipe; the time to walk between a cell's deer rooms.

*(Rev 2, 2026-12-20: the deer's row was run again at `d603e65` for its decomposition (`docs/PolishedWorld_Roe_Deer_Decomposition.md` §4): 36 deer rooms — 10, 4, 5, 10 and 7 in cells 4114, 4115, 4116, 4117 and 4257 — 82 warrens and 27 dens. The two warrens that become deer rooms are (15, 1) of `knagoz_4114` and (8, 10) of `knagoz_4116`, in the maps' own coordinates. The four not-run rows above are still not run.)*

## 11. Where the rest is

**FA20 — The catalogue is kept outside the repository.** The research of 2026-12-19 holds about 360 candidate rows: some 95 animals, 75 fungi, lichens and mosses, and 190 plants and trees. Nearly all of it is background knowledge that was not checked against a source, and some rows carry ideas from the three books of FA4, so it is not committed. It is in the Claude project's documents under `claude/forest-species/`: the report, `notes - forest_fauna_candidates.md`, `notes - forest_fungi_lichens.md`, `notes - forest_plants_trees.md`, `notes - legend_animal_stats.md`, `notes - repo_fauna_systems.md`, `notes - repo_flora_foraging.md` and `notes - main_docs_excerpts.md`. Adam keeps the same eight files as `forest-species-research.zip`, sha256 `7f3fa9d1ee75a5bd2acd9b6be83a92373f35a16029bed4cded5a531f8000ffbb`. The report was written before the Decay note: its first wave and its questions are superseded by this note. Its file and line numbers are those of 2026-12-19.

**A species moves from the catalogue into this note** when it is chosen, has a job that no species here has, and its facts are checked against a source. A cleaned list for the repository, a name and a job to a species with no numbers and no text from the books, is a pass of its own if it is wanted.

## 12. Open questions

- **FAQ1** — The rebalancing. Every number here is a starting value (FA3). *What triggers the pass: the alpha's ledger of meat made against hunger (Creatures OQ-CE1), or the first report that a deer is not worth the walk.*
- **FAQ2** — `hunt` and `attack` as one thing (Adam, 2026-12-20). `hunt` fells a quarry by one roll and reads nothing the fight reads; a deer cannot be clubbed and can be hunted. *Open; it is BACKLOG *A dangerous animal as quarry*'s question widened to every species, and wave 4 cannot be built without an answer.*
- **FAQ3** — Does `temper` become three-valued (flees, defends itself, hunts), and what does `hunt` do at the middle one? *Leaning: yes, tried on the badger.*
- **FAQ4** — A room holds one `CREATURES` row. With the deer and the pigeon there are four rows, and each new one takes rooms from those after it. *Open: a room with more than one row, or the rows kept few.*
- **FAQ5** — Which node is the first with a season, and whose index it reads. *Leaning: the crab apple, on Farming's growing index as Forest Design proposes for the tree.*
- **FAQ6** — Do the fibrous plant and the berry bush take a species' name (nettle; bilberry, bramble), or stay generic as `wood` did (AD2)? *Leaning: generic until wave 6.*
- **FAQ7** — May a node stand where the text does not name its species, and the text name a species that has no node? *Leaning: yes to both; the text is the forest and the nodes are what can be taken.*
- **FAQ8** — The class of a nut. DKP9 tables berries as A and names no nut. *Leaning: C, a game year, which is what makes the hazel worth its place.*
- **FAQ9** — Do nuts and mushrooms get categories of dish of their own beside Cooking's root, green and berry?
- **FAQ10** — What the bow has that the sling has not. On the model the bow is the weaker weapon at the same skill (§10), and it is the dearer one to make and to feed. *Open.*
- **FAQ11** — How many arrows a craft gives, and whether the first is the book's wood-headed arrow (core p. 110). *Leaning: a batch, as the bullet's ten.*
- **FAQ12** — Which animal gives the first fur, what the wolf's hide is then (Creature Harvesting HTQ3), and whether a fur is prime only in winter.
- **FAQ13** — Does the roe deer give fat, lean as it is, when the tallow chain counts the deer as its first?
- **FAQ14** — Tusk, antler, tooth and claw: one carver's sink for all four, or each waits for the queue's *bone, horn & antler*.
- **FAQ15** — Is Creature Harvesting HTQ1 settled before a species above SIZ 10 enters? A stag at the template's divisors gives eleven of meat and seven hides.
- **FAQ16** — A sub-habitat in a row (coast, river, height), or the animals of the water placed by hand. *(Rev 4, 2026-12-25: **answered for the coast** — it is a key of its own, `shore`, and an animal of the shore is a row in `CREATURES["shore"]`, empty for now (Coast Design SH1, SH4, OQ-SH4). A river and a height stay this question's.)* *(Rev 5, 2026-12-26: the key is built, FI-T1 and FI-T2; `CREATURES` has no row for it.)*
- **FAQ17** — Fields for the hour and the season on a creature: the badger by night, the bear asleep in winter.
- **FAQ18** — Where salt comes from. Water VP5 proposes a source and the code has none; salted meat, fish and mushrooms wait for it.
- **FAQ19** — Does Textiles' choice of no mordant stand, and are woad, weld and madder wild or grown?
- **FAQ20** — Is `tinder` ratified, and are a second bark and a rope materials of their own?
- **FAQ21** — What an adder and a mistaken mushroom do before the queue's *alchemy & poisons* is written: the flux, or nothing.
- **FAQ22** — Do the conifer forest's species wait for a `taiga` key or for Biome Fragments OQ-BF8?

## Appendix A — Candidates with a job no species above has

Not checked against a source, but for the page numbers and the pointers into the repository. A row says what the species would be for and what it waits for; its numbers, where the research has any, are in the catalogue file named (§11, each under `claude/forest-species/` as `notes - <name>.md`).

| Candidate | Job | Waits for | Catalogue file |
|---|---|---|---|
| Mountain hare | meat and a hide; a white winter coat | a season; it doubles the rabbit | `forest_fauna_candidates` |
| Pine marten | fine fur | the clock; numbers of its own | `forest_fauna_candidates` |
| Lynx | fur; a predator that never attacks | the clock; the panther's row scaled down (*Monsters of Legend* p. 117) | `forest_fauna_candidates`, `legend_animal_stats` |
| Stoat | a white winter fur, a trim for rank | a season | `forest_fauna_candidates` |
| Hedgehog | meat; a spined skin as a carding comb | hour and season on a creature | `forest_fauna_candidates` |
| Red deer | the most meat and hide; antler | HTQ1 (FAQ15); the book's row whole (p. 109) | `legend_animal_stats` |
| Pheasant | feather and meat; the registry's own example | a place that is a park or a manor | `forest_fauna_candidates` |
| Woodcock | meat; a fine feather for a brush | hour on a creature | `forest_fauna_candidates` |
| Bats | guano, toward Farming's saltpetre | a node in a cave or a hollow tree | `forest_fauna_candidates` |
| Earthworms and grubs *(Rev 5: the worms are built, from a rotting log, Fishing Decomposition FI-T12; no grubs)* | bait | fishing | `forest_fauna_candidates` |
| Wood ants | a mound as a node | a job; a conifer forest | `forest_fauna_candidates` |
| Oyster mushroom | something to find in winter | a season | `forest_fungi_lichens` |
| Honey fungus | a mushroom that must be boiled and salted | salt (FAQ18) | `forest_fungi_lichens` |
| Fly agaric | the poisonous one everybody knows | poison | `forest_fungi_lichens` |
| Bog moss | a better dressing than `bandage` | a wetland | `forest_fungi_lichens` |
| Cramp ball | carries an ember | a job in Light or in fire-making | `forest_fungi_lichens` |
| Burdock | the first root | Cooking's root dishes | `forest_plants_trees` |
| Thyme | a spice that lengthens *well fed* | Cooking | `forest_plants_trees` |
| Valerian | sleep and calm | a job; rest is a system and has no herb | `forest_plants_trees` |
| Bog myrtle | brewing; against vermin | a shore; brewing | `forest_plants_trees` |
| Foxglove | yarrow's poisonous twin | Foraging's identification; poison | `forest_plants_trees` |
| Yew | bow wood; a tree that kills stock | wood by species, which DECISION #10 leaves generic | `forest_plants_trees` |
| Woad | blue | the dye vat; Farming, if it is grown | `forest_plants_trees` |
| Bedstraw | red, from a thin root | the dye vat | `forest_plants_trees` |
| Birch leaves | yellow | the dye vat | `forest_plants_trees` |
| Willow and osier | baskets and fish traps | a basket maker's craft; fishing | `forest_plants_trees` |
| Reed | thatch and mats | water; `straw`'s sinks | `forest_plants_trees` |
| Soft rush | the wick of a rushlight | tallow | `forest_plants_trees` |
| Alder | wood that stands in water; smoke for curing | Cooking's smoking; wood by species | `forest_plants_trees` |
| Birch bark | vessels and roofing | a material of its own | `forest_plants_trees` |
| Bracken | potash and lye | Rendering's lye; `plant_ash` | `forest_plants_trees` |
| Rough horsetail | an abrasive | a job in tool care | `forest_plants_trees` |

# PolishedWorld — Source / Sink Ledger

> **Rev 16 · 2027-01-02** — **the bedroll**, docs only, on `main`, in NI-T11a (`docs/PolishedWorld_Sleep_Decomposition.md` Rev 12), with BACKLOG Rev 242, after the merge `68ea5e9` (PR #65), tagged `alpha-20270102`, not deployed. One row is new, *Bedroll*: cloth, fibre and twine are spent on a thing that is worn by the hours slept on it. The survival gauges' row names sleep. The snapshot was rendered again at `128c503`, whose code is `68ea5e9`'s, and is the same to the character. The registry names the lean-to among the sinks of `stick` and `fiber` since NI-T8 (`a8cd8b0`), which Rev 15 said it did not.
> **Rev 15 · 2026-12-31** — **the lean-to, and the tent's sink**, docs only, on `main`, in RO-T9a (`docs/PolishedWorld_Shelter_Decomposition.md` Rev 10), with BACKLOG Rev 230, after the merge `1e463d2` (PR #64), tagged `alpha-20261231`, not deployed. Two rows are new, *Lean-to* and *Tent*: sticks and fibre are spent on something that the weather takes, and the tent, which had no use, is worn by the weather while it stands. The snapshot was rendered again at `da97e80`, whose code is `1e463d2`'s, and is the same to the character; the registry does not name the lean-to among the sinks of `stick` and `fiber` (BACKLOG *Cloth's registry sinks lack `inscribe`, `scribe` and `repair`*).
> **Rev 14 · 2026-12-28** — **the hood has a second use, the rain**, docs only, on `main`, in WT-T8a (`docs/PolishedWorld_Wet_Decomposition.md` Rev 9), with BACKLOG Rev 226 and README Rev 278, after wet's merge `53ea1d4` (PR #63, tagged `alpha-20261228`, not deployed). One row is new, *Hood*, with what is said of the straw hat, which has no source. Wet itself adds no source and no sink. The snapshot was rendered again at `3890803`, whose code is `53ea1d4`'s, and is the same to the character.
> **Rev 13 · 2026-12-26** — **the fish, the hand line and the worm**, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed). Four rows are new: *Raw fish*, *Dried fish and roast fish*, *Hand line* and *Worms*. The hand line has two sinks of its own, its wear and the line that parts. The snapshot was rendered again at `27f6d09` and **changed**: `raw_fish`, seventeen materials. No orphan and no fountain.
> **Rev 12 · 2026-12-25** — **two leather vessels, and what ends a vessel** (docs only, on `main`, in VS-T6a, `docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 6, with BACKLOG Rev 204 and README Rev 227, after the merge `31a838d` (PR #55, tagged `alpha-20261225` and deployed)). The **Drink** row gains the leather waterskin, and its sink is mended: it said that a vessel is deleted at 0 draughts, and what ends one is wear. A row is new: *Leather bucket*. Water has no row, being free at its source and a kind in a vessel, not a thing (Water Design §14). The snapshot was rendered again at `9a512fb` and is the same to the character.
> **Rev 11 · 2026-12-24** — **food has a second sink, time, and three things are made of it** (Food Decomposition FO-T14b; docs only, on `main`, after the food's merge `39b8b11` (PR #54, tagged `alpha-20261224`, not deployed)). **The snapshot is rendered again and is not Rev 4's any more:** EXISTS is 16 and was 13, since FO-T11 gave the registry `raw_rabbit`, `raw_venison` and `raw_wolf`, the roasts' ingredients. The **Food** row gains a dated note, and three rows are new: *Dried meat and the roasts*, *Drying rack* and *Fire*. **One made thing has no sink:** the drying rack does not wear, and a player who has one needs no second; it is written in the audit, and it is Decay Design's step 3 that would end it.
> **Rev 10 · 2026-12-21** — **a third species, the roe deer, is a source of what the wolf gives, and of one food** (Roe Deer Decomposition RD-T5; `f8f6c30`, PR #53, tagged `alpha-20261221` and deployed). The snapshot was rendered at `1e5f9ce`, after the roe deer's merge, and is Rev 4's word for word — RD adds no material and no tool: the deer gives `raw_hide` and `bone`, which exist, and `deer_meat`, a food, which the registry does not hold — so it is not rewritten. One dated note, the words kept: the **Food** row — `deer_meat` (*raw venison*) from the roe deer's template (RD-T1); the sink is `eat`, as before. The registry's `source` for `raw_hide` and `bone` names the three templates by key since RD-T1 (`world/material_registry.py:201`, `:215`), and BACKLOG *The registry's `raw_hide` and `bone` name the rabbit alone* is DONE; the snapshot prints no `source`, so it shows none of it. The **Corpse** row stands: the deer's body is made by the same `Creature.at_death`. No row added.
> **Rev 9 · 2026-12-14** — **the fight's module under its own name** (Combat Closeout Decomposition CO-T10b; docs only, on `main`, after the close-out's merge `9ba64d2`, PR #45, tagged `alpha-20261214`). Three cells — *Close weapons and the shield*, *The sling and its bullet* and *Bow* — say `fight.exchange` and `fight.cannot_shoot`, with one dated note above the finished-goods ledger; the Rev lines keep `melee`. Read for whether the close-out touched a source or a sink: it did not — its one change to play, DR14, is what a creature knows of a body (CO-T6). No snapshot was rendered: between `909de70` and `9ba64d2` `world/material_registry.py` is unchanged and `world/prototypes.py` changed only in three comments, which name the fight's module (CO-T7).
> **Rev 8 · 2026-12-12** — **the first goods whose one sink is their use: the sling's bullet, spent by every shot** (Projectiles Decomposition PJ-T27b; `909de70`, PR #43, tagged `alpha-20261212`). The snapshot was rendered after the projectiles merge, at `6c68b40`, whose code is `909de70`'s, and is Rev 4's word for word — PJ adds no material and no tool: clay was there, and its `sinks` already name *sling bullet recipe* — so it is not rewritten. The **Finished-goods ledger** gains the sling and its bullet, which it had never named: the sling worn by 1 at every loosing (PJ10 (1)) and struck by a fumble's *Damage Weapon*, mended with leather and a knife; the bullet made from one lump of clay in a batch that follows the craft's quality (PJ7 (3), PJD9) and deleted by the shot, hit or miss (PJ9; `melee.exchange`). **`[SINK BLOCKED]`** gains the bow: made from wood and twine and held as a weapon, it has no use, since no arrow exists (BACKLOG *Arrows: a feather, a bird, a fletcher*). **The material registry is read and not changed:** it holds the tag-keys recipes match on, and the bullet is matched by none, so `sling_bullet` has no entry, as no finished good has; clay's sinks and the comment *no stone sling bullet (B7)* are true (`world/material_registry.py:125`, `:145`). No BACKLOG entry.
> **Rev 7 · 2026-12-08** — **a second species, the wolf, is a source of what the rabbit gives, and of one food** (Dangerous Rooms Decomposition DR-T27b; `aad164a`, PR #42, tagged `alpha-20261208`). The snapshot was rendered after the dangerous rooms merge, at `6e520bf`, and is Rev 4's word for word — DR adds no material and no tool: the wolf gives `raw_hide` and `bone`, which exist, and `wolf_meat`, a food, which the registry does not hold (it holds no food; `rabbit_meat` is not there either) — so it is not rewritten. One dated note, the words kept: the **Food** row — harvest is a source too, `rabbit_meat` from the rabbit's template and, from DR, `wolf_meat` from the wolf's (`HARVEST_TEMPLATES`, DRD9); the sink is `eat`, as before. The **Corpse** row stands: a wolf's body is made by the same `create_object(Corpse, …)` in `Creature.at_death` (`typeclasses/creatures.py:569`), keyed to its template by `creature_type`. DRD9's *`wolf_meat` in the material registry* is answered by the Food row: the registry's `source` for `raw_hide` and `bone` still names the rabbit alone, which is code and goes to BACKLOG (*The registry's `raw_hide` and `bone` name the rabbit alone*). No row added.
> **Rev 6 · 2026-12-04** — **the body is no longer a sink for what it held, and coin on the body is a transfer** (Coin Decomposition DL-T7b; `8a00fdd`, PR #41, tagged `alpha-20261204-2`). The snapshot was rendered after the coin merge, at `9627c1c`, and is Rev 4's word for word — DL adds no material and no tool — so it is not rewritten. Three dated notes, the words kept: the **Corpse** row — the carcass is still its own sink, but `Corpse.crumble()` now leaves what it held in its room (DL1), and nothing yet ends an item that lies (OQ-DL1); the **Currency** row — the death-drop is built, a `CoinPile` with a wallet of its own, and every road it takes is a transfer; the **Pillar-1 audit**'s ⚠️ on the death-drop — closed by the pile's own guard. One line is added to the audit: items that lie on a floor have no sink yet. No row added: a pile is a holder of coin, not a good.
> **Rev 5 · 2026-12-04** — **a weapon's wear has a caller** (Close Combat Decomposition ML-T27b; `bdf70be`, PR #40, tagged `alpha-20261204`). The snapshot was rendered after the close combat merge and is Rev 4's word for word — ML adds no material and no tool — so it is not rewritten. The **Finished-goods ledger** gains the close weapons and the shield (`world/gear.py`'s `WEAPONS` rows that strike in close combat: club, quarterstaff, spear, stone knife, stone axe, target shield): `melee.exchange` wears the weapon that lands a blow and the item that parries it by one through `gear.wear_weapon` (GR19), and a fumble's *Damage Weapon* strikes the fumbled item through `gear.damage_weapon(…, ignore_ap=True)`, so close combat is their sink until DR. The bow and the sling are PJ's. *Sword / weapons* in the blocked table keeps its row with a dated note: the stone-age weapons have their consumer; a sword waits for metal (*Metal tools + craft-station / forge*).
> **Rev 4 · 2026-11-29** — **the material snapshot is regenerated whole after the healing merge** (Healing Decomposition HL-T14b; `d70b3b9`, PR #39, tagged `alpha-20261129`). The render differs from Rev 3's in one line: `bandage` is EXISTS (13), made two from a `cloth` and spent by `treat` and by the healer's kit's recipe. The **Finished-goods ledger** gains the healer's kit, whose sink is its wear: it cannot be mended, so every operation spends a tenth of a kit and a surgeon keeps buying them (Economic Philosophy, principle 3). **Found and not changed here:** the registry's sinks for `cloth` omit `inscribe`, `scribe` and `repair`, which the code has (BACKLOG — the snapshot is never hand-edited); and the `[SINK BLOCKED]` table still names swords and mail and plate as goods with no consumer, which Gear's `wield` and armour gave them in Stage 5 — not HL's, left for the slice that next reads it.
> **Rev 3 · 2026-10-26** — **the material snapshot is regenerated whole, and tools join it.** Alpha Content epic close-out (Decomp AC6, Q8). `render_ledger()` now prints `TOOLS` in the same four status groups after the material orphans, so the snapshot names every tool for the first time; the paste is the command's full output, untrimmed, because trimming was a hand-edit the "never hand-edit" rule forbade. Rev 1's snapshot (EXISTS 7, three orphans, `leather` DECISION) was three months stale: today EXISTS 12, DATA 14, BLOCKED 12, DECISION 0, **no orphans**; tools EXISTS 3 (`axe`, `knife`, `needle`), DATA 3, BLOCKED 6. Two prose lines corrected against the code: the pillar-1 audit's orphan list (now none — `raw_hide` feeds `LeatherRecipe`, `feather` and `tusk` are DATA) and the **Book** row (`scribe` ships it: `[EXISTS]`, consumes 2 cloth + twine, worn by `learn` — not "no delete sink by design").
> **Rev 2 · 2026-08-03** — Stage 4 currency shipped, so the currency row moves off `[BLOCKED]` — and reading it against the code found the row claiming a tighter guarantee than the code provides. **`MINT_SOURCES` has two tags, not one**: `admin_correction` sits beside `crypto_exchange` to repair the exchange path, ledgered and audited identically and never a grant mechanism, with `BURN_REASONS` carrying the matching pair. **The faucet transfers out of the Treasury rather than redistributing** (S4-1) — the distinction matters, because it is why an empty Treasury makes the faucet dry instead of inflationary. **The death-drop was stated in the present tense** and is not shipped: S4-3 keeps the wallet through death, and the drop waits on `CoinPile` in Stage 5 — flagged here rather than only in BACKLOG because it arrives as a *potential second sink*, which is exactly the class of bug this ledger exists to catch. Also added: **barter settlement is a transfer, not a sink** — do not file it as one — and the note that this is why it is deliberately unledgered (S4-4), the invariant `Σ(wallets) + Treasury == Σ(mint) − Σ(burn)` being the proof rather than a transaction history. Status split honestly: wallet, ledger and audit are `[EXISTS]`; the exchange itself remains `[BLOCKED: Stage 8]`.
> **Rev 1 · 2026-07-19** — first version. Whole-economy source/sink roll-up (pillar 1). Materials delegate to `world/material_registry.py`; currency/goods sinks defer to the economy docs. Uses the `docs/crafting/` status vocabulary.
> **Canonical:** `docs/PolishedWorld_SourceSink_Ledger.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

## What this is

One place to answer, for anything that enters the economy: **where is it born,
and where does it die?**

Three gap types (vocabulary shared with `docs/crafting/`):

- **orphan** — a source but **no sink** (inflation / dead-end clutter).
- **`[SINK BLOCKED]`** — a finished good whose *consumer* is unbuilt (it can be
  made but does nothing yet, e.g. a sword with no combat system).
- **fountain** — a sink but **no source** (can never be obtained).

All three are bugs against pillar 1.

## Design: this doc does NOT restate the material registry

`world/material_registry.py` **already is** the source/sink ledger for raw and
intermediate *materials* — each entry carries `source`, `sinks`, `status`,
`blocked_on`. **The code is the source of truth; duplicating it here would just
create drift.** So:

- **Materials and tools** → a *script-generated* snapshot (below). Never hand-listed.
- **Finished goods & abstract resources** → not in the registry. This doc owns them.

### Material and tool snapshot — GENERATED, never hand-edit

Regenerate (from repo root):

```bash
python -m world.material_registry --ledger
```

Snapshot @ Rev 4 (`main` after the healing merge, `d70b3b9`) — the command's full
output, pasted untrimmed *(Rev 7: rendered again at `6e520bf`, after the dangerous rooms merge, and the same to the character)* *(Rev 8: rendered again at `6c68b40`, after the projectiles merge, and the same to the character)* *(Rev 10: rendered again at `1e5f9ce`, after the roe deer's merge, and the same to the character)* *(Rev 11: rendered again at `1f493ee`, after the food's merge, and **changed**: the block below is that one, with the three raw meats)* *(Rev 12: rendered again at `9a512fb`, after the water vessels' merge, and the same to the character)* *(Rev 13: rendered again at `27f6d09`, after the fish's merge, and **changed**: the block below is that one, with `raw_fish`)* *(Rev 14: rendered again at `3890803`, after wet's merge, and the same to the character)* *(Rev 15: rendered again at `da97e80`, after shelter's merge, and the same to the character)* *(Rev 16: rendered again at `128c503`, after sleep's merge, and the same to the character)*:

```
EXISTS (17) -- committed & live -- generators may reference
  bandage
  bone
  clay
  cloth
  fiber
  flint
  gourd
  leather
  raw_fish
  raw_hide
  raw_rabbit
  raw_venison
  raw_wolf
  stick
  stone
  twine
  wood

DATA (14) -- ratified, buildable now, not yet committed
  copper_ore
  feather
  fur
  iron_ore
  oak_bark
  ochre
  pigment
  saltpeter
  sand
  sinew
  straw
  sulfur
  tin_ore
  tusk

BLOCKED (12) -- needs an unbuilt system/station (see blocked_on)
  bronze   [blocked_on: smelting (furnace + process)]
  charcoal   [blocked_on: kiln/charcoal-burning process]
  copper   [blocked_on: smelting (furnace + process)]
  glass   [blocked_on: glassblowing (furnace + process)]
  iron   [blocked_on: smelting (furnace + process)]
  planks   [blocked_on: carpentry (saw + tools)]
  pottery   [blocked_on: kiln (station + firing)]
  silk   [blocked_on: sericulture (silkworm lifecycle + reeling)]
  steel   [blocked_on: steelmaking (refining process)]
  tin   [blocked_on: smelting (furnace + process)]
  wool   [blocked_on: husbandry/shearing (no shearable animal yet)]
  yarn   [blocked_on: spinning (needs wool, which is blocked)]

DECISION (0) -- gated on an open design decision

ORPHANS (0) -- EXISTS but no sink (economic dead-ends):
  (none)

TOOLS EXISTS (3) -- committed & live -- generators may reference
  axe -> stone_axe
  knife -> stone_knife
  needle -> bone_needle

TOOLS DATA (3) -- ratified, buildable now, not yet committed
  grindstone
  hammer   [blocked_on: smithing (metal head)]
  spindle

TOOLS BLOCKED (6) -- needs an unbuilt system/station (see blocked_on)
  anvil   [blocked_on: smithing]
  chisel   [blocked_on: smithing]
  forge   [blocked_on: station typeclass + heat]
  furnace   [blocked_on: station typeclass + heat/process]
  kiln   [blocked_on: station typeclass + firing process]
  saw   [blocked_on: smithing]

TOOLS DECISION (0) -- gated on an open design decision
```

Every `blocked_on` maps to a system in **`docs/crafting/PolishedWorld_System_Backlog.md`**
(the 14-system build order). That doc is the "what's missing, in what order" for
the material layer; this snapshot is its live status readout.

---

## Finished-goods ledger

Items spawned as end products. The registry does not track these — this does.

*(2026-12-14, CO-T10b: the fight's module is `world/fight.py` since `9ba64d2` (Combat Closeout Decomposition CO-T7, merged at CO-T9); the table names `fight.exchange` and `fight.cannot_shoot`, and a Rev line keeps `melee`. The close-out added no source and no sink: its one change to play, DR14, is what a creature knows of a body (CO-T6).)*

| Item / class | Source (creation site) | Sink | Status |
|---|---|---|---|
| Crafted items (garments, tools, waterskin…) | `crafting_base.py::do_craft` → `spawn(*output_prototypes)` | disassemble → `target.delete()`; repair total-fail → `obj.delete()`; wear→break (lingers) | `[EXISTS]` |
| Hood *(Rev 14)* | `HoodRecipe`: 1 `cloth`; learned, from the scroll in the temple; the needle as its tool; its start condition set by the quality | as every garment's: it is worn thin by being worn, faster in the cold and the heat, and `disassemble`, not while it is on. **Its uses:** warmth, and since wet it keeps half the rain and the snow off (`rain_protection` 1, `world/wet.py`), whole until its condition is 0. Rain wears it no faster. The straw hat has the same protection and no recipe, since straw has no source | `[EXISTS]` |
| Food | forage / craft *(Rev 7: and harvest — `rabbit_meat` from the rabbit's template and, since Stage 5 slice DR, `wolf_meat` from the wolf's (`world/harvest_templates.py`, DRD9); the registry holds no food, so this row is where a meat's source is written)* *(Rev 10: and, since the roe deer (RD-T1), `deer_meat` from the roe deer's template)* *(Rev 11: the registry holds the three raw meats now, as the roasts' ingredients; the berries it does not)* | eat → `consumption_commands.py::delete()` *(Rev 11: and time — every `Food` ages on the decay clock and ends at three times its `shelf_life`, `Food.crumble()`, read by the room's sweep, `look`, `eat` and `inventory`; raw meat after 72 effective game hours, berries after 144. Off food cannot be eaten, so from twice the shelf life time is its only sink. Raw meat has a third: a roast or a rack)* | `[EXISTS]` |
| Dried meat and the roasts *(Rev 11)* — `dried_rabbit`, `dried_wolf`, `dried_venison`; `roast_rabbit`, `roast_wolf`, `roast_venison` | the drying rack, one for one from a raw meat that hung twelve drying hours (`typeclasses/drying_rack.py`); `craft` over a lit fire, one for one, every roll giving one (`world/cooking.py`) | eat → `delete()`, 20 for dried and 30 for a roast against raw meat's 15; time, 2,016 effective hours for dried and 216 for a roast | `[EXISTS]` |
| Raw fish *(Rev 13)* — `mackerel`, `garfish`, `flounder`, `pollack`, `sea_bass`, `grey_mullet`, `cod`, `conger` | `fish` at a feeding ground, then `strike` and `reel` (`world/fishing.py`, `land`): one fish for a worm at best, from a stock of six a ground that everyone there shares, one back each two game hours; 52 grounds, all on the shore | eat → `delete()`, 10, 20 or 30 by its size; a roast or a rack; time, as raw meat, from a clock that starts at 0, 6 or 12 hours used by how hard the catch was on it. **A fish that gets away ends too:** it has left the stock and is not given back (FQ8) | `[EXISTS]` |
| Dried fish and roast fish *(Rev 13)* — `dried_fish`, `roast_fish` | the drying rack and `craft` over a lit fire, one for one from any raw fish, as meat | eat → `delete()`, 15, 25 or 40 dried and 20, 40 or 60 roast, by the raw one's size; time, as dried meat and the roasts | `[EXISTS]` |
| Hand line *(Rev 13)* | `HandLineRecipe`: 1 `bone`, 1 `twine`, floor 0, no tool, known to all; its start condition set by the quality | **two of its own:** wear, 10 for each hooked fish, landed or lost, taken at the strike → worn out (lingers, and is mended with one twine and bare hands); and **the whole line, `delete()`**, when a fish above SIZ 4 is reeled in on a run, or a fumble in the play snags it. `disassemble` refuses it, its recipe being ungated | `[EXISTS]` |
| Worms *(Rev 13)* — bait, and in no recipe, so not in the registry | `forage` at a rotting log in the forest, four at a time, twelve a log, one back each half game hour; 52 logs | **a cast:** one is spent when the line goes out, whatever comes of it (Adam, 2026-12-26). No clock, so what is not used lies as any item does | `[EXISTS]` |
| Drying rack *(Rev 11)* | `DryingRackRecipe`: 4 `stick`, 2 `twine`, floor 0, no tool | **none:** it does not wear, and `disassemble` refuses what an ungated recipe made | `[EXISTS]`, no sink |
| Lean-to *(Rev 15)* | `build lean-to`: 6 `stick`, 4 `fiber`, a minute, no tool and no roll, one to a room; it cannot be carried | **the weather:** it falls after 240 exposed hours, `LeanTo.crumble()`, and leaves nothing. Renewed at the whole price once it has begun to sag, so a camp that is kept up goes on spending sticks and fibre | `[EXISTS]` |
| Tent *(Rev 15)* | `TentRecipe`: 4 `cloth`, 2 `wood`, 2 `twine`; learned, Craft 60; the needle as its tool; its start condition set by the quality | **the weather while it is pitched,** one point of condition for 12 exposed hours, and none in a pack → worn through (lingers, and keeps nothing off); `repair` with cloth and twine once it is down, which is what it goes on costing; `disassemble` | `[EXISTS]` |
| Bedroll *(Rev 16)* | `BedrollRecipe`: 2 `cloth`, 2 `fiber`, 1 `twine`; known to all, Craft 20; a needle helps and is not needed; its start condition set by the quality | **the hours slept on it,** at the keyboard and away alike: a point of condition for four, two a sleep at the most, and naps add up, so 50, 45, 35 or 25 nights by its quality → worn through (lingers, and gives no rest); `repair` with cloth and twine, which is what it goes on costing. `disassemble` refuses it, its recipe being ungated. The temple's pallets are bedding for everyone, with no wear: a floor, and no thing | `[EXISTS]` |
| Fire *(Rev 11)* | `build fire`: 2 `wood`; `feed fire`: 1 `wood` for two game hours — **the first sink for wood that is not a made thing** | burns out, or rain and snow put it out; its ash is swept six game hours later, `Fire.crumble()`, and leaves nothing. The flint is carried and not used up, so the registry's *fire-starting* is a use and not a sink | `[EXISTS]` |
| Drink (charge-based) | craft (waterskin) *(Rev 12: and the leather waterskin, `LeatherWaterskinRecipe`: leather, twine; learned)* | drink decrements charges → delete at 0 *(Rev 12: not so: at 0 the vessel is empty and is kept, to be filled again. **Its sink is wear:** each fill, by `refill` at a source or by `pour` from another vessel, takes 8 of its `condition`, and one filled again when `condition` is at 0 splits, `delete()`. Not mendable. `disassemble` takes the leather one and refuses the gourd, whose recipe is ungated)* | `[EXISTS]` |
| Leather bucket *(Rev 12)* | `LeatherBucketRecipe`: 2 `leather`, 2 `stick`, `twine`; learned; the needle as its tool | as the leather waterskin's: wear at each fill, then the split; `disassemble`. Drunk from straight it spills three draughts for each one swallowed, which wastes water and wears nothing | `[EXISTS]` |
| Scroll | `inscribe` → `spawn("scroll")`, consumes 1 cloth | `learn` → `delete()` (one-shot read) | `[EXISTS]` |
| Book | `scribe` → `spawn("book")`, consumes 2 cloth + 1 twine | `learn` wears it (G.3) → break (lingers), as crafted items | `[EXISTS]` |
| Corpse | death → `create_object` | harvest-then-delete + tickerless decay → `delete()` *(Rev 6: the carcass only. Since Stage 5 slice DL, `Corpse.crumble()` moves what a body held to its room and deletes nothing else (DL1, `typeclasses/corpse.py:176`), so a body is no longer the sink for the items in it — nor for the arrows the Projectile note counted on (Projectile Design Rev 2). What ends an item that lies is open: Combat Design OQ-DL1, BACKLOG* Decay for an item that lies*.)* | `[EXISTS]` |
| Close weapons and the shield *(Rev 5)* — club, quarterstaff, spear, stone knife, stone axe, target shield | their recipes (`crafting_base.py::do_craft`), the start condition set by the quality (GR) | **use:** a blow that lands wears the weapon by 1, and a parry that meets one wears the parrying item by 1 (`gear.wear_weapon`, GR19, from `fight.exchange`); a fumble's *Damage Weapon* deals the striking item's dice to the fumbled item's Hit Points, its Armour Points ignored (`gear.damage_weapon(…, ignore_ap=True)`, ML-T21, OQ-ML6) → broken (lingers); `repair` and `disassemble` as crafted items. A dropped weapon (*Drop Weapon*) stays on the floor for whoever takes it (MLD1): a transfer, not a sink | `[EXISTS]` |
| The sling and its bullet *(Rev 8)* | the sling: `SlingRecipe` (leather; the knife as its tool), its start condition set by the quality; the bullet: `SlingBulletRecipe`, one lump of `clay` rolled by hand into a batch that follows the craft (PJ7 (3), PJD9) — a fumble 2, a failure 5, a success 10, a critical 10 and one more for every hundred of the modified skill | **the bullet: its use.** Every shot deletes the bullet it looses, hit or miss (`fight.exchange`, PJ9; `gear.AMMUNITION`'s `spent`) — the first goods with no wear and no repair, spent whole. **The sling:** worn by 1 at every loosing, hit or miss (`gear.wear_weapon`, PJ10 (1)), and struck by a fumble's *Damage Weapon* as a close weapon is → broken (lingers); `repair` with leather and a knife (GR24), `disassemble` as crafted items. The sling is never a club: `attack` with it alone in hand strikes Unarmed, and the attacker is told so (OQ-PJ2, PJ-T23) | `[EXISTS]` |
| Healer's kit *(Rev 4)* | the gated `HealersKitRecipe` (leather, 2 bandage, twine, bone; the needle as its tool), its start condition set by the quality | wear 10 per operation, won or lost → broken; **not mendable**; `disassemble` → `delete()` (which teaches the recipe, from a spent kit too) | `[EXISTS]` |

*The **goods** sink is wear, not any coin cost — `resources → craft → use → wear →
repair → destroyed` is the canonical lifecycle and the primary sink for goods
(Economic Philosophy, principle 3). Repair extends an item's life but never
removes the need for new production; that continuous demand is the point.*

### `[SINK BLOCKED]` — makeable (eventually) but no consumer yet

From `docs/crafting/PolishedWorld_Crafting_Decomposition.md` (Example A). These
aren't orphans (materials); they're *finished goods* whose use-system is unbuilt:

| Finished good | Needs (to have a use) |
|---|---|
| Sword / weapons | combat/wielding system (Stage 5) *(Rev 5: built for the stone-age weapons — wielding at GR, close combat at ML, merged as `bdf70be`; their row is in the Finished-goods ledger. A sword still waits for metal, BACKLOG* Metal tools + craft-station / forge*.)* |
| Armour (mail, plate) | combat + armour-layering resolve |
| Lantern, glass bottle | light system + glassblowing |
| Bow *(Rev 8)* | arrows: the bow is made (`BowRecipe`, wood and twine) and held as a weapon, and a shot with it is refused, none being made (`fight.cannot_shoot` reading `gear.any_of_kind`; `help shooting` says so); BACKLOG *Arrows: a feather, a bird, a fletcher* |

*Don't build these until their consumer exists — the decomposition surfaces the
block so effort isn't spent making dead items.*

---

## Abstract-resource ledger

Non-item flows — where long-term balance actually lives.

| Resource | Source | Sink | Status |
|---|---|---|---|
| Recipe knowledge | learn (scroll/book/teach); profession grants at chargen | none — permanent, nothing un-learns | `[EXISTS]` (sink intentionally absent) |
| Survival gauges (hunger/thirst/fatigue) | restore: eat / drink / rest *(Rev 16: to Winded)* / sleep, and time away as sleep | deplete: `survival_ticker` (global) | `[EXISTS]` |
| Buffs (Starving, Dehydrated, thermal, tool bonus) | condition onset / tool use | condition clear / duration | `[EXISTS]` |
| Skill (`craft` etc.) | `improve_skill_on_use` (on use) | none — permanent | `[EXISTS]` |
| **Currency (gold/silver/copper)** | `MINT_SOURCES` = `crypto_exchange` (GameGold→gold 1:1) + `admin_correction` (repairs the exchange path; ledgered and audited identically, never a grant). Faucet **transfers out of the Treasury**, never mints | `BURN_REASONS`, the same pair. Gold never decays. **Death-drop is Stage 5** — Stage 4 keeps the wallet through death (S4-3) *(Rev 6: built at Stage 5 slice DL — a death moves the whole wallet into a `CoinPile` in the body. Every road a pile takes is a transfer: into the body, into a taker's wallet at `get`, and to the Treasury when it is deleted (the `sweep`, DL4), which is no burn and is written to the activity log, not to the ledger (S4-4). The audit counts a pile as a holder)* | `[EXISTS]` — wallet, ledger, audit shipped Stage 4; the exchange itself is `[BLOCKED: Stage 8]` |
| GameGold | PoS block reward (blackcoin-more fork) | exchange → in-game gold | `[BLOCKED: Stage 8]` |

---

## Pillar-1 audit (the payoff)

The per-batch version of this already exists — the integrity checklist in
`docs/crafting/deer_batch_gold_standard.md` ("every part has a sink; every
`consumable_tags` has a source"). This section is the *whole-economy* roll-up.

- **Orphans (source, no sink):** none (`orphan_materials()`, Rev 3).
  `raw_hide` cleared when `LeatherRecipe` was ratified (DECISION #2, soft
  hand-craft); `feather` and `tusk` are DATA with no harvest creature yet, so
  they cannot be orphans until something yields them.
- **`[SINK BLOCKED]` finished goods:** swords/armour/lanterns — gated on Stage 5
  combat + glassblowing. Tracked, not built.
- **Fountains (sink, no source):** none in built systems.
- **A made thing with no sink** *(Rev 11)*: the drying rack. It costs four sticks and two twine once and dries for ever, which bounds what the rack adds to the demand for twine at one for each player who wants one. Written down at FO-T8 (`world/prototypes.py`, `DRYING_RACK`) and left to Decay Design's step 3, where what stands out in the weather wears (Food Decomposition §12, point 4).
- **Items that lie on a floor have no sink yet** *(Rev 6)*. Until Stage 5 slice
  DL a body that crumbled deleted everything it held — the one end for an item
  nobody used. DL1 (Adam's decision) leaves it in the room, for whoever finds
  it, and the sink is to be wear and weather on what lies out (BACKLOG *Decay
  for an item that lies*; Combat Design OQ-DL1). Until then a floor only gathers. *(Rev 11: food
  is the first that ends where it lies, and a fire's ash; nothing else does yet.)*
- **Currency is a pegged, single-mint currency board — its source/sink is owned
  by the economy docs, not this ledger** (delegated the same way materials are
  delegated to the registry). The canonical treatment lives in
  `docs/PolishedWorld_Economic_Philosophy.md` (principles 4–5) and
  `docs/PolishedWorld_GameGold_Economy.md` (`CurrencyHandler.add`, faucet).
  The operative facts this row defers to:
  - **One mint point:** gold is created *only* at the crypto_exchange
    (GameGold→gold 1:1). No monster-drop / quest / NPC gold. The faucet is
    **not** a second mint — it *transfers out of the Treasury* (S4-1), which is
    why an empty Treasury makes the faucet dry rather than inflationary. This is
    what keeps every gold auditable back to a real exchange.
    ⚠️ `MINT_SOURCES` also contains **`admin_correction`**, which repairs the
    exchange path when a settlement goes wrong: the same door used to fix the
    door, ledgered and audited identically, and never a grant mechanism.
    `BURN_REASONS` carries the same pair. Recording it here so this ledger does
    not claim a tighter guarantee than the code provides.
  - **Circulation is not a sink.** Repairs, rent, station fees, food — these
    *move* gold (they're another player's income), they don't destroy it. Do not
    file them as sinks (my earlier draft did — corrected). **Barter settlement
    belongs in this category too**: a trade that swaps a sword for five silver
    is a transfer, which is exactly why it is deliberately *not* ledgered
    (S4-4). The ledger holds mint and burn only; what proves nothing was created
    is the invariant `Σ(wallets) + Treasury == Σ(mint) − Σ(burn)`, not a
    transaction history.
  - **One true exit only:** exchanged back to GameGold — the single intentional
    burn, matching the single mint point. **Gold never decays.** Unlike goods,
    currency does not weather away.
    ⚠️ **The death-drop is intent, not current behaviour.** Stage 4 keeps the
    wallet through death (**S4-3**); gold dropping to the room needs `CoinPile`,
    which is Stage 5. When it lands it arrives as a **potential second sink that
    must not become one** — `PlayerCorpse` deletes all contents at expiry, so a
    `CoinPile` inside a rotting corpse would be an unlogged burn and would break
    the invariant above. Tracked in `docs/BACKLOG.md`; flagged here because a
    silent second sink is precisely the class of bug this ledger exists to catch.
    *(Rev 6: closed. The pile guards itself: `CoinPile.at_object_delete`
    moves its coin to the Treasury before any deletion, and refuses the
    deletion when no Treasury is found (DL-T2), so no cleanup path is an exit.
    A crumbling body leaves the pile in its room (DL1). DL-T6's protocol read
    `@economy audit` as *OK (delta 0)* after two deaths, a taking and a crumble.)*
  - The real inflation lever is the chain's emission (1 coin/block), *outside* the
    game by design. There is no in-game knob, and that is correct.

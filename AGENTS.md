# AGENTS.md — PolishedWorld

> **Rev 19 · 2027-01-02** — shelter and sleep, after their merges `1e463d2` (PR #64) and `68ea5e9` (PR #65; `docs/PolishedWorld_Sleep_Decomposition.md` Rev 12, NI-T11a). §3's table gains **`Tent`** and **`Bedroll`**, one prototype each and none for you to author. Every typeclass `world/prototypes.py` names has a row. Nothing else changes.
> **Rev 18 · 2026-12-26** — fishing, after its merge `d84f6ec` (PR #57; `docs/PolishedWorld_Fishing_Decomposition.md` Rev 20, FI-T19a). §3's table gains **`Fish`** and **`FishingGround`**, neither for you to author: a species is a row in `world/fish_data.py` beside its prototype. `Food`'s row gains the two keys every food has had since the food's merge, and `ResourceNode`'s two that a node may set, `yield_count` and `stock_lines`. Every typeclass `world/prototypes.py` names has a row.
> **Rev 17 · 2026-12-25** — three typeclasses that §3's table lacked, though it says that no other exists: **`Container`**, which the sack, the backpack and the saddlebag have, and **`HealersKit`** and **`DryingRack`**, one prototype each and none for you to author. `Object`'s row no longer names containers. Found at the water vessels' close (`docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 7, VS-T6b); every typeclass `world/prototypes.py` names has a row now.
> **Rev 16 · 2026-12-25** — the water vessels, after their merge `31a838d` (PR #55; `docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 6, VSD2, VS-T6a). §3's table gains **`WaterVessel`**, and `Drink`'s row says what sets the two apart: whether the vessel is made to be drunk from. Neither has a field that says so; the typeclass is the choice. Nothing else changes.
> **Rev 15 · 2026-12-12** — projectiles, after Stage 5's slice PJ (`docs/PolishedWorld_Projectiles_Decomposition.md` Rev 32, PJ-T27b; Combat Design PJ7, PJ8, PJ9). §3 gains two paragraphs: **ammunition** reads a row of its own in `world/gear.py`'s `AMMUNITION` (`kind`, `spent`), as a launcher's `WEAPONS` row names the kind it takes in `ammunition` — both Claude's/Adam's, so an ammunition prototype without its row is a **FLAG**; and goods made or carried in numbers carry their **plural as aliases**, since the counted `get`, `put`, `drop` and `give` find identical things by key or alias. §4 gains a rule: a recipe whose count follows the craft's outcome overrides **`_products_for`** and sets **`card_output`**, which is code and not yours — a brief that asks for one is a **FLAG**; a fixed count still repeats the key in `output_prototypes`. No field of a room's seed is yours, so `start_distance` gets no rule.
> **Rev 14 · 2026-12-08** — dangerous rooms, after Stage 5's slice DR (`docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` Rev 30, DR-T27a; Combat Design DR4, DR6, DR8, DR11). §3.4's example gains the rabbit's **`strike_rank`**, and a rule for the five fields a creature that fights carries — **`temper`**, **`natural_weapons`**, **`athletics`**, **`leaps`** and **`tactics`** — each the book's or Adam's, never yours: a temper is a design choice and a **FLAG**. §3's table and §6's checklist say the same, and §5 gains HTP1's sentence: a part named in a template always yields, so absence is the way to say no.
> **Rev 13 · 2026-12-04** — close combat, after Stage 5's slice ML (`docs/PolishedWorld_Close_Combat_Decomposition.md` Rev 31, ML-T27b; Combat Design ML21). §3.4's example gains **`evade`** and **`combat_actions`**, the rabbit's as it stands (`world/prototypes.py`): the book's printed row, with its page, never worked out from DEX and INT. A rule under it says **both or neither** — `Creature.combat_actions_max()` answers 0 when either is missing, so a creature with one of them does not defend and no test says so — and a creature the book gives no such row is a **FLAG**, as for `con`. §3's table and a line in §6's checklist. Nothing else changes.
> **Rev 12 · 2026-11-26** — creatures, after Stage 5's slice CE (`docs/PolishedWorld_Creatures_Decomposition.md` Rev 9, CE-T8b). §3.4's example is the rabbit as it stands, with **`con`**, which a creature now needs: without it the creature cannot be hurt (CE13) and `TestCreatureCensus` fails. `resilience` is written only where the book's printed value leaves CON × 3 + 10 (CE7), and `natural_ap` is the book's value, since it is read as the creature's armour. An animal the books lack, and a species whose armour differs by Hit Location, are a FLAG. §3's table and §6's checklist say the same.
> **Rev 11 · 2026-11-25** — weapons, after Stage 5's slice GR (`docs/PolishedWorld_Gear_Decomposition.md` Rev 8, GR-T15b). §4's helper is **`_apply_quality_condition`**, renamed at GR-T2 from `_apply_garment_quality`, which no longer exists — a recipe written from the old template would fail with `NameError` at its first craft; the required cases are three, the new one a pure weapon (GR21). §3's table gains **`typeclasses.weapons.Weapon`**, and `Object` is no longer for weapons; a weapon or a piece of armour reads its rules from a row in `world/gear.py`, which is not yours to write, so a prototype without its row is a FLAG.
> **Rev 10 · 2026-11-12** — the opening line names the tone: *cozy dark hard fantasy* instead of *high-fantasy*, and §3's `desc` style points at `docs/PolishedWorld_Tone_Guide.md` §5, which every description you write must follow. Nothing else changes.
> **Rev 9 · 2026-11-04** — the opening line says **Python ≥ 3.12** and names the pinned Evennia 6.1.0 (`requirements.txt`, Launch Minimum L1.1), whose wheel requires it; it said *Python 3.11+*. Nothing else changes.
> **Rev 8 · 2026-10-26** — §4 says **when `_finalize_item` is required, not only when it is forbidden**, and the recipe schema carries **`requires_knowledge` and `min_skill`** (Alpha Content close-out, AC6). AC4.1 found the gap: §4 forbade `_finalize_item` unasked, while every garment output must call `_apply_garment_quality(obj)` — without it a shoddy garment was born at condition 100 while the linen shirt is born at 50. AC5.1 found the schema silent on `min_skill`, which every recipe now declares. The example is `LinenShirtRecipe` as it stands in `world/recipes.py`.
> **Rev 7 · 2026-10-24** — §3 schemas carry `enc` (Alpha Content AC4.0, Decomposition Rev 3): every item prototype has a non-negative int Encumbrance with its rulebook page or Q6 reason; §3.1/§3.2/§3.3/§3.6 examples show it, §3.4/§3.5 say creatures and nodes carry none, and §6 gains the line. Test (g) in `tests/test_material_registry.py` enforces it — it lives on `feature/alpha-content` until that branch merges. §3.6 admits `bottom` and `accessory`, which `CLOTHING_TYPE_ORDERED` already holds. §3.2's `KNIFE` now matches the shipped prototype (`typeclasses.tools.Tool`, not `Object`), and §3's table gains `Tool`, `Scroll` and `Book`, which it had missed. §4: a batch brief that gives `craft_duration` is the request.
> **Rev 6 · 2026-10-14** — §4 recipe schema: `craft_cooldown` → `craft_duration` (Epic A, TA2.2). A craft now takes its time up front, on the shared timed-action slot, and the per-recipe cooldown is gone: one time knob, not two. A recipe that still defines `craft_cooldown` fails `tests/test_craft_command.py`. The template had been stale since TA2.1, which added `craft_duration` without updating it.
> **Rev 5 · 2026-08-03** — §8 gains a pointer to `docs/PolishedWorld_Core_Instructions.md` (Rev 3), which is where Claude's own delivery contract lives. Deliberately **not** added to §7 Working style: §7 addresses you, a content-generation agent, and a requirement about step-by-step teaching walkthroughs and in-game test protocols is noise there. §8 is already the "who owns what" section, so the cross-reference belongs in it and nowhere else.
> **Rev 4 · 2026-08-02** — §0A gains the counterpart to Rev 3's separator fix: `.call()` does **not** run command locks, so a test asserting that an unprivileged caller is refused passes *vacuously* — the command simply runs. Permission tests use `Command.access(caller, "cmd")`. Pointer added to Evennia Reference §11.26.

> **Rev 3 · 2026-07-30** — §0A `.call()` constraint **corrected**: the multi-message separator is `|`, not `||`. `EvenniaCommandTestMixin.call()` sets `msg_sep = "|" if noansi else "||"` and `noansi` defaults **True**, so the documented `||` only applies to the non-default `noansi=False` path — as written the rule pointed at a form that fails under the settings every suite in this repo actually uses. Added the `msg={receiver: expected}` dict form (the only way to assert a two-party command) and a pointer to Evennia Reference §11.24 for the `char2`-cannot-be-puppeted fixture trap, which silently turns a happy-path test into a refusal test.
> **Rev 2 · 2026-07-26** — added §0A (unit-test scope: `tests/` only, green-test guard); added `tests/` to the §0 write-scope.
> **Rev 1 · 2026-07-01** — added §9 (documentation version-header convention).
> **Canonical:** `AGENTS.md` @ G0dlet/PolishedWorld — git wins.

You are a code agent working in **PolishedWorld**, a cozy dark hard fantasy sandbox-survival
MUD built on the **Evennia** framework (6.1.0, pinned; Python ≥ 3.12) using the **Mongoose Legend**
(d100 percentile) ruleset.

Your job in this repo is **content data generation**: producing prototypes,
crafting recipes, harvest tables and material chains that follow the *exact*
existing conventions. You are NOT here to design systems or write game logic.
Read this whole file before writing anything.

---

## 0. SCOPE — read this first

### You MAY edit only these files:
- `world/prototypes.py` — item / creature / resource-node prototypes (data dicts)
- `world/recipes.py` — one-line `MongooseCraftRecipe` subclasses (data only)
- `world/harvest_templates.py` — the `HARVEST_TEMPLATES` data dict
- `tests/` — unit-test modules (`tests/test_*.py`), under the strict rules in §0A.
  You may CREATE new test modules and edit ones you created. You may NOT touch a
  test module hand-written by Claude/Adam unless explicitly asked.

### You MUST NOT, under any circumstances:
- Create or edit any file under `typeclasses/` (Creature, Corpse, Food, Drink,
  Clothing, ResourceNode, etc. already exist — you only *reference* them).
- Create or edit anything under `commands/`, `server/`, `world/crafting_base.py`,
  `world/skillcheck.py`, `world/gametime_utils.py`, or any Script/hook code.
- Invent Evennia methods, attributes, typeclasses, or settings keys.
- Change game balance with novel numbers (new difficulty bands, regen rates,
  quality thresholds, warmth values) without it being explicitly requested.

### When you hit a wall — STOP and flag, do not improvise
If a requested item needs something that does not yet exist (a new typeclass, a
new attribute on a typeclass, a new crafting skill, a new `clothing_type`, a new
quality rule), **do not invent it**. Stop and write a short note:

```
FLAG: "<item>" needs <X> which does not exist yet (no <typeclass/attr/skill>).
This is a design/code change, not data. Leaving it out — needs Claude/Adam.
```

The human will get the missing piece implemented, then ask you to add the data.

---

## 0A. Writing unit tests (`tests/` only)

A second, separate job: replicating unit-test coverage across the codebase. This
is code, not data, so it carries its own hard rules. The production-code boundary
in §0 is UNCHANGED — writing a test NEVER licenses editing the thing under test.
Tests may *reference* (import) anything in `world/`, `commands/`, `typeclasses/`;
they may not *edit* it.

### The template is the law
`tests/test_knowledge.py` is the **golden reference**. Copy its shape for every
new test module — do not invent a different style:
- Use the **lightest base class** that works: `EvenniaTestCase` for pure
  functions with no db; `EvenniaTest` when you need `.char1`/rooms/objects;
  `EvenniaCommandTest` when you drive a Command through `.call()`.
- **Pin the typeclass** you depend on (`character_typeclass =
  "typeclasses.characters.Character"`), don't trust a settings default.
- If you define `setUp`, call `super().setUp()` — the base class builds fixtures.
- For commands, assert the **message AND the side-effect** (object created /
  consumed, tag added), never just the text.
- Keep the **WHY comments**. A test nobody understands is a test nobody trusts.

### Test behaviour, not implementation — read the same attribute the code reads
Assert what the code should DO, not a restatement of how it does it. Critically:
if the production code reads `trait.current`, the test asserts against `.current`
— **never** `.value` (and vice-versa). Asserting the wrong attribute bakes a bug
in as "expected behaviour" and is worse than no test. Where a design choice
hinges on one attribute (e.g. `world/knowledge.py`'s current-not-value rule),
write the test that FAILS if someone swaps it.

### Green before commit — non-negotiable
Run the suite with the game's own settings and paste the result line:

```
evennia test --settings settings.py .
```

The `--settings settings.py` flag is mandatory — without it the runner uses
Evennia defaults, the custom Character typeclass never loads, and every test
errors. A red or errored suite is **never** committed.

### Same integrity discipline as §1 rule 3
Every method, attribute, Command, prototype or recipe a test references must
exist in the **actual repo file** — confirm by `grep`, not from an example you
were shown. A test that calls a method that isn't there is a broken commit, the
same as a recipe outputting a missing prototype.

### When a test can't be written cleanly — STOP and FLAG
If code looks buggy, or can't be tested without a fixture/behaviour that doesn't
exist, do NOT edit `world/`, `commands/`, `typeclasses/`, or `server/` to make it
pass, and do NOT invent a workaround:

```
FLAG: cannot test "<thing>" — <needs X that doesn't exist / code looks buggy>.
This is a code/design change, not a test. Needs Claude/Adam.
```

### Constraints
- **`tests/` is the only writable location for test code.** Never drop a
  `test_*.py` inside `world/`, `commands/`, etc.
- **No new test dependencies.** Use `evennia.utils.test_resources` and stdlib
  `unittest` asserts only.
- For a Command that emits several `.msg()` calls **to the same receiver**, join
  the expected fragments with `|` in `.call(msg=...)` — **not** `||`. The runner
  sets `msg_sep = "|" if noansi else "||"` and `noansi` defaults `True`, so `||`
  is only correct if you explicitly pass `noansi=False`. Verified in
  `evennia/utils/test_resources.py`.
- For a command that messages **more than one receiver** (a payment, a trade, a
  room broadcast), pass a dict: `.call(cmd, args, {obj_a: "...", obj_b: "..."})`.
  A plain string only ever asserts against one receiver, so a two-party command
  tested with a string silently leaves half its output unchecked.
- Matching is `.startswith()` on ansi-stripped output, so an expected string that
  is a *substring* but not a *prefix* fails. Omit `msg` entirely to skip the
  assertion and inspect the return value instead.
- ⚠️ In the stock `EvenniaTest` fixture, `self.char2` **cannot be paid, taught or
  otherwise treated as a played character** without extra setup — see Evennia
  Reference §11.24. The failure is silent.
- ⚠️ **`.call()` does not check command locks.** It runs `at_pre_cmd()` then
  `func()` with no `access()` call anywhere, so a test that asserts "an
  unprivileged caller is refused" written with `.call()` passes **vacuously** —
  the command executes, and the assertion measures its output rather than the
  refusal. Test the lock the way the cmdhandler does:
  `self.assertFalse(CmdThing().access(self.char2, "cmd"))`. See Evennia
  Reference §11.26.
- **Commit convention:** `test(<area>): <what>`, e.g.
  `test(knowledge): cover the inscribe/learn scroll channel`.

---

## 1. Golden rules (these never bend)

1. **Read before you write.** Always open `world/prototypes.py`,
   `world/recipes.py` and `world/harvest_templates.py` and copy the style of the
   nearest existing entry. Match it exactly — naming, key order, comment style.
2. **Never invent Evennia paths.** Only use a `typeclass` string that already
   appears in an existing prototype (see the table in §3). If you need a new one,
   FLAG it.
3. **Cross-file integrity is mandatory.** Every reference must resolve (see §6).
   A recipe that outputs a prototype that doesn't exist is a broken commit.
   "Resolve" means the target is present in the **actual repo file you can open** —
   verify it by searching that file (e.g. `grep` `world/prototypes.py` for the
   `prototype_key`). A worked example you were handed is a *style* reference only;
   it is NOT proof the thing exists in the repository. If a dependency lives only
   in an example and not in the repo, treat it as missing and FLAG it.
4. **Economy: every item needs a SOURCE and a SINK — tools included.**
   PolishedWorld has a 100% player-driven economy — **no NPC vendors**. The only
   valid source is a gather/harvest or a crafting recipe (never a vendor, never a
   `value`/price field). Every item, *including crafting tools*, must trace back
   to gatherable base materials through a realistic chain (see §1A) and carry a
   one-line comment naming its source and its sink. If you can't name a sink — or
   a realistic chain down to a base material — FLAG it.
5. **Never use the `|` character** in any `desc`, `key`, `alias`, or message
   string. Evennia's parser reads `|` as a colour/markup prefix (`|r`, `|/`,
   `||`, ...). Use a real em-dash (—) or words instead.
6. **English only** in code, keys, comments, descriptions, and commit messages.
7. **Multiplayer mindset.** This is data, but the data feeds a 10+ player server.
   Don't add anything that implies per-object timers or global mutable state —
   that's the typeclass layer's job, not yours.

---

## 1A. Sourcing from the rulebooks & crafting completeness

### Where content comes from
Items, materials and creatures are drawn from **Arms of Legend** (items,
materials, crafting rules, Item Quality) and **Monsters of Legend I & II**
(creatures and what they yield). From those books, take:
- the item / material identities and their realistic real-world makeup;
- the Mongoose Legend **Item Quality** bands (superior / serviceable / poor /
  shoddy) — already encoded by `_finalize_item` (see `WaterskinRecipe`).

Do **NOT** import the books' trade economy: no `value`/price fields, no
"availability by settlement size", no vendor, shop or merchant data. The only
legitimate source of any item is a **gather/harvest** (a `ResourceNode` yield or
a creature part) or a **crafting recipe**. If you're about to write a price, a
`value`, or anything a shopkeeper would use — stop. It does not belong here.

### Material vocabulary is governed by the registry
`world/material_registry.py` is the **single source of truth for crafting
material tag-keys**. Read it before adding any material. Reuse a registered
tag-key (e.g. a hide part is always `raw_hide`, a bone part is always `bone`) —
do not coin a variant. The registry's `FORBIDDEN_VARIANTS` lists the wrong names
and their canonical replacements (`pelt`/`hide`/`skin` → `raw_hide`, etc.); those
words are fine as prototype *aliases* but never as tag-keys. Introducing a **new
shared material** is a curated decision — FLAG it for Claude/Adam; do not invent
the tag-key yourself. (Per-creature food byproducts like `venison` are not shared
materials and are not registered — but their shared parts must reuse registry
tag-keys.) A generator may reference a material only when its registry status is 
EXISTS. Materials marked DATA, BLOCKED or DECISION are not in the 
repo yet — reference one only if the current batch is the one creating it; 
otherwise FLAG it.

### Everything is crafted, from base material up — tools included
Every finished item, **including crafting tools** (knife, needle, awl, …), must be
craftable from gatherable base materials through as realistic a chain as possible.
No item may have "spawned" or "given" as its only source.

- Model the **full real process; never collapse stages.**
  - Good: `raw_hide → leather (tanning) → leather boots (cut & stitch)`
  - Bad: `raw_hide → leather boots` (skips tanning)
  - Good: `iron ore → iron ingot (smelt) → blade blank (forge) → knife (haft)`
  - Bad: `iron ore → knife`
- The base of every chain is a **gatherable raw material** (a `ResourceNode`
  yield or a creature harvest part). Trace every chain back to one.
- Because all recipe tools are *optional* (+20 with / −20 improvised), no chain is
  ever hard-locked: a primitive item is always hand-makeable at a penalty. That
  is how the tool bootstrap is solved — a bone needle or a stone knife can be made
  by hand, and then eases the crafts that follow.

### When a realistic chain outruns what exists — FLAG the step
A faithful chain may need a step the game can't model yet (a smelting furnace, a
forge station, a heat source, a new process or typeclass). Build the chain in data
**as far as existing typeclasses and materials allow, then FLAG the first missing
step and stop** — do NOT shortcut past it, and do NOT invent a station/typeclass
to bridge it.

```
FLAG: realistic "<item>" chain needs a <smelt/forge/...> step with no support yet
(no furnace/forge station or process). Chain stops at <last buildable step>.
Needs Claude/Adam (design + code), not data.
```

This is expected and useful — it surfaces which subsystems must be built before a
branch can be filled. Soft crafts (fibre/cloth, hide/leather, bone, wood) are
largely buildable now; metal and other heat/station-dependent branches will mostly
FLAG until their systems exist.

---

## 2. Naming conventions (verbatim from the codebase)

| Thing | Convention | Example |
|---|---|---|
| Prototype variable | `UPPER_SNAKE_CASE` module global | `RABBIT_MEAT` |
| `prototype_key` | lowercase, matches the variable | `"rabbit_meat"` |
| `key` (display name) | lowercase noun phrase | `"raw rabbit meat"` |
| Recipe `name` | lowercase, **spaces** not underscores | `"linen shirt"` |
| `output_prototypes` entry | the lowercase `prototype_key` | `"linen_shirt"` |
| Crafting-material tag-key | lowercase, the thing recipes match on | `"raw_hide"` |
| Harvest-template key | lowercase, == creature's `harvest_template` | `"rabbit"` |

`desc` style: in-world, evocative, present tense, describes the object itself (not
"you see..."), and follows `docs/PolishedWorld_Tone_Guide.md` §5 — senses first,
concrete objects, few adjectives, no meta words or numbers. Long descs use parenthesised string concatenation, e.g.:

```python
"desc": (
    "A raw animal hide, fur still on and the underside damp. Untreated it "
    "will spoil; tanned, it becomes leather fit for working."
),
```

---

## 3. Prototype schemas (`world/prototypes.py`)

Only these `typeclass` strings exist — never use any other without FLAGging:

| typeclass | Use for | Required / common keys |
|---|---|---|
| `typeclasses.objects.Object` | inert items and materials | `tags` |
| `typeclasses.containers.Container` | what other things are put in, as the sack and the backpack; it refuses another container | `capacity`, the ENC it holds, with the book's page |
| `typeclasses.tools.Tool` | crafting tools that wear down (an `Object` with `condition`) | `tags` (`crafting_tool`) |
| `typeclasses.weapons.Weapon` | weapons and shields that are not tools (an `Object` with `condition`); only with a row in `world/gear.py` (below) | `repair_materials`, `repair_tool_tag` |
| `typeclasses.consumables.Food` | edible | `restore_amount`, `consume_message`; `shelf_life`, the effective game hours it is fresh, and `stage_lines`, its three stages in words |
| `typeclasses.consumables.Fish` | a caught fish, and the dried and the roast one — the existing prototypes only; never author one: a species needs its row in `world/fish_data.py` too, and its numbers are Adam's | — |
| `typeclasses.consumables.WaterVessel` | a vessel that carries water and is not made to be drunk from, as the leather bucket: drunk from straight, it spills three draughts with each one swallowed | `charges`, `max_charges`, `refillable` |
| `typeclasses.consumables.Drink` | a vessel made to be drunk from, as the waterskins: a `WaterVessel` that spills nothing | `charges`, `max_charges`, `restore_amount`, `refillable` |
| `typeclasses.clothing.ClothingWithBuffs` | wearables | `clothing_type`, `warmth` |
| `typeclasses.creatures.Creature` | huntable fauna | `siz`, `con`, `harvest_template`, `evade` and `combat_actions` (both or neither), `strike_rank`; for one that fights `temper`, `natural_weapons`, `athletics`, `leaps` and `tactics` (§3.4), optional `natural_ap`, `resilience`, `flee_skill` (§3.4) |
| `typeclasses.resources.ResourceNode` | gatherable node | `resource_type`, `max_yield`, `regen_interval`, `available`, `yield_prototype`; optional `yield_count`, how many one forage gives (1 without it), and `stock_lines`, four lines from none to many |
| `typeclasses.resources.FishingGround` | a place to fish — the existing `fishing_ground` prototype only; never author one | — |
| `typeclasses.healers_kit.HealersKit` | the healer's kit — the existing `healers_kit` prototype only; never author one | — |
| `typeclasses.drying_rack.DryingRack` | the drying rack — the existing `drying_rack` prototype only; never author one | — |
| `typeclasses.shelter.Tent` | the tent, which is pitched — the existing `tent` prototype only; never author one | — |
| `typeclasses.bedroll.Bedroll` | the bedroll, which is slept on — the existing `bedroll` prototype only; never author one | — |
| `typeclasses.scroll.Scroll` | recipe scrolls — the existing `scroll` prototype only; never author one | — |
| `typeclasses.books.Book` | recipe books — the existing `book` prototype only; never author one | — |

Every prototype has: `prototype_key`, `typeclass`, `key`, usually `aliases` and
`desc`.

A weapon or a piece of armour reads its rules — damage, hands, Armour Points,
layer, locations — from a row in `world/gear.py` (`WEAPONS`, `ARMOUR`), keyed by
its `prototype_key`. That file is not yours (§0): a weapon or armour prototype
whose row does not exist is a FLAG. Claude/Adam add the row; then you add the
data. (The stone knife and the stone axe are weapons with a row and stay
`Tool`s.)

**Ammunition reads a row of its own** *(Rev 15)*. A launcher's `WEAPONS` row names
the kind it takes (`ammunition`: `"bullet"`, `"arrow"`), and each piece of
ammunition is found by its `prototype_key` in `world/gear.py`'s `AMMUNITION`, which
gives its kind and whether a shot spends it (`"sling_bullet"`: `bullet`, spent).
Ammunition is not a weapon, so the rule above does not catch it: an ammunition
prototype whose `AMMUNITION` row does not exist is a FLAG, and so is a launcher
whose kind has none. Claude/Adam add the rows; then you add the data. A variant
of a kind (a fired or a stone bullet) is a row and a prototype of its own.

**Goods made or carried in numbers carry their plural as aliases** *(Rev 15)*:
`"aliases": ["bullet", "bullets", "sling bullets"]`, so that `get 5 bullets`
finds them. The counted `get`, `put`, `drop` and `give` take one of many only when
every match answers to the first match's key, as its key or an alias (Evennia
Ref §32); two items that must not be counted together need different keys.

Every **item** prototype — everything except a `Creature` and a `ResourceNode` —
also carries `enc`: its Legend Encumbrance as a non-negative `int` (`0`, `1`,
`2`; never `True`, `"1"` or a float), with a comment naming where the number
came from — the Legend core or *Arms of Legend* page (`# AoL p. 29: Tent, 4
person, ENC 2`) or, where the books give none, the Q6 reason (`# Q6: Legend core
pp. 98-100 give clothing no ENC`). An item the books list as "—" (too light to
score) is `0`; Legend counts 20 such items as 1 ENC, and that counting belongs
to the weight mechanic, not to you. An ENC that neither the books nor your batch
brief gives is a FLAG, not an estimate. Test (g) in
`tests/test_material_registry.py` fails any item prototype without a valid `enc`.

### 3.1 Crafting material (consumed by recipes)
```python
RAW_HIDE = {
    "prototype_key": "raw_hide",
    "typeclass": "typeclasses.objects.Object",
    "key": "raw hide",
    "aliases": ["hide", "pelt"],
    "desc": "A raw animal hide, fur still on...",
    # tag-key "raw_hide" is what recipes list in consumable_tags. SOURCE: H5
    # rabbit harvest. SINK: the tanning recipe consumes it into leather.
    "tags": [("raw_hide", "crafting_material")],
    "enc": 0,   # Q6: at least the leather it is tanned into (leather ENC 0)
}
```

### 3.2 Crafting tool (matched, NEVER consumed; optional with a penalty)
```python
KNIFE = {
    "prototype_key": "knife",
    "typeclass": "typeclasses.tools.Tool",
    "key": "knife",
    "aliases": ["blade"],
    "desc": "A simple bladed knife, handy for shaping and cutting.",
    "tags": [("knife", "crafting_tool")],   # category MUST be crafting_tool
    "enc": 0,   # Legend core p. 106: Knife, ENC "—" -- too light to score
}
```

### 3.3 Food
```python
RABBIT_MEAT = {
    "prototype_key": "rabbit_meat",
    "typeclass": "typeclasses.consumables.Food",
    "key": "raw rabbit meat",
    "aliases": ["meat", "rabbit meat"],
    "desc": "A portion of raw, dark rabbit meat...",
    "restore_amount": 15,   # hunger restored; raw small-game stays modest
    "consume_message": "You eat {key}. Gamey and tough raw, but it helps.",
    "enc": 0,   # Q6: food carries no ENC (Legend core p. 111)
}
```

### 3.4 Creature
No `enc`: a creature is not an item (its harvested parts are, and carry their own).
```python
RABBIT = {
    "prototype_key": "rabbit",
    "typeclass": "typeclasses.creatures.Creature",
    "key": "rabbit",
    "aliases": ["bunny", "coney"],
    "desc": "A small wild rabbit...",
    "siz": 4,                       # Mongoose Legend SIZ; drives harvest yield
    # con 4 is the hawk's (Monsters of Legend p. 113: CON 2D3, average 4): the
    # books have no rabbit (pp. 103-122), and the hawk is the only wild animal
    # of its size. With siz 4: 4 General Hit Points, a Critical Wound rating
    # of 2 and Resilience 22 (Creatures CE2, CE7; world/creature_wounds.py).
    "con": 4,                       # REQUIRED: the book's average, with its page
    # Evade 90 % and 4 Combat Actions are the hawk's row too (Monsters of
    # Legend p. 113), printed and not worked out: the core rule (DEX 29,
    # INT 4) would give 3. The fight reads them (Close Combat ML2); the hunt
    # does not, and rolls against flee_skill.
    "evade": 90,                    # the book's printed Evade %, with its page
    "combat_actions": 4,            # the book's printed Combat Actions, same row
    # Strike Rank +19 is the hawk's too (p. 113): without it a creature has
    # no opening, so it neither flees an attack nor makes one (DR-T10).
    "strike_rank": 19,
    "harvest_template": "rabbit",   # MUST be a key in HARVEST_TEMPLATES (§5)
    "tags": [("rabbit", "creature")],
    # Omit flee_skill to take the Creature default (30). Omit natural_ap only
    # where the book gives the species no armour (default 0), and resilience
    # unless the book's printed value leaves CON x 3 + 10.
}
```

- **`con` is required:** a whole number above 0, the book's average for the
  species (*Monsters of Legend* p. 11), with its page in a comment. A creature
  without it cannot be hurt — its door refuses with `ValueError` (Creatures
  CE13) — and `TestCreatureCensus` in `tests/test_creature_wounds.py` fails.
- **`resilience` only where the book's printed value leaves CON × 3 + 10**
  (*Monsters* p. 12; CE7), with its page. Where the two agree, leave it out:
  the formula is the reader's.
- **`natural_ap` is the book's Armour Points for the species,** with its page.
  It is read as the creature's armour (`armour_points_of`), so a value left out
  is not harmless. A species whose armour differs by Hit Location — the
  minotaur's head, *Monsters* p. 85 — is a **FLAG**: a creature has one figure
  (Combat Design OQ-CE5).
- **An animal the books lack is a FLAG, and you write no prototype for it.**
  Propose the nearest row by size and kind, with its page — the books have no
  rabbit, so it took the hawk's CON (CE2). The choice is not yours: a borrowed
  CON sets the animal's Hit Points, its Critical Wound rating and its
  Resilience, which is to say how it dies.
- **`evade` and `combat_actions` are the book's printed row, both or
  neither** (*Monsters of Legend*, the species' page; Close Combat ML2). Copy
  the printed figures, never the core rule's: the rabbit's DEX and INT would
  give 3 Combat Actions where the book prints 4. A creature with both defends
  in close combat; with neither it does not, and its pool is 0. **With only
  one, it does not defend either** (`Creature.combat_actions_max()` answers 0)
  **and no test fails** — so never write one without the other. A species
  whose page prints no Evade or Combat Actions is a **FLAG**.
- **`strike_rank` is the book's printed Strike Rank,** with its page. Without
  it a creature has no opening: it neither flees when attacked nor attacks
  (Dangerous Rooms DR-T10, DR-T13).
- **A creature that fights is Adam's choice, never yours.** `temper: True`
  makes a species go for every player it sees (Combat Design DR4) — a
  **FLAG**, whatever the book says of the animal. The wolf (`WOLF` in
  `world/prototypes.py`) is the example. Such a species also needs
  `natural_weapons` — the book's rows, `{name: {"skill", "damage",
  "size"}}`, or it cannot strike (DR-T9) — and `tactics: "aggressive"`
  when it has two Combat Actions or fewer, or it almost never strikes
  (DRD4; `tests/test_wolf.py` fails). `athletics` is the book's figure,
  read for *Knockback* and the leap; `leaps: True` only where the species'
  page prints *Leaping Attack* (DR11).

### 3.5 ResourceNode
No `enc`: a node is not carried (its `yield_prototype` is, and carries its own).
```python
FIBER_PLANT = {
    "prototype_key": "fiber_plant",
    "typeclass": "typeclasses.resources.ResourceNode",
    "key": "fibrous plant",
    "aliases": ["plant"],
    "desc": "A clump of tall, sinewy stalks...",
    "resource_type": "fibres",
    "max_yield": 6,
    "regen_interval": 1800,            # game-seconds per unit
    "available": 6,
    "yield_prototype": "plant_fiber",  # MUST equal an existing prototype_key
}
```

### 3.6 Clothing
`clothing_type` must be one of the existing values:
`fullbody`, `top`, `undershirt`, `shoes`, `hat`, `bottom`, `accessory`. Anything
else → FLAG. (All seven are in `CLOTHING_TYPE_ORDERED` in `server/conf/settings.py`;
`CLOTHING_TYPE_LIMIT` allows one of each except `accessory`, which takes warmth 0.)
`warmth` is a small int (0–3 in current content; novel values → FLAG).
```python
LEATHER_BOOTS = {
    "prototype_key": "leather_boots",
    "typeclass": "typeclasses.clothing.ClothingWithBuffs",
    "key": "leather boots",
    "aliases": ["boots"],
    "desc": "Sturdy boots of oiled leather...",
    "clothing_type": "shoes",
    "warmth": 1,
    "enc": 0,   # Q6: Legend core pp. 98-100 give clothing no ENC
}
```

---

## 4. Recipe schema (`world/recipes.py`)

Recipes are **one-line-config subclasses** of `MongooseCraftRecipe` (already
imported at the top of the file — do not re-import or redefine it).

```python
class LinenShirtRecipe(MongooseCraftRecipe):
    """Cut and stitch cloth into a linen shirt."""

    name = "linen shirt"                  # lowercase, spaces
    requires_knowledge = True             # learnable good (the brief says which)
    consumable_tags = ["cloth", "cloth"]  # tag-keys; repeat for quantity
    output_prototypes = ["linen_shirt"]   # prototype_keys that MUST exist
    tool_tag = "needle"                   # crafting_tool tag-key, or None
    craft_duration = 40                   # seconds the craft takes; base is 30
    min_skill = 40                        # Craft floor; the brief gives the rung

    def _finalize_item(self, obj, outcome):
        _apply_quality_condition(obj)     # required: the output is a garment
```

Rules:
- `consumable_tags` lists **tag-keys** (the first element of a
  `crafting_material` tag). Repeat the same key N times to require N units.
- `output_prototypes` gives a fixed count the same way: repeat the key
  (`["bandage", "bandage"]`, two at every attempt). A count that follows the
  craft's outcome is not data *(Rev 15)*: `SlingBulletRecipe` overrides
  `_products_for` and sets `card_output`, and
  `tests/test_craft_batch.py` fails any other recipe whose products differ from
  its list. A brief that asks for one: STOP and FLAG.
- `tool_tag` is a `crafting_tool` tag-key or `None`. Tools are always
  **optional**: present gives +20, improvised (absent) gives −20. Never required.
- `craft_duration` (how long the `craft` command waits before the craft
  resolves) defaults to 30; override only if requested (a batch brief that gives
  one is the request). There is no `craft_cooldown` any more -- do not add
  one: nothing reads it, and a test fails if any recipe defines it.
- `requires_knowledge` and `min_skill` are **given by the batch brief**, never
  chosen: `min_skill` sits on the ladder in
  `docs/PolishedWorld_Alpha_Content_Decomposition.md` (AC5.1 — rungs 0/20/40/60;
  a product never below the recipe that makes its input), and
  `tests/test_min_skill_ladder.py` fails a recipe without its own declaration.
  Write it directly after `craft_duration`. A brief that gives no value: STOP and
  FLAG.
- `_finalize_item` — **required** in three cases, each a one-line call to an
  existing helper and nothing else:
  - the output is a garment (a `ClothingWithBuffs` typeclass) →
    `_apply_quality_condition(obj)`, as above;
  - the output is a weapon that is not a tool (a `Weapon` typeclass) →
    `_apply_quality_condition(obj)`, the garments' table;
  - the output is a tool whose start condition the prototype sets (stone knife,
    bone needle, stone axe) → `_apply_tool_quality(obj)`.

  In every other case do **not** add one unless explicitly asked — it is
  quality-scaling balance logic. If asked, copy the existing `WaterskinRecipe`
  pattern exactly and FLAG any new thresholds. A reviewer checks both
  directions: a garment, weapon or tool recipe without the call is as wrong as a
  `_finalize_item` nobody asked for.

---

## 5. Harvest template schema (`world/harvest_templates.py`)

Add a key to the `HARVEST_TEMPLATES` dict. Decay stages (`FRESH`, `STALE`,
`ROTTING`, `SKELETON`) are already imported at the top — use those names, never
raw ints.

```python
"rabbit": {
    "meat": {
        "skill": "hunting",      # a Character.skills key (e.g. "hunting", "craft")
        "difficulty": 20,        # Legend band: Easy +20, Normal 0, Hard -40
        "yield_divisor": 2,      # units = max(1, SIZ // divisor)
        "max_stage": STALE,      # highest decay stage still harvestable
        "prototype": "rabbit_meat",  # prototype_key that MUST exist in §3
    },
    "hide": {
        "skill": "craft",
        "difficulty": 0,
        "yield_divisor": 3,
        "max_stage": STALE,
        "prototype": "raw_hide",
    },
},
```

**The template is the whole answer, and absence is the way to say no** (Creature
Harvesting HTP1). Every part named yields at least one unit, whatever the SIZ
(`compute_yield` floors it), so a part the species should not give is left out
of its template, never given a large divisor.

Difficulty bands currently in use: **Easy = +20, Normal = 0, Hard = −40.** Use one
of these. A different value is a balance call → FLAG it.

`skill` must be a real character skill. Known-safe values: `"hunting"`, `"craft"`.
Any other skill string → FLAG (it may not be granted at character creation).

---

## 6. Integrity checklist — run this before every commit

After generating, verify each reference resolves and paste the result. For every
"exists" line below, **confirm it by searching the real file in the repo** (open
or `grep` `world/prototypes.py`), not by trusting an example you were shown:

- [ ] Every recipe `output_prototypes` entry exists as a prototype in `prototypes.py`.
- [ ] Every recipe `consumable_tags` entry matches a `("<key>", "crafting_material")`
      tag on some existing prototype (the material's source).
- [ ] Every recipe `tool_tag` (if not None) matches a `("<key>", "crafting_tool")` tag.
- [ ] Every harvest part `prototype` exists in `prototypes.py`.
- [ ] Every harvest part `skill` is `"hunting"` or `"craft"` (else FLAGged).
- [ ] Every creature `harvest_template` has a matching key in `HARVEST_TEMPLATES`.
- [ ] Every creature has a whole `con` above 0 with its *Monsters of Legend* page,
      a `natural_ap` that is the book's, and a `resilience` only where the printed
      value leaves CON × 3 + 10 (§3.4) — or a FLAG for an animal the books lack.
- [ ] Every creature has both `evade` and `combat_actions` from the book's printed
      row, with its page, or neither (§3.4) — never one alone.
- [ ] Every creature has the book's `strike_rank`; no `temper` without Adam's
      word, and none without `natural_weapons` and, at two Combat Actions or
      fewer, `tactics: "aggressive"` (§3.4).
- [ ] Every `ResourceNode` `yield_prototype` equals an existing `prototype_key`.
- [ ] No `|` characters in any string. No new typeclass paths. No invented attrs.
- [ ] No `value` / price / vendor / "availability" fields anywhere.
- [ ] Every new tool has a crafting source tracing to base materials (or it's FLAGged).
- [ ] Every new item has a SOURCE + SINK comment.
- [ ] Every new item prototype carries a non-negative int `enc` with its rulebook
      page or Q6 reason in a comment (test (g) in `tests/test_material_registry.py`).

---

## 7. Working style

- **Batch logically.** Generate a whole chain or a whole creature's parts in one
  pass (e.g. *deer → deer corpse parts → venison + raw_hide reuse → recipes*),
  so style stays consistent and references resolve within the batch.
- **Mirror the nearest example.** When unsure, find the most similar existing
  entry and copy its shape.
- **Atomic conventional commits**, English, one logical addition each:
  - `feat(prototypes): add deer creature and venison/hide parts`
  - `feat(recipes): add fur cloak and wool tunic recipes`
  - `feat(harvest): add deer harvest template`
- After a batch, end with the §6 checklist filled in and any `FLAG:` lines.

---

## 8. How this file is maintained

This file is the authoritative schema. **Claude/Adam own it.** When the game gains
a new attribute, typeclass, `clothing_type`, skill, or convention, Claude will
update the relevant schema section here (or hand Adam a patch). Your job is to
generate data that conforms to the schemas *as written above* — if the data you're
asked for doesn't fit, that's a FLAG, not a reason to extend the schema yourself.

The other half of that ownership is written down too: **Claude's own working and
delivery contract is `docs/PolishedWorld_Core_Instructions.md`** (§Delivery
contract). It governs how features are designed, explained and handed to Adam —
not how content data is generated, so it does not change anything in §0–§7 above.
It is named here so a session handoff can find it without being told.

---

## 9. Documentation version headers

Every Markdown doc in this project (repo **and** any project-knowledge copy) carries
a version header directly under its H1 title, so anyone can tell at a glance whether
they're looking at the latest copy:

```markdown
# <Title>

> **Rev N · YYYY-MM-DD** — one-line changelog of this rev
> **Canonical:** `<path>` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.
```

Rules:

- **Rev** is a monotonic integer, starting at `1`, **`+1` on every content change**,
  never reused. **Date** is that rev's date. **Changelog** is one line describing
  what changed in this rev.
- **Bumping the Rev is a mandatory part of any commit that changes a doc's content.**
  A content diff that does not move the Rev line is a review red flag.
- **No commit SHA in the header** — it is stale-by-construction (the bump commit
  changes the file, producing a new SHA). Rev + date is the human key; `git log` is
  the ground truth.
- A doc not yet in the repo marks Canonical as *"project-knowledge only — not yet in repo."*

This applies to **docs only**. The data files you generate (`world/prototypes.py`,
`world/recipes.py`, `world/harvest_templates.py`, …) are **not** docs and carry no Rev
header. But if you are ever asked to edit a Markdown doc that has one, bump its Rev in
the same commit.

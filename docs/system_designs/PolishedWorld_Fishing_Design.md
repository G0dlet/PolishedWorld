# PolishedWorld — Fishing Design Notes

> **Rev 13 · 2026-12-26** — a dated note, docs only, on `main`, in the commit that closes FI-T18 (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 22), with the Alpha Runbook Rev 43 and README Rev 252: `alpha-20261226` runs on `pw-alpha` since 2026-12-26. No choice changes.
> **Rev 12 · 2026-12-26** — dated notes, docs only, on `main`, in FI-T19a (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 20), with BACKLOG Rev 211 and README Rev 250, after the shore's merge `e21a7ae` (PR #56) and the fish's `d84f6ec` (PR #57, tagged `alpha-20261226`, not deployed): **slice 1 is built.** §5, §6 to §8, §13 and FD3 to FD6 say what was built and where it differs. **Decided otherwise in the build:** no text shows centimetres or kilograms, and no fish is *large* in its name (FP9); a cast costs a worm, whatever comes of it (§8, *Bait*); and every cast writes one log line, a wait with no take too (FD6). Slices 2 to 4 stand as written, and what they inherit is Fishing Decomposition §13. No FD but FD6 changes.
> **Rev 11 · 2026-12-25** — dated notes, docs only, with `docs/PolishedWorld_Fishing_Decomposition.md` Rev 1 (new), Coast Design Rev 2, BACKLOG Rev 207, roadmap Rev 144, `docs/system_designs/HANDOFF.md` Rev 69 and README Rev 231. **This note's slice 1 is decomposed**, with the Coast note as its first component (Adam, 2026-12-25, FID1–FID13). FQ2, FQ3, FQ7 and FQ8 are answered for slice 1; FQ4 stays open, slice 3's. §13's slice 1 and §17's last paragraph say so. No choice of FD1–FD7 changes.
> **Rev 10 · 2026-12-25** — dated notes, docs only, with `docs/system_designs/PolishedWorld_Coast_Design.md` Rev 1 (new), Biome Fragments Design Rev 7, BACKLOG Rev 206, roadmap Rev 143, `docs/system_designs/HANDOFF.md` Rev 68 and README Rev 230. **FD1 and FD2 are read again** against the coast as rooms of its own (Coast Design SH1–SH4, Adam, 2026-12-25): FD1 stands as written; FD2 stands, its row an ordinary row under the key `shore`, and the generator's block rule gives 52 grounds. The pointer to the Water note gains a note (SH6). The shore is the first component of this note's decomposition (SH7). No choice changes.
> **Rev 9 · 2026-12-25** — a dated note, docs only, in VS-T6a (`docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 6), with BACKLOG Rev 204 and README Rev 227: the decay clock that FD3 reads is on the box since 2026-12-21. No choice changes.
> **Rev 8 · 2026-12-24** — a dated note at three places, docs only, in FO-T14b, with BACKLOG Rev 199, Food Decomposition Rev 6 and README Rev 222, after the food's merge `39b8b11` (PR #54, tagged `alpha-20261224`, not deployed): **what slice 1 waited for is built.** *Spoilage*, *Prerequisites* and FD3 say so. No choice changes.
> **Rev 7 · 2026-12-20** — a dated note, docs only, in DK-T5b (`docs/PolishedWorld_Decay_Clock_Decomposition.md` Rev 3), with BACKLOG Rev 195 and README Rev 213, after the decay clock's merge `ccefc03` (PR #52, tagged `alpha-20261220-2`, not deployed): FD3's *the clock is not built* says what of it is built now. No choice changes.
> **Rev 6 · 2026-12-20** — **seven choices decided, and the coast comes first**, docs only, with roadmap Rev 132, BACKLOG Rev 191, `docs/system_designs/HANDOFF.md` Rev 57 and README Rev 208. The design pass roadmap *Next* names (Rev 131), held one STOPP per reply; Adam chose each as recommended (2026-12-20), and said that water means the watercourses, the sea and the coast where one can fish. A new §17 holds the choices, FD1–FD7: three waters read from a room's own fields, the coast built first (FD1); fishing grounds as nodes, one to a block among the coast's rooms (FD2); a fish has no `condition`, and the harm of the catch is the age it is born with (FD3); eight species of the shore (FD4); a `fishing` skill on POW+CON (FD5); the `gather` kind with `command="fish"` (FD6); fresh fish is shared food, and the exclusives stay with *Food professions* (FD7). FP1, FP5 and FP9, §7's first set, §10, §13's slice 1 and FQ1, FQ5, FQ6 and FQ9 carry dated notes; §14's rows were read again against `main` at `8f4efaf`. Everything else is still a proposal or an open question. Nothing is built.
> **Rev 5 · 2026-12-17** — a dated note, docs only, with `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 11 (XG-T10a), after the World Grid Foundation's merge `3f3fb7c` (PR #47, tagged `alpha-20261217`): the *Wilderness* paragraph (FQ5) says that a grid room is not recycled (World Grid Design XG9), so its reason for keeping fixtures out of the wilderness does not reach a grid map. No proposal changes.
> **Rev 4 · 2026-12-13** — Stage 5 noted, docs only, with `docs/PolishedWorld_Combat_Closeout_Decomposition.md` Rev 6 (CO-T4b): 1 line that names Stage 5 gains a dated note — what the stage decided or built and where, or whose the question is now; the locks named are `docs/PolishedWorld_Combat_Design.md`'s. Lines this note's earlier Revs dated are left.
> **Rev 3 · 2026-11-25** — one note, docs only, with `docs/PolishedWorld_Gear_Decomposition.md` Rev 8 (GR-T15b): **`hold` is taken** — it is `wield`'s alias since Gear GR-T8 (`commands/gear_commands.py:60`), and puts an item in a hand. Step 6's answer `hold` to a running fish would need a command set of its own while the fight lasts, merged over the character's, or another word; that is the fishing decomposition's to choose. The body is not changed.
> **Rev 2 · 2026-11-08** — moved, docs only, with roadmap Rev 60, BACKLOG Rev 85 and README Rev 39: from `docs/` to `docs/system_designs/`, together with the fourteen other one-system design notes and the series handoff, `docs/system_designs/HANDOFF.md`. The *Canonical* line and every path to a design note outside a Rev line now name the new folder; no content changed. Rev lines keep the paths they were written with, since changelog lines are left exactly as written.
> **Rev 1 · 2026-11-07** — first version, docs only, with roadmap Rev 46 and README Rev 24. Written from a design chat: Adam asked how fishing could be made as immersive as possible and which MUDs to learn from, and asked for the result to be kept for the day fishing is taken up. **Nothing here is locked.** Every numbered item is a proposal (FP…) or an open question (FQ…); the fishing decomposition locks or rejects each one, as every decomposition before it has. Prior art was read on 2026-11-07; code seams were read against `main` at `f0c2708` (Evennia 6.1.0).
> **Canonical:** `docs/system_designs/PolishedWorld_Fishing_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one feature, before its decomposition).
**Home:** roadmap, *Parallel / opportunistic backlog*, *Food professions — farming · fishing · livestock*. This document is the fishing third of that entry, written early; the entry's rule that exclusive products are decided **once across all three professions** still binds, and §10 does not decide it.
**When to read:** at the start of the food-professions decomposition, or of a fishing-only one if the roadmap splits fishing off ("cheapest of the three … can run in parallel").

---

## 1. The idea in one paragraph

Fishing is a conversation with the water, not a button. The player chooses where to cast, at what depth and with what bait, reads signs the world gives back (the float, the light, the season, the weather), decides when to strike and how to play the fish, and lands one particular fish — a 68 cm pike of about 2 kg, not "1 fish". The skill lives in **reading and choosing**, never in reaction speed. Every piece of tackle is player-made, every catch is food that spoils, and every water holds a finite stock that recovers slowly, so the ecology — not anti-bot code — is what limits how much fish enters the economy.

---

## 2. Prior art

### 2.1 Ansalon MUD (Dragonlance, ROM-derived, fishing since 2005)

Sources: `http://www.ansalon.net/?page_id=858` (how to fish) and `?page_id=1515` (the code's change history, 2005–2026). Ansalon lists 100+ species and treats fishing as a headline feature. Paraphrased:

**Worth taking**

- **Tackle as components with trade-offs.** Rod, line, hook, sinker and bait are separate items. Heavier line is stronger but more visible to fish; a broken line leaves the angler with a shorter line; the sinker sets depth; a big hook scares small fish and a small hook will not hold a big one. Every part is a decision — and in PolishedWorld every part is a player-made good.
- **Direction and depth.** You cast in a direction (`fish north`), raise and lower the bait, and reel with or against the fish's run; when the fish runs hard you let it run before reeling.
- **Every catch is unique.** Length is rolled per catch, weight is derived from length, and the depth you fished at shifts the size. Examine shows approximate length, weight and condition.
- **The fish fights.** It pulls line out; rod and line can break, weighed by rod durability and line strength.
- **Species selection without table bias** (their v2.3, 2026): first collect the species *eligible* here (fresh/salt, place, angler's skill), pick one at random, *then* test abundance, peak time, hunger, bait, hook and sinker against that one fish. Simple, predictable for beginners, keeps rarity. This is directly reusable (FP6).
- **Fishing feeds other crafts.** Fish can be butchered into bait (bigger fish, more bait), and bait gets nibbled down — the developers note they did this deliberately so players have something to spend on, i.e. a sink.
- **Visibility.** Others see the angler "here fishing", and the rod shows its line in the water.

**Not for PolishedWorld**

- Fish are sold to NPC shops. That is pillar 1's one hard "no".
- Ansalon withdraws money from a global production figure when fish are created, to offset the faucet. PolishedWorld already has the better form of that idea — every economic event in `server/logs/activity.jsonl` — and needs no counter-faucet because fish never become coin except through another player.

### 2.2 Achaea (IRE) — the warning

The loop is bait the hook → cast in a direction → when a nibble message arrives, tease the line → jerk the pole to set the hook → reel, relaxing when tension builds. Searching for it finds, first, a client script that plays the whole loop from triggers (zuggsoft forum, *Achaea: Auto Fisher*).

**Lesson:** in a MUD, any step that is *react to line X with command Y* becomes a trigger, and then the minigame is played by the client. PolishedWorld cannot and should not ban triggers. It can make sure that a trigger gains nothing a skilled character would not: put the skill into choices and into *how much information the character is given* (FP4), and cap yield with the water's stock (FP8).

---

## 3. Design goals

- **G1 — Skill in choices, not reflexes.** Every timing window is generous (several real seconds). What can be gotten wrong is *which* action, not *how fast*.
- **G2 — The skill gates information.** A low-skill angler is shown ambiguous signs; a high-skill one is shown clear ones. A script reading the text can only be as good as the character whose text it reads.
- **G3 — The world is read, not decorated.** Season, time of day, weather and (later) light change what bites and how. Fishing is the first system on the *supply* side to read them (see BACKLOG *Seasonal supply & population memory*).
- **G4 — Finite water.** Each water holds a stock that regenerates lazily. Two anglers share it. Overfishing is visible.
- **G5 — Every catch is a thing.** Species, length, weight, condition; food that spoils.
- **G6 — Everything is player-made.** Rod, line, hook, float, sinker, bait, net, trap, boat.
- **G7 — Source and sink named together** (Economic Philosophy; the ledger).
- **G8 — Short.** Two to four decisions per catch. A fishing session should be something you can do while talking to someone at the jetty.

---

## 4. Legend alignment

**Rules as written** (Legend core; *Arms of Legend*, `docs/reference/arms_of_legend.md`):

- Catching fish is a **Survival** test (POW+CON).
- **Fish hook:** lets the Adventurer use Survival to catch a fish *without penalty*; needs string, twine or rope. The size of the penalty without one is not given.
- **Fishing kit** (12 hooks, 10 m line, segmented rod, six corks): **+20 %** to the Survival test; handles fish of **SIZ 2 or less**; each extra 10 SP adds 1 ENC and **doubles** the SIZ it handles.
- **Fishing net** (2 × 2 m, weighted): **+25 %** to Survival for catching food; takes **3D10 minutes** to use.
- **Fishing arrow:** **+10 %** to the Survival test.
- **Fisherman** profession: Athletics, Lore (Regional), Resilience, Swim, plus two of Boating, Craft (Any), Shiphandling, Survival.
- Boats: *Arms of Legend* lists hide and dugout canoes and a **fishing boat**; `docs/crafting/PolishedWorld_System_Backlog.md` lists the fishing boat.
- Fumble on Survival (core): immediate harm — Resilience test or 1D3 damage — adjudicated to the situation.

**Translation proposals**

- **FP1 — A `fishing` skill, not `survival`.** The project's precedent is exact: `hunting` is a custom skill named so *"to avoid colliding with the `survival` trait-gauge category (hunger/thirst/fatigue)"* (`typeclasses/characters.py:443–449`), with chargen deriving it from Track's pair. `fishing` would follow it, derived from Survival's pair, **POW+CON**. Note: the roadmap entry names `Craft (Fishing)`; that skill is not in Legend's core — the core Fisherman picks *Craft (Any)* — and the roadmap annotation of Rev 46 records this. *(2026-12-20: decided — FD5, §17. `hunting`'s base is INT+CON today, `world/chargen.py:76`.)*
- **FP2 — The SIZ rule is the tackle rule.** Each fish has a Legend SIZ; each rig has a SIZ it can handle (bone hook and twine low; a better line and hook higher, the kit's doubling as the model). A fish above the rig's SIZ can bite but cannot be landed — the line or hook gives. This is Ansalon's "small hook, big fish" in Legend's own terms.
- **FP3 — Modifiers as Legend writes them.** No hook: line fishing is impossible (hands or spear instead, at a penalty the decomposition picks). Hook and line: ±0. Good rig / kit: +20. Net: +25. Fishing arrow: +10. Situational terms (weather, time, bait match) are roll terms in `skill_check(skill_value, modifier)`, never trait mods — lesson candidate (p) from launch-minimum session 4.
- Critical: a better fish (size or condition). Fumble: the core's harm is kept for the *water* (slip on the rocks, a hook in the hand) — open question FQ7.

---

## 5. The loop

Proposed phases (FP4). Each phase is a beat on the existing timed-action slot (§14).

1. **Prepare.** Rig the rod (line, hook, float or sinker, bait). Rigging is done once and persists until something is lost.
2. **Cast.** `fish [<direction>|here] [shallow|deep]` — a water has one or more casting directions (reed bed, the deep, the current); direction and depth decide which species are eligible (FP6).
3. **Wait.** Ambient lines *to the angler only*, built from the world: the light, the weather on the water, birds, the float on the current. One line per beat, not a stream.
4. **Read.** Signs arrive: a nibble (small fish, or a big one testing) or a take. **FP4 / G2: the angler's skill decides how clearly the sign is described.** A novice reads *"the float moves"* for both; a skilled angler reads *"the float trembles twice and lies still"* (nibble — wait) versus *"the float slides sideways and slips under"* (take — strike).
5. **Strike.** `strike`. On a take: hooked. On a nibble: bait lost, fish gone. Too late on a take (after a generous window): the fish spits the bait.
6. **Play.** Two to four rounds of an opposed check, `opposed_check(fishing, fish.fight, …)`. Each round the fish *runs*, *rests* or *turns*, shown as text that is again clearer with skill. The angler answers `reel`, `give` or `hold`: reel on a rest gains ground, give on a run saves the line, reel on a run raises tension and tests the line's strength against the fish (FP2). The fish has stamina; the fight ends when it is spent (landed) or the tackle fails.
7. **Land.** The fish is created as an item with its species, length, weight, SIZ and condition (§7). One line to the room for a notable catch (FP12).

What it reads like (illustrative, not a spec):

```
> fish north deep
You cast toward the deep water past the reeds. The float settles on grey,
foggy water.
...
The float trembles twice, then lies still.
...
The float slides sideways and slips under.
> strike
The line snaps taut. Something heavy bores for the reeds.
> give
You let it run; the line hisses out and slows.
> reel
It tires. You draw it in through the shallows.
You land a pike: 68 cm, about 2 kg.
```

Moving away interrupts fishing (the slot's `at_pre_move` branch already does this for every timed action). `@reload` abandons a cast; nothing is consumed before the beat that consumes it (Epic A's D7 rule).

*(Rev 12, 2026-12-26: built for slice 1, `world/fishing.py` and `commands/fishing_commands.py`, FI-T14 to FI-T16. `fish` is bare, with no direction and no depth. A beat is eight real seconds, a cast has at most eight, and a sign stands for its own beat, which is the window. The two signs read apart from Fishing 40; below it both are one line. The play is one to three rounds by the species' stamina, the fish runs or rests, and the answers are `reel` and `slack`; *turns* is slice 2's. What is spent before its beat is one thing: the worm goes on the hook at the cast, so a `reload` costs it.)*

---

## 6. The water

**FP5 — Water is data on a fixture, not fish objects.** A `FishingWater` fixture in the room (a `ResourceNode` subclass is the obvious start: lazy regen, `get:false()`, number-free availability phrase, a serialised `harvest()` that two anglers cannot double-take). It carries:

- `water`: fresh / salt; `habitat`: still, flowing, reeds, deep, shore, ice-capable;
- `casts`: the directions and depths available here, each a habitat;
- `species`: keys into a species table (FP6), optionally weighted per water;
- `stock` / `max_stock` / regen fields, as `available` / `max_yield` / `regen_interval` already are.

*(2026-12-20: decided for the generated maps — FD1 and FD2, §17. A fishing ground is such a node, laid one to a block among the rooms of a water, and one fishes where a ground stands.)* *(Rev 12, 2026-12-26: built as `FishingGround`, a `ResourceNode` whose words alone are its own, with a stock of six and one back each half real hour (FI-T10). It carries no water, casts or species: every ground there is lies on the salt shore, and the species come from the season and the angler's skill. Those fields are slice 2's.)*

**FP6 — Species selection, Ansalon's v2.3 shape.** Collect eligible species (water type, the habitat of the chosen cast, season, the angler's skill floor), pick one at random, then test it: abundance in this water, its active times (`get_time_of_day()`: night, dawn, morning, day, afternoon, evening, dusk), weather (`get_current_weather()`: clear, raining, snowing, foggy), bait match, rig SIZ. A failed test is a quiet wait, not a message. At 4× game speed a game day is six real hours, so a dawn window is about 30 real minutes — a peak time a player can actually plan for.

**FP7 — Winter.** Some waters freeze (season *winter*, a habitat flag). Fishing then needs a hole cut with an axe (the stone axe exists) and opens winter-only species. A clean way to make the 13-month calendar matter to food supply.

**FP8 — Stock and population memory.** The stock is shared by everyone fishing that water and regenerates lazily. Proposed refinement for *Seasonal supply & population memory*: below a floor, regeneration slows — an overfished pond recovers slowly, and the room's description says so (*"the shallows are empty of fry"*). This is the real anti-farm: a scripted angler empties a water no faster than a skilled human, and then the water is empty for both.

**Wilderness:** `docs/BACKLOG.md` and the gotcha notes are explicit that resource nodes must not be persistent room objects in wilderness (O(n) coordinate scan; room recycling keeps Attributes and Tags). Fixture-per-water works for authored rooms only; wilderness water needs a per-coordinate profile — FQ5, decided with Stage 6. *(2026-12-17, World Grid Foundation XG-T10a: the recycling meant here is the wilderness contrib's. A room of a grid map is a stored room that stays when it is left and is never recycled (World Grid Design XG9), so this reason does not reach it: an object laid in a grid room stays, as the first map's birch and stone outcrop do (`alpha-20261217`). Whether the reason reaches the large surfaces is World Grid Design OQ-XG1's. No proposal changes.)* *(2026-12-20: the large surfaces are grid maps (World Grid Design XG10), their nodes are laid by the seed one to a block (`world/room_resources.py`; Large Surfaces Decomposition LSD14), and FQ5 is answered by FD1 and FD2, §17.)*

---

## 7. Fish as items

**FP9 — One typeclass, many species.** A `Fish(Food)` item with `species`, `length_cm`, `weight_kg`, `siz`, `condition` (fresh, bruised, torn — a hard fight or a fumble tears it). Weight from length per species (Ansalon's approach); depth and a critical shift length up. Key reads naturally (*a pike*, *a large pike*); examine gives the numbers in words (*about 68 cm, a good 2 kg*). Only notable sizes are named in the short key. *(2026-12-20: decided otherwise for `condition` — FD3, §17. A fish has no `condition`; the field is `damage`, its words *whole*, *bruised* and *torn*, and freshness is the clock's alone.)* *(Rev 12, 2026-12-26: built, `Fish(Food)` in `typeclasses/consumables.py`, and **decided otherwise for the size**. A look says it in words, one of three lines, *There is little on it, a few mouthfuls.* to *It is a large one, with as much meat on it as a rabbit.*; the centimetres and the kilograms are in the log alone, since no text in the game counts in them. The name says the species and nothing of the size, not even for a notable one, so that two of a species are one row and `eat` can choose between them (FI-T8's STOPP 0).)*

**Species table** in a data module (`world/fish_data.py`, shape like the seed and prototype tables): key, water, habitats, depth, active times, seasons, weather likes, length range, weight factor, SIZ by length, fight, stamina, bait preferences, rarity, skill floor. Proposed first set (cold-temperate freshwater, fits the setting): perch, roach, bream, tench, pike, trout, eel, burbot (winter nights). *(2026-12-20: this set is fresh water's and waits for a river or a lake shore; the first set built is the shore's — FD4, §17.)* *(Rev 12, 2026-12-26: built, `world/fish_data.py`, with FD4's eight. A species has no habitat and no depth, and rarity is its `abundance`.)*

**Spoilage.** Fish without a freshness clock is the case `docs/BACKLOG.md` *Food spoilage* names: *"preservable salt fish" is only an exclusive product if unpreserved fish spoils.* Fishing ships after, or with, that clock (§13). *(Rev 8, 2026-12-24: the clock is built. *Preservable salt fish* still waits for salt.)*

---

## 8. Tackle — all player-made

What already exists on `main`: `twine` (aliases *cord*, *cordage*), `stick`, `bone` (harvested from corpses; `bone_needle` is the precedent for a ground-bone tool), stone, wood, the `Tool` class with its 0–100 `condition` axis and `apply_wear`. The AoL decomposition already sketches the kit: hooks ← bone/bronze/iron `[hooks: DATA; metal: BLOCKED]`, line ← plant-fibre twine, rod ← wood, corks ← oak bark.

**FP10 — A bootstrap ladder that needs no metal.**

| Rung | Rig | Built from | SIZ handled (proposal) |
|---|---|---|---|
| 0 | hands / sharpened stick (spear) | stick | shallows only, penalty |
| 1 | bone gorge or hook + twine on a stick rod | bone, twine, stick | small |
| 2 | proper rod, twisted line, float, stone sinker | wood, twine, bark, stone | medium |
| 3 | metal hook, better line (after metallurgy, which opens with tools — roadmap Rev 45) | metal, fibre | large |
| — | fishing kit (AoL) as a crafted bundle, +20 | rung 2–3 parts | the kit's doubling rule |

*(Rev 12, 2026-12-26: rung 1 is built as one item, the `hand line`, of a bone and a twine and with no rod (FI-T11): it holds SIZ 4 on a ladder where the weight doubles at each step, about two kilos. Rung 0 is not built (Fishing Decomposition FID8).)*

**Rig model — FQ3.** Ansalon makes the rod a container you `put` line, hook, sinker and bait into. PolishedWorld has containers with ENC capacity and no nesting (weight decomposition). The alternative is a `rig` attribute on the rod naming its parts and their condition. Decide in the decomposition; the second is less code and fewer objects.

**Bait.** Worms and grubs from `forage` (a new forage yield), fish offcuts from processing a catch (Ansalon's *make bait*: small fish are bait for pike), later bread or grain from farming. Bait is consumed on a take, often on a nibble. *(Rev 12, 2026-12-26: built with one bait, the worm, four a forage from a rotting log in the forest (FI-T12). **A cast costs one, whatever comes of it** (Adam, 2026-12-26, after play): it is on the hook when the line goes out, and the line drawn in is bare.)*

---

## 9. Passive fishing

**FP11 — Nets, traps and weirs, lazily.** The roadmap's own sketch: passive traps on the lazy-eval trick. A set trap stores `set_at`, the water and the bait; on inspection it derives what was caught from elapsed time and the water's stock, with no ticker. The AoL net's +25 % and 3D10 minutes are the model for an active net. Passive gear draws on the same stock as rods (G4), wears, can be lost to a storm or a thief once Stage 5 exists. Ownership of a set trap in a shared water — FQ4. *(2026-12-13, CO-T4: Stage 5 brought no storm and no thief: theft from a person waits for *law/crime/bounties*, and goods set down stay as open as before (Combat Design PV4); a set trap's ownership stays FQ4.)*

---

## 10. Economy

**Sources:** fish (food); offcuts → bait; later fish oil (AoL weapon oil is made from fish or whale fat) and preserved fish.
**Sinks:** bait eaten; hooks lost to snags and fights; line shortened on a break; rods and nets worn through `apply_wear`; fish spoiling (*Food spoilage*); stock limited per water (a cap on the source, not a sink).
**Exclusives:** the roadmap's candidates for fishing are **fish oil** and **preservable salt fish**. They are decided once with farming and livestock, not here. *(2026-12-20: FD7, §17 — fresh fish is shared food; a leaning is written, not a lock.)*
**Logging:** a catch is an economic event. Whether it is the existing `gather` kind with a field naming the source, or an eleventh kind (the report's copy of `KINDS` is pinned by a test) — FQ6. *(2026-12-20: `gather` — FD6, §17.)*
**Ledger:** every new item gets its source and sink row in the same commit, as the alpha content epic required.

---

## 11. Multiplayer and server load

- **Per-character slot.** Each angler occupies their own `ndb.timed_action`; nothing global ticks. 20 anglers are 20 short `delay` chains, each a few beats long, dead on `@reload`.
- **Shared stock.** Takes go through the node's serialised read-modify-write (`ResourceNode.harvest()`'s docstring: two near-simultaneous takers cannot lose an update). A fish is taken from the stock **when it is hooked**, not when it is landed, so two anglers cannot both play the last fish; a lost fight returns nothing (the fish escaped — FQ8 whether it returns to stock).
- **Message volume.** Ambient lines go to the angler alone. The room hears casting, a strike, and a notable landing — three lines per catch at most.
- **No persistent fish in water.** Species and stock are numbers on the fixture.

---

## 12. Immersion extras

- **FP12 — Visible anglers.** The room shows *"Adam stands at the water's edge, line out"*; look at the water shows lines in it. A notable catch is one line to the room.
- **FP13 — A personal catch journal.** `fish journal`: species caught, the largest of each, where. Fills in as you go; never lists what you have not caught. Progress you can read without a number.
- **FP14 — Records for the gazette.** The largest pike of the month is a gazette item (BACKLOG *In-world gazette*), with the player anonymous unless they opt in, per that entry.
- Later, once *Light & darkness* exists: night fishing needs a light, and some species only bite then.

---

## 13. Layers — a suggested order

1. **Slice 1 (the smallest real thing):** `FishingWater` on authored rooms; the species table with 6–8 species; `fishing` skill; rungs 0–1 of tackle; worms as bait; the loop with read → strike → one-to-three play rounds; `Fish(Food)` with size and weight; stock and lazy regen; activity logging. Needs the spoilage clock first. *(2026-12-20: on the peninsula slice 1 is the coast's — grounds laid by the seed among the coast's rooms and not `FishingWater` on authored rooms, FD4's eight species of the shore, and the skill, the fish and the logging as FD3, FD5 and FD6 say. The clock is Decay Design §11's steps 1 and 2, decomposed next after water and fishing (roadmap *Next*, Rev 132).)* *(Rev 11, 2026-12-25: decomposed — `docs/PolishedWorld_Fishing_Decomposition.md`, with the shore as its first component; a hand line of bone and twine is rung 1 and there is no rung 0 (FID8), and the fish is dried and roasted in the slice (FID11).)* *(Rev 12, 2026-12-26: **built**, FI-T1 to FI-T17, merged as `e21a7ae` (PR #56) and `d84f6ec` (PR #57), tagged `alpha-20261226`, not deployed: the box waits for FI-T18.)* *(Rev 13, 2026-12-26: deployed, FI-T18.)*
2. **Slice 2:** depth and sinkers, line strength vs visibility, species behaviours in the play rounds, the journal, freezing waters.
3. **Slice 3:** nets, traps and weirs (lazy); processing (gutting, smoking, salting, oil) — with the exclusives decision.
4. **Slice 4:** boats and deep water, after Stage 6 (wilderness water) and with the boat recipes.

**Prerequisites:** *Food spoilage* (BACKLOG, OPEN) for slice 1; the food-professions exclusives decision for slice 3; Stage 6 for wilderness water and boats. Not prerequisites: Stage 5 (fishing has no combat), the webclient (the OOB `room` snapshot can carry "fishing" later). *(Rev 8, 2026-12-24: (1)–(3) are built, so slice 1's prerequisite is met; the note for the coast comes before it in the roadmap's order.)*

---

## 14. Seams in today's code (read at `f0c2708`)

| Need | Seam | Where |
|---|---|---|
| Timed, interruptible beats | `start(char, key, seconds, callback, …)`; `is_current()` for repeating beats (the `rest` pattern), `claim()` for the last | `world/timed_actions.py` |
| Interrupt on move | the single `interrupt()` branch in `at_pre_move` | `typeclasses/characters.py` |
| Lazy stock, serialised take | `ResourceNode._update_regen`, `harvest()`, `get:false()` | `typeclasses/resources.py` |
| Season / time of day | `get_season()`, `get_time_of_day()` | `world/gametime_utils.py` |
| Weather | `get_current_weather()` → clear, raining, snowing, foggy | `world/weather.py` |
| d100 tests | `skill_check(skill_value, modifier)` → dict with `result`, `margin`; `opposed_check(...)` | `world/skillcheck.py` |
| Physical penalty | `Character.physical_modifier()` (overload) | `typeclasses/characters.py` |
| Tool wear | `Tool(DurableObject)`, `condition`, `apply_wear()` | `typeclasses/tools.py`, `typeclasses/durable.py` |
| Food | `Food` | `typeclasses/consumables.py` |
| Materials | `twine`, `stick`, `flint`, `bone` (via corpse harvest) | `world/prototypes.py` |
| Skill precedent | `hunting` (custom, named to avoid `survival`) | `typeclasses/characters.py:443–449` |
| Economic events | `activity_log.record(kind, actor, **fields)`, ten `KINDS` | `world/activity_log.py` |

Re-read every row against live source before the decomposition locks anything (lesson: live source wins).

**Read again at `8f4efaf` (2026-12-20).** Every row above names something that is there. Three have moved or grown, and five are new since Stages 5 and 6:

| Need | Seam | Where |
|---|---|---|
| Skill precedent (moved) | `hunting`, base INT+CON; its row, its trait and its backfill for characters made before it | `world/chargen.py:76`; `typeclasses/characters.py:569–586`; `world/character_migrations.py` `backfill_hunting` |
| Economic events (grown) | fourteen `KINDS`; the report keeps a copy a test holds equal | `world/activity_log.py:60`; `world/activity_report.py` |
| Food (as it was) | `Food(Object)` with `restore_amount` and `consume_message`, and no `condition` | `typeclasses/consumables.py:20` |
| The coast (new) | a generated room states `coast` when a step from it is the sea: 152 rooms on the peninsula's five maps, one unbroken shore | `world/maps/knagoz_*.py`; Large Surfaces Decomposition LSD5 |
| A river (new, empty) | a room's `river` field; no room states one, and the generator refuses a cell with a river or beside a lake | `world/maps/__init__.py` `ROOM_OWN_DATA`; LSD8 |
| Nodes by block (new) | `RESOURCES`, biome key → (node prototype, block's side); only `forest` is filled, and a row names no part of a biome | `world/room_resources.py`; `tools/atlas_maps.py` `block_rooms` |
| `gather`'s shape (new) | `command=` tells `forage` from `harvest`; `node`, `prototype`, `yields`, `success`; `harvest` also writes a spent attempt with `success=False` | `commands/foraging_commands.py:159`; `commands/hunting_commands.py:467` |
| Improvement by use (new) | `improvable_skills` names `hunting` | `typeclasses/characters.py:1766` |

---

## 15. Open questions

- **FQ1** — `fishing` skill (FP1) or Legend's Survival as written? And does chargen's Fisherman-like profession grant it? *(2026-12-20: `fishing`, and no profession grants it now — FD5.)*
- **FQ2** — How many play rounds, and how strict is the strike window in real seconds? (G1 says generous.) *(Rev 11, 2026-12-25: one to three rounds by the fish's stamina, and a window of about eight real seconds, starting values — Fishing Decomposition FID9.)*
- **FQ3** — Rig as container contents or as a `rig` attribute on the rod? *(Rev 11, 2026-12-25: for slice 1, neither — the tackle is one item, a hand line of a bone hook on twine; the choice waits for the rod, the float and the sinker of slice 2 — Fishing Decomposition FID8, OQ-FI3.)*
- **FQ4** — Who owns a set trap or net in a shared water, and can another player empty it?
- **FQ5** — Wilderness water: per-coordinate profile, a biome-level species table, or no fishing outside authored rooms until Stage 6? *(2026-12-20: none of the three — the water is read from the room's own fields and fished at grounds laid one to a block, FD1 and FD2.)*
- **FQ6** — Activity-log kind for a catch: `gather` with a field, or a new kind? *(2026-12-20: `gather` with `command="fish"` — FD6.)*
- **FQ7** — What does a fumble do: core harm (hook in the hand, a slip), lost tackle, or both by situation? *(Rev 11, 2026-12-25: lost tackle — the line snags and parts, and the hand line is lost; the core's harm is not used — Fishing Decomposition FID9.)*
- **FQ8** — Does an escaped fish return to stock? *(Rev 11, 2026-12-25: no; it was taken when hooked — Fishing Decomposition FID9.)*
- **FQ9** — Is fishing one of the food professions' exclusive *producers*, or is fish the shared food and only oil and salt fish exclusive? *(2026-12-20: fish is the shared food; the exclusives are not decided here — FD7.)*

---

## 16. Considered and not proposed

- **A reflex minigame** (react within a second to a cue). Becomes a client trigger at once (§2.2), excludes screen-reader players, contradicts G1.
- **NPC fish buyers** or a fish market fed by the server. Pillar 1.
- **Fish as persistent objects swimming in rooms.** Thousands of objects for one number's worth of state.
- **A ticker per water or per trap.** The project's lazy-evaluation rule; 20 waters × a ticker each buys nothing a timestamp does not.
- **A "fishing rod +10" single item.** Loses every decision tackle gives (§2.1).

---

## 17. Decided on 2026-12-20 (FD1–FD7)

The design pass roadmap *Next* named (Rev 131), held one STOPP per reply. Adam chose each as recommended. Before the first choice he said what water is: **the watercourses, the sea, and the coast where one can fish.** Each number below is a starting value, to be balanced again, as the Forest Species note's are (FA3). What was read and counted is in §14's second table and at the end of this section.

**FD1 — Three waters, read from a room's own fields; the coast is built first.** A fishing water is one of three: the sea's shore (`coast`, salt), a watercourse (`river`, fresh and flowing) and a lake's shore (fresh and still). Slice 1 is built for the coast, since it is the only one of the three the peninsula has: 152 rooms state `coast`, the nearest river cell (the Cray) lies 68 km from cell 4115's point and the nearest lake (Kestrath) 436 km. §7's fresh-water set stays in this note and waits for BACKLOG *Rivers and lake shores on a generated map*. The sea as rooms, boats and swimming stay with their BACKLOG entries, as slice 4. *Rejected:* fresh water first, with a pond or a brook laid on the peninsula — it would keep §7's set, but the atlas has no watercourse there, so it would be water the map does not have, to be moved or explained when the rivers come. *(Rev 10, 2026-12-25: read again with the Coast note, and it stands. The coast's rooms state the key `shore` and keep `coast: True`, which is what this choice reads (Coast Design SH1). The shore is built as the first component of this note's decomposition (SH7).)*

**FD2 — Fishing grounds: a node, one to a block of 4 × 4 among the coast's rooms.** A ground is FP5's `FishingWater` node with its own stock and lazy regrowth, laid by the seed as the springs are (`world/room_resources.py`). One fishes where a ground stands, not in every coast room. Everyone fishing a ground shares its stock, `harvest()` serialises the take, and FP8's memory of overfishing has a place to be. The row needs to name a part of a biome — `coast` — which `RESOURCES` cannot do today; the same widening is what the Forest Species note's wave 5 waits for (FAQ16). A side of 4 gave 47 grounds and never more than four steps along the shore to one, in a count made outside the generator (below); the generator's own count is the decomposition's. *Rejected:* every coast room fishable, its stock read from the room — no objects and the simplest for a player, but with 152 stocks a step to the side finds a full water, so overfishing means nothing and FP8 falls; and it gives no places where players meet. *(Rev 10, 2026-12-25: read again with the Coast note, and it stands, lighter. The coast is a key of its own, `shore`, so the ground's row is an ordinary row, `("fishing_ground", 4)` under `RESOURCES["shore"]`, and the widening this choice named is not needed (Coast Design SH1, SH4). The block rule run as the generator runs it, among the 152 shore rooms, gives **52 grounds**, the nearest a median 1 step away and at most 6, walked by the four directions; the count below was made outside the generator and summed coordinate differences (Coast §2.4). The generator's own count is still the decomposition's.)*

**FD3 — A fish has no `condition`; the harm of the catch is the age it is born with.** `condition` is a number, 0–100, on what inherits `DurableObject`, and Decay DKP7 writes decay to it wherever it exists; FP9's worded `condition` would have made a fish a thing that wears, and its first word, *fresh*, is already the clock's (Cooking CP7). So freshness is the clock's alone — Decay's class A, three stages — and the harm of the catch is a field of its own, `damage`: *whole*, *bruised* or *torn*, set by a hard fight or a fumble. It does one thing: the fish is created with hours already used.

| `damage` | Used at the catch | Fresh for (Cooking CP7's one game day, at factor 1) |
|---|---|---|
| whole | nothing | 6 real hours |
| bruised | a quarter of the fresh span | 4.5 real hours |
| torn | half of it | 3 real hours |

Decay's decomposition then owes the fish nothing the meat does not already ask for: an item that can be created with hours used, as meat inherits its corpse's time (Cooking E3; BACKLOG *Food spoilage* (2)). The hours are worked out from CP7's table and not run: the clock is not built. *(Rev 7, 2026-12-20: the clock is built for the corpse alone — Decay Clock Decomposition DK-T1–DK-T3, merged as `ccefc03`, tagged `alpha-20261220-2`, not deployed. What FD3 asks of it exists, `decay.start(obj, used=…)`, and is handed to the food's decomposition (Decay Clock §10, point 1); `Food` has no clock, and the hours are still not run.)* *(Rev 9, 2026-12-25: the decay clock is on the box since 2026-12-21, inside `alpha-20261221`.)* *Rejected:* `damage` lowers what the fish restores — a second number on every fish before Cooking's quality factor exists (CP16, its slice 2); when that is built it may read `damage` too, and nothing is redone. *(Rev 8, 2026-12-24: `Food` has its clock, and meat is born with its body's hours by the same call a fish will use, `decay.start(obj, used=…)` after the spawn and before the move to the hands (FO-T4, `commands/hunting_commands.py`). At raw meat's `shelf_life` of 24, *bruised* is `used=6` and *torn* `used=12`, and the table's real hours hold in spring and autumn. A dried fish is a row in `DRIED_FORMS` and a prototype (`world/prototypes.py`), and a baked one a `RoastRecipe` (`world/cooking.py`).)* *(Rev 12, 2026-12-26: built so, FI-T8 and FI-T9. *Torn* is a fish reeled in against a run when it has the line's own SIZ, *bruised* a lighter one so treated, and *whole* one never reeled against a run (FI-T16).)*

**FD4 — Eight species of the shore.** Each has a job the others do not. They live along the whole temperate Atlantic coast, so the list holds whatever the atlas's climate offset comes to (Atlas QP16: a cell's temperature is an offset from the home cell, not a thermometer). Weight is the factor × length³, in grams and centimetres (FP9).

| Species | Length | Factor | Weight | When | Its job |
|---|---|---|---|---|---|
| mackerel | 25–45 cm | 0.0075 | 0.1–0.7 kg | summer, by day | a shoal fish, the beginner's catch; bait later |
| garfish | 45–85 cm | 0.0010 | 0.1–0.6 kg | spring, by day | the year's first fish; takes at the surface |
| flounder | 20–45 cm | 0.0100 | 0.1–0.9 kg | all year, dusk and night | a bottom fish on a worm; always there |
| pollack | 30–80 cm | 0.0090 | 0.2–4.6 kg | dawn and dusk | middling, and fights hard |
| sea bass | 30–80 cm | 0.0110 | 0.3–5.6 kg | summer and autumn, in rough weather | the prized one; rewards rain and wind |
| grey mullet | 30–65 cm | 0.0110 | 0.3–3.0 kg | summer, in calm weather | wary; asks for skill |
| cod | 30–100 cm | 0.0100 | 0.3–10 kg | winter | the winter's food, in the burbot's place |
| conger | 80–180 cm | 0.0030 | 1.5–17.5 kg | night | too large for rung 1 (FP2, FP10); the one that parts the line |

Every season and every time of day has a fish. The bait of slice 1 is the worm, as §8 says, which gives the Forest Species note's *Earthworms and grubs* (its Appendix A) their use. SIZ, fight, stamina, rarity and skill floor for each are the species table's (§7) and are not set here; nor is FP7's ice, which is fresh water's. *(Rev 12, 2026-12-26: set at FI-T7, `world/fish_data.py`. The seasons are gates; the hours and the weather of *When* are what a species likes, +20 on the bite test, and never a gate, or the autumn would have no fish on a clear day (Fishing Decomposition FID7).)* *Rejected:* a North Sea list of herring, saithe, sea trout and cod — it suits the forest's northern feel, but herring and saithe are hardly caught from a shore on a hook, and the list has no fish for rough weather and none too large for the first tackle.

**FD5 — A `fishing` skill on POW+CON, and no profession grants it now.** It follows `hunting` step for step: a row in `SKILL_BASE_PAIRS`, a ladder of words, a `backfill_fishing` for the characters that exist, and a place among the skills improved by use. POW+CON is Legend's own pair for Survival, the test the book fishes with. A Fisherman among the professions waits: a profession gives recipes and a bonus to Craft today (`world/professions.py`), and fishing has no recipe until its tackle is decomposed. *(Rev 12, 2026-12-26: built, FI-T6 and FI-T15. The hand line is a recipe now, but one everyone knows, so a Fisherman still waits (Fishing Decomposition OQ-FI4).)* *Rejected:* fishing on `hunting` — one skill and one migration fewer, and Legend has one test for both, but every hunter is then a finished angler at the first cast, and nothing sets the two trades apart or gives them something to trade.

**FD6 — A catch is a `gather` line with `command="fish"`.** A landed fish writes one line: the ground as `node`, the species as `prototype`, the fish in `yields`, `success=True`, and four fields of its own — `species`, `length_cm`, `weight_kg` and `damage`. An attempt that spent something and landed nothing writes one too, with `success=False` and what was spent (the bait, the hook, the line), as `harvest` does for a ruined part. A wait with no take writes nothing. *(Rev 12, 2026-12-26: built, FI-T16, and **decided otherwise for the last**. Every cast spends a worm, so every cast writes one line when it ends, a wait with no take too, with `success=False` and `spent`. A cast that a `reload` or a log-out ends writes none (Fishing Decomposition FID12).)* *Rejected:* a kind of its own, `catch` — easier to count apart, but fishing is gathering as `forage` and `harvest` are, `command` already tells them apart, and the report would learn a fifteenth kind for the same question.

**FD7 — Fresh fish is shared food; the exclusives are not decided here.** Anyone may fish, and fresh fish competes with meat and berries as any food does; what sets the angler apart is the skill and the tackle. Fish oil and salt fish stay candidates in roadmap *Food professions*, decided there once with farming and livestock. This note's leaning, not a lock: the fish shared, the oil and the salt fish fishing's. Slice 1 holds neither product, so it can be decomposed without the decision. *Rejected:* locking the two as fishing's now — it breaks the roadmap's rule of one decision, and salt fish cannot be locked before salt has a source.

**A pointer to the Water note, not a choice.** With a coast in the game, sea salt is no longer far off: Water Design VQ7 lists it as waiting for a coast, and VP5 proposes a brine spring. Both are read again with this when Water's slice 3 is taken up. *(Rev 10, 2026-12-25: until then a shore room's `drink` and `refill` refuse and say that the sea is salt; filling a vessel with brine waits for slice 3 (Coast Design SH6).)*

**Counted, and how.** The peninsula's coast rooms were read from the five map modules at `8f4efaf` and joined by their world coordinates: 152 rooms in one unbroken shore. A block rule was laid over them outside the generator — one room to a block, picked by a digest, as `block_rooms` picks, but not with its digest — so the counts are near and not the generator's:

| Block's side | Grounds | Steps to the nearest, median | most |
|---|---|---|---|
| 2 | 95 | 0 | 2 |
| 4 | 47 | 1 | 4 |
| 8 | 24 | 2 | 7 |

Steps are counted as the sum of the two differences in coordinates, which a walk along a crooked shore can exceed. The distances to the Cray and to Kestrath are straight lines from cell 4115's point in the extraction (`world/atlas/knagoz.json`), at 1 km a pixel.

**Still open after this pass:** FQ2 (the play rounds and the strike window), FQ3 (the rig), FQ4 (a set trap's owner), FQ7 (the fumble), FQ8 (an escaped fish and the stock), and every proposal no FD names. They are the fishing decomposition's. *(Rev 11, 2026-12-25: slice 1 is decomposed in `docs/PolishedWorld_Fishing_Decomposition.md`, FID1–FID13 and FI-T1–FI-T19, the shore first. FQ2, FQ7 and FQ8 are answered there and FQ3 for slice 1; FQ4 is slice 3's and stays open. FP2 is taken as a hand line's SIZ against a fish's on a doubling ladder (FID7, FID8); FP4's play answers are `reel` and `slack`, since `give` and `hold` are taken (FID9); FP12–FP14 wait for slice 2.)* *(Rev 12, 2026-12-26: slice 1 is built. What it hands to slice 2 is Fishing Decomposition §13: depth, casts, sinkers, floats, the rod and the rig (OQ-FI3), FP4's *turns*, the journal, FP12's standing angler, and the kit's SIZ, to be weighed again on the ladder.)*

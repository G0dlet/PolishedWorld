# PolishedWorld — Projectile Design Notes (bows, slings and thrown weapons, ammunition in bundles, range in rooms, the shot, breakage and recovery)

> **Rev 6 · 2026-12-16** — four dated notes, docs only, with `docs/PolishedWorld_Hunt_Reconciliation_Decomposition.md` Rev 6 (HR-T5a), after the reconciliation's merge `beedb3a` (PR #46, tagged `alpha-20261216`): RWP8, RWP16 (its `hunt` half), RWP23 and Y1, which Rev 3 handed to the hunting decomposition, say that it did not take them (HRD5) and where they wait — the Hunting note's sounding after Stage 6. No proposal changes.
> **Rev 5 · 2026-12-13** — Stage 5 noted, docs only, with `docs/PolishedWorld_Combat_Closeout_Decomposition.md` Rev 6 (CO-T4b): 9 lines that name Stage 5 gain a dated note — what the stage decided or built and where, or whose the question is now; the locks named are `docs/PolishedWorld_Combat_Design.md`'s. Lines this note's earlier Revs dated are left. Two questions are left with no owner: the balance-and-position layer and RWQ14.
> **Rev 4 · 2026-12-12** — one dated note, docs only, in the first half of slice PJ's close-out (`docs/PolishedWorld_Projectiles_Decomposition.md` Rev 31, PJ-T27a; merged as `909de70`, PR #43, tagged `alpha-20261212`). PJ's twelve locks are built; where the build read a lock otherwise, the Projectiles Decomposition and the Combat Design (Rev 34) date it, and this note's Rev 3 notes stand. **Found at PJ-T21:** core p. 141's note 2 sums the shooter's own group, so RWP-L6's *Legend says only that a group does not add up* is not so for that group; with one term built there the two agree. Nothing else changes.
> **Rev 3 · 2026-12-08** — dated notes, docs only, from the design session of Stage 5's slice PJ (Combat Design Rev 30, §4.19: twelve locks, PJ1–PJ12; Adam, one at a time). Every proposal and question the session locked, answered or handed on says so where it stands, and keeps its words. **Two things here were wrong or are locked otherwise:** RWP-L4 says the book gives no penalty beyond a weapon's Range, and core p. 143 does; and a projectile is an object, not a bundle (RWP4, PJ7), Evennia stacking identical objects in `get`, `drop` and `give`. **The slice is not this note's slice 1:** PJ is the shot in the fight, and the hunting shot (RWP8, RWP23, Y1, half of RWP16) is the hunting decomposition's, which roadmap Rev 104 places after Stage 5. The bow, the arrow, recovery, the quiver and throwing wait (BACKLOG *Arrows: a feather, a bird, a fletcher*). §17 was read at `fac8e2b`; the session read at `d61717c`.
> **Rev 2 · 2026-12-04** — two dated notes, docs only, in the first half of Stage 5 slice DL's close-out (`docs/PolishedWorld_Coin_Decomposition.md` Rev 8, DL-T7a; merged as `8a00fdd`, PR #41, tagged `alpha-20261204-2`): `crumble` no longer deletes what a body holds, so the sink this note counted on for arrows left in a body is gone. Nothing else changes.
> **Rev 1 · 2026-11-10** — first version, docs only, with roadmap Rev 70, BACKLOG Rev 97, README Rev 49 and the series handoff `docs/system_designs/HANDOFF.md` Rev 12. Written from a design chat, the twentieth note in the one-system series, off the queue at Adam's request: how PolishedWorld should handle projectiles. It takes the mechanic half of the queue's *bowyery & fletching\** and leaves the crafts to that note (RWQ12). The chat first drafted the design outside the series method, without prior art; the prior art was read afterwards (§2) and changed four proposals — distance belongs to the encounter (RWP7), shots between rooms wait for Stage 5 (RWP10), breakage falls with skill (RWP19), recovery follows MUME (RWP20) — and two claims in the draft were corrected: there is no wind and no light level in code. Two things were found while writing and are recorded as questions: every single letter for a prefix is taken or reads as a Legend or engine word, so this note uses the stem RW (RWQ16); and a creature's deletion sends what it holds to its home, so an arrow carried inside a fleeing or dying quarry would land in Limbo (RWQ15). **Nothing here is locked.** Every numbered item is a given (RWG…), a proposal (RWP…) or an open question (RWQ…); Stage 5's design session and a decomposition lock them. Code read at `main` `fac8e2b`; Evennia at `v6.1.0`.
> **Canonical:** `docs/system_designs/PolishedWorld_Projectile_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (one feature, before any decomposition).
**Home:** `docs/roadmap.md`, Stage 5, the dated *Projectiles* line (Rev 70); `docs/BACKLOG.md`, *Read EvAdventure's twitch combat before Stage 5's design* (annotated Rev 97, §2.7).
**When to read:** at Stage 5's design session (distance, the hit, shots between rooms and the haven: RWP7, RWP10, RWQ13); at any hunting decomposition that touches the shot (Hunting TP7, TP12; RWP23); when *bowyery & fletching\** is written (arrows, the bundle's yield, the training arrow: RWP6, RWQ6); when Storage's counted goods are decomposed (bundles are counts, as Storage DP9's bins are: RWP4). *(2026-12-13, CO-T4: the session was held on 2026-11-14 and slice PJ's on 2026-12-08: distance is Combat Design PJ2 and PJ3, the hit PD1 and PJ5, shots between rooms SR1; each proposal says so where it stands (Rev 3).)*
**Departs from shipped behaviour in six places**, listed with their source lines in §6. The largest: `hunt` starts to care what the hunter holds.

---

## 1. The idea in one paragraph

A bow is the short end of a long craft. The arrows were cut, headed and bound by the fire the night before; the bundle rides in a quiver on the hip. In the meadow the hunter waits for the wind to drop, draws, holds, looses — and then walks out into the grass to find what she shot: one arrow in the rabbit, one snapped on a stone, one gone for good into the brook. A sling is cheaper and humbler: a lump of clay rolled smooth and dried in the sun, which crumbles where it strikes. Nothing flies through the server and nothing ticks; a shot is decided in one moment, and everything else is the world remembering where the arrows lie.

---

## 2. Prior art

Text games have solved projectiles for decades. The lineage this note follows is MUME's — shoot, then recover your arrows from the floor and the bodies; DragonRealms gives the model for range and aim; Aardwolf gives the warning about shooting between rooms. Sources read on 2026-11-10.

### 2.1 DragonRealms — the model for range and aim

In DragonRealms distance is a state between two combatants, not a property of the room: missile, pole and melee range, changed with advance and retreat. Outdoors a fight starts at missile range, indoors or in a cave at pole range. Aiming is a process: an unaimed shot uses about three quarters of the skill, a fully aimed one about a quarter more than the skill, and the game says when further aiming will not help ([Combat](https://elanthipedia.play.net/Combat), [Aim command](https://elanthipedia.play.net/Aim_command)).

**Worth taking:** distance per encounter, the room setting only where it starts (RWP7); aim as a ramp with a cap (RWP13). **Not for PolishedWorld now:** the balance-and-position layer — Stage 5's to weigh. *(2026-12-13, CO-T4: Stage 5 did not weigh it; no lock, slice or BACKLOG entry holds it, and it has no owner.)*

### 2.2 MUME — the lesson: shoot, then recover

MUME's `recover` gathers spent ammunition from the floor and from corpses into the worn container it came from, never from a living target, and `recover all` takes anyone's. Non-magical missiles break, more often against hard targets and on the killing shot, and a bowstring can snap. Its players list the costs plainly: a quarry that flees takes the arrows with it, forgetting to recover loses them, and being hit cancels a shot ([Newbie guide to missile weapons](https://docs.mume.org/wiki/pages/Newbie_Guide_to_Missile_Weapons), [Shoot](https://docs.mume.org/wiki/pages/Shoot)).

**Worth taking:** recovery from ground and body as one search (RWP20), more breakage on the killing shot (RWP19), the fleeing quarry carrying the arrow (RWP19, Hunting TP12), being hit cancels the shot (RWP18). **Not for PolishedWorld:** shops that sell arrows (pillar 1); magical ammunition that never breaks (every projectile needs a sink); free sling stones searched from the ground — the stone bullet was struck in the alpha content epic (`world/recipes.py:609`).

### 2.3 Aardwolf and MUME — the warning: shooting between rooms

Aardwolf lets archers shoot into the next room, and its help says outright that shooting a mob from there and then running in to backstab is a good way to kill; its counterweights are that the target comes looking for the shooter and that shots cannot pass through safe rooms ([Aardwolf archery help](https://www.aardwolf.com/blog/?p=598)). MUME's own guide teaches the loop of loading, stepping in, shooting and escaping, over and over.

**Worth taking:** the reason shots between rooms wait (RWP10). **Not for PolishedWorld:** shots between rooms before there is a haven and a target that answers back.

### 2.4 Achaea — no lesson for this note

The series looks for an Achaea lesson in every note. Achaea's archery sits in the Chivalry and Subterfuge class skills, and other classes shoot only with bows bought from the artefact shop ([Archery](https://wiki.achaea.com/Archery)), so it says nothing about how a crafted economy feeds bows and arrows. The slot goes to MUME (§2.2).

### 2.5 Project Gorgon — bundles, drying, and arrows back from the body

Project Gorgon has no ammunition slot: the right arrows are drawn from the inventory. Arrows are made in batches of a hundred, the shafts must first dry in real time so an archer has to plan ahead, and autopsying a corpse can return the arrows shot into it. Knowing a creature's anatomy raises the archer's chance of a critical ([Gorgon's archery system](https://wiki.projectgorgon.com/wiki/Elder_Game:_Gorgon%27s_Archery_System)).

**Worth taking:** bundles (RWP4), drawing without a slot (RWP5), arrows back from the body (RWP19). **Not for PolishedWorld now:** anatomy-driven criticals (RWQ14, Stage 5); drying time belongs to the bowyery & fletching note. *(2026-12-13, CO-T4: Stage 5 built the Critical Wound table for creatures (Combat Design CE8, DR11) and no term from knowing an animal; RWQ14 has no owner.)*

### 2.6 Armageddon — fragile arrows, kept in check by skill

Armageddon's players find its arrows too fragile; the answer in the same thread is that a better archer loses fewer, and that scarce arrows keep a strong skill in check ([forum thread](https://gdb.armageddon.org/index.php?msg=120955)).

**Worth taking:** breakage and loss that fall with skill (RWP19).

### 2.7 The tool — Evennia at `v6.1.0`

Evennia has no range and no ammunition. EvAdventure (`evennia.contrib.tutorials.evadventure`) — BACKLOG's first reading for Stage 5 — has twitch combat but its only missile is `EvAdventureThrowable`, a one-use consumable weapon (`objects.py:270`); there is no notion of distance, loading or recovery. What the project already uses carries the rest: the Cooldowns contrib (`evennia.contrib.game_systems.cooldowns`, `CooldownHandler` at `cooldowns.py:62`, on characters as `caller.cooldowns`) and the containers contrib under the project's `Container` (`typeclasses/containers.py:32`). One engine fact matters (RWQ15): `DefaultObject.delete()` clears an object's contents to their home before deleting it (`evennia/objects/objects.py:1538`, `:1579`, `:1348`).

---

## 3. Design goals

- **RWG1 — Every projectile is player-made.** No NPC sells an arrow or a bow (pillar 1). Each projectile has a source and a sink; this design is what gives the shipped bow, sling, spear and bullet their sink.
- **RWG2 — Real time with cooldowns, not rounds.** Roadmap Stage 5's stance. Legend's Combat Actions become beats of the one timed-action slot (`world/timed_actions.py`). *(2026-12-13, CO-T4: locked as Combat Design CT1–CT4 and CT6: a beat of one's own from a pool of Combat Actions, the attack held in `ndb.timed_action`.)*
- **RWG3 — Nothing flies and nothing ticks.** A shot resolves in one synchronous call. Spent ammunition carries a timestamp and is read when someone looks.
- **RWG4 — One writer for ammunition counts.** One module lowers and raises counts; commands never do (P-2).
- **RWG5 — The hunting shot is not combat.** Hunting §16 makes Stage 5 not a prerequisite for the shot; whatever this note adds to `hunt` must work without Combat Styles.
- **RWG6 — Skill shows in reading, not typing.** Wind, light, distance and the stalk decide a shot; no reaction-time minigame (Hunting and Fishing decided the same).
- **RWG7 — Damage goes through the one chokepoint**, `apply_health_damage()` (`typeclasses/characters.py:1184`), on the hit-location model roadmap Rev 20 locked.

---

## 4. Legend alignment

**Rules as written:**

- **Ranged Combat styles** — p. 14: each style starts at DEX×2, tracked separately per style (Close Combat at STR+DEX).
- **Ranged weapon qualities** — p. 105: Range is the effective range and the maximum is twice it; Load is the Combat Actions to reload; STR/DEX minimums cost −5 % per point below; Size is how forceful the ammunition is, read against a parrying shield.
- **Ranged weapons table** — p. 109: short bow 1D6, 80 m, Load 1, 9/11, L, ENC 1, AP/HP 4/4; sling 1D8, 200 m, Load 1, –/11, L, ENC —, 1/2; staff sling 2D6, 100 m, Load 3, H, ENC 2; long bow 1D8, 175 m, Load 1, 13/11, H; javelin 1D8, 30 m, H, ENC 1. Damage Modifier applies to all of these (Y).
- **Ammunition** — p. 110: arrows, wood-headed arrows and sling bullets are AP/HP 1/1 and too light to score ENC; broadhead arrows lose 25 % range and add 2 damage against the unarmoured; the fishing arrow gives +10 % to Survival; sling bullets can be retrieved easily. No rule for recovering arrows.
- **Ranged attacks** — p. 140: missiles are parried only by shields; otherwise the defender dives aside with an opposed Evade (p. 136). Each Combat Action spent aiming adds the shooter's critical range — one tenth of the skill, rounded up.
- **Situational modifiers** — p. 141: wind (−5 / −10 / −50 %, gale an automatic miss), target movement (−10 / −20 %), visibility (−20 % partial darkness or mist, −40 % darkness or fog), size (−10 % per SIZ under 5, +10 % per 10 SIZ over 20), target and attacker condition. Within a group not cumulative; groups add.
- **Firing into a crowd** — pp. 141–143: a hit on a covered location strikes someone adjacent.
- **Ranged fumbles** — p. 131: a d20 table — lose the target, drop, snare, the string snaps or the weapon is lost, damage to the weapon, hit an ally, misfire.
- **Throwing** — p. 47: Athletics for improvised objects, one metre of range per point STR exceeds the object's ENC; thrown weapons use their own skill.

**In code:** five skills — perception, stealth, athletics, craft, hunting (`world/chargen.py:59–65`); no Ranged Combat style and no Evade for characters. Creatures carry `flee_skill`, which the hunt reads as Evade (Hunting TP-L3).

**Departures and readings:**

- **RWP-L1 — Before Stage 5 the hunting shot rolls `hunting`.** Track and kill is one skill today (Hunting TP-L1); a first Ranged Combat style would be a second skill for the same act (RWQ1). *(Rev 3: decided otherwise by Combat Design CS3 — `shoot` rolls the launcher's style and `hunt` keeps `hunting` — and PJ leaves `hunt` alone (PJ1, PJ11).)*
- **RWP-L2 — Combat Actions become beats.** Load N is a timed action of N beats; aiming adds its bonus per beat. A beat's length in seconds is a calibration constant (RWQ10). *(Rev 3: so — a beat to load and a beat to loose, each a Combat Action, inside the fight's one beat; a beat is the round over the body's own Combat Actions, as a blow's is (PJ4; CT2).)*
- **RWP-L3 — Metres become three distances** — close, open, far (§8). *(Rev 3: two, close and open; a third waits for a room that needs it (PJ3; Combat Design OQ-PJ3).)*
- **RWP-L4 — Beyond effective range, −20 %.** Legend gives no penalty between effective and maximum range; this one is the project's, flagged as not Legend (RWQ5). *(Rev 3: **wrong about the book.** Core p. 143,* Range*: a target within twice the weapon's Range is attacked at half the skill, and one beyond that is missed. PJ has no Range term, both steps lying inside every launcher's Range (PJ5 (5)); when one comes it is the book's.)*
- **RWP-L5 — Arrow recovery is the project's own rule** (§10); Legend has none. *(Rev 3: not built in PJ — a clay bullet is spent by every shot (PJ9); recovery waits for the arrow, BACKLOG* Arrows: a feather, a bird, a fletcher*.)*
- **RWP-L6 — Within a modifier group the worst term applies.** Legend says only that a group does not add up; which term counts is this note's reading. *(Rev 3: locked, PJ5 (3).)* *(Rev 4, 2026-12-12: core p. 141's note 2 sums the shooter's own group, so for that group the book has a rule, and it is another. With one term built in that group, prone −20 %, the two agree; a second term of the shooter's asks again — Projectiles PJ-T21, Combat Design PJ5 (3)'s note.)*
- **RWP-L7 — Damage dice wait for Stage 5.** Before creatures have General HP and Critical Wounds (roadmap Rev 20), a hunt's win kills or wounds by Hunting TP12's margin and the launcher changes only the odds. *(Rev 3: decided by Combat Design PD1 and CR1; a shot's dice go through the door a blow's do (PJ5).)*

---

## 5. The loop

1. **Make.** A bullet is rolled from clay; later an arrow is cut, headed and fletched (*bowyery & fletching\**). It comes out as a bundle (RWP4, RWP6).
2. **Carry.** The bundle rides in a worn quiver or pouch (RWP5).
3. **Load.** A beat or more, nothing spent yet (RWP12).
4. **Aim.** Optional; the bonus rises to a cap (RWP13).
5. **Loose.** Everything is checked again, the count drops by one, one roll decides (RWP16–RWP18).
6. **Find.** Walk out and `recover` what the grass and the body give back (RWP19, RWP20).

---

## 6. Departures from shipped behaviour

Each row is a change to behaviour that `main` has today; each is a proposal for the slice that ships it (§16).

| # | Shipped today | Proposed | Where shipped |
|---|---|---|---|
| Y1 | `hunt` resolves with nothing in hand, at any distance, as one opposed roll | With a launcher it reads the launcher's terms and spends ammunition at release; without one only at close distance after a good stalk (RWP23, RWQ8) *(2026-12-16, HR-T5a: not taken — the hunting shot waits whole for the Hunting note's sounding after Stage 6 (Hunt Reconciliation HRD5, its §10, point 3); `hunt` still resolves with nothing in hand, and its help says it knows nothing of a sling (HR-T3).)* | `commands/hunting_commands.py:96–106` |
| Y2 | `BOW`, `SLING`, `SPEAR` and `SLING_BULLET` are plain `typeclasses.objects.Object` with only `enc`, each marked *SINK: none* | Launcher, Ammunition and Throwable typeclasses with Legend's stats (RWP1–RWP3) | `world/prototypes.py:463–473`, `:802–813`, `:830–855` |
| Y3 | Every sling bullet is its own object; one lump of clay makes one bullet | Bundles with a count; the yield per lump is the bowyery note's (RWP4, RWP6) | `world/recipes.py:603–622` |
| Y4 | Twenty `enc` 0 items count as 1 ENC by counting objects | A bundle counts as its `count` (RWP4, RWQ3) | `world/encumbrance.py:50`, `:180` |
| Y5 | A creature's death creates an empty corpse and deletes the creature, whose contents Evennia sends home | Projectiles the creature carries go into the corpse first (RWP19, RWQ15) | `typeclasses/creatures.py:61–112`; `evennia/objects/objects.py:1538`, `:1579` (6.1.0) |
| Y6 | Rooms have no distance of any kind | Rooms have an authored span; the six seeded rooms get one (RWP7) | `world/seed_data.py:81–144` |

Unchanged: the hunt's claim (`commands/hunting_commands.py:84–89`) and its 30 s cooldown (`:26`, `:106`); harvest and its templates; and the corpse's `crumble`, which deletes what a body holds (`typeclasses/corpse.py:166`) — arrows left in a body past its time are lost with it, a sink MUME's players know well (§2.2). *(Rev 2: no longer — since Stage 5 slice DL, merged as `8a00fdd` (PR #41), tagged `alpha-20261204-2`, `crumble()` moves what a body holds to its room and deletes only the carcass (the Coin Decomposition's DL1). An arrow left in a body past its time lies on the floor for anyone. Nothing ends it there until something ends an item that lies (OQ-DL1; BACKLOG *Decay for an item that lies*).)*

*(Rev 3, Combat Design §4.19: PJ carries out none of the six rows as written. Y1 is the hunting decomposition's (PJ1, PJ11). Y2 was overtaken by GR: the sling, the bow and the spear are `Weapon`s with rows in `world/gear.py` since `e6c9e2b`, and the bullet stays a plain object with one field more (PJ9 (2)). Y3 and Y4 fall with the bundle (PJ7). Y5 waits with the arrow (PJ9 (3)). Y6 becomes the step a pair begins at, a field of the seed (PJ2 (3)).)*

---

## 7. Launchers, ammunition and bundles

**RWP1 — `Launcher`.** A mixin beside `DurableObject` (`typeclasses/durable.py:31`) for the bow, the sling and later the staff sling: `ranged_category`, `range_m`, `load_beats`, `damage`, `damage_mod`, `str_min`, `dex_min`, `missile_size` and `ammo_kind`, all from p. 109; state `loaded`, held in `ndb` (RWP17). *(Rev 3: overtaken by GR — a row in `world/gear.py` keyed on the prototype, with `range_m`, `load` and `damage_modifier`. PJ adds the ammunition a launcher takes, a field of the row (PJ8), and `loaded` is a mark in `ndb` (PJ4 (3)).)*

**RWP2 — `Ammunition`.** A tag `ammo_kind` (arrow, bullet) and `head` (wood, bone, clay; later flint and metal), `range_mult`, `damage_bonus`, `break_chance` and `maker`. *(Rev 3: PJ gives the bullet one field — that every shot spends it (PJ9 (2)); the rest waits for the arrow.)*

**RWP3 — `Throwable`.** For the spear and the javelin, later the dagger and the hatchet: `range_m` and `damage`; a throw sends the object itself, which then follows the projectile's fate (§10). *(Rev 3: waits; throwing is outside PJ (PJ1).)*

**RWP4 — One bundle, not one object per projectile.** A bundle is one object with a `count`, as Storage's bins hold counts (Storage DG3, DP9) and Project Gorgon makes arrows by the hundred (§2.5). Twenty arrows per hunter and ten hunters would otherwise be hundreds of rows, each shot a move or a delete, each `get arrow` a multimatch. *(Rev 3: **locked otherwise, PJ7** — a projectile is an object. Evennia 6.1.0's `get`, `drop` and `give` take a number and search stacked among identical objects (`commands/default/general.py:384–609`), and `inventory` groups by key and description, which answers the multimatch and the listing; the rows remain, and BACKLOG* Counted goods *carries the bundle as a system of its own, with Storage DP9.)*

- **Merge** on receive when prototype, `head`, quality and `maker` match, through the one receive path (`receive_or_set_down`, `typeclasses/characters.py:1624`); otherwise two bundles stand side by side.
- **Split** on `drop 5 arrows` and `give 5 arrows to X`, in the same synchronous call. Barter moves objects by assignment, which runs no hook, so a part of a bundle is split off before it is offered.
- **Weight** counts the `count`, not the object (Y4, RWQ3).

**RWP5 — Quivers and pouches are worn containers.** A quiver (arrows) and a bullet pouch (sling) are `Container`s with a small ENC capacity, worn on the body; the shipped rules hold — no nesting, `put` only into containers (`typeclasses/containers.py:44`). There is no ammunition slot: ammunition of the launcher's kind is drawn from a worn container first, then from the inventory (§2.5), and a bundle in a backpack costs time (RWQ4). *(Rev 3: not in PJ — a shot takes from what the body carries itself (PJ7 (4)); the quiver and the pouch come with the arrow.)*

**RWP6 — The craft makes bundles.** `SlingBulletRecipe` makes one bullet per lump and says its batch size waits for the mechanic that uses it (`world/recipes.py:606–608`). Legend prices bullets in tens (p. 110). The yield per lump, and every arrow recipe, is the bowyery & fletching note's. *(Rev 3: a batch is the recipe's own list of outputs, which Evennia spawns whole (`contrib/game_systems/crafting/crafting.py:873`); its number is PJ's decomposition's, against four to eight bullets a fight in the session's model (PJ7 (3), PJ9).)*

---

## 8. Range in a room-based world

**RWP7 — Distance belongs to the encounter, not the room.** Each shooter–target pair has a distance: close, open or far. A room's authored span — `tight` (indoors, dense wood), `open` (a clearing, the meadow, the brook) or `wide` (open plain, a lake shore), `open` when unset — sets only the distance an encounter starts at, as DragonRealms starts indoor fights at pole range and outdoor ones at missile range (§2.1). Moving the distance (advance, retreat) is Stage 5's. The distance lives in `ndb` on the encounter, never on the room, so two hunters in one meadow can stand at different distances from their quarry. *(Rev 3: locked as PJ2 and PJ3, with two steps and three rules this note did not have — pairs are independent, a pair's distance never grows inside a room, and a pursuer arrives close (PJ6 (2)). The room's span is a field that says where a pair begins.)*

**RWP8 — The stalk sets the distance in a hunt.** Hunting TP7 already gives the shot a term from the stalk's tier. The same tier says how far the quarry stands: *unseen and close* puts it at close range whatever the room; a poor stalk leaves it at the room's starting distance. Stalking well is how a javelin hunter gets a throw at all. *(Rev 3: the hunting decomposition's (PJ1, PJ11).)* *(2026-12-16, HR-T5a: not taken — HRD5 keeps the hunting shot whole for the Hunting note's sounding after Stage 6, which reads it against Adam's direction: in the end an animal is felled in the fight, and the stalk gives something the fight then uses (Hunt Reconciliation §10, points 1–3).)*

| Distance | Stands for | Short bow (80 m) | Sling (200 m) | Javelin (30 m) | Improvised throw |
|---|---|---|---|---|---|
| Close | up to about 10 m | effective | effective | effective | by STR − ENC (p. 47) |
| Open | up to about 50 m | effective | effective | beyond effective | out of range |
| Far | up to about 200 m | beyond effective | effective | out of range | out of range |

**RWP9 — Beyond effective range costs −20 %; past maximum the shot is refused** before anything is spent (RWP-L4, RWQ5). *(Rev 3: not built, and not the rule to build; see RWP-L4.)*

**RWP10 — Shots between rooms wait for Stage 5.** An exit could be authored as a sightline (`db.sightline`) for shots into the next room, one distance step beyond that room's span. Aardwolf and MUME show what it invites: shoot from outside, step back, repeat — kiting a target that cannot reach the shooter (§2.3). When it comes, the target learns where the shot came from and the haven blocks it (Comfort EP9, EP10; RWQ13). *(Rev 3: decided by Combat Design SR1, and kept by PJ6 — which found that a distance inside the room opens the same kiting at a range's edge with no shot between rooms, and closes it there.)*

**RWP11 — Stage 6 replaces the bands with distance.** XYZGrid and wilderness rooms carry coordinates (Evennia Reference §14), so distance becomes arithmetic and the table above the fallback for authored rooms. Spans are room data and never stored on a projectile, so nothing migrates.

---

## 9. The shot

**RWP12 — `load`** is a timed action of the launcher's `load_beats` (sling 1, short bow 1, staff sling 3). It needs the launcher in hand and ammunition of its kind carried, and only marks the launcher loaded. *(Rev 3: locked otherwise, PJ4 — loading is a beat of the fight's own slot, and `load` is a command of its own only outside a fight.)*

**RWP13 — `aim`** adds the shooter's critical range, one tenth of the skill rounded up, per beat (p. 140), up to a cap (RWQ10) — as DragonRealms' aim rises until the game says more will not help (§2.1). Moving, starting another timed action or being targeted ends it. *(Rev 3: locked otherwise, PJ4 (5) — before the opening shot only, three beats at most, broken by walking or a blow that lands. In the session's model an archer who aims before every shot loses fights the same archer wins unaimed.)*

**RWP14 — One modifier function.** `shot_modifiers()` sums p. 141's groups (RWP-L6), the range term (RWP9), aim and `physical_modifier()` (`typeclasses/characters.py:603`, the −20 % overload). It returns each term with a label, so the shooter is told why a shot was hard: *the wind gusts across the meadow*. Two of its groups read systems that do not exist yet: wind (no wind in code — `WEATHER_STATES` is clear, raining, snowing, foggy, `world/weather.py:23`; Hunting TP-W1 proposes one) and light (no light level in code; Light LP1 and LP10 propose `light_modifier()`). Until they ship, those terms are zero. *(Rev 3: rows in the fight's one modifiers function, with three of p. 141's groups built — the target's size, its condition, the shooter's (PJ5 (3), (4)). What a shooter is told of them is not locked.)*

**RWP15 — `throw <item> at <target>`** uses the weapon's own skill for spears and javelins and Athletics for anything improvised (p. 47). The thrown object leaves the hand and follows §10. *(Rev 3: waits with RWP3.)*

**RWP16 — Release** goes through `shoot <target>`, or `hunt <animal>` with a loaded launcher, and starts the shot's cooldown on `caller.cooldowns` as `hunt` does today. Before Stage 5 only creatures can be targeted. *(Rev 3: `shoot` is locked (PJ3, PJ4): it begins a fight, on the Initiative, and has no cooldown of its own, the beat being its pace. The `hunt` half is the hunting decomposition's.)* *(2026-12-16, HR-T5a: the `hunt` half is not taken (HRD5): `hunt` with a sling in the hand stays `hunt` and spends nothing, and `help hunt` says it knows nothing of a sling (HR-T3). It waits for the sounding after Stage 6.)*

**RWP17 — Spend at release.** `load` takes nothing; the resolver lowers the bundle's count in the same call that rolls the shot. A reload of the server clears the loaded mark and the aim (both `ndb`) and never costs an arrow. *(Rev 3: locked as written, PJ4 (3), (4).)*

**RWP18 — Re-check at release.** Launcher still in hand, ammunition still carried, target still in reach and alive, the timed action still current (`world/timed_actions.py:168`). Any failure cancels the shot for free. Being hit while loading or aiming cancels it too, as in MUME (§2.2), once anything can hit a character (Stage 5). *(Rev 3: locked, PJ4 (4); a blow that lands breaks the aim and leaves the load (PJ4 (5)).)*

---

## 10. Breakage, loss and recovery

**RWP19 — What a shot does to its projectile** (RWP-L5): *(Rev 3: not built in PJ. Every shot spends its clay bullet, hit or miss (PJ9), so nothing lies and nothing is carried in a body; the rest waits for a projectile that survives its shot — BACKLOG* Arrows: a feather, a bird, a fletcher*.)*

- **A hit** puts the projectile in the target. On a creature it is held with the quarry and goes into the corpse on death (Y5); it breaks on a roll against its `break_chance`, more often on a killing shot (§2.2). A wounded quarry that bolts (Hunting TP12) carries the arrow away: it is found where the quarry falls, or lost with the trail. On a character (Stage 5) it stays in the wound until removed. *(2026-12-13, CO-T4: under PvE no shot reaches a character (Combat Design PV1, PD1), and the one projectile built, the clay bullet, is spent at the loosing (PJ9); a projectile in a body waits for the bow — BACKLOG *Arrows: a feather, a bird, a fletcher*.)*
- **A miss** joins the room's spent pile unless the room loses it on a roll against its `loss_chance` — high over water, in a `wide` room and in darkness, low on bare ground.
- **Skill spends fewer arrows.** Both chances fall as the shooter's skill rises (§2.2, §2.6). A skilled archer is cheaper to keep supplied, which makes skill an economic lever and not only a better roll.
- **A sun-dried clay bullet that hits always crumbles** — the cheap, honest ammunition. A fired bullet breaks less often, after the kiln (Pottery PQ16).
- **Spent piles age lazily.** One pile per room and kind, with a timestamp, swept when the room is read, as corpses are (`typeclasses/rooms.py:358`). Rain, snow and passing feet bury it; after a calibrated span it is gone.

**RWP20 — `recover` is a search, not a pick-up.** One command gathers what the room holds — the spent pile and the projectiles in any corpse there — into the right worn container, as MUME's `recover` does; nothing is taken from a living target, and a body's own locks hold (a player's corpse in its grace window, `typeclasses/corpse.py:279–293`). Finding the pile is a Perception test whose difficulty rises with grass, snow, darkness and the room's span; a success returns part of the pile at a time. A spent pile is never listed by `look`, only hinted at. Anyone may search, as with MUME's `recover all` (RWQ9). *(Rev 3: not built in PJ; with RWP19.)*

**RWP21 — The launcher wears.** A bow and a sling take wear on use (`DurableObject.apply_wear`, `typeclasses/durable.py:43`). A ranged fumble (p. 131) can snap the string: the bow keeps its condition but cannot shoot until restrung with twine, a `repair` that reads `db.repair_materials` (`commands/repair_commands.py:121`). *(Rev 3: locked in part, PJ10 — every shot loosed wears the launcher, and the fumble's* Lose Weapon *sets its condition to 0, which `repair` mends: a snapped cord is no state of its own.)*

**RWP22 — Arrows wait for a feather.** Fletching needs feathers, and the feather is an orphan with no source until a bird can be harvested (`world/material_registry.py:231–235`). Legend's wood-headed arrow (p. 110) is still fletched. The sling needs neither, which is why it leads the layers (§16, RWQ6). *(Rev 3: so — the bow waits for a feather and the sling carries PJ (PJ8). That the wood-headed arrow is fletched was not found in the book at the session.)*

---

## 11. Hunting and the world the shot reads

| System | What the shot reads or writes | Seam |
|---|---|---|
| Hunting | Keeps `opposed_check(hunting, flee_skill)`; adds the launcher's terms, spends at release, takes distance from the stalk (RWP8) | `commands/hunting_commands.py:96–106`; Hunting TP7, TP12 |
| Creatures | Target size from `siz` — −10 % per SIZ under 5 (p. 141) | `typeclasses/creatures.py:48` (default 8) |
| Corpse | Holds embedded projectiles; `recover` reads it; `crumble` deletes them with the body *(Rev 2: since DL, `crumble` leaves them on the floor)* | `typeclasses/corpse.py:166` |
| Weather | Rain and snow raise loss and burial; wind once it exists | `world/weather.py:23`; Hunting TP-W1 |
| Light | Partial darkness −20 %, darkness −40 % once a light level exists | Light LP1, LP10 |
| Encumbrance | Overloaded −20 % on the roll; bundles weigh by count | `typeclasses/characters.py:603`; `world/encumbrance.py:63` |
| Fishing | The fishing arrow, +10 % to Survival (p. 110) | Fishing FP3 |
| Activity log | A shot that spends and a recovery are economic events (RWQ7) | `world/activity_log.py:60` |

**RWP23 — What `hunt` does without a launcher.** Today a won `hunt` kills with bare hands. Proposed: a weaponless hunt is possible only at close distance after a good stalk, with a penalty; with a launcher it reaches as far as the launcher does. It gives the sling a reason to exist on day one without taking the hunt from anyone (Y1, RWQ8). *(Rev 3: the hunting decomposition's (PJ11).)* *(2026-12-16, HR-T5a: not taken (HRD5): a won `hunt` still fells with nothing in hand, and RWQ8 goes to the sounding after Stage 6 with the rest of the hunting shot (Hunt Reconciliation §10, point 3).)*

**RWP24 — Damage waits.** Before Stage 5 the launcher changes the odds, never hit points (RWP-L7). Its dice, Impale and Stun Location enter with General HP and Critical Wounds. *(Rev 3: decided by Combat Design PD1.)*

**RWP25 — The rabbit and the size term.** Read as written, a SIZ 2 rabbit costs −30 % to hit, which would make the shipped quarry a poor target for any launcher. The rabbit's SIZ is still open (Hunting TQ6); the size term is calibrated with it, not after. *(Rev 3: PJ5 (3) builds the size term as printed, so a shot at the rabbit, SIZ 4, is at −10 %; its SIZ is still open (Combat Design OQ-CE1).)*

---

## 12. The shape in Evennia

**RWP26 — One pure module owns the shot.** `world/ranged.py`: `shot_modifiers()`, `resolve_shot()` and the count writes (RWG4), over `opposed_check` (`world/skillcheck.py:127`). It imports no command and can be tested without the database: every p. 141 group, the within-group rule, the distances and the aim cap. *(Rev 3: locked otherwise, PJ5 — a shot is the exchange a blow is, not a resolver beside it. Where the code lives is the decomposition's.)*

**RWP27 — Thin commands.** `load`, `aim`, `shoot`, `throw` and `recover` start timed actions or call the resolver; `hunt` gains the launcher path. In-game protocols start with `inventory`, as the Testing Reference asks. *(Rev 3: `shoot`, `load` and `aim` (PJ4); no `throw` and no `recover` in PJ.)*

---

## 13. Economy

Ammunition is the steadiest sink PolishedWorld can have: every shot either breaks, loses or returns its projectile, and the losses fall on the materials that already have sources.

| Material | Source today | New sink | Ready? |
|---|---|---|---|
| Clay | the clay bank at the Brook (`world/prototypes.py:447–461`) | bullets that crumble | yes |
| Leather | `LeatherRecipe` | sling, quiver, pouch | yes |
| Twine | plant fibre | bowstrings, restringing | yes |
| Stick, wood | deadfalls, trees | shafts, wood-headed arrows | yes |
| Bone | creature harvest | bone heads | yes |
| Feather | none — bird harvest is DATA (`world/material_registry.py:231`) | fletching | blocked on a bird |
| Flint | the flint scatter | knapped heads (series queue) | later |

**Services it creates:** the fletcher who sells bundles, the bowyer who strings and restrings, the hunter who sells arrows found in the meadow, and the one who finds other people's.

**Logging:** whether a shot and a recovery are new activity-log kinds or fields on `consume` and `gather` is decided with Hunting TQ10 (RWQ7).

---

## 14. Multiplayer and server load

A shot is safe when it reads and writes in one synchronous call at release; Evennia runs commands one at a time on the reactor, so the races are across time, not threads.

- **Counted twice:** a hunter loads, then gives the bundle away — nothing was taken at load (RWP17), and release re-checks (RWP18).
- **Two hunters, one quarry:** the shipped claim refuses the second (`commands/hunting_commands.py:84–89`); `at_death`'s pk check is the second line.
- **Two players, one pile:** `recover` lowers the pile's count and deletes it at zero in the same call; the second finds what is left.
- **Bundles that should merge after a barter:** assignment runs no hook, so two bundles stand until the next receive (RWP4).
- **Aim stacked forever:** capped, and ended by moving, another timed action or being targeted (RWP13).
- **Load:** no script per projectile and no ticker per pile; a shot is one roll, a few attribute reads, one count write and one room message. One spent pile per room and kind keeps a busy meadow at a few objects.

---

## 15. Immersion extras

- **Fletching by the fire** — the evening's work before the morning's hunt; the Comfort note's good evening has a task in it.
- **The maker's line** — a recovered bundle says whose hands made it, as a garment does (Textiles WP9): finding someone else's arrows in the meadow is a small story.
- **The signal arrow** — Legend's whistling arrow (p. 110), heard far off; a call for help before there is any other.
- **Practice butts** — a straw butt at the clearing, after MUME's archery targets: arrows that never break there, and a place to learn the commands.

---

## 16. Layers — a suggested order

1. **Now — this document.** Docs only.
2. **Slice 1 — the sling.** No new material: RWP1, RWP2, RWP4, RWP5, RWP7, RWP8, RWP12–RWP14, RWP16–RWP20, RWP23, RWP26, RWP27 and rows Y1–Y6. The hunting shot is not combat (RWG5), so it can ship before Stage 5; when is the roadmap's to decide. *(2026-12-13, CO-T4: Stage 5 shipped the sling in the fight instead (Combat Design PJ1); the hunting shot is the hunting decomposition's, which roadmap Rev 104 places after Stage 5.)*
3. **Slice 2 — arrows and the bowyer's kit**, with *bowyery & fletching\**: RWP6, RWP21, RWP22.
4. **Slice 3 — throwing**: RWP3, RWP15.
5. **At Stage 5:** Combat Styles and the character's Evade, shields and missile size, damage dice (RWP24), firing into a crowd, shots between rooms with the haven (RWP10), anatomy (RWQ14). *(2026-12-13, CO-T4: Stage 5 brought the styles (Combat Design CS1–CS3), Evade (CS1, ML12), a shield's parry of a shot with the launcher's Size against it (PJ5 (1)), the dice (PD1) and no shots between rooms (SR1); firing into a crowd waits for player against player (OQ-PJ1), and anatomy (RWQ14) has no owner.)*
6. **At Stage 6:** coordinates replace the bands (RWP11).

**Prerequisites for slice 1:** RWQ1, RWQ3, RWQ5, RWQ8 and RWQ15 locked. **Not prerequisites:** the webclient, Stage 4.6, wind and light (their terms read zero until they ship).

---

## 17. Seams in today's code (read at `fac8e2b`; Evennia at `v6.1.0`)

| Need | Seam | Where |
|---|---|---|
| The shot | claim, roll, cooldown | `commands/hunting_commands.py:26`, `:84–89`, `:96–106` |
| The escape | flee or delete | `commands/hunting_commands.py:152` |
| Creatures | death, corpse, size | `typeclasses/creatures.py:48`, `:61–112` |
| Corpses | crumble; grace lock | `typeclasses/corpse.py:166`, `:279–293` |
| Lazy sweep | room receive | `typeclasses/rooms.py:358` |
| Rolls | skill and opposed | `world/skillcheck.py:58`, `:127` |
| Timed actions | busy, start, current, claim, interrupt | `world/timed_actions.py:89`, `:107`, `:168`, `:198`, `:229` |
| Cooldowns | character handler | `typeclasses/characters.py:155` |
| Overload | modifier; penalty | `typeclasses/characters.py:603`; `world/encumbrance.py:63` |
| Weight | small items; receiving | `world/encumbrance.py:50`, `:180` |
| Receiving | one path | `typeclasses/characters.py:1624` |
| Damage | chokepoint | `typeclasses/characters.py:1184` |
| Skills | the five; improvable set | `world/chargen.py:59–65`; `typeclasses/characters.py:892` |
| Containers | class; refusal | `typeclasses/containers.py:32`, `:44` |
| Wear and repair | durable; materials | `typeclasses/durable.py:31`, `:43`; `commands/repair_commands.py:121` |
| Goods | bullet, sling, spear, bow; clay bank | `world/prototypes.py:463–473`, `:802–813`, `:830–855`, `:447–461` |
| Recipes | sling, bow, bullet | `world/recipes.py:421–430`, `:457–466`, `:603–622` |
| Registry | feather | `world/material_registry.py:231–235` |
| Weather | states | `world/weather.py:23` |
| Log | kinds | `world/activity_log.py:60` |
| Seeded rooms | six | `world/seed_data.py:81–144` |
| Engine | delete clears contents home | `evennia/objects/objects.py:1348`, `:1538`, `:1579` |
| Contribs | throwable; cooldowns | `evennia/contrib/tutorials/evadventure/objects.py:270`; `evennia/contrib/game_systems/cooldowns/cooldowns.py:62` |

Re-read every row against live source before a decomposition locks anything (lesson: live source wins). *(Rev 3: PJ's design session read the fight, the slot, the gear rows, the creature's turn, weight, the recipes and the log again at `d61717c` (Combat Design §4.19); most rows above have moved, and each is read once more at PJ's decomposition.)*

---

## 18. Open questions

- **RWQ1** — Which skill takes the shot before Stage 5? *Leaning (chat, 2026-11-10): `hunting` (RWP-L1); Stage 5 introduces styles once, for melee and missiles together.* *(Rev 3: decided otherwise — Combat Design CS3.)*
- **RWQ2** — A bundle or one object per projectile? *Leaning (chat): a bundle (RWP4).* *(Rev 3: **an object** — PJ7.)*
- **RWQ3** — Does weight count a bundle's `count` (Y4)? *Leaning (chat): yes, with a test that twenty arrows in one bundle weigh what twenty loose ones would.* *(Rev 3: falls with the bundle; twenty bullets weigh 1 ENC as twenty small items do (PJ7 (2)).)*
- **RWQ4** — Ammunition drawn from a backpack: a penalty, or one extra load beat? *Leaning (chat): one extra beat.* *(Rev 3: falls for PJ — a shot takes only from what the body carries itself (PJ7 (4)).)*
- **RWQ5** — Beyond effective range: −20 %, or nothing? *Leaning (chat): −20 %, flagged as not Legend; refused past maximum (RWP9).* *(Rev 3: neither — the book's rule is p. 143's, and PJ needs none; see RWP-L4.)*
- **RWQ6** — Arrows before birds: wait for a feather source, or ship an unfletched training arrow with a penalty? *Leaning (chat): wait, and let the sling carry slice 1 (RWP22).* *(Rev 3: wait — PJ8.)*
- **RWQ7** — Activity log: new kinds for a shot and a recovery, or fields on `consume` and `gather`? *Decide with Hunting TQ10.* *(Rev 3: neither — `slay`'s `how` gains `shot`, and no line is written for a shot; what is spent is read from the `craft` lines (PJ12).)*
- **RWQ8** — The weaponless `hunt` (Y1, RWP23): as today, or only at close distance after a good stalk? *Leaning (chat): close only.* *(Rev 3: the hunting decomposition's (PJ11).)*
- **RWQ9** — Other people's arrows: anyone may recover them, or only the shooter for a grace window? *Leaning (chat): anyone, with the maker's line on the bundle (§15).* *(Rev 3: waits with recovery (PJ9 (4)).)*
- **RWQ10** — How long is a beat, and how many beats of aim? *Leaning (chat): one calibration constant now, set with Stage 5's cooldown model.* *(Rev 3: a beat is the body's own, the round over its Combat Actions (CT2); aim's ceiling is three beats (PJ4 (5)).)*
- **RWQ11** — Do fog or night shrink a room's span? *Leaning (chat): no; the visibility terms carry it, and span stays authored data.*
- **RWQ12** — One note or two? *Leaning (chat): this note owns the mechanic; the queue's* bowyery & fletching\* *owns the crafts (arrows, drying, yields, bows by wood).*
- **RWQ13** — Shots between rooms (RWP10): never, at Stage 5 with the haven and a target that comes looking, or earlier? *Leaning (chat): Stage 5, after the haven is decided.* *(Rev 3: decided by Combat Design SR1, kept by PJ6.)*
- **RWQ14** — Does knowing an animal, from hunting and harvesting it, add to a shot, as Project Gorgon's anatomy feeds criticals (§2.5)? *Leaning (chat): no new term before Stage 5's criticals.* *(2026-12-13, CO-T4: open, with no owner: Stage 5's criticals are the Critical Wound table (Combat Design CE8, DR11), and no slice added a term for knowing an animal.)*
- **RWQ15** — Found while writing: `delete()` clears an object's contents to their home (`evennia/objects/objects.py:1579`), and a quarry is deleted when it dies (`typeclasses/creatures.py:112`) and when it escapes with no exit (Hunting D5), so a projectile held inside it would land in its home. *Leaning: no projectile ever lives inside a creature; the quarry carries a count (`db.carried_projectiles`), turned into objects in the corpse at death and into the room's spent pile when it is deleted on escape — with a test for each path.* *(Rev 3: still true at `d61717c`, and not met in PJ, where nothing is carried in a creature (PJ9 (3)); it waits with the arrow.)*
- **RWQ16** — The letter. Every single letter is taken by a series note or a departure row, or reads as a Legend or engine word (AP, HP, MP — Legend's Magic Points — SP, XP; IP and OQ are taken elsewhere). *Leaning: the stem RW, for ranged weapons (RWP/RWQ/RWG, 0 hits across `docs/`, `world/`, `commands/`, `typeclasses/`, `server/`); departure rows Y, which had no hits.*

---

## 19. Considered and not proposed

- **An ammunition slot.** Too fiddly and too narrow (§2.5); a worn quiver does its work (RWP5).
- **Projectiles in flight as objects or scripts.** Nothing flies and nothing ticks (RWG3).
- **One object per arrow.** Hundreds of rows and a multimatch on every `get` (RWP4).
- **Ammunition that never breaks** (MUME's magical arrows). Every projectile needs a sink (RWG1).
- **Sling stones searched from the ground** (MUME). The stone bullet was struck in the alpha content epic, and a free source has no maker (pillar 1).
- **Shots between rooms from the first slice** (Aardwolf). Kiting before there is a haven (RWP10).
- **A reaction-time aiming minigame.** Skill is in reading (RWG6).
- **DragonRealms' balance and position layer.** Stage 5's to weigh, if at all. *(2026-12-13, CO-T4: not weighed by Stage 5, and with no owner.)*
- **An NPC fletcher or arrow shop.** Pillar 1.

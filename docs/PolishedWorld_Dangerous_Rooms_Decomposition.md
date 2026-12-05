# PolishedWorld — Dangerous Rooms Decomposition (Stage 5, slice 11: DR)

> **Rev 5 · 2026-12-05** — docs only, on `main`: the status line and DR-T3's *Shipped* line, written in the task's own turn; README unchanged. DR-T3's code is on `feature/dangerous-rooms` as `ba3eb2d`, not merged: a room's wait before it is filled again. **Said at DR-T3's STOPP 0, and changing how DRD8 (3) and DR-T3 are built, not what they decide:** the room has the wait and each species in it its own stamp, so a creature missing a minute is not filled with one missing for the wait; a fill removes the stamp as well as a count found whole, where the task's *Approach* named the whole count alone, so a species still short waits a whole wait again — one creature per species per wait, never one sooner than the goal allows; and a wait that is no number of seconds fills nothing, where a room without the field, or with 0, is filled as today.
> **Rev 4 · 2026-12-05** — docs only, on `main`: the status line and DR-T2's *Shipped* line, written in the task's own turn; README unchanged. DR-T2's code is on `feature/dangerous-rooms` as `6516114`, not merged: a creature's home, and a room that counts by it. **Said at DR-T2's STOPP 0, and changing how DR7 and DR-T2 are built, not what they decide:** DRM10 is a count that reads the state and passes over a creature that lies OUT or DYING, where the task's *Mutations* had *a dead creature counted* — `at_death` deletes, so a dead creature is in no query and a count by home cannot be bent to see one; the convention that a creature's prototype key is its species tag is held by a test of every creature prototype, which the wolf's (DR-T12) will meet; and a creature whose home is nothing is passed over as one whose home is Limbo is.
> **Rev 3 · 2026-12-05** — docs only, on `main`: the status line and DR-T1's *Shipped* line, written in the task's own turn; README unchanged. DR-T1's code is on `feature/dangerous-rooms` as `47b43b6`, not merged: the slot asks the body. **Said at DR-T1's STOPP 0, and changing how DR2 and DRD5 are built, not what they decide:** `ObjectParent` answers `may_hold_slot()` alone, and `start_refusal()` stands on the two bodies only, where the task's *Approach* had False and None on `ObjectParent`; `start` refuses a deleted body first, so a deleted character handed to it is refused where it took a slot its first call threw away — a branch no player reaches; and the census reads `has_account` in the fight's two modules as well as in the slot's, wider than DRD5's words. **Found:** `dl_t2.toml`'s DLM7 quotes nothing at `7bf069b`, before DR-T1.
> **Rev 2 · 2026-12-05** — one dated note, in the commit that puts the fight's models and the probe in git (`tools/sim/`: `wolf_sim.py`, `party.py`, `probe_dr1.py` and a README), with Combat Design Rev 26 and README Rev 127. §4 said the probe was outside git and run from `tests/`; it is `tools/sim/probe_dr1.py` now and runs by the label `tools.sim.probe_dr1`. The probe in git differs from the one run for Rev 1 in its docstring and in how `PROBE_V` picks the wolf's variants, and in nothing it computes. No choice, task or figure changes; nothing in the game imports the folder.
> **Rev 1 · 2026-12-05** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 25, `docs/PolishedWorld_Combat_Decomposition.md` Rev 36, BACKLOG Rev 138, roadmap Rev 102, `docs/system_designs/HANDOFF.md` Rev 26 and README Rev 126. Decomposes Stage 5's slice 11, DR, from the thirteen locks of Combat Design Rev 24 (§4.18, DR1–DR13), which this document opens none of. Thirteen choices are this document's, DRD1–DRD13, each taken by Adam on 2026-12-05, one at a time, on the recommendation given; DRD4 closes OQ-DR1. Twenty-five code tasks, a protocol with the merge, and a close-out in two halves (DR-T1–DR-T27) on `feature/dangerous-rooms`, in five components: seven small changes in older modules, a creature's data and the body's answers, a thin danger that can be played after DR-T19, the layers on it, and the close. Anchors read at `main` `0cd13d6`. **Run for this document:** a probe of OQ-DR1 on the game's own fight code, outside git (§4), a read of Evennia 6.1.0's `server/service.py` and `objects/objects.py` from the wheel, and the catalogue loop. **Found while reading, and decided here:** a wolf on *guarded* almost never bites, because a pool of two is full only when nobody strikes it (DRD4); a wolf that Evades is not locked, as the model run for DR12 had it (DRD4); `at_server_start` does run after a reload (§3; DR3's *Not read*); `wounds.unconscious` answers False for every creature (DRD5); a fourth way into a room runs no hook, a new character's arrival (DRD6; DR3 counts three); `CreatureSpawnScript` has no wait of a room's own, so a den would be filled again within five minutes (DRD8); a second knife row in `STYLES` would never be chosen, `_close_style` taking the first row that fits (DRD11; the BACKLOG entry's *smallest fix* does not work as written); and a character's death by a wound's clock does not know what made the wound (DRD10).
> **Canonical:** `docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_Combat_Design.md` §4.18 (DR1–DR13, *What the slice is*, *For the decomposition, from the session*), §2.5, §4.1 (CT1–CT7), §4.2 (PV1–PV4, HV7), §4.8 (HB1–HB3), §4.12 (SR1–SR3), §4.16 (ML1–ML21), §5, §7 (OQ-DR1–OQ-DR4, OQ-HL4); `docs/PolishedWorld_Combat_Decomposition.md` §2 (row 11); `docs/PolishedWorld_Close_Combat_Decomposition.md` (the form; MLD2, MLD6, MLD7, MLD8, MLD11); `docs/PolishedWorld_Timed_Actions_Decomposition.md` (T3, D7); `docs/system_designs/` the Creature Harvesting note (§7, HTP1–HTP5; §11, HTP10); `docs/PolishedWorld_Tone_Guide.md` (§4, §5, §7, §8); `docs/PolishedWorld_Alpha_Runbook.md` §7; BACKLOG *A knife beside a shield is a style with no second hand*, *No line says when a Hero Point is spent on* Glancing Blow, *Armour's warmth in the comfort bands*, *Close combat's small remnants*, *Seasonal supply & population memory*, *Animals as individuals*; *Legend* core pp. 127–147 and *Monsters of Legend* pp. 113 and 122, as the locks read them.
**Status:** **IN PROGRESS** (Rev 5). DR1–DR13 and DRD1–DRD13 are locked; DR-T1–DR-T3 are shipped on `feature/dangerous-rooms` (`47b43b6`, `6516114`, `ba3eb2d`); DR-T4 is next.
**Feature branch:** `feature/dangerous-rooms` — one branch, one merge (ST2). Create it with `git switch -c feature/dangerous-rooms --no-track origin/main`, when DR-T1 writes code.
**Rough scope:** twenty-five code tasks, a protocol with the merge, and a close-out; twenty-seven tasks, and DR-T17 may prove to be two when read against the code — count twenty-seven to thirty. About thirty to thirty-six hours of code: six to eight sessions at 5 h/week. One new module (`world/creature_turn.py`); no new command module and no new command. Changes in `world/timed_actions.py`, `world/melee.py`, `world/creature_wounds.py`, `world/wounds.py`, `world/combat_styles.py`, `world/activity_log.py`, `world/activity_report.py`, `world/harvest_templates.py`, `world/prototypes.py`, `world/material_registry.py`, `world/seed_data.py`, `world/seeding.py`, `world/arrival.py`, `typeclasses/objects.py`, `typeclasses/characters.py`, `typeclasses/creatures.py`, `typeclasses/rooms.py`, `typeclasses/scripts.py`, `commands/hunting_commands.py` and `server/conf/at_server_startstop.py`.
**Philosophy:** skynda långsamt — what an older module owes before what leans on it; the turn on an animal that cannot hurt before the one that can; a danger that can be played before the layers on it; the row least worth its cost last, where it can be lifted out.
**Labels:** DR (locks, in the Combat Design §4.18), DRD (this document's choices, §2), DR-T (tasks), DRM (mutations), OQ-DR (open questions: OQ-DR1–OQ-DR4 in the Combat Design §7, OQ-DR5 on here). `git grep -n -I -E 'DR-T[0-9]|DRD[0-9]|DRM[0-9]|OQ-DR[5-9]|OQ-DR[1-9][0-9]'` gave no line at `0cd13d6`, before they were used. The components are DC1–DC5 (`git grep -n -I -E '\bDC[0-9]+\b'` gave no line).

---

## 1. What the slice is

A player walks west from the Edge of the Woods along a game trail. Two rooms in, a wolf lifts its head; the player is told, alone, that it has been seen. One round later the wolf goes for them: a wait set by its Initiative, then a bite every beat of its own, until the player is down, gone or the wolf is dead. If the player walks out, every attacker has a free blow and the wolf follows a beat behind, as far as its range goes; then it goes home. Someone who falls is bitten last, while anyone else stands.

**What play reaches for the first time:** everything ML built for a body that is struck — the parry, the automatic choice between parry and Evade, Evade's price, HB1's automatic critical on a helpless body, what a Serious and a Major Wound do to a fight, *Glancing Blow* — and what DR adds: a creature's turn, its warning, pursuit and the walk home; a rabbit that flees an attack; the prone state for both kinds of body, *Knockback*, the leap; the rest of a creature's Critical Wound table; a character's leg; `death` and `slay` in the activity log.

**What a new character meets, on the figures run** (§4; Combat Design DR12): alone it falls in nineteen fights in twenty, with or without a shield; with two friends it kills the wolf in about four fights in five. That is the intent (OQ-DR3), and DR13's lines are what will say whether it holds.

**What is not built:** a creature that goes for a creature, wanders, grows skilled or breaks off when hurt (BACKLOG *Animals as individuals*); Hit Locations for a creature (CE4); *Trip Opponent*, *Regain Footing* and a command to stand (DR10); *Knockback*'s metres (DR10, SR2); a path for the walk home (OQ-DR4); a player's own animal (OQ-HL4); a third species.

---

## 2. The locks, and thirteen choices this document makes

The thirteen locks are the Combat Design's (§4.18, Rev 24), with their reasons and what was rejected. One line each here, for the tasks to cite:

| Lock | In a line |
| --- | --- |
| DR1 | The whole row is built, the thin dangerous place first: the turn, the wolf, the rooms; the prone state after. |
| DR2 | The slot's rule becomes the body's answer; a creature holds the same slot, with one `_beat` and one `intent_of`. |
| DR3 | A creature looks about at five events and on no ticker; a hook only sets a delayed call, and a census holds the list. |
| DR4 | A temper is data; prey is a player character that is no statue and that the guard lets through; whoever strikes the creature first, then the last to come in. |
| DR5 | A fallen body is prey, and the last. |
| DR6 | The pace is the species' own already; the book's Initiative with the species' Strike Rank; one round's reaction with a line to the prey alone; tactics a field, default *guarded*. |
| DR7 | It follows inside its range, goes home in one move, and a room counts its creatures by home. |
| DR8 | The wolf, the book's row as it stands; natural weapons as data; the book's Natural Weapon Fumbles; `hunt` refuses a species that fights; a harvest template of its own. |
| DR9 | A creature with no temper flees an attack (the rabbit with the hawk's Strike Rank, +19); one with a temper fights on; HB3 is not read for a creature. |
| DR10 | Lying is a stamp for both kinds of body; the body gets up by itself for a Combat Action; *Knockback* without its metres. |
| DR11 | The leap, one a fight, at the opening; `dazed` and `prone`; rows 15 and 16 are both a lame leg; a character's leg fells it and costs −20 %, and walking is not forbidden. |
| DR12 | Three new rooms beyond Edge of the Woods, and one wolf. |
| DR13 | Two kinds in the activity log: `death` and `slay`. |

**Thirteen choices are this document's.** Each was put to Adam with what the source showed, a recommendation and what was rejected, and taken as recommended. A task's STOPP 0 may change how one is built; what it decides is changed only by saying so (lessons 137, 527).

- **DRD1 — The names.** This document; the branch `feature/dangerous-rooms`, in the form of `feature/hero-points`; the labels above. *Why:* the slice is *dangerous rooms* in the slice map, in §4.18 and in `0cd13d6`. *Rejected:* *Predators* or *Creature Turn* for the document (`PolishedWorld_Creatures_Decomposition.md` is CE's, and the slice is more than the turn); `feature/wolf` (it names one species where the slice also changes the rabbit and a character's leg); components A–C (more than three, and ML's numbered prefix could be searched).
- **DRD2 — Five components, and a danger that can be played before the layers.** DC1, what the older modules owe, each task on its own; DC2, a creature's data and the body's answers; DC3, the thin danger — flight and the walk home first, then the look, the warning, the attack, pursuit, and the rooms last; DC4, the layers — the prone state, *Knockback*, the leap, the table, the leg, and the creature's fumble table last; DC5, the close. *Why:* DR1 locks the turn, the wolf and the rooms before the prone state; the log early means every in-game check from DC3 on leaves lines for DC5's protocol; the rooms last in DC3 because a den with a wolf that stands still shows nothing, and the seed on a database that exists should be run once. *Rejected:* the leap in DC3 (DR1; and the run found the bite to be what kills); the rooms first; the log in DC5; the fumble table among DC2's data (DR8 wants it late, where it can be lifted out).
- **DRD3 — A creature's turn lives in `world/creature_turn.py`, and `world/melee.py` does not import it.** The new module holds what a creature decides: to look about, to choose prey, to warn and wait, to begin an attack, to follow, to flee and to go home. `world/melee.py` keeps the fight — the prone stamp and its two rows in `modifiers`, *Knockback*, the leap as a kind of exchange, the creature's fumble table — since those are rules for every blow and both kinds of body. When a fight ends, `melee` tells the body, in MLD8's form: a character does nothing, a creature sets a delayed call that looks about, which is DR3's fourth event. The hooks call one function of `creature_turn`, and it does nothing but set a delayed call. Tests in `tests/test_creature_turn_*.py`. No command module: DR10 has no `stand`. *Why:* ML6's second guard — only commands and delayed calls reach the fight's module — can then be held by a search, the hooks importing `creature_turn` and never `melee`; what is asymmetric stays out of what is symmetric; and *Animals as individuals* has somewhere to grow. *Rejected:* everything in `melee.py` (2 062 lines at `0cd13d6`, and the census's claim of symmetry harder to hold); methods on `Creature` (delayed callbacks are module-level in this project, `_beat`, `_rest_tick`); the names `predation` (a rabbit's flight is not predation) and `ai` (it promises more than five events and a `delay`); a `world/prone.py` (the stamp has `_HOLD`'s form, which lives in `melee`). *Not read, and the task's:* that the leap fits as a variant of `exchange` (`world/melee.py:1439`).
- **DRD4 — The wolf is *aggressive*, defends with Evade as `_defence` stands, and pays Evade's price (closes OQ-DR1).** Its prototype sets the word. Nothing in `_defence` changes and no rule is added. The field's default stays *guarded* (DR6 (4)), and this document says plainly that **a species with a temper and two Combat Actions must not stand on it**: `_may_attack` asks, under *guarded*, for `min(2, pool)` Combat Actions left (`world/melee.py:1800`), which for a pool of two is a full pool, and a body that is being struck has none. A test holds it (DR-T12). *What was run* is in §4: the wolf that Evades bit in every fight alone and was not locked, where the model run for DR12 had it never bite — when the wolf's pool is empty `_defence` answers no defence and writes no hold; a *guarded* wolf never bit in 83 to 99 fights in a hundred against a shield; and a wolf with no defence did not die sooner, it killed sooner, and so died less often. Evade's price does what a rule should: against three the wolf bites five times a fight where it would bite eight. *Rejected:* *guarded* (the room is safe for anyone with a shield); no defence (against ML1, and more dangerous to a party with no source for it); Evade only from a full pool (a rule with no source, and its figures cannot be told from no defence).
- **DRD5 — What a body answers, in three tiers.** (1) *Asked of both kinds of body by the fight and the slot, by the same names on `Character` and `Creature`:* whether it holds the slot — a character `has_account`, a creature that it lives — in place of the four `has_account` (`world/timed_actions.py:204`, `:236`, `:276`; `world/melee.py:1658`); whether it refuses to begin, a line or None in `haven.attack_refusal`'s form — a character `wounds.OUT_COLD` through `wounds.unconscious`, as today and with the same waking, a creature when it lies OUT or DYING; its Strike Rank; what it fights with; its Athletics; and that its fight has ended (DRD3). (2) *Asked of anything in a room by `creature_turn`, False on `ObjectParent` as `is_body` is:* whether it is prey — a character that is no statue, the guard being asked apart — and whether it has a temper, which `hunt` asks too. (3) *Data only a creature has, read by `creature_turn`:* its home, its range (DRD8) and whether its species leaps. The tactics are already an Attribute `tactics_of` reads on any body. The census gains two guards: `world/timed_actions.py` asks neither `has_account` nor for a class, and `world/creature_turn.py` asks for no class. *Why a refusal as a line:* it keeps a character's behaviour as it is; were `start` to ask `is_helpless`, a collapsed body would hear another line than today, and that reader wakes nobody. *Why `wounds.unconscious` cannot stay:* it reads the Attribute `wound_unconscious` (`world/wounds.py:885`), which only a character is given, so it is False for every creature and would let one that lies OUT begin. *Rejected:* one question for the slot (a senseless character that is logged in holds and may not begin); a temper on `Creature` alone (the look would have to ask for the class first); a reader for the range on both bodies (an answer that is always None on one). *The task's:* a creature's weapon row is no item, where `_size`, `_damage_text` and `gear.wear_weapon` take one; and the readers' names.
- **DRD6 — The census holds DR3's list by a rule that can be read off the line: a body or an item.** `tests/test_creature_turn_census.py`, in `tests/test_melee_census.py`'s form, reads the source files of `world/`, `typeclasses/`, `commands/` and `server/`, finds every `.location = ` and every `move_hooks=False`, and compares them with a table in the test. Each site has one of two answers: *moves a body, and calls the look*, or *moves an item*. A site the table lacks fails the test, and a planted one proves that it does. At `0cd13d6` four sites move a body: the spawn script (`typeclasses/scripts.py:208`), the hunt's flight (`commands/hunting_commands.py:190`), a death's relocation (`typeclasses/characters.py:2068`) and a new character's arrival (`world/arrival.py:131`). **The fourth is not in DR3,** which counts three; it lands in the temple, a haven and in no range, so nothing is wrong today, and all four call the function, the two that land in a haven too. The hooked events — `Room.at_object_receive`, `Character.at_post_puppet`, a fight's end, the server's start — have a test each. The function the hooks call is coalesced per room, as `client_state.push_room_soon` is: ten players walking in within one turn of the reactor are one look, which reads the room once when all are in. `at_object_receive` calls it only for what answers `is_body`. *Why a body or an item, and not* is it needed here: that is a judgement that goes wrong the day a range is redrawn or the respawn moves. *Rejected:* a list in a document with no test (the form that lost `arrival.py`); an exception for havens in the table (an answer that depends on the seed); a call for everything that enters a room (a `delay` for every `drop`).
- **DRD7 — The lines: four principles.** (1) A blow's verb and noun are data on the weapon's row: a natural weapon's row carries *bite* and *bite*, a weapon in hand keeps *strike* and *blow* as the default, and ML's lines gain two slots where they have the words written in (`STRIKE`, `MISS`, `DODGED`, `PARRIED`, `HURT`, `WOUNDED`). (2) The warning is one line in `creature_turn`, to the prey alone, with the creature's name, saying what the animal does and no time or number; the room is told nothing. Draft: *The wolf's head comes up. It has seen you, and it does not look away.* (3) The room is told when a body falls and when it gets up, both changing what others can do; `look` shows one that lies in one line, as ML16 shows a fighter. Drafts: *The wolf leaps at you.* with *You go down under it.* or *You keep your feet.*; *… lies on the ground.* (4) `hunt`'s refusal says why and names no command. Draft: *The wolf is no quarry. It would turn on you.* An attack's beginning needs no new line: `melee.begin` says `BEGUN`. The wording is each task's, against the Tone Guide's checklist (§8), as ML's was. *Why slots:* the next species costs two words in a prototype. *Rejected:* *strikes* for everything; a set of lines for each species; the warning to the whole room (three players walking in would read nine lines); a warning with a time in it (Tone Guide §7).
- **DRD8 — The rooms, the range and the wait.** (1) Three rooms in a row west of Edge of the Woods, the den a dead end: `alpha.room.trail`, *Game Trail*, `west` of the woods; `alpha.room.hollow`, *The Hollow*, `west` of the trail; `alpha.room.den`, *The Den*, `north` of the hollow, with `spawn_creatures: {"wolf": 1}`. Six exits. None is indoor or a haven, and none holds a resource node. (2) The range is a tag on rooms, written by a new seed field, the three carrying one value; **a creature reads its range from its home.** A rabbit's home has none, so it follows nobody (DR7 (2)), and no prototype names a range. (3) A room may have a wait before it is filled again: a seed field in real seconds; the spawn script stamps the room the first time it finds a creature missing and fills it when the wait has passed. No hook at a death. A room without the field is filled as today. (4) The den's wait is 21 600 seconds, six hours, one game day at `TIME_FACTOR` 4: a calibration constant in the seed, for the `slay` lines to judge. (5) Edge of the Woods gains a sentence about the trail west; a database that exists gets it by a line in the Runbook (DRD12). The texts' drafts are in DR-T19. *Why a row and a dead end:* the player chooses the danger twice before meeting it, and a pursuit ends at the edge of the woods. *Why six hours:* a win must leave time to fetch the fallen's bodies and coin (DL1), and the wolf is a new source of hide, bone and meat that should not be ground; `CreatureSpawnScript`'s 300 seconds (`server/conf/settings.py:115`) would make the win worth nothing, a real day would leave the room empty through most of an alpha with few players. *Rejected:* the den next to Edge of the Woods (DR12); the range as a field of the prototype (two places to agree for every new den); a stamp written at the death (one more hook, and a creature that goes some other way is never counted); a node as bait (a new source nobody decided).
- **DRD9 — The wolf's harvest template, and its meat.** The template `wolf` has the rabbit's three parts with the rabbit's divisors (`world/harvest_templates.py:67`): at SIZ 10, five of meat, three hides and two bones. The hide is `raw_hide`: the Creature Harvesting note counts a wolf's skin as fur, which Textiles owns and nothing consumes yet (HTP5, HTQ3), and until a hide is its own item a larger animal's is *`raw_hide`, more of it* (HTP10); no `fur` and no `tooth`, neither having a sink (HTP3). One new prototype, `wolf_meat` — *raw wolf meat*, a `Food` restoring 15 a portion as the rabbit's does (`world/prototypes.py:1075`), aliases *wolf meat* and *meat*. The note's `kind` (HTP2) is not added; the keys are written out as the rabbit's are. At the close-out: `wolf_meat` in the material registry, the wolf in the Source/Sink Ledger, HTP1's sentence in `AGENTS.md` §5, this being the second template, and a dated note in the Harvesting note. *Why the same divisors:* SIZ carries the difference, the note's own thought. *Rejected:* `rabbit_meat` from a wolf; one `raw_meat` in place of both (a migration, and cooking's slice); `fur` now; `kind` now (building a design nobody has planned). *Known:* *meat* on both makes `eat meat` a multimatch for whoever carries both, as two alike items are today.
- **DRD10 — `death` and `slay`: where, with what, and how they are read (an addition to DR13).** (1) `death` is written in `Character.at_character_death` (`typeclasses/characters.py:1955`), after the guard against a second call and before anything is moved or restored, the actor the character, so the room is where it fell. Its `cause` is a species' key, `character`, `hunger`, `thirst`, `hunger+thirst` or `blood`: the hook is handed an object, `"survival"` (`world/survival_ticker.py:204`) or `"wound"` (`world/wounds.py:1188`), and under `"survival"` the gauges still stand at their floor and say which. Under `blood` a field `after` says what last wounded the body. (2) For that a character keeps its latest source, written in its door when the source is an object and removed when the damage is gone or the body dies — what `damage_source` is for a creature (`world/creature_wounds.py:98`). (3) `slay` is written in `Creature.at_death` (`typeclasses/creatures.py:300`), before the delete, the actor the creature, with `species`, `by` and `how`: `blow`, `wounds` or `hunt`. A creature that dies of its wounds reads `by` from `damage_source` even when the one who struck has left; the room's line stays *dies* (CE9). (4) The report gains three views: deaths by room and cause, creatures slain by species and how, and the pair for each species, players killed against animals slain, which is OQ-DR3's question. **The addition:** DR13 says `slay` is a creature that dies *of a blow*; a hunt's kill is logged too, with `how: hunt` — `at_death` is the one place, leaving the hunt out would need a flag, and BACKLOG *Seasonal supply & population memory* asks for this line. *Why `after`:* ML14 makes a death by the clock, rooms away and minutes later, a common end of a wolf's bite, and without it the den's deaths would read `blood`. *Rejected:* `survival` as it stands (hunger against thirst is what has been missing since Stage 4.6); a source for each wound's clock (more to migrate, and the question is what felled the body); `slay` at the striker, in `melee` (it misses the wounds and the hunt).
- **DRD11 — The BACKLOG entries whose trigger is this document.** (1) *A knife beside a shield*: taken, DR-T7. `style_knife` gains `second: "shield"` (`world/combat_styles.py:78`), one field: no new skill, no migration, the name *Knife* as it is. The entry's *smallest fix*, a row *Knife and Shield*, does not work as written: `_close_style` takes the first row of the weapon's type and hand (`world/melee.py:489`), so a second knife row would never be chosen, and a selector that read the other hand would make two skills, where whoever trained *Knife* and takes up a shield strikes worse. The club is already solved the other way round: alone it rolls *Mace and Shield* (GR15). The line an attack says of what is held outside the style (`commands/melee_commands.py:189`) is general and stays; a shield beside a knife is no longer outside. (2) *No line says when a Hero Point is spent on* Glancing Blow: taken, in DR-T17, one line to the struck body alone. (3) *Armour's warmth in the comfort bands*: not taken; its trigger is narrowed to *Survival loop tuning* or a player's first report, and DC5's protocol notes thirst in a whole kit as an observation. (4) *Close combat's small remnants*: (1) in DR-T8, (3) in DR-T9, and (2) stays open unless a task touches `commands/healing_commands.py`. *Why the knife now:* the stone knife is the first weapon a character makes, and a newcomer with a knife and a shield has neither the shield's parry nor its Combat Action in a room where the run has a shield be what little there is. *Why not the warmth:* the number would be set against no data a third time. *Known:* `_best_shield_style` picks, for a shield alone, the best style that names one, and *Knife* is now a candidate.
- **DRD12 — One entry in the Alpha Runbook's §7, four steps, written and proven at the close.** *Dangerous rooms on a database made before the tag:* (1) read every creature — dbref, room, home; (2) delete every creature, as CE did, the line answering how many; (3) `seed_world()`, expected to make three rooms and six exits, the wolf following from the spawn script; (4) the sentence in Edge of the Woods, guarded — written only if the description is the old one word for word, and saying so when it is not. Then the creatures are read again and `look` at Edge of the Woods shows `west`. The lines are written and tried through `CmdPy` at DR-T26, not here. Nothing is needed for the knife (a field in code), for a character's source (missing until a wound writes it) or for a room's stamp (written at the first read). The alpha's database is created fresh and needs nothing. *Why delete, and not set each home to where the creature stands:* a rabbit that bolted into the temple (OQ-HV2) would have the temple for a home; and the script, counting by home, fills each room at the first start of the new code, before any line is run — the delete takes those too, so the order of reload and lines does not matter. *Rejected:* a migration function (code run once on two databases and kept for ever); a seeder that updates a room's text (a lock of the seeder's opened for a sentence). *To heed:* the home database stands on `574c522` with older entries to run first; on the work database bodies tire to a collapse within the hour, not read (BACKLOG Rev 133), and the protocol needs a rested body.
- **DRD13 — Twenty-seven tasks, DR-T1–DR-T27,** as §6–§10 have them. Flight and the walk home (DR-T13, DR-T14) come before the look (DR-T15), since neither needs anyone to look: they try the slot for a creature on an animal that cannot hurt. `hunt`'s refusal (DR-T11) is in DC2 because it asks for the temper DR-T8 makes. The creature's fumble table is the last code task (DR8). *Rejected:* the rooms before the attack; the log and the report as one task (three files and two kinds of test in a commit); the prone state and the leap as one task (the leap is a source of the state, which is tried with *Stumble* first).

---

## 3. Verified source anchors (read 2026-12-05, `main` at `0cd13d6`; Evennia 6.1.0 from the wheel)

**The slot.** `world/timed_actions.py`: `start` asks `wounds.unconscious(char)` and sends `wounds.OUT_COLD` (`:158`); `is_current` (`:204`), `claim` (`:236`) and `interrupt` (`:276`) ask `has_account`, `is_current` clearing the slot of a body with no account. `world/wounds.py`: `unconscious` (`:917`) is the one reader that wakes; `_unconscious_record` (`:885`) reads the Attribute `wound_unconscious`, None on a creature.

**The fight.** `world/melee.py`: `_close_style` (`:489`), the first row of `STYLES` whose type and hand fit; `fighting_with` (`:519`) reads `gear.held`; `pool_size`, `beat_seconds` and `actions_left` read the body's `combat_actions_max` at every call; `_ROWS` (`:743`) and `modifiers` (`:746`); `_shaken` (`:1249`) carries out *Stunned* alone of a creature's effects; `_defence` (`:1332`) spends a Combat Action whenever one is left and answers NONE, with nothing written, when none is; `exchange` (`:1439`) writes Evade's price, `_put_off(defender, 1)`, only where the defence was EVADE; `attackers_of` (`:1642`) passes over a body without an account (`:1658`); `disengage` (`:1682`); `opening_wait` (`:1715`) reads `derived(body)["strike_rank"]` (`:1728`); `_may_attack` (`:1800`); `begin` (`:1817`) says `BEGUN` to the room; `_beat` (`:2011`) sets the next call with `delay` and ends a fight in several places, none of which tells the body.

**A creature.** `typeclasses/creatures.py`: the docstring's reason for a creature that does not fight back (`:5–8`); `at_pre_move` (`:186`) asks `melee.disengage` for a traverse; `rolls_fumble_table` (`:241`) answers False; `apply_health_damage` (`:264`); `at_death` (`:300`) announces, makes the corpse and deletes. `world/creature_wounds.py`: `SOURCE = "damage_source"` (`:98`); `CRITICAL_TABLE` (`:170`), whose rows carry `DAZED`, `STUNNED`, `KNOCKED_BACK`, `PRONE`, `ARM_DISABLED`, `LEG_DISABLED`, `DROPS_HELD`; `_state_due` (`:464`) hands `at_death` the stored source only if it stands in the creature's room (`:495`). `typeclasses/objects.py:40`: `ObjectParent.is_body`, False.

**Rooms, the script and the seed.** `typeclasses/rooms.py`: `at_object_receive` (`:380`) pushes the room and sweeps corpses for an arrival with an account; `at_object_leave` (`:415`) is handed the destination. `typeclasses/scripts.py`: `CreatureSpawnScript._count_species` (`:192`) counts by presence, `_spawn_one` (`:200`) assigns `location` (`:208`) and sets no home. `server/conf/settings.py:113–120`: one interval, 300 seconds, `start_delay` False. `world/seed_data.py`: Edge of the Woods (`:139`) has two exits, east and north, and its description names those two directions; a room's fields are listed in the module's docstring; the seeder never updates an object it finds.

**The hunt.** `commands/hunting_commands.py`: the opposed test against `flee_skill` (`:118`), a win calling `target.at_death(caller)`; `_flee` (`:172`) picks an exit the creature can pass and moves it with `move_hooks=False` (`:190`).

**A character.** `typeclasses/characters.py`: `at_post_puppet` (`:608`); `is_statue` (`:1036`); `apply_health_damage` (`:1802`) calls `at_character_death(killer=source)` (`:1853`); `at_character_death` (`:1955`) relocates with `move_hooks=False` (`:2068`); `at_pre_move` (`:2295`). `world/survival_ticker.py:204`: hunger and thirst summed into one call, `source="survival"`. `world/wounds.py:1188`: a clock's death, `killer="wound"`. `world/arrival.py:131`: a new character moved with `move_hooks=False`.

**The log and the goods.** `world/activity_log.py`: twelve `KINDS` (`:60`); `record(kind, actor, **fields)` (`:96`) computes the room from the actor. `world/activity_report.py`: `aggregate` and `render`. `world/harvest_templates.py:67`: the rabbit's three parts. `world/prototypes.py`: `RABBIT_MEAT` (`:1075`), `RAW_HIDE` (`:1093`). `world/combat_styles.py`: `STYLES` (`:77`), `style_knife` with `second: None` (`:78`).

**Evennia 6.1.0.** `server/service.py:488`: `self.at_server_start()` stands after the three branches for `reload`, `reset` and `shutdown`, under the comment *always call this regardless of start type*, and before the global scripts are started — **so DR3's sweep runs after a reload, which the lock had not read.** `objects/objects.py:1318`: `move_to` calls `destination.at_object_receive` only under `if move_hooks:`. `utils/utils.py:1145`: `delay` goes through the task handler to the reactor's `callLater`.

**Not read:** the order of two delayed calls due at exactly the same time (the probe drew lots, and its times are floats that almost never meet); Combat Design ML17 and ML19–ML21 beyond their one line in the Close Combat Decomposition's table; that the leap fits as a variant of `exchange`; why bodies on the work database tire to a collapse within the hour.

---

## 4. What was run

**The catalogue loop,** 73/0 before this document and 74/0 with it.

**A probe of OQ-DR1, outside git** (`probe_dr1.py`, sent to Adam as a file; put in `tests/` of a clone at `0cd13d6` and run with `PROBE_N=150 evennia test --settings settings.py tests.probe_dr1`). *(Rev 2, 2026-12-05: in git since, as `tools/sim/probe_dr1.py`, run one row set at a time by its label — `tools.sim.probe_dr1.TestRows.test_22_shield_guarded`; `tools/sim/README.md` says how a figure from there is read.)* *The game's own:* `exchange`, `_defence`, the pool, the hold, `_may_attack`, the wounds' doors, the fumble table. *The probe's:* the wolf as an attacker — skill 60, 1D8, size M and Strike Rank +12 patched in, a creature having no weapon row yet — a loop that mirrors `_beat` on a clock the probe moves, and the variants of the wolf's defence. *Left out:* the leap, the prone state, pursuit and the wolf's fumble table; Hero Points are set to 0. The player has every characteristic at 11, Evade 22, and goes for the wolf as soon as it is warned; the wolf begins one round later (DR6). 100 to 150 fights a row, so a figure is good to five to eight points.

*Alone, a club and a target shield, the player* guarded:

| The wolf | Style 22: the wolf dies | Style 50: the wolf dies | The wolf never bit |
| --- | --- | --- | --- |
| *aggressive*, Evades | 5 % | 29 % | 0–1 % |
| *guarded*, Evades | 88 % | 98 % | 83–97 % |
| *aggressive*, no defence | 1 % | 15 % | 0–2 % |
| *aggressive*, Evades only from a full pool | 3 % | 19 % | 1–4 % |

The player *aggressive* moves the first row to 6 % and 35 %. A club alone at 22: the wolf dies in 1 to 2 fights in a hundred whatever it does, and the *guarded* wolf bites, since that player strikes seldom. Unarmed at 22: the player falls in every fight, and strikes back in each, so is not locked either.

*A party at style 22, each with a club and a shield,* guarded *— the wolf dies:*

| The wolf | Two | Three | Four |
| --- | --- | --- | --- |
| *aggressive*, Evades | 41 % | 86 % | 100 % |
| *aggressive*, no defence | 33 % | 72 % | 92 % |
| *aggressive*, Evades only from a full pool | 32 % | 67 % | 96 % |

The first row stands near DR12's model figures (31, 79 and 98), which were run with the leap. Against three the wolf that Evades bites 5.3 times a fight, the one with no defence 8.0.

**Not run:** what the leap and the prone state do to these figures; the turn itself, which is not built.

---

## 5. Dependency graph

```
DC1  T1  T2 ─> T3   T4  T5 ─> T6   T7        (T4, T5 need nothing of DR)
DC2  T8 ─┬─> T9 ──┬─> T12
         ├─> T10 ─┘
         └─> T11
DC3  T1, T2, T10 ─> T13 ─> T14
     T8, T13 ─> T15 ─> T16 ─> T17 ─> T18 ─> T19   (T12 before T17)
DC4  T17 ─> T20 ─> T21 ─> T22      T23 (T20)   T24 (T20)   T25 (T9, T20)
DC5  T26 ─> T27a ─> T27b
```

**The order the tasks are taken in is their number.**

**The mutants are given out here in blocks** (lesson 498): DR-T1 DRM1–DRM6, T2 DRM7–DRM10, T3 DRM11–DRM14, T4 DRM15–DRM20, T5 DRM21–DRM25, T6 DRM26–DRM28, T7 DRM29–DRM31, T8 DRM32–DRM36, T9 DRM37–DRM43, T10 DRM44–DRM46, T11 DRM47–DRM48, T12 DRM49–DRM53, T13 DRM54–DRM59, T14 DRM60–DRM63, T15 DRM64–DRM71, T16 DRM72–DRM79, T17 DRM80–DRM89, T18 DRM90–DRM95, T19 DRM96–DRM99, T20 DRM100–DRM108, T21 DRM109–DRM113, T22 DRM114–DRM120, T23 DRM121–DRM126, T24 DRM127–DRM130, T25 DRM131–DRM136.

**Between DR-T13 and DR-T17 the branch has a rabbit that flees and a wolf's prototype that nothing spawns;** between DR-T17 and DR-T19 a wolf attacks only where `py` puts one. **Between DR-T17 and DR-T20 nothing lies:** *Stumble* is still rolled again and a creature's `prone` does nothing. **Between DR-T17 and DR-T25 a creature's fumble is a plain failure.** Nothing is merged between them.

**The names below are proposals** — the functions, the fields, the Attributes, the constants, the lines' own wording. Each is taken at its task's STOPP 0, the wording against the Tone Guide. **Each task's *In-game check* says what is done and what is seen; the whole line is written and tried through `CmdPy` in the sandbox at the task** (lessons 502, 509, 553, 554). **A *Shipped* line is written in the task's own turn.**

---

## 6. Component DC1 — What the older modules owe

### Task DR-T1 — The slot asks the body
- **Goal:** `world/timed_actions.py` and `melee.attackers_of` ask the body whether it holds the slot and whether it refuses to begin, so a creature can hold the slot a character holds (DR2, DRD5).
- **Dependencies:** none.
- **Approach:** two readers by the same names on `Character` and `Creature`, False and None on `ObjectParent`: one for the three `has_account` in `is_current`, `claim` and `interrupt` and the one in `attackers_of`; one for `start`'s refusal, a line or None — a character `wounds.OUT_COLD` through `wounds.unconscious`, a creature when `creature_wounds.state_of` says OUT or DYING. `start` sends the line with `msg`, which a creature takes and drops. A character's behaviour does not change in any branch. The census gains its guard: no `has_account`, `isinstance`, `inherits_from` or `is_typeclass` in `world/timed_actions.py`.
- **Testing:** every existing slot test green unchanged; a creature starts, is current, claims, is interrupted; an OUT creature is refused; a deleted creature is refused; a statue's slot is still cleaned; `attackers_of` finds a creature whose intent names the target.
- **Red before green:** a creature's `start` followed by `is_current`, False at `0cd13d6`.
- **Mutations (DRM1–DRM6):** a creature that holds while deleted; an OUT creature that begins; a statue that holds; a senseless character not woken by the refusal's read; `attackers_of` still asking `has_account`; the census with a planted `has_account`.
- **In-game check** *(by `py`)*: a rabbit given a ten-second slot and read before and after; `adam`'s `rest` as before.
- **Commit:** `refactor(timed_actions): the slot asks the body (DR2)`
- **Shipped (Rev 3):** `47b43b6` on `feature/dangerous-rooms`, tree `d9ebd3e`, parent `7bf069b`; the sandbox's commit (`a87c699`) and a `git am` on a fresh clone of `origin` (`cac618a`) gave the same tree. Read at STOPP 0: `Creature.is_helpless` already answers OUT or DYING, and a character's cannot serve, since it wakes no one; `start` had no `pk` guard where the other three have one; `tests/test_melee_census.py` flagged no `has_account`; every class that stands in a room's contents inherits `ObjectParent`, `Container` through `BASE_OBJECT_TYPECLASS`; `EvenniaTest` takes the settings' typeclasses, where `BaseEvenniaTest` takes Evennia's. A probe in the sandbox: a deleted creature reads `pk` None and `location` None, keeps its `ndb`, and answers `state_of` None and `is_helpless` False, so a refusal built on `is_helpless` alone says *begin*; `start` on a deleted character took the slot and set the delay at `7bf069b`. Choices at STOPP 0 (Adam, 2026-12-05, one at a time, each as recommended): **the names** — `may_hold_slot()` and `start_refusal()`, methods, on both classes in a block of their own after the MLD8 block; `git grep -w` found neither; *rejected:* `holds_slot` (it reads as `is_busy`'s question), `Creature` answering `has_account` (Evennia's count of sessions, read on 16 other lines), the `refuse_if_…` form (it sends the line itself, where DRD5 locks a line `start` sends), `begin_refusal` (the fight's word; the slot holds rests and chores); **`ObjectParent`** — `may_hold_slot()` False, since `melee.attackers_of` asks everything in a room, as `attack` asks `is_body`; `start_refusal()` on the two bodies only, so anything else handed to `start` fails loudly; *rejected:* both, False and None (None a silent *yes* for everything), neither, with `attackers_of` reading `intent_of` first (right only by the order of two reads); **the census** — in `tests/test_melee_census.py`, `TestTheSlotAsksTheBody`: `class_questions` on `world/timed_actions.py`, and a new `account_reads` that flags `.has_account` there and in `world/melee.py` and `commands/melee_commands.py`, from the syntax tree, so the slot's prose is never flagged; wider than DRD5's words, said so: a guard over three of the four sites would let a fifth through in the fight; *rejected:* `tests/test_creature_turn_census.py` now (DRD6's file, for another rule), beside `TestModuleLayering`, the slot's file alone; **a deleted body** — `start` asks `pk` first and says nothing, as the other three do; `Creature.may_hold_slot()` is `bool(self.pk)`, a creature dying by `at_death`'s delete, so one that lies DYING holds what it holds and begins nothing; the reader tested on a deleted creature itself, the four callers never asking it of one; *rejected:* the creature's refusal catching deletion (the rule in two classes with two answers), nothing (a dead wolf with a slot, a pending call and an intent), a reader answering True; **the creature's line** — `wounds.OUT_COLD`, a character's line for the same thing, while `is_helpless()`; `creatures.py` imports `wounds`; no test of `msg` beyond the OUT creature's `start`, which goes through it without raising; *rejected:* a line of its own in `creature_wounds` (a sentence with no reader), True as a marker, `start` skipping `msg` for a body that may not hold (it would ask `may_hold_slot` and change the statue's branch), a test that captures a creature's messages. **The tests** — `tests/test_timed_actions.py` `TestTheBodyAnswers` 10 and `TestACreatureHoldsTheSlot` 7, `tests/test_melee_census.py` `TestTheSlotAsksTheBody` 3, `tests/test_melee_beat.py` 2 (a creature whose intent names the target counted; a stone in the room asked and passed over). Red before green: against `7bf069b`'s code 21 of the 22 red, 12 FAIL and 9 ERROR — an OUT or DYING creature began, and a creature's `is_current` was False; the stone passes there and guards what `ObjectParent` answers now. Targeted, with `test_rest` and `test_melee_body`: 136 OK. **The mutants** — DRM1–DRM6 in `tools/mutants/dr_t1.toml` on four modules, baseline 112 OK in 32 s: a creature that holds while deleted, an OUT creature that begins, a statue that holds, a refusal read through `lies_senseless`, `attackers_of` asking `has_account`, a planted `has_account` that changes no answer; killed by 1, 2, 7, 1, 2 and 1; DRM3 was predicted 6, `TestTheEnds.test_the_attacker_logged_out` missed in the prediction and added to `expect` after the run. Every spec's `old` checked with `tomllib` after the change: 76 specs, 369 mutants; `ml_t14b.toml`'s MLM63c matched twice, the new reader on `ObjectParent` ending as `is_body` does, and now quotes the line before — run again, killed, named as 4 as before; `dl_t2.toml`'s DLM7 matches nothing at `7bf069b` already, and `he_t5.toml`'s P1 (known). **The whole suite** in the sandbox, in two halves: 1925 OK in 2261 s and 1678 OK in 1882 s, **3603 OK**. **In-game** (work, 2026-12-05, after `git am` and a `reload`; `G0dlet` in Limbo), three `py` lines and `rest`, each tried through `CmdPy` in the sandbox first: a rabbit given a ten-second slot read `before: ('#355', True, None, True, True, 'probing')` and, ten seconds later, `after: (True, True, None, True, False, None)` — current, claimed, deleted, then neither holding nor beginning; a rabbit set OUT read `out: (True, 'You lie senseless where you fell.', None, None, True)`; `rest` said *You settle down to rest.*, the slot read `(True, None, _Record(… key='rest' …))`, `rest` again *You stop resting.*, and the slot `(True, None, None)`. **Found at the delivery:** the line's `git stash && … && git stash pop` stopped at the pop, nothing being stashed on the work machine (`TREASURY_DBREF` stands in `server/conf/secret_settings.py`), so the log, the `rm` and the `reload` in the chain did not run; the reload was run by hand. **For DR-T27:** Timed Actions' T3, that a body without an account is refused, is made untrue as DR2 says; `Creature`'s module docstring still says a creature has no AI and does not fight back.

### Task DR-T2 — A creature's home, and a room that counts by it
- **Goal:** a spawned creature's home is the room it was spawned in, and `CreatureSpawnScript` counts a room's creatures by home (DR7 (4), (5); closes OQ-HV2 in code).
- **Dependencies:** none.
- **Approach:** `_spawn_one` sets `home` with `location`; `_count_species` counts the species' creatures whose home is the room, wherever they stand, by the species tag and never by walking the world.
- **Testing:** a spawned rabbit's home; a room whose rabbit stands elsewhere is not filled; a room whose rabbit died is; a creature with Limbo for a home is not counted.
- **Red before green:** a room's rabbit moved out, and the script filling the room.
- **Mutations (DRM7–DRM10):** the count by presence; the home left at `DEFAULT_HOME`; every species counted as one; a dead creature counted.
- **In-game check:** a rabbit moved to another room by `py`, the script run by `py`, and the meadow's count read.
- **Commit:** `feat(creatures): a home, and a room that counts by it (DR7)`
- **Shipped (Rev 4):** `6516114` on `feature/dangerous-rooms`, tree `93527b5`, parent `47b43b6`; the sandbox's commit (`43868eb`) and a `git am` on a fresh clone of `origin` (`95a5b5a`) gave the same tree. Read at STOPP 0: the rabbit is the one creature prototype, and carries `("rabbit", "creature")`; the spawner gives `settings.DEFAULT_HOME` to a prototype that names no home (Evennia 6.1.0 `prototypes/spawner.py:968–975`), and the tag `from_prototype` only to one with a `prototype_key` (`:1010–1013`), which `world/gear.py` reads; `get_by_tag` answers a queryset; `Creature.at_death` deletes; no test counted in the script, and no mutant spec quotes `typeclasses/scripts.py`. Choices at STOPP 0 (Adam, 2026-12-05, one at a time, each as recommended): **the tag** — the species tag, as the module's docstring has it, and a test that every prototype whose typeclass is `Creature` carries its own key in the category `creature`; *rejected:* `from_prototype` (how a thing was made, not what it is; a spawn from a dict without a key has none); **the query** — one per room and species a tick, `search_tag(species, category="creature").filter(db_home=room).count()`; *rejected:* one query a tick grouped by home (more code for three rooms), `room.contents` (presence, what DR7 removes); **Limbo or no home** — not counted, by the filter and no branch of its own; *rejected:* a creature at home in Limbo that stands in the room counted as the room's (OQ-HV2's fault kept); **where the home is set** — after `spawn`, `spawned[0].home = room` before `spawned[0].location = room`, as `world/arrival.py:126` sets a character's; the census's `LOCATION_WRITES` in `tests/test_client_state.py` stands unchanged; *rejected:* the home through a prototype dict (no `from_prototype` tag without a key); **a dead creature** — deleted, and in no query; one that lies OUT or DYING is counted, DYING dying by its persistent alarm (`creature_wounds._state_due`); DRM10 becomes the count that reads the state; *rejected:* `state_of` read for each creature (a dying wolf replaced where it lies); **the tests** — a file of their own; *rejected:* `tests/test_seeding.py` (the seeder's). **The tests** — `tests/test_creature_spawn.py`: `TestTheSpawnGivesAHome` 1, `TestARoomCountsByHome` 6, `TestEverySpeciesCarriesItsTag` 1; the script made with `autostart=False` and ticked by hand; none of the rooms is `DEFAULT_HOME`, checked, since the test database's `#2` is `Room2`. Red before green: against `47b43b6`'s code 6 of the 8 red, 8 FAIL with the subtests — a spawned rabbit's home was `Room2`, and a meadow whose rabbit stood in the brook was filled; the rabbit that lies and the tag pass there and guard what stays. Targeted, with `test_client_state`, `test_seeding` and `test_sweeper`: 135 OK. **The mutants** — DRM7–DRM10 in `tools/mutants/dr_t2.toml` on three modules, baseline 121 OK in 46 s: the count by presence, the home left at the default, every species counted as one, the count that reads the state; killed by 2, 7, 1 and 1, as predicted. Every spec's `old` checked with `tomllib` after the change: 76 specs, 369 mutants; `dl_t2.toml`'s DLM7 and `he_t5.toml`'s P1 as known. **In-game** (work, 2026-12-05, after `git am` and a `reload`; `G0dlet` in Limbo), two `py` lines, each tried through `CmdPy` in the sandbox first: three ticks read `full: 3 ['#357', '#359', '#360'] 6` — three rabbits whose home is the Meadow, six standing in it with the older ones whose home is Limbo (DRD12); one moved to the Brook and a tick read `moved: #357 Brook Meadow 3 5`, the Meadow not filled, then `back: Meadow 3`. **For DR-T27:** the task's *Mutations* still name DRM10 *a dead creature counted*; OQ-HV2 is closed in code only when DR-T14 walks a creature home.

### Task DR-T3 — A room's wait before it is filled again
- **Goal:** a room may name a wait in real seconds, and the script fills it only when a creature has been missing that long (DRD8 (3)).
- **Dependencies:** DR-T2.
- **Approach:** a seed field the seeder writes as an Attribute; the script stamps the room, by the server's runtime, the first time it finds the count short, fills when the wait has passed and removes the stamp when the count is whole. A room without the field is filled as today. The stamp is persistent, so a restart does not start the wait again.
- **Testing:** no fill before the wait, one after it; the stamp removed; a room without the field; a second creature missing while the first wait runs.
- **Red before green:** a room with the field filled at the first tick.
- **Mutations (DRM11–DRM14):** the wait never read; the stamp written anew at every tick; the stamp kept after the fill; wall-clock time in place of the runtime.
- **In-game check** *(by `py`)*: a room given a wait of sixty seconds, its rabbit deleted, and the script run before and after.
- **Commit:** `feat(creatures): a room's wait before it is filled again (DRD8)`
- **Shipped (Rev 5):** `ba3eb2d` on `feature/dangerous-rooms`, tree `8cbe42c`, parent `6516114`; the sandbox's commit (`19b925d`) and a `git am` on a fresh clone of `origin` (`7a9a77e`) gave the same tree. Read at STOPP 0: `gametime.runtime()` is `SERVER_RUNTIME` saved to `ServerConfig("runtime")` every minute by `server_maintenance` and at a stop (Evennia 6.1.0 `server/service.py:103, 588`), so it outlives a reload and a restart, stands still while the server is down, and loses at most a minute at a crash; `creature_wounds._now` and `wounds._now` read it already; the seeder writes a field only where given, as `is_haven`; `dr_t2.toml` alone quotes `typeclasses/scripts.py`, and only `_count_species` and `_spawn_one`. Choices at STOPP 0 (Adam, 2026-12-05, one at a time, each as recommended): **room or species** — the wait the room's (DRD8 (3)), a stamp for each species in it; *rejected:* one stamp a room (a rabbit missing a minute filled with a wolf missing six hours), an Attribute a species (names built from data), a wait a species (DRD8 (3) reopened); **the names** — `spawn_wait`, the seed field and the Attribute, in real seconds, and `spawn_missing_since`, `{species: runtime}`; *rejected:* `respawn_delay` (a character's word, and `utils.delay`'s), `spawn_wait_seconds`, `spawn_stamp`; **when the stamp goes** — at a fill and at a count found whole, the next short tick stamping anew: one creature per species per wait; *rejected:* kept until the count is whole (a second creature filled after less than the wait), a stamp for each missing creature (lists, for a room nobody has planned); **the clock** — `_now()` in `typeclasses/scripts.py`, `gametime.runtime()`, the tests moving `gametime.SERVER_RUNTIME` with the wall clock still, as `tests/test_wound_runtime.py` does; *rejected:* the wall clock (DRM14), `gametime.gametime()` (four times the speed), `creature_wounds._now` imported, `_now` patched in the tests (DRM14 would live); **a room without the field** — absent, None or 0 filled as soon as short, the stamp neither read nor written; a positive number a wait; anything else, `True` among it, fills nothing and writes nothing, as a bad target is passed over; all six rooms carry `"spawn_wait": None`; *rejected:* a bad wait read as none (a silent grinder), a bad wait stopping the room's other species, `.get` on rooms without the key; **the tests** — `tests/test_creature_spawn.py` and `tests/test_seeding.py`; `_may_fill(room, species, short)` asked before `_spawn_one`, a third argument so that a room without a wait never touches the stamp, `_count_species` and `_spawn_one` unchanged; *rejected:* a file of their own, a restart in the suite (the in-game check's). **The tests** — `TestARoomWaitsBeforeItIsFilled` 7 in `tests/test_creature_spawn.py`; in `tests/test_seeding.py` the field on every seeded room in `test_rooms_carry_their_data`, and `test_a_room_given_a_wait_in_the_seed_carries_it` on a patched copy of `ROOMS`. Red before green: against `6516114`'s code 6 of the 7 red, the room without a wait passing and guarding what stays; the seeding test and the six rooms' subtests red. Targeted, with `test_client_state`, `test_seeding` and `test_sweeper`: 143 OK; `test_arrival` OK. **The mutants** — DRM11–DRM14 in `tools/mutants/dr_t3.toml` on three modules, baseline 129 OK in 66 s: the wait never read, the stamp written anew each tick, the stamp kept after the fill, the wall clock; killed by 6, 4, 3 and 5, as predicted. Every spec's `old` checked with `tomllib` after the change: 78 specs, 377 mutants; `dl_t2.toml`'s DLM7 and `he_t5.toml`'s P1 as known. **In-game** (work, 2026-12-05, after `git am` and a `reload`; `G0dlet` in Limbo), three `py` lines, each tried through `CmdPy` in the sandbox first, on Edge of the Woods: given a wait of sixty seconds and its rabbit deleted, a tick read `first: deleted 1 count 0 stamp {'rabbit': 2555735.58} now 2555736`; after a reload, `tick: count 0` with the stamp unchanged at runtime 2555745; at 2555800, `tick: count 1 stamp {}`; then the wait removed, `done: wait None stamp None`. **For DR-T19:** the den's `spawn_wait` is the first a seed gives, and `test_rooms_carry_their_data` reads it already.

### Task DR-T4 — `death`
- **Goal:** every death of a character leaves one line in the activity log, with its cause and its room (DR13, DRD10 (1), (2)).
- **Dependencies:** none.
- **Approach:** the thirteenth kind; `record` in `at_character_death` after the guard and before anything is moved or restored; `cause` from the killer the hook is handed and, under `"survival"`, from the gauges at their floor; the character's latest source written in its door for an object source, read into `after` under `blood`, removed when the damage is gone and at a death. A source that is a creature is stored as its species' key, never as the object.
- **Testing:** a death of thirst, of hunger, of both, of a blow from a creature, of a character's blow, of the clock after a creature's blow, of the clock with no source; one line a death; the room is where the body fell; the source removed by healing; `tests/test_activity_sites.py` with the new site.
- **Red before green:** a death of thirst, and no line.
- **Mutations (DRM15–DRM20):** the line after the relocation; `hunger` for a death of thirst; `after` missing; the source kept through a death; two lines for one death; the object stored in place of the key.
- **In-game check:** a test character's thirst set to its floor by `py`, the ticker run, and the file's last line read.
- **Commit:** `feat(log): death, with its cause (DR13)`

### Task DR-T5 — `slay`
- **Goal:** every creature's death leaves one line, with its species, who struck and how (DR13, DRD10 (3)).
- **Dependencies:** none.
- **Approach:** the fourteenth kind; `record` in `Creature.at_death` before the delete; `how` from the caller — the door's blow, `_state_due`'s wounds, the hunt — and `by` the killer or, for the wounds, the stored `damage_source` when it is still an object.
- **Testing:** a rabbit killed by a blow, by a hunt, by its wounds with the striker present and gone; a second call writes nothing; the room.
- **Red before green:** a hunted rabbit, and no line.
- **Mutations (DRM21–DRM25):** the line after the delete; `by` None for the wounds; `how` always `blow`; a line at a second call; the creature's key in place of its species.
- **In-game check:** `hunt rabbit` and `attack rabbit` on a test rabbit, and the two lines read.
- **Commit:** `feat(log): slay, with who and how (DR13)`

### Task DR-T6 — The report's three views
- **Goal:** `world/activity_report.py` shows deaths by room and cause, creatures slain by species and how, and the pair for each species (DRD10 (4)).
- **Dependencies:** DR-T4, DR-T5.
- **Approach:** three aggregates and three sections in `render`, in the form the others have; a file with neither kind renders as today.
- **Testing:** a fixture with both kinds; an old file; a malformed line.
- **Red before green:** the fixture, and no section.
- **Mutations (DRM26–DRM28):** deaths counted by actor; `after` not counted toward a species' pair; the `hunt` rows in the pair.
- **In-game check:** the report run on the file DR-T4 and DR-T5 left.
- **Commit:** `feat(report): deaths, slain creatures and the pair (DR13)`

### Task DR-T7 — A knife beside a shield
- **Goal:** a shield beside a knife is the style's second hand (DRD11 (1)).
- **Dependencies:** none.
- **Approach:** `style_knife` gains `second: "shield"`; the docstrings in `world/combat_styles.py` and `world/melee.py` that say *Knife* has none.
- **Testing:** `fighting_with` for a knife and a shield; the pool one larger; the shield parries a size-M blow whole; a knife alone as before; `_best_shield_style` with *Knife* the highest.
- **Red before green:** `tests/test_melee_defence.py`'s *a knife beside a shield parries with the knife*, which turns round.
- **Mutations (DRM29–DRM31):** the field left None; a knife alone given the Combat Action; the shield still outside.
- **In-game check:** a stone knife and a target shield held, `attack rabbit`, and no line about the shield.
- **Commit:** `fix(styles): a shield is the knife's second hand (DRD11)`

---

## 7. Component DC2 — A creature's data and the body's answers

### Task DR-T8 — A species' fields, and two questions for anything in a room
- **Goal:** a creature carries what a turn reads, and anything in a room answers whether it is prey and whether it has a temper (DR4, DR6, DR8, DRD5).
- **Dependencies:** none.
- **Approach:** fields on `Creature`, None or False on the class and set by the prototype, in `evade`'s form: the temper, Strike Rank, Athletics, the natural weapons' rows, whether the species leaps. `ObjectParent` answers False to both questions; `Character` answers the first by `is_statue`; `Creature` the second by its field. *Close combat's small remnants* (1): the docstring at `typeclasses/creatures.py:5–8`.
- **Testing:** each field on a rabbit and on a creature given it; the two questions on a character, a statue, a body with no account whose clock runs (WN4: prey), a creature and a stone; a read writes no row.
- **Red before green:** the two questions, which do not exist.
- **Mutations (DRM32–DRM36):** a statue as prey; a creature as prey; a temper on the class; a read that writes; a logged-out body with a running clock not prey.
- **In-game check** *(by `py`)*: the answers printed for `adam`, a statue and a rabbit.
- **Commit:** `feat(creatures): a species' fields, prey and temper (DR4, DR8)`

### Task DR-T9 — What a creature strikes with
- **Goal:** `fighting_with` asks the body, a creature answers with the row of its highest skill, and a blow's verb and noun come from the row (DR8 (2), DRD5, DRD7 (1)).
- **Dependencies:** DR-T8.
- **Approach:** STOPP 0 settles what a natural weapon's row is to `_size`, `_damage_text`, `_skill_value` and `gear.wear_weapon`, which take an item today; the minimum does not apply to it, and *small remnants* (3) is taken with `_under_minimum`. ML's lines gain the two slots, their default *strike* and *blow*. A species with no row cannot attack: `exchange` answers None and writes nothing.
- **Testing:** the wolf's row chosen over its claw; the skill, the dice and the size read from the row; nothing worn; a creature with no row; every ML line unchanged for a weapon in hand; the lines for a bite, through the names census.
- **Red before green:** `exchange` with a creature as the attacker.
- **Mutations (DRM37–DRM43):** the lower skill chosen; Unarmed's dice; the row's size not read by the parry; a wear on a row; the verb slot left *strike*; a character's `fighting_with` changed; a creature with no row that strikes.
- **In-game check** *(by `py`)*: one exchange from a test creature with a row against `adam`, and the two lines.
- **Commit:** `feat(melee): natural weapons, and a blow's own words (DR8)`

### Task DR-T10 — Strike Rank, and the rabbit's
- **Goal:** `opening_wait` asks the body for its Strike Rank, and the rabbit has the hawk's (DR6 (2), DR9 (1)).
- **Dependencies:** DR-T8.
- **Approach:** a character answers `derived(self)["strike_rank"]`, a creature its field; the rabbit's prototype gains +19. A body with no Strike Rank has no opening.
- **Testing:** the wait's bounds for +12 and +19 on ML3's scale; a character's as before; the hold still read.
- **Red before green:** `opening_wait` on a creature.
- **Mutations (DRM44–DRM46):** the field ignored; the rabbit at the wolf's figure; the floor not kept.
- **In-game check** *(by `py`)*: ten waits printed for a rabbit.
- **Commit:** `feat(melee): the body's Strike Rank (DR6)`

### Task DR-T11 — `hunt` refuses a species that fights
- **Goal:** `hunt` at a creature with a temper is refused with a line, before the claim and the cooldown (DR8 (5), DRD7 (4)).
- **Dependencies:** DR-T8.
- **Approach:** the question asked after the search and the guard, where a refusal costs nothing.
- **Testing:** the refusal and its line; no cooldown, no claim; a rabbit as before.
- **Red before green:** a creature with a temper felled by one `hunt`.
- **Mutations (DRM47–DRM48):** the refusal after the cooldown; a rabbit refused.
- **In-game check:** `hunt` at a test creature given a temper.
- **Commit:** `fix(hunt): a species that fights is no quarry (DR8)`

### Task DR-T12 — The wolf
- **Goal:** the wolf's prototype, its harvest template and its meat exist (DR8 (1), (6); DRD4, DRD9).
- **Dependencies:** DR-T9, DR-T10.
- **Approach:** the book's row whole (*Monsters* p. 122): CON 14, SIZ 10, 2 Armour Points, Evade 55, 2 Combat Actions, Strike Rank +12, Athletics 80, Bite 60 for 1D8 at size M and Claw 30 for 1D3, a temper, the leap, tactics *aggressive*. The template `wolf` and the prototype `wolf_meat`. A test over every creature prototype: one with a temper and two Combat Actions or fewer is not *guarded*.
- **Testing:** a spawned wolf's figures, with 12 General Hit Points, a rating of 6 and Resilience 52 by CE4 and CE7; its corpse's yield at SIZ 10; `wolf_meat` eaten; the prototype test with a planted *guarded* wolf.
- **Red before green:** `spawn("wolf")`.
- **Mutations (DRM49–DRM53):** the word left out; the claw's skill above the bite's; the hide a new prototype; the yield at the rabbit's SIZ; Resilience stored.
- **In-game check** *(by `py`)*: a wolf spawned in Limbo, looked at, killed through its door and harvested.
- **Commit:** `feat(creatures): the wolf, its template and its meat (DR8)`

---

## 8. Component DC3 — The thin danger

### Task DR-T13 — A creature that flees
- **Goal:** `world/creature_turn.py` exists, and a creature with no temper takes the slot with a flight when an attack on it begins (DR9, DRD3).
- **Dependencies:** DR-T1, DR-T10.
- **Approach:** the module with its docstring and its census — no class asked, no `yield`, `repeat` or ticker. `melee.begin` tells the target's body that an attack on it has begun, in MLD8's form; a creature with no temper starts a flight whose wait is its own Initiative; the callback picks at random an exit it can pass and walks with hooks, so SR3 gives each attacker its free blow (`Creature.at_pre_move`). A creature with no exit stands and dodges as today. HB3's surprise is not read for a creature (DR9 (3)).
- **Testing:** the slot taken at `begin`; the wait; the move through `at_pre_move`; the free blow, and a rabbit it kills does not move; no exit; a second attacker while the flight waits; a creature with a temper does not flee; the census with a planted line.
- **Red before green:** `attack rabbit`, and the rabbit in the room a round later.
- **Mutations (DRM54–DRM59):** a flight with no hooks; the free blow given twice; a flight begun for a wolf; a locked exit chosen; the slot not released on arrival; `_surprise` read for a creature.
- **In-game check:** `attack rabbit` in the meadow, and where the rabbit is.
- **Commit:** `feat(creature_turn): a creature with no temper flees (DR9)`

### Task DR-T14 — The walk home
- **Goal:** a creature that is not at home and has nothing else in the slot goes home, after a wait, in one move (DR7 (4)).
- **Dependencies:** DR-T2, DR-T13.
- **Approach:** the wait as a calibration constant; the walk takes the slot, so an attack on it turns it to flight or to the fight; the move is one `move_to` with the hunt's quiet and no path. A creature whose home is gone stays. The hunt's flight calls it, the hook not running there.
- **Testing:** a fled rabbit at home after the wait; an attack during the wait; a creature at home starts nothing; a home that is no room.
- **Red before green:** a fled rabbit, and the room it stands in an hour later.
- **Mutations (DRM60–DRM63):** the walk from home; no slot taken; a walk that goes on after an attack began; the room's count grown meanwhile.
- **In-game check:** a rabbit made to flee, the wait shortened by `py`, and the meadow's `look`.
- **Commit:** `feat(creature_turn): a creature goes home (DR7)`

### Task DR-T15 — Looking about
- **Goal:** one function is called at every event that can put prey and a creature in one room, it only sets a delayed call, and a census holds the list (DR3, DRD6).
- **Dependencies:** DR-T8, DR-T13.
- **Approach:** the function, coalesced per room; `Room.at_object_receive` for what answers `is_body`; `Character.at_post_puppet`; the body's answer at a fight's end, from each of `_beat`'s ends; `at_server_start`, one sweep over the creatures with a temper by tag; and the four sites that move a body with no hook. The delayed call here finds the creatures with a temper and an empty slot and does nothing more: what it does with them is DR-T16's. The census's table.
- **Testing:** a test for each hooked event; one pending call for ten arrivals; no call for an item; the census, with a planted `.location = ` and a planted `move_hooks=False`; a room that is gone when the call falls due.
- **Red before green:** the census against `0cd13d6`'s four sites.
- **Mutations (DRM64–DRM71):** a hook that looks at once; two pending calls for a room; a call for a dropped item; the puppet's event missing; the server's sweep over every creature; an end of `_beat` that does not tell the body; a site taken out of the table; the planted line not found.
- **In-game check** *(by `py`)*: a counter on the delayed call, and a walk in, a drop, a login and a reload.
- **Commit:** `feat(creature_turn): a creature looks about, and a census (DR3)`

### Task DR-T16 — Prey, and the warning
- **Goal:** a creature with a temper chooses its prey, tells it alone that it has been seen, and one round later looks again (DR4, DR5, DR6 (3), DRD7 (2)).
- **Dependencies:** DR-T15.
- **Approach:** the order — whoever attacks the creature, from `attackers_of`; then prey that stands, the last to come in first; then a body that lies senseless or collapsed. The guard is asked for the creature and the prey, both rooms (HV7). The warning's line and a wait of one round, a calibration constant of its own, held in the slot so one creature warns one prey at a time; after it everything is read again (ML6 (3)), and what it then begins is DR-T17's.
- **Testing:** each step of the order; a statue never chosen; a haven on either side; the line to the prey alone and to nobody else; the prey gone during the wait, and the creature looking again; two prey, one warning.
- **Red before green:** a wolf and a character in one room, and nothing said.
- **Mutations (DRM72–DRM79):** a statue chosen; the fallen before the standing; the first in before the last; the room told; no second read after the wait; the guard asked for one room; a creature chosen; a warning to a body already being attacked by that creature.
- **In-game check:** a test wolf put in a room by `py`, a walk in, the line, and a walk out within the round with no blow.
- **Commit:** `feat(creature_turn): prey, and a round's warning (DR4, DR6)`

### Task DR-T17 — A creature's attack
- **Goal:** a creature's fight begins, beats and ends through `melee.begin` and `_beat`, as a character's does, and its prey reads it (DR2, DR5, DR6, DRD7; BACKLOG *No line says when a Hero Point is spent on* Glancing Blow).
- **Dependencies:** DR-T12, DR-T16.
- **Approach:** after the warning `creature_turn` calls `melee.begin`, the Initiative being the species'; `_beat` runs unchanged for a creature, its lines to bodies that have no session being dropped; at a fight's end the look chooses again, so a creature whose prey fell while another stands turns (DR5) and one alone with the fallen goes on, each blow a critical (HB1). The line for a Hero Point spent on *Glancing Blow*, to the struck body alone, read from the outcome's `glancing`. **This task may be two:** the beginning, the beat and the end; and the lines.
- **Testing:** a whole fight on a moved clock — warning, opening, bites at the creature's beat, Evade's price on it, the prey's parry; the prey falls and another stands; the prey dies; the creature dies; the prey walks out and SR3's bite; a reload ends the fight and the server's sweep begins it again (CT7); the *Glancing Blow* line; `tests/test_melee_census.py` green.
- **Red before green:** the fight above, which stops at the warning.
- **Mutations (DRM80–DRM89):** a creature's beat at a character's pace; a second warning in pursuit of the same prey; the fallen bitten while another stands; no critical on the fallen; the intent kept after the prey died; a fight begun in a haven; the *Glancing Blow* line to the room; the line with no point spent; `melee` importing `creature_turn`; the creature's slot left held at the end.
- **In-game check:** a test wolf, a character with a club and a shield, and the fight read from both sides with a second client; then `death`'s line.
- **Commit:** `feat(creature_turn): a creature attacks (DR2, DR5, DR6)`

### Task DR-T18 — Pursuit inside the range
- **Goal:** a creature follows its prey out of the room, one beat later and through the same exit, inside its range and no further (DR7 (1)–(3)).
- **Dependencies:** DR-T17.
- **Approach:** `Room.at_object_leave` is handed the destination and tells `creature_turn`, which sets a delayed call of one of the creature's beats; the range is the tag of the creature's home, read from the destination; a haven is never followed into; arriving, the creature begins at once with a new Initiative and no warning, and calls the look itself. A lame creature does not follow (DR-T23 writes the state; the read is here).
- **Testing:** a pursuit inside the range; a stop at its edge, and the walk home after; a destination that is a haven; the prey gone again before the creature arrives; two creatures after one prey; no second warning.
- **Red before green:** the prey one room away, and the creature where it was.
- **Mutations (DRM90–DRM95):** a pursuit past the range; into a haven; with no beat's wait; a warning on arrival; a creature with no range that follows; the old room's fight left running.
- **In-game check** *(by `py`, two rooms tagged)*: a walk out, the wolf a beat behind; a walk past the edge, and the wolf at home after its wait.
- **Commit:** `feat(creature_turn): pursuit inside a range (DR7)`

### Task DR-T19 — Three rooms and a wolf
- **Goal:** the seed has the trail, the hollow and the den, their range, the den's wolf and its wait, and Edge of the Woods says there is a way west (DR12, DRD8).
- **Dependencies:** DR-T3, DR-T18.
- **Approach:** the two seed fields, the three rooms, the six exits, the sentence. The drafts, each to be read against the Tone Guide's checklist: *Game Trail* — *A narrow trail runs west between the trunks, trodden by something lower than a man. Tufts of grey hair hang on the bramble at knee height. The prints in the soft ground are a dog's, and larger. No bird sings here.* *The Hollow* — *The ground drops into a hollow thick with fern. Bones lie in the leaf mould, cracked for the marrow. A sour, musky smell hangs under the trees.* *The Den* — *A shelf of rock leans out over bare, trampled earth. It smells of wet fur and old meat. Gnawed bone lies about a low opening under the stone.*
- **Testing:** `tests/test_seeding.py` — the rooms, the exits both ways, the tag on the three and on none of the six, the den's count and wait, no node; a second `seed_world()` makes nothing; the six older rooms' texts but one unchanged.
- **Red before green:** `find_seeded("alpha.room.den")`.
- **Mutations (DRM96–DRM99):** the tag on Edge of the Woods; the wait on the meadow; an exit one way; the wolf in the hollow.
- **In-game check:** on a fresh database, the walk from the temple to the den and back, alone, read whole; then with a second client.
- **Commit:** `feat(seed): a trail, a hollow, a den and a wolf (DR12)`

---

## 9. Component DC4 — The layers

### Task DR-T20 — Lying
- **Goal:** a body can lie: a stamp that expires by being read, the book's three effects, and getting up by itself for a Combat Action (DR10 (1)–(4), DRD7 (3)).
- **Dependencies:** DR-T17.
- **Approach:** the stamp in `ndb`, in `_HOLD`'s form, with one writer; two rows in `_ROWS`, +20 % to whoever strikes the body and −20 % to its own attack and defence; `_defence` gives no Evade to a body that lies, so one with nothing to parry with is undefended; at the fall one Combat Action is taken and the body lies one beat of its own, a source that says *forfeit 1D3* adding as many and taking them from the pool; a lying body does not walk out, a character's `at_pre_move` and a creature's refusing a traverse; the room's two lines; one line in `look`. The first source here is `py`; the built sources are DR-T21's.
- **Testing:** the stamp read before and after its time, and nothing cleaned; the two rows on both kinds of body; no Evade; a parry at −20 %; the Combat Action taken; the walk refused, a teleport and a death not; the lines through the names census; `look`, with a body that both lies and is senseless.
- **Red before green:** `modifiers` for a body the stamp says lies.
- **Mutations (DRM100–DRM108):** the stamp in `db`; +20 % to the lying body; an Evade while lying; no Combat Action taken; a walk allowed; a death's relocation refused; the line when the stamp is only read; the later time not winning; a pool of none that never gets up.
- **In-game check** *(by `py`)*: `adam` laid for ten seconds, `look` from a second client, `west`, and the line when the time has passed.
- **Commit:** `feat(melee): the prone state (DR10)`

### Task DR-T21 — What fells a body: *Stumble* and *Knockback*
- **Goal:** the fumble's *Stumble* fells the fumbler, and a blow whose damage as rolled exceeds the target's SIZ calls for a test of Athletics, lost, the body falls (DR10 (5), (6)).
- **Dependencies:** DR-T20.
- **Approach:** *Stumble* becomes a built row and is no longer rolled again (ML9). *Knockback* is read in `exchange` on the damage as rolled, before the parry and the armour, for every blow and both kinds of body; a character's Athletics is its skill, a creature's its field, and one with neither does not fall by it. No metres.
- **Testing:** *Stumble* on both attack and parry; damage equal to SIZ and one over; the test won and lost; a creature with no Athletics; a helpless target.
- **Red before green:** a fumble die on *Stumble*'s row, and the row rolled again.
- **Mutations (DRM109–DRM113):** the damage after the parry; `>=` for `>`; the attacker's SIZ; a fall with the test won; *Stumble* felling the other body.
- **In-game check** *(by `py`)*: a blow of 12 as rolled against a test wolf of SIZ 10.
- **Commit:** `feat(melee): Stumble and Knockback fell a body (DR10)`

### Task DR-T22 — The leap
- **Goal:** a species that leaps opens each fight against prey that stands with one leap (DR11 (1)).
- **Dependencies:** DR-T21.
- **Approach:** STOPP 0 settles where it sits beside `exchange`. As printed (core p. 137): a Combat Action; the creature's Athletics against the target's Evade in an opposed test, a ready shield parrying in its place; won, the target lies and cannot rise for 1D3 Combat Actions, with the one it costs to get up; no damage; only a target under twice the creature's SIZ. One a fight, at the opening, not against a body that lies, and not by a lame creature. The lines of DRD7 (3).
- **Testing:** the leap as the first act and a bite as the second; won, lost, parried by a shield; a target of twice the SIZ; a lying target; a lame wolf; a new fight leaps again; Evade's price on the target.
- **Red before green:** a wolf's first act, which is a bite.
- **Mutations (DRM114–DRM120):** a leap at every opening beat; damage dealt; no Combat Action spent; the shield not read; the 1D3 not added; a leap by a lame creature; a leap after a change of target in one fight.
- **In-game check:** a test wolf and `adam` with and without a shield, three fights each, read from a second client.
- **Commit:** `feat(melee): the leap (DR11)`

### Task DR-T23 — The rest of a creature's Critical Wound table
- **Goal:** `dazed`, `prone` and a lame leg are carried out for a creature (DR11 (2), (3); closes OQ-CE3 in code).
- **Dependencies:** DR-T20.
- **Approach:** `_shaken` reads the other keys: `dazed` is no attack for 1D3 beats, *Falter*'s form; `prone` is DR-T20's stamp; rows 15 and 16 both leave the creature lame, a stored state read as CE11 reads healing and gone when its damage has healed whole — it does not leave the room by itself, to follow, flee or go home, and does not leap; row 16 also fells it. `knocked_back` and `drops_held` are read and do nothing.
- **Testing:** each key; row 15 lame and standing, row 16 lame and lying; a lame rabbit attacked does not flee; a lame wolf fights where it stands; the state gone at whole health; a hunt's flight for a lame creature.
- **Red before green:** a table roll of 16, and a wolf that walks.
- **Mutations (DRM121–DRM126):** `dazed` taking Combat Actions; a lame creature that follows; that leaps; the state kept after healing; row 15 felling; `drops_held` raising.
- **In-game check** *(by `py`, the table's die fixed)*: a wolf at row 16, `look`, and a walk out.
- **Commit:** `feat(melee): a creature dazed, felled and lame (DR11)`

### Task DR-T24 — A character's leg
- **Goal:** a leg made useless by a Serious Wound, or that takes a Major Wound, fells the body, and a useless or maimed leg is −20 % to every physical test (DR11 (4); closes OQ-ML1 in code).
- **Dependencies:** DR-T20.
- **Approach:** the fall from the door's answer, in `_shaken`, whatever made the wound; the −20 % as ML15's term in `physical_modifier`, which so covers every location but an arm. Walking is not forbidden (ML14).
- **Testing:** a Serious Wound to a leg resisted and not; a Major Wound; both legs; the term with a maimed chest beside it; a walk.
- **Red before green:** `physical_modifier` with a useless leg.
- **Mutations (DRM127–DRM130):** a fall for an arm; −20 % once for two legs; a resisted wound that fells; the walk refused.
- **In-game check** *(by `py`)*: a wound of the leg's Hit Points through the door, and `sheet`.
- **Commit:** `feat(wounds): a leg that fells and hinders (DR11)`

### Task DR-T25 — A creature's fumble table
- **Goal:** a creature's fumble rolls the book's Natural Weapon Fumbles (DR8 (4)). **The row least worth its cost: if the branch is long, this task is lifted out and `Creature.rolls_fumble_table` stays False.**
- **Dependencies:** DR-T9, DR-T20.
- **Approach:** the table as data beside ML's (core p. 130), by ML9's rule: the three rows that speak of a limb are rolled again until a species has locations; *Hesitate* and *Entangle Self* are *Falter* and *Lose Balance* by other names; *Sprawl* is DR-T20's stamp; *Hit Ally*, *Fated* and *Cursed* as ML built their like. `rolls_fumble_table` answers True.
- **Testing:** each built row; the three rolled again; a rabbit's fumbled Evade.
- **Red before green:** a wolf's fumbled bite, a plain miss.
- **Mutations (DRM131–DRM136):** a character's table rolled for a creature; a limb row carried out; *Sprawl* felling the target; the re-roll without end; *Hit Ally* on prey; the reader left False.
- **In-game check** *(by `py`, the die fixed)*: a wolf's bite at 00 and each built row.
- **Commit:** `feat(melee): a creature's fumble table (DR8)`

---

## 10. Component DC5 — Close-out

### Task DR-T26 — Protocol, suite and merge
- **Goal:** the slice is played whole, the Runbook's lines are proven, and the branch is merged.
- **Approach:** the protocol on a database that exists, after DRD12's four steps, each written and tried through `CmdPy` first: alone into the den, and out at the first wound; a second client, and a body that falls while another stands, with `treat`; the pursuit to the edge and the walk home; a wolf killed and harvested, and the den empty until its wait has passed, the wait shortened by `py`; `attack rabbit` and its flight; `hunt` at the wolf; the report on the file it left. A rested body first (DRD12). Thirst in a whole kit is noted (DRD11 (3)). The full suite on both machines; the merge and the tag.
- **Commit:** the merge.

### Task DR-T27 — Documentation
- **Goal:** the documents say what was built, in two halves as ML-T27 had.
- **Approach:** *a* — this document's *Shipped* lines and status, Combat Design (dated notes at DR3, on the fourth site, and at the *Not read*; OQ-ML1, OQ-CE2, OQ-CE3 and OQ-HV2 as built), Combat Decomposition row 11, the Timed Actions Decomposition's dated note on a body without an account (DR2), the Creature Harvesting note (DRD9), the Alpha Runbook §7 (DRD12), `AGENTS.md` §5 (HTP1's sentence, the creature template's new fields). *b* — the System Map, Testing Reference, Evennia Reference (`at_server_start` after a reload; `move_hooks`), the Source/Sink Ledger (the wolf), BACKLOG, roadmap, Lessons, HANDOFF, README.

---

## 11. Open questions (each with what closes it)

- **OQ-DR1** is closed by DRD4. **OQ-DR2** (the wolf that sleeps), **OQ-DR3** (one wolf and one newcomer) and **OQ-DR4** (a creature's walk) stand as the Combat Design §7 has them.
- **OQ-DR5 — Is six hours the den's wait?** A starting value (DRD8 (4)). **Closes at:** the alpha's `slay` lines.
- **OQ-DR6 — What the leap and the prone state do to §4's figures.** The probe has neither; DR12's model had both and found the figures barely moved. **Closes at:** DR-T22's in-game check, or the probe run again on the branch.
- **OQ-DR7 — Two delayed calls due at the same time.** Not read. **Closes at:** the first test that depends on it, or never.
- **OQ-DR8 — A weapon row that is no item** (DRD5). **Closes at:** DR-T9's STOPP 0.

---

## 12. Consequences worth reading twice

1. **From the merge a player can be killed by something that came for them.** A newcomer who stands alone in the den and fights dies nineteen times in twenty, and loses what the body carried unless someone fetches it. The trail's text and the warning are all that say so.
2. **`attack rabbit` is one blow and an empty room** (DR9). Whoever wants rabbit uses `hunt`; ML-T26's protocol cannot be run again as written.
3. **A rabbit that is gone is not replaced until it is dead.** Counted by home, a room whose rabbit has fled waits for it.
4. **A species' default tactics are a trap for a pool of two** (DRD4). The next species' author reads this before writing a prototype, and the test will say so if not.
5. **The hook list is closed by a test, not by care** (DRD6). A new way into a room fails the suite until it is put in the table.
6. **`death` is wider than the slice:** it logs deaths of hunger and thirst from the day it is merged, and `slay` logs every hunted rabbit.
7. **A character now stores what last wounded it,** a small write in its door, read only at a death.
8. **The den is a new source** of hide, bone and meat, bounded by its wait and by the wolf.
9. **A knife and a shield are one skill** from DR-T7, and a character who trained *Knife* is better defended the day it is merged.
10. **A database that exists needs four steps** (DRD12) before its creatures behave: until the delete, its older creatures think Limbo is home.

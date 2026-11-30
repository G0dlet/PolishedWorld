# PolishedWorld — Close Combat Decomposition (Stage 5, slice 9: ML)

> **Rev 4 · 2026-11-30** — docs only, on `main`: the status line, and ML-T3's *Shipped* line, written in the task's own turn; README unchanged. ML-T3's code is on `feature/melee` as `574078f`, not merged.
> **Rev 3 · 2026-11-30** — docs only, on `main`: the status line, and ML-T2's *Shipped* line, written in the task's own turn; README unchanged. ML-T2's code is on `feature/melee` as `4eab7e8`, not merged.
> **Rev 2 · 2026-11-30** — docs only, on `main`, with README Rev 111 and BACKLOG Rev 132: the status line, and ML-T1's *Shipped* line, written in the task's own turn (Healing Decomposition Rev 3: no HL task wrote its line on the way). ML-T1's code is on `feature/melee` as `2556d05`, not merged.
> **Rev 1 · 2026-11-29** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 20, `docs/PolishedWorld_Combat_Decomposition.md` Rev 31, BACKLOG Rev 131 and README Rev 110. Decomposes Stage 5's slice 9, ML, from the twenty-one locks of Combat Design Rev 19 (§4.16, ML1–ML21), which this document opens none of. Twelve choices are this document's, MLD1–MLD12, each taken by Adam on 2026-11-29, one at a time, on the recommendation given: they close OQ-GR3, OQ-HV3, OQ-SC2 and OQ-ML3, and answer what §4.16's last paragraph left here. Twenty-five code tasks, a protocol with the merge, and a close-out in two halves (ML-T1–ML-T27) on `feature/melee`, in five components: seven small changes in older modules, the body and its data, a thin fight that can be played after ML-T15, the layers on it, and the close. Anchors read at `main` `bb418a1`. **Nothing was run for this document** but the catalogue loop and a read of Evennia 6.1.0's `objects.py` from the wheel (§4). **Found while reading, and decided here:** `Character.apply_health_damage` returns nothing, where a creature's returns its answer (MLD8, ML-T2); a creature's lines name it by its bare key — *You fell rabbit.* — and every fight will now show them (MLD11, ML-T4); Evennia resolves `me` only when the caller is among the candidates, so a search that leaves the caller out must read `me` itself (§3, ML-T16); a knife beside a shield is a style with no second hand, and the shield does nothing (MLD6, BACKLOG).
> **Canonical:** `docs/PolishedWorld_Close_Combat_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/PolishedWorld_Combat_Design.md` §4.16 (ML1–ML21, *What the slice is*, *For the decomposition*), §2.5, §4.1 (CT1–CT7), §4.2 (PV1, PV2, PV3, PV4, HV5–HV7), §4.3 (TR2–TR5), §4.8 (HB1–HB3), §4.10 (CS3, CS4), §4.11 (CM1, CM2), §4.12 (SR3), §4.13 (HE1), §5 (the twelve ML rows), §6, §7 (OQ-GR3, OQ-HV3, OQ-CE2, OQ-CE3, OQ-ML1–OQ-ML4); `docs/PolishedWorld_Combat_Decomposition.md` §2 (rows 9–11); `docs/PolishedWorld_Skill_Check_Forms_Decomposition.md` (OQ-SC2); `docs/PolishedWorld_Timed_Actions_Decomposition.md` (D7, T12, T13); BACKLOG *What a looker reads of a dressed and armed body*, *Armour's warmth in the comfort bands*, *`sheet` and `skills` give a skill's name 14 characters*, *A multimatch lists every candidate as 1- and hides the caller*, *A statue's name takes no article in a sentence*, *Natural healing: the row lost to strenuous activity*, *Others cannot tell a body lies senseless*; *Legend* core, *Attacks and Parries*, *Unsuccessful Roll and Fumbles* with the Close Combat Fumble Table, *Success Levels and Combat Manoeuvres* with the summary table (printed p. 132, read in the book by Adam), the five manoeuvres' descriptions, *Close Combat Situational Modifiers*, *Evading*, *Unarmed Combat* and *Opposed Skills Over 100%* (p. 45).
**Status:** **IN PROGRESS** (Rev 4). ML1–ML21 and MLD1–MLD12 are locked; ML-T1, ML-T2 and ML-T3 are shipped on `feature/melee` (`2556d05`, `4eab7e8`, `574078f`); ML-T4 is next.
**Feature branch:** `feature/melee` — one branch, one merge (ST2). Create it with `git switch -c feature/melee --no-track origin/main`.
**Rough scope:** twenty-five code tasks, a protocol with the merge, and a close-out; twenty-seven tasks, and ML-T13 and ML-T14 may each prove to be two when read against the code — count twenty-seven to thirty. About thirty to thirty-six hours of code: six to eight sessions at 5 h/week. One new module (`world/melee.py`) and one new command module (`commands/melee_commands.py`); changes in `world/treatment.py`, `world/wounds.py`, `world/healing.py`, `world/sdesc.py`, `world/haven.py`, `world/creature_wounds.py`, `world/prototypes.py`, `typeclasses/characters.py`, `typeclasses/creatures.py`, `commands/healing_commands.py`, `commands/hunting_commands.py`, `commands/work_commands.py`, `commands/crafting_commands.py` and `commands/character_commands.py`. Three commands: `attack`, `stop`, `tactics`.
**Philosophy:** skynda långsamt — what an older module owes before what leans on it; a fight that can be played before the layers on it; a rule as a function before the command that calls it; a rule no play can reach before DR is proven by tests and by `py`, and says so.
**Labels:** ML (locks, in the Combat Design §4.16), MLD (this document's choices, §2), ML-T (tasks), MLM (mutations), OQ-ML (open questions: OQ-ML1–OQ-ML4 in the Combat Design §7, OQ-ML5 on here). `git grep -n -I -E 'ML-T[0-9]|MLM[0-9]|MLD[0-9]'` gave no line at `bb418a1`, before they were used. The components are MC1–MC5 (`git grep -n -I -E '\bMC[0-9]+\b'` gave no line). *In the session the choices were called MLM1–MLM12; MLM is the mutants' prefix in every slice (BDM, HLM), so they are MLD here, in the same order and with the same numbers.*

---

## 1. What the slice is

A player types `attack rabbit`. A wait set by Initiative, then a blow every beat until the rabbit is dead or gone, the player walks, or types `stop`. Each blow is one exchange — an attack roll, the target's defence, a manoeuvre if a level was won, damage through armour to the body's own door — resolved in one call. The player's weapon wears when it meets something, the style rolled improves, a fumble rolls the book's table, and a fight slows that stretch of healing.

**What play reaches** is a player against a creature that does not strike back (Combat Design §4.16, *What the slice is*): attack against Evade through `opposed_check`, the rabbit at Evade 90 % and 4 Combat Actions (ML2). About one blow in eighteen lands for a new character, so every protocol lowers a test rabbit's Evade by `py`. The one thing in ML that wounds a player in play is the fumble table's *Hit Ally*, a blow on oneself while PV1 stands (ML9).

**What is built and proven by tests and `py` until DR:** a player's defence — the parry, the automatic choice between parry and Evade, *guarded*, Evade's price (ML12); *Bypass Parry* and *Enhance Parry* (MLD4); SR3's free attack and HB3's surprise (ML19); what a Major Wound forbids (ML14); the 1D3 beats of a Serious Wound (ML14); *Glancing Blow* reached by a blow.

**What is not built:** a creature's attack and its turn, the prone state and *Knockback* (OQ-ML1), the creature's table beyond *Stunned* (OQ-CE3), a second species (ML21), a substituted weapon's penalties (OQ-ML2), Brawn (ML20), the text's second dial (OQ-ML4).

---

## 2. The locks, and twelve choices this document makes

The twenty-one locks are the Combat Design's (§4.16, Rev 19), with their reasons and what was rejected. One line each here, for the tasks to cite:

| Lock | In a line |
| --- | --- |
| ML1 | The whole exchange for both kinds of body; a creature defends with Evade and a pool of its own and does not attack. |
| ML2 | The rabbit on the hawk's row: Evade 90 %, 4 Combat Actions; `evade` and `combat_actions` are fields, None on the class. |
| ML3 | The opening beat is 1D10 + Strike Rank on a scale of 30: `ROUND_SECONDS × (30 − initiative) / 30`, floor half a second; `ROUND_SECONDS = 5`. |
| ML4 | Five manoeuvres that only recalculate the blow: *Bypass Parry*, *Impale*, *Maximise Damage*, *Bypass Armour*, *Enhance Parry*. A level with nothing allowed is lost. |
| ML5 | The two in an exchange see every exchange, one line each; the room sees what changes something; no line carries a number. |
| ML6 | One synchronous exchange, and three census guards: no `yield`, `repeat` or `TICKER_HANDLER`; `web/` does not import the module; every beat reads everything again. |
| ML7 | A tended location whose clock runs may be stabilised; the clock is read before the mark in `row_for`. |
| ML8 | A fight's one source is the attacker's record in `ndb`; who attacks a target is read from the room; the pool is a count and a stamp; a change of target keeps the time of the next blow. |
| ML9 | The fumble table as data, twenty rows; a row that cannot apply or is not built is rolled again; eight rows built; a creature's fumble is a failure. |
| ML10 | Prone and *Knockback* wait for DR; situational modifiers come from one function; *helpless* and *surprised* are built. |
| ML11 | A style's second hand gives one more Combat Action, to the pool and to the beat, read from the style. |
| ML12 | *Guarded* by default, *aggressive* the other word; the server picks parry or Evade; Evade puts the defender's next blow off a beat. |
| ML13 | A usable weapon rolls its style, empty hands Unarmed for 1D3; −5 % a point under STR or DEX; a use is a blow that meets something; both are stamped. |
| ML14 | While a Major Wound's clock runs: no attack, hunt, work or craft; the body defends, walks and treats itself. A Serious Wound puts the next blow off 1D3 beats. |
| ML15 | A maimed head, chest or abdomen is −20 % each on every physical test, a third term in `physical_modifier()`. |
| ML16 | The short description's wound word from three readers that only read; a fighter shows as one line in `look`. |
| ML17 | A command that acts on another body reads the room when it begins; the order is the search, the room, the guard, the slot. |
| ML18 | One call for both kinds of target: location, armour, the door; of a creature's effects only *Stunned* is carried out. |
| ML19 | How a fight ends; SR3 in `at_pre_move`; HB3's stamp; a general `stop`. |
| ML20 | Skills improve by use, a blow that rolls no die teaches nothing, Brawn waits; *strenuous* is having fought since healing was last read. |
| ML21 | No second species; the creature template gains the two fields at the close-out. |

**Twelve choices are this document's.** Each was put to Adam with what the source showed, a recommendation and what was rejected, and taken as recommended. A task's STOPP 0 may change how one is built; what it decides is changed only by saying so (lessons 137, 527).

- **MLD1 — The fall (closes OQ-GR3).** The fumble's *Drop Weapon* puts the item on the ground of the bearer's room, by `move_to`, for anyone to take up (PV4: goods set down stay open); `gear._entries` clears the hand by itself. A wounded arm's item stays with the body, as GR22 has it: that body is often senseless, and its weapon on the floor would be theft from a person by the back door. A shield that fumbles a parry is strapped on and is not dropped — the row is rolled again (ML9's own rule), as it is for a body that fumbles unarmed. *Lose Armour* takes the piece off and leaves it with its bearer; the book gives that row no distance. No fumble can happen in a haven (PV3, HV6), so nothing asks `is_haven`. *Why:* `wield` is refused only to a collapsed or senseless body (`commands/gear_commands.py:79`), so a dropped weapon that stayed with its bearer would cost one instant command and the row would be empty. *Rejected:* everything stays; everything falls; a re-`wield` that costs a blow (a price with no source beside the book's own).
- **MLD2 — A refused attacker has spent nothing, and the guard is asked at every beat (closes OQ-HV3; an addition to ML17).** `attack` asks, in this order: the body's own bars, which do not concern the target — `refuse_if_collapsed` (HB2) and ML14's running clock; the search; oneself (MLD11); the room; the guard; the slot. Everything that costs lies after the slot is taken: the Initiative roll, `gear.mark_combat`, the room's line, the line about a broken weapon. A refusal therefore stamps nothing — a player who tries `attack` in the Old Temple does not heal a row lower for it (ML20). At a change of target the room and the guard are asked for the new target, and a refusal leaves the old attack as it was. The guard is asked again at every beat, with TR2's check, and a refusal ends the fight with the guard's line: ML17 speaks of the start alone, and PV3 says no attack in a haven by anyone. *Rejected:* the guard at the start alone; the slot before the guard (a resting body in a haven would hear *You are already resting.*); a cooldown on a refusal.
- **MLD3 — The over-100 % rule does not touch attack against parry (closes OQ-SC2, as built).** The book gives the rule once, for *opposed tests* (p. 45), and *Attacks and Parries* never calls the exchange one; it says *Opposed Test* where it means it — *Evading*, the manoeuvres' resisting rolls, the wound's Resilience. Against a parry both roll a plain `skill_check` and `compare_levels` gives the winner and the levels; against Evade the exchange goes through `opposed_check`, which already takes the excess off both sides. The defence is chosen before the die (ML12), so the exchange branches first and rolls after; an attack roll is never made twice. Levels are counted the same way in both branches, `compare_levels` on the two results, and in the Evade branch a win at the same level gives no manoeuvre (*one or more levels of success over his opponent*). *Rejected:* the rule on the parry too (no support in the text, and SC's lock opened).
- **MLD4 — *Bypass Parry* and *Enhance Parry* stack, and a manoeuvre is allowed only while it has something left to change (closes OQ-ML3).** The summary table, read in the book on 2026-11-29 (printed p. 132): footnote 3 stands at *Bypass Parry*, *Enhance Parry*, *Overextend Opponent* and *Maximise Damage*. For every level won the standing list is read from the top (CM1); a manoeuvre already taken on this blow is passed over unless it stacks. *Allowed* includes *changes something*: *Maximise Damage* while the weapon has a die left, *Bypass Parry* until the parry stops nothing, *Enhance Parry* until it stops everything — so a second level moves on to the next row and is not lost. *Rejected:* a name twice in the player's list.
- **MLD5 — One command, `tactics`.** `tactics` shows the setting and the two lists; `tactics guarded` and `tactics aggressive` set CT5's word; `tactics attack <name>, <name>…` and `tactics defence <name>…` order a list. The form is `hero`'s (HE3): a choice and not an act, refused to nobody, a missing Attribute meaning the default, stored in `db`. A list is ordered and nothing is left out: the manoeuvres named come first, the rest follow in the default order. **Default for attack:** *Bypass Parry*, *Bypass Armour*, *Maximise Damage*, *Impale* — what removes the target's protection before what raises the damage; under MLD4 a row that changes nothing is passed over, so the order only speaks when it matters. **Default for defence:** *Enhance Parry*. *Bypass Armour* is allowed when the target carries any armour at all, not after the location is rolled: the book has the choice made before the location. A change holds from the next beat (ML6). *Rejected:* `stance` (the book's *Change Stance*, DR's); two commands; no ordering in ML (ML4 proves the machinery here).
- **MLD6 — One reader answers the style, the main weapon and the second hand.** The main weapon is the first usable weapon that is not a shield, the right hand before the left; the style is the row of `combat_styles.STYLES` with its type and hand among those not ranged; the second hand counts only when it holds the style's `second` type, usable. A shield alone strikes and parries with the best of the character's styles that name a shield as `second`, by `skill_base.value_of`, ties in the table's order. Nothing usable in either hand is Unarmed (ML13). When an attack begins the player is told if what the other hand holds is no part of the style — the moment ML13 gives the line about a broken weapon. *What it costs:* a knife and a shield is a trap, since *Knife* has no second hand and the stone knife is the first weapon made; the line shows the trap and a style row, *Knife and Shield*, would remove it (BACKLOG). *Rejected:* the hand whose style is highest (the main weapon would change under a fight); a setting in `tactics`; a shield alone as Unarmed; a style *Shield*.
- **MLD7 — The intent is a record beside the slot, and a change of target writes one field of it.** `char.ndb.melee` holds the slot's `marker` and the target, and counts only while the slot holds the same marker; one reader, `intent_of`, answers None otherwise, so an old record is never cleaned. The beat is a module-level function in `_rest_tick`'s form. A change of target writes the record's target and does not touch the slot or the pending `delay`, so the next blow falls when it would have and the Initiative is not rolled again. The time of the next blow is therefore not stored (ML8 (1) names it; the pending call is it). **What is put off is a stamp on the body,** `ndb.melee_hold_until`: no attack before that time. *Falter*, Evade's price and the wound's 1D3 write it as now plus so many beats, the later time winning; it expires by being read (ML8 (4)); a beat that comes early strikes nothing and sets its next call to the stamp's time; defence does not read it. *Lose Balance* and a creature's *Stunned* take Combat Actions from the pool instead, and defence falls with them: two calculations, one on the pool and one on time. `attackers_of(target)` reads the room through `intent_of` and asks `has_account` too, since a logged-out attacker's slot stands until its own callback clears it. The lines of an interrupt are given to `timed_actions.start` as `interrupt_msg` and `on_interrupt`. *Rejected:* a `data` field in `_Record`; cancelling and re-setting the `delay`; what is owed as a count in the record (a body that Evades without attacking has no record).
- **MLD8 — The body answers for itself, and `world/melee.py` never asks for the class.** `Character` and `Creature` get the same small set of readers by the same names, as CE9 gave them `apply_health_damage`: the armour at a location, the Evade value, the pool's size, whether the body is helpless; `Creature` gains a `physical_modifier()` that answers 0; what only a character has — the stamp, the improvement — is a method that works on `Character` and does nothing on `Creature`. A census holds `world/melee.py` and its commands free of `isinstance`, `inherits_from` and `is_typeclass`: a fourth guard beside ML6's three. **`Character.apply_health_damage` returns the door's answer,** `{"dies", "wounds"}`, as a creature's does; the exchange reads the two answers by key with defaults — `dies` from both, `wounds` and `effects` where they are. The exchange rolls the location itself, `wounds.location_for(randint(1, 20))`, and hands the door a named location, since the armour is read before the damage. *Rejected:* `hasattr(target, "natural_ap")`; an adapter per kind of body in the module; one shape of answer from both doors (CE9 and WN opened for the text's sake).
- **MLD9 — *Since the last read* is the span the tick is adding, and a strenuous second is scaled.** `healing.accrue` asks `gear.fought_since(char, game_seconds / TIME_FACTOR)`: the window is the real time whose healing this call counts, with no new stamp and no new constant. A row lower means the tick's seconds are scaled before they join the counter — `game_seconds × own interval // lower row's interval` — so the counter is always in the body's own row's seconds, and a carried remainder is never valued again by another row. The lowest row has none under it and heals as it does. Creatures are not touched: they are not stamped (ML13) and heal by their anchor (CE11). *What it means:* a blow at any time in ten minutes makes those ten minutes heal a quarter or a third slower. *Rejected:* a fixed window; a stamp of its own; the lower row in `interval_for` (`creature_wounds` reads the same table); a flag handed in by the tick.
- **MLD10 — Four wound words, and a reader that does not wake.** *senseless* for a body a wound keeps out; *bleeding* while any location's clock runs; *maimed* for a location maimed or severed; *wounded* for a disabled limb. The order is ML16's, the heavier stored state first. A new reader in `world/wounds.py` answers whether the body lies senseless without `_come_to`, on the stored record and the clocks. The fighter's line in `look` is *X is attacking Y.*, in the form of GR5's line: it is read from the attacker's record, and a body that only defends has none. *Why not* limping: a maimed leg does nothing before DR (ML15), and a word for an effect that is not there reads as broken (WN8). *Rejected:* a word per location; *bloodied* for everything; *dying* for a running clock. A collapsed body gets no word: ML16 names the wound's unconsciousness alone (BACKLOG).
- **MLD11 — Who a command finds, and what a body is called in a sentence.** A blow at oneself is refused by a line of its own, after the search and before the room, whatever `PVP_ENABLED` says. One helper finds another body in the caller's room: it reads `me` and `self` itself, searches the room's contents without the caller, and is ML17's room check; `attack`, `treat` and `operate` go through it, and `treat me` stands. The numbering of a multimatch, and `give`, `pay` and `trade`, stay in BACKLOG. **A body gives its own name for a sentence,** by a method on both classes: *the rabbit*, *the stone statue of …*, a living character as today. The fight's lines hand a wrapper in `mapping`, so TR3 holds and each receiver gets their own reading; `get_display_name` is not touched. The guard's line under PV1 takes the name the same way, which closes BACKLOG *A statue's name takes no article in a sentence*; and CE's five lines to the room and the two death lines take it too, since every fight now shows them. ML18's *keep CE's own lines* is read as ML writing no second line for a fall or a death, not as the words being locked. `hunt`'s own lines are left for HQ2's reconciliation. *Rejected:* the article in each message; a keyword on `get_display_name` (a seam every names command reads).
- **MLD12 — Five components, and a thin fight that can be played before the layers.** MC1, the older modules, each on its own and testable today; MC2, the body and its data; MC3, the exchange, the beat, `attack` and the lines — after ML-T15 a rabbit can be struck at home; MC4, the layers, each put on something already played; MC5, the close. *What it costs:* ML-T13 is written with gaps MC4 fills, and says which; until ML-T17 an attacker strikes without a pause, and until ML-T20 a fumble is a plain failure. *Rejected:* data and pure functions first, the fight last (the first played blow at the twentieth task, and the seams' faults found late); MC1 as a branch and a merge of its own.

---

## 3. Verified source anchors (read 2026-11-29, `main` at `bb418a1`; Evennia 6.1.0 from the wheel)

**The slot.** `world/timed_actions.py`: `_Record` `:66` (`slots=True`, five fields, none for a target), `is_busy` `:89`, `start` `:107` (refuses aloud when the slot is taken and when `wounds.unconscious`), `is_current` `:180` (clears the slot of an unpuppeted body, and only then), `claim` `:210`, `interrupt` `:241` (the record's `interrupt_msg` unless a reason is given; `on_interrupt` after it). The repeating pattern is `typeclasses/characters.py::_rest_tick` `:2315`: `is_current` first, then `delay(interval, _rest_tick, char, marker)` directly. `at_pre_move` `:2009` refuses a collapsed body's traverse and then calls `interrupt`. `stop_resting` `:1908` guards the key (T12).

**The doors.** `Character.apply_health_damage` `:1613` returns nothing; it calls `wounds.damage` `world/wounds.py:462`, which for `RANDOM` rolls the location inside itself and answers `{"dies", "wounds"}`, each wound with `level`, `test`, `state`, `unconscious`, `minutes`, `clock`, `dies`, `glancing` (`_wound` `:400`). `wounds.location_for` `:1176` is the table alone. `Creature.apply_health_damage` `typeclasses/creatures.py:93` returns `creature_wounds.damage`'s seven keys (`world/creature_wounds.py:489`), `effects` among them; `STUNNED` `:153` stands in rows 08–14 and 17–19 of `CRITICAL_TABLE` `:166`. `armour_points_of` `:240` is `natural_ap`; `gear.armour_at` `world/gear.py:344` sums the worn layers at a location, `armour_total` `:373`.

**The readers that wake.** `wounds.unconscious` `:873` ends an unconsciousness whose time has passed, and `knocked_out_by` `:901` reads through it. `_unconscious_record` `:865`, `clocks_of` `:975` and `states_of` `:359` write nothing.

**Gear.** `held` `:674` reads a hand as empty when its arm has a state (GR22); `hold` `:724` takes the right hand first and a shield the left; `release` `:797`; `usable` `:486`; `mark_combat` `:389` and `fought_since` `:400` in real seconds, no caller yet but `world/garment_wear.py:110`; `wear_weapon` `:437`, `damage_weapon` `:457`. The rows' `manoeuvres` hold `stun_location`, `bleed` and `impale`. `world/gear.py` imports `typeclasses.durable`, `body`, `combat_styles` and `wounds`; `world/healing.py` imports `client_state`, `skill_base` and `wounds`; `world/wounds.py` imports `hero_points`, `skill_base` and `timed_actions`. So `healing` importing `gear` closes no circle among those read; `typeclasses.durable`'s own imports were not read (ML-T7).

**Styles.** `world/combat_styles.py::STYLES`: five close styles, none with `shield` as `main`. `skill_base.value_of` `world/skill_base.py:195`, `ensure_style` `:253`. No function goes from an item to a style.

**The rolls.** `world/skillcheck.py`: `skill_check` `:60`, `opposed_check` `:193` (the excess off both sides, `:138`), `opposed_against` `:246`, `compare_levels` `:314`. `tests/test_encumbrance.py::ROLL_SITES` `:983` counts every roll site by module.

**Healing.** `healing.accrue` `world/healing.py:115` has one caller, `survival_ticker._deplete_character` `world/survival_ticker.py:71`, with the game seconds since the character's last tick (`_tick_game_seconds` `:139`; 0 at the first tick after a reload or a login). `SURVIVAL_TICK_INTERVAL = 600` (`server/conf/at_server_startstop.py:27`), `TIME_FACTOR = 4`. `db.heal_progress` carries the remainder in game seconds.

**Treatment.** `treatment.row_for` `world/treatment.py:125` reads `tended_of` before `clocks_of`; `tests/test_treatment.py:281`, `test_a_marked_location_with_a_running_clock`. `CmdTreat` `commands/healing_commands.py:374` searches with `caller.search(text)` `:417` and reads the room in `_finish` `:486` alone; `CmdOperate` `:585`, its search `:621`.

**The guard.** `haven.attack_refusal` `world/haven.py:81` sends and writes nothing; `PVP_REFUSAL` `:58` formats the target's display name. `hunt` asks it at `commands/hunting_commands.py:85`, before its claim, `target.ndb.hunted_by` `:99` — a mark on the target, set and cleared within one call.

**Names.** `Character.get_display_name` `typeclasses/characters.py:866` gives a statue as *stone statue of …*; `_Sleeper` `:68` is a wrapper with a `get_display_name` of its own. The rabbit's key is `rabbit` (`world/prototypes.py:478`); `Creature.at_death` `typeclasses/creatures.py:129` and `creature_wounds._tell` `:379` format the key. `get_search_result` `:781` narrows and counts in the candidates it is given.

**Evennia 6.1.0, `objects/objects.py`.** `get_search_direct_match` `:539` returns the caller for `me` or `self` only when the search is global or the caller is among the candidates (`:559`), and `search` hands it the candidates at `:847`. A search over a list without the caller therefore looks for something named *me*.

**The short description.** `world/sdesc.py`: `_wounds` `:140` returns None; `STATE_READERS` `:166`, wounds first; `MAX_LENGTH` 40 `:73`; `MEMO_SECONDS` 1.0 `:76`.

**The sheet.** `f"{skill.name:14}"` in `commands/character_commands.py`, in `skills` and in `sheet`.

**Tests of timed actions.** `tests/test_timed_actions.py` patches `world.timed_actions.delay` and asserts on it; `tests/test_rest.py` patches `typeclasses.characters.delay` and calls `_rest_tick(char, marker)` directly. Nothing is driven through the reactor.

**Not read:** `client_state` and the push census; `typeclasses/durable.py`; how a garment is taken off (the clothing contrib's `remove`); the Testing Reference §27 and §32 beyond their headings; `CRITICAL_TABLE`'s rows beyond the effects' names; why WN stores *disabled* for limbs only.

---

## 4. What was run

Nothing of the game. The catalogue loop on a fresh clone of `bb418a1` (71/0 before this document, 72/0 with it). Evennia 6.1.0 was installed from the wheel to read `objects.py` (§3). The book was read as extracted text, and the summary table's footnotes in the book itself, by Adam (MLD4).

**Figures in §2 that are arithmetic and not runs:** that about one hunt of thirty blows in fourteen drops the weapon (MLD1: a fumble in 45 % of such hunts, three rows of twenty); that a fighter at 130 % misses a parrier only on 96–00 (MLD3).

---

## 5. Dependency graph

```
MC1  T1  T2  T3  T4  T5  T6  T7          (each alone)
MC2  T8 ─> T9 ─┬─> T11 ─┐
           T10 ┘   T12 ─┤
MC3  T2, T4, T9–T12 ────┴─> T13 ─> T14 ─> T15 ─> T16
MC4  T17 ─> T18 ─> T19      T20 ─> T21 ─> T22
     T23 (T2, T17)   T24 (T14, T17)   T25 (T14)
MC5  T26 ─> T27a ─> T27b
```

**The order the tasks are taken in is their number.** MC1's seven depend on nothing and on each other in nothing; they come first because ML-T2 and ML-T4 are read by ML-T13 and ML-T15, and the rest are small and would otherwise sit between larger ones. ML-T6 and ML-T7 have no play behind them until a blow lands, and say so.

**The mutants are given out here in blocks** (lesson 498): ML-T1 MLM1–MLM2, T2 MLM3–MLM4, T3 MLM5–MLM7, T4 MLM8–MLM11, T5 MLM12–MLM14, T6 MLM15–MLM19, T7 MLM20–MLM23, T8 MLM24–MLM25, T9 MLM26–MLM30, T10 MLM31–MLM35, T11 MLM36–MLM40, T12 MLM41–MLM44, T13 MLM45–MLM54, T14 MLM55–MLM63, T15 MLM64–MLM67, T16 MLM68–MLM72, T17 MLM73–MLM78, T18 MLM79–MLM85, T19 MLM86–MLM88, T20 MLM89–MLM94, T21 MLM95–MLM99, T22 MLM100–MLM102, T23 MLM103–MLM108, T24 MLM109–MLM113, T25 MLM114–MLM115.

**Between ML-T13 and ML-T17 the branch has a fight in which the attacker never pauses** and a defender's pool is spent by the attack loop (ML12's reason for *guarded*); **between ML-T13 and ML-T20 a fumble is a plain failure.** Nothing is merged between them.

**The names below are proposals** — the functions, the Attributes, the constants, the lines' own wording. Each is taken at its task's STOPP 0, the wording against the Tone Guide. **Each task's *In-game check* says what is done and what is seen; the whole line is written and tried through `CmdPy` in the sandbox at the task** (lessons 502, 509, 553, 554). **A *Shipped* line is written in the task's own turn.**

---

## 6. Component MC1 — What the older modules owe

### Task ML-T1 — A tended location whose clock runs may be stabilised
- **Goal:** `treatment.row_for` answers the Major row for a location with a running clock, marked or not (ML7).
- **Dependencies:** none.
- **Approach:** in `world/treatment.py::row_for`, the read of `wounds.clocks_of` moves above the read of `wounds.tended_of`. Nothing else: the mark stays, no Hit Points are given, and a tended location struck to a Serious Wound again is still refused. The docstrings that state HL7 (2) say what changed and cite ML7.
- **Testing:** `tests/test_treatment.py::test_a_marked_location_with_a_running_clock` is turned: the Major row, no refusal. New: a marked location at a Serious Wound with no clock is still *tended*; a marked location whose clock was stopped and started again by a new blow takes the Major row (read in `wounds.start_clock`, and run here for the first time).
- **Red before green:** the turned test against today's order.
- **Mutations (MLM1–MLM2):** the two reads back in their old order; the mark cleared when the Major row is taken.
- **In-game check** *(by `py`, on a character made for it)*: a limb marked *tended*, then a Major Wound on it by `py`; `treat` begins and, won, stops the clock; `status` still shows *tended*.
- **Commit:** `fix(treatment): a running clock is read before the mark (ML7)`
- **Shipped (Rev 2):** `2556d05` on `feature/melee`, tree `9e565cf`, parent `b313e37` (`main`); the sandbox's commit and a `git am` on a fresh clone of `origin` gave the same tree. Choices at STOPP 0 (Adam, 2026-11-29, one at a time, each as recommended): **`most_urgent` and `why_not`** follow unchanged, since both read `row_for`, and a test shows the urgency taking a marked location with a running clock first; **the docstrings** — `world/treatment.py`'s *THE ROWS* (`MAJOR`, marked or not) and *WHAT REFUSES* (`TENDED` on any row but the Major one), a comment above the moved read, and the test module's; `world/wounds.py`'s, which state the mark itself, unchanged; **the tests** — `test_a_marked_location_with_a_running_clock` keeps its name (ML7 and §3 cite it) and moves to `TestATendedLocationBleeding`, beside `test_a_stabilised_location_struck_again_bleeds_and_may_be_stabilised_again`; `test_a_marked_location_struck_to_a_serious_wound_is_still_refused` in `TestRefusals`; `test_a_marked_location_with_a_running_clock_comes_first` in `TestTheUrgency`; **the finding** — a won Major row leaves a limb *maimed* and marked, and `row_for` reads the mark before *maimed*, so `treat` says *it needs time now, not another bandage* where a surgeon is wanted (run in the sandbox): not ML-T1's, BACKLOG *A stabilised limb is refused as tended, not as maimed* (Rev 132); **the in-game check** on `mlt1`, made for it (`Account.create` by `py`, with no `;`), `adam` healing, the mark put through its door (`wounds.mark_tended`); **the runs and the line** — the targeted ring at every task, the whole suite at each component's end and before the merge (Testing Reference §13, Adam 2026-10-30; HL ran the whole suite at every task, which the rule does not ask), and this line in a docs commit on `main`. Red before green: three of the four tests red against the old order, the Serious one green both ways; the stabilised location struck again showed its new clock (`NOW + 10 + 1260`) before the row failed, the first run of `wounds.start_clock` on a stopped location. `test_treatment` 44 OK. The targeted ring — `test_treatment`, `test_treat_command`, `test_operate_command`, `test_surgery`, `test_activity_log`, `test_client_state`, `test_encumbrance`, `test_improvement_engine` — 405 OK in 358 s; 402 on `main`, counted per module after the run, not predicted before it. The whole suite was not run (next at MC1's end, ML-T7). MLM1–MLM2 (`tools/mutants/ml_t1.toml`) both killed by exactly the predicted tests, 3 and 3; baseline 168 OK. In-game (home, 2026-11-30, after `reload`): `mlt1`'s left arm, maximum 3, at 1 and marked, then `apply_health_damage(6)` — damage 7, *maimed*, a clock, the mark kept; `row_for` `('major', None)`; `treat mlt1 left arm` at First Aid 122 (`mod` 100): *"…press hard on the left arm, which is bleeding out, with a bandage."* and *"The bleeding from the left arm slows, and stops."*; after it no clock, the mark, *maimed*; `mlt1`'s `status`: *"left arm -4/3 major wound, maimed, tended"*. `adam` spawned three bandages for the check and used one; the won test taught First Aid 22 → 23. Cleaned up: the four Attributes removed, `mod` 0; `mlt1` logged out.

### Task ML-T2 — A character's door returns its answer
- **Goal:** `Character.apply_health_damage` returns what `wounds.damage` answered, as a creature's door does (MLD8).
- **Dependencies:** none.
- **Approach:** `typeclasses/characters.py`: the method returns `outcome` — None when nothing was written — after the death or the wound's consequences and the push, with the docstring's *Returns*. No caller reads it today; `git grep -n 'apply_health_damage(' -- '*.py'` is run and each caller named in the *Shipped* line.
- **Testing:** the answer for a blow that wounds, one that only hurts, one of 0, and one that kills; the existing tests of the door unchanged.
- **Red before green:** the wounding blow's test: None today.
- **Mutations (MLM3–MLM4):** the return left out; the answer returned before the death is carried out.
- **In-game check** *(by `py`)*: the door called on a test character with a named location, its answer printed.
- **Commit:** `feat(characters): the damage door returns its answer (MLD8)`
- **Shipped (Rev 3):** `4eab7e8` on `feature/melee`, tree `33342fb`, parent `2556d05`; the sandbox's commit (`9c1b4da`) and a `git am` on a fresh clone of `origin` gave the same tree. Choices at STOPP 0 (Adam, 2026-11-30, one at a time, each as recommended): **the answer** — an explicit `return None` where nothing was written, before the push as before; else the door's `outcome` unchanged, returned last, after the death or the wound's consequences and the push, for a death as for a wound, since a creature's door does the same; at a death it tells of the blow, not of the body (a wound in it may call for a clock that was never started, and the body is restored); *rejected:* `{"dies": True, "wounds": []}` at a death, a copy of the dict; **the tests** — `tests/test_wound_states.py`, `TestTheWriterAnswers(_Body)` after `TestStatesOverTime`, four blows through `writer()`, which now returns the answer: a wound (`right_arm` 3, lost: Serious, *disabled*), a hurt (`chest` 1: exactly `{"dies": False, "wounds": []}`), 0 (None, nothing stored), and a death (`head` 8, lost) read with the move to `room2` and the corpse; the module 29 → 33; *rejected:* `test_wounds.py` (no fixed die, no `respawn_location`, a death only by `ALL`), a new module; **the docstrings** — the method's summary and a *Returns*, a comment above `return outcome`, `wounds.damage`'s *the writer runs the death, pushes and returns this answer*, the test module's and `writer()`'s; `tests/test_survival_death.py`'s *has one call in production* is stale since HL (`world/treatment.py:273`) and left as WN-T1's reason for the module; **the mutants** — MLM3–MLM4 in `tools/mutants/ml_t2.toml` on `test_wound_states` and `test_wounds`; **the ring** — eleven modules, predicted per module by `countTestCases()` before the run; **the in-game check** on `mlt1`, four `py` lines tried through `CmdPy` first. Callers (`git grep -n 'apply_health_damage(' -- '*.py'`): `world/survival_ticker.py:204` (`ALL`, *survival*) and `world/treatment.py:273` (a fumble); neither reads the answer. Red before green: three of the four tests red against the old method, the blow of 0 green both ways. The targeted ring — `test_wound_states`, `test_wounds`, `test_client_state`, `test_hero_points`, `test_treatment`, `test_healing`, `test_wound_clocks`, `test_glancing_blow`, `test_wound_unconscious`, `test_wound_report`, `test_survival_death` — 390 OK in 276 s, predicted 390 (386 + 4). The whole suite was not run (next at MC1's end, ML-T7: 3015 + 4 = 3019 expected, if no other task adds tests before it). MLM3 (the return left out) killed by the 3 predicted tests, MLM4 (the answer returned before `at_character_death`) by the 7 predicted — five in `test_wound_states`' deaths through the writer, the new one, and `test_wounds`' ten points of `ALL`; baseline 80 OK. Found while checking the specs: `tools/mutants/he_t5.toml` P1's `old` matches nothing in `world/wounds.py`, already at `2556d05` (Glancing Blow rewrote the line); not ML-T2's. In-game (home, 2026-11-30, after `reload`): `mlt1`'s left arm, 2 → `{'dies': False, 'wounds': []}`; 2 more → one wound, `left_arm`, `serious`, `test` None, `state` None; 0 → `None`; `body_damage` removed, and `body_damage` and `wound_states` both None after.

### Task ML-T3 — A maimed head, chest or abdomen
- **Goal:** `Character.physical_modifier()` loses 20 for each of head, chest and abdomen that is maimed (ML15).
- **Dependencies:** none.
- **Approach:** a third term, read from `wounds.states_of`: `MAIMED` on a location in `wounds.VITAL`; a limb gives nothing (GR22 for an arm, OQ-ML1 for a leg). A constant with ML15's source in its comment. No call site changes; the docstring's list of terms gains the third, and says it reaches the wound's Resilience test on purpose.
- **Testing:** none, one, two and three such locations; a maimed arm and a maimed leg give 0; the term adds to overload and fatigue; `wounds.cure_maimed` takes it away.
- **Red before green:** one maimed head: 0 today.
- **Mutations (MLM5–MLM7):** a maimed limb counted; one penalty however many locations; `DISABLED` counted.
- **In-game check** *(by `py`)*: `db.wound_states` set to a maimed head on a test character, `physical_modifier()` printed; `operate` by a second character removes it.
- **Commit:** `feat(characters): a maimed vital location is -20 % (ML15)`
- **Shipped (Rev 4):** `574078f` on `feature/melee`, tree `cc88027`, parent `4eab7e8`; the sandbox's commit (`ecd97c3`) and a `git am` on a fresh clone of `origin` (`b263344`) gave the same tree. Choices at STOPP 0 (Adam, 2026-11-30, one at a time, each as recommended): **the term** — `wounds.VITAL_MAIMED_PENALTY = -20` beside `SEVERED_ENABLED`, its comment citing ML15 and the book's held head or torso, the sign as `OVERLOAD_PENALTY`'s; read in `physical_modifier` from one `wounds.states_of`, `MAIMED` only, on a key of `wounds.VITAL` (*severed* never lands on a vital location, `world/wounds.py:451`); *rejected:* a reader of its own in `wounds`, the constant in `characters.py`, `MAIMED` or `SEVERED`; **the tests** — `tests/test_wound_states.py`, `TestAMaimedVitalLocation(_Body)` after `TestTheWriterAnswers`, nine: none, one, two and three; a maimed arm and leg; with overload and fatigue (−70); `wounds.cure_maimed`; a *disabled* head (play never writes one, so it guards the comparison); and a survived head struck there again, its test at −20 and lost; the module 33 → 42; *rejected:* `test_encumbrance` and `test_fatigue` (their terms' own classes, no body), a new module; **found before the code:** the term in a copy, run on the 23 modules below (938 tests), failed one, `test_a_vital_major_wound_won_is_unconsciousness_and_a_clock_not_death`, whose second blow on the head the first had maimed lost at Resilience 20 − 20; there `wound_states` is removed beside `body_damage`, with a comment, and the new last test is that scene; *rejected:* rewriting its expectation, a lower die (a 3 loses to the made roll's 5); **the docstrings** — `physical_modifier`'s heading, a third term, *the three add*, the Resilience test reached on purpose, and *Returns*; the constant's comment; the test module's; `resilience_test`, `cure_maimed` and `world/treatment.py`'s read true as they are; **the mutants** — MLM5–MLM7 in `tools/mutants/ml_t3.toml` on `test_wound_states`, each with `expect`; **the ring** — the probe's 23 modules (`git grep -l -E 'physical_modifier|wound_states|apply_health_damage|wounds\.damage|cure_maimed|VITAL' -- 'tests/*.py'`), counted per module by `countTestCases()` before the run; *rejected:* the nine that read `physical_modifier` alone, which miss the door's modules; **the in-game check** — `adam` operates `mlt1`, logged in (a statue is refused); eight lines tried through `CmdPy` first. Red before green: six of the nine red against `4eab7e8`, as predicted; the none, the limb and the *disabled* head green both ways. The targeted ring — 947 OK in 1037 s, predicted 947 (938 + 9). The whole suite was not run (next at MC1's end, ML-T7: 3019 + 9 = 3028 expected, if no other task adds tests before it). MLM5 killed by 1 test, MLM6 by 2, MLM7 by 1, each exactly the predicted; baseline 42 OK. Found, not ML-T3's: `physical_modifier`'s *ten physical rolls* leave out surgery's test (`treatment.surgery`), which reads it too; `tools/mutate.py` reports a spec whose `old` does not match exactly once as `SKIPPED` with the count (read at `:233`, not run against `he_t5.toml` P1); a skill's improvement is written on `current` (`typeclasses/characters.py:1270`), where Testing Reference §32.3 says `base`. In-game (home, 2026-11-30, after `reload`): `mlt1` no statue, in Old Temple with `adam`, no states, both modifiers 0; `adam` knew Healing and had no kit in his contents, so one was spawned (100); head and chest maimed by `py` → −40; the head alone → −20; Healing `mod` 100 (base 20, value 120); `operate mlt1 head`: *"You close the last stitch in the head; the worst of it is mended."* and *Your Healing improves! (+1, now 21%)*; after it no states and 0; `mod` 0, value 21, `base` 20; the kit 100 → 90. `mlt1` read *"…finishes work on your head; it feels whole again."*, and logged out.

### Task ML-T4 — A body's name in a sentence
- **Goal:** A creature and a statue are named with their article wherever a sentence names them (MLD11).
- **Dependencies:** none.
- **Approach:** one method by the same name on `Character` and `Creature` — proposed `name_in_sentence(looker)` — giving *the rabbit*, *the stone statue of …* and a living character's display name as today; and a small wrapper, in `_Sleeper`'s form, whose `get_display_name` is that method, for a `mapping`. `haven.PVP_REFUSAL`'s name through it. `creature_wounds._tell`'s lines and `Creature.at_death`'s two take it, with a capital where the name opens the line. `hunt`'s lines are not touched. The tests that hold today's words are found with `git grep` before the lock and counted (lesson 183).
- **Testing:** the method for a creature, a statue, a stranger and a recognised character, each as two lookers read them; the seven lines' new words; PV1's line for a statue.
- **Red before green:** *You will not raise a hand against the stone statue of …*.
- **Mutations (MLM8–MLM11):** a living character given an article; a statue without; the capital lost at a line's start; the room's line formatting the key again.
- **In-game check:** `hunt` a rabbit to its death at home and read the death's line; `py` for the guard's line against `hlt8`, the statue in the Old Temple.
- **Commit:** `feat(names): a body's name in a sentence (MLD11)`

### Task ML-T5 — `stop`
- **Goal:** `stop` interrupts whatever the timed-action slot holds, with the action's own line (ML19; an addition to Timed Actions D7).
- **Dependencies:** none.
- **Approach:** `commands/melee_commands.py`, new, with `CmdStop` in the character cmdset: `refuse_if_collapsed` first, as `at_pre_move` does; an empty slot is told so; otherwise `timed_actions.interrupt(caller)`, with no reason handed in, so the record's own `interrupt_msg` and `on_interrupt` speak (T12's warning is met by each action carrying its line). A help entry. Whether `rest`'s own *You stop resting.* or the recorded line is what `stop` says of a rest is a choice at STOPP 0.
- **Testing:** a chore, a craft, a rest and a treatment each stopped with their own line; an empty slot; a collapsed body refused and its recovery left running; the treatment's note on the patient no longer believed (`wounds.treated_by`).
- **Red before green:** a chore stopped: no such command.
- **Mutations (MLM12–MLM14):** the collapse's recovery interrupted; a reason handed in that hides the action's line; the slot cleared without `interrupt`.
- **In-game check:** `work` at home, then `stop`; `rest`, then `stop`; nothing paid and nothing consumed.
- **Commit:** `feat(commands): stop interrupts the slot (ML19)`

### Task ML-T6 — The wound word
- **Goal:** A stranger's short description says *senseless*, *bleeding*, *maimed* or *wounded* (ML16, MLD10).
- **Dependencies:** none.
- **Approach:** `world/wounds.py`: a reader — proposed `lies_senseless(char)` — true on the stored record while its time has not passed or a clock is due, writing nothing. `world/sdesc.py::_wounds`: that reader, then `clocks_of`, then `states_of` with the heavier first; the four words join `STATE_WORDS`. The bare wound level is not read. BACKLOG *Others cannot tell a body lies senseless* is answered for a wound.
- **Testing:** each word and the order; a starved body with damage and none of the three shows nothing (WN5); the reader beside `unconscious` — the same answer while nobody is to be woken, and a body whose time has passed is not woken by a look; every combination of the vocabulary within `MAX_LENGTH`, with what is dropped.
- **Red before green:** a senseless body's short description.
- **Mutations (MLM15–MLM19):** `_wounds` calling `unconscious`; the clock read before the senseless body; the wound level read; *limping* for a leg; the lighter state before the heavier.
- **In-game check** *(by `py`, two characters)*: a vital Serious Wound with a lost test on one; the other's `look` at the room reads *a senseless …*; `treat` finds the body by that word.
- **Commit:** `feat(sdesc): the wound word (ML16)`

### Task ML-T7 — A fight slows the healing it falls in
- **Goal:** A body that has fought within the span a tick adds heals that span a row lower (ML20, MLD9).
- **Dependencies:** none. *No play stamps a body until ML-T13; the tests stamp with `gear.mark_combat`.*
- **Approach:** `world/healing.py::accrue`: when `gear.fought_since(char, game_seconds / settings.TIME_FACTOR)`, the seconds added are `game_seconds * own // lower`, the two intervals read from `ROWS`; the lowest row is not scaled. A helper gives the row below. The import of `gear` is tried first, and `typeclasses/durable.py`'s imports read (§3).
- **Testing:** every row's interval over the row below it gives whole seconds for one tick's span (a test of its own, as `SPEED_FACTOR` has); a stamped and an unstamped body over the same span; a stamp older than the span; a span of 0; a remainder carried from a rested tick into a strenuous one keeps its value; a creature's healing unchanged.
- **Red before green:** the stamped body beside the unstamped one.
- **Mutations (MLM20–MLM23):** the window in game seconds; the scaling turned over; the lowest row scaled; the interval changed and the seconds left alone.
- **In-game check** *(by `py`)*: `gear.mark_combat` on a hurt test character, then `healing.accrue` called with one tick's span, `db.heal_progress` printed beside an unstamped call.
- **Commit:** `feat(healing): a fight heals a row lower (ML20)`

---

## 7. Component MC2 — The body and its data

### Task ML-T8 — A creature's Evade and Combat Actions
- **Goal:** `Creature` has `evade` and `combat_actions`, None on the class, and the rabbit has 90 and 4 (ML2).
- **Dependencies:** none.
- **Approach:** two `AttributeProperty` fields with `autocreate=False`, as `con` has (CE3, CE13); the prototype's two rows with *Monsters* p. 113 in the comment. **Rabbits that already stand in a database** were made before the rows: a `py` line lists them and sets the two fields, written and tried here, for the Alpha Runbook's §7 at ML-T26. `flee_skill` is not touched (CE10).
- **Testing:** the class's None writes no row at a read; a spawned rabbit has both.
- **Red before green:** the spawned rabbit's `evade`.
- **Mutations (MLM24–MLM25):** `autocreate` left at its default; the prototype's Evade read from `flee_skill`.
- **In-game check:** `spawn` a rabbit at home and read the two fields by `py`; the listing line on the home database.
- **Commit:** `feat(creatures): evade and combat actions (ML2)`

### Task ML-T9 — The body answers for itself
- **Goal:** `Character` and `Creature` answer the same questions by the same names, and a census keeps the fight's module from asking for a class (MLD8).
- **Dependencies:** ML-T8.
- **Approach:** the readers, names proposed: `armour_at(location)`; `evade_value()` — the trait's value through `skill_base.value_of`, the field; `combat_actions_max()` — `body.combat_actions` on the characteristics and the fatigue word, the field, without the shield's one (ML-T11); `is_helpless()` — collapsed or senseless, read without waking (ML-T6's reader, or the same condition if the order of work makes that one late); a creature's `OUT` and `DYING`; `physical_modifier()` answering 0 on `Creature`; and `note_fought()` and the improvement's call, which do their work on `Character` and nothing on `Creature`. A creature without `evade` or `combat_actions` does not defend (ML2): its pool is 0. `world/melee.py` is made here, with its docstring and the census test in `tests/test_melee_census.py`: no `isinstance`, `inherits_from` or `is_typeclass` in the module or `commands/melee_commands.py`.
- **Testing:** each reader on both kinds of body; a creature without the fields; the census, with a line planted to show it fails.
- **Red before green:** the census against a planted `isinstance`.
- **Mutations (MLM26–MLM30):** a creature's armour read at a location; `is_helpless` waking the body; a standing creature at 0 read as helpless; a creature without `combat_actions` given a pool; `note_fought` stamping a creature.
- **In-game check** *(by `py`)*: the readers printed for `adam` and for a rabbit, before and after a blow through the door that leaves it `OUT`.
- **Commit:** `feat(melee): a body's readers, and a census (MLD8)`

### Task ML-T10 — What is fought with
- **Goal:** One function answers the style, the main weapon and the second hand for what a body holds, and `sheet` and `skills` have room for a style's name (MLD6).
- **Dependencies:** none.
- **Approach:** `world/melee.py`, proposed `fighting_with(char)`: a small record of the style key or None for Unarmed, the main item, the second item, and what is held outside the style. The rules are MLD6's, each a line. It makes no trait: the caller that rolls calls `skill_base.ensure_style`. In `commands/character_commands.py` the name's field is as wide as the longest name among the skills shown and `combat_styles.STYLES`; BACKLOG *`sheet` and `skills` give a skill's name 14 characters* is closed.
- **Testing:** a club; a club and a shield; a quarterstaff; a knife and a shield (no second, the shield named as outside); a shield alone, with one style trained above the others and with none; a broken club and a knife in the left hand; empty hands; a useless right arm; a row in `sheet` for *Spear and Shield* in line with Athletics'.
- **Red before green:** the knife and the shield.
- **Mutations (MLM31–MLM35):** the left hand before the right; a shield taken as the main weapon beside a club; a broken weapon chosen; the second hand counted for a type the style does not name; a ranged style matched.
- **In-game check** *(by `py`)*: the function printed for `adam` holding a club, then a club and a target shield, then nothing.
- **Commit:** `feat(melee): the style for what is held (MLD6)`

### Task ML-T11 — The pool
- **Goal:** A body's Combat Actions are a count and a stamp in `ndb`, refilled one a beat at the read, with the shield's one more (CT4, ML8 (3), ML11).
- **Dependencies:** ML-T9, ML-T10.
- **Approach:** `world/melee.py`: `ROUND_SECONDS = 5`; `beat_seconds(body)` — the round over the pool's size; `pool_size(body)` — the body's own and one more when `fighting_with` gives a second hand; `actions_left(body)` — the stored count plus the whole beats since the stamp, never above the size, written back at the read; `spend(body)`; `forfeit(body, count)` for *Lose Balance* and *Stunned* (MLD7). No timer. A body with no record has a full pool. The clock is the server's runtime, as the wound clocks' is (HL11), read through one function the tests patch.
- **Testing:** the count after a part of a beat, one beat and many; the ceiling; a spend at 0 refused; a shield taken up and put down between two reads changes the size at the second (ML6); a forfeit below 0 stops at 0; a creature without the field has 0.
- **Red before green:** a pool spent and read one beat later.
- **Mutations (MLM36–MLM40):** the refill above the size; the stamp not moved at a read; the shield's one given without the style's second; the whole pool refilled at a read; a forfeit that goes below 0.
- **In-game check** *(by `py`)*: the pool spent to 0 on `adam`, read at once and after three seconds.
- **Commit:** `feat(melee): the Combat Action pool (CT4, ML11)`

### Task ML-T12 — The blow's modifiers
- **Goal:** One function sums the situational rows that apply to a blow, and says when a blow is an automatic critical (ML10, ML13).
- **Dependencies:** ML-T9, ML-T10.
- **Approach:** `world/melee.py`, proposed `modifiers(attacker, defender, weapon)` giving the attacker's sum, the defender's sum and whether the target is helpless: `physical_modifier()` of each; −5 a point of STR and of DEX under the weapon's row, on the attack and on a parry with that item; +20 for a surprised target, read from HB3's stamp, which ML-T24 writes — until then the row reads a stamp nobody sets, and says so; *helpless*, which makes no roll (HB1). Each row is a line in one table, so DR adds *prone* as a row (OQ-ML1).
- **Testing:** each row alone and together; a creature's 0; a weapon with no minimum; a body one point and three points under.
- **Red before green:** three points under STR.
- **Mutations (MLM41–MLM44):** the minimum's penalty on the defender; one −5 however far under; *helpless* returned as +20; the surprise read from the attacker.
- **In-game check** *(by `py`)*: the function printed for `adam` with a club against a rabbit, then with a quarterstaff if under its DEX.
- **Commit:** `feat(melee): a blow's situational modifiers (ML10, ML13)`

---

## 8. Component MC3 — The thin fight

### Task ML-T13 — The exchange
- **Goal:** One synchronous function resolves one blow between two bodies and answers what happened (ML1, ML6, ML13, ML18, ML20, MLD3, MLD8).
- **Dependencies:** ML-T2, ML-T9–ML-T12.
- **Approach:** `world/melee.py`, proposed `exchange(attacker, defender)`, returning a plain record the lines are written from and writing its outcome before it starts anything that can start another exchange (ML6). In order: what each fights with (ML-T10) and the modifiers (ML-T12); the attacker's Combat Action spent; **the defence chosen before the die** — in this task: none when the pool is empty or the body helpless, Evade for a body with nothing usable to parry with, a parry otherwise, each spending one; ML-T17 replaces this choice with ML12's. The rolls: a helpless target is a critical with no roll; against Evade `opposed_check`; against a parry or no defence `skill_check` and `compare_levels`, an undefended target a failure (MLD3). On a hit: the weapon's damage and the Damage Modifier, the parry's part by the two sizes (all, half or none), the location by `wounds.location_for`, the body's armour there, and the door with `source` and `made`; a blow the armour stops whole does not call the door. **Uses** (ML13): the attacker's weapon on a hit or a parried blow, the parrying item on a parry made; `gear.wear_weapon`. Both bodies stamped through ML-T9's method. **Improvement** (ML20): the style or Unarmed on the attack roll, the style on a parry, `evade` on an Evade, Resilience in the wound module's test — `wounds.resilience_test` gains its call here (WN8) — and none for a blow with no die. `improvable_skills` gains `evade`, `unarmed`, `resilience` and the styles; `ROLL_SITES` gains the module's rows. **Left for MC4, and named in the docstring:** manoeuvres (ML-T18), a fumble's table (ML-T20), *Stunned* and the wound's 1D3 (ML-T23). ML6's census (1) is written here: no `yield`, `repeat` or `TICKER_HANDLER` in the two modules.
- **Testing:** with the dice patched: a miss against Evade; a win against Evade at the same level and a level over; a hit against no defence; a parry of equal size, one under and two under; a critical against a helpless target with no roll and no improvement; armour that stops the blow whole; a blow that kills; the three uses and the miss that wears nothing; the stamps; Unarmed for 1D3; each improvement call and the 30-second gate; a character struck by `py`'s route, with *Glancing Blow* in the answer.
- **Red before green:** a hit on a rabbit with its Evade at 0: no such function.
- **Mutations (MLM45–MLM54):** the attack rolled again for the other branch; the over-100 excess on the parry; a parry one size under stopping all; armour taken off after the door; the door called for 0; a miss wearing the weapon; the parrying item not worn; a helpless critical teaching; the defender's Combat Action not spent; the location left to the door's `RANDOM`.
- **In-game check** *(by `py`)*: a test rabbit with `evade` set to 0; the function called once from `adam` with a club; the record printed, the rabbit's `look` line read, the club's condition one lower.
- **Commit:** `feat(melee): the exchange (ML1, ML13, ML18)`

### Task ML-T14 — `attack`, the beat and how it ends
- **Goal:** `attack <target>` begins a fight that strikes every beat until it ends (CT1–CT3, CT6, CT7, ML3, ML8, ML19, MLD2, MLD7).
- **Dependencies:** ML-T13.
- **Approach:** `world/melee.py`: the record and `intent_of`; `attackers_of`; `opening_wait(body)` — `ROUND_SECONDS × (30 − (1D10 + Strike Rank)) / 30`, never under half a second, the top and the floor constants, and never before `melee_hold_until`; `begin(attacker, target)` — `timed_actions.start` with the key, the label and the interrupt's two lines, then the record, the stamp and the room's line; `_beat(char, marker)`, module level — `is_current`, the record, then everything read again: the target's `pk` and room (TR2), the guard (MLD2), the attacker's own bars (HB2, the senseless body, ML14's clock once ML-T23 gives its reader), the hold; then `exchange`, and the next `delay` at `beat_seconds`. An end clears the slot with `claim` before any line. `commands/melee_commands.py::CmdAttack`: MLD2's order, with the search by `caller.search` over the room's contents until ML-T16 gives the helper; `attack` on the same target changes nothing and says so. A reload ends every fight (CT7); a broken weapon does not (ML13). **The lines here are plain and few** — begun, ended and why; ML-T15 writes the exchange's. ML6's census (2): `web/` does not import the module.
- **Testing:** `world.melee.delay` patched and the beat called directly (§3): the wait for Strike Rank 11, 4 and −4 at the die's two ends, and the floor; a target dead, gone, deleted; a haven set under a fight; the attacker collapsed, knocked out, logged out; a stale marker; a hold in the future; the slot's exclusions — `rest` and `work` refused while attacking, and `attack` refused while resting; a walk interrupts with the fight's line; a refusal at each of MLD2's steps stamps nothing and rolls nothing; a senseless rabbit is struck on (HB1).
- **Red before green:** `attack` in the Old Temple leaves no `fought_at`.
- **Mutations (MLM55–MLM63):** the slot taken before the guard; the stamp before the slot; the Initiative rolled again at each beat; the wait without its floor; the beat not re-reading the room; the guard asked at the start alone; the next `delay` set after a fight has ended; `interrupt` and `start` in the beat; the beat striking a target in another room.
- **In-game check:** at home, a spawned rabbit with `evade` lowered by `py`: `attack rabbit`, the blows fall at the pace of `adam`'s Combat Actions, the rabbit dies and the fight ends; `attack` again and walk out; `attack` in the Old Temple.
- **Commit:** `feat(melee): attack, the beat and its ends (CT1-CT7, ML3, ML19)`

### Task ML-T15 — What is said
- **Goal:** The two in an exchange read one line for it, the room reads what changes something, and no line names a body by its key (ML5, TR3, TR4, MLD11).
- **Dependencies:** ML-T4, ML-T14.
- **Approach:** the lines as data in `world/melee.py`, chosen by the exchange's record: for the two, attack, defence and outcome in one sentence — a miss, a dodge, a parry whole and by half, a blow the armour stops, a blow that hurts, one that wounds; for the room, a fight begun, a blow that hurts, and an end, the fall and the death being the body's own lines (ML18). No number in any (Tone Guide §7): the hurt in words, a creature's by CE12's key. Every line through `$You()` with `mapping={"attacker": …, "defender": …}` and ML-T4's wrapper. The census (TR4): no f-string or `format` in the two modules takes `.key` or `.name`. The wording is taken at STOPP 0 against the Tone Guide, with the count of lines per minute a bystander and a fighter read at 2, 3 and 4 Combat Actions.
- **Testing:** each outcome's three texts, as two characters and a bystander read them, one of whom has recognised the attacker; the room silent at a miss, a parry and a dodge; a statue's and a creature's article; the census.
- **Red before green:** the bystander at a miss.
- **Mutations (MLM64–MLM67):** the room told of a miss; the character's key as the mapping's key; two lines for one exchange; a number in a line.
- **In-game check:** the fight of ML-T14 again with a second character in the room: what each of the two screens showed, pasted whole.
- **Commit:** `feat(melee): the exchange's lines (ML5, TR3)`

### Task ML-T16 — Another body in the room
- **Goal:** `attack`, `treat` and `operate` find their target through one helper that leaves the caller out and reads the room, and a change of target keeps the beat (ML8, ML17, MLD7, MLD11).
- **Dependencies:** ML-T14.
- **Approach:** one helper — proposed `world/melee.py::find_other(caller, text, allow_self=False)`, or a module of its own if `commands/healing_commands.py` importing the fight's module reads wrongly at STOPP 0: `me` and `self` answered first (§3: Evennia would look for something named *me*), the caller's own line for `attack`, the caller for `treat`; then `caller.search` over the room's contents without the caller; then the room, which a staff `#dbref` must not get past (BACKLOG *A staff `#dbref` begins a treatment across rooms*; whether a `#dbref` is narrowed by the candidates is read in the manager here). `CmdTreat` and `CmdOperate` call it where they call `caller.search`. In `CmdAttack`: a target while a fight runs goes through the helper and the guard and then writes the record's target, with a line to the attacker and the room; the pending call is not touched.
- **Testing:** two strangers who share a word with the caller: `treat youth` finds the other; `treat me`; `attack me`; `operate` on oneself still refused by its own rule; a `#dbref` in another room refused at the start by all three; a change of target between two beats — the next beat strikes the new target at the old time and rolls no Initiative; a change refused by the guard leaves the old fight.
- **Red before green:** `treat youth` from a youth.
- **Mutations (MLM68–MLM72):** the caller left among the candidates; `me` sent to the search; the room read at the end alone; the Initiative rolled at a change; the record's marker replaced at a change.
- **In-game check:** two rabbits at home, `attack rabbit`, then `attack 2-rabbit` between two blows; with a second character, `treat` by a shared word.
- **Commit:** `feat(melee): one helper for another body, and a change of target (ML8, ML17)`

---

## 9. Component MC4 — The layers

### Task ML-T17 — Defence chooses for itself
- **Goal:** A body parries with the largest usable item its style covers, Evades when that would stop nothing, and attacks under its setting (CT5, ML12).
- **Dependencies:** ML-T13, ML-T14.
- **Approach:** in the exchange, ML-T13's choice replaced: no pool or helpless, none; the largest usable item of the style, by its row's size; Evade when that item is two sizes or more under the attacking weapon or the hands hold nothing usable; a parry that stops half is a parry. **Evade's price:** the defender's `melee_hold_until` moved a beat on (MLD7). **The setting:** a reader for `db`'s word, *guarded* when missing; the beat attacks under *guarded* only when a Combat Action is left after it, and under *aggressive* whenever one is there; a beat that does not attack sets its next call and says nothing. The setting's command is ML-T19; until then it is set by `py`.
- **Testing:** a shield against a club, a knife against a quarterstaff, empty hands; a creature never parries (ML1); the hold after an Evade, won or lost; *guarded* at 2 Combat Actions against a passive target strikes every beat; *guarded* with one spent on a parry misses a beat; *aggressive* strikes at 1; a player's defence by tests alone, and the docstring says so.
- **Red before green:** a knife's parry against a quarterstaff: a parry today.
- **Mutations (MLM73–MLM78):** the smallest item chosen; a half-stopping parry turned to Evade; no hold after a won Evade; the hold on the attacker; *aggressive* when the word is missing; *guarded* attacking at exactly one.
- **In-game check** *(by `py`)*: `exchange` called from one test character on another with `haven.PVP_ENABLED` patched for the call, each defence once; the fight against a rabbit unchanged in pace.
- **Commit:** `feat(melee): the automatic defence, guarded and Evade's price (ML12)`

### Task ML-T18 — The manoeuvres
- **Goal:** A level won becomes a manoeuvre from the winner's standing list, applied before the damage (CM1, ML4, MLD4, MLD5).
- **Dependencies:** ML-T17.
- **Approach:** `world/melee.py`: the five as rows of data — side, critical only, stacks, what the weapon must be (the row's `impale` key for *Impale*), a function that says whether it would change this blow, and one that applies it. The selection is MLD4's, once per level, over the default order until ML-T19 gives a body its own. *Bypass Parry*: the parrying item a size less, a step each. *Enhance Parry*: a size more. *Maximise Damage*: one die at its top, each die once. *Impale*: the damage rolled twice, the higher; nothing stays in the wound. *Bypass Armour*: the armour not taken off, allowed when the target carries any (MLD5). The exchange's record says which were applied, and ML-T15's lines gain what they need. The rows' other keys, `stun_location` and `bleed`, are read by nothing, and the docstring says so.
- **Testing:** each manoeuvre's arithmetic with the dice patched; one, two and three levels; a critical with one level; a club's second *Maximise Damage* moving on; a level with nothing allowed lost with no line; a defender's *Enhance Parry* from a parry a level over; an Evade won at the same level gives none (MLD3).
- **Red before green:** a critical with a spear against no defence: plain damage.
- **Mutations (MLM79–MLM85):** *Maximise Damage* without a critical; a manoeuvre taken twice that does not stack; the list read from where the last level stopped; *Bypass Armour* decided after the location; *Impale* for a club; the manoeuvre applied after the door; the defender's list read for the attacker.
- **In-game check** *(by `py`)*: `skill_check` patched to a critical for one call of `exchange` with a spear on a test rabbit, the record printed.
- **Commit:** `feat(melee): the first five manoeuvres (ML4, MLD4)`

### Task ML-T19 — `tactics`
- **Goal:** A player sees and sets the setting and the two lists (MLD5).
- **Dependencies:** ML-T17, ML-T18.
- **Approach:** `CmdTactics` in `commands/melee_commands.py`, with MLD5's five forms; the readers ML-T17 and ML-T18 call now read `db`. A list is stored as the names the player gave; the full order is worked out at the read, so a manoeuvre added later falls in by the default. How a name is matched — the whole name, its last word, a prefix — is a choice at STOPP 0. A help entry, which says in a sentence what *guarded* costs and saves.
- **Testing:** each form; a name not known; a manoeuvre of the other list; the same name twice; a list set, then a row added to the data by a patch; a collapsed body may set it; a change between two beats holds at the next.
- **Red before green:** `tactics aggressive` then the beat at one Combat Action.
- **Mutations (MLM86–MLM88):** the manoeuvres not named dropped; the setting stored in `ndb`; an unknown word stored.
- **In-game check:** `tactics`, `tactics attack impale`, `tactics` again; `tactics aggressive` during a fight with a rabbit.
- **Commit:** `feat(commands): tactics (MLD5)`

### Task ML-T20 — The fumble table, and what a fumble costs in time
- **Goal:** A fumbled attack, parry or Evade rolls the book's table, and *Falter*, *Lose Balance*, *Unlucky* and *Doomed* are carried out (ML9).
- **Dependencies:** ML-T17.
- **Approach:** the table as data, twenty rows as printed, each with a function that says whether it can apply to this body now and one that carries it out, None for a row not built: *Stumble* (OQ-ML1), and until the next two tasks the weapon rows, *Lose Armour* and *Hit Ally*. The roller rolls again while the row cannot apply or is not built; *Unlucky* rolls twice and *Doomed* three times, 19 and 20 rolled again. *Falter*: the hold a beat on. *Lose Balance*: 1D3 from the pool (MLD7). A creature's fumble rolls nothing (ML9). One line to the two for each row; the room is told only of what changes something (ML5).
- **Testing:** the table against the book, row for row; the re-roll for *Stumble*; *Unlucky* and *Doomed* with patched dice, a 19 inside them rolled again; *Falter* leaves defence; *Lose Balance* takes defence with it; a creature's fumble; a defender's fumble.
- **Red before green:** a fumbled attack: a failure and nothing more.
- **Mutations (MLM89–MLM94):** a row not built carried out as nothing and not rolled again; *Falter* taken from the pool; *Lose Balance* a fixed 1; *Doomed* rolling twice; a 20 inside *Unlucky* carried out; a creature rolling the table.
- **In-game check** *(by `py`)*: `skill_check` patched to a fumble for one call and the table's die to 2, then to 8; the hold and the pool printed.
- **Commit:** `feat(melee): the fumble table (ML9)`

### Task ML-T21 — What a fumble does to gear
- **Goal:** *Damage Weapon*, *Drop Weapon* and *Lose Armour* are carried out (ML9, MLD1).
- **Dependencies:** ML-T20.
- **Approach:** *Damage Weapon*: the item that fumbled takes damage through `gear.damage_weapon` — the opponent's parrying item's damage when there was a parry, its own otherwise; the book has it ignore the item's Armour Points, and whether `damage_weapon`'s floor at `ap` is passed with the points added or the door gains a keyword is a choice at STOPP 0. *Drop Weapon*: the item that fumbled moves to the room with `move_to(room, quiet=True)` and a line to the room; a shield, and a body with nothing in the hand that fumbled, cannot apply. With no room the row cannot apply. *Lose Armour*: a location rolled, and again while no piece covers it; the piece is taken off and stays with its bearer; a body wearing no armour cannot apply. How a garment is taken off without the command's lines is read in the clothing contrib here (§3).
- **Testing:** each row; the hand empty after a drop with no write to `db.hands` by this module; the item in the room and takable by another; a dropped item above the bearer's ceiling plays no part (it only leaves); a shield's fumbled parry rolls again; a piece covering three locations comes off whole; a broken weapon from *Damage Weapon* and the next blow Unarmed with its line (ML19).
- **Red before green:** a table die of 5 leaves the club in the hand.
- **Mutations (MLM95–MLM99):** the drop left with the bearer; a shield dropped; `db.hands` written here; *Lose Armour* dropping the piece to the room; *Damage Weapon* on the opponent's item.
- **In-game check** *(by `py`)*: the fumble and the die patched to 5 for one call against a rabbit: the club lies in the room, `get club`, `wield club`, the fight goes on.
- **Commit:** `feat(melee): a fumble's weapon and armour (ML9, MLD1)`

### Task ML-T22 — *Hit Ally*
- **Goal:** A fumble's *Hit Ally* is a blow on oneself while PV1 stands (ML9).
- **Dependencies:** ML-T21.
- **Approach:** the row asks the guard's own constant through one reader in `world/haven.py` whether player against player is open; while it is not, the blow lands on the fumbler: normal rolled damage, a location, the body's armour there, the door with no `made` — a fumble is no successful roll, so no Resilience test (OQ-WN1) — and the body's own lines. A line of its own to the fumbler and one to the room, since it changes something. The day PV1 opens, the row needs its ally; that is said in the row and in BACKLOG at the close-out. **This is the first thing in ML that wounds a player in play;** the task's protocol ends with `treat`.
- **Testing:** the damage and the door's arguments; armour that stops it; a blow that would kill does (the door decides); *Glancing Blow* asked as for any blow; no improvement.
- **Red before green:** a table die of 17: nothing.
- **Mutations (MLM100–MLM102):** a `made` handed to the door; the armour not read; the blow on the target.
- **In-game check** *(by `py`)*: the fumble and the die patched to 17 on `adam` with a club: a wound in `status`, then `treat me`.
- **Commit:** `feat(melee): a fumble's blow on oneself (ML9)`

### Task ML-T23 — What a wound does to a fight
- **Goal:** A creature's *Stunned* costs it 1D3 Combat Actions, a Serious Wound puts a character's next blow off 1D3 beats, and a body whose clock runs may not attack, hunt, work or craft (ML14, ML18).
- **Dependencies:** ML-T2, ML-T17.
- **Approach:** in the exchange, after the door: `STUNNED` among the answer's `effects` forfeits 1D3 from the target's pool; a wound at `SERIOUS` among the answer's `wounds` moves the target's hold 1D3 beats on, defence untouched; the other keys are read by nothing. **The ban:** one reader in `world/wounds.py` — a conscious body with any clock — and one refusal with its line, called by `attack`, by the beat (an attack under way ends, with its line), by `hunt`, and by `work` and `craft` before each asks for the slot; `treat`, the walk and speech are not touched (HL8). Closes OQ-HL3 in code. **`hunt` gains `refuse_if_collapsed` in the same place:** HB2 names `attack` and `hunt`, and `hunt` is an instant command that a collapsed or senseless body can still give today (`git grep -n 'refuse_if_collapsed(' -- commands` at `bb418a1` gives `eat`, `drink`, `empty`, `wield` and `unwield` alone; BACKLOG *A collapsed body's instant commands*).
- **Testing:** each effect; a row without *Stunned*; a Major Wound's clock ends a fight at the next beat; each of the four commands refused and `treat me` allowed; a collapsed body's `hunt` refused with the recovery left running; the clock stopped, the ban gone and the maimed location's own rule in its place (ML15, GR22).
- **Red before green:** `work` with a running clock.
- **Mutations (MLM103–MLM108):** *Stunned* on the attacker; the 1D3 from the pool for a character; the ban read from the state and not the clock; `treat` banned; the walk banned; a fixed 1 for the 1D3.
- **In-game check** *(by `py`, on a character made for it)*: a limb's Major Wound; `work`, `hunt` and `attack` refused, `treat me` begun.
- **Commit:** `feat(melee): Stunned, the wound's beats and what a clock forbids (ML14, ML18)`

### Task ML-T24 — Leaving under attack, and being caught at a chore
- **Goal:** Whoever leaves a room under attack takes one free exchange from every attacker with a Combat Action, and whoever is attacked at a chore is surprised (SR3, HB3, CT6, ML19).
- **Dependencies:** ML-T14, ML-T17.
- **Approach:** `Character.at_pre_move`, for a traverse, after the collapse's refusal and before the interrupt: each of `melee.attackers_of(self)` with a Combat Action has one `exchange`, which spends it and does not move that attacker's next call; if the one who leaves is then dead, senseless or collapsed, the move is called off. An exchange that begins against a body whose slot holds anything but an attack writes HB3's stamp on it — `ndb`, a round long, expiring by being read — under which that body only defends and its attacker has +20 (ML-T12's row), and interrupts the slot (CT6). **No play reaches either before DR;** both are shown by `py` between two test characters. Each attacker's exchange writes its outcome before the next begins (ML6).
- **Testing:** two attackers, one with an empty pool; the leaver killed by the first — the second does not strike and the move is refused; a creature that leaves (`move_to` by `py`) is struck too; a `teleport` takes no free attack; the stamp set, read and expired; a chore interrupted with its own line; a body attacked while attacking is not surprised.
- **Red before green:** a walk out from under an attack: no exchange.
- **Mutations (MLM109–MLM113):** the free attack moving the attacker's next beat; one costing no Combat Action; the move allowed for a senseless body; the stamp never expiring; the surprise for a body that was attacking.
- **In-game check** *(by `py`, two test characters, `PVP_ENABLED` patched for the session and restored)*: one attacks, the other walks out; one works, the other attacks.
- **Commit:** `feat(melee): the free attack and the surprise (SR3, HB3)`

### Task ML-T25 — A fighter in `look`
- **Goal:** `look` at a character who is attacking shows one line saying whom (ML16, MLD10).
- **Dependencies:** ML-T14.
- **Approach:** `Character.get_display_desc`: after the held line, *X is attacking Y.* from `melee.intent_of`, Y through ML-T4's method as the looker reads it. Nothing stored; a statue never reaches the method. BACKLOG *What a looker reads of a dressed and armed body* is not taken: its four points are one sentence's composition, and this adds a third line in the form of the second; the entry is annotated.
- **Testing:** the line for a stranger and a recognised character; none for a body with a stale record; none for a defender.
- **Red before green:** `look` at an attacker.
- **Mutations (MLM114–MLM115):** the line read from the bare `ndb` record; the target's key formatted.
- **In-game check:** a second character looks at `adam` during a fight with a rabbit, and after it.
- **Commit:** `feat(characters): a fighter shows in look (ML16)`

---

## 10. Component MC5 — Close-out

### Task ML-T26 — Protocol, suite and merge
- **Goal:** The slice is run whole in play, the whole suite is green, and `feature/melee` is merged.
- **Dependencies:** ML-T25.
- **Approach:** one protocol at home with two characters and a test rabbit whose Evade is lowered by `py`: a fight seen by both, a change of target, `stop`, a walk, a haven, a senseless rabbit struck dead, a dropped club, a blow on oneself and `treat`; and one hunt of an untouched rabbit, for the pace and the volume of text as they are (OQ-ML4). The whole suite at home with `ForkTestRunner` and `--parallel auto`, the count taken from the runner; `node --test tests/js/*.js`. **The Alpha Runbook's §7 gains** the line that gives standing rabbits their two fields (ML-T8). The merge is a merge commit by PR, its tree predicted with `git merge-tree`. Whether it is tagged, with BACKLOG *When the closed alpha opens*, is OQ-ML7.
- **Commit:** the merge, and `docs: the runbook's lines for close combat` on `main`.

### Task ML-T27 — Documentation
- **Goal:** The documents say what was built.
- **Approach:** two commits, as HL-T14 was. **(a) The designs:** this document's text follows what was built, each departure beside the words it changes; the Combat Design (the locks' notes, §5, §6's anchors dated, §7); the slice map; the dated notes that waited for this — Healing §13 (OQ-HL10), Body (OQ-BD5), Creatures (OQ-CE2, OQ-CE3), Timed Actions (D7, `stop`), Skill Check Forms (OQ-SC2), Gear (OQ-GR3), Haven (OQ-HV3). **(b) The references and registers:** the System Map; the Testing Reference (a section for close combat: the patched `delay`, the test rabbit, the protocols); the Evennia Reference (the single thread and the admin's edge, ML6; `get_search_direct_match` and the candidates, §3; the handoff's facts); `AGENTS.md` §3.4's creature template with `evade` and `combat_actions` (ML21); the Source/Sink ledger (a weapon's wear now has a caller); BACKLOG; the roadmap; the lessons, from 566, with the candidates the handoffs carry.

---

## 11. Open questions (each with what closes it)

- **OQ-ML5 — Where the helper for another body lives** (ML-T16): `world/melee.py`, read by HL's commands, or a module of its own. **Closes at:** ML-T16's STOPP 0.
- **OQ-ML6 — How *Damage Weapon* ignores the item's Armour Points** (ML-T21): `gear.damage_weapon` floors at `ap` today. **Closes at:** ML-T21's STOPP 0.
- **OQ-ML7 — Whether ML's merge is tagged for the alpha** (ML21's cost: a combat system with a rabbit to use it on). **Closes at:** ML-T26, with BACKLOG *When the closed alpha opens*.
- **OQ-ML8 — What `stop` says of a rest** (ML-T5): the recorded *You get up, interrupting your rest.* or `rest`'s own *You stop resting.* **Closes at:** ML-T5's STOPP 0.
- **OQ-ML9 — How a manoeuvre's name is typed** (ML-T19). **Closes at:** ML-T19's STOPP 0.
- **Carried, not ML's:** OQ-ML1 (prone and *Knockback*, DR's design), OQ-ML2 (a substituted weapon), OQ-ML4 (the text's second dial), OQ-CE3 (DR).

---

## 12. Consequences worth reading twice

1. **Until DR a player's defence has no caller in play.** ML-T17, ML-T24, half of ML-T18 and the character's half of ML-T23 are held by tests and by `py` with `PVP_ENABLED` patched. A fault in them is found by DR's first wolf.
2. **A dropped weapon can be taken by whoever stands there** (MLD1). It is the book's price and PV4's rule; it is also the first time play puts a player's crafted item on the floor without the player choosing to.
3. **A knife and a shield do nothing together** (MLD6), and a new character's first weapon is the stone knife. The line at the fight's start says so; the style row is content, in BACKLOG.
4. **Every creature's line changes its first word** (ML-T4): *The rabbit sags onto its side*. Tests that hold the old words change with it, in CE's and HV's files.
5. **`stop` gives crafting, work and rest an interrupt they never had** (ML19), and `work` and `craft` a refusal they never had (ML-T23). Nothing is consumed before a timed action's callback (D7), so a stopped craft costs the wait.
6. **A fight's stamp reaches two older systems the day ML-T13 lands:** the garments' wear (GR20) and healing (ML-T7). Both read the same Attribute; neither has been seen in play with it.
7. **The rabbit dodges seventeen blows in eighteen** (ML2). The slice's own play is thin by design, and the alpha's players will say so before DR; OQ-ML7 is where that is weighed.

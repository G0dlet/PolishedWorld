"""
world/fight.py
==============
Close combat (Combat Design §4.16, ML1-ML21; the Close Combat
Decomposition, slice ML). Born at ML-T9 with no code: the questions the
fight asks a body are answered by the body itself. Its first reader,
`fighting_with`, came with ML-T10; the exchange with ML-T13a, what it
teaches with ML-T13b, the beat with ML-T14a, what is said of a blow
with ML-T15, the automatic defence with ML-T17, the manoeuvres with
ML-T18, the lists a player orders with ML-T19 and the fumble table with
ML-T20.

WHAT A BODY ANSWERS (MLD8)
--------------------------
`Character` and `Creature` carry the same readers by the same names, as
CE9 gave them `apply_health_damage`:

    armour_at(location)   -> int, the Armour Points at one Hit Location
    evade_value()         -> Evade %, or None for a body that does not defend
    strike_rank_value()   -> Strike Rank, or None: no opening (DR-T10)
    combat_actions_max()  -> the body's own pool, without a shield's one
    is_helpless()         -> asleep, collapsed or senseless, read without waking
    physical_modifier()   -> the roll's physical penalty; 0 for a creature
    athletics_value()     -> Athletics %, or None: no *Knockback* (DR-T21)
    size_value()          -> SIZ, read for *Knockback* (DR-T21)
    note_fought()         -> the stamp (ML13); nothing on a creature
    at_fight_changed()    -> `fight_holds` may answer otherwise: a
                             character pushes its panel, a creature does
                             nothing (Character Panel CLD5; CL-T8)
    attempt_skill_improvement(skill_key, outcome, meaningful=True)
                          -> the improvement's gate; None on a creature
    rolls_fumble_table()  -> True: a fumble rolls a table (ML9; DR8 (4))
    fumble_table()        -> which table: CLOSE, NATURAL on a creature
                             (DR-T25)
    shooting_with()       -> what is shot with; None on a creature
                             (PJ-T8, below)

`attackers_of` asks one of the slot's readers, `may_hold_slot()`
(world/timed_actions.py; DR2), in place of `has_account`. The census
holds the fight's two modules and the slot's free of `has_account`.

This module never asks for the class. A census,
tests/test_fight_census.py, holds it and commands/fight_commands.py free
of `isinstance`, `inherits_from` and `is_typeclass`: the fourth guard
beside ML6's three, of which ML-T13a writes the first there.

WHAT IS FOUGHT WITH (MLD6, ML11, ML13)
--------------------------------------
    fighting_with(body)   -> FightingWith(style, main, second, outside)
    from_hands(body)      -> the same, read from what `body` holds

`fighting_with` asks the body, `body.fighting_with()` (MLD8; Dangerous
Rooms DRD5 (1), DR-T9). A character answers `from_hands(self)`; a creature
answers the row of its highest skill (Combat Design DR8 (2)), as below.

`from_hands` answers the style, the main weapon and the second hand, from
`gear.held` alone, so a useless arm is already an empty hand (GR22). An
item's kind is its weapon row (`gear.weapon`), never its class. The rules,
in the order they are read:

1. An item held in both hands (a two-handed row) is one item.
2. The main weapon is the first item, right hand before left, that is
   usable and has a row in `combat_styles.STYLES` with its type and hand
   among the styles that are not ranged. No row's main type is a shield
   (a style *Shield* was rejected by MLD6), so a shield is never the main
   weapon beside a weapon: the table says it, not a line here. A bow or a
   sling is never the main weapon: the book gives it no close-combat use
   (core p. 140), so it is held outside the style.
3. The second hand counts only when the style names a `second` type and
   the other item is of that type and usable (ML11).
4. With no main weapon, a usable shield is the main item, right before
   left, and the style is the best by `skill_base.value_of` of those that
   name a shield as `second`, ties in the table's order, so *Knife*, the
   first row, for a body that has trained none; a value of None lowest. It
   has no second hand: another shield is held outside.
5. Nothing usable: style None, which is Unarmed (ML13).
6. `outside` is everything else held, right before left: a broken weapon,
   a torch, a knife beside a club. What to tell the player of it is
   the caller's (ML-T14).

A creature answers `FightingWith(None, row, None, ())`: `row` the natural
weapon of its highest skill, ties to the first in its prototype's order,
made by `gear.natural_weapon` -- a weapon row with no item (OQ-DR8), which
`gear` answers for as its own row, usable, and worn by nothing. With no
row `main` is None: a species with no natural weapon cannot attack (DR8
(2)), which the exchange reads. No trait is made here: the caller that
rolls calls `skill_base.ensure_style`.

WHAT IS SHOT WITH (PJD11 (3), PJ10 (5))
---------------------------------------
    shooting_with(body)        -> ShootingWith(style, launcher, projectile)
                                  or None
    launcher_from_hands(body)  -> the same, read from what `body` holds

A shot asks what a body shoots with apart from what it fights with, so
`from_hands` and `fighting_with` answer as they did: a launcher stays
outside the close style there (rule 2 above). `shooting_with` asks the
body, `body.shooting_with()`, by the same name on both (MLD8). A character
answers `launcher_from_hands(self)`; a creature answers None, a creature
never shooting (PJ10 (5)).

`launcher_from_hands` reads `gear.held` alone, so a useless arm is an
empty hand (GR22). The launcher is the first item, right hand before
left, that is usable and whose row has a style in `combat_styles.STYLES`
with its type and hand among the ranged ones: a broken sling is passed
over, a whole one in the other hand taken, and a shield is never a
launcher. `style` is that style's key; `projectile` is the first item of
the launcher's kind the body carries itself (`gear.carried_of_kind`), or
None -- none carried, or a kind no item is of, which the caller tells
apart by `gear.any_of_kind` (PJD8 (3)). No usable launcher: None. No
trait is made here, as for `from_hands`.

THE POOL (CT4, ML8 (3), ML11, MLD7)
-----------------------------------
    ROUND_SECONDS          CT2's dial, 5 to start (core p. 125)
    pool_size(body)        -> combat_actions_max(), one more for a second hand
    beat_seconds(body)     -> the round over the size; None for no pool
    actions_left(body)     -> the count now
    spend(body)            -> True, or False when none is left
    forfeit(body, count)   -> Lose Balance, Stunned; never below 0

A body's Combat Actions are `ndb.melee_pool`, a tuple `(count, stamp)`. A
full pool has no record, so a body nothing has touched is full and a full
pool never carries an old stamp. The read refills the whole beats since the
stamp and moves the stamp by them, so the part of a beat is kept; at the
ceiling it takes the record away, and a read that changes nothing writes
nothing. The beats are counted as `elapsed * size // ROUND_SECONDS`,
multiplied and not divided by the beat: 5 / 3 is a float a hair high, and
three beats of it floored to two. `spend` from a full pool stamps now.

No timer runs for it (ML6; CT7): the pool is refilled at the read, and a
reload empties `ndb`, so every pool is full when every fight ends.

The clock is `_now()`, the server's runtime, as the wound clocks' is (HL11):
the fight's own, which the tests patch, not `wounds._now`.

The size is the body's own and one more when `fighting_with` gives a second
hand (ML11), read at every call, so a shield taken up or put down counts at
the next read (ML6). A shield alone has no second hand and gives none: the
book ties the bonus to the off hand beside a main weapon (core p. 124,
*Missing Weapons*) and gives one-handed styles none. A body whose own is 0
does not defend (MLD8): no pool and no beat, with a shield or without.

THE BLOW'S MODIFIERS (ML10, ML13, HB1, HB3; PJ5 (3))
---------------------------------------------------
    modifiers(attacker, defender, weapon, parry=None, shot=False)
                           -> Modifiers(attack, defence, helpless)

One function sums the situational rows that apply to a blow (ML10). A row
is a function of the same four arguments answering `(attack, defence)`,
and `_ROWS` sums them in order; DR adds *prone* as two (DR10 (2); Dangerous
Rooms DR-T20). What is not a number is not a row: prone's *no Evade*
belongs to the choice of defence. Five rows:

1. `_physical` -- each body's `physical_modifier()` on its own side (ML13).
2. `_minimum` -- MINIMUM_PENALTY, -5, a point of STR and of DEX under the
   item's row, when attacking and parrying with it (core p. 101): the
   attacker's for `weapon`, the defender's for `parry`. The points short
   are `gear.short_of`'s, the one reader `gear`'s own lines use too; a
   minimum of None, no item, no row or no `stats` is 0. A natural weapon's
   row has no minimum (OQ-DR8).
3. `_surprised` -- SURPRISED_BONUS, +20, to the attack while the
   defender's `ndb.melee_surprised_until` is after `_now()` (HB3; core
   p. 135, *Target surprised*). ML-T24 writes the stamp, a round long;
   until then this row reads a stamp nobody sets. It only reads: an old
   stamp is harmless, and expires by being read (MLD7's form).
4. `_target_lies` -- PRONE_BONUS, +20, to the attack and PRONE_PENALTY,
   -20, to the defence while the defender `lies` (DR10 (2); core p. 135,
   *Close Combat Situational Modifiers*).
5. `_striker_lies` -- PRONE_PENALTY, -20, to the attack while the attacker
   `lies`. Both lying: the attack's two cancel, the defence keeps its -20.

`helpless` is the defender's `is_helpless()`, read once: a critical with
no roll (HB1), not a number. The sums are counted all the same, and it
changes neither. The attacker's own state is the command's bar (HB2,
MLD2), not the blow's.

A shot (`shot=True`; PJ5 (3), Projectiles PJ-T21) sums `_SHOT_ROWS`
instead: `_physical` and `_minimum` as for a blow, the weapon being the
launcher, and three of core p. 141's groups (*Ranged Attack Situational
Modifiers*), each on the attack alone. Rows 3 to 5 are p. 135's, close
combat's, and are not a shot's: no +20 for a surprised target, though
`_surprise` still writes the stamp and breaks the chore (CT6), and no
prone row of a blow's.

6. `_target_size` -- SIZE_SMALL_STEP, -10, a point of SIZ under
   SIZE_SMALL, 5; SIZE_LARGE_STEP, +10, for every whole 10 of SIZ above
   SIZE_LARGE, 20 (SIZ 21 to 29 is 0). `size_value()` is read; None is 0.
7. `_target_condition` -- HELPLESS_SHOT_BONUS, +10, for a body
   `is_helpless()` says is, and PRONE_SHOT_PENALTY, -20, while it `lies`;
   the worst of the two when both hold (p. 141's note 1; Projectile
   RWP-L6). Helpless is asleep, collapsed or senseless and lying is `fall`'s
   stamp, so the two can meet.
8. `_shooter_lies` -- PRONE_SHOT_PENALTY, -20, while the shooter `lies`.
   The book sums the shooter's group (p. 141's note 2), where RWP-L6 takes
   the worst; with one term built the two agree.

`helpless` is False for a shot: a helpless body is +10 to a shot and no
critical with no roll (HB1 is a blow's; PJ5 (3)).

`weapon` and `parry` are the caller's -- what strikes from `fighting_with`,
what parries from the choice of defence (ML12) -- so this function never
chooses the defence. A creature asks no question of its own: its 0 comes
from its readers (MLD8) and, for the minimum, from having no `stats`, not
from a rule; a creature given characteristics and an item would pay it.

THE EXCHANGE (ML1, ML6, ML13, ML18, MLD3, MLD8)
-----------------------------------------------
    exchange(attacker, defender, how=HOW_BLOW) -> Exchange or None

One blow between two bodies, in one synchronous call: no `yield` and no
`delay` between the attack roll and the last write (ML6 (1); the census in
tests/test_fight_census.py). `how` is the act, in the door's own words
(`creature_wounds.DOOR_HOWS`): `blow` when it is not given, `shot` for a
shot (Projectiles PJ5, PJD3; PJ-T9). Any other word raises ValueError
before anything is read or written. A shot is the exchange a blow is, with
PJ5's three differences and one of PJD18's: what strikes is
`shooting_with`'s launcher and its ranged style, and a body with no usable
launcher, or nothing of its kind to loose, has no shot, the answer None and
nothing written (PJ-T10); only an item
whose row has `parries_ranged` parries it (core p. 106, p. 140), else the
defender Evades; the Damage Modifier is added only where the launcher's
row says so (p. 141); and a fumbled shot rolls the Ranged Weapon Fumbles,
chosen by the act (PJ10 (2); PJ-T22; THE FUMBLE TABLE). And a shot is
paid for at every loosing, hit or miss: its projectile spent where its row
says so (PJ9) and its launcher worn one use (PJ10 (1)), both among the
writes before the door (step 7; PJ-T10). The door is handed `how`. Everything else is the road as written below. In this order:

1. What the attacker fights with, `fighting_with`: the style, or None for
   Unarmed, and the weapon -- an item, a natural weapon's row, or None. A
   body with nothing in hand and no Unarmed value, a creature with no
   natural weapon, cannot attack (DR8 (2)): the answer is None and nothing
   is written.
2. The attacker's Combat Action, `spend`. None left: the answer is None and
   nothing is written. Who checks a pool before striking is the caller's.
3. The defence, chosen before the die (ML12): HELPLESS for a body
   `is_helpless()` says is, which spends nothing; NONE when the defender's
   `spend` finds nothing; PARRY with the larger of the style's main item
   and its second hand (`fighting_with`; the main one at the same size),
   unless the hands hold nothing the style covers or that item is two
   sizes or more under the attacking weapon, which is EVADE (core pp. 129,
   136). A parry that stops half is a parry. PARRY and EVADE have spent
   one, and a parry spends it even against a miss (p. 128; p. 129's choice
   to withhold it is a player's). A creature holds nothing and Evades
   (ML1). An EVADE, won, lost or a stalemate, puts the defender's next
   attack off a beat (`_put_off`, the hold; p. 136, MLD7). A body that
   `lies` has no Evade (DR10 (2)): with an item to parry with it parries,
   at -20 (`_target_lies`), and with none it is NONE and spends nothing,
   so a creature that lies is undefended.
4. `modifiers(attacker, defender, weapon, parry, shot)`, now that the
   parry is known. `is_helpless` is read again inside it, at the same moment, by a
   reader that writes nothing; the defence is chosen from the first read.
5. The rolls (MLD3). A style is made a trait at its first use (BD3,
   `skill_base.ensure_style`) and read by `value_of`; Unarmed is `unarmed`;
   a natural weapon's row gives its own `skill` (DR8 (2));
   Evade is the defender's `evade_value()`. HELPLESS rolls nothing: a hit,
   the attacker's, two levels (critical over failure). A shot at a helpless
   body is rolled as NONE's is, with +10 among its modifiers (PJ5 (3)),
   and the defence is still HELPLESS: it spends nothing and surprises no
   one (`_surprise`). EVADE is
   `opposed_check`, which takes the over-100 excess off both; its winner
   hits, and its levels are `compare_levels` on the two results, so a win
   at the same level gives none. PARRY rolls `skill_check` for each side,
   NONE for the attack alone against an automatic FAILURE (p. 131); the
   attack's success hits, and `compare_levels` gives the winner and the
   levels. The attack is rolled once. A fumble rolls the table in step 7.
   Then the manoeuvres, before the damage and the location (p. 132): see
   THE MANOEUVRES.
6. On a hit, the damage, worked out and not yet written (ML13, ML18): the
   weapon's dice or Unarmed's 1D3 (`UNARMED_DAMAGE`) and the attacker's
   Damage Modifier, rolled through the Dice contrib
   (`evennia.contrib.rpg.dice.roll`), never below 0; a parry made takes
   off all of it at the attacker's size or above, half rounded up one size
   under, none two or more under (core p. 129, `SIZES`; Unarmed is Small,
   p. 128); the location is rolled here on the 1D20 and named to the door
   (MLD8); the defender's `armour_at` there is taken off.
7. The writes, the door last (ML6): for a shot, its projectile deleted
   where its row is `spent` (PJ9; `gear.ammunition`); a use of the
   attacker's weapon on a hit, and of a launcher at every shot, hit or miss
   (PJ10 (1)), one use either way; and of the parrying item on a parry made
   against a hit (`gear.wear_weapon`; for a blow a miss, a dodge and a parry
   against a miss wear nothing, ML13); both bodies' `note_fought()`; Evade's price; the fumble
   table for a fumbled roll, the attacker's then the defender's (ML9: see
   THE FUMBLE TABLE); the lessons (ML20), each
   body's own roll through its own `attempt_skill_improvement`, whose
   30-second gate per skill is CS4's: the attack teaches the style, or
   Unarmed, on a hit; the defence teaches Evade on an Evade won, the
   winner's own dict (`opposed_check`'s contract), and the parry's style on
   a parry made, against a hit or a miss alike, since the book rolls it for
   the levels either way (p. 129); a helpless body's critical rolls no die
   and teaches nothing (HB1), and a creature's gate answers None (MLD8);
   `meaningful` is the default, as the hunt's is; then, only for damage left
   above 0, the defender's `apply_health_damage` with the location, the
   attacker as `source` and the attack roll as `made`. A helpless body's
   door is handed a critical built at the top of the band for the attack's
   target (`_automatic_critical`), since HB1 rolls no die and ML18 hands
   the door a roll; the record's `attack` stays None. Then the doors of
   the fumblers' blows on themselves, the attacker's then the defender's
   (*Hit Ally*, see THE FUMBLE TABLE).
8. After every door, what each answered does to its own body (`_shaken`;
   ML14, ML18; ML-T23), the target's first, then each blow on oneself:
   *Stunned* among a creature's `effects` forfeits 1D3 Combat Actions
   (`forfeit`), and each Serious Wound among a character's `wounds` puts
   its next blow off 1D3 beats (`_put_off`), defence untouched -- a
   Serious Wound from a fumble too, since the book's rule is the wound's.
   The die is the wound's own, `_wound_die`. Nothing for a blow that
   kills or a body gone from the room. The rest of a creature's table
   (DR11 (2), (3); Dangerous Rooms DR-T23): `dazed` puts its next attack
   off 1D3 beats, *Falter*'s form; `prone` is the first of what fells a
   body, below; `leg_disabled` and `arm_disabled` leave it
   lame (`creature_wounds.make_lame`) and spend a leap its fight has not
   made; `knocked_back` and `drops_held` are read and do nothing.
9. Then what fells a body (DR10 (5), (6); Dangerous Rooms DR-T21), after
   every door as `_shaken`'s writes are, so a blow that kills lays no new
   life down: a creature's table's `prone` (DR-T23), the target's door's
   first; each *Stumble* the tables gave, the attacker's then the
   defender's, and last *Knockback* -- a hit whose damage as rolled, before
   the parry and the armour (`rolled`), is more than the defender's
   `size_value()` calls for its Athletics, `skill_check` on
   `athletics_value()` with its whole `physical_modifier()`, and a test lost
   lays it down, `fall` with nothing extra. Nothing for a body the doors
   killed, one gone from the room or a helpless one; no test for a body
   that already lies, which has nothing to fall from, nor for one with no
   Athletics. The test teaches nothing, as the awake and collapse tests do
   not: it befalls the body. Not for a blow on oneself (*Hit Ally*), a
   fumble's row and no attack. No metres (DR10 (6)). Each `fall` is quiet;
   the record names who went down and `_say` tells the room.
10. Last, a defender that slept wakes, hit or missed (`sleep.rouse`; Sleep and
   Bedroll NI-T5, NID4): until then it is as helpless as one that lies
   senseless, so the blow that wakes is a critical and fells no one. One that
   has collapsed sleeps on. A leap has no such step: a helpless body is never
   leapt at (`_may_leap`).

`Exchange` is the record the lines are chosen from (ML-T15): the style,
the weapon, the defence and the parrying item, the modifiers, the attack
and defence rolls, the winner and the levels, whether it hit, the location,
the damage rolled, parried, stopped by armour and let through, the door's
answer, and each body's lesson: the improvement engine's answer or None,
which `_say` hands to `_improvement_feedback`. Resilience's lesson
is the wound module's (WN8), in the door's answer, under each wound's
`test` as `improved`. Last, `manoeuvres`: the words of those applied, in
the order taken, `()` by default; then `attacker_fumbles` and
`defender_fumbles`, the words each body's table gave, `()` by default;
then `attacker_blows` and `defender_blows`, each body's `SelfBlow`s, one
for each *Hit Ally* in its words, `()` by default; then `fell`, the bodies
the exchange laid down that stood, in order, `()` by default, and
`knockback`, the defender's Athletics test, or None when none was called
for (DR-T21).

THE MANOEUVRES (ML4, CM1, MLD4, MLD5; ML-T18)
---------------------------------------------
    MANOEUVRES                     the five rows, `Manoeuvre`
    ATTACK_ORDER, DEFENCE_ORDER    MLD5's default orders
    standing_words(body, side)     -> a body's list, the book's words
    set_standing(body, side, words)   the words a body named (ML-T19)

Each row is data -- its word, its side, whether it needs the winner's
critical and whether it stacks (core p. 132's table, read in the book,
MLD4), the key the weapon's row must carry -- and two functions on a
`_Blow`: whether it would change this blow, and the blow with it applied.
`_Blow` is built after the rolls and before the damage and the location,
since the book has the choice made first (p. 132). For every level the
winner gained, the winner's standing list is read from the top and the
first row allowed is applied (`_choose`): the winner's own roll a critical
where the row asks it (a helpless body's built critical counts), the
weapon's key where the row names one, not already taken unless it stacks,
and changing something (MLD4). A level with nothing allowed is lost, and
no line says so (ML4). The standing list is the body's own
(`standing_words`, MLD5): the words it named through `tactics`, stored at
`db.tactics_attack` and `db.tactics_defence`, then the rest of the default
order, worked out at every read; a body that named nothing, a creature
among them, fights by the default.

    Bypass Parry      the parrying item a size less, a step each; while
                      the parry made still stops something
    Enhance Parry     the defender's: a size more; while it stops less
                      than all
    Maximise Damage   critical: one die at its top, each die once; the
                      Dice contrib still rolls every die, and `_dice` reads
                      the sides from the row's string
    Impale            the weapon's `gear.IMPALE`: its dice rolled twice,
                      the higher taken; nothing stays in the wound, and
                      the Damage Modifier is rolled once, apart
    Bypass Armour     critical: no armour where the blow lands; allowed
                      when the target has armour at any location, asked
                      before the location (MLD5)

A parry lowered to two sizes under is still a parry made, the item worn
by it, and stops nothing: `_parried`'s last branch, which ML-T17's choice
of defence alone no longer reaches. The lines are ML-T15's, unchanged:
the outcome a manoeuvre makes is said by the line it already has. The
weapon rows' other keys, `stun_location` and `bleed`, are read by nothing
here: their states are not built. A body with both natural and worn armour
(p. 133: the attacker chooses) does not exist yet.

THE FIGHT (CT1-CT7, ML3, ML8, ML12, ML19, MLD2, MLD7)
-----------------------------------------------------
    begin(attacker, target, leap=False, how=HOW_BLOW)
                               -> the slot's marker, or None
    turn_to(attacker, target)  -> a running fight's new target
    change_act(attacker, how)  -> whether a running fight's act changed
    cannot_shoot(body, shooting, none=OUT_OF)
                               -> the line that refuses a shot, or None
    opening_wait(body)         -> seconds before the first blow, or None
    tactics_of(body)           -> GUARDED or AGGRESSIVE
    set_tactics(body, word)    -> whether the setting changed (ML-T19)
    intent_of(body)            -> Intent(marker, target, leap, how), or None
    attackers_of(target)       -> who attacks it, read from the room
    answers(obj, question)     -> what a thing in a room answers, False for
                               one whose class is missing
    loaded(body)               -> whether the body's shot is loaded (PJD7 (1))
    disengage(body)            -> whether a body walking out may go (SR3)

A fight is the attacker's timed action (CT6): the slot's key is "attack",
its label "attacking", so `rest`, `work` and `craft` are refused while it
runs and a walk interrupts it. Beside the slot lies the intent,
`ndb.melee`, the marker, the target and the act, `how` in the door's own
words (`HOW_BLOW` when not given, `HOW_SHOT` for a shot; PJ4 (1), PJ-T11);
it counts only while the slot holds the same marker (MLD7), so an old one
is never cleaned. `begin` raises `ValueError` for a word the door does not
take, before anything is written. Who attacks a
target is read from the room through it (ML8 (2)): nothing is stored on the
target.

`begin` asks nothing -- the bars are the command's and the beat's -- and in
one call: rolls the Initiative, 1D10 + Strike Rank, for the wait
`ROUND_SECONDS x (INITIATIVE_TOP - initiative) / INITIATIVE_TOP`, never under
`OPENING_FLOOR` and never before the body's hold (ML3); takes the slot with
the wait; then writes the intent, the attacker's stamp and the room's line
(MLD2). When `start` refuses, the die is thrown away and nothing is
written. The target is stamped by an exchange, which meets it (ML13).

`turn_to` is a change of target while the fight runs (ML8, MLD7; ML-T16):
it writes the intent's `target` and nothing else -- not the slot, not the
pending `delay`, no Initiative and no stamp -- so the next blow falls when
it would have, on the new target, and an exchange stamps it. `attack` asks
the room and the guard for the new target first, and a refusal leaves the
old fight as it was. On the same target `attack` changes nothing (ML8), so
a macro cannot roll the Initiative again.

`change_act` is a change of act while the fight runs (PJ-T12's STOPP 0,
val 1): the one writer of the intent's `how` after `begin`, and it writes
nothing else -- not the target, not the slot, not the loaded mark (PJD7
(1)) -- so the beat already called does the new act at its time. The verb
says the act: `shoot` writes a shot and `attack` a blow, on the same target
or on another, and `turn_to` alone keeps the act it finds.

An aim is a fight whose act is a shot and whose intent is `aiming` (PJ4
(5), PJD7 (2), (3); Projectiles PJ-T20a): `begin(..., aim=True)` tells the
room `AIM_BEGUN` and not the target, and each loaded beat that may act
counts one, a Combat Action, to `AIM_CEILING`, and looses nothing. `end_aim`
ends it for its shot; `change_act` and `turn_to` end it and empty its
count. The target is told at the beat's first act that is not an aim or a
load (`_tell`). An aimer holds an intent, so it counts as an attacker
(`attackers_of`) and is not surprised (`_surprise`), and nothing there
changes. Its fields die with the slot: a walk or `stop` takes them all.

The aim's bonus, and what breaks it (PJ4 (5); Projectiles PJ-T20b): the
shot that looses an aim is handed its count, `exchange(..., aimed=n)`,
which adds `aim_bonus` to the value -- the skill's own critical range for
each beat, before the modifiers (core p. 140) -- and the call is as it was
when nothing was aimed. An exchange that hits and is not parried, blow or
shot, and a leap that lays the body down, break the defender's aim
(`_break_aim`, before the door): the count goes to nothing and the aim goes
on, an aim ended for its shot losing its count too, and `AIM_BROKEN` is
said to the aimer alone when there was a count to lose. A free exchange
(SR3) looses an aim's shot as the beat does, with its count; the target
of a fight that has not told it is told only when the free exchanges keep
it in the room -- one that walks on is gone from the fight already, and a
creature told on its way out would begin a fight it walks away from.

`_beat(char, marker)` is the callback, at module level in `_rest_tick`'s
form; each beat reads everything again (ML6 (3)), in this order:
`is_current`; the intent; the target's room (TR2); the guard,
`haven.attack_refusal` (MLD2); the attacker's own `is_helpless`, which
wakes no one; a running Major Wound's clock, `wounds.out_of_the_fight`,
which ends the fight with `wounds.BLEEDING_TOO_FAST` (ML14; ML-T23); the
hold, `ndb.melee_hold_until`, which strikes nothing and calls again at its
time (MLD7); for a shot, what it shoots with (below); the setting,
`tactics_of` (CT5, ML12):
under GUARDED the beat attacks only when a Combat Action is left after it
(for a pool of one, when it is full), under AGGRESSIVE whenever one is
there, and a beat that does not attack says nothing; one `exchange` and
its lines (`_say`); `is_current` again, since a door runs hooks; a death;
the next call at `beat_seconds`. An empty pool is no end: the next beat
is a beat away. An end clears the slot with `claim` before any line. The
setting is `db.tactics`, GUARDED when missing; `tactics` sets it through
`set_tactics`, which removes the Attribute for GUARDED.

A fight whose act is a shot does one thing a beat (PJ4 (2), PJ-T11): not
loaded, the beat loads -- one Combat Action spent (`spend`), the mark
written and `LOADS` to the shooter alone (PJD13 (2)) -- and loaded, it
looses, `exchange(..., how=HOW_SHOT)`, and the mark is cleared once the
shot is loosed. The tactics are asked at each. The mark is the body's,
`ndb.melee_loaded`, and names the launcher (PJD7 (1)): one writer, `_load`,
and one reader, `loaded`, which counts it only while the launcher is the
one `shooting_with` would loose -- held, usable, the right hand before the
left -- so a launcher dropped, broken, given away or behind another is no
load, and one taken back is loaded again. Nothing cleans the mark but the
shot, and a reload empties it by its being `ndb`. Before the setting is
asked, a shot reads what it shoots with (`cannot_shoot`, which `shoot`
asks too, before the slot; PJ-T12): no usable launcher ends the fight
with `NOTHING_TO_SHOOT`, a launcher whose kind no item is of with
`NOTHING_MADE` (the bow, PJD8 (3)), and nothing to loose with `OUT_OF`, the
kind's own word (`gear.AMMUNITION_KINDS`), as `GONE` ends one; the mark
stays. The
last shot's beat says nothing of it: the next beat does (PJ-T11's STOPP 0,
val 3).

A fight whose act is a blow closes first (PJ3 (2), (4), PJD6; PJ-T14):
where the beat may attack and the pair does not stand close
(`distance.between`), the beat is a step -- one Combat Action spent, the
pair moved a step by `distance.nearer`, `CLOSES` to the two alone (PJD13
(3)), and no exchange. It is the same for both kinds of body, and the
tactics and the hold come before it as before a blow. A body that lies
takes no step and spends nothing: the beat waits, and it steps once it
stands (PJ-T14's STOPP 0, val 1). A pair the reader has no distance for
takes no step (val 2): the room test has already ended a fight across
rooms, and a step `nearer` would not write is a beat spent for ever. A
shot asks for no step, and a step gives a third body nothing (PJD6 (5)).

A body that walks out under attack takes one free exchange from each
attacker (SR3, ML19; `disengage`, which `at_pre_move` asks for a
traverse), and the free attack needs reach (PJ6 (4); PJ-T15): the
attacker's act decides. A blow needs the pair close, as the beat's step
reads it (`_stands_off`), so a wolf a step away has none; a shot needs the
loaded mark, and is a shot -- `exchange(..., how=HOW_SHOT)`, the bullet
spent by the exchange and the mark cleared once it is loosed, as at the
beat. A shooter that is not loaded has none, close or not; one loaded
with nothing to loose meets the exchange's None, and nothing is spent or
cleared. A no is only no attack and says nothing; `cannot_shoot` and the
tactics are not asked (PJ-T15's STOPP 0, val 2).

The lines of a start and an end (ML5, ML19): `BEGUN` to the whole room,
the target reading *you* (CT3); `TURNED` at a change of target, to the
whole room, naming the old target and the new (`BEGUN` when the old is
deleted or gone from the room, since it cannot be named); `BROKEN_OFF`, the slot's `interrupt_msg`,
for a walk, `stop`, a collapse or a knock-out; `GONE` for a target deleted
or in another room; the guard's own line for a haven;
`wounds.BLEEDING_TOO_FAST` for a clock that runs (ML14); and the room's
`STOPPED` at every end but a death; `NOTHING_TO_SHOOT`, `NOTHING_MADE` and
`OUT_OF` for a shot with no launcher or nothing to loose (PJ-T11, PJ-T12),
whose lines are the body's (ML18). A
beat that finds the attacker helpless, logged out or with an old marker
ends without a line: what put it there has already spoken, or nobody is
there. An exchange that raises, or its lines, is logged and ends the fight
with `BROKEN_OFF`, so a fault never leaves a body *already attacking*. A
reload ends every fight (CT7): `ndb` and the `delay` die with the process.

THE LINES (ML5, TR3, MLD11; ML-T15)
-----------------------------------
    _say(attacker, defender, record, room)   the exchange's line, then the lessons

The beat says an exchange's line after `exchange` has answered, so it is
chosen from the whole record, the door's answer with it, in the room the
beat read before the exchange: a fumbler its own blow killed is elsewhere
by then (ML-T22). One sentence a
receiver: attack, defence and outcome together, never two (ML5). Three
outcomes are whole lines, to the two alone: `MISS` (a stalemate, a miss,
a parry made against a miss), `DODGED` (an Evade won) and `PARRIED` (a
parry that takes all of a blow). A hit is an opening and an ending:
`STRIKE` (an Evade lost, no defence, a helpless body) or `THROUGH` (a parry
that takes half or nothing), then `NO_WEIGHT` (nothing rolled, the Damage
Modifier having eaten it), `GLANCES` (the parry and the armour took the
rest), `HURT` or `WOUNDED`. Only `HURT` and `WOUNDED` reach the room: it
is not told of a miss, a parry or a dodge.

`WOUNDED` is read from the door's answer, never from the class (MLD8): a
character's `wounds`, a creature's table `row` or stored `state`. When the
answer says the body has spoken -- `dies`, a creature's test at 0 or
table test lost, a character's wound that knocks it out -- ML says nothing:
the body's line is the exchange's (MLD11's reading of ML18); a character's
death tells the room its own (`Character._tell_room_of_death`). The cost: at
a fall or a death the attacker does not read how the blow went in. A body
that lay senseless before the blow (`record.senseless`) and does not die
says nothing, so the exchange's line is said, and to the room. A sleeper the
exchange woke (`record.woke`) starts awake after the blow's line (Sleep and
Bedroll NI-T5). A
character's clock line, to the wounded alone, is said by `_say_clock`
after the blow's; the door says it itself only at a wound that knocks the
body out.

A blow's verb and noun are its weapon's (DRD7 (1)): a natural weapon's row
carries them, and everything else -- an item, Unarmed -- strikes a blow,
`VERB` and `NOUN`. `MISS` and `STRIKE` have the verb's slot, `{verb}`,
inside `$conj()`; `DODGED`, `PARRIED`, `GLANCES`, `HURT` and `WOUNDED` the
noun's, `{noun}`. `_say` fills them with `str.format` before
`msg_contents`, since Evennia parses `$conj()` before it formats the
mapping (`evennia/objects/objects.py:1150`, `:1160`): a word given in the
mapping would be conjugated as the slot's own text. `_line` answers the
template.

Every line goes through `$You()` with role keys, `mapping={"attacker":
..., "defender": ...}`, each a `names.InSentence`, so each receiver reads
their own name for each body and a statue or a creature takes its article
(TR3, MLD11); no number is in any (Tone Guide §7). The census in
tests/test_fight_census.py holds both modules free of `.key`, `.name` and
`db_key` (TR4).

Then the lessons, each to its learner as a message of its own, as every
call site of the improvement sends it (ML20; `_improvement_feedback`):
the attacker's, the defender's, and each wound's Resilience test's (WN8),
in that order; a creature's gate answers None and says nothing. ML5's
*never two* is the exchange's telling, not the learner's progress.

THE FUMBLE TABLE (ML9, MLD7; ML-T20)
------------------------------------
    FUMBLES          the nine rows of core p. 130, `FumbleRow`
    NATURAL_FUMBLES  the nine of *Natural Weapon Fumbles*, the same page
                     (DR8 (4); DR-T25)
    RANGED_FUMBLES   the nine of *Ranged Weapon Fumbles*, p. 131 (PJ10
                     (2), (3); Projectiles PJ-T22)
    FUMBLE_ROLLS     the guard on the dice one fumble may roll

The book prints nine rows over the faces of a 1D20; ML9's *twenty rows*
are the die's twenty faces. Each row is data -- its word, its faces, how
many rolls it asks for (*Unlucky* 2, *Doomed* 3), whether it can apply
to this fumble and what it does, both on a `_Fumbled` (the body, the
other, ATTACK, PARRY or EVADE, the item, and whether it was a shot), and
its line. A fumbled
attack, parry or Evade rolls it, in `exchange` among the writes before
the door (ML6); HELPLESS and NONE roll no die for the defence and
cannot fumble it. A body
whose `rolls_fumble_table()` answers False rolls nothing (ML9); one that
rolls a shot's fumble rolls the ranged weapons table, chosen by the act
and not by the body (PJ10 (2); PJ-T22), and one that rolls any other
rolls the table its `fumble_table()` names -- a character the close
combat table, a parry's and an Evade's too, a creature the natural
weapons table, for each of its fumbles (DR8 (4); DR-T25). A row not
built, or one that cannot apply, is rolled again (ML9); inside *Unlucky*
and *Doomed* a 19 or a 20 is rolled again too (p. 130).
The dice are the fumble's own, `_fumble_die`. Past `FUMBLE_ROLLS` the
rest is dropped and logged.

    Falter            the next attack put off a beat, `_put_off` (MLD7);
                      defence does not read the hold. The later time wins,
                      so two in a *Doomed* are one beat, and after an Evade,
                      whose price is the same beat, it adds nothing
    Lose Balance      1D3 Combat Actions taken by `forfeit` (MLD7), never
                      below 0: only what is left now, not what refills
    Drop Weapon       the item that fumbled to the ground of the room,
                      `move_to(room, quiet=True)`, for anyone to take up
                      (MLD1, PV4); `gear` clears the hand at its next read.
                      Not a shield, an empty hand or with no room
    Damage Weapon     the item that fumbled takes the dice of the other's
                      parrying item when the other parried, its own
                      otherwise, through `gear.damage_weapon(...,
                      ignore_ap=True)` (core p. 130; OQ-ML6). No Damage
                      Modifier: it is the bearer's, not the item's
    Lose Armour       a Hit Location rolled on the fumble's own die, again
                      while no piece is there; the outermost piece
                      (`gear.armour_piece_at`) taken off by its own
                      `remove`, quietly, and kept by its bearer (MLD1)
    Hit Ally          a blow on oneself while player against player is shut
                      (`haven.pvp_open()`, PV1): the book's *if no ally
                      within reach, hit self instead*. The item that
                      fumbled if still in the hand and usable, else
                      Unarmed's 1D3, and the Damage Modifier; a location on
                      the fumble's own die and the body's `armour_at` there.
                      Rolled in the row, as a `SelfBlow`; its door opened by
                      `exchange` after the target's (ML6), `made` None, so
                      no Resilience test (OQ-WN1); *Glancing Blow* is the
                      door's own (HE2). Only while the body stands in the
                      exchange's room. No manoeuvre, parry or wear. The day
                      PV1 opens, the row needs its ally, which is not
                      built: it is rolled again
    Stumble           the body laid down, 1 + 1D3 Combat Actions and
                      beats (`fall`, DR10 (3), (5); DR-T21). The 1D3 is
                      rolled when the row is taken, on the fumble's own
                      die, and is the row's answer; the fall is written
                      by `exchange` after every door (step 9). It applies
                      to every fumble, an Evade's too, and to a body that
                      lies, which forfeits again. No line of its own:
                      `FELL`, from the record, to the room

A creature's table (DR8 (4); DR-T25) is built of the same doors, by the
same rule:

    Hesitate          *Falter* by another name, `_falter`
    Entangle Self     *Lose Balance* by another name, `_lose_balance`
    Sprawl            *Stumble* by another name, `_stumble`
    Hit Ally          always on itself, PV1 being a player's: the book's
                      *damage is done to self instead from wrenching a
                      random location*. The body's natural weapon as
                      `fighting_with` answers it, else Unarmed's 1D3, and
                      the Damage Modifier; a location on the fumble's own
                      die, and no armour, a wrench being no blow. Its door
                      is `exchange`'s, as for the close combat row
    Numb Limb, Damage Limb, Injure Limb
                      not built: they speak of a limb, and a creature has
                      General Hit Points (CE4). Rolled again
    Fated, Cursed     two and three rows, as *Unlucky* and *Doomed*

A shot's table (PJ10 (2), (3); PJ-T22), the item that fumbled being the
launcher:

    Disoriented       the next attack put off a beat, *Falter*'s form,
                      `_disorient`; the load and the aim are lost by the
                      loosing itself, as at every shot, and the fight goes
                      on (PJ-T22's STOPP 0, val 2)
    Drop Weapon       the close combat row's own: the launcher to the
                      ground of the room (MLD1)
    Snare Weapon      *Lose Balance* by another name, `_lose_balance`
    Lose Weapon       the cord snaps: the launcher's condition to 0,
                      `_snap`, still held, mended by `repair` (GR24)
    Damage Weapon     the launcher's own dice, whatever parried the shot,
                      ignoring its Armour Points, `_damage_launcher`. A
                      sling's Hit Points are 2, so a 2 or more breaks it
    Hit Ally          not built: nothing names an ally, with player
                      against player shut or open. Rolled again
    Misfire           the shot's damage on the shooter, `_misfire`: the
                      launcher's dice and the Damage Modifier where its
                      row says so, a location on the fumble's own die and
                      the body's `armour_at` there, as a `SelfBlow`. Its
                      door is `exchange`'s, `made` None and `how` the
                      shot's; it kills only through the clock (OQ-WN1),
                      and the `death` line reads blood after `character`
                      (OQ-PJ7)
    Bedevilled, Damned
                      two and three rows, as *Unlucky* and *Doomed*

Drop Weapon and Damage Weapon ask for the item still in the hand and
usable, so in a *Doomed* a dropped item is not struck and a broken one not
dropped twice; Evade and empty hands have no item, and roll again.

Each row carried out that has a line says it to the two (ML5): one line a
row, after the exchange's own and before the lessons -- ML5's *never two*
is the exchange's telling, as the lessons' are their own. Only *Drop
Weapon*, *Hit Ally* and *Misfire* reach the room: a weapon on the ground
is anyone's to see, and so is a body that wounds itself. *Hit Ally*'s line
is `HIT_SELF`, or `HIT_SELF_GLANCES` when the armour took it all, and none
when the door's answer says the body has spoken (ML18, MLD11); *Misfire*'s
`MISFIRED` and `MISFIRED_GLANCES` alike. The
item is named to each reader (`{item}`); the piece of armour is not.
*Unlucky* and *Doomed* have no line: the rows they give speak. Then a
weapon or a parrying item the exchange broke, by a use or by *Damage
Weapon*, says `GIVES_WAY` to the two (ML13, ML19): the next blow is
Unarmed. A shot's *Lose Weapon* says `SNAPPED` and no `GIVES_WAY`
(PJ-T22). A fumble teaches nothing.

THE PRONE STATE (DR10, DRD7 (3); Dangerous Rooms DR-T20)
---------------------------------------------------------
    fall(body, extra=0, quiet=False)    lays the stamp
    stand(body)            takes it off, for a death; with `fall` its only
                           writers
    lies(body)             -> bool, read and nothing written

A body lies until a time, `ndb.melee_prone_until`, on `_now()`'s clock:
a stamp that expires by being read (ML8 (4)), so nothing cleans it but a
death (`stand`), and a reload stands everybody up (CT7). Both kinds of
body lie alike.

`fall` takes the Combat Action the body pays to get up (*Change Stance*,
core p. 127) and the `extra` a source forfeits (*forfeit 1D3*, DR10 (3)),
`1 + extra` through `forfeit`, never below 0; and lays the body down for
`1 + extra` beats of its own. A body with no pool has no beat, and lies a
round a beat, a pool of one's (ROUND_SECONDS). The later time wins, as
the hold's does: a fall while lying takes its Combat Action again and
moves the time only when its own is later. The room is told the fall,
`FELL`, only when the body stood and the caller is not `quiet` -- an
exchange is, and `_say` says it after the exchange's own line (DR-T21);
and a delayed call, `_got_up`, tells it
the body getting up, `ROSE`, at the stamp's time -- if the stamp still
holds that time, the body is still in a room and not helpless. A read
says nothing. There is no command: the body gets up by itself (CT1).

What it does: `_target_lies` and `_striker_lies` among the rows; no Evade
in `_defence`; no walk out of the room -- `Character.at_pre_move` says
`STILL_DOWN` and `Creature.at_pre_move` refuses in silence, a traverse
only, so a teleport and a death move it (DR10 (4)); the pursuit and the
walk home ask it (`creature_turn`). `look` shows it in one line, `LYING`
for a character and `LIES_IT` for a creature, unless the body already
shows as lying senseless. Its sources in an exchange are *Stumble* and
*Knockback* (DR-T21; step 9 of THE EXCHANGE); beside it, the leap (THE
LEAP).

THE LEAP (DR11 (1), DRD3, DRD7 (3); Dangerous Rooms DR-T22)
-----------------------------------------------------------
    leap(attacker, target)  -> Leap or None

A fight that opens with a leap is begun so: `begin(..., leap=True)`, which
writes `Intent.leap`. `creature_turn._engage` hands `begin` the species'
`leaps` (DRD5 (3): the turn reads it, and no body is asked); a character's
`attack` never does. The first beat of blows that acts with the pair close
reads the flag and writes it False, whatever that act is -- a step and a
shot leave it (PJD6 (2); PJ-T14) -- and `turn_to` never writes it: one
leap a fight, when the creature is there (DR11). It leaps when it stands itself (OQ-DR11)
and the target stands -- not helpless, not lying -- is under twice the
attacker's SIZ, and the attacker has an Athletics (`_may_leap`); else the
opening is the exchange, and the leap is spent.

`leap` is a kind of exchange (DRD3), in one synchronous call (ML6): the
attacker's Combat Action, None with none left; the defence (`_leap_defence`)
-- no Combat Action left, NONE, and the Athletics is rolled alone; a ready
shield, one the style holds and `_is_type` calls a usable shield, PARRY,
with the style's value; else EVADE, which pays Evade's price, a beat's put
off (ML12); HB3's surprise; the blow's `modifiers` with no weapon and the
shield as the parry; then `opposed_check`, Athletics against Evade or the
style (core p. 137). Won -- the attacker the winner, a stalemate not --
the target lies through `fall(target, 1D3, quiet=True)`: 1 + 1D3 Combat
Actions and beats (`_leap_die`; DR10 (3)). No damage, no door, and nothing
worn: a parrying item is worn by a blow that lands (ML13), and none does.
An Evade or a shield that won teaches its skill (ML20); the attacker,
a creature, learns nothing. The book's quadruped that may use its
Athletics is not built: prey is a character (DR4).

`_say_leap` says `LEAPS` to the two alone, then, won, `DOWN_UNDER` to the
target and `FELL` to the rest of the room; lost or parried, `KEEP_FEET` to
the target alone (DRD7 (3); ML5: only the fall changes what others can do);
then the lesson.

NOT HERE YET
------------
    a player's defence
                    no caller in play before DR (§12 of the
                    decomposition): ML12's choice for a character, and
                    the setting's pace under attack, are held by tests

Each task takes its line out when it lands.
"""

import re
from dataclasses import dataclass
from math import ceil
from random import randint
from typing import NamedTuple

from evennia.contrib.rpg.dice import roll
from evennia.utils import gametime, logger
from evennia.utils.utils import delay

from world import (combat_styles, distance, gear, haven, names, skill_base, skillcheck,
                   sleep, timed_actions, wounds)
from world.body import LOCATIONS, derived
from world.creature_wounds import (
    ARM_DISABLED, DAZED, DOOR_HOWS, HOW_BLOW, HOW_SHOT, LEG_DISABLED, PRONE, STUNNED,
    make_lame)

_SHIELD = "shield"

# CT2: the book's five-second round (core p. 125), a calibration constant
# that starts at 5 and is set by playtest. The beat is this over the pool's
# size. The wound modules' round constants are not it (WN3's reason).
ROUND_SECONDS = 5

_POOL = "melee_pool"


class FightingWith(NamedTuple):
    """What a body fights with (MLD6): see the module docstring."""

    style: str | None
    main: object
    second: object
    outside: tuple


class ShootingWith(NamedTuple):
    """What a body shoots with (PJD11 (3)): see the module docstring."""

    style: str
    launcher: object
    projectile: object


def _close_style(row):
    """The key of the close-combat style for a weapon row, or None."""
    for key, style in combat_styles.STYLES.items():
        if (
            not style["ranged"]
            and style["main"] == row["weapon_type"]
            and style["hand"] == row["hand"]
        ):
            return key
    return None


def _ranged_style(row):
    """The key of the ranged style for a weapon row, or None (PJD11 (3))."""
    for key, style in combat_styles.STYLES.items():
        if (
            style["ranged"]
            and style["main"] == row["weapon_type"]
            and style["hand"] == row["hand"]
        ):
            return key
    return None


def _is_type(obj, weapon_type):
    """True for a usable item whose weapon row is of `weapon_type`."""
    row = gear.weapon(obj)
    return row is not None and row["weapon_type"] == weapon_type and gear.usable(obj)


def _best_shield_style(body):
    """The style a shield alone is fought with (MLD6): the best that names one."""
    best, best_value = None, None
    for key, style in combat_styles.STYLES.items():
        if style["ranged"] or style["second"] != _SHIELD:
            continue
        value = skill_base.value_of(body, key)
        if best is None or (value is not None and (best_value is None or value > best_value)):
            best, best_value = key, value
    return best


def fighting_with(body):
    """
    What a body fights with: its own answer (MLD8; Dangerous Rooms DR-T9).

    Args:
        body (Object): a character or a creature.

    Returns:
        FightingWith: a character's from what it holds (`from_hands`); a
            creature's with its natural weapon's row as `main`, or None.
    """
    return body.fighting_with()


def from_hands(body):
    """
    The style, the main item, the second hand and what is held outside them.

    Args:
        body (Object): a body with hands, a character (`gear.held`).

    Returns:
        FightingWith: `style` a key of `combat_styles.STYLES` or None for
            Unarmed; `main` and `second` items or None; `outside` a tuple.
    """
    hands = gear.held(body)
    items = []
    for hand in gear.HANDS:
        obj = hands[hand]
        if obj is not None and obj not in items:
            items.append(obj)

    style = main = second = None
    for obj in items:
        row = gear.weapon(obj)
        if row is None or not gear.usable(obj):
            continue
        style = _close_style(row)
        if style is not None:
            main = obj
            break

    if main is not None:
        wanted = combat_styles.STYLES[style]["second"]
        if wanted is not None:
            second = next(
                (obj for obj in items if obj is not main and _is_type(obj, wanted)), None)
    else:
        main = next((obj for obj in items if _is_type(obj, _SHIELD)), None)
        if main is not None:
            style = _best_shield_style(body)

    outside = tuple(obj for obj in items if obj is not main and obj is not second)
    return FightingWith(style, main, second, outside)


def shooting_with(body):
    """
    What a body shoots with: its own answer (PJD11 (3); MLD8).

    Args:
        body (Object): a character or a creature.

    Returns:
        ShootingWith or None: a character's from what it holds
            (`launcher_from_hands`); None for a creature, which never
            shoots (PJ10 (5)).
    """
    return body.shooting_with()


def launcher_from_hands(body):
    """
    The launcher a body holds, its ranged style and what it would loose.

    Args:
        body (Object): a body with hands, a character (`gear.held`).

    Returns:
        ShootingWith or None: `style` a ranged key of
            `combat_styles.STYLES`, `launcher` the first usable launcher,
            right hand before left, and `projectile` the first item of its
            kind the body carries itself, or None; None for no usable
            launcher.
    """
    hands = gear.held(body)
    for hand in gear.HANDS:
        obj = hands[hand]
        if obj is None or not gear.usable(obj):
            continue
        row = gear.weapon(obj)
        style = _ranged_style(row) if row is not None else None
        if style is None:
            continue
        carried = gear.carried_of_kind(body, row["ammunition"])
        return ShootingWith(style, obj, carried[0] if carried else None)
    return None


def _now():
    """
    The server's runtime, `gametime.runtime()`: the fight's one reader of
    *now*, for the pool's stamp. It stands still while the server is down,
    as the wound clocks' does (HL11). Tests patch this function.
    """
    return gametime.runtime()


def pool_size(body):
    """
    The pool's ceiling: the body's own Combat Actions, and one more when
    `fighting_with` gives a second hand (ML11). Read at every call (ML6).

    Args:
        body (Object): a character or a creature.

    Returns:
        int: 0 for a body whose own is 0, which does not defend (MLD8).
    """
    own = body.combat_actions_max()
    if own == 0:
        return 0
    return own + (1 if fighting_with(body).second is not None else 0)


def beat_seconds(body):
    """
    The beat: the round over the pool's size (CT2).

    Args:
        body (Object): a character or a creature.

    Returns:
        float or None: None for a body with no pool, which has no beat.
    """
    size = pool_size(body)
    return ROUND_SECONDS / size if size else None


def actions_left(body):
    """
    The Combat Actions left now: the stored count and one for every whole
    beat since the stamp, never above the size (CT4, ML8 (3)). The stamp
    moves by the beats counted; at the ceiling the record is taken away; a
    read that changes nothing writes nothing.

    Args:
        body (Object): a character or a creature.

    Returns:
        int: the size for a body with no record; 0 for a body with no pool.
    """
    size = pool_size(body)
    if size == 0:
        return 0
    record = body.ndb.melee_pool
    if record is None:
        return size
    count, stamp = record
    beats = int((_now() - stamp) * size // ROUND_SECONDS)
    if count + beats >= size:
        body.nattributes.remove(_POOL)
        return size
    if beats > 0:
        count += beats
        body.ndb.melee_pool = (count, stamp + beats * ROUND_SECONDS / size)
    return count


def _take(body, left, count):
    """Write `left - count`, keeping the stamp, or now from a full pool."""
    record = body.ndb.melee_pool
    stamp = _now() if record is None else record[1]
    body.ndb.melee_pool = (left - count, stamp)


def spend(body):
    """
    Take one Combat Action, for an attack or a parry (CT4).

    Args:
        body (Object): a character or a creature.

    Returns:
        bool: True when one was taken; False when none was left, and
            nothing changes.
    """
    left = actions_left(body)
    if left == 0:
        return False
    _take(body, left, 1)
    return True


def forfeit(body, count):
    """
    Take `count` Combat Actions, never below 0: *Lose Balance* and a
    creature's *Stunned* (MLD7). What is left is not said.

    Args:
        body (Object): a character or a creature.
        count (int): how many the rule takes.
    """
    left = actions_left(body)
    taken = min(count, left)
    if taken > 0:
        _take(body, left, taken)


# -- the blow's modifiers (ML10, ML13, HB1, HB3) ----------------------------------

# Core p. 101: -5% a point of STR and of DEX under the weapon's row, when
# attacking and parrying with it (ML13).
MINIMUM_PENALTY = -5

# Core p. 135, *Close Combat Situational Modifiers*: *Target surprised* (HB3).
SURPRISED_BONUS = 20

# HB3's stamp: a time on `_now()`'s clock, a round long; `_surprise` writes it.
_SURPRISED = "melee_surprised_until"

_MINIMA = (("str", "str_min"), ("dex", "dex_min"))


class Modifiers(NamedTuple):
    """A blow's situational modifiers (ML10): see the module docstring."""

    attack: int
    defence: int
    helpless: bool


def _under_minimum(body, item):
    """
    The points of STR and DEX `body` lacks for `item`'s weapon row, summed.

    Each is `gear.short_of`'s (BACKLOG *Close combat's small remnants* (3)).
    Nothing to compare -- no item, no row, a minimum of None (a natural
    weapon's, OQ-DR8), no `stats` (a creature) or no such characteristic --
    is 0.
    """
    row = gear.weapon(item) if item is not None else None
    if row is None:
        return 0
    points = 0
    for key, field in _MINIMA:
        need = row[field]
        if need is not None:
            points += gear.short_of(body, key, need)
    return points


def _physical(attacker, defender, weapon, parry):
    """Each body's `physical_modifier()` (ML13): a creature's is 0 (MLD8)."""
    return attacker.physical_modifier(), defender.physical_modifier()


def _minimum(attacker, defender, weapon, parry):
    """
    -5 a point under the item's STR and DEX (core p. 101; ML13): the
    attacker's for `weapon`, the defender's for `parry`, each on its own side.
    """
    return (MINIMUM_PENALTY * _under_minimum(attacker, weapon),
            MINIMUM_PENALTY * _under_minimum(defender, parry))


def _surprised(attacker, defender, weapon, parry):
    """
    +20 to the attack on a surprised target (HB3), read from the defender's
    stamp while `_now()` is before it. The row only reads; `_surprise` writes
    the stamp, a round long, and it expires by being read (ML8 (4)).
    """
    until = getattr(defender.ndb, _SURPRISED, None)
    return (SURPRISED_BONUS if until is not None and _now() < until else 0), 0


# Core p. 135, *Close Combat Situational Modifiers*: a target prone, and
# fighting while prone (DR10 (2)).
PRONE_BONUS = 20
PRONE_PENALTY = -20


def _target_lies(attacker, defender, weapon, parry):
    """
    +20 to the attack on a body that lies, and -20 to its defence (DR10 (2)).
    It only reads `lies`, and the stamp expires by being read (ML8 (4)).
    """
    return (PRONE_BONUS, PRONE_PENALTY) if lies(defender) else (0, 0)


def _striker_lies(attacker, defender, weapon, parry):
    """-20 to the attack of a body that lies (DR10 (2))."""
    return (PRONE_PENALTY, 0) if lies(attacker) else (0, 0)


# Core p. 141, *Ranged Attack Situational Modifiers*: the three groups a
# shot reads (PJ5 (3)). Target Size: -10 a point of SIZ under 5, +10 for
# every 10 of SIZ above 20. Target Condition: helpless +10, prone -20.
# Attacker Condition: prone -20.
SIZE_SMALL = 5
SIZE_SMALL_STEP = -10
SIZE_LARGE = 20
SIZE_LARGE_STEP = 10
HELPLESS_SHOT_BONUS = 10
PRONE_SHOT_PENALTY = -20


def _target_size(attacker, defender, weapon, parry):
    """
    The target's size, to a shot's attack (core p. 141; PJ5 (3)): -10 a
    point of SIZ under 5, +10 for every whole 10 of SIZ above 20. A body
    whose `size_value()` is None is 0.
    """
    siz = defender.size_value()
    if siz is None:
        return 0, 0
    siz = int(siz)
    if siz < SIZE_SMALL:
        return SIZE_SMALL_STEP * (SIZE_SMALL - siz), 0
    if siz > SIZE_LARGE:
        return SIZE_LARGE_STEP * ((siz - SIZE_LARGE) // 10), 0
    return 0, 0


def _target_condition(attacker, defender, weapon, parry):
    """
    The target's condition, to a shot's attack (core p. 141; PJ5 (3)):
    +10 helpless, -20 lying, and the worst of them when both hold -- a
    group's terms do not add up (p. 141's note 1), and the worst is the
    one that counts (Projectile RWP-L6). It only reads.
    """
    terms = []
    if defender.is_helpless():
        terms.append(HELPLESS_SHOT_BONUS)
    if lies(defender):
        terms.append(PRONE_SHOT_PENALTY)
    return (min(terms) if terms else 0), 0


def _shooter_lies(attacker, defender, weapon, parry):
    """
    -20 to the attack of a shooter that lies (core p. 141; PJ5 (3)). The
    book sums this group (p. 141's note 2); its one term built, there is
    nothing to sum.
    """
    return (PRONE_SHOT_PENALTY, 0) if lies(attacker) else (0, 0)


# The rows that apply to a blow, summed in this order (ML10); prone's two
# last (DR10 (2)).
_ROWS = (_physical, _minimum, _surprised, _target_lies, _striker_lies)

# The rows that apply to a shot (PJ5 (3); Projectiles PJ-T21): the body's
# and the weapon's, then p. 141's three groups. None of p. 135's.
_SHOT_ROWS = (_physical, _minimum, _target_size, _target_condition, _shooter_lies)


def modifiers(attacker, defender, weapon, parry=None, shot=False):
    """
    The blow's situational modifiers (ML10, ML13, HB1, HB3), or a shot's
    (PJ5 (3)).

    Args:
        attacker (Object): who strikes.
        defender (Object): who is struck.
        weapon (Object or None): what the attacker strikes with; None unarmed.
            For a shot, the launcher.
        parry (Object or None): what the defender parries with; None for
            Evade, no defence, or a helpless defender.
        shot (bool): the act is a shot: `_SHOT_ROWS` are summed and not
            `_ROWS` (Projectiles PJ-T21).

    Returns:
        Modifiers: `attack` and `defence`, the sums of the rows; `helpless`,
            True when the blow is a critical with no roll (HB1) -- never
            for a shot.
    """
    attack = defence = 0
    for row in (_SHOT_ROWS if shot else _ROWS):
        a, d = row(attacker, defender, weapon, parry)
        attack += a
        defence += d
    return Modifiers(attack, defence, not shot and bool(defender.is_helpless()))


# -- the exchange (ML1, ML6, ML13, ML18, MLD3, MLD8) --------------------------------

# The defences a blow meets (ML-T13a; ML12's choice since ML-T17).
NONE = "none"
EVADE = "evade"
PARRY = "parry"
HELPLESS = "helpless"

# ML13, *Unarmed Combat*: empty hands, or a broken weapon alone, strike for
# 1D3, and count as Small when parried (core p. 128, *Human unarmed combat*).
UNARMED_DAMAGE = "1D3"
UNARMED_SIZE = "S"

# Core p. 128: the size categories, smallest first. A parry stops all of a
# blow at the attacker's size or above, half one size under, none below that.
SIZES = ("S", "M", "L", "H", "E")

_UNARMED = "unarmed"

# The skill an Evade won teaches (ML20). Its own name, not EVADE's value:
# the defence and the trait share a word, not a meaning.
_EVADE = "evade"

# -- the manoeuvres (ML4, CM1, MLD4, MLD5; ML-T18) --

ATTACK = "attack"
DEFENCE = "defence"

# The book's words in lower case (core pp. 132-135); the record keeps them,
# a standing list stores them, and `tactics` matches a player's words
# against them (commands/fight_commands.py).
BYPASS_PARRY = "bypass parry"
ENHANCE_PARRY = "enhance parry"
MAXIMISE_DAMAGE = "maximise damage"
IMPALE = "impale"
BYPASS_ARMOUR = "bypass armour"


class _Blow(NamedTuple):
    """
    What the manoeuvres may change, worked out after the rolls and before
    the damage and the location (core p. 132). `shift` moves the parrying
    item's size, up for *Enhance Parry* and down for *Bypass Parry*;
    `maximised` counts the weapon's dice at their top.
    """

    weapon: object
    parry: object
    parry_made: bool
    hit: bool
    critical: bool
    armoured: bool
    shift: int = 0
    maximised: int = 0
    impale: bool = False
    bypass_armour: bool = False


class Manoeuvre(NamedTuple):
    """
    One manoeuvre (ML4): its word, the list it stands in, whether it needs
    the winner's critical and stacks (core p. 132's table, read in the book,
    MLD4), the key the weapon's row must carry (`gear.IMPALE`) or None,
    whether it would change this blow, and the blow with it applied.
    """

    word: str
    side: str
    critical: bool
    stacks: bool
    needs: str | None
    changes: object
    apply: object


_DICE = re.compile(r"(\d+)D(\d+)([+-]\d+)?", re.IGNORECASE)


def _dice(text):
    """
    A damage string's dice as `(count, sides)`: "1D8+1" is (1, 8). Reads
    the form the Dice contrib rolls; raises ValueError for any other.
    """
    match = _DICE.fullmatch(text)
    if match is None:
        raise ValueError(f"not a damage roll: {text!r}")
    return int(match.group(1)), int(match.group(2))


def _damage_text(weapon):
    """The weapon's damage string, or Unarmed's (ML13)."""
    return UNARMED_DAMAGE if weapon is None else gear.weapon(weapon)["damage"]


def _steps(blow):
    """How many sizes the parrying item stands under the weapon, shifted."""
    return _size(blow.weapon) - _size(blow.parry) - blow.shift


def _parry_stops(blow):
    """A parry made that still stops something: not two steps under."""
    return blow.hit and blow.parry_made and _steps(blow) < 2


def _dice_left(blow):
    """A weapon die not yet at its top."""
    return blow.hit and blow.maximised < _dice(_damage_text(blow.weapon))[0]


MANOEUVRES = (
    Manoeuvre(BYPASS_PARRY, ATTACK, False, True, None,
              _parry_stops,
              lambda blow: blow._replace(shift=blow.shift - 1)),
    Manoeuvre(BYPASS_ARMOUR, ATTACK, True, False, None,
              lambda blow: blow.hit and blow.armoured,
              lambda blow: blow._replace(bypass_armour=True)),
    Manoeuvre(MAXIMISE_DAMAGE, ATTACK, True, True, None,
              _dice_left,
              lambda blow: blow._replace(maximised=blow.maximised + 1)),
    Manoeuvre(IMPALE, ATTACK, False, False, gear.IMPALE,
              _dice_left,
              lambda blow: blow._replace(impale=True)),
    Manoeuvre(ENHANCE_PARRY, DEFENCE, False, True, None,
              lambda blow: blow.hit and blow.parry_made and _steps(blow) > 0,
              lambda blow: blow._replace(shift=blow.shift + 1)),
)
_MANOEUVRE = {row.word: row for row in MANOEUVRES}

# MLD5's default orders: what removes the target's protection before what
# raises the damage; a row that changes nothing is passed over (MLD4).
ATTACK_ORDER = (BYPASS_PARRY, BYPASS_ARMOUR, MAXIMISE_DAMAGE, IMPALE)
DEFENCE_ORDER = (ENHANCE_PARRY,)

# MLD5: the words a player named for each list, at `db.tactics_attack` and
# `db.tactics_defence`; missing is the default order.
_STANDING = {ATTACK: "tactics_attack", DEFENCE: "tactics_defence"}


def standing_words(body, side):
    """
    A body's standing list for one side, as the book's words in order
    (CM1, MLD5): the words it named first, then the rest of the default
    order. The full order is worked out here, at the read, so a row added
    later falls in where the default has it. A stored word that is no row
    of this side is passed over, so a renamed or removed row never breaks
    an exchange.

    Args:
        body (Object): a character or a creature.
        side (str): ATTACK or DEFENCE.

    Returns:
        tuple[str]: every word of the side, each once.
    """
    order = ATTACK_ORDER if side == ATTACK else DEFENCE_ORDER
    named = [word for word in (body.attributes.get(_STANDING[side]) or ())
             if word in order]
    return tuple(named) + tuple(word for word in order if word not in named)


def set_standing(body, side, words):
    """
    Store the words a body named for one list (MLD5), in the order named.
    The caller has matched them to the book's words and refused unknown
    words, the other list's and the same word twice: `tactics` does, and
    is the one caller. A change is read at the next exchange (ML6).

    Args:
        body (Object): the body.
        side (str): ATTACK or DEFENCE.
        words (iterable[str]): the book's words, in the order named.
    """
    body.attributes.add(_STANDING[side], tuple(words))


def _standing_list(body, side):
    """The rows a body's standing list gives, in order (CM1, MLD5)."""
    return tuple(_MANOEUVRE[word] for word in standing_words(body, side))


def _allowed(row, blow, taken):
    """Whether `row` may be taken on this blow, with `taken` already taken."""
    if row.critical and not blow.critical:
        return False
    if row.needs is not None and (
            blow.weapon is None or row.needs not in gear.weapon(blow.weapon)["manoeuvres"]):
        return False
    if row.word in taken and not row.stacks:
        return False
    return bool(row.changes(blow))


def _choose(rows, blow, levels):
    """
    MLD4's selection: for every level won, the list read from the top and
    the first row allowed applied. A level with nothing allowed is lost,
    with no line (ML4). Answers `(blow, taken)`, the words in order.
    """
    taken = []
    for _ in range(levels):
        for row in rows:
            if _allowed(row, blow, taken):
                blow = row.apply(blow)
                taken.append(row.word)
                break
    return blow, tuple(taken)


# -- the fumble table (ML9, MLD7; ML-T20) --

# Core p. 130, *Close Combat Fumble Table*: the book's words in lower case.
FALTER = "falter"
DROP_WEAPON = "drop weapon"
LOSE_BALANCE = "lose balance"
DAMAGE_WEAPON = "damage weapon"
STUMBLE = "stumble"
LOSE_ARMOUR = "lose armour"
HIT_ALLY = "hit ally"
UNLUCKY = "unlucky"
DOOMED = "doomed"

# Core p. 130, *Natural Weapon Fumbles*: a creature's (DR8 (4); DR-T25).
# *Hit Ally* is the close combat table's word.
HESITATE = "hesitate"
NUMB_LIMB = "numb limb"
ENTANGLE_SELF = "entangle self"
DAMAGE_LIMB = "damage limb"
SPRAWL = "sprawl"
INJURE_LIMB = "injure limb"
FATED = "fated"
CURSED = "cursed"

# Core p. 131, *Ranged Weapon Fumbles*: a shot's (PJ10 (2), (3); Projectiles
# PJ-T22). *Drop Weapon*, *Damage Weapon* and *Hit Ally* are the close
# combat table's words.
DISORIENTED = "disoriented"
SNARE_WEAPON = "snare weapon"
LOSE_WEAPON = "lose weapon"
MISFIRE = "misfire"
BEDEVILLED = "bedevilled"
DAMNED = "damned"

# Which table a body rolls, its `fumble_table()` (DR-T25).
CLOSE = "close"
NATURAL = "natural"

# A row's line, to the two in the exchange (ML5) unless the row says the room:
# no number in any. No line opens with `$You(fumbler)` and has `$your(fumbler)`:
# the others would read the fumbler's name twice. `{item}` is named to each
# reader.
FALTERED = "$You(fumbler) $conj(falter, fumbler) and $conj(lose, fumbler) the moment."
OFF_BALANCE = "$You(fumbler) $conj(stumble, fumbler), off balance."
DROPPED = ("$You(fumbler) $conj(lose, fumbler) hold of the {item}, "
           "and it falls to the ground.")
JARRED = "The {item} jars hard in $your(fumbler) grip."
LOOSENED = "A strap gives, and $you(fumbler) $conj(lose, fumbler) a piece of armour."
# *Hit Ally* on oneself (ML-T22), to the room; the glance when the armour
# took it all. The reflexive through `$pron`, never the name twice.
HIT_SELF = ("$You(fumbler) $conj(catch, fumbler) $pron(yourself, fumbler) "
            "with a wild stroke.")
HIT_SELF_GLANCES = ("$You(fumbler) $conj(catch, fumbler) $pron(yourself, fumbler) "
                    "with a wild stroke, but the blow glances off.")
# A creature's rows (DR-T25): *Hesitate* and *Entangle Self* to the two,
# its *Hit Ally* to the room, a wrench that no armour takes.
HESITATED = "$You(fumbler) $conj(hesitate, fumbler) and $conj(lose, fumbler) the moment."
TRIPPED = "$You(fumbler) $conj(trip, fumbler) over $pron(yourself, fumbler)."
WRENCHED = ("$You(fumbler) $conj(wrench, fumbler) $pron(yourself, fumbler) "
            "with a wild twist.")
# A shot's rows (PJ-T22's STOPP 0, val 6): *Disoriented*, *Snare Weapon*
# and *Lose Weapon* to the two; *Misfire* to the room, as `HIT_SELF`, with
# its glance. *Drop Weapon* and *Damage Weapon* say the close table's lines.
LOST_MARK = "$You(fumbler) $conj(lose, fumbler) sight of the mark."
SNARED = "The {item} tangles in $your(fumbler) hand."
SNAPPED = "The cord of the {item} snaps."
MISFIRED = ("$You(fumbler) $conj(catch, fumbler) $pron(yourself, fumbler) "
            "with the shot.")
MISFIRED_GLANCES = ("$You(fumbler) $conj(catch, fumbler) $pron(yourself, fumbler) "
                    "with the shot, but it glances off.")
# A blow on oneself's line, and the one said when the armour took it all.
_GLANCES = {HIT_SELF: HIT_SELF_GLANCES, MISFIRED: MISFIRED_GLANCES}
# A weapon or a parrying item the exchange broke (ML13, ML19), to the two.
GIVES_WAY = "The {item} cracks and gives way."

# A guard, not a rule: the most dice one fumble may roll on the table, every
# roll again and every roll inside *Unlucky* and *Doomed* counted. At most
# fourteen faces in twenty are rolled again today -- a body with no pool,
# nothing in the hand and no armour -- so a hundred misses in a row come
# about once in 10^15 fumbles; the ranged table rolls at most thirteen again,
# for a shooter whose launcher the shot broke. The guard is for a die patched
# to one face.
FUMBLE_ROLLS = 100


class _Fumbled(NamedTuple):
    """
    Who fumbled and with what (ML9): the body, the other in the exchange,
    the action (ATTACK, PARRY or EVADE), and the item that fumbled -- the
    weapon for an attack, the parrying item for a parry, None for an
    Evade or empty hands -- and the other's parrying item when the other
    parried this body's attack, else None (*Damage Weapon*, ML-T21); and
    whether the act was a shot, which chooses the Ranged Weapon Fumbles
    (PJ10 (2); Projectiles PJ-T22).
    """

    body: object
    other: object
    action: str
    item: object
    against: object = None
    shot: bool = False


class FumbleRow(NamedTuple):
    """
    One row of the table (ML9): its word, the faces of the 1D20 it covers,
    how many rolls it asks for instead of an effect (2 for *Unlucky*, 3 for
    *Doomed*, else 0), whether it can apply to this fumble and what it does
    -- both None for a row not built -- and its line and whether the room
    reads it (ML5).
    """

    word: str
    low: int
    high: int
    again: int
    applies: object
    apply: object
    line: str | None
    to_room: bool


class SelfBlow(NamedTuple):
    """
    *Hit Ally*'s blow on the fumbler while PV1 stands (ML9, ML-T22): rolled
    when the row is taken, its door opened by `exchange` after the target's
    (ML6). The location, the damage rolled, the armour there and what got
    through; `outcome`, the door's answer, None until it is opened or when
    nothing got through.
    """

    location: str
    rolled: int
    armour: int
    through: int
    outcome: dict | None = None


def _fumble_die(sides):
    """The fumble's own die, the table's 1D20 and *Lose Balance*'s 1D3. Tests patch this."""
    return randint(1, sides)


def _wound_die(sides):
    """A wound's own die, *Stunned*'s 1D3 and a Serious Wound's (ML14, ML18). Tests patch this."""
    return randint(1, sides)


def _leap_die(sides):
    """The leap's own die, its 1D3 (core p. 137; DR-T22). Tests patch this."""
    return randint(1, sides)


def _has_pool(fumbled):
    """A body with a pool, and so a beat (`beat_seconds` is None without one)."""
    return pool_size(fumbled.body) > 0


def _falter(fumbled):
    """*Falter*: the next attack put off a beat; defence does not read it (MLD7)."""
    _put_off(fumbled.body, 1)


def _lose_balance(fumbled):
    """*Lose Balance*: 1D3 Combat Actions from the pool, defence with them (MLD7)."""
    forfeit(fumbled.body, _fumble_die(3))


def _in_hand(fumbled):
    """The item that fumbled, still held and usable (MLD1, ML-T21)."""
    item = fumbled.item
    return (item is not None and gear.usable(item)
            and item in gear.held(fumbled.body).values())


def _drops(fumbled):
    """*Drop Weapon* applies: an item in the hand, not a shield, and a room (MLD1)."""
    return (fumbled.body.location is not None and _in_hand(fumbled)
            and not _is_type(fumbled.item, _SHIELD))


def _drop_weapon(fumbled):
    """*Drop Weapon*: the item to the ground of the room, for anyone (MLD1, PV4)."""
    if not fumbled.item.move_to(fumbled.body.location, quiet=True):
        logger.log_err(f"fight: a dropped weapon stayed with {fumbled.body.dbref}")


def _damage_weapon(fumbled):
    """
    *Damage Weapon*: the dice of the other's parrying item when it parried,
    the item's own otherwise, to its Hit Points past its Armour Points
    (core p. 130; OQ-ML6). No Damage Modifier and no manoeuvre.
    """
    striking = fumbled.against if fumbled.against is not None else fumbled.item
    gear.damage_weapon(fumbled.item, _weapon_damage(striking), ignore_ap=True)


def _always(fumbled):
    """*Stumble* applies to every fumble, a body that lies among them (DR-T21)."""
    return True


def _stumble(fumbled):
    """
    *Stumble* (core p. 130; DR10 (5); DR-T21): the 1D3 Combat Actions the
    row forfeits, rolled now in the table's order, as its answer. The fall
    is `exchange`'s, after every door (ML6).
    """
    return _fumble_die(3)


def _wears_armour(fumbled):
    """*Lose Armour* applies: a piece on some Hit Location (MLD1)."""
    return any(gear.armour_piece_at(fumbled.body, where) for where in LOCATIONS)


def _lose_armour(fumbled):
    """
    *Lose Armour*: a Hit Location rolled, again while no piece is there
    (core p. 130), and its outermost piece taken off, quietly; the bearer
    keeps it (MLD1). Past `FUMBLE_ROLLS` dice, logged and nothing taken.
    """
    for _ in range(FUMBLE_ROLLS):
        piece = gear.armour_piece_at(
            fumbled.body, wounds.location_for(_fumble_die(20)))
        if piece is not None:
            piece.remove(fumbled.body, quiet=True)
            return
    logger.log_err(f"fight: no piece of armour found in {FUMBLE_ROLLS} "
                   f"rolls for {fumbled.body.dbref}")


def _hits_self(fumbled):
    """
    *Hit Ally* applies while player against player is shut (PV1): the book's
    *if no ally within reach, hit self instead* (ML9). The day PV1 opens the
    row needs its ally, which is not built, so it is rolled again.
    """
    return not haven.pvp_open()


def _hit_self(fumbled):
    """
    *Hit Ally* on oneself (core p. 130; ML9): a blow's damage -- the item
    that fumbled if it is still in the hand and usable, else Unarmed's 1D3,
    and the Damage Modifier, never below 0 -- on a Hit Location rolled on
    the fumble's own die, less the body's armour there. No manoeuvre, no
    parry, no wear. Rolled now, in the table's order; the door is
    `exchange`'s, after the target's (ML6).
    """
    body = fumbled.body
    striking = fumbled.item if _in_hand(fumbled) else None
    rolled = max(0, _weapon_damage(striking) + _damage_modifier(body))
    location = wounds.location_for(_fumble_die(20))
    armour = body.armour_at(location)
    return SelfBlow(location, rolled, armour, max(0, rolled - armour))


def _wrench_self(fumbled):
    """
    A creature's *Hit Ally* (core p. 130; DR8 (4); DR-T25): always on
    itself, PV1 being a player's, *from wrenching a random location*. The
    body's natural weapon as `fighting_with` answers it -- whatever the
    action, an Evade's too -- else Unarmed's 1D3, and the Damage Modifier,
    never below 0; a location on the fumble's own die. A wrench is no blow,
    so no armour takes any of it. Rolled now, in the table's order; the
    door is `exchange`'s, after the target's (ML6).
    """
    body = fumbled.body
    rolled = max(0, _weapon_damage(fighting_with(body).main) + _damage_modifier(body))
    location = wounds.location_for(_fumble_die(20))
    return SelfBlow(location, rolled, 0, rolled)


def _disorient(fumbled):
    """
    *Disoriented* (core p. 131; PJ10 (3)): the next attack put off a beat,
    *Falter*'s form; defence does not read the hold. The load and the aim
    are lost by the loosing itself, as at every shot (`_beat`, `disengage`;
    PJ-T22's STOPP 0, val 2), and the fight goes on.
    """
    _put_off(fumbled.body, 1)


def _snap(fumbled):
    """
    *Lose Weapon* (core p. 131; PJ10 (3)): the cord snaps, the launcher's
    condition to 0 by `apply_wear`, which logs the break. Still held, not
    usable (`gear.usable`), and `repair` mends it (GR24): no state of its
    own.
    """
    fumbled.item.apply_wear(fumbled.item.condition)


def _damage_launcher(fumbled):
    """
    A shot's *Damage Weapon* (core p. 131; PJ10 (3)): the launcher's own
    dice, whatever parried the shot, to its Hit Points ignoring its Armour
    Points, as the close table's row (PJ-T22's STOPP 0, val 3). No Damage
    Modifier: it is the bearer's, not the item's.
    """
    gear.damage_weapon(fumbled.item, _weapon_damage(fumbled.item), ignore_ap=True)


def _misfire(fumbled):
    """
    *Misfire* (core p. 131; PJ10 (3)): the shot's damage on the shooter --
    the launcher's dice, and the Damage Modifier where its row says so
    (`_adds_modifier`), never below 0 -- on a Hit Location rolled on the
    fumble's own die, less the body's armour there. The shot was loosed, so
    the launcher's dice whether or not it is still in the hand. No
    manoeuvre, parry or wear. Rolled now, in the table's order; the door is
    `exchange`'s, after the target's, handed `HOW_SHOT` (ML6; PJ-T22).
    """
    body = fumbled.body
    rolled = _weapon_damage(fumbled.item)
    if _adds_modifier(fumbled.item, True):
        rolled += _damage_modifier(body)
    rolled = max(0, rolled)
    location = wounds.location_for(_fumble_die(20))
    armour = body.armour_at(location)
    return SelfBlow(location, rolled, armour, max(0, rolled - armour))


FUMBLES = (
    FumbleRow(FALTER, 1, 3, 0, _has_pool, _falter, FALTERED, False),
    FumbleRow(DROP_WEAPON, 4, 6, 0, _drops, _drop_weapon, DROPPED, True),
    FumbleRow(LOSE_BALANCE, 7, 9, 0, _has_pool, _lose_balance, OFF_BALANCE, False),
    FumbleRow(DAMAGE_WEAPON, 10, 12, 0, _in_hand, _damage_weapon, JARRED, False),
    FumbleRow(STUMBLE, 13, 14, 0, _always, _stumble, None, False),
    FumbleRow(LOSE_ARMOUR, 15, 16, 0, _wears_armour, _lose_armour, LOOSENED, False),
    FumbleRow(HIT_ALLY, 17, 18, 0, _hits_self, _hit_self, HIT_SELF, True),
    FumbleRow(UNLUCKY, 19, 19, 2, None, None, None, False),
    FumbleRow(DOOMED, 20, 20, 3, None, None, None, False),
)
# Core p. 130, *Natural Weapon Fumbles* (DR8 (4); DR-T25): the three rows
# that speak of a limb are not built and are rolled again.
NATURAL_FUMBLES = (
    FumbleRow(HESITATE, 1, 3, 0, _has_pool, _falter, HESITATED, False),
    FumbleRow(NUMB_LIMB, 4, 6, 0, None, None, None, False),
    FumbleRow(ENTANGLE_SELF, 7, 9, 0, _has_pool, _lose_balance, TRIPPED, False),
    FumbleRow(DAMAGE_LIMB, 10, 12, 0, None, None, None, False),
    FumbleRow(SPRAWL, 13, 14, 0, _always, _stumble, None, False),
    FumbleRow(INJURE_LIMB, 15, 16, 0, None, None, None, False),
    FumbleRow(HIT_ALLY, 17, 18, 0, _always, _wrench_self, WRENCHED, True),
    FumbleRow(FATED, 19, 19, 2, None, None, None, False),
    FumbleRow(CURSED, 20, 20, 3, None, None, None, False),
)
# Core p. 131, *Ranged Weapon Fumbles* (PJ10 (2), (3); Projectiles PJ-T22):
# a shot's, chosen by the act. *Hit Ally* is not built -- nothing names an
# ally, with player against player shut or open -- and is rolled again.
RANGED_FUMBLES = (
    FumbleRow(DISORIENTED, 1, 3, 0, _has_pool, _disorient, LOST_MARK, False),
    FumbleRow(DROP_WEAPON, 4, 6, 0, _drops, _drop_weapon, DROPPED, True),
    FumbleRow(SNARE_WEAPON, 7, 9, 0, _has_pool, _lose_balance, SNARED, False),
    FumbleRow(LOSE_WEAPON, 10, 12, 0, _in_hand, _snap, SNAPPED, False),
    FumbleRow(DAMAGE_WEAPON, 13, 14, 0, _in_hand, _damage_launcher, JARRED, False),
    FumbleRow(HIT_ALLY, 15, 16, 0, None, None, None, False),
    FumbleRow(MISFIRE, 17, 18, 0, _always, _misfire, MISFIRED, True),
    FumbleRow(BEDEVILLED, 19, 19, 2, None, None, None, False),
    FumbleRow(DAMNED, 20, 20, 3, None, None, None, False),
)


def _table_of(body, shot=False):
    """
    The table a fumble rolls, read from the module now, so a test may plant
    a row: the Ranged Weapon Fumbles for a shot, chosen by the act and not
    by the body (PJ10 (2); PJ-T22), else the body's `fumble_table()`
    (DR-T25).
    """
    if shot:
        return RANGED_FUMBLES
    which = body.fumble_table()
    if which == CLOSE:
        return FUMBLES
    if which == NATURAL:
        return NATURAL_FUMBLES
    raise ValueError(f"no fumble table {which!r}")


def _fumble_row(die, table=None):
    """The row a face of the 1D20 falls on, in `table` (the close combat one)."""
    for row in FUMBLES if table is None else table:
        if row.low <= die <= row.high:
            return row
    raise ValueError(f"no fumble row for {die}")


def _roll_fumble(fumbled):
    """
    Roll the fumble's table (`_table_of`; ML9, DR-T25, PJ-T22) and carry
    out what it gives. Nothing for a body that rolls none (ML9). A row not
    built, or one that cannot apply, is rolled again; *Unlucky* and
    *Doomed* ask for two and three rows, and a 19 or a 20 among those is
    rolled again (p. 130). Past `FUMBLE_ROLLS` dice the rest is dropped and
    logged: the fumble keeps what it did.

    Returns:
        tuple: `(words, blows)` -- the words rolled and carried out, in
            order, *unlucky* and *doomed* among them; and what the rows
            carried out answered, in order: a `SelfBlow` for each *Hit
            Ally* and *Misfire*, whose door is the caller's (ML6), and the 1D3 for each
            *Stumble* and *Sprawl*, whose fall is the caller's (DR-T21).
    """
    if not fumbled.body.rolls_fumble_table():
        return (), ()
    table = _table_of(fumbled.body, fumbled.shot)
    taken, blows = [], []
    owed, inside = 1, False
    for _ in range(FUMBLE_ROLLS):
        if not owed:
            break
        row = _fumble_row(_fumble_die(20), table)
        if row.again:
            if not inside:
                taken.append(row.word)
                owed, inside = row.again, True
            continue
        if row.apply is None or not row.applies(fumbled):
            continue
        done = row.apply(fumbled)
        if done is not None:
            blows.append(done)
        taken.append(row.word)
        owed -= 1
    else:
        if owed:
            logger.log_err(f"fight: the fumble table gave no row in {FUMBLE_ROLLS} "
                           f"rolls for {fumbled.body.dbref}")
    return tuple(taken), tuple(blows)


def _land(body, room, blows, how=None):
    """
    Open the fumbler's door for each blow on itself that got through (ML-T22),
    `made` None: a fumble is no successful roll, so no Resilience test
    (OQ-WN1). Only while the body stands in the exchange's room: a death
    moves it, and a second blow would wound a new life. `how`, the door's
    word, is handed only when given: `HOW_SHOT` for a shot's *Misfire*
    (PJ-T22); a blow on oneself leaves it out, the door's *blow*. Answers
    the blows with each door's answer in `outcome`.
    """
    word = {} if how is None else {"how": how}
    landed = []
    for blow in blows:
        if blow.through > 0 and body.location == room:
            blow = blow._replace(outcome=body.apply_health_damage(
                blow.through, location=blow.location, source=body, made=None,
                quiet_clock=True, **word))
        landed.append(blow)
    return tuple(landed)


# Rows 15 and 16 both name a leg on a body with General Hit Points (DR11 (3)).
_LAMING = (LEG_DISABLED, ARM_DISABLED)


def _shaken(body, room, outcome):
    """
    What one door's answer does to its body's next blows (ML-T23, DR-T23).
    Of a creature's `effects` (ML18, DR11 (2), (3)): *Stunned* forfeits 1D3
    Combat Actions, the pool and the defence with it (MLD7); `dazed` puts
    its next attack off 1D3 beats, defence untouched, *Falter*'s form;
    `leg_disabled` and `arm_disabled` leave it lame
    (`creature_wounds.make_lame`) and spend the leap its fight has not yet
    made. `prone` is what fells a body, read after this (`_table_fells`);
    `knocked_back` and `drops_held` are read and do nothing: a room has no
    distance, and a creature holds nothing. Each Serious Wound among a
    character's `wounds` puts its next blow off 1D3 beats, defence
    untouched (ML14), whatever made it -- a blow on oneself too. Nothing
    for no answer, a blow that kills, or a body no longer in the exchange's
    room: a death moves it, as in `_land`.
    """
    if outcome is None or outcome.get("dies") or not body.pk or body.location != room:
        return
    effects = outcome.get("effects", ())
    if STUNNED in effects:
        forfeit(body, _wound_die(3))
    if DAZED in effects:
        _put_off(body, _wound_die(3))
    if any(key in effects for key in _LAMING):
        make_lame(body)
        intent = intent_of(body)
        if intent is not None:
            intent.leap = False
    for wound in outcome.get("wounds", ()):
        if wound["level"] == wounds.SERIOUS:
            _put_off(body, _wound_die(3))


class Exchange(NamedTuple):
    """
    One blow between two bodies (ML-T13a), and what it taught each (ML-T13b):
    see the module docstring.
    """

    style: str | None
    weapon: object
    defence: str
    parry: object
    modifiers: Modifiers
    attack: dict | None
    defended: dict | None
    winner: str | None
    levels: int
    hit: bool
    location: str | None
    rolled: int
    parried: int
    armour: int
    through: int
    outcome: dict | None
    attacker_improved: dict | None
    defender_improved: dict | None
    manoeuvres: tuple = ()
    attacker_fumbles: tuple = ()
    defender_fumbles: tuple = ()
    attacker_blows: tuple = ()
    defender_blows: tuple = ()
    fell: tuple = ()
    knockback: dict | None = None
    aim_broken: bool = False
    shot: bool = False
    senseless: bool = False
    woke: bool = False


# The rows whose answer is a `SelfBlow` (ML-T22, DR-T25, PJ-T22).
_SELF_BLOWS = (HIT_ALLY, MISFIRE)


def _sorted(words, answers):
    """
    A table's answers by row (DR-T21): the `SelfBlow`s of *Hit Ally* and of
    a shot's *Misfire* (PJ-T22), and the 1D3 of *Stumble* and of a
    creature's *Sprawl* (DR-T25), each in order, read off the words, which
    name every row that answered.
    """
    blows, stumbles = [], []
    answering = [word for word in words if word in _SELF_BLOWS + (STUMBLE, SPRAWL)]
    for word, answer in zip(answering, answers):
        (blows if word in _SELF_BLOWS else stumbles).append(answer)
    return tuple(blows), tuple(stumbles)


def _knockback_due(rolled, size):
    """
    *Knockback* is called for (core p. 137; DR10 (6)): the damage as rolled
    is more than the SIZ. None for a SIZ is no call.
    """
    return size is not None and rolled > size


def _stands_here(body, room, died):
    """A body that may still fall: not killed by a door, in the room, not helpless."""
    return not died and body.pk and body.location == room and not body.is_helpless()


def _table_fells(outcome):
    """Whether a door's answer holds a creature's table's `prone` (DR10 (5); DR-T23)."""
    return outcome is not None and PRONE in outcome.get("effects", ())


def _leg_fells(outcome):
    """
    Whether a door's answer holds a character's leg made useless by a
    Serious Wound or that takes a Major Wound (core pp. 145-146; DR11 (4);
    DR-T24). A Serious Wound resisted, or with no test, leaves the leg's
    use and fells no one.
    """
    return outcome is not None and any(
        wound["location"] in wounds.LEGS
        and (wound["level"] == wounds.MAJOR or wound["state"] == wounds.DISABLED)
        for wound in outcome.get("wounds", ()))


def _fells(outcome):
    """
    Whether a door's answer fells its body: a creature's table's `prone`
    or a character's leg. One answer never holds both -- a creature's has
    `effects`, a character's `wounds`.
    """
    return _table_fells(outcome) or _leg_fells(outcome)


def _dies(outcomes):
    """Whether any door's answer among `outcomes` is a death."""
    return any(outcome and outcome.get("dies") for outcome in outcomes)


def _felled(body, extra):
    """
    Lay a body down, quietly (DR-T21): `fall`, and whether it stood, so that
    `_say` tells the room. A body that lay already forfeits again in silence.
    """
    stood = not lies(body)
    fall(body, extra, quiet=True)
    return stood


def _skill_value(body, style, weapon=None):
    """
    The value a body rolls with a style, or Unarmed for None. A style is made
    a trait at its first use (BD3); `value_of` then reads it. A natural
    weapon's row gives its own `skill` (Combat Design DR8 (2)).
    """
    row = gear.weapon(weapon) if weapon is not None else None
    if row is not None and row.get("skill") is not None:
        return row["skill"]
    if style is None:
        return skill_base.value_of(body, _UNARMED)
    skill_base.ensure_style(body, style)
    return skill_base.value_of(body, style)


def _size(item):
    """The index in `SIZES` of an item's row, or of Unarmed for None (ML13)."""
    return SIZES.index(UNARMED_SIZE if item is None else gear.weapon(item)["size"])


def _parry_with(held, weapon, shot=False):
    """
    What parries `weapon` (ML12): the larger of the style's main item and
    its second hand, the main one when they are the same size; None, for
    an Evade, when the hands hold nothing the style covers or that item is
    two sizes or more under the attacking weapon (core pp. 129, 136). A
    parry that stops half is a parry. Reads nothing but its arguments.

    A parry is rolled with the style's skill, so a body with no style
    Evades: a creature, whose natural weapons are no style (DR8 (3): a
    creature never parries; DR-T17 found the bite chosen and the roll
    given None).

    A shot is parried only by an item whose row has `parries_ranged` (PJ5
    (1); core p. 106, p. 140): the target shield. The sizes are read as for
    a blow, a launcher's size being its ammunition's.
    """
    if held.style is None:
        return None
    items = [obj for obj in (held.main, held.second) if obj is not None]
    if shot:
        items = [obj for obj in items if gear.weapon(obj)["parries_ranged"]]
    if not items:
        return None
    item = max(items, key=_size)
    if _size(weapon) - _size(item) >= 2:
        return None
    return item


def _defence(defender, weapon, shot=False):
    """
    The defence `weapon` meets, chosen before the die (ML12, MLD3), as
    `(defence, parry, style)`: HELPLESS, which spends nothing; NONE, which
    spends nothing, for a body that `lies` with no item to parry with, since
    it has no Evade (DR10 (2)); NONE when no Combat Action is left; PARRY
    with the item `_parry_with` gives; else EVADE. PARRY and EVADE have
    spent their Combat Action, and a parry
    spends it whether or not the blow misses (core p. 128: a parry declared
    ahead *cannot be converted back*; p. 129's choice to withhold one is a
    player's, and the defence here has no player). `shot` reads the parry
    by a shot's rule (`_parry_with`; PJ5 (1)).
    """
    if defender.is_helpless():
        return HELPLESS, None, None
    held = fighting_with(defender)
    item = _parry_with(held, weapon, shot)
    if item is None and lies(defender):
        return NONE, None, None
    if not spend(defender):
        return NONE, None, None
    if item is not None:
        return PARRY, item, held.style
    return EVADE, None, None


def _surprise(defender, defence):
    """
    HB3 and CT6 (ML-T24): a body whose slot holds anything but an attack,
    met by an exchange that is not a helpless body's critical, is surprised
    for a round -- `_SURPRISED`, which `_surprised` reads as +20 to its
    attacker, and a hold to the same time, so it only defends (MLD7) --
    and its chore is broken off with the chore's own line (D7, ML19). An
    empty slot is a body that sees the blow coming; a body attacking has
    an intent (`intent_of`, the one reader of an attack in the slot); a sleep
    and a collapse are HELPLESS and run on. The slot is empty after,
    so a second blow in the round writes nothing and the round is never
    stretched. A body that cannot be surprised -- a creature, whose slot
    holds a flight and never a chore (DR9 (3); Dangerous Rooms DR-T13) --
    answers `may_be_surprised()` False, and nothing is read or written.
    """
    if not defender.may_be_surprised():
        return
    if (defence == HELPLESS or timed_actions.is_busy(defender) is None
            or intent_of(defender) is not None):
        return
    until = _now() + ROUND_SECONDS
    setattr(defender.ndb, _SURPRISED, until)
    _hold_until(defender, until)
    timed_actions.interrupt(defender)


def _automatic_critical(target):
    """
    The made roll a helpless body's door is handed (HB1, ML18): a critical at
    the top of the band for `target`, in `skill_check`'s keys. No die is rolled.
    """
    made = max(1, ceil(target / 10))
    return {"result": skillcheck.CRITICAL, "success": True, "roll": made,
            "target": target, "margin": target - made, "crit_score": max(0, target // 10)}


def _one_roll(text, maximised):
    """
    One roll of `text` through the Dice contrib, every die rolled, the
    first `maximised` of them then taken at their top (core p. 134).
    """
    count, sides = _dice(text)
    result, _, _, rolls = roll(text, return_tuple=True)
    top = min(maximised, count)
    return result - sum(rolls[:top]) + top * sides


def _weapon_damage(weapon, maximised=0, impale=False):
    """
    The weapon's damage dice rolled, or Unarmed's 1D3 (ML13); with
    *Maximise Damage* that many dice at their top, with *Impale* rolled
    twice and the higher taken (core p. 134). The Damage Modifier is not
    here: it is rolled once, apart.
    """
    text = _damage_text(weapon)
    damage = _one_roll(text, maximised)
    if impale:
        damage = max(damage, _one_roll(text, maximised))
    return damage


def _damage_modifier(body):
    """
    The body's Damage Modifier rolled (core pp. 10-11), negative when its sign
    is; 0 for +0 or a body without the characteristics.
    """
    numbers = derived(body)
    if numbers is None:
        return 0
    sign, dice, sides = numbers["damage_modifier"]
    if dice == 0:
        return 0
    return sign * roll(dice, sides)


def _adds_modifier(weapon, shot):
    """
    Whether the attacker's Damage Modifier is added (core p. 141; PJ5 (1)):
    always to a blow; to a shot only where the launcher's row says so.
    """
    return not shot or bool(gear.weapon(weapon)["damage_modifier"])


def _parried(rolled, weapon, parry, shift=0):
    """
    What a parry made takes off the damage, by the two sizes (core p. 129):
    all at the attacker's size or above, half (rounded up) one under, none
    two or more under. `shift` moves the parrying item's size: up for
    *Enhance Parry*, down for *Bypass Parry* (core pp. 133, 135).
    """
    steps = _size(weapon) - _size(parry) - shift
    if steps <= 0:
        return rolled
    if steps == 1:
        return -(-rolled // 2)
    return 0


def exchange(attacker, defender, how=HOW_BLOW, aimed=0):
    """
    One blow between two bodies, resolved in one synchronous call (ML1, ML6).

    Args:
        attacker (Object): who strikes.
        defender (Object): who is struck.
        how (str): the act, in the door's words: `HOW_BLOW` when not given,
            `HOW_SHOT` for a shot (PJ5; PJD3). It is handed to the door.
        aimed (int): the beats an aim counted before this shot (PJ4 (5);
            PJ-T20b): `aim_bonus` is added to the value. The beat and the
            free exchange hand it only when it is above nothing.

    Returns:
        Exchange or None: None, and nothing written, when the attacker has
            nothing to strike with (DR8 (2)), no usable launcher or nothing
            to loose for a shot (PJ-T10), or no Combat Action left; else the
            record the lines are written from.

    Raises:
        ValueError: for a word the door does not take, before anything is
            read or written.
    """
    if how not in DOOR_HOWS:
        raise ValueError(f"exchange: not an act: {how!r}")
    shot = how == HOW_SHOT
    if shot:
        # PJ5 (1): the launcher and its ranged style (PJ-T8's reader).
        shooting = shooting_with(attacker)
        # PJ4 (4), PJ9: the projectile read again here, at the loosing; a
        # shot with none is no shot and costs nothing (PJ-T10).
        if shooting is None or shooting.projectile is None:
            return None
        style, weapon = shooting.style, shooting.launcher
    else:
        held = fighting_with(attacker)
        style, weapon = held.style, held.main
        # DR8 (2): a creature with no natural weapon has nothing in hand and
        # no Unarmed. `value_of` writes nothing; `ensure_style` waits for the
        # roll.
        if weapon is None and skill_base.value_of(attacker, _UNARMED) is None:
            return None
    if not spend(attacker):
        return None
    room = attacker.location
    defence, parry, parry_style = _defence(defender, weapon, shot)
    # HB3, CT6: a body caught at a chore, before the modifiers, so this
    # blow has the +20 too, and before the door (ML6).
    _surprise(defender, defence)
    mods = modifiers(attacker, defender, weapon, parry, shot)
    value = _skill_value(attacker, style, weapon)
    if aimed:
        # PJ4 (5), core p. 140: the skill's own critical range, before the
        # modifiers, for each beat aimed.
        value = int(value) + aim_bonus(value, aimed)

    attack = defended = made = None
    # HB1 is a blow's: a shot at a helpless body is rolled, with the +10
    # `_target_condition` gives, as against no defence (PJ5 (3)).
    if defence == HELPLESS and not shot:
        made = _automatic_critical(int(value) + mods.attack)
        hit, winner = True, skillcheck.ATTACKER
        levels = skillcheck.compare_levels(skillcheck.CRITICAL, skillcheck.FAILURE)["levels"]
    elif defence == EVADE:
        contest = skillcheck.opposed_check(
            value, defender.evade_value(), mods.attack, mods.defence)
        attack, defended = contest["attacker"], contest["defender"]
        hit = contest["winner"] == skillcheck.ATTACKER
        winner = None if contest["winner"] == skillcheck.STALEMATE else contest["winner"]
        levels = skillcheck.compare_levels(attack["result"], defended["result"])["levels"]
    else:
        attack = skillcheck.skill_check(value, mods.attack)
        if defence == PARRY:
            defended = skillcheck.skill_check(
                _skill_value(defender, parry_style), mods.defence)
        compared = skillcheck.compare_levels(
            attack["result"], defended["result"] if defended else skillcheck.FAILURE)
        hit, winner, levels = attack["success"], compared["winner"], compared["levels"]
    if made is None:
        made = attack

    parry_made = defence == PARRY and defended["success"]
    # PJ4 (5); PJ-T20b's STOPP 0, val 5: a hit that is not parried, blow or
    # shot, with or without armour, breaks the defender's aim -- written
    # before the door (ML6).
    aim_broken = hit and not parry_made and _break_aim(defender)
    # The manoeuvres, before the damage and the location (core p. 132; ML4,
    # MLD4): the winner's own roll says whether it is a critical, and
    # whether the target carries armour is asked before the location (MLD5).
    blow = _Blow(weapon, parry, parry_made, hit, False, False)
    taken = ()
    if winner is not None and levels:
        if winner == skillcheck.ATTACKER:
            critical = made["result"] == skillcheck.CRITICAL
            # Asked only where Bypass Armour, a critical's, could read it.
            armoured = critical and hit and any(
                defender.armour_at(where) for where in LOCATIONS)
            rows = _standing_list(attacker, ATTACK)
        else:
            critical = defended["result"] == skillcheck.CRITICAL
            armoured = False
            rows = _standing_list(defender, DEFENCE)
        blow, taken = _choose(
            rows, blow._replace(critical=critical, armoured=armoured), levels)

    rolled = parried = armour = through = 0
    location = outcome = None
    if hit:
        # The weapon's dice first, then the Damage Modifier's, as ever.
        rolled = _weapon_damage(weapon, blow.maximised, blow.impale)
        if _adds_modifier(weapon, shot):
            rolled += _damage_modifier(attacker)
        rolled = max(0, rolled)
        if parry_made:
            parried = _parried(rolled, weapon, parry, blow.shift)
        location = wounds.location_for(randint(1, 20))
        armour = 0 if blow.bypass_armour else defender.armour_at(location)
        through = max(0, rolled - parried - armour)

    # ML6: everything the exchange writes is written before the door, whose
    # death runs hooks that may start another exchange.
    if shot and gear.ammunition(shooting.projectile)["spent"]:
        # PJ9 (1): a clay bullet breaks where it strikes, hit or miss.
        shooting.projectile.delete()
    # ML13; PJ10 (1): a blow wears its weapon at a hit, a shot at every
    # loosing -- one use, never two.
    if (hit or shot) and weapon is not None:
        gear.wear_weapon(weapon)
    if hit and parry_made:
        gear.wear_weapon(parry)
    attacker.note_fought()
    defender.note_fought()
    # Evade's price, won, lost or a stalemate (core p. 136; ML12, MLD7).
    if defence == EVADE:
        _put_off(defender, 1)
    # ML9: a fumbled roll rolls the table, the attacker's first; its rows
    # write the hold and the pool, before the door (ML6). A fumbled shot
    # rolls the Ranged Weapon Fumbles, chosen by the act (PJ10 (2); PJ-T22).
    attacker_fumbles = defender_fumbles = attacker_blows = defender_blows = ()
    attacker_stumbles = defender_stumbles = ()
    if attack is not None and attack["result"] == skillcheck.FUMBLE:
        attacker_fumbles, answers = _roll_fumble(_Fumbled(
            attacker, defender, ATTACK, weapon, parry if defence == PARRY else None, shot))
        attacker_blows, attacker_stumbles = _sorted(attacker_fumbles, answers)
    if defended is not None and defended["result"] == skillcheck.FUMBLE:
        defender_fumbles, answers = _roll_fumble(
            _Fumbled(defender, attacker, defence, parry))
        defender_blows, defender_stumbles = _sorted(defender_fumbles, answers)
    # ML20: each body's own roll, and only one that won. `meaningful` is the
    # default: no floor makes a blow routine, as a recipe's does, and CS4's
    # 30-second gate per skill keeps a blow a second from teaching a second.
    attacker_improved = defender_improved = None
    if hit and attack is not None:
        attacker_improved = attacker.attempt_skill_improvement(style or _UNARMED, attack)
    if (defence == EVADE and winner == skillcheck.DEFENDER) or parry_made:
        defender_improved = defender.attempt_skill_improvement(
            _EVADE if defence == EVADE else parry_style, defended)
    senseless = False
    if through > 0:
        # Read before the door, which may lay the body out: one that was out
        # already says nothing of this blow (`_line`).
        senseless = wounds.lies_senseless(defender)
        outcome = defender.apply_health_damage(
            through, location=location, source=attacker, made=made, how=how,
            quiet_clock=True)
    # ML-T22: a fumbler's blow on itself, after the target's door, the
    # attacker's first; each door may run a death's hooks (ML6). A shot's
    # *Misfire* is handed the shot's word (PJ-T22).
    attacker_blows = _land(attacker, room, attacker_blows, HOW_SHOT if shot else None)
    defender_blows = _land(defender, room, defender_blows)
    # ML-T23: what each door answered does to its body's next blows, read
    # after every door, the target's first: no write between two doors (ML6).
    _shaken(defender, room, outcome)
    for blow in attacker_blows:
        _shaken(attacker, room, blow.outcome)
    for blow in defender_blows:
        _shaken(defender, room, blow.outcome)
    # DR-T21: what fells a body, after every door, as `_shaken`'s writes:
    # a creature's table's `prone` (DR-T23), each *Stumble*, the attacker's
    # first, then *Knockback* on the damage as rolled, before the parry and
    # the armour (DR10 (5), (6)).
    attacker_died = _dies(blow.outcome for blow in attacker_blows)
    defender_died = _dies([outcome] + [blow.outcome for blow in defender_blows])
    fell = []
    # DR-T23: a creature's table's `prone` first, the target's door's then
    # each blow on oneself, quiet, as `_shaken`'s writes are; DR-T24: and a
    # character's leg, whatever door in the exchange made the wound.
    if _fells(outcome) and _stands_here(defender, room, defender_died):
        if _felled(defender, 0):
            fell.append(defender)
    for blow in attacker_blows:
        if _fells(blow.outcome) and _stands_here(attacker, room, attacker_died):
            if _felled(attacker, 0):
                fell.append(attacker)
    for blow in defender_blows:
        if _fells(blow.outcome) and _stands_here(defender, room, defender_died):
            if _felled(defender, 0):
                fell.append(defender)
    for extra in attacker_stumbles:
        if _stands_here(attacker, room, attacker_died) and _felled(attacker, extra):
            fell.append(attacker)
    for extra in defender_stumbles:
        if _stands_here(defender, room, defender_died) and _felled(defender, extra):
            fell.append(defender)
    # The body is asked first: a creature the door killed is deleted, and
    # its fields cannot be read.
    knockback = None
    if (hit and _stands_here(defender, room, defender_died) and not lies(defender)
            and _knockback_due(rolled, defender.size_value())):
        athletics = defender.athletics_value()
        if athletics is not None:
            knockback = skillcheck.skill_check(athletics, defender.physical_modifier())
            if not knockback["success"] and _felled(defender, 0):
                fell.append(defender)
    # Sleep and Bedroll NI-T5, NID4: last, after every question of whether the
    # body is helpless -- `_defence`'s, `modifiers`' and `_stands_here`'s -- a
    # sleeper wakes, hit or missed. So this blow is a critical and fells no
    # one, and the next meets a body awake, with an empty slot and so not
    # surprised. One that a door laid out or killed sleeps no more.
    woke = sleep.rouse(defender)

    return Exchange(style, weapon, defence, parry, mods, attack, defended, winner,
                    levels, hit, location, rolled, parried, armour, through, outcome,
                    attacker_improved, defender_improved, taken,
                    attacker_fumbles, defender_fumbles, attacker_blows, defender_blows,
                    tuple(fell), knockback, aim_broken, shot, senseless, woke)


# -- the leap (DR11 (1), DRD3; Dangerous Rooms DR-T22) -------------------------

class Leap(NamedTuple):
    """
    One leap (core p. 137; DR11 (1)), and what the lines are written from:
    see THE LEAP in the module docstring.
    """

    defence: str
    shield: object
    modifiers: Modifiers
    attack: dict
    defended: dict | None
    won: bool
    extra: int
    fell: bool
    defender_improved: dict | None
    aim_broken: bool = False


def _ready_shield(held):
    """
    A ready shield (core p. 137): the style's main item or second hand, when
    `_is_type` calls it a usable shield; None for a body with no style,
    which has nothing to parry with, or no shield in the style's hands.
    """
    if held.style is None:
        return None
    return next((obj for obj in (held.main, held.second)
                 if obj is not None and _is_type(obj, _SHIELD)), None)


def _leap_defence(target):
    """
    The defence a leap meets, as `(defence, shield, style)`: NONE with no
    Combat Action left; PARRY with a ready shield, rolled with the style;
    else EVADE. PARRY and EVADE have spent their Combat Action. A helpless
    body and one that lies are never leapt at (`_may_leap`).
    """
    held = fighting_with(target)
    shield = _ready_shield(held)
    if not spend(target):
        return NONE, None, None
    if shield is not None:
        return PARRY, shield, held.style
    return EVADE, None, None


def _may_leap(attacker, target):
    """
    Whether the opening is a leap (DR11 (1)): the attacker stands -- a body
    that lies bites from the ground, the leap spent (OQ-DR11; core p. 137:
    creatures *leap upon their targets*, which none does from the ground)
    -- and the target stands -- not helpless, not lying -- and is under
    twice the attacker's SIZ, and the attacker has an Athletics to leap
    with.
    """
    if lies(attacker) or target.is_helpless() or lies(target):
        return False
    size, theirs = attacker.size_value(), target.size_value()
    if size is None or theirs is None or theirs >= 2 * size:
        return False
    return attacker.athletics_value() is not None


def leap(attacker, target):
    """
    One leap at the opening of a fight (core p. 137; DR11 (1)), resolved in
    one synchronous call (ML6). Asks nothing of whether it may: `_beat`
    asks `_may_leap` first.

    Args:
        attacker (Object): who leaps, a creature whose species leaps.
        target (Object): who is leapt at.

    Returns:
        Leap or None: None, and nothing written, when the attacker has no
            Combat Action left; else the record the lines are written from.
    """
    if not spend(attacker):
        return None
    room = attacker.location
    defence, shield, style = _leap_defence(target)
    # HB3, CT6: a body caught at a chore, before the modifiers.
    _surprise(target, defence)
    mods = modifiers(attacker, target, None, shield)
    athletics = attacker.athletics_value()
    defended = None
    if defence == NONE:
        attack = skillcheck.skill_check(athletics, mods.attack)
        won = attack["success"]
        winner = skillcheck.ATTACKER if won else None
    else:
        value = target.evade_value() if defence == EVADE else _skill_value(target, style)
        contest = skillcheck.opposed_check(athletics, value, mods.attack, mods.defence)
        attack, defended, winner = contest["attacker"], contest["defender"], contest["winner"]
        won = winner == skillcheck.ATTACKER
    attacker.note_fought()
    target.note_fought()
    # Evade's price, won, lost or a stalemate (core p. 136; ML12).
    if defence == EVADE:
        _put_off(target, 1)
    defender_improved = None
    if winner == skillcheck.DEFENDER:
        defender_improved = target.attempt_skill_improvement(
            _EVADE if defence == EVADE else style, defended)
    extra, fell, aim_broken = 0, False, False
    if won and target.pk and target.location == room:
        extra = _leap_die(3)
        fell = _felled(target, extra)
        # PJ-T20b's STOPP 0, val C (c): a leap that lays the body down breaks
        # its aim, as a blow that lands does.
        aim_broken = fell and _break_aim(target)
    return Leap(defence, shield, mods, attack, defended, won, extra, fell, defender_improved,
                aim_broken)


# -- the fight: the intent, the opening wait and the beat (CT1-CT7, ML3, ML8, ML19) --

# ML3: the Initiative's scale and the opening wait's floor, calibration
# constants. Thirty is the top: a human's highest Strike Rank is 18, the die
# adds 10, and the hawk reaches 29. Half a second is the floor.
INITIATIVE_TOP = 30
OPENING_FLOOR = 0.5

# The slot's key and label (`timed_actions.start`): *You are already attacking.*
_KEY = "attack"
_LABEL = "attacking"

# MLD7: the intent beside the slot, and the stamp that puts a blow off.
_INTENT = "melee"
_HOLD = "melee_hold_until"

# DR10 (1): the prone state, a time on `_now()`'s clock; `fall` writes it.
_PRONE = "melee_prone_until"

# CT5, ML12: the setting's two words, at `db.tactics`; guarded by default.
GUARDED = "guarded"
AGGRESSIVE = "aggressive"
_TACTICS = "tactics"

# The lines of a fight's start and end (ML5, ML19). The fighter is named
# through its `mapping` key, as a sentence names it (MLD11): a bare `$You()`
# reads the display name, and a creature would begin a line with no article
# (DR-T17).
BEGUN = "$You(attacker) $conj(go) for $you(target)."
TURNED = "$You(attacker) $conj(leave) $you(old) and $conj(go) for $you(target)."
BROKEN_OFF = "You break off the fight."
GONE = "What you were fighting is no longer here."
# A shot's beat (PJ4 (2), PJD13 (2); PJ-T11's STOPP 0, val 3): the loading
# to the shooter alone, and the two ends, to the shooter, the room hearing
# `STOPPED`. `OUT_OF` takes the kind's word from `gear.AMMUNITION_KINDS`.
LOADS = "You ready your next shot."
# An aim (PJ4 (5), PJD13 (4); PJ-T20a): the room hears it once, when it
# begins, in `BEGUN`'s form; the beats counted are the aimer's alone, the
# last when the ceiling is reached; a beat at the ceiling says nothing.
AIM_BEGUN = "$You(attacker) $conj(take) aim at $you(target)."
AIM_STEADIER = "You steady your aim."
AIM_STEADIEST = "Your aim is as steady as it will get."
# The project's ceiling (PJ4 (5), Combat Design section 5): the book has
# none, and without one a rabbit is aimed at for ever.
AIM_CEILING = 3
# What breaks an aim (PJ4 (5); PJ-T20b's STOPP 0, vals 5 and D): to the
# aimer alone, after the exchange's line, in the blow's own noun -- *The
# bite throws off your aim.* -- or the leap's, which has no weapon.
AIM_BROKEN = "The {noun} throws off your aim."
LEAP_NOUN = "leap"
NOTHING_TO_SHOOT = "You have nothing to shoot with."
OUT_OF = "You have no {kind} left."
# A launcher whose kind no item is of (PJD8 (3); PJ-T12's STOPP 0, val 2):
# the bow, until an arrow has its row. `look`'s words (`gear`'s *though none
# are made yet*), so nobody is sent after what cannot be made.
NOTHING_MADE = "No {kind} are made yet for your {item} to loose."
STOPPED = "$You(attacker) $conj(stop) fighting."

# The prone state's lines (DR10, DRD7 (3); Dangerous Rooms DR-T20): the fall
# and the getting up to the whole room, the body reading *you*; a walk
# refused, to the body; and what `look` says, a character's the part of its
# text after *She is*, a creature's in the form of its other lines (CE12).
FELL = "$You(body) $conj(go) down."
ROSE = "$You(body) $conj(scramble) up."
STILL_DOWN = "You are still on the ground."
LYING = "lying on the ground"
LIES_IT = "It lies on the ground."

# The leap's lines (DRD7 (3); Dangerous Rooms DR-T22): the leap to the two
# alone, then the target's own line; the room hears `FELL` and nothing else.
LEAPS = "$You(attacker) $conj(leap) at $you(target)."

# The step's line (PJD13 (3); PJ-T14's STOPP 0, val 4): to the two alone, as
# the leap's is; the room is told nothing, pairs being independent.
CLOSES = "$You(attacker) $conj(close) in on $you(target)."
DOWN_UNDER = "You go down under it."
KEEP_FEET = "You keep your feet."

# The exchange's lines (ML5, TR3; ML-T15's STOPP 0): three whole lines to
# the two, and a hit as an opening and an ending. No number, no game word,
# no item and no place (Tone Guide §5, §7). The blow's own words go in the
# slots, `{verb}` and `{noun}` (DRD7 (1)): a natural weapon's row's, else
# VERB and NOUN; `_say` fills them.
VERB = "strike"
NOUN = "blow"
MISS = "$You(attacker) $conj({verb}) at $you(defender) and $conj(miss)."
DODGED = "$You(defender) $conj(twist, defender) aside from $your(attacker) {noun}."
PARRIED = ("$You(defender) $conj(catch, defender) $your(attacker) {noun} "
           "and $conj(turn, defender) it aside.")
STRIKE = "$You(attacker) $conj({verb}) $you(defender)"
THROUGH = "$You(attacker) $conj(beat) down $your(defender) guard"
NO_WEIGHT = ", but there is no weight behind it."
GLANCES = ", but the {noun} glances off."
HURT = ", and the {noun} goes home."
WOUNDED = ", and the {noun} goes deep."
# A Hero Point spent on *Glancing Blow* (HE1; BACKLOG, DRD11 (2), DR-T17): to
# the struck body alone, no game word (Tone Guide §7); `status` shows the
# points.
GLANCING = "You twist at the last instant, and the {noun} that should have broken you only wounds."
# The same, when the exchange's own line was not said -- the blow knocked the
# body out, and it spoke of that itself -- or when it lay helpless already:
# the line asks nothing of a body that cannot move (DR-T17's in-game check).
GLANCING_ALONE = "The {noun} that should have broken you only wounds."


@dataclass(slots=True, eq=False)
class Intent:
    """
    The attacker's intent (ML8, MLD7): the slot's marker and the target. It
    counts only while the slot holds the same marker; `intent_of` reads it.
    A change of target writes `target` and nothing else (`turn_to`).
    `leap`: the fight opens with a leap, until its first act (DR11 (1);
    Dangerous Rooms DR-T22). `how`: the act, in the door's words, a blow or
    a shot (PJ4 (1); Projectiles PJ-T11), written by `begin` and after it by
    `change_act` alone (PJ-T12).

    The aim (PJ4 (5), PJD7 (2), (3); Projectiles PJ-T20a): `aiming`, the
    beat counts the aim and looses nothing, written True by `begin` and
    False by `end_aim`, `change_act` and `turn_to`; `aimed`, the beats
    counted, to `AIM_CEILING`, written by the beat and emptied by the
    loosing, `change_act`, `turn_to` and an exchange or a leap that breaks
    the aim (`_break_aim`; PJ-T20b); `opened`, the fight's first shot is
    loosed, written by the loosing, the beat's or a free exchange's, which
    ends `aiming` too (`_loosed`); `told`, the target has been told that
    an attack on it has begun (`at_attacked`), False for an aim until the
    beat's first act that is not an aim or a load (`_tell`), and True when
    `turn_to` tells another. All of it dies with the slot.
    """

    marker: object
    target: object
    leap: bool = False
    how: str = HOW_BLOW
    aiming: bool = False
    aimed: int = 0
    opened: bool = False
    told: bool = True


def intent_of(body):
    """
    The body's intent, while it holds (MLD7).

    Args:
        body (Object): a character, or anything in a room.

    Returns:
        Intent or None: None when there is no record, or when the slot no
            longer holds its marker; an old record is never cleaned.
    """
    intent = getattr(body.ndb, _INTENT, None)
    if intent is None:
        return None
    record = timed_actions.is_busy(body)
    if record is None or record.marker is not intent.marker:
        return None
    return intent


def answers(obj, question):
    """
    What `obj` answers to one of `ObjectParent`'s questions (`may_hold_slot`,
    `is_prey`, `has_temper`), False for a thing that has no such answer. A
    stored path that names no class gives Evennia's own `DefaultObject`,
    without `ObjectParent`: a tag taken back past a class it added leaves
    such things. For a loop over a room, where one of them would otherwise
    stop everyone there; a body is asked by its own method.

    Args:
        obj (Object): anything that stands in a room.
        question (str): the method's name.

    Returns:
        bool
    """
    asked = getattr(obj, question, None)
    return asked is not None and bool(asked())


def attackers_of(target):
    """
    Who attacks `target`, read from the room (ML8 (2), MLD7): those present
    that may hold the slot -- a character puppeted, a creature that lives
    (DR2) -- whose intent names it, in the room's order. Everything in the
    room is asked, so `ObjectParent` answers False, and `answers` for a thing
    without it.

    Args:
        target (Object): the body asked about.

    Returns:
        list: the attackers; empty for a target with no room.
    """
    room = target.location
    if room is None:
        return []
    found = []
    for obj in room.contents:
        if obj is target or not answers(obj, "may_hold_slot"):
            continue
        intent = intent_of(obj)
        if intent is not None and intent.target is target:
            found.append(obj)
    return found


def fight_holds(body):
    """
    Whether a fight holds `body` now, as its panel shows it (Character Panel
    CLD5 (2); CL-T8): it has an intent, or it is the target of one that has
    told it -- an aim's target is not told (PJD7 (3); CL-T8's STOPP 0, val 2),
    so the panel does not say what the text keeps back. Only reads.

    Args:
        body (Object): a character or a creature.

    Returns:
        bool
    """
    if intent_of(body) is not None:
        return True
    return any(intent_of(attacker).told for attacker in attackers_of(body))


def _changed(*bodies):
    """
    Tell each body that `fight_holds` may answer otherwise now (CLD5 (3);
    CL-T8's STOPP 0, val 1): `at_fight_changed()`, which a character answers
    with a push of its panel and a creature with nothing, so this module
    never asks which it holds. None and a deleted body are skipped; one that
    raises is logged, and the fight goes on.
    """
    for body in bodies:
        if body is None or not body.pk:
            continue
        try:
            body.at_fight_changed()
        except Exception:
            logger.log_trace(f"fight: a change of the fight was not told to {body.dbref}")


def fight_left(body):
    """
    A body that may no longer hold the slot -- a character logged out --
    has left its fight without a word (CL-T8's STOPP 0, val 3): `attackers_of`
    stops counting it at once, while the slot is cleared only at the next
    beat, in silence. Its target is told. Writes nothing.

    Args:
        body (Object): the body that has gone.
    """
    intent = intent_of(body)
    if intent is not None:
        _changed(intent.target)


def _may_strike_free(attacker, target):
    """
    What the beat asks before a blow, asked of one attacker before a free
    exchange (SR3, ML6 (3)): the guard, helpless, a running clock, the
    hold; then reach, by the attacker's act (PJ6 (4); PJ-T15's STOPP 0,
    val 1): a blow needs the pair close, as the beat's step reads it, a
    pair with no distance counting as close (PJ-T14's STOPP 0, val 2); a
    shot needs the loaded mark, close or not. A no is only no blow: it ends
    nothing and says nothing -- the attacker's own beat ends its fight with
    its line. The tactics are not asked: SR3 says *a Combat Action*, and
    `exchange` asks for one.
    """
    if haven.attack_refusal(attacker, target):
        return False
    if attacker.is_helpless() or wounds.out_of_the_fight(attacker):
        return False
    until = getattr(attacker.ndb, _HOLD, None)
    if until is not None and until > _now():
        return False
    if _free_act(attacker) == HOW_SHOT:
        return loaded(attacker)
    return not _stands_off(attacker, target)


def _free_act(attacker):
    """
    The act a free exchange makes (PJ-T15): the intent's `how`, which
    `attackers_of` has read already; a blow when the intent is gone.
    """
    intent = intent_of(attacker)
    return intent.how if intent is not None else HOW_BLOW


def disengage(body):
    """
    Leaving a room under attack (SR3, ML19): every attacker of `body`, in
    the room's order, that reaches it (`_may_strike_free`; PJ6 (4)) has
    one free exchange in its own act -- a blow, or a loaded shot, whose
    mark is cleared once it is loosed (PJ-T15) -- which spends its Combat
    Action and does not move its pending call; what the exchange writes stands
    (Evade's price, *Falter*, a blow on oneself), and its lines are said.
    The leaver's fall -- no `pk`, no longer in the room (a death moves it),
    helpless (senseless, collapsed; a sleeper has woken by then), or laid on
    the ground by the exchange
    (DR10 (4): a body that lies does not walk out; DR-T26b, found at DR-T26's
    protocol) -- calls the move off in silence, the exchange's own lines
    having said the fall, and those who have not struck keep their Combat
    Action. A conscious body with a running clock goes on (ML14, HL8). Each
    exchange has said its lines before the next begins (ML6). An aim's
    free shot is its loosing, with its count (`_loose`, `_loosed`;
    PJ-T20b); a leaver kept in the room is told by each fight that struck
    it and has not told it (`_tell_kept`), and one that walks on is not.
    `at_pre_move` asks it for a traverse.

    Args:
        body (Object): a character or a creature about to walk out.

    Returns:
        bool: True when the body may go, False when it fell.
    """
    room = body.location
    struck = []
    for attacker in attackers_of(body):
        if not _may_strike_free(attacker, body):
            continue
        try:
            intent = intent_of(attacker)
            if _free_act(attacker) == HOW_SHOT:
                result = _loose(attacker, body, intent)
                if result is not None:
                    _load(attacker, None)
                    if intent is not None:
                        _loosed(intent)
            else:
                result = exchange(attacker, body)
            if result is not None:
                _say(attacker, body, result, room)
                if intent is not None:
                    struck.append((attacker, intent, result))
        except Exception:
            logger.log_trace(f"fight: a free exchange failed for {attacker.dbref}")
        if not body.pk or body.location != room or body.is_helpless() or lies(body):
            _tell_kept(body, room, struck)
            return False
    return True


def _tell_kept(body, room, struck):
    """
    Tell a leaver the free exchanges kept in the room (PJD7 (3); PJ-T20b's
    STOPP 0, val A): each attacker that struck, in order, whose fight has
    not told it -- an aim's -- as the beat does (`_tell`), never a body
    gone or killed. One that walks on is told nothing.
    """
    for attacker, intent, result in struck:
        try:
            _tell(attacker, intent, body, room, result)
        except Exception:
            logger.log_trace(f"fight: a kept leaver was not told by {attacker.dbref}")


def opening_wait(body):
    """
    The wait before the first blow (ML3, CT3): 1D10 + Strike Rank as the
    Initiative, `ROUND_SECONDS x (INITIATIVE_TOP - initiative) / INITIATIVE_TOP`,
    never under `OPENING_FLOOR` and never before the body's hold (MLD7).
    The body answers for its Strike Rank, `strike_rank_value()` (MLD8;
    Dangerous Rooms DR-T10): a character's from its characteristics, a
    creature's its species' figure.

    Args:
        body (Object): a character or a creature.

    Returns:
        float or None: seconds; None for a body with no Strike Rank, which
            has no opening, and no die is rolled.
    """
    strike_rank = body.strike_rank_value()
    if strike_rank is None:
        return None
    initiative = randint(1, 10) + strike_rank
    wait = max(OPENING_FLOOR, ROUND_SECONDS * (INITIATIVE_TOP - initiative) / INITIATIVE_TOP)
    until = getattr(body.ndb, _HOLD, None)
    if until is not None:
        wait = max(wait, until - _now())
    return wait


def _hold_until(body, until):
    """
    No attack by `body` before `until` (MLD7): the hold's one writer, the
    later time winning. A body with no pool has no beat, and so no hold.
    `_put_off` writes through it, and HB3's surprise (ML-T24).
    """
    if beat_seconds(body) is None:
        return
    current = getattr(body.ndb, _HOLD, None)
    if current is None or until > current:
        setattr(body.ndb, _HOLD, until)


def _put_off(body, beats):
    """
    Put off a body's next attack by `beats` of its own beat (MLD7): the
    hold becomes now plus that, unless it already stands later. Evade's
    price writes it (ML12), *Falter* (ML9) and a Serious Wound's 1D3
    (ML14, ML-T23).
    """
    seconds = beat_seconds(body)
    if seconds is None:
        return
    _hold_until(body, _now() + beats * seconds)


def lies(body):
    """
    Whether `body` lies on the ground (DR10 (1)): its stamp is after
    `_now()`. Only reads: an old stamp is harmless, and expires by being
    read (ML8 (4)); nothing is cleaned and nothing is said.

    Args:
        body (Object): a character or a creature.

    Returns:
        bool
    """
    until = getattr(body.ndb, _PRONE, None)
    return until is not None and _now() < until


def fall(body, extra=0, quiet=False):
    """
    Lay `body` down (DR10 (1), (3)): the one that lays the stamp. Takes the
    Combat Action that getting up costs and `extra` more (*forfeit 1D3*),
    never below 0, and lays the body down for `1 + extra` beats of its own,
    a round a beat for a body with no pool. The later time wins. The room
    is told the fall when the body stood and the call is not `quiet`, and
    the getting up at the stamp's time by `_got_up`.

    Args:
        body (Object): a character or a creature.
        extra (int): the Combat Actions, and beats, a source forfeits.
        quiet (bool): say no `FELL`; the caller tells the room (an
            exchange: `_say`, after its own line; DR-T21).

    Returns:
        float: the stamp's time after the call.
    """
    stood = not lies(body)
    forfeit(body, 1 + extra)
    beat = beat_seconds(body) or ROUND_SECONDS
    until = _now() + (1 + extra) * beat
    current = getattr(body.ndb, _PRONE, None)
    if current is None or until > current:
        setattr(body.ndb, _PRONE, until)
        delay(until - _now(), _got_up, body, until)
    else:
        until = current
    if stood and not quiet and body.location:
        body.location.msg_contents(FELL, from_obj=body,
                                   mapping={"body": names.InSentence(body)})
    return until


def stand(body):
    """
    Take the stamp off, unheard: a body that died lying is on its feet where
    it comes back. The fall's own call (`_got_up`) still comes, finds no
    stamp of its time and says nothing.
    """
    body.nattributes.remove(_PRONE)


def _got_up(body, until):
    """
    The fall's delayed call, at module level as `_beat` is: the room is
    told the body gets up (`ROSE`) when the stamp still holds `until` -- a
    later fall has its own call -- and the body is still in a room and not
    helpless. Writes nothing: the stamp has expired by its own time.
    """
    try:
        if not body.pk or getattr(body.ndb, _PRONE, None) != until:
            return
        room = body.location
        if room is None or body.is_helpless():
            return
        room.msg_contents(ROSE, from_obj=body, mapping={"body": names.InSentence(body)})
    except Exception:
        logger.log_trace(f"fight: getting up failed for {body.dbref}")


def tactics_of(body):
    """
    The body's setting (CT5, ML12): AGGRESSIVE only for that word in
    `db.tactics`; GUARDED for anything else, a missing word among them.

    Args:
        body (Object): a character or a creature.

    Returns:
        str: GUARDED or AGGRESSIVE.
    """
    return AGGRESSIVE if body.attributes.get(_TACTICS) == AGGRESSIVE else GUARDED


def set_tactics(body, word):
    """
    Set the body's setting (CT5, MLD5): AGGRESSIVE is stored, GUARDED is
    the Attribute removed, so the default has one form, missing (HE3). The
    decision is made on what `tactics_of` reads, and a setting already
    where it is asked to be writes nothing. A choice and not an act:
    nothing here asks whether the body can act.

    Args:
        body (Object): the body.
        word (str): GUARDED or AGGRESSIVE.

    Returns:
        bool: True when the setting changed, False when it already stood.
    """
    if tactics_of(body) == word:
        return False
    if word == AGGRESSIVE:
        body.attributes.add(_TACTICS, AGGRESSIVE)
    else:
        body.attributes.remove(_TACTICS)
    return True


_LOADED = "melee_loaded"


def _load(body, launcher):
    """
    The loaded mark's one writer (PJD7 (1); PJ-T11): `launcher` names it,
    None clears it.
    """
    if launcher is None:
        body.nattributes.remove(_LOADED)
    else:
        setattr(body.ndb, _LOADED, launcher)


def loaded(body):
    """
    Whether the body's shot is loaded (PJ4 (2), PJD7 (1)): its mark names
    the launcher `shooting_with` would loose -- held, usable, the right hand
    before the left. A mark is never cleaned but by the shot; it counts only
    then.

    Args:
        body (Object): a character or a creature.

    Returns:
        bool: False for no mark, or a mark naming another launcher, one
            not held or not usable; False for a creature, which never
            shoots.
    """
    mark = getattr(body.ndb, _LOADED, None)
    if mark is None:
        return False
    shooting = shooting_with(body)
    return shooting is not None and shooting.launcher is mark


def cannot_shoot(body, shooting, none=OUT_OF):
    """
    The line that refuses a shot, or None (PJ-T11's STOPP 0, val 3; PJ-T12's,
    val 2): the one reader of what a body shoots with, for the beat, which
    ends the fight with it, and for `shoot`, which asks before the slot.

    Args:
        body (Object): the shooter, who reads the launcher's name.
        shooting (ShootingWith or None): `shooting_with(body)`'s answer.
        none (str): the line for none of the kind carried, its `{kind}` the
            kind's word: the beat's `OUT_OF` when not given.

    Returns:
        str or None: `NOTHING_TO_SHOOT` for no usable launcher;
            `NOTHING_MADE` for a launcher whose kind no item is of (PJD8
            (3)), asked before what is carried; `none` for a kind carried
            none of; None for a shot that can be loosed.
    """
    if shooting is None:
        return NOTHING_TO_SHOOT
    if shooting.projectile is None:
        kind = gear.weapon(shooting.launcher)["ammunition"]
        word = gear.AMMUNITION_KINDS[kind]
        if not gear.any_of_kind(kind):
            return NOTHING_MADE.format(
                kind=word, item=shooting.launcher.get_display_name(body))
        return none.format(kind=word)
    return None


def _may_attack(body):
    """
    Whether the beat attacks now (ML12): under AGGRESSIVE when one Combat
    Action is left; under GUARDED when one is left after it, or, for a pool
    of one, when it is full -- a fight at one that never struck would beat
    in silence.
    """
    needed = 1 if tactics_of(body) == AGGRESSIVE else min(2, pool_size(body))
    return actions_left(body) >= needed


def _announce_stopping(char):
    """The room's half of a fight's end, at `_end` and when interrupted."""
    if char.location:
        char.location.msg_contents(STOPPED, from_obj=char, exclude=char,
                                   mapping={"attacker": names.InSentence(char)})


def _interrupted(char):
    """
    `on_interrupt` for "attack": the room's line, then the two bodies told
    (CLD5 (3); CL-T8). The slot is already empty, so `intent_of` answers
    None; the intent is read as it lies, and it is this fight's, written by
    `begin` right after `start`.
    """
    _announce_stopping(char)
    intent = getattr(char.ndb, _INTENT, None)
    _changed(char, intent.target if intent is not None else None)


def begin(attacker, target, leap=False, how=HOW_BLOW, aim=False):
    """
    Begin a fight (CT1, CT3, MLD2): roll the Initiative, take the slot, and
    then write the intent, the attacker's stamp and the room's line. Asks
    nothing: the bars are the command's and the beat's.

    Args:
        attacker (Object): a character or a creature.
        target (Object): what it attacks.
        leap (bool): the fight opens with a leap (DR11 (1); DR-T22):
            `creature_turn._engage` hands the species' answer.
        how (str): the act, in the door's words: `HOW_BLOW` when not
            given, `HOW_SHOT` for a fight that loads and looses (PJ4 (1);
            PJ-T11).
        aim (bool): the fight is an aim (PJ4 (5); PJ-T20a): its act a
            shot, the intent `aiming`, the room told `AIM_BEGUN` in place
            of `BEGUN`, and the target *not* told (PJD7 (3)) -- the beat
            tells it at its first act that is not an aim or a load.

    Returns:
        object or None: the slot's marker; None when `start` refused, and
            nothing written (the Initiative's die is thrown away); None too,
            before the slot is asked and with nothing written or said, for
            a body with no Strike Rank (`opening_wait`; DR-T10).

    Raises:
        ValueError: for an act the door does not take, or an aim whose act
            is not a shot, before anything is read or written.

    Last, the target's body is told that an attack on it has begun,
    `at_attacked` (DR9; Dangerous Rooms DRD3, DR-T13): a character does
    nothing, a creature with no temper flees. This module never imports
    the creature's turn; the body does. Before it, the attacker and a target
    that is told hear that `fight_holds` may answer otherwise (CLD5 (3);
    CL-T8); an aim's target is not told.
    """
    if how not in DOOR_HOWS:
        raise ValueError(f"begin: not an act: {how!r}")
    if aim and how != HOW_SHOT:
        raise ValueError(f"begin: an aim is a shot's, not {how!r}")
    wait = opening_wait(attacker)
    if wait is None:
        return None
    marker = timed_actions.start(
        attacker, _KEY, wait, _beat,
        label=_LABEL, interrupt_msg=BROKEN_OFF, on_interrupt=_interrupted)
    if marker is None:
        return None
    setattr(attacker.ndb, _INTENT,
            Intent(marker, target, leap, how, aiming=aim, told=not aim))
    attacker.note_fought()
    if attacker.location:
        attacker.location.msg_contents(
            AIM_BEGUN if aim else BEGUN, from_obj=attacker,
            mapping={"attacker": names.InSentence(attacker),
                     "target": names.InSentence(target)})
    if aim:
        _changed(attacker)
    else:
        _changed(attacker, target)
        target.at_attacked(attacker)
    return marker


def turn_to(attacker, target):
    """
    Change a running fight's target (ML8, MLD7): write the intent's `target`
    and say so to the room. Asks nothing -- the room and the guard are the
    command's -- and touches neither the slot nor the pending call, so the
    next blow falls at its time, on `target`, with no new Initiative. The new
    target is told, as `begin` tells it (`at_attacked`; DR9, DR-T13): an
    attack on it has begun. An aim is at its target, so a turn ends it and
    empties its count (`_drop_aim`; PJ-T20a). The old target and the new
    hear that `fight_holds` may answer otherwise (CLD5 (3); CL-T8).

    Args:
        attacker (Object): a character whose fight runs (`intent_of`).
        target (Object): the new target, not the old.

    Returns:
        bool: False, and nothing written or said, when no fight runs.
    """
    intent = intent_of(attacker)
    if intent is None:
        return False
    old = intent.target
    intent.target = target
    # An aim is at a target (PJ4 (5); PJ-T20a): turned, it is gone, and the
    # new target is told below.
    _drop_aim(intent)
    intent.told = True
    room = attacker.location
    if room is not None:
        if old.pk and old.location == room:
            room.msg_contents(TURNED, from_obj=attacker, mapping={
                "attacker": names.InSentence(attacker),
                "old": names.InSentence(old), "target": names.InSentence(target)})
        else:
            room.msg_contents(
                BEGUN, from_obj=attacker, mapping={"attacker": names.InSentence(attacker),
                                                   "target": names.InSentence(target)})
    _changed(old, target)
    target.at_attacked(attacker)
    return True


def change_act(attacker, how):
    """
    Change a running fight's act (PJ-T12's STOPP 0, val 1): the one writer
    of the intent's `how` after `begin`. Asks nothing and says nothing --
    the questions and the line are the command's -- and touches neither the
    target, the slot, the pending call nor the loaded mark (PJD7 (1)), so
    the beat already called does the new act at its time.

    Args:
        attacker (Object): a body whose fight runs (`intent_of`).
        how (str): the act, in the door's words.

    Returns:
        bool: True when the act was written; False, and nothing written,
            when no fight runs or its act is `how` already.

    Raises:
        ValueError: for an act the door does not take, before anything is
            read or written.
    """
    if how not in DOOR_HOWS:
        raise ValueError(f"change_act: not an act: {how!r}")
    intent = intent_of(attacker)
    if intent is None or intent.how == how:
        return False
    intent.how = how
    # An aim is a shot's (PJ-T20a): another act ends it.
    _drop_aim(intent)
    return True


def _drop_aim(intent):
    """An aim ended and its count emptied (PJ-T20a): a turn, another act."""
    intent.aiming, intent.aimed = False, 0


def end_aim(attacker):
    """
    End an aim for its shot (PJ4 (5); PJ-T20a): `shoot` at the target aimed
    at. The beat counts no more and looses at its next loaded beat; the
    count is kept for that shot. Says nothing -- the line is the command's.

    Args:
        attacker (Object): a body whose fight runs (`intent_of`).

    Returns:
        bool: True when an aim was ended; False, and nothing written, when
            no fight runs or it is not aiming.
    """
    intent = intent_of(attacker)
    if intent is None or not intent.aiming:
        return False
    intent.aiming = False
    return True


def aim_bonus(value, aimed):
    """
    What an aim adds to a shot (PJ4 (5), core p. 140; PJ-T20b): the skill's
    own critical range, `max(1, ceil(value / 10))`, for each beat aimed --
    Alaric's Sling 46 gains 5 a beat. The skill before any modifier.

    Args:
        value (int): the skill the shot is rolled with.
        aimed (int): the beats counted.

    Returns:
        int: the bonus; 0 for no beat.
    """
    return aimed * max(1, ceil(int(value) / 10))


def _break_aim(body):
    """
    Break `body`'s aim (PJ4 (5); PJ-T20b): its count to nothing and the aim
    going on; an aim ended for its shot (`end_aim`) loses its count too.
    `exchange` and `leap` call it before any door.

    Returns:
        bool: True when there was a count to lose, so `AIM_BROKEN` is said.
    """
    intent = intent_of(body)
    if intent is None or not intent.aimed:
        return False
    intent.aimed = 0
    return True


def _loose(attacker, target, intent):
    """
    The shot that looses (PJ4 (2), (5); PJ-T20b), the beat's or a free
    exchange's: `exchange` handed the count an aim kept, and called as it
    always was when there is none.
    """
    if intent is not None and intent.aimed:
        return exchange(attacker, target, how=HOW_SHOT, aimed=intent.aimed)
    return exchange(attacker, target, how=HOW_SHOT)


def _loosed(intent):
    """
    A shot is loosed (PJ-T20a, PJ-T20b): the aim over, its count emptied and
    the fight's first shot marked, so no aim follows it.
    """
    intent.aiming, intent.aimed, intent.opened = False, 0, True


def _tell(char, intent, target, room, result=None):
    """
    Tell the target of an aim, at the beat's first act that is not an aim
    or a load (PJD7 (3); PJ-T20a): the shot loosed, or a blow or a step
    once `attack` has ended the aim. Once, and never a target that is gone
    or that the act killed; the exchange's record is read only for a target
    not yet told, so a fight that tells nobody reads no more than before.
    """
    if intent.told:
        return
    intent.told = True
    if not _killed(result) and target.pk and target.location == room:
        _changed(target)          # now `fight_holds` counts it (CL-T8)
        target.at_attacked(char)


def _spoken(outcome):
    """
    Whether the door's answer says the body has spoken of this blow: a
    death, a creature's test at 0 or table test lost (its fall or its
    knock-out), a character's wound that knocks it out (MLD11, ML18).
    """
    if not outcome:
        return False
    if outcome.get("dies"):
        return True
    for key in ("test", "row_test"):
        test = outcome.get(key)
        if test is not None and not test["success"]:
            return True
    return any(wound["unconscious"] for wound in outcome.get("wounds", ()))


def _wounded(outcome):
    """A blow that wounds: a character's wound, a creature's table row or state."""
    if not outcome:
        return False
    return bool(outcome.get("wounds")) or outcome.get("row") is not None \
        or outcome.get("state") is not None


def _line(record):
    """
    The exchange's line and whether the room reads it, `(text, to_room)`,
    chosen from the record alone; None when the body's own line is the
    exchange's (ML5, ML18). A body that lay senseless before the blow has
    no line of its own unless it dies, so the exchange's is said.
    """
    if not record.hit:
        if record.defence == EVADE and record.winner == skillcheck.DEFENDER:
            return DODGED, False
        return MISS, False
    parry_made = record.defence == PARRY and record.defended["success"]
    if record.rolled and record.parried == record.rolled:
        return PARRIED, False
    opening = THROUGH if parry_made else STRIKE
    if record.rolled == 0:
        return opening + NO_WEIGHT, False
    if record.through == 0:
        return opening + GLANCES, False
    if _spoken(record.outcome) and (record.outcome.get("dies") or not record.senseless):
        return None
    return opening + (WOUNDED if _wounded(record.outcome) else HURT), True


def _say_clock(body, outcome):
    """
    `wounds.CLOCK_START` to a body whose door left it to the fight
    (`quiet_clock`), after the line of the blow that started the clock. A
    clock that no longer runs is not told: another door in the exchange
    killed the body, which stands restored somewhere else.
    """
    for wound in (outcome or {}).get("wounds", ()):
        if wound.get("clock_unsaid") and wound["location"] in wounds.clocks_of(body):
            body.msg(wounds.CLOCK_START)


def _lesson(body, result):
    """One lesson's own line to its learner (ML20); nothing for None."""
    if result:
        text = body._improvement_feedback(result)
        if text:
            body.msg(text)


def _fumble_lines(room, fumbler, other, words, item, blows=(), shot=False):
    """
    One line for each row carried out that has one (ML9), to the two
    alone unless the row changes something the room should read (ML5).
    `item` is what fumbled, named to each reader where a line asks.
    `blows` are the fumbler's blows on itself, one for each *Hit Ally* and
    *Misfire* in order: the glance when the armour took it all, and no
    line when the door's answer says the body has spoken (ML18, MLD11).
    The rows are the table `_table_of` gives the fumbler and the act
    (DR-T25, PJ-T22); a creature's wrench takes no armour and has no
    glance.
    """
    blows = iter(blows)
    rows = {row.word: row for row in _table_of(fumbler, shot)} if words else {}
    for word in words:
        row = rows[word]
        if row.line is None:
            continue
        line = row.line
        if word in _SELF_BLOWS:
            blow = next(blows)
            if _spoken(blow.outcome):
                continue
            if blow.through == 0:
                line = _GLANCES.get(line, line)
        others = None if row.to_room else [
            obj for obj in room.contents if obj != fumbler and obj != other]
        room.msg_contents(
            line, from_obj=fumbler, exclude=others,
            mapping={"fumbler": names.InSentence(fumbler), "item": item})
        if word in _SELF_BLOWS:
            _say_clock(fumbler, blow.outcome)


def _gave_way(room, holder, other, item):
    """
    `GIVES_WAY` to the two, for an item the exchange broke (ML13, ML19): it
    was usable when the exchange chose it, so unusable now is broken now.
    """
    if item is None or gear.usable(item):
        return
    room.msg_contents(
        GIVES_WAY, from_obj=holder, mapping={"item": item},
        exclude=[obj for obj in room.contents if obj != holder and obj != other])


def _words(weapon):
    """
    A blow's verb and noun (DRD7 (1)): its row's -- a natural weapon's, a
    launcher's *shoot* and *shot* (Projectiles PJD13 (1)) -- else a
    strike's. Every weapon row has both fields, None where the row gives
    no word (PJ-T3's STOPP 0).
    """
    row = gear.weapon(weapon) if weapon is not None else None
    if row is None:
        return VERB, NOUN
    return row["verb"] or VERB, row["noun"] or NOUN


def _say(attacker, defender, record, room):
    """
    The exchange's line, to the two or to the room (ML5, TR3), then a
    sleeper's waking (`sleep.tell_startled`; Sleep and Bedroll NI-T5), then the
    clock's to a struck body that starts to bleed (`_say_clock`), then
    `GLANCING` to the struck body alone for each wound a Hero Point trimmed
    (HE1, DR-T17) -- `GLANCING_ALONE` when the exchange's line was not said,
    or the body lay helpless -- then `AIM_BROKEN` to it alone for an aim
    the exchange broke and the door left it, not to a body the door killed
    or took out of the fight (PJ-T20b), then `FELL` to the room for each
    body the exchange laid down (DR10 (3), DR-T21), then a line for each
    fumble row carried out, the attacker's first (ML9), then `GIVES_WAY` for
    an item the exchange broke (ML13, ML19) -- not after a shot's *Lose
    Weapon*, whose line said it (PJ-T22) -- then each lesson to its learner:
    the attacker's, the defender's, each wound's Resilience test's (ML20,
    WN8). `room` is the exchange's, read before it: a fumbler its own blow
    killed stands elsewhere now (ML-T22).
    """
    chosen = _line(record)
    verb, noun = _words(record.weapon)
    if chosen is not None and room is not None:
        text, to_room = chosen
        text = text.format(verb=verb, noun=noun)
        others = None if to_room else [
            obj for obj in room.contents if obj != attacker and obj != defender]
        room.msg_contents(
            text, from_obj=attacker, exclude=others,
            mapping={"attacker": names.InSentence(attacker),
                     "defender": names.InSentence(defender)})
    if record.woke:
        sleep.tell_startled(defender)
    _say_clock(defender, record.outcome)
    said = chosen is not None and room is not None
    glancing = GLANCING if said and record.defence != HELPLESS else GLANCING_ALONE
    for wound in (record.outcome or {}).get("wounds", ()):
        if wound.get("glancing"):
            defender.msg(glancing.format(noun=noun))
    # PJ-T20b's in-game check: a door that lays the body out empties its
    # slot, and the aim goes with the fight (*You break off the fight.*).
    if record.aim_broken and not _killed(record) and intent_of(defender) is not None:
        defender.msg(AIM_BROKEN.format(noun=noun))
    if room is not None:
        for body in record.fell:
            room.msg_contents(FELL, from_obj=body, mapping={"body": names.InSentence(body)})
        _fumble_lines(room, attacker, defender, record.attacker_fumbles, record.weapon,
                      record.attacker_blows, record.shot)
        _fumble_lines(room, defender, attacker, record.defender_fumbles, record.parry,
                      record.defender_blows)
        # PJ-T22's STOPP 0, val 6: *Lose Weapon* has said the break.
        if LOSE_WEAPON not in record.attacker_fumbles:
            _gave_way(room, attacker, defender, record.weapon)
        _gave_way(room, defender, attacker, record.parry)
    _lesson(attacker, record.attacker_improved)
    _lesson(defender, record.defender_improved)
    for wound in (record.outcome or {}).get("wounds", ()):
        if wound["test"] is not None:
            _lesson(defender, wound["test"].get("improved"))


def _stands_off(char, target):
    """
    Whether a blow from `char` must close on `target` first (PJ3 (2), (4);
    PJ-T14): the pair has a distance, and it is not close. None, a pair
    the reader has no distance for, is no step (PJ-T14's STOPP 0, val 2).
    """
    step = distance.between(char, target)
    return step is not None and step != distance.CLOSE


def _say_step(attacker, target, room):
    """
    The step's line (PJD13 (3); PJ-T14): `CLOSES` to the two alone, the
    rest of the room told nothing. `room` is the beat's, read before it.
    """
    if room is None:
        return
    room.msg_contents(
        CLOSES, from_obj=attacker,
        mapping={"attacker": names.InSentence(attacker), "target": names.InSentence(target)},
        exclude=[obj for obj in room.contents if obj != attacker and obj != target])


def _say_leap(attacker, target, record, room):
    """
    The leap's lines (DRD7 (3); DR-T22): `LEAPS` to the two alone; won,
    `DOWN_UNDER` to the target, then `AIM_BROKEN` when it broke an aim
    (PJ-T20b), and `FELL` to the rest of the room; lost or
    parried, `KEEP_FEET` to the target alone; then the target's lesson
    (ML20). `room` is the leap's, read before it.
    """
    if room is not None:
        both = {"attacker": names.InSentence(attacker), "target": names.InSentence(target)}
        room.msg_contents(
            LEAPS, from_obj=attacker, mapping=both,
            exclude=[obj for obj in room.contents if obj != attacker and obj != target])
    if record.fell:
        target.msg(DOWN_UNDER)
        if record.aim_broken:
            target.msg(AIM_BROKEN.format(noun=LEAP_NOUN))
        if room is not None:
            room.msg_contents(FELL, from_obj=target, exclude=[target],
                              mapping={"body": names.InSentence(target)})
    else:
        target.msg(KEEP_FEET)
    _lesson(target, record.defender_improved)


def _over(char, marker):
    """
    The fight is over (DRD3, MLD8): the slot cleared first, then the body
    told -- a character answers nothing, a creature looks about (DR3's
    fourth event). Every end of `_beat` comes through here. Then the body
    and its target hear that `fight_holds` may answer otherwise (CLD5 (3);
    CL-T8): the intent is read before the slot is cleared.
    """
    intent = intent_of(char)
    timed_actions.claim(char, marker)
    try:
        char.at_fight_ended()
    except Exception:
        logger.log_trace(f"fight: the end of a fight was not told to {char.dbref}")
    _changed(char, intent.target if intent is not None else None)


def _end(char, marker, line=None):
    """Clear the slot first, then the attacker's line and the room's."""
    _over(char, marker)
    if line:
        char.msg(line)
    _announce_stopping(char)


def _killed(result):
    """Whether an exchange's record says its target died."""
    return bool(result is not None and result.outcome and result.outcome.get("dies"))


def _beat(char, marker):
    """
    One beat of a fight (CT1, CT2, TR2, ML6 (3), MLD2, MLD7): everything is
    read again, then one exchange and its lines (`_say`), then the next
    call. Module level, in `_rest_tick`'s form; `timed_actions.start`
    calls it first, and each beat sets the next with `delay`.

    Before the blow the body is asked whom it strikes (`next_target`,
    MLD8's form; DR5, DR-T17): a character keeps its target, a creature
    chooses again. Another body is turned to (`turn_to`); none ends the
    fight, the room told.

    A blow at a pair that does not stand close is a step (PJ3 (2), (4),
    PJD6; PJ-T14): a Combat Action, `distance.nearer` and `CLOSES` to the
    two, no exchange; a body that lies waits, spending nothing, and steps
    once it stands. The first beat of blows that acts with the pair close
    reads the intent's `leap` and writes it False: a leap when `_may_leap`
    allows it, else the exchange (DR11 (1); DR-T22; PJD6 (2)).

    A shot (PJ4 (2); PJ-T11): what it shoots with is read before the
    setting, and nothing ends the fight with its line; then, not loaded, a
    Combat Action, the mark and `LOADS` to the shooter; loaded, the shot,
    and the mark cleared once it is loosed.

    An aim (PJ4 (5); PJ-T20a): loaded and aiming, a Combat Action counts
    one, to `AIM_CEILING`, a line to the aimer alone; at the ceiling the
    beat spends and says nothing. It looses only once `end_aim` has ended
    the aim. The loosing empties the count and marks the fight's first shot;
    the target of an aim is told after the lines of the first act that is
    not an aim or a load (`_tell`; PJD7 (3)). The shot is handed the count
    (`_loose`; PJ-T20b).
    """
    if not timed_actions.is_current(char, marker):
        return
    intent = intent_of(char)
    if intent is None:
        _over(char, marker)
        return
    target = intent.target
    if char.location is None or target.location != char.location:
        _end(char, marker, GONE)
        return
    refusal = haven.attack_refusal(char, target)
    if refusal:
        _end(char, marker, refusal)
        return
    if char.is_helpless():
        _over(char, marker)
        return
    if wounds.out_of_the_fight(char):
        _end(char, marker, wounds.BLEEDING_TOO_FAST)
        return
    chosen = char.next_target(target)
    if chosen is None:
        _end(char, marker)
        return
    if chosen is not target:
        turn_to(char, chosen)
        target = chosen
    until = getattr(char.ndb, _HOLD, None)
    if until is not None and until > _now():
        delay(until - _now(), _beat, char, marker)
        return
    shot = intent.how == HOW_SHOT
    if shot:
        shooting = shooting_with(char)
        why = cannot_shoot(char, shooting)
        if why:
            _end(char, marker, why)
            return
    result = None
    if _may_attack(char):
        try:
            room = char.location
            if shot:
                if loaded(char) and intent.aiming:
                    if intent.aimed < AIM_CEILING and spend(char):
                        intent.aimed += 1
                        char.msg(AIM_STEADIEST if intent.aimed == AIM_CEILING
                                 else AIM_STEADIER)
                elif loaded(char):
                    result = _loose(char, target, intent)
                    if result is not None:
                        _load(char, None)
                        _loosed(intent)
                        _say(char, target, result, room)
                        _tell(char, intent, target, room, result)
                elif spend(char):
                    _load(char, shooting.launcher)
                    char.msg(LOADS)
            elif _stands_off(char, target):
                if not lies(char) and spend(char):
                    distance.nearer(char, target)
                    _say_step(char, target, room)
                    _tell(char, intent, target, room)
            else:
                opening, intent.leap = intent.leap, False
                if opening and _may_leap(char, target):
                    record = leap(char, target)
                    if record is not None:
                        _say_leap(char, target, record, room)
                else:
                    result = exchange(char, target)
                    if result is not None:
                        _say(char, target, result, room)
                        _tell(char, intent, target, room, result)
        except Exception:
            logger.log_trace(f"fight: the exchange or its lines failed for {char.dbref}")
            _end(char, marker, BROKEN_OFF)
            return
    if not timed_actions.is_current(char, marker):
        return
    if _killed(result):
        _over(char, marker)
        return
    seconds = beat_seconds(char)
    if seconds is None:
        _over(char, marker)
        return
    delay(seconds, _beat, char, marker)

# PolishedWorld — Sleep and Bedroll Decomposition (Rest Design's slices 2 and 3: NI)

> **Rev 7 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 237 and README Rev 297: the status line, NI-T6's *Shipped* line, dated notes at NI-T6, NI-T7, NI-T9 and NI-T10, OQ-NI3 closed, and a sixth lesson candidate. `feature/sleep` holds six commits, `8e4b45d`, `560a7f4`, `d759653`, `fadb7d8`, `f134580` and `04ac884`; nothing is merged. No choice of §2 changes. NI-T7 is next, and the next free mutant is NIM121.
> **Rev 6 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 236 and README Rev 296: the status line, NI-T5's *Shipped* line, dated notes at NI-T5, NI-T6, NI-T7, NI-T9 and NI-T10, and a fifth lesson candidate. `feature/sleep` holds five commits, `8e4b45d`, `560a7f4`, `d759653`, `fadb7d8` and `f134580`; nothing is merged. No choice of §2 changes; a leap needed no code of its own. NI-T6 and NI-T7 are open, in either order, and the next free mutant is NIM101.
> **Rev 5 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 235 and README Rev 295: the status line, NI-T4's *Shipped* line, dated notes at NI-T5–NI-T10, and a fourth lesson candidate. `feature/sleep` holds four commits, `8e4b45d`, `560a7f4`, `d759653` and `fadb7d8`; nothing is merged. No choice of §2 changes; NID2's 7.5 seconds are 8 in whole seconds. NI-T5, NI-T6 and NI-T7 are open, in any order, and the next free mutant is NIM71.
> **Rev 4 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 234 and README Rev 294: the status line, NI-T3's *Shipped* line, dated notes at NI-T3, NI-T4, NI-T5, NI-T7 and NI-T10, and OQ-NI1 and OQ-NI2 closed. `feature/sleep` holds three commits, `8e4b45d`, `560a7f4` and `d759653`; nothing is merged. No choice of §2 changes. NI-T4 is next, and the next free mutant is NIM49.
> **Rev 3 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 233 and README Rev 293: the status line, NI-T2's *Shipped* line, and dated notes at NI-T3, NI-T8 and §8, 2. `feature/sleep` holds two commits, `8e4b45d` and `560a7f4`; nothing is merged. No choice of §2 changes. NI-T3 is next, and the next free mutant is NIM27.
> **Rev 2 · 2027-01-01** — docs only, on `main`, with BACKLOG Rev 232 and README Rev 292: the status line, NI-T1's *Shipped* line, dated notes at NI-T3, NI-T4 and NI-T10, and a third lesson candidate. `feature/sleep` holds one commit, `8e4b45d`; nothing is merged. No choice of §2 changes. NI-T2 is next, and the next free mutant is NIM17.
> **Rev 1 · 2027-01-01** — first version, docs only, with `docs/system_designs/PolishedWorld_Rest_Design.md` Rev 6, `docs/system_designs/PolishedWorld_Housing_Design.md` Rev 8, BACKLOG Rev 231, roadmap Rev 164, `docs/system_designs/HANDOFF.md` Rev 79 and README Rev 291. Decomposes sleep and the bedroll, the second of the three the roadmap's *Next* builds while the first player is waited for. Six choices (NID1–NID6), all taken by Adam on 2027-01-01, each as recommended, and eleven tasks (NI-T1–NI-T11). **In short:** time away is sleep, for tiredness alone; a body that sleeps at the keyboard sleeps twelve times faster; only bedding gives a whole rest, and bedding is a bedroll or the temple's pallets; a sleeper is helpless, and danger wakes it.
> **Canonical:** `docs/PolishedWorld_Sleep_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Rest_Design.md` §16, slices 2 and 3 (NP6–NP12, NP14, NP19, NP22; O3–O5); `docs/system_designs/PolishedWorld_Housing_Design.md` BP10; `docs/PolishedWorld_Combat_Design.md` HB1–HB3, WN4, HL10 and DR4–DR6; `docs/PolishedWorld_Survival_Loop_Decomposition.md` SL8–SL12; `docs/PolishedWorld_Shelter_Decomposition.md` §8, 1; `docs/roadmap.md`, *Next*.
**Status:** in progress (Rev 7). NID1–NID6 are locked (§2). NI-T1–NI-T6 are done, on `feature/sleep`, not merged. **NI-T7 is next** (§5).
**Feature branch:** `feature/sleep`, one branch and one merge (NID6). Create it with `git switch -c feature/sleep --no-track origin/main`, or in a worktree, when NI-T1 writes code. NI-T11 goes on `main`.
**Labels:** NI (the slice, for *night*), NID (choices, §2), NI-T (tasks), NIM (mutations), OQ-NI (open questions). None of them had a hit before a digit in the repository's tracked files at `44a29db`.

---

## 1. What the slice is

Today `rest` fills the gauge from nothing in 200 real seconds, anywhere, and starts the day again. So tiredness costs nothing and a bedroll could give nothing. A body that logs out comes back as tired as it left (§4, 1).

After the slice, a player who logs out has slept when they come back. On bedding the body wakes Fresh; after a night on the bare ground it wakes Winded at best. Whoever plays on can lie down with `sleep`, and a night takes ten real minutes. Anyone can make a bedroll of two bolts of cloth, two fibres and a length of twine.

**The measure of it** (Adam, 2027-01-01): a player is not to be punished for being logged in and playing. Every number and rule below is weighed against what the same time away gives.

**What it leaves alone, by decision (NID6):**

- **First Aid against tiredness** (Rest NP21). The collapse now ends in seconds, so there is almost nobody to rescue. Its BACKLOG entry stays, with a new trigger.
- **Beds and renting** (NP13): Housing's furniture, *markets & taverns* and *lodging & safe logout*.
- **The winter cloak and a fur bedroll:** `fur_cloak` has a prototype and no recipe, so no player can have one.
- **The sleeping draught, the tonic and dreams:** none of them is in the game.
- **Healing.** HL10 stands: a statue heals nothing, and at the keyboard a sleeper heals as anyone awake. NP20 falls with it, and NQ2 has nothing left to ask.
- **Magic Points.** Not in the code. What is built for them is one answer to read (NI-T3): how long this body slept, and whether on bedding.

---

## 2. The choices

Put to Adam one at a time on 2027-01-01 and taken as recommended.

- **NID1 — Time away is sleep, for the gauge and the awake clock and nothing else.** Stamped when the statue begins and credited once, at login, at the book's rate. Eight game hours or more away (two real hours) is a night and starts the day again; less takes its length off. **A night away with no bedding wakes the body Winded at best, one that lay down Fresh too.** Anything shorter can only help, so a dropped line costs nothing. This is the one exception to the statue as a snapshot (WN4, HL10): wounds, hunger, thirst, cold, wet and the pack stay as they were. *Rejected:* ground that only stops the rise, NP9 read mildly, by which nearly everyone logs in at 100 and the bedroll is worth nothing (§4, 2); and a statue that stays frozen, by which tiredness must be slept off at the keyboard.
- **NID2 — At the keyboard sleep and `rest` go twelve times faster than the book.** The factor HL10 took for healing, in a constant of its own, so that the alpha can move one without the other. A night is ten real minutes; §4, 3 has the table. **Sleep at the keyboard never lowers a body,** on the bare ground either. `rest` stops at Winded and does not touch the clock, which replaces SL10. **The collapse is a sleep that cannot be ended until the gauge has left 0,** 7.5 to 15 real seconds; after that it is an ordinary sleep and `wake` ends it. This replaces `COLLAPSE_WAKE_AT`, and departs from NP14's whole level. *Rejected:* the book's rate and a factor of 4, by which it pays to log out instead of playing; today's `rest` kept, which leaves sleep and the bedroll with no work; a collapse a whole level long, up to five real minutes of a locked player.
- **NID3 — Bedding or not, and nothing between.** Two things are bedding: **a bedroll** the sleeper carries, and **the temple's pallets**, for everyone, with no wear and no end. A tent and a lean-to keep a sleeper dry (`shelter.over`, built) and give no rest. This is NP10 over Housing's BP10, whose rest at home will come from the bed in the house and not from its roof; NQ1 is closed. *Rejected:* a smaller term for a tent, a third level that takes from the bedroll; a temple with no pallets, by which whoever has no bedroll begins every session at −10 %; the cloak, which has no source.
- **NID4 — A sleeper is helpless, and danger wakes it.** HB1 stands as locked. A creature's warning wakes, so a sleeper has the same five seconds as anyone awake. A blow wakes too, and the first one falls on a helpless body: a creature that has met the prey gives no warning. `wake` ends one's own sleep and `wake <name>` another's, in the same room. Rain, cold, hunger and thirst run; the awake clock stands still; the cold does not wake, and its lines are read. Others see the word *sleeping*. **A sleeper may look and speak. What takes hands or feet is refused, and the same list holds for the collapsed and the senseless.** Neither of those two is woken by a warning or by `wake <name>`. *Rejected:* a sleeper that cannot be attacked, which makes `sleep` a flight from the wolf; NP7's dark and silent room, which makes the wait dull and needs a filter on all text; any command at all waking, by which a mistyped word ends the sleep.
- **NID5 — The bedroll's recipe is open to all.** 2 cloth, 2 fibre, 1 twine; weaving; 30 seconds; Craft 20; a needle helps; ENC 1 (*Arms of Legend*, `docs/reference/arms_of_legend.md:89`). It wears a point for every four hours slept, at most two a sleep, at the keyboard and away alike, and naps add up. At nothing it is no longer bedding and is mended with `repair`, as a garment. Its quality sets the condition it starts at. It counts in a worn or carried container too. *Rejected:* NQ10's scroll in the temple, since a scroll is used up by the first who reads it and the seed never lays out a second; leather for the cord, the book's own (`:146`), by which a generalist alone could make the whole chain; Craft 40, the sack's, which shuts out the newcomer.
- **NID6 — One branch and one merge for both slices.** With the night away merged first, everyone who sleeps outside the temple would begin at −10 % and could make nothing against it. What is left out is §1's list.

---

## 3. Verified source anchors (read 2027-01-01, `main` at `44a29db`)

| Need | Where |
|---|---|
| The levels, the clock, the collapse | `world/fatigue.py`: `LEVELS`, `LEVEL_POINTS`, `threshold`, `advance_clock`, `tests_due`, `reset_clock`, `RESPAWN_AT`, `COLLAPSE_WAKE_AT` and its lines |
| The tick | `_deplete_character` `world/survival_ticker.py:72`: the clock, the tests and the collapse's roll; `_resting` `:176` |
| `rest` | `rest_interval` and `rest_recovery` `typeclasses/characters.py:2156`, `start_resting` `:2596`, `stop_resting` `:2644`, `_rest_tick` `:3100`; `CmdRest` `commands/consumption_commands.py:448` |
| The collapse | `collapse` `typeclasses/characters.py:2671`, `arm_collapse` `:2689`, `_collapse_tick` `:3151`; the flag is `db.collapsed` |
| The one refusal | `refuse_if_collapsed` `typeclasses/characters.py:2717`, asked at 22 places in `commands/` and by the walk (`at_pre_move` `:2761`); `start_refusal` `:1569`, which `timed_actions.start` asks first |
| The slot | `world/timed_actions.py`: `start` `:127`, `is_current` `:204`, `claim` `:235`, `interrupt` `:267`. In `ndb`: a reload empties it, an unpuppet does not |
| Logout | `at_post_unpuppet` `typeclasses/characters.py:615` returns before `turn_to_stone` `:641` while a wound holds the body; the wound module calls it when the hold ends |
| Login | `at_post_puppet` `typeclasses/characters.py:689` credits nothing, and re-arms a collapse |
| Death | `at_character_death` `typeclasses/characters.py:2371`: moved to the temple, then `RESPAWN_AT` and `reset_clock` `:2543`, `collapsed` removed `:2553`, and last `turn_to_stone` for a body with no player `:2578` |
| Helpless | `is_helpless` `typeclasses/characters.py:1426`; `is_prey` `:1451` |
| The warning | `warn` `world/creature_turn.py:625`, `WARNING_WAIT` 5 seconds; no warning for one it has met (`_met` `:674`); `choose_prey` `:593` takes whoever stands first |
| The blow | `exchange` `world/fight.py:2269`: `_defence`, then `_surprise` `:2171`, then `modifiers` `:1258`, which asks `is_helpless` **again**. `_surprise` leaves a helpless body's slot alone. `leap` `:2556` has the same order |
| The state word | `STATE_READERS` `world/sdesc.py:199` |
| Kept dry | `over(body)` `typeclasses/shelter.py:77` |
| The temple | `alpha.room.temple` in `ROOMS`, `world/seed_data.py`; `_seed_rooms` `world/seeding.py:238` **skips a room that exists** |
| The recipe's forms | `BandageRecipe` `world/recipes.py:225`, open to all at Craft 20 on cloth; `_apply_quality_condition` `:123` (100, 90, 70, 50); `tests/test_min_skill_ladder.py` lets no product sit below its inputs, and cloth sits at 20 |
| A scroll is laid out once | `_seed_scrolls` and `reseed_scroll` `world/seeding.py:642`, `:655` |
| Wear and mending | `DurableObject` `typeclasses/durable.py`; `CmdRepair` `commands/repair_commands.py:65`: cloth and twine by default, 30 points on a success, and it finds only what is directly carried |
| Carried in a container | `_is_carried_by` `world/encumbrance.py:170`, four deep |
| The healing factor | `SPEED_FACTOR` `world/healing.py:61` |

**Evennia 6.1.0,** read in the installed package: after a reload a session takes its puppet back without hooks (`server/serversession.py`, `at_sync`), so neither login nor logout runs; a shutdown unpuppets every account (`server/service.py`), so it stamps as a logout does. Game time stands still while the server is down. No contrib has sleep.

**The Legend books.** *Arms of Legend* was read: without a bedroll, sleep on open ground is not complete rest (`:146`); a winter cloak may serve (`:734`); a tent is dry (`:480`). The core book is not in the repository. The rates, a level in two hours of complete rest and in four of light activity, and the ceiling at Winded are **Rest Design's citations of core p. 89**, not read again here. That a rested body is *lowered* to Winded (NID1) is this game's rule and not the book's.

---

## 4. What was run

2027-01-01, in scripts and a copy outside the repository, with a test database. The home database was not opened.

1. **A week away today.** Gauge 40 and 30 hours on the clock: the same when it comes back. A collapsed body is still down. One that logged out resting still has its `rest` in the slot.
2. **The gauge at login,** CON 11 and Athletics 25, ten sessions with 22 real hours between, `rest` never typed, 400 bodies a row, the means:

   | | Sessions of 1.5 h | 3 h | 6 h |
   |---|---|---|---|
   | Bedding | 100 | 100 | 100 |
   | Ground that only stops the rise | 100 | 100 | 80 |
   | **Ground that wakes Winded at best (NID1)** | 80 | 80 | 80 |

   The first awake test comes after 4.75, 5.5, 6.5 and 7.25 real hours at the keyboard for CON 8, 11, 15 and 18, and the night has put the clock back long before.
3. **The chosen rates.** In one table, away at the book's rate and at the keyboard at twelve times it:

   | | A point | A level | 40 → its ceiling | A night (8 h) |
   |---|---|---|---|---|
   | Asleep on bedding, to 100 | 7.5 s | 2.5 min | 7.5 min | 10 min |
   | Asleep on the ground, to 80 | 15 s | 5 min | 10 min | 10 min |
   | `rest`, to 80 | 15 s | 5 min | 10 min | does not count |
   | Away on bedding | | 30 min | 1.5 h | 2 h |
   | Away on the ground | | 1 h | 2 h | 2 h |

   From death's 40 a body on the temple's pallets is Fresh in five minutes.
4. **What a long sitting costs,** 2000 sittings a row, a night slept on bedding whenever a level is lost: six real hours at CON 11 cost about 9 minutes of sleep, twelve about 20; at the book's rate 112 and 238. Whoever never sleeps in twelve hours plays at −24 % on average (CON 11).
5. **The bedroll:** eleven fibres with its cloth and twine, two of the Meadow's plants. At two points a night it lasts 50, 45, 35 or 25 nights by its quality.

**Not run:** anything in the game; a blow at a sleeper; a reload during sleep.

---

## 5. Dependency graph

```
NI-T1  the rates, and `rest` stops at Winded
  └── NI-T2  bedding, and the temple's pallets
        └── NI-T3  sleep and wake
              ├── NI-T4  the collapse is a sleep
              │     └── NI-T6  one refusal for three states
              ├── NI-T5  the sleeper and the others
              └── NI-T7  the night away
                    └── NI-T8  the bedroll
                          └── NI-T9  the words and the help
                                └── NI-T10  suite, mutants, protocol, merge
                                      └── NI-T11  the documents
```

NI-T4, NI-T5 and NI-T7 may change places. NI-T9 needs all of them.

---

## 6. The tasks

Each begins with its own STOPP 0 and `python3 tools/due.py` over its files.

### Task NI-T1 — The rates, and `rest` stops at Winded
- **Goal:** the numbers stand in one place, and `rest` is light activity (NID2).
- **Dependencies:** none.
- **Approach:** a new module, `world/sleep.py`, with the book's rows as hours a level (bedding 2, ground and `rest` 4), the ceilings 100 and 80, `NIGHT_HOURS` 8 and `SLEEP_SPEED` 12, and pure functions from hours slept to points and to what is left of the clock. `world/fatigue.py` stays the one place that writes the gauge upward and the clock downward: a `recover(char, points, ceiling)` that never lowers, and a `take_off_clock(char, hours)`. **The clock's count follows the clock:** taking hours off lowers `db.awake_tests` to the whole hours past the threshold that are left, or the nap would buy free hours after it. `_rest_tick` gives a point every 15 real seconds, derived from the constants and not typed, and ends at 80 with a line that says sleep is what is left to do. `rest` no longer calls `reset_clock`. At Winded or better it is refused with a line that says why.
- **Testing:** each row of §4, 3; a point at a time and never past the ceiling; `recover` on 90 with the ceiling 80 changes nothing; the clock unchanged by a rest; a nap of three hours at five hours past the threshold leaves two tests counted; the tick's awake tests still fall while one rests; refused at 80 and at 81; the constants tied to `LEVEL_POINTS`. `tests/test_rest.py`, `test_fatigue.py` and `test_client_state.py` change on purpose.
- **Red before green:** a rest from 40 reaches 100 and sets the clock to nothing.
- **Mutations:** the ceiling gone; `recover` lowers; the clock reset by a rest; the count of tests left as it was; the factor left out.
- **In-game check:** none of its own; NI-T10's.
- **Commit:** `feat: rest stops at Winded and leaves the clock alone (NID2)`
- **Shipped (Rev 2):** `8e4b45d` on `feature/sleep`, tree `a7732ba`, parent `213a8df`. **STOPP 0** (Adam, 2027-01-01, as recommended): the collapse keeps its old rate, 5 points every 10 seconds, in two constants of its own beside `COLLAPSE_WAKE_AT`, until NI-T4; `rest` is refused by the gauge at 80 and not by the word *winded*, which begins at 61; 81 and up hear *You are not tired.* as before, and 80 that sleep is what is left. *Rejected:* the rest's new rate for the collapse, which would hold a player down for over ten minutes; a refusal from 61, by which a body at 61 is worse off than one at 60; lines about a breath got back, while `status` still says *winded*. **Built:** `world/sleep.py`, with the rows `BEDDED`, `GROUND` and `REST` (hours and ceiling), `points_for`, `is_night`, `real_seconds`, `seconds_a_point` and the rest's lines; `recover` and `take_off_clock` in `world/fatigue.py`; `rest_interval` and `rest_recovery` are gone from `Character`. `reset_clock` is called by death alone until NI-T3. **Until NI-T3 nobody on the branch can come above 80 or start the day again but by dying**, so it is not for playing. The census of panel writes (`tests/test_client_state.py`) knows `recover` as a door whose one caller pushes. **Tests:** those of `rest`, `recover` and `take_off_clock` were seen to fail first; `tests/test_sleep.py` failed only for want of its module, and the mutants stand for it. 3108 tests in the 90 modules around it, one of them red, `test_the_room_is_shown`, and as red on `main` (BACKLOG); after the last corrections 267 in the six nearest, OK. Not run: the whole suite, and nothing in the game. NIM1–NIM16 killed, each by the tests predicted. **One survived at first:** NIM10, a float's error that costs a point, since the test asked for each number of hours by itself, which a float gets right; it adds them up now.

### Task NI-T2 — Bedding, and the temple's pallets
- **Goal:** one question has one answer: does this body lie on bedding (NID3)?
- **Dependencies:** NI-T1.
- **Approach:** `sleep.bedding_for(body)`: the room's pallets, else a bedroll it carries, else None. It asks a thing by what it answers, as `fight.answers` does, so a bed can join later with no change here; until NI-T8 no thing answers yes. A room is bedded by a true `db.is_bedded`, the form of `is_haven`. `ROOMS` gives it to the temple, `_seed_rooms` writes it, and the temple's `desc` gains its pallets. **An existing temple gets neither,** since the seed skips it: two lines in the runbook's form for the haven, in NI-T10's protocol and NI-T11's stanza.
- **Testing:** the temple, seeded; another room; a room without the Attribute; the string *no* is true as it is for the haven, and the docstring says so; pallets come before a bedroll, which then does not wear; a tent and a lean-to are not bedding, pitched or carried; the census of room data in `world/maps/` is untouched.
- **Red before green:** no such question.
- **Mutations:** every indoor room bedded; a tent answers; the bedroll taken before the pallets.
- **Commit:** `feat: the temple has pallets to sleep on (NID3)`
- **Shipped (Rev 3):** `560a7f4` on `feature/sleep`, tree `c76cfc5`, parent `8e4b45d`. **STOPP 0** (Adam, 2027-01-01, as recommended): `bedding_for` answers with the bedding itself, the room or the thing, so that NI-T8 wears the roll that was slept on; it looks at the room and at what the body carries directly; the text's sentence as below; BACKLOG *Limbo greets a new player as an Evennia developer*, whose trigger is a change to `world/seeding.py`, waits. *Rejected:* an answer that is a row of the table or a word, by which NI-T8 would have to search again and could find another roll. **One departure from the approach:** a thing is asked as `world.thermal.radiant_warmth` asks, by its method `is_bedding()`, and not through `fight.answers`, since `typeclasses/characters.py` imports `world/sleep.py` and `world/fight.py` reaches back to it through `world/names.py`. **Built:** `is_bedded(room)` and `bedding_for(body)` in `world/sleep.py`; `is_bedded` on every row of `ROOMS`, true on the temple alone, and written by the seed only where it is true; in the temple's `desc`, *Pallets of straw lie along one wall, each with the hollow of some earlier sleeper in it.* A temple that stands gets neither (NI-T10, NI-T11). Nothing in play asks yet. **Tests:** seen to fail first, for want of the question, the flag and the sentence, but for the one that a standing temple is left alone, which only the mutants turned red. The census of `tests/test_haven.py` takes the flag's name now, and `is_bedded` is held by it too. 1408 tests in the 37 modules around it, OK; `tests/test_grid_walk.py` has its one known failure, `test_the_room_is_shown` (BACKLOG). Not run: the whole suite, and nothing in the game. NIM17–NIM26 killed, each by the tests predicted. `world/seeding.py` grew by three lines, so the System Map's `:263` points wrong; NI-T11's.

### Task NI-T3 — `sleep` and `wake`
- **Goal:** a player lies down, sleeps and gets up (NID2).
- **Dependencies:** NI-T2.
- **Approach:** `world/sleep.py` is the one writer of `db.sleep`: when this sleep was last reckoned, its hours so far, and its bedding, read once as the body lies down. The slot holds the sleep as it holds a rest, for refusals and for the calls that reckon it. **What is gained is worked out from the stamp and never from a count of calls,** so a reload, a late call and a survival tick give the same sum. The body wakes by itself when its gauge is at the place's ceiling and its clock is at nothing or a night has passed, whichever is last. A reload empties the slot and not the Attribute: the survival tick and the next refusal arm it again, as `arm_collapse` does. `sleep` is refused when there is nothing to gain, the gauge at the ceiling and under an hour awake. While it sleeps the tick adds nothing to the awake clock and rolls no test. *(Rev 2, 2027-01-01: a night, `sleep.is_night`, calls `reset_clock`; anything less calls `take_off_clock`.)* *(Rev 3, 2027-01-01: `bedding_for` answers with the room or the thing. Keep whether there was bedding beside the thing itself: a roll that is deleted reads back as None, which is the bare ground.)* *(Rev 4, 2027-01-01: the slot is armed again by the server's reload hook, and the survival tick is only the net under it: the tick comes every ten real minutes, a whole night.)* **`interrupt` must end the sleep and not only empty the slot,** or a teleport would leave a body asleep on its feet. One function, `slept(body)`, answers the hours and the bedding for whoever asks next, which is magic.
- **Testing:** on pallets and on the ground, from 0, 40, 80 and 100; Fresh and 21 hours awake sleeps its ten minutes and is not lowered; a nap woken half way; woken by itself; a sleep through a reload; through a survival tick; the same sum whether reckoned once or a hundred times; `rest` while asleep and `sleep` while resting; a teleport; death in sleep; a clock that runs backwards; a faulty record wakes the body and is logged.
- **Red before green:** `sleep` is no command.
- **Mutations:** the ground lowers at the keyboard; the awake clock runs in sleep; the remainder lost at each reckoning; the record left after waking; bedding read again at the end.
- **Commit:** `feat: sleep and wake (NID2)`
- **OQ-NI1, OQ-NI2.**
- **Shipped (Rev 4):** `d759653` on `feature/sleep`, tree `15afe6e`, parent `560a7f4`. **STOPP 0** in two parts (Adam, 2027-01-01, as recommended). **The record:** `db.sleep` holds the stamp, the seconds slept at the book's rate, whether there was bedding, the bedding itself, and the gauge as the body lay down; what is gained is the whole points of all that was slept less those reckoned before, so the part of a point left over has no field. **The reload:** `at_server_reload_start` arms every sleep (`sleep.at_reload`), a departure from the approach. **The logout until NI-T7:** `at_post_unpuppet` ends the sleep before it asks whether a wound holds the body, or a body that bleeds on would sleep at twelve times the rate with nobody there; what a crash leaves is put away at the login and credits nothing. **The words:** a second `sleep` ends nothing, unlike `rest`; `wake` with a name answers *Usage: wake* until NI-T5; `sleep` on the ground at 80 or more says that the ground has no more to give. **Accepted:** the survival tick asks only whether the body sleeps now, so the awake clock can be wrong by a tick's 40 game minutes either way. *Rejected:* a field for the remainder; methods on `Character`, by which two files would write the record; the survival tick alone after a reload; a reckoning every 7.5 seconds. **Built:** `lie_down`, `get_up`, `reckon`, `slept`, `is_asleep`, `arm`, `at_reload`, `leave` and `clear_left_over` in `world/sleep.py`; `CmdSleep` and `CmdWake` beside `CmdRest`; the kind `sleep` in the activity log and its report. The last wait is cut short, so that a body wakes on time. **Tests:** `tests/test_sleeping.py`, 66; of the first 65, 61 were seen to fail against empty functions, and the other four hold that nothing happens. 3636 tests in the 123 modules around it, two of them red: `test_the_room_is_shown` (BACKLOG), and `test_raw_clock_is_the_unscaled_span`, which passed when run again (BACKLOG, new); after the last corrections 425 in the ten nearest, OK. Not run: the whole suite, a real reload, and nothing in the game. NIM28–NIM48 killed. **One survived at first:** NIM43, a clock that runs backwards, since the test read the gauge, which `recover` never lowers, and not the hours. FOM13 (`tools/mutants/fo_t3.toml`) lost its place in the source by this change and was given a new one; it is killed as before. **Found on the way:** a sleeper with no fatigue gauge would have stopped the survival tick for everybody after a reload.

### Task NI-T4 — The collapse is a sleep
- **Goal:** a body that falls sleeps where it lies, and can get up as soon as it is out of Debilitated (NID2).
- **Dependencies:** NI-T3.
- **Approach:** `collapse()` begins a sleep with the flag `db.collapsed` on. The flag goes when the gauge has left 0, with a line that `wake` is now open, and the sleep runs on. `_collapse_tick` and `COLLAPSE_WAKE_AT` are removed *(Rev 2, 2027-01-01: and `COLLAPSE_INTERVAL` and `COLLAPSE_RECOVERY`, which NI-T1 put beside it)*. *(Rev 4, 2027-01-01: `sleep._wait` cuts a step short only for the end of a sleep, so the moment the gauge leaves 0 needs its own; and `sleep.lie_down` refuses a collapsed body with the collapse's label.)* A collapse that logs out is a statue like others. Every reader of `db.collapsed` is read again: the flag now lasts seconds and the sleep minutes.
- **Testing:** on the ground 15 seconds and on pallets 7.5; `wake` refused before and allowed after; left alone it sleeps itself out; awake at 1 and the next failed test takes it down again; a reload in the middle; a wound's unconsciousness on top of it; a blow does not wake while the flag is on.
- **Red before green:** the body gets up by itself at 41.
- **Mutations:** the flag left on; the sleep ended with the flag; `wake` allowed at 0.
- **Commit:** `feat: a collapse is a sleep one cannot refuse (NID2)`
- **Shipped (Rev 5):** `fadb7d8` on `feature/sleep`, tree `eb7f7a8`, parent `d759653`. **STOPP 0** in two parts (Adam, 2027-01-01, as recommended). **The flag:** `world/sleep.py` is the one writer of `db.collapsed` as of `db.sleep`; `Character.collapse` stays the tick's door and calls `sleep.fall`. It goes with the first point, and the wait for it is whole seconds: 15 on the ground and 8 on bedding, not 7.5. **What ends it:** `wake`, `stop` and a walk are refused and a blow changes nothing; a wound that knocks the body out, a teleport and a death take the sleep and the flag together, in silence, and a body put on its feet at 0 is rolled for by the next tick. A senseless body no longer falls. **Gone and back:** a log-out or a crash keeps the flag and ends the sleep, and the login begins a new one. A body that fell before the change has the flag and no record, and is given its sleep by the login, the next refused command or the survival tick. **The words:** *Your eyes will not open yet.* and *Somewhere under the weight of it you hear your own breath. You can wake now, or sleep on.*; a waking has the sleep's own lines. **The log:** the line `sleep` has the field `collapsed`, kept in the record, since the flag is gone by then. *Rejected:* no flag, by which whoever stands at 0 has fallen; a timer of the flag's own; a flag that outlives what ended the sleep, by which a body lies with none for ten minutes; a flag that goes at the log-out; a kind of its own in the log. **Two things beside it:** a senseless body that types `wake` hears that it lies senseless, and not that it is awake; and a float's error, which could make a wait after a reload a second too long, is rounded away in `_wait`. **Tests:** `tests/test_collapse.py`, 46; of the first 45, 41 were seen to fail, and the other four hold what was already so. The last, that the body can walk again, was written after the code. 4257 tests in 129 modules, one of them red, `test_the_room_is_shown` (BACKLOG); after the last corrections 133 in the three nearest, OK. Twelve older modules changed on purpose, and four tests of the old recovery are gone. Not run: the whole suite, a real reload, and nothing in the game. NIM49–NIM70 killed. NIM58 was killed at first by another test than those predicted, which passed by the die; the roll is pinned now. Of the older specs NIM9 went with what it aimed at, and NIM29, NIM35, DTM1, DTM3, DTM4, DTM7 and DTM9 were given their new place; their four specs were run again and every mutant killed.

### Task NI-T5 — The sleeper and the others
- **Goal:** a sleeper is helpless, is seen to sleep, and danger wakes it (NID4).
- **Dependencies:** NI-T3.
- **Approach:** `is_helpless` asks the sleep too, for a body with a player. `warn` wakes the prey before its line. **The blow is the trap:** `exchange` asks whether the body is helpless twice, with `_surprise` between, and `_surprise` leaves a helpless body alone. So today's code would never wake a sleeper, and a waking put into `_surprise` would turn the critical into an ordinary blow. The waking goes after the exchange's last question, in `exchange` and in `leap` alike, for a hit and a miss. Woken so, a body is awake and not surprised. *(Rev 4, 2027-01-01: `CmdWake` answers a name with* Usage: wake *today.)* `wake <name>` finds its target with `caller.search` (TR5) in the same room and refuses a statue, the awake, the collapsed and the senseless, each with its reason. *sleeping* joins `STATE_READERS` after the wounds, and the collapsed read it too, which is fatigue's half of BACKLOG's entry on the state word. *(Rev 5, 2027-01-01: whether a sleeper may be woken is whether `db.collapsed` is off, since a collapse is a sleep by its record too. A sleeper that a wound knocks out, or that is killed, is told of today as one that wakes and gets up, and then falls: `sleep._interrupted` is silent for a collapse alone.)* *(Rev 6, 2027-01-01: two things here read otherwise in the source. `exchange` asks three times and not twice: `_stands_here`, its last step, asks too, and the waking goes after it. And `leap` has nothing to wake: `_may_leap` refuses a helpless target, so the wolf bites a sleeper.)*
- **Testing:** warned, woken, and five seconds to act in; a creature that has met it, whose first blow is a critical and whose second is not; a leap; a shot; a sleeper beside someone awake is chosen last; a collapsed body is warned and sleeps on; a statue is no prey; woken by a friend; by a stranger with a short description alone; rain on a sleeper under a lean-to and beside it; the cold's line is read; the room's list and the panel.
- **Red before green:** a sleeper defends itself as if awake.
- **Mutations:** woken before the blow's questions; never woken; the collapsed woken by the warning; the word shown for a statue; `wake` reaches another room.
- **Commit:** `feat: a sleeper is helpless, and danger wakes it (NID4)`
- **Shipped (Rev 6):** `f134580` on `feature/sleep`, tree `9711ca2`, parent `fadb7d8`. **STOPP 0** in two parts (Adam, 2027-01-01, as recommended). **Helpless:** `sleep.lies_asleep` is a sleep on a body with a player, and `is_helpless`, the word and the look all ask it, so a statue shows none. A creature takes a sleeper last, its blow is a critical with no roll, and a shot has ten more and is rolled. **The blow** wakes last of all in `exchange`, hit or missed, and `_say` tells of it after the blow's own line; so the blow that wakes fells no one. A collapsed body sleeps on. **The warning** wakes before its line, and a creature that may not warn wakes nobody with one. **`wake <name>`** finds its target with `names.find_other`; one line to the room; the awake, the collapsed, the senseless, a statue and what is no person are refused, each with its reason and in silence for the one who was named, and a sleeping body wakes nobody else. **The end that is no waking:** a sleeper that is killed or struck senseless is told of no waking, and at the death the room reads that it *is still* and not that it sinks. The line of the Hero Point that turns a killing blow no longer says that a helpless body twisted. **The word** *sleeping* stands after the wounds and before the wet, for the collapsed too; its look says *She is asleep.*; the memo is dropped and the room's panels are sent it where the record is written and where it goes, and the lines of lying down and of falling are said first. **Rain, cold, hunger and thirst** needed no code and have their tests. *Rejected:* waking before the damage, by which the blow that wakes also fells; a waking in `_surprise`. **Tests:** `tests/test_sleeper_and_others.py`, 70; of the first 69, 50 were seen to fail against empty functions. The last was written after the code, for NIM99. 5370 tests in 175 modules, two red: `test_the_room_is_shown` (BACKLOG), and a test in `tests/test_creature_turn_attack.py` whose record, made by hand, was senseless and not helpless, which `exchange` never writes; the test was mended. After the last corrections 380 in the eight nearest, OK. Not run: the whole suite, a real reload, and nothing in the game. NIM71–NIM100 killed. NIM99 survived at first: nothing tried a collapsed body that a blow lays out. Thirteen older mutants were given their new place: DTM1, DTM3, DTM4, DTM6, DTM7, DTM9, FPM11, MLM27, NIM46, NIM63, NIM64, WTM53 and WTM54; their seven specs were run again and every mutant killed. `ml_t9.toml` named a module from before COD5 and could not be run until the name was mended.
- BACKLOG *A creature's walk* has this file as its trigger: read it at STOPP 0.

### Task NI-T6 — One refusal for three states
- **Goal:** asleep, collapsed and senseless are refused the same things (NID4).
- **Dependencies:** NI-T4.
- **Approach:** `refuse_if_collapsed` gains its third cause. The senseless hear what they hear today, the collapsed the command's own line, the sleeper that it is asleep and that `wake` gets it up. `start_refusal` says the sleeper's line too, which covers every timed action. *(Rev 5, 2027-01-01: the sleep takes its own slot through `timed_actions.start`, which asks `start_refusal` first. With the sleeper's line there, `sleep.arm` and the end of a collapse would be refused, and the body would sleep with no slot.)* *(Rev 6, 2027-01-01: the sleeper's line exists for one command, `consumption_commands.ASLEEP_YOURSELF`, and is this task's to take over. Read in the source and not tried: a sleeper that walks while something attacks it is asked about by `disengage` first, and may be stopped there with no line at all; the sleeper's refusal comes before it.)* *(Rev 7, 2027-01-01: `start_refusal` is left alone, for the reason of Rev 5's note; the commands ask first. The list below is 24 and not 19: `craft`, `work`, `treat`, `operate` and `rest` were stopped only as their action was to begin, after a usage line or a reason of their own. And `offer` and `accept`, which come with a trade and stand in no character's set.)* These ask it that do not today: `get`, `put`, `drop`, `give`, `wear`, `remove`, `cover`, `uncover`, `pay`, `trade`, `forage`, `refill`, `harvest`, `repair`, `disassemble`, `inscribe`, `scribe`, `learn`, `teach`. Free in all three states: `look`, speech and poses, the character's own sheets, `hero`, `tactics`, `recog`, `introduce`, `forget`, `help`, `who`. **A test holds the list:** every command in the character's command set stands in one of two lists, and a new one fails it until somebody has chosen.
- **Testing:** each refused command in each of the three states, nothing spent and nothing moved; each free one answers; the walk; `stop`; the order, with a body that is two of them at once.
- **Red before green:** a collapsed body mends its boots.
- **Mutations:** the sleeper's line for the collapsed; one command left out; the refusal after something is spent.
- **Commit:** `feat: the sleeping, the fallen and the senseless are refused alike (NID4)`
- Closes BACKLOG *A collapsed body's instant commands*. **OQ-NI3.**
- **Shipped (Rev 7):** `04ac884` on `feature/sleep`, tree `23aee98`, parent `f134580`. **STOPP 0** (Adam, 2027-01-01, as recommended). **The refusal:** `Character.refuse_if_collapsed` has its third cause, and its name. The wound is asked first, then the collapse, then the sleep; a sleeper is told *You are asleep. wake gets you up.* whatever the command's own line is, and is given its slot back as the collapsed are. **Who asks:** 48 of a player's 77 commands, 24 of them new, and a trade's `offer` and `accept`, each before its words are read. `wear` and `remove` are the contrib's and are subclassed in `commands/gear_commands.py`. **Who answers a sleeper itself:** `sleep`, `wake` and `stop`, through the argument `sleeper_may`; `stop` still wakes. **Free:** 26, `invite` among them, which is speech: a friend in the rain is let into the tent while one sleeps. **The walk** no longer wakes: it is refused before `disengage`, so nobody strikes free, and the exit adds no reason of its own. **Only the one who types is refused:** a trade agreed to, or a lesson offered, before one fell asleep can be finished by the other (BACKLOG, new; read in the source, not tried). **Changed by it:** a collapsed or senseless body that types `craft` or `work` with nothing after it reads the refusal and not the usage line or the temple's board. *Rejected:* `at_pre_cmd` with an attribute on the class, by which two ways would stand side by side or 24 working commands and their mutants be written anew; the sleeper's line in `start_refusal`, by which a sleep is refused its own slot; `stop` refused. **Tests:** `tests/test_refused_alike.py`, 38, of which 19 were seen to fail against the code before; the other 19 hold what was already so, the lists among them. The list is read from the command set, for a player with no staff rights. 5516 tests in 189 modules, two red: `test_the_room_is_shown` (BACKLOG), and a test in `tests/test_coin.py` whose getter was of Evennia's own class and no `Character`, which nobody who types `get` is; the test was mended and is green. Three tests in `tests/test_collapse.py` and `tests/test_sleeping.py` changed on purpose. Not run: the whole suite, a real reload, and nothing in the game. NIM101–NIM120 killed, each by the test predicted. NIM51, NIM81 and MLM106 were given their new place; `ni_t4.toml`, `ni_t5.toml` and `ml_t23.toml` were run again and all 62 killed. `ml_t23.toml` named files from before COD5 and could not be run until they were mended. The docstring of `commands/hunting_commands.py` is mended with it (BACKLOG).

### Task NI-T7 — The night away
- **Goal:** who logs out has slept (NID1).
- **Dependencies:** NI-T3.
- **Approach:** `turn_to_stone` closes a sleep that runs and stamps a new one, marked as away, with the bedding read there. That one place is enough: a body a wound holds is not asleep until the hold ends, and a body that died with no player is stamped in the temple, after its gauge is set. *(Rev 4, 2027-01-01: a body with a running clock can be asleep, so `at_post_unpuppet` already closes the sleep before the hold is asked about, `sleep.leave`. What is left for `turn_to_stone` is the stamp. `sleep.clear_left_over`, at the login, throws away what this task is to credit, and `sleep.at_reload` arms every record it finds, so it must pass over one marked as away. The log's line has the field `away` already.)* `at_post_puppet` reckons it once at the book's rate, takes the record off, empties a slot left from before, and says how the body woke. Eight hours or more away with no bedding caps the gauge at 80. A body still at 0 is still down and sleeps on at the keyboard. *(Rev 5, 2027-01-01: built for a body with the flag, whose login begins a new sleep through `sleep.arm` and where it lies then. The record has the field `collapsed`, which a stamp at the log-out must carry on. The gauge may have left 0 while away, and then the flag goes with the reckoning.)* *(Rev 6, 2027-01-01: `sleep.lies_asleep` needs a player, so a statue with a stamp is neither helpless nor *sleeping*. At the login the player is there before the stamp is reckoned: nothing may read the short description between the two.)* *(Rev 7, 2027-01-01: `refuse_if_collapsed` asks `sleep.is_asleep`, which is the record alone. A stamp that is still there after the login refuses all that takes hands or feet.)* **A record with no mark that meets a login** is what a crash leaves, and is read as away. A statue made before the slice has no record and gets nothing. The docstrings that say *nothing is credited* say what is now true.
- **Testing:** an hour and a day away, on bedding and on the ground, from 0, 40 and 100; 7.9 and 8 hours; ten seconds away costs nothing; logged out asleep, resting, collapsed, senseless, and dead with no player; two sessions on one body; a login after a reload, a shutdown and a crash; read twice gives once; hunger, thirst, wounds, heal progress, wet, cold and the pack unchanged by a week; the other tests of the statue as a snapshot hold.
- **Red before green:** §4, 1.
- **Mutations:** the cap on a nap; the cap left out; twelve times faster away; credited twice; hunger charged; the stamp written while a wound holds.
- **Commit:** `feat: a night away is a night's sleep (NID1)`

### Task NI-T8 — The bedroll
- **Goal:** anyone can make a bed to carry, and it wears out (NID5).
- **Dependencies:** NI-T7.
- **Approach:** a `Bedroll(DurableObject, Object)` that answers NI-T2's question while it has any condition left; its prototype with ENC 1; `BedrollRecipe` with no gate, and the ladder's row. `bedding_for` finds one in the hands or in a container that is carried, the most worn first. *(Rev 3, 2027-01-01: the question to answer is the method `is_bedding()`. `bedding_for` takes the first it finds of what is carried directly; the containers and the order are this task's.)* *(Rev 5, 2027-01-01: a body that falls asks `bedding_for` too, so a roll that is carried counts for it, rolled up as it was. Adam's to change here.)* **Each sleep charges its hours, at most eight, to the roll it began on,** a point for every four, with what is left over kept on the roll, so that two naps of two hours are a point and a week away is two. Charged when the sleep is reckoned, if the roll still exists. One that comes to nothing in the night is bedding until morning, and its owner is told. `repair` needs no change.
- **Testing:** made at Craft 20 by someone with no recipe learned; each quality's start; two naps and a night; a week; at 1 and at 0; mended and slept on again; in a backpack; in a backpack on the ground; two rolls; on pallets it does not wear; given away or deleted while its owner is a statue; the source and sink ledger's test and the registry's.
- **Red before green:** no recipe makes one.
- **Mutations:** the cap gone; the remainder lost; worn on the pallets; one at 0 is bedding; a gate on the recipe.
- **Commit:** `feat: a bedroll of cloth, fibre and twine (NID5)`

### Task NI-T9 — The words and the help
- **Goal:** a player knows why the body is tired and what to do.
- **Dependencies:** NI-T4–NI-T8.
- **Approach:** `help sleep`, built from the constants as `help warmth` is, with *bedroll*, *tired* and *fatigue* among its aliases, searched for collisions first; `help rest` and the death message's advice read again. How one wakes is said in words: rested, stiff from the ground, or only napped. `status` says nothing new. **Before a logout on the bare ground nothing warns:** the line at the login does, once it has happened. Words by the Tone Guide, with no numbers but the real minutes in the help.
- **Testing:** each waking line; the help's figures follow the constants; no line names another's belongings; no help text still says that `rest` makes a body Fresh. *(Rev 5, 2027-01-01: `help stop` says that a fallen body cannot stop lying there, which is true for the first seconds alone.)* *(Rev 6, 2027-01-01: a body on the ground is named by its owner's state now, and can read* the body of a sleeping woman. *It is mended here, before the merge: BACKLOG,* A body's and a statue's name carry the owner's live state word.*)* *(Rev 7, 2027-01-01: the help says what a sleeper may do and what it may not, and that a direction does not wake. `help stop` leaves out that it ends a sleep.)*
- **Red before green:** `help sleep` finds nothing.
- **Mutations:** a figure typed by hand; the stiff line after a night on pallets.
- **Commit:** `feat: the words and the help for sleep (NID1–NID5)`

### Task NI-T10 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is tried whole, played and merged.
- **Dependencies:** NI-T1–NI-T9.
- **Approach:** the whole suite and the mutants in a worktree, the older specs that aim at the changed files among them: at `44a29db` six are dead in the files of NI-T1–NI-T4 and nine in `world/creature_turn.py`, which BACKLOG already owns. *(Rev 2, 2027-01-01: `test_the_room_is_shown` in `tests/test_grid_walk.py` is mended before the suite is run, BACKLOG.)* *(Rev 4, 2027-01-01: the reload in the middle of a sleep is tried in tests alone, by emptying the slot and calling the hook; this is where it is seen for the first time.)* *(Rev 5, 2027-01-01: so is a reload in the middle of a collapse.)* *(Rev 6, 2027-01-01: and a shot at a sleeper is tried by calling `exchange` alone, since no creature shoots and players cannot fight each other.)* *(Rev 7, 2027-01-01: the kinds of refusal are three, the hands', the legs' and the sleeper's own; a walk by a sleeper that a wolf attacks is tried in tests alone, with `disengage` replaced.)* The protocol first on a sandbox server and then by Adam. The gauge and the clock are set with `py`, and a night away is made by moving the stamp, never the game's clock.
- **To see in the protocol:** `rest` to Winded; `sleep` in the temple and on the ground; `wake`, and a friend's; a wolf's warning; a blow at a sleeper; a collapse and out of it; each kind of refusal once; logged out and in on pallets, on the ground, and after ten seconds; the bedroll made, slept on, worn out and mended; a reload in the middle of a sleep.
- **Commit:** none of its own unless something is mended. Adam merges and tags. A `reload` is enough, then the temple's two lines on each database.

### Task NI-T11 — The documents
- **Goal:** the documents say what is built.
- **Approach:** this document's *Shipped* lines and status; Rest Design (O3–O5, NP6–NP12, NP14, NP19, §13, §16, §17); Housing Design BP10; Combat Design (HB1, and WN4's and HL10's exception); Survival Loop (SL10 and SL11 replaced); BACKLOG (*Survival loop tuning*, which owns the numbers from then on, *A collapsed body's instant commands*, the state word, *First Aid for a body felled by fatigue*); the Source–Sink Ledger; the System Map; the Alpha Runbook's stanza; Testing Reference; Lessons; roadmap, HANDOFF, the board and README. In two commits if it is too large to read.
- **Commit:** `docs: what the documents say of sleep now (NI-T11)`

---

## 7. Open questions

Each is its task's STOPP 0.

- **OQ-NI1** (NI-T3) — **Is a sleep written in the activity log?** `KINDS` (`world/activity_log.py:60`) has no word for it (Rest NQ16). *Leaning:* yes, one kind, `sleep`, written once when it ends: the hours, the bedding, away or not, the gauge before and after. Twelve is a guess, and this is what would say so. *Against:* a line for every login. **Closed (Rev 4, 2027-01-01, Adam): yes,** one line when a sleep ends at the keyboard. The line for every login is NI-T7's to weigh.
- **OQ-NI2** (NI-T3) — **How often is a sleep reckoned for the panel?** The sum is the same whatever the answer. *Leaning:* every 30 real seconds, four points on bedding, so that the wait is seen to move. **Closed (Rev 4, 2027-01-01, Adam): every 30,** and the last one sooner.
- **OQ-NI3** (NI-T6) — **Are `teach` and `learn` refused?** Teaching could be speech. *Leaning:* refused, both: a scroll is used up and a book is worn by it, and a sleeper does neither. **Closed (Rev 7, 2027-01-01, Adam): refused, both.**

Closed by this document, of Rest Design's: **NQ1** and **NQ12** (NID3), **NQ2** (HL10), **NQ6**, **NQ8** and **NQ9** (NID2, NID4), **NQ10** and **NQ11** (NID5), **NQ15** (anywhere a body can stand). NQ7 and NQ14 were closed by slice 1. NQ3, NQ5, NQ13 and NQ18 stand.

---

## 8. Handed on

1. **To magic** (roadmap *Next*, (c)): `slept(body)` is what Magic Points read. Whether they come back at the book's rate away and twelve times it at the keyboard is magic's to choose.
2. **To Housing:** a bed answers `bedding_for`, and a roof does not. *(Rev 3, 2027-01-01: by `is_bedding()`, and `bedding_for` needs a line of its own for it, since it asks what is carried and not what stands in the room.)* Whose bed it is, and a statue in it, are NP13's and NQ13's.
3. **To *lodging & safe logout*** (HANDOFF's queue): a statue is still safe wherever it stands, so a night in the wild costs 10 % and no danger.
4. **To *Survival loop tuning*** (BACKLOG): twelve, the night's eight hours, and the bedroll's two points.
5. **To *First Aid for a body felled by fatigue*** (BACKLOG): not taken. Its trigger is now a healer's report alone.
6. **To Textiles:** a winter cloak with a source is bedding by the book, and needs one answer and no new rule.

---

## 9. Lesson candidates

- **A ceiling that only stops a rise does nothing to those who are already above it.** Two numbers in a small script showed it before a line of code was written (§4, 2).
- **A question asked twice in one call is a seam with two sides.** Where the state changes between them decides what the second answers (NI-T5).
- **A float's error is in the sum and not in the number.** A test that asks for each value by itself passes with the rounding taken away; one that adds the steps up does not (NI-T1, NIM10).
- **A test may pass by the die.** Two tests asked whether the survival tick lays down a body that had fallen, and the tick's own roll could do it for them. The mutant that took the code away was killed by a third test alone, and that is what told of it (NI-T4, NIM58).
- **A record made by hand in a test can say what the code never says.** It held until the reader asked another field of it (NI-T5, `test_the_senseless_do_not_twist_aside`).
- **A list written by hand misses what is added while the game runs.** The document's list of commands was nineteen; a trade's own set, and five commands that were stopped late, were found by asking the command set and typing each one (NI-T6).

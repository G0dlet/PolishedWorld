# PolishedWorld — Shelter Decomposition (Housing Design's rungs 0 and 1, the dry half: RO)

> **Rev 7 · 2026-12-29** — docs only, on `main`, with README Rev 286: the status line, RO-T6's *Shipped* line, dated notes at RO-T7 and RO-T9, and a fourth lesson candidate. `feature/shelter` holds six commits, the five of Rev 6 and `ce36be8`; nothing is merged. No choice of §2 changes. RO-T7 is next, with OQ-RO4; the next free mutant is ROM132.
> **Rev 6 · 2026-12-29** — docs only, on `main`, with README Rev 285: the status line, RO-T5's *Shipped* line, OQ-RO2, OQ-RO5 and OQ-RO6 closed, and dated notes at ROD1, RO-T6, RO-T7 and RO-T8. `feature/shelter` holds five commits, `deefa48`, `91950e9`, `9c6e016`, `161b045` and `de5b42e`; nothing is merged. **ROD1 is changed for the tent alone,** by OQ-RO6. RO-T6 is next; the next free mutant is ROM101.
> **Rev 5 · 2026-12-28** — docs only, on `main`, with BACKLOG Rev 229 and README Rev 284: the status line, RO-T4's *Shipped* line, dated notes at RO-T3, RO-T5 and RO-T6, and a third lesson candidate. `feature/shelter` holds four commits, `deefa48`, `91950e9`, `9c6e016` and `161b045`; nothing is merged. No choice of §2 changes. RO-T5 is next, with OQ-RO2, OQ-RO5 and OQ-RO6; the next free mutant is ROM71.
> **Rev 4 · 2026-12-28** — docs only, on `main`, with README Rev 283: the status line, RO-T3's *Shipped* line, OQ-RO1 closed, and a dated note at RO-T4. `feature/shelter` holds three commits, `deefa48`, `91950e9` and `9c6e016`; nothing is merged. No choice of §2 changes. RO-T4 is next, and may change places with RO-T5; the next free mutant is ROM52.
> **Rev 3 · 2026-12-28** — docs only, on `main`, with BACKLOG Rev 228 and README Rev 282: the status line, RO-T2's *Shipped* line, dated notes at RO-T3 and RO-T5, and a second lesson candidate. `feature/shelter` holds two commits, `deefa48` and `91950e9`; nothing is merged. No choice of §2 changes. RO-T3 is next, and the next free mutant is ROM30.
> **Rev 2 · 2026-12-28** — docs only, on `main`, with README Rev 281: the status line, RO-T1's *Shipped* line, OQ-RO3 closed, OQ-RO6 new, dated notes at ROD1, RO-T2, RO-T4 and RO-T5, and a first lesson candidate. `feature/shelter` holds one commit, `deefa48`; nothing is merged. No choice of §2 changes; whether ROD1 holds for the tent is OQ-RO6. RO-T2 is next, and the next free mutant is ROM15.
> **Rev 1 · 2026-12-28** — first version, docs only, with `docs/system_designs/PolishedWorld_Housing_Design.md` Rev 6, `docs/system_designs/PolishedWorld_Temperature_Design.md` Rev 10, BACKLOG Rev 227, roadmap Rev 162, `docs/system_designs/HANDOFF.md` Rev 77 and README Rev 280. Decomposes shelter from the rain, the first of the three the roadmap's *Next* builds while the first player is waited for. Eight choices (ROD1–ROD8), all taken by Adam on 2026-12-28, each as recommended, and nine tasks (RO-T1–RO-T9). **In short:** a lean-to of sticks and fibre, and the tent pitched, keep rain and snow off as many bodies as they have places for and off a fire beside them; the weather wears both; neither warms anyone, and neither is a house.
> **Canonical:** `docs/PolishedWorld_Shelter_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Housing_Design.md` BP8 (rungs 0 and 1), BP9, BP10 and BQ3; `docs/system_designs/PolishedWorld_Temperature_Design.md` KP6, KP7 and KQ9; `docs/system_designs/PolishedWorld_Rest_Design.md` NP10, NP16 and NP17; `docs/system_designs/PolishedWorld_Decay_Design.md` DKP7 and DKP13; `docs/PolishedWorld_Wet_Decomposition.md` §4 and §8, 2; `docs/roadmap.md`, *Next*.
**Status:** in progress (Rev 7). ROD1–ROD8 are locked (§2). RO-T1 to RO-T6 are done, on `feature/shelter`, not merged. **RO-T7 is next.**
**Feature branch:** `feature/shelter`, one branch and one merge. Create it with `git switch -c feature/shelter --no-track origin/main`, or in a worktree, when RO-T1 writes code. RO-T9 goes on `main`.
**Labels:** RO (the slice, for *roof*), ROD (choices, §2), RO-T (tasks), ROM (mutations), OQ-RO (open questions). None of them had a hit before a digit in the repository's tracked files at `466a5ed`.

---

## 1. What the slice is

The Old Temple is the only room in the game with a roof. Outdoors no fire can be lit in rain or snow, and one that burns is put out. The tent has a recipe and a scroll, and does nothing. It needs Craft 60, so a newcomer could not make one if it did.

After the slice, anyone can gather six sticks and four plant fibres and build a lean-to that keeps two dry. A tent can be pitched, and keeps four dry. A fire beside either burns through the rain. Both stand in the weather and are worn by it.

**What it leaves alone, by decision (ROD8):**

- **Warmth.** A shelter is dry and not warm (KP6). The fire under it is what warms.
- **`is_indoor`.** It stays false, so the regime, the weather's lines, the garments' wear, food on the ground and the drying rack all read the open sky as before.
- **Rest.** No rest term. Housing's BP10 gives a tent one and Rest's NP10 says that a tent is not bedding; the sleep slice settles it (roadmap *Next*, (b)).
- **Plots, the `engineering` skill, the hut and the house:** Housing Design's, whole.
- **Things.** What is kept dry is a body and a fire, never what lies on the ground.
- **The eight-person tent, awnings and oilcloth:** `docs/system_designs/HANDOFF.md`'s queue, *rainwear & waterproofing*.
- **Caves and overhangs:** the same queue, *caves, overhangs & natural shelter*.

---

## 2. The choices

All eight were put to Adam at STOPP 0 on 2026-12-28 and taken as recommended.

- **ROD1 — A shelter has places, and a body that stands in the room takes a free one by itself.** The tent has 4 (*Arms of Legend*, `docs/reference/arms_of_legend.md:480`), the lean-to 2 (no book has it; a starting value). First come, first served; a statue holds none. This answers KQ9 with neither of its two: the rain is asked of a body, and nobody types anything. *Rejected:* everyone in the room, by which one tent serves twenty; and `enter tent`, a state that the walk, the fight and the logout would each have to close. *(Rev 2, 2026-12-28: Adam asks whether one should not ask whoever pitched a tent; OQ-RO6, for RO-T5.)* *(Rev 6, 2026-12-29: yes, for the tent. One of its places is the pitcher's, and the other three are for those invited; the lean-to is as it was.)*
- **ROD2 — Both keep the rain off a fire in their room,** which takes no place, and a fire can be lit there in rain and snow. *Rejected:* the lean-to alone, by which the harder thing to make gives the worse camp.
- **ROD3 — The lean-to is built by a verb, `build lean-to`:** 6 `stick` and 4 `fiber`, one real minute in the timed slot, no tool and no roll, as a fire has none (CQ7). **Departs from BP8,** which has wood too: wood needs an axe, and whoever needs a lean-to most has none. *Rejected:* a recipe, which puts what it makes in the hand.
- **ROD4 — The lean-to ends by the weather's clock,** after 240 hours on `world/decay.py`'s *exposed* counter: about two real days in spring, one in summer and six in winter (§4, 1). One to a room, as the fire is. Anyone may shelter under it, and anyone may renew it with new material. *Rejected:* one that stands for ever, since no room is recycled (World Grid Design XG9, XG10) and the world would fill.
- **ROD5 — The tent is pitched with `pitch tent` and struck with `take down tent`,** half a real minute to pitch. Several may stand in one room, which is a crowd's answer. **The weather wears it while it stands,** a point for every 12 exposed hours, and the acts themselves wear nothing: about eleven real days in spring from whole to nothing. At nothing it leaks and shelters nobody, and is not gone: it is taken down and mended with `repair`. **Departs from BP8,** by which pitching and striking wear it. *Rejected:* that wear, which charges the one who takes a tent down to spare it. **Not `strike`:** that key is the angler's (`commands/fishing_commands.py:81`).
- **ROD6 — Only the one who pitched a tent takes it down, until it is worn to nothing; then anyone may.** So a tent left for good is freed by the weather and by no rule of its own. *Rejected:* anyone at any time, which is theft before *stealth, locks & theft* has been designed, and from over a statue's head.
- **ROD7 — Under a shelter in rain or snow a body dries at the fog's rate, −2 a tick.** What falls is taken away, and the air is as damp as it is. A lit fire dries at its own −8. **Departs from KP7,** which dries as fast under a dry shelter as under a roof. *Rejected:* that, −4: the temple's roof and the fire would lose what sets them apart (§4, 2).
- **ROD8 — Outdoors anywhere, and nothing but dry.** Refused under a roof (`is_indoor`), with a line that says why. Havens are as other rooms. A fight needs no rule of its own: an attack holds the slot, and a blow breaks the building off (§3). What the shelter does not do is §1's list.

---

## 3. Verified source anchors (read 2026-12-28, `main` at `466a5ed`)

| Need | Where |
|---|---|
| What falls on a room | `wet_over(room)` `typeclasses/fire.py:63`; asked by `Fire.read` `:143`, `CmdBuildFire` `commands/fire_commands.py:66` and `wet._rate` `world/wet.py:196` |
| What a body is given a tick | `_rate(char, room)` `world/wet.py:182`; the rates `OUTDOORS`, `UNDER_A_ROOF`, `BY_A_FIRE` above it |
| The tick | `_deplete_character` `world/survival_ticker.py:72`, its `wet.advance` `:136` |
| The weather's turn, and the fires after it | `WeatherScript.at_repeat` `typeclasses/scripts.py:163`; the admin's `weather` `commands/admin_commands.py:43`; `fire.read_all` `typeclasses/fire.py:89` |
| The clock | `world/decay.py`: `EXPOSED` `:121`, `counter` `:199`, `place` `:260`, `start` `:287`, `age` `:292`, `age_by` `:304` |
| A thing with a record | `Food.at_object_creation`, `at_post_move` and `_adopted`, `typeclasses/consumables.py`; a stamp of its own, `HUNG_ATTR` in `typeclasses/drying_rack.py` |
| The sweep | `Room.sweep_expired` `typeclasses/rooms.py:597`: whatever has `is_expired` and `crumble()` |
| The timed slot | `start`, `claim` and `interrupt` in `world/timed_actions.py`; its use, `CmdCraftGated.func` and `_complete_craft` in `commands/crafting_commands.py` |
| A walk and a blow break it off | `Character.at_pre_move` `typeclasses/characters.py:2759`; `_surprise` `world/fight.py:2171`, its `interrupt` `:2194` |
| Whether a body has a player | `is_statue` `typeclasses/characters.py:1200` |
| The tent | `TENT` `world/prototypes.py:1236`, a plain `Object`; `TentRecipe` `world/recipes.py:741` (4 cloth, 2 wood, 2 twine, a needle, `min_skill` 60, knowledge); `alpha.scroll.tent` `world/seed_data.py:461`; `tests/test_wood_stone_goods.py` types its class as `Object` |
| Wear and mending | `DurableObject` `typeclasses/durable.py`; `CmdRepair` `commands/repair_commands.py`: it finds what is carried, and its defaults are cloth, twine and a needle |
| Refusing `get` | `CmdGet` asks `at_pre_get` and says `get_err_msg`, `commands/inventory_commands.py:267`; `DryingRack.at_pre_get` is the form |
| The sticks and the fibre | `STICK` `world/prototypes.py:238` (ENC 0), `STICK_DEADFALL` `:267` and `FIBER_PLANT` `:190`: six each, one back every 1800 game seconds |
| The help | `world/warmth_help.py`; `CmdBuildFire`'s own, `commands/fire_commands.py:28` |

**No contrib does this.** Evennia 6.1.0's `contrib` has room states (`extended_room`, in use), and nothing that a body stands under.

**The Legend books.** *Arms of Legend* has the tent (`:480`): it is set up in a few minutes, holds four and is dry and not comfortable. Half a real minute is two game minutes at `TIME_FACTOR` 4. ENC 2 stands (`:604`). No rule for a lean-to was found there. The core book is not in the repository and was not read.

---

## 4. What was run

At home, 2026-12-28, in small scripts outside the repository; the home database was opened read-only.

1. **How long they stand,** in real time, at the mean of the season's weathers drawn evenly (`SEASON_ALLOWED_WEATHER`) and `decay.rates`:

   | | Exposed hours a game hour | Lean-to, 240 | Tent, 1200 |
   |---|---|---|---|
   | Spring | 1.17 | 51 hours | 10.7 days |
   | Summer | 2.33 | 26 hours | 5.4 days |
   | Autumn | 1.00 | 60 hours | 12.5 days |
   | Winter | 0.42 | 144 hours | 30 days |

   An evening of two real hours is about nine exposed hours in spring, so a tent that is taken down after it loses less than a point, and lasts some 130 such evenings unmended. Whoever leaves it standing pays.
2. **How much of the time a body outdoors is *wet* or *soaked*,** over 300,000 ticks a row, bareheaded, at WTD2's rates:

   | | No shelter | Under one after 1 tick of rain | After 2 ticks, −2 | After 2 ticks, −4 |
   |---|---|---|---|---|
   | Spring | 42 % | 0 % | 15 % | 7 % |
   | Autumn | 53 % | 0 % | 8 % | 4 % |
   | Winter | 25 % | 0 % | 0 % | 0 % |

   The first column gives the wet slice's own figures again (its §4, 3), which is the check on the script. **So the shelter does its work at either rate,** and ROD7's choice is about what the fire and the temple are worth.
3. **What there is to build of.** 163 deadfalls and 111 fibre plants in the home world, a deadfall in the Temple Clearing and a fibre plant in the Meadow among them. A lean-to empties one deadfall, which is full again in 45 real minutes.
4. **Tents already made:** none at home. `pw-alpha` was not counted (OQ-RO2).

**Not run:** anything in the game; two who build at once; a tent through a reload.

---

## 5. Dependency graph

```
RO-T1  the rain asked of a body, and places
  └── RO-T2  build lean-to
        ├── RO-T3  the lean-to's wear, end and renewal
        ├── RO-T4  a fire under shelter
        └── RO-T5  the tent, pitched and taken down
              └── RO-T6  the tent's wear and mending
                    └── RO-T7  the words and the help
                          └── RO-T8  suite, mutants, protocol, merge
                                └── RO-T9  the documents
```

RO-T3, RO-T4 and RO-T5 may change places. RO-T7 needs all of them. Everything lands in one merge, so no player meets a lean-to that never falls down.

---

## 6. The tasks

Each begins with its own STOPP 0 and `python3 tools/due.py` over its files.

### Task RO-T1 — The rain is asked of a body
- **Goal:** the wet asks whether rain falls on *this* body, and a thing in the room can say no (ROD1, ROD7).
- **Dependencies:** none.
- **Approach:** a new module, `typeclasses/shelter.py`, with a base `Shelter(Object)`: `PLACES`; `stands`, a reading that RO-T3 and RO-T6 fill; and who is under it. One question, `over(body)`: the shelter that keeps this body dry, or None. It gives a free place to a body that has none, and drops whoever has left the room, is a statue or is gone. The places are kept in `ndb`: a reload forgets them, and the next tick deals them out again. `wet._rate` asks it only when something falls, after `wet_over` and before the fire; what is sheltered gets the fire's rate by a lit fire, else a rate of its own, −2, named in `world/wet.py`'s table of rates. `wet_over(room)` keeps its meaning.
- **Testing:** a `Shelter` made in the test: one body, two, and the third that is not covered; a place freed by a walk, by a logout, by a death; the same body keeps its place over ticks; two shelters in a room; a creature takes none (OQ-RO3); −2 in rain and in snow, −8 by a fire, and clear weather and fog as before; a hood changes nothing under it; indoors nothing is asked.
- **Red before green:** a body beside a shelter is as wet as one without.
- **Mutations:** the places not counted; a statue keeps its place; a body that has left keeps it; the rain's rate with the shelter's on top; the shelter asked after the fire.
- **In-game check:** none of its own; RO-T8's.
- **Commit:** `feat: rain is asked of a body, and a shelter has places (ROD1, ROD7)`
- **Shipped (Rev 2):** `deefa48` on `feature/shelter`, tree `4f5ef3c`, parent `20cf44c`. **STOPP 0** (Adam, 2026-12-28, as recommended): the places in a list on the shelter, in `ndb`; a place freed when somebody next asks, and not at the step out; the place one has looked for in every shelter before a free one in any; the rate under a name of its own, `UNDER_COVER`. *Rejected:* places worked out from the order of the room's contents, which Evennia keeps by arrival until a reload, since a statue that wakes would push out someone who sits dry, and a builder could be left outside; the places in the database, a write for what is dealt out every ten minutes; a hook at every walk in the game; the fog's own number, which would move the shelter when the fog is tuned. **What the source showed:** only the survival tick wets, and only who is logged in, so no creature and no statue ever asks, and OQ-RO3 needed no rule of its own. **Built:** `typeclasses/shelter.py`, with `Shelter` (`PLACES` 0, `stands` True, `under`, `take_place`) and `over(body)`; three lines and a constant in `world/wet.py`. Twenty-five tests, sixteen of them red before and nine that say what must not happen; 899 tests in 29 modules around it OK. ROM1–ROM14 killed, each by the tests predicted. **Two survived at first:** ROM4 took away a check that a body is not deleted, and nothing failed, since a deleted body has no location; the check is gone and ROM4 is another. WTM10 (`wt_t1.toml`) looked for the line `if falls:`, which this task gave the function a second time and took away in the first place; it is aimed again, and WTM1–WTM27 are killed.

### Task RO-T2 — `build lean-to`
- **Goal:** six sticks and four fibres become a lean-to where one stands (ROD3, ROD8).
- **Dependencies:** RO-T1.
- **Approach:** `LeanTo(Shelter)` with 2 places, locked against `get`. The command in a module of its own beside the fire's, in `build fire`'s order of refusals: collapsed, a wound's clock, arguments, nowhere, under a roof, one stands here already, too few of either, with how many are missing. Then the timed slot, one real minute, with a line to the room. **At the end everything is asked again,** the materials and that no other lean-to has come up meanwhile; the lean-to is made first and the materials spent after, in one step on the reactor, so a fault or a second builder costs nothing. Materials by tag, loose in the hands and not in a sack, as the fire's. The builder gets the first place *(Rev 2, 2026-12-28: by `take_place`, before anyone else can ask)*. One `craft` line in the log, `recipe` `lean-to`.
- **Testing:** built, and what was spent; five sticks; three fibres; indoors; a second in the room; two who build at once, where the second keeps its materials and is told why; a walk, a blow and `stop` in the middle, nothing spent; materials dropped in the middle; a fault in the making; the log's line; a superuser's `get` is no proof (Food FO-T10), so it is asked of a player.
- **Red before green:** `build lean-to` is no command.
- **Mutations:** the materials spent at the start; the second question at the end left out; the room's one not held; the indoor refusal gone; the materials spent before the making.
- **Commit:** `feat: a lean-to of sticks and fibre keeps two dry (ROD3)`
- **Shipped (Rev 3):** `91950e9` on `feature/shelter`, tree `194f989`, parent `deefa48`. **STOPP 0** (Adam, 2026-12-28, as recommended): what hinders in one function, asked before the minute and after it, the wound's clock at the start alone, as `craft` asks it; two may build at once, and the second keeps everything and is told why; the lean-to made, the materials spent, the place given, in that order and in one step; the room told at the start and at the end, and nothing at a `stop`, as for `craft`; `build leanto` and `build lean to` as well. *Rejected:* the room claimed at the start, since every walk, blow, `stop` and logout would have to let it go; `build shelter`, which the hut may want. **Departs from the approach in one thing:** the builder's place is asked for by `over(body)` and not by `take_place`, whose caller must have seen that the body has none; with a tent in the room a builder could have had two. **Built:** `LeanTo`, `lean_to_in` and the price in `typeclasses/shelter.py`; `CmdBuildLeanTo` in a new `commands/shelter_commands.py`. Twenty-eight tests in `tests/test_lean_to.py`, all red before; 1,359 tests in 35 modules around it OK. ROM15–ROM29 killed, each by the tests predicted, and ROM1–ROM14 again. **On a sandbox server,** three players: two built at once, one was told; after a restart it stood, and a tick of rain took the two under it from 6 to 4 and the third to 10, who had the place when one of them left. **Not tried:** a fault inside Evennia's own making of the object, which could leave a lean-to nobody paid for; `build fire` is built the same way. **Found:** `build fire` does not ask a running wound's clock, though the approach above reads as if it did (BACKLOG, *A running wound's clock does not forbid every handwork*).

### Task RO-T3 — The lean-to's wear, its end and its renewal
- **Goal:** the weather takes it, and anyone can keep it up (ROD4).
- **Dependencies:** RO-T2.
- **Approach:** a record in `world/decay.py`, started when it is made, and `LIFE_HOURS` 240. `is_expired` and `crumble()`, the one writer of its end, with a line to the room and a `crumble` line in the log, so that `Room.sweep_expired` takes it with no change there. *(Rev 3, 2026-12-28: `_hindrance` in `commands/shelter_commands.py` refuses where any lean-to stands, before the minute and after it. The renewal changes both, and one past its life that is not swept yet must not stand in the way.)* **One past its life shelters nobody even before it is swept:** `stands` reads the clock. Three states in words, by thirds of its life, in its display name, as the fire's. `build lean-to` on one that has begun to sag renews it to its whole life at the whole price (OQ-RO1).
- **Testing:** each state at its bounds, moved by `decay.age_by`; summer against winter; swept on arrival, and ended at a look; an expired one keeps no rain off; renewed; refused while sound, nothing spent; two who renew at once; made before a reload and read after.
- **Red before green:** it stands after a thousand hours.
- **Mutations:** the sheltered counter for the exposed; an expired one still shelters; the renewal adds to the old life; a sound one is renewed and the sticks lost.
- **Commit:** `feat: the weather takes a lean-to, and new sticks renew it (ROD4)`
- **Shipped (Rev 4):** `9c6e016` on `feature/shelter`, tree `e0d8210`, parent `91950e9`. **STOPP 0** (Adam, 2026-12-28, as recommended): renewed from the first third gone, 80 hours, at the whole price, in the same minute and to its whole life (OQ-RO1); ended by whoever first asks after it, an arrival, a look, `build lean-to`, and the rain when a body looks for shelter; named *lean-to*, *sagging lean-to* and *failing lean-to*; when two renew at once the second keeps everything, and one line serves the building and the renewal both; whoever renews a full one gets no place, since those under it stay (ROD1). *Rejected:* half the price for half the life, a second rule to learn; the weather script going through every lean-to, which is work for rooms nobody is in; the lean-to claimed at the start; somebody put out to make room for the one who paid. **What the source showed:** `Room.sweep_expired` runs at an arrival and on the sweeper's round alone, so one who sat under a lean-to as it ended would have been wetted with no word of why; that is why `over(body)` ends it. **In fair weather** one past its life can go on being listed until somebody looks or arrives; it keeps nobody dry. **Built:** the record, the three states, `is_expired`, `stands`, `renew` and `crumble` on `LeanTo`, and `end_fallen(room)`, in `typeclasses/shelter.py`; `build lean-to` settles at the end of the minute whether it builds or renews, since the old one can fall meanwhile. One whose clock did not start at its making is started at its first reading, as a food is. Thirty tests in `tests/test_lean_to_wear.py`, twenty-nine red before and one written after the code, for a look at one that is in no room; 1,871 tests in 53 modules around it OK. ROM30–ROM51 killed, each by the tests predicted, and ROM1–ROM29 again, five of RO-T2's aimed anew at lines this task rewrote. **On a sandbox server,** three players, with the minute cut to three seconds: two renewed at once; the rain took one past its life, and all three were told; it ended at a look, at `build lean-to` and at an arrival; its age outlived a reload. **Not tried:** 240 hours in real time, and the webclient's panel in a browser. The panel is told of a renewal; a lean-to that begins to sag by itself changes its name there when something else next updates the room, as a fire does. *(Rev 5, 2026-12-28: a look at one past its life now shows it as it stands, and it falls on the reactor's next turn, for the looker and the others by one line; RO-T4.)*

### Task RO-T4 — A fire under shelter
- **Goal:** a fire beside a shelter burns in the rain and can be lit in it (ROD2). *(Rev 2, 2026-12-28: until then a real fire goes out in the rain beside a shelter too, and only a hearth that a test makes dries a body under one.)*
- **Dependencies:** RO-T2.
- *(Rev 4, 2026-12-28: a lean-to ends in `LeanTo.crumble` alone, whoever calls it, so that is where the fire is read when the shelter goes. One caller is `over(body)`, in the middle of `wet._rate`, which asks for the fire's warmth right after. `stands` is a reading and ends nothing.)*
- **Approach:** one question of the fire's own, whether what falls on the room reaches a fire there: `wet_over(room)`, and no shelter that stands. `Fire.read` and `CmdBuildFire` ask it; `wet._rate` goes on asking `wet_over`. The body without a place still gets wet by a fire that burns, since the rain is asked before the fire. When a shelter ends or is taken down in the rain, the fire is read at once and its room is told, as at the weather's turn. The comment at `CAP_HOURS`, and `build fire`'s help, say what is now true.
- **Testing:** lit in rain and in snow under each kind; one that burns when the rain comes, through `read_all`; the shelter's end in the rain puts it out, with one line and one reckoning of the warmth; in fair weather nothing changes; an expired lean-to does not save it; the third body, uncovered by the same fire, is wetted.
- **Red before green:** *The wood will not catch in this rain.*
- **Mutations:** the shelter not asked in `read`; not asked in the command; one that does not stand saves the fire; the room not told.
- **Commit:** `feat: a fire burns under a shelter (ROD2)`
- **Shipped (Rev 5):** `161b045` on `feature/shelter`, tree `8e46cf8`, parent `9c6e016`. **STOPP 0** (Adam, 2026-12-28, as recommended): the question lives beside `wet_over` as `wet_over_fire(room)`, and asks every shelter that stands, so the tent can use it; `typeclasses/fire.py` imports `typeclasses/shelter.py` at its top, and the one call back is made in `LeanTo.crumble`; the fire is read there, for every caller; a reading of the fire beside a lean-to past its life ends nothing, and asks for the end on the reactor's next turn; `build fire`, `feed fire` and the weather's turn end it first; a look at one past its life shows it, and then it falls for all; the wound's clock stays in BACKLOG. *Rejected:* `wet_over` itself changed, by which no body is wetted beside a shelter; the fire read by each caller, since one is forgotten; the clock asked by the fire alone. **What the source showed,** tried in a copy before anything was chosen: the tick asks for the warmth before the rain, so with `stands` alone the fire went out in silence, the cold was read before its cause, and nobody was told of the fire; a reading that ended the lean-to itself broke the room's list, which came to the lean-to after it was deleted (`ValueError`). `fire_in(room)` reads every fire it passes, so it cannot be what finds the one to be read aloud. **Built:** `wet_over_fire`, `read_in` and `Fire.read_aloud` in `typeclasses/fire.py`; `stands_in` and `end_fallen_soon` in `typeclasses/shelter.py`, whose `crumble` has no `tell` any more; `build fire`'s help and the comment at `CAP_HOURS`. Twenty-eight tests in `tests/test_fire_under_shelter.py`: twenty-three red before, four that say what must not happen, and one written after the code, for a room that is gone by the next turn; 3,424 tests in 102 modules around it OK, one skipped. ROM52–ROM70 killed, each by the tests predicted, and again ROM1–ROM51, FO-T10's thirteen and TH-T4's eleven; ROM43, ROM44, ROM49, THM31 and THM32 aimed anew at lines this task rewrote. **On a sandbox server,** three players, with the minute cut to three seconds: refused in the rain, and lit once the lean-to stood; it burned as the rain turned to snow and back; two were dried and the third wetted beside the same fire; at a look, at a tick and at the weather's turn all three read the lean-to's line, the fire's and the cold's, in that order. **Not tried:** a fire lit in snow on the server, which the tests do; the webclient's panel in a browser.

### Task RO-T5 — The tent, pitched and taken down
- **Goal:** the tent does what it says (ROD5, ROD6).
- **Dependencies:** RO-T1; RO-T2 for the command's form.
- **Approach:** `Tent(DurableObject, Shelter)`, 4 places, and `TENT`'s typeclass. Pitched is a stamp on the tent: who pitched it, and the exposed counter as it stood, the drying rack's form; not a `decay` record, since `settle_carried` would age a tent in a pack. `pitch tent` takes one that is carried, half a real minute; at the end it is asked again whether it is carried, then moved to the room and stamped in one step. `take down tent` acts at once and gives it back to the hands. `at_pre_get` refuses a pitched one with a line, for everyone, superusers too. Who may take it down is ROD6; one whose pitcher no longer exists is anyone's. Two tents of one name in a room are told apart by whose they are.
- **Testing:** pitched, and what the room reads; indoors; given away in the middle; a walk in the middle; `get` refused; another's `take down`; the pitcher's after a logout and a reload; the pitcher deleted; four and a fifth; two tents and eight; a tent in a sack; taken down in the rain with a fire beside (RO-T4); too much to carry, by the weight's own rules. `tests/test_wood_stone_goods.py`'s row changes on purpose.
- **Red before green:** `pitch tent` is no command.
- **Mutations:** the stamp not taken off; anyone takes it down; `get` lifts a pitched one; not asked again at the end.
- **Commit:** `feat: a tent is pitched and taken down (ROD5, ROD6)`
- *(Rev 5, 2026-12-28: `wet_over_fire` asks `stands_in(room)`, which counts every `Shelter` there whose `stands` is true, and so does `over`: a tent that lies in the room unpitched must answer false. `take down tent` calls `fire.read_in(room)` once the tent has left the room and its own line is said, as `LeanTo.crumble` does. `build fire`'s help names the lean-to alone; the tent is to be written in.)*
- **OQ-RO2, OQ-RO5, OQ-RO6.** *(Rev 2, 2026-12-28: OQ-RO6 decides how a tent gives its places, which `take_place` does in one spot, so the tent can have a rule of its own there.)* *(Rev 3, 2026-12-28: `over(body)` gives a free place in the first shelter of the room's contents, so with a tent there first the builder of a lean-to is given a place in the tent. With OQ-RO6's rule the tent refuses, and `over` goes on to the lean-to.)*
- **Shipped (Rev 6):** `de5b42e` on `feature/shelter`, tree `285371c`, parent `161b045`. **STOPP 0** (Adam, 2026-12-29, as recommended): `invite <name>`, in this commit (OQ-RO6). One place is always the pitcher's, there or not; the other three are for the invited, first come first served; the guest stands in the room when invited, and the invitation is stored on the tent and lasts until it is taken down; a tent whose pitcher has been deleted is open to all, and anyone's to take down. No migration (OQ-RO2) and no new kind in the log (OQ-RO5). While it stands the tent is seen as *pitched tent* and has that as an alias; a look says who pitched it. Whoever cannot carry it leaves it standing. *Rejected:* a place kept for the pitcher and no command, by which three strangers fill the tent; a command that takes an invitation back, since taking the tent down does; the tent laid on the ground when it is too heavy, where anyone has it. **What the source showed,** tried in a copy first: a deleted character reads as None in the stamp, so *nobody's* needed no rule; the search finds a thing by key and alias alone, so the name the room lists found nothing without the alias. **Two things that STOPP 0 did not say,** put to him before the commit: `over` asks first where a place is kept for the body, so a pitcher leaves the lean-to to others; and a running wound's clock forbids both the pitching and the taking down, as it does `build lean-to`. **Built:** `Tent`, `tents_in`, `keeps_for` and the stamp `PITCHED_ATTR` in `typeclasses/shelter.py`, where `at_post_move` takes the stamp, the alias and the places away however the tent is moved; `CmdPitchTent`, `CmdTakeDownTent` and `CmdInvite` in `commands/shelter_commands.py`; `TENT`'s typeclass; `build fire`'s help. Fifty-six tests in `tests/test_tent.py`, fifty-four red before and two that say what must not happen; 2,637 tests in 75 modules around it OK. ROM71–ROM100 killed, each by the test predicted; ROM97 survived at first, since the weather's counter stands at 0 in a test, and the test gives it a number now. ROM1–ROM70 killed again, ROM5, ROM18, ROM20 and ROM28 aimed anew. **On a sandbox server,** four players, with the half minute cut to three seconds: in the rain the pitcher and the guest went from 6 to 4 and the third to 10; the invitation outlived a reload; the tent refused another's `take down` and a superuser's `get`; taken down, the tent's line, the fire's and the cold's came in that order; given away in the middle, it was not pitched. **Not tried:** the webclient's panel in a browser, half a minute in real time, and on the server a full tent and a deleted pitcher, which the tests do. **Left as it is:** with a pitched and a loose tent in one room `get tent` can meet the pitched one and be refused; `get 2-tent` takes the other.

### Task RO-T6 — The tent's wear and its mending
- **Goal:** a tent that stands is worn by the weather, and `repair` answers it (ROD5).
- **Dependencies:** RO-T5.
- **Approach:** whole points of `condition` through `apply_wear`, one for each 12 exposed hours since the stamp, the stamp moved forward by what was charged, so the fraction is kept (DKP7). **Hours under a point stay on the tent when it is taken down,** and count at the next pitching: an evening is nine hours in spring (§4, 1), and a tent that forgot them would never wear. Read when it is looked at, when it is asked for shelter and when it is taken down; no ticker. At 0 `stands` is false, and anyone may take it down. `repair` needs no change: it finds what is carried, and cloth, twine and a needle are its defaults.
- **Testing:** 11 hours and 12; two evenings of nine, taken down between them, make one point; read a hundred times, and once, to the same number; a long absence in one reading; 1 to 0 in the rain with four under it and a fire; carried, it does not wear; mended from 0 and pitched again; another takes down a worn-out one.
- *(Rev 5, 2026-12-28: a tent worn to nothing is not deleted, so `end_fallen_soon`, which knows lean-tos alone, does not find it. A fire's reading beside one goes out in silence unless the wear that takes the last point tells the room and calls `fire.read_in(room)`; and that wear may be charged in the middle of a list, as a fire is read there.)*
- *(Rev 6, 2026-12-29: what RO-T5 left. (1) `Tent.stands` is whether the stamp is there, and the refusal of `get`, the name, the look, `tents_in` and so all three commands ask it. A tent at 0 must keep nothing off and still be pitched, so the two questions part here. (2) The stamp holds `exposed`, the counter as the tent was pitched. `at_post_move` takes the whole stamp off, so the wear is charged before the move, and the hours under a point need an Attribute of their own. (3) `pitch tent` takes the first tent in hand, whatever its condition. (4) **To decide at STOPP 0:** whether a tent of poor make begins more worn. `TentRecipe` writes no condition, so every tent begins at 100, where a garment and a weapon begin by their quality, `_apply_quality_condition` in `world/recipes.py`.)*
- **Red before green:** a tent is whole after a month outdoors.
- **Mutations:** the fraction lost at each reading; lost at the taking down; charged twice; a carried one worn; one at 0 shelters.
- **Commit:** `feat: the weather wears a pitched tent (ROD5)`
- **Shipped (Rev 7):** `ce36be8` on `feature/shelter`, tree `e6ff0a2`, parent `de5b42e`. **STOPP 0** (Adam, 2026-12-29, as recommended): (1) `pitched` is that the stamp is there, and is what `get`, the name, the look and `take down tent` ask; `stands` is pitched and above nothing, and is what a body and a fire ask. (2) While it is pitched the hours under a point are in the stamp's `exposed`, which goes forward twelve hours for each point charged; at a move what is left over is kept in an Attribute of its own, `HOURS_LEFT_ATTR`, and the next pitching begins from it. The time a tent stands at nothing is not counted. (3) A reading writes nothing. Whole points are charged when it is looked at, when shelter is asked for and at any move, a move by staff too; the last one is charged and told in one step, at once or, from a look or a fire's reading, on the reactor's next turn. (4) A tent begins by its quality, 100, 90, 70 or 50. (5) `pitch tent` passes over one at nothing, and asks again at the end; `invite` refuses one; the look says that it must be down before it can be mended. *Rejected:* the stamp taken off at nothing, by which `get` lifts it; a `decay` record, which `settle_carried` would age in a pack; a ticker; a `stands` that writes; quality as another number of hours to a point, a second scale to weigh. **Built:** `condition_now`, `charge`, `fall` and `has_fallen` in `typeclasses/shelter.py`, where `end_fallen` and `end_fallen_soon` now end any shelter that `has_fallen`, so `typeclasses/fire.py` needed no new logic; `condition_line` in `typeclasses/durable.py` takes a condition that is worked out and not charged yet, or a look would show 1 % at a tent that is done; `TentRecipe._finalize_item`. `repair` is unchanged. Thirty-two tests in `tests/test_tent_wear.py`, all red before; 2,796 tests in 83 modules around it OK. ROM101–ROM131 without ROM116, thirty, killed, each by the test predicted; ROM1–ROM100 killed again, ROM34, ROM49, ROM72, ROM73, ROM85, ROM89 and ROM90 aimed anew. ROM116 is struck: that fault never ends (§9, 4). **On a sandbox server,** four players, the half minute cut to three seconds and the weather's clock put forward by hand: two evenings of nine hours made one point; the last one went at a look at the room, with the tent's line, the fire's and the cold's in that order after the look; a superuser's `get` and an invitation were refused; it outlived a reload; a stranger took it down, could not pitch it, and it was mended to 30 % and pitched again. **Not tried:** wear in real time, and the webclient.

### Task RO-T7 — The words and the help
- **Goal:** a player sees who is dry and why they are not.
- **Dependencies:** RO-T3, RO-T4, RO-T6.
- **Approach:** a look at a shelter says how it stands and who is under it, with the looker's own names for them, and what room is left. A body that is rained on beside a full one is told once that there is no room under it, from the tick, and again only after it has had a place or left. `help shelter`, built from the tables as `help warmth` is, with *tent*, *lean-to* and *camp* as aliases, searched for collisions first; `help warmth` names the shelter among its answers. No line promises warmth, and none gives a number but the places. By the Tone Guide.
- **Testing:** nobody, one, two and a full one; oneself; a statue is not named as dry; the full line once and not at every tick; the help names no other figure; the room's list and the webclient's panel follow the display name with no field of their own.
- *(Rev 6, 2026-12-29: a look at a tent says who pitched it, by the looker's own name for them. Its description, *held taut over wooden poles*, is that of a pitched one and is read of a packed one too. `pitch tent`, `take down tent` and `invite` have a help of their own.)*
- *(Rev 7, 2026-12-29: a look at a tent at nothing says that it keeps nothing off, that anyone may take it down and that it must be down before it can be mended, in place of whose it is. `help repair` speaks of garments alone, though it mends tools and tents too; its words are to be set right here. `repair tent` at one that is pitched answers that it could not be found, since it searches what is carried.)*
- **Red before green:** the look says nothing of who is under it.
- **Mutations:** the line at every tick; the statue counted; the look gives the looker another's name.
- **Commit:** `feat: a shelter says who is under it (ROD1)`
- **OQ-RO4.**

### Task RO-T8 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is tried whole, played and merged.
- **Dependencies:** RO-T1–RO-T7.
- **Approach:** the whole suite and the mutants in a worktree, the older specs that aim at `typeclasses/fire.py` and `world/wet.py` among them (`fo_t10.toml` names `wet_over`); the protocol first on a sandbox server and then by Adam. The staff command `weather <state>` makes the rain, `world.wet.advance` by `py` is a tick, and `decay.age_by` ages a lean-to. The weather is global: set it back at the end.
- **To see in the protocol:** gathered and built by a new character with nothing in hand; dry in the rain, in `status`; a third body that is wetted; a fire lit in the rain; the fire lost when the shelter goes; a lean-to that sags, is renewed and falls; the tent pitched, refused to another, worn, mended; the temple's refusal; a reload with both standing.
- **Commit:** none of its own unless something is mended. Adam merges and tags. A `reload` is enough, unless OQ-RO2 finds tents on `pw-alpha`.
- *(Rev 6, 2026-12-29: `invite` is one more thing to see in the protocol, and a stranger who is wetted beside the tent. Before the deploy the tents on `pw-alpha` are counted, as the hoods were: `@py self.msg(str(len(evennia.search_tag("tent", category="from_prototype"))))`. An answer of 0 is that there is nothing to do.)*

### Task RO-T9 — The documents
- **Goal:** the documents say what is built.
- **Approach:** this document's *Shipped* lines and status; Housing Design (BP8, BP10, §14, §15); Temperature Design (KP6, KQ9, §15); Rest Design (NP10, NP17); BACKLOG (*Sticks as fuel*, *Survival loop tuning*, which owns the numbers from then on); the Source–Sink Ledger: the tent's sink, and sticks and fibre in the lean-to; the System Map; the Alpha Runbook's stanza; Testing Reference; Lessons; roadmap, HANDOFF, the board and README. In two commits if it is too large to read, as WT-T8 was.
- *(Rev 7, 2026-12-29: the System Map's row on Gear cites `typeclasses/durable.py:145`, which is `:148` on the branch.)*
- **Commit:** `docs: what the documents say of shelter now (RO-T9)`

---

## 7. Open questions

Each is its task's STOPP 0.

- ~~**OQ-RO1**~~ (RO-T3) — **When may a lean-to be renewed?** *Leaning:* once it has begun to sag, a third of its life gone, at the whole price and to its whole life; refused before that with nothing spent. *Against:* half the price for half the life is kinder and is a second number. *Closed (Rev 4, Adam, 2026-12-28): by the leaning.*
- ~~**OQ-RO2**~~ (RO-T5) — **Tents made before the slice** are plain `Object`s and cannot be pitched. None at home. *Leaning:* count them on `pw-alpha` before the deploy; if there is one, `swap_typeclass` by the prototype's tag, idempotent, as `world/gear_migrations.py` does. If there is none, nothing is built. *Closed (Rev 6, Adam, 2026-12-29): by the leaning; the count is RO-T8's, and not made yet.*
- ~~**OQ-RO3**~~ (RO-T1) — **Who takes a place?** *Leaning:* a character with a player, awake or knocked out. A creature takes none, since no creature is wetted; a statue takes none (ROD1). *Closed (Rev 2, Adam, 2026-12-28): by the leaning.*
- **OQ-RO4** (RO-T7) — **Does `status` say that one is under cover?** *Leaning:* no. The look at the shelter says who is under it, the tick tells whoever is not, and a row that is there only in the rain is one more thing to read.
- ~~**OQ-RO5**~~ (RO-T5) — **Is a pitching written in the activity log?** `KINDS` (`world/activity_log.py:60`) has no word for it. *Leaning:* no new kind; the lean-to is a `craft` and a `crumble`, the tent's mending a `repair`, and that is what a sink is measured by. *Closed (Rev 6, Adam, 2026-12-29): by the leaning.*
- ~~**OQ-RO6**~~ (RO-T5) — **Should one not ask whoever pitched the tent for a place in it?** Asked by Adam, 2026-12-28. By ROD1 nobody does, and four strangers can fill a tent while the one who pitched it is rained on. *Leaning:* yes, for the tent. Its pitcher always has a place, and others get one when they have been let in, by a command such as `invite <name>`, until the tent is taken down. The lean-to stays open to all, as a fire is, since anyone may renew it. *Rejected:* leaving it to `say` alone, which stops nobody who does not ask. *Against:* a pitcher who is away from the keyboard lets nobody in, and it is one command more to learn. *Closed (Rev 6, Adam, 2026-12-29): by the leaning.*

Closed by this document: **KQ9**, by ROD1. Of Housing's, **BQ3** is answered for these two rungs alone: they stand in any outdoor room, since no room is recycled.

---

## 8. Handed on

1. **To sleep and the bedroll** (roadmap *Next*, (b)): whether a tent or a lean-to gives rest anything is left whole. `over(body)` is what a sleeper asks.
2. **To Decay's step 3** (BACKLOG, the entry on what lies on floors): a tent worn to nothing that nobody takes down lies where it stood.
3. **To *Sticks as fuel*** (BACKLOG): a fire can now be lit in the rain, and only by someone with an axe.
4. **To Housing:** the hut, rung 2, is where dry and warm meet, through `is_indoor`.
5. **To *stealth, locks & theft*** (HANDOFF's queue): ROD6 is a rule about one thing, and not a law.
6. **To *Weather inertia*, part (1)** (BACKLOG): longer rains leave the mean of §4's first table alone, and make the shelter worth more.

---

## 9. Lesson candidates

For the Lessons register at RO-T9, read against the register first.

1. A mutant whose `old` still matches once can match another line than its own: WTM10's `if falls:` moved to a new branch, and it survived there. `tools/due.py` counts matches and saw nothing. When a task writes a line that an older spec quotes, the older spec is run (RO-T1).
2. A number that comes out right can come out right for another reason: in the sandbox the third body was wetted because it had never logged in and was a statue, not because the lean-to was full. Whoever a test needs awake is shown to be awake before the number is read (RO-T2).
3. A reading that ends something can come in the middle of a list that holds the thing it ends: a fire's name is read as the room is listed, and the lean-to it would have ended came later in the same list. What a reading finds to be over is ended on the reactor's next turn, `delay(0, ...)`, and the words then come in the order things happened (RO-T4).
4. A mutant can make a run that never ends: a tent that falls at every reading reads its fire, and the fire's reading asks for its fall. The run stood for eight minutes and looked like a slow one. A worker that has used as much time as has passed is in a loop; and a mutant whose `new` leaves an empty body, or begins with a line break that TOML takes away, does not parse and proves nothing (RO-T6).

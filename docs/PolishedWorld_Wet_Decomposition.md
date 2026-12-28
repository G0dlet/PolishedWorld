# PolishedWorld — Wet Decomposition (Temperature Design's KP7: WT)

> **Rev 10 · 2026-12-28** — docs only, on `main`, in WT-T8b, with Lessons Rev 52, Testing Reference Rev 57, roadmap Rev 160, `docs/system_designs/HANDOFF.md` Rev 76, `docs/board.md` and README Rev 279: the status line, WT-T8b's *Shipped* line, and where each lesson candidate went (§9). **The slice is DONE;** its tag is not deployed. No choice of §2 changes. The next free mutant is WTM76.
> **Rev 9 · 2026-12-28** — docs only, on `main`, in WT-T8a, with Temperature Design Rev 9, BACKLOG Rev 226, the Source–Sink Ledger Rev 14, the System Map Rev 31, the Alpha Runbook Rev 47 and README Rev 278: the status line, WT-T8 split in WT-T8a and WT-T8b, and WT-T8a's *Shipped* line. No choice of §2 changes. WT-T8b, the close, is next, and the next free mutant is WTM76.
> **Rev 8 · 2026-12-28** — docs only, on `main`, with README Rev 277: the status line, WT-T7's *Shipped* line, and a dated note at WT-T8. `feature/wet` is merged as `53ea1d4` (PR #63) and tagged `alpha-20261228`; it is not deployed. No choice of §2 changes. WT-T8, the documents, is next and last, and the next free mutant is WTM76.
> **Rev 7 · 2026-12-27** — docs only, on `main`, with README Rev 276: the status line, WT-T6's *Shipped* line, and dated notes at WT-T7 and WT-T8. `feature/wet` holds a seventh commit, `aa50fe3`; nothing is merged. No choice of §2 changes. WT-T7, the suite, the protocol and the merge, is next, and the next free mutant is WTM76.
> **Rev 6 · 2026-12-27** — docs only, on `main`, with README Rev 275: the status line, WT-T5's *Shipped* line, and dated notes at WT-T7 and WT-T8. `feature/wet` holds a sixth commit, `e6abbd3`; nothing is merged. No choice of §2 changes. WT-T6 is next, and the next free mutant is WTM64.
> **Rev 5 · 2026-12-27** — docs only, on `main`, with README Rev 274: the status line, WT-T4's *Shipped* line, and dated notes at WTD6, WT-T5 and WT-T7. `feature/wet` holds a fifth commit, `6f4120e`; nothing is merged. No choice of §2 changes. WT-T5 is next, and the next free mutant is WTM51.
> **Rev 4 · 2026-12-27** — docs only, on `main`, with README Rev 273: the status line, WT-T3's *Shipped* line, OQ-WT1 closed (a soaked body with nothing on that warms is a step colder), and dated notes at WTD8, §4's fourth table, WT-T4, WT-T7 and WT-T8. `feature/wet` holds a fourth commit, `f3f421f`; nothing is merged. No choice of §2 changes. WT-T4 is next, and the next free mutant is WTM39.
> **Rev 3 · 2026-12-27** — docs only, on `main`, with README Rev 272: the status line, WT-T2's *Shipped* line, OQ-WT2 closed without a migration, and dated notes at the rough scope, WT-T7's commit line and WT-T8. `feature/wet` holds a third commit, `bff008d`; nothing is merged. No choice of §2 changes. WT-T3 is next, and the next free mutant is WTM28.
> **Rev 2 · 2026-12-27** — docs only, on `main`, with BACKLOG Rev 225 and README Rev 271: the status line, WT-T1's *Shipped* line, and dated notes at WT-T3's *Testing* and WT-T7's protocol. `feature/wet` holds two commits, `1ce79cd` and `bd1a394`; nothing is merged. No choice of §2 changes. WT-T2 is next, and the next free mutant is WTM19.
> **Rev 1 · 2026-12-27** — first version, docs only, with `docs/system_designs/PolishedWorld_Temperature_Design.md` Rev 8, BACKLOG Rev 224, roadmap Rev 159, `docs/system_designs/HANDOFF.md` Rev 75 and README Rev 270. Decomposes wet (KP7), the slice the roadmap's *Next* puts before the decision on the reserve. Eleven choices (WTD1–WTD11), all taken by Adam on 2026-12-27, each as recommended, and eight tasks (WT-T1–WT-T8). **In short:** rain and snow make a body *damp*, *wet* and *soaked*, and each word takes a quarter of what its clothes warm; a roof, a fire and fair weather dry it; the hood gets the first rain protection; and the open air dries twice as fast as KP7 has it, since at KP7's rates a body that stays outdoors is wet most of the time.
> **Canonical:** `docs/PolishedWorld_Wet_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** `docs/system_designs/PolishedWorld_Temperature_Design.md` KP7 with its Rev 3 and Rev 7 notes, KP6, KP8, KP10, J5, §2.3, §15, KQ4, KQ7 and KQ9; `docs/roadmap.md`, *Next*; `docs/PolishedWorld_Cold_And_Heat_Decomposition.md` THD1–THD8, whose reading, lines and pushes this slice builds on.
**Status:** **DONE** (Rev 10). WTD1–WTD11 are locked (§2). WT-T1 to WT-T7 are done: `feature/wet` is merged as `53ea1d4` (PR #63) and tagged `alpha-20261228`, and it is not deployed; the deploy is the Alpha Runbook's (§7, *Wet on a running database*) and no task of this document. WT-T8, the documents, is done in two commits. What comes after is in `docs/roadmap.md`, *Next*.
**Feature branch:** `feature/wet`, one branch and one merge. Create it with `git switch -c feature/wet --no-track origin/main`, or in a worktree, when WT-T1 writes code. WT-T8 goes on `main`.
**Rough scope:** eight tasks, of which six write code (WT-T1–WT-T6), one is the suite, the protocol and the merge (WT-T7) and one writes documents (WT-T8). One new module, `world/wet.py`, and one new Attribute, `db.wet`, gone when a body is dry. No new command, trait, typeclass, recipe, item or ticker. Whether hoods already made need a migration is OQ-WT2. *(Rev 3: none do, there being none.)*
**Philosophy:** skynda långsamt — the rain is felt before anyone decides whether the cold may kill.
**Labels:** WT (the slice), WTD (choices, §2), WT-T (tasks), WTM (mutations), OQ-WT (open questions). None of them had a hit before a digit in the repository's tracked files at `02272ce`.

---

## 1. What the slice is

Rain falls on a third of the spring and does nothing to the one who stands in it. The straw hat says it keeps the rain off, and there is nothing to keep off. `db.wet` is written by no code, `rain_protection` is read by none, and *wet* and *soaked* stand in the short description's vocabulary without a reader.

After the slice, a body outdoors in rain or snow gets wet by steps and is told so; its clothes warm it less; a hood halves it; a roof, a fire and fair weather dry it; and `status`, a look, the short description and the panel say the same thing.

**What it leaves alone, by decision:**

- **The reserve and *Exposed*** (KP3, KP4), which come after it. Nobody is harmed by being wet.
- **Night and the summer day** (KP5) and **wind** (KP9).
- **A dry shelter that is not a warm one** (KP6, KQ9). The tent is Housing's rung, and shelters nobody until then (WTD5).
- **Oilcloth and full rain protection:** `docs/system_designs/HANDOFF.md`'s queue, *rainwear & waterproofing*.
- **Sticks as fuel** (BACKLOG), which asked to be read again here (§8, 3).
- **Wading and swimming, wet tinder, bowstrings and food.** The weather is the one thing that wets, and a body the one thing that is wetted.
- **The numbers of the thermal model:** bands, multipliers and warmths stay.

---

## 2. The choices

WTD1–WTD5 were put to Adam at STOPP 0's first part on 2026-12-27, and WTD6–WTD11 at its second, the same day. All eleven were taken as recommended. One question he asked with his answer is OQ-WT1.

- **WTD1 — A whole number, 0 to 12, in `db.wet`, stepped by the survival tick.** Four points are a word: 1–4 *damp*, 5–8 *wet*, 9–12 *soaked*. The one writer is the new `world/wet.py`; the Attribute is removed at 0. **Departs from KP7's 0–3:** *every other tick* and a halved rate want a memory between the ticks, and finer points are that memory. *Rejected:* a stored time read lazily, which must be written again at each step under a roof, each fire and each turn of the weather; and a buff from Evennia's contrib, whose clock knows nothing of the room.
- **WTD2 — The rates, a tick:**

  | Outdoors, rain | Outdoors, snow | Outdoors, clear | Outdoors, fog | Under a roof | By a lit fire |
  |---|---|---|---|---|---|
  | +4 | +2 | −4 | −2 | −4 | −8 |

  Rain and snow are KP7's. **Departs from KP7** in the open air: clear weather dries twice as fast, and fog, which did not dry, does so at half that. The fire's rate stands in place of the roof's and is not added to it. *Rejected:* KP7's own drying (§4, 3).
- **WTD3 — Each word takes a quarter of the worn warmth,** on the sum before rounding, as KP7 has it: *soaked* keeps a quarter. It lowers the one sum `worn_warmth` gives, so the stress, the word, the lines, the look and the panel follow, and rain cools whoever wears too much. *Rejected:* a flat step off the sum. Six garments soaked in the snow would still be *comfortable*.
- **WTD4 — The hood gets rain protection 1, which halves rain and snow.** It is one cloth, its scroll lies in the temple, and it wears already. A hood worn to nothing protects nothing (THD5's rule). The greatest protection worn counts, where KP7 sums. The straw hat gets 1 as well, though it has no recipe, since straw has no source. **2, which stops the wet altogether, is not built:** no garment would have it. *Rejected:* protection on the robe, which is plain cloth: with the hood it would leave a dressed body never wet.
- **WTD5 — No new dry shelter.** Fair weather dries as fast as a roof does (WTD2), and that carries where no roof is near. *Rejected:* half a roof under the trees. It is a third kind of room, and the fire, the drying rack and the decay clock would each have to learn it.
- **WTD6 — A line for each worse word, and one when dry,** by THD7's rule: an easing to a milder word is silent. They hold in rain and in snow, dressed and naked:

  | Word | To the body |
  |---|---|
  | damp | *Water trickles down the back of your neck.* |
  | wet | *The wet has got through at your shoulders and your knees.* |
  | soaked | *You are soaked to the skin.* |
  | dry | *You are dry again.* |

  They are needed: a body in six garments is soaked by a spring rain, and all it hears is that the heat lets go (§4, 5). *Rejected:* a silent *damp*, which leaves a newcomer longer without knowing that the rain does anything. *(Rev 5, 2026-12-27: one who logs in wet is told again in rain and snow, but not while it dries, since the lines say that the wet gets in; it hears only that it is dry again.)*
- **WTD7 — The tick changes the wet last,** after the drains, and then reckons the stress again if the word moved. So `status` says what the next tick will charge, which is THD2's promise. *Rejected:* first in the tick. It charges for a word nobody has been shown.
- **WTD8 — `status` has a row of its own, only when the body is not dry,** under *Warmth*: *Wet: soaked (your clothes warm you less)*. The parenthesis is left out where the clothes give no warmth to lose. `help warmth` gets a paragraph, with *wet* and *rain* as aliases. No number (KQ6). *Rejected:* both words in one row, which mixes two causes. *(Rev 4, 2026-12-27: it stands where the rounded warmth has fallen, so *damp* on one or two garments has none; and a soaked body with nothing on that warms has its own, *(it chills your bare skin)*, by OQ-WT1.)*
- **WTD9 — Others see *wet* and *soaked*, and not *damp*.** The look has a sentence between the clothes and the cold, *She is wet.* or *She is soaked to the skin.*, so cause stands before effect. The short description takes *wet* or *soaked* in the place that waits for it, after wounds and before tiredness (`STATE_READERS`). *Rejected:* *damp* too, which would stand under nearly everyone after a shower.
- **WTD10 — The panel has a row of its own,** hidden when the body is dry, with no icon until one is drawn. *Rejected:* waiting with the panel, which makes two places say two things.
- **WTD11 — Three who are treated apart.** A death leaves the body dry, since it wakes under the temple's roof. One still in the creation menu is not wetted. One who logs out keeps the wet, since a statue does not tick (KG6). *Rejected:* drying at login, which makes logging out the best towel.

---

## 3. Verified source anchors (read 2026-12-27, `main` at `02272ce`)

| Need | Where |
|---|---|
| What wets | `wet_over(room)` `typeclasses/fire.py:63`: *raining* or *snowing* over a room that is not `is_indoor`, else None |
| The weather, its roll and its span | `world/weather.py`: `SEASON_ALLOWED_WEATHER` `:28`, `roll_weather` `:44`, `get_current_weather`; every 1800 s, `server/conf/settings.py:104` |
| What warms a room | `thermal.radiant_warmth(room)` `world/thermal.py:216`, from `Fire.radiant_warmth` `typeclasses/fire.py:174` |
| The sum wet lowers | `worn_warmth` `world/thermal.py:187`, its `round(total)` `:213`; its one caller in production is `comfort_of` `:236` |
| Applying it | `apply_thermal_stress` `world/thermal.py:263`; the lines' form, `_tell_change` `:304` |
| The tick | `_deplete_character` `world/survival_ticker.py:71`: the stress first `:99`, the warnings `:129`, then the push; `SURVIVAL_TICK_INTERVAL` 600 s, `server/conf/at_server_startstop.py:29` |
| Rain protection | `typeclasses/clothing.py:81`, reserved; `STRAW_HAT` `world/prototypes.py:825`, `HOOD` `:869` |
| The hood's source | `HoodRecipe` `world/recipes.py:372` (cloth ×1, `requires_knowledge`); `alpha.scroll.hood` `world/seed_data.py:437`, in the temple |
| `status` | the *Warmth* row, `commands/character_commands.py:125` |
| A look | `Character.get_display_desc` `typeclasses/characters.py:1061`, its tuple of parts |
| The short description | `WET_WORDS` `world/sdesc.py:134`, `_wet` `:176`, `STATE_READERS` `:197`; `_forget_look` `typeclasses/clothing.py:34` for its memo |
| The panel | `survival_snapshot` `world/client_state.py:195`; `web/static/polishedworld/js/pw_survival.js`; `#pw-survival-warmth` in `web/templates/webclient/webclient.html` |
| Death, and coming back | `at_character_death` `typeclasses/characters.py:2364`, the vitals from `:2525`; `at_post_puppet` `:688`, where `ndb.comfort_told` is emptied |
| The help | `world/warmth_help.py` |

**No contrib does this.** Evennia 6.1.0's `contrib` has room states (`extended_room`, in use) and timed buffs (`buffs`, in use), and no wet body.

**The Legend books:** *Arms of Legend* has the *Umbrella Hat* (p. 36, `docs/reference/arms_of_legend.md:772`), a reed hat that keeps the rain off the head, which is the straw hat's kin; no rule for a wet body was found there. The core book is not in the repository and was not read for one.

---

## 4. What was run

At home, 2026-12-27, with the live functions, in a copy of the tree outside the repository; the rooms were counted in the home database, opened read-only.

1. **The rain.** The weather is drawn anew every half hour, evenly among the season's states.

   | | Share of the time | A spell, mean | Survival ticks |
   |---|---|---|---|
   | Spring and summer, rain | 33 % | 45 min | 4.5 |
   | Autumn, rain, and as much snow | 25 % each | 40 min | 4 |
   | Winter, snow | 33 % | 45 min | 4.5 |

   Minutes are real ones; 45 are three game hours. An hour's play meets rain or snow seven times in ten, and in autumn nearly nine.
2. **Roofs and fires.** 2,401 rooms, and **one roof, the Old Temple.** Half the world is within 36 steps of it, the farthest room 62, and a step has no delay, so the roof is less than a tick away on foot. No fire can be built under open sky in the rain; under the temple's roof it can.
3. **How much of the time a body that never goes under a roof is *wet* or *soaked*,** simulated over 300,000 ticks a row:

   | | KP7, bareheaded | KP7, protection 1 | WTD2, bareheaded | WTD2, hood |
   |---|---|---|---|---|
   | Spring | 72 % | 60 % | 42 % | 25 % |
   | Autumn | 84 % | 74 % | 53 % | 39 % |
   | Winter | 60 % | 33 % | 25 % | 10 % |

   KP7's rates are Valheim's trap (§2.3 of the design). An hour out in spring from dry: 41 % are ever *soaked* bareheaded, 11 % in a hood.
4. **The wardrobe.** Six pieces can be made and worn at once besides armour: hood, linen shirt, reversible clothes, robe, breeches, leather boots; warmth 6. None has rain protection. The words, by worn warmth when dry:

   | Worn warmth | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---|---|---|---|---|---|---|---|
   | Winter or snow, dry | very cold | very cold | cold | chilly | – | – | – |
   | damp | very cold | very cold | cold | cold | chilly | – | – |
   | wet | very cold | very cold | very cold | cold | cold | cold | chilly |
   | soaked | very cold | very cold | very cold | very cold | very cold | very cold | cold |
   | Spring or autumn without snow, dry | chilly | – | – | – | – | warm | hot |
   | damp | chilly | – | – | – | – | – | – |
   | wet | chilly | chilly | – | – | – | – | – |
   | soaked | chilly | chilly | chilly | – | – | – | – |

   (Rev 4, 2026-12-27: by OQ-WT1 the last row's first cell, spring or autumn, soaked and with nothing on, is *cold*. The table is typed in `tests/test_wet.py`, and every other cell held.)

   A dash is *comfortable*. **So wet bites where it snows,** and in rain only on one or two garments. Where it is warm it is a relief.
5. **The game's own tick, with WTD1–WTD4 and WTD7 written into the copy.** Six garments in the snow with no protection: *chilly* at the third tick and *cold* at the fifth; with a hood that protects, *chilly* at the fifth. Six garments in a spring rain: soaked at the third tick, and the one line said is *The heat lets go of you.*, at the first, since six are too many for a dry spring day. Nothing says wet, which is why WTD6 has its own lines. Soaked to dry: three ticks under a roof, two by a fire. The modules around it, 290 tests, were OK with the change in.

**Not run:** anything in the game; the lines, the look and the panel; a player's own mix of indoors and out; the short description with a wet body (the probe's body had no appearance).

---

## 5. Dependency graph

```
WT-T1  the state, its rates, the row in `status`
  ├── WT-T2  the hood and the hat
  └── WT-T3  wet clothes warm less
        ├── WT-T4  the lines, and the help
        ├── WT-T5  others see it
        └── WT-T6  the panel
              └── WT-T7  suite, mutants, protocol, merge
                    └── WT-T8  the documents
```

WT-T2 may change places with WT-T3. Everything lands in one merge, so no player meets a half of it.

---

## 6. The tasks

Each begins with its own STOPP 0 and `python3 tools/due.py` over its files.

### Task WT-T1 — The state, its rates, and `status`
- **Goal:** a body gets wet and dries, and `status` says so (WTD1, WTD2, WTD7, WTD8, WTD11).
- **Dependencies:** none.
- **Approach:** `world/wet.py`: the rates and the words in one table each; one reading (the word, 0–3) and one writer, `advance(char)`, which returns whether the word moved. What falls comes from `fire.wet_over`, so the rain that puts a fire out is the rain that wets. `_deplete_character` calls it after the drains and before the warnings. Nowhere (no location) and in the creation menu it does nothing. `at_character_death` removes the Attribute with the other vitals. `status`: the row, without its parenthesis, which comes when it is true (WT-T3).
- **Testing:** each cell of WTD2's table; the ends 0 and 12; the words at 1, 4, 5, 8, 9 and 12; dry leaves no Attribute, and a dry body in fair weather writes nothing; the fire's rate and not both; ash dries nothing; a pinned *cold* room under a roof dries; death; the menu; a character without a session is not touched; the tick charges what `status` said before it.
- **Red before green:** a tick in the rain leaves no trace.
- **Mutations:** a rate's sign; the clamp at each end; the roof's and the fire's rate added; a word's threshold moved by one; the Attribute kept at 0; the call moved first in the tick; the death's line gone.
- **In-game check:** none of its own; WT-T7's.
- **Commit:** `feat: rain and snow wet a body, and a roof, a fire and fair weather dry it (WTD1, WTD2)`
- **Shipped (Rev 2):** `1ce79cd` on `feature/wet`, tree `0b99de2`, parent `35aaf1c`. **STOPP 0** (Adam, 2026-12-27, as recommended): two readings, `step_of` (0–3) for the clothes and the lines and `word_of` for what is shown; `clear`, so that a death goes through the one writer; the rain asked for before the fire, since a fire that is asked under rain goes out in silence; the row's label stays *Wet:*, though its middle word makes it *Wet: wet*. *Rejected:* a named tuple as `Comfort` is, since wet has neither side nor cost; the Attribute removed by `at_character_death` itself; *Skin:* as the label. **What the source showed:** the weather is the global one, as for a fire, so a room whose weather is pinned by hand to snow is cold and wets nobody. **Built:** `world/wet.py`; its call in `_deplete_character`, the death's line, the row in `status` and a sentence in its help. Twenty-four tests, twenty of them red before and four that say what must not happen; 2,168 tests in the modules around it OK. WTM1–WTM18 killed, each by the tests predicted. CLM33 (`cl_t7.toml`), which the call had unhooked, is aimed again and killed.
- **Beside it (Rev 2):** `bd1a394`, tree `63b9fc2`, parent `1ce79cd`, a commit of its own: BACKLOG *A body brought down and killed gets up where it comes back*, whose trigger is a branch that opens `at_character_death`. `fight.stand` takes the fall's stamp off, after the room has been told of the death, since that line asks whether the body lay. Three tests, red before; 3,377 tests in the modules around it OK; DTM8 and DTM9 (`death_prone.toml`) killed.

### Task WT-T2 — The hood and the hat
- **Goal:** a hood halves what falls (WTD4).
- **Dependencies:** WT-T1.
- **Approach:** `rain_protection` 1 on `HOOD` and `STRAW_HAT`; the comments that call it reserved are mended, in `world/prototypes.py` and `typeclasses/clothing.py`. `world/wet.py` reads the worn garments, the greatest protection and not the sum, and a garment at condition 0 as none. The hood's `desc` says that it sheds rain, in words. The source–sink ledger has the use.
- **Testing:** the hood in rain and in snow; the hat; a hood carried and not worn; one worn to nothing; two protecting garments as one; a garment without the Attribute; drying is not halved; hoods made before (OQ-WT2).
- **Red before green:** a hooded body is as wet as a bare one.
- **Mutations:** the sum for the greatest; the carried hood counted; condition 0 protects; the drying halved.
- **Commit:** `feat: a hood keeps half the rain off (WTD4)`
- **OQ-WT2.** *(Rev 3: closed, §7.)*
- **Shipped (Rev 3):** `bff008d` on `feature/wet`, tree `52382f1`, parent `bd1a394`. **STOPP 0** (Adam, 2026-12-27, as recommended): a point of protection takes half of what falls, so 2 would stop it, and nothing has 2; the halving stands where the rain and snow are read, so what dries cannot be halved; the hood's text gains *It sheds the worst of the rain and the snow.*, and the straw hat's said so already; the ledger waits for WT-T8. *Rejected:* protection read as had or not had, under which no test can tell the greatest from the sum; the halving by the sign of the points; a ledger row on `main` for code that is not merged. **What the source showed:** `CLOTHING_TYPE_LIMIT` allows one hat, so a hood and a straw hat are never worn together by the command, and the test puts both on past it. A protecting garment protects whole until its condition is 0. **Built:** `_protection` in `world/wet.py`, and `_rate` takes the body too; the Attribute on two prototypes; the comments mended. Eleven tests, nine of them red before and two that say what must not happen; 3,971 tests in 135 modules OK, one skipped. WTM19–WTM27 (`wt_t2.toml`) killed, each by the tests predicted; WTM2 and WTM3, whose line changed, are aimed again, and WTM1–WTM18 killed once more. Nothing is played.

### Task WT-T3 — Wet clothes warm less
- **Goal:** each word takes a quarter of the worn warmth (WTD3).
- **Dependencies:** WT-T1.
- **Approach:** `worn_warmth` multiplies its total before the one rounding. `thermal` and `wet` read each other, so one of them imports at the call. The tick reckons the stress again when the word has moved, so the cold's own line comes in the same tick. The parenthesis in `status`, where the clothes have warmth to lose.
- **Testing:** §4's fourth table, all of it, typed and not computed; condition and wet together, rounded once; armour in the rain; the parenthesis dressed, naked and in a straw hat alone; a word that moves in the tick is charged at the next one. *(Rev 2, 2026-12-27: that last is WTD7's own test, and it can only be written here. Until wet clothes warm less no charge shows the order, so WT-T1's test asks how wet the body was when the stress was reckoned.)*
- **Red before green:** a soaked wardrobe warms as a dry one.
- **Mutations:** the share before the condition's sum is rounded; a quarter for a half; the second reckoning gone; the parenthesis for a naked body.
- **Commit:** `feat: wet clothes warm less (WTD3)`
- **OQ-WT1.** *(Rev 4: closed, §7.)*
- **Shipped (Rev 4):** `f3f421f` on `feature/wet`, tree `ea5e179`, parent `bff008d`. **STOPP 0** (Adam, 2026-12-27, as recommended): OQ-WT1, yes at *soaked* alone; and the parenthesis where the rounded warmth has fallen, not wherever a garment warms. *Rejected:* the step at *damp* or *wet* already, which makes every shower a punishment; the step for one soaked garment too, which breaks WTD3's table; a parenthesis that promises a cost there is none of. **What the source showed:** the rounding eats the whole quarter of one garment and of two. `thermal` imports `wet` at its top, and `wet` still imports `thermal` at the call. **Built:** `WARMTH_LEFT`, `warmth_left` and `cost_of` in `world/wet.py`, with the two costs in words; `worn_warmth` takes the share before its one rounding, answers `dry=True` as if the body were dry, and −1 for one that is soaked and wears nothing that warms (a straw hat, or a garment worn to nothing, does not); the tick's second reckoning, only when the word has moved. Fifteen tests, twelve of them red before and three that say what must not happen, and two of WT-T1's changed; 2,774 tests in 85 modules OK. WTM28–WTM38 (`wt_t3.toml`) killed, each by the tests predicted; WTM8 and CLM33, whose lines changed, are aimed again, and WTM1–WTM27, CLM32, CLM33 and THM7–THM14 killed once more. Nothing is played.

### Task WT-T4 — The lines, and the help
- **Goal:** the player is told when it gets worse and when it is over (WTD6, WTD8).
- **Dependencies:** WT-T3.
- **Approach:** in `world/wet.py`, by `thermal._tell_change`'s form: what was told last in `ndb`, empty reads as dry, `at_post_puppet` empties it, the dying and the unmade are not told. The wet's line comes before the cold's in a tick that has both. *(Rev 4, 2026-12-27: the tick's second reckoning, which says the cold's line, comes straight after `advance`, so the wet's is said in `advance` or between the two. What the wet costs, in words, is `CLOTHES_COST` and `BARE_COST` in `world/wet.py`.)* `help warmth`: a paragraph on what wets, what it costs and what dries, its words read from the table; the aliases *wet* and *rain*, searched for collisions first.
- **Testing:** each worsening once; an easing silent; dry has its line, and a body never told has none; after a reload; both lines in one tick, in their order; no line from a step; the help names no number.
- **Red before green:** nothing is said.
- **Mutations:** the line at every change; the baseline not written; the order turned; *dry again* to one who was dry.
- **Commit:** `feat: a body is told when it gets wet and when it is dry (WTD6)`
- **Shipped (Rev 5):** `6f4120e` on `feature/wet`, tree `1643f63`, parent `f3f421f`. **STOPP 0** (Adam, 2026-12-27, as recommended): a body that dries is not told of a worse word after a login, and the word is noted in silence, so that *dry again* comes; a death forgets what was told, and is silent; the order as it is when snow begins to fall; the paragraph in `help warmth`. *Rejected:* the cold's rule unchanged, by which one who dries in the sun reads that the wet has got through; a guard for the dying, which could never be reached, since only the tick calls `advance` and a death is over within its call; the cold's line held back. **What the source showed:** the line must be said when the number stands still too, or one who logs in soaked in the rain never hears it. When snow begins to fall, the tick's first reckoning tells the snow's own cold, so one tick can say *Gooseflesh rises*, then the wet, then the cold that the wet brings: the wet's line comes before the cold it brings, and not before the snow's. **Built:** `WORSE`, `DRY` and `_tell_change` in `world/wet.py`, called in `advance`, with `ndb.wet_told`; `clear` forgets it and `at_post_puppet` empties it; the paragraph and the two aliases in `world/warmth_help.py`, which collided with nothing. Eighteen tests, sixteen of them red before and two that say what must not happen, and four older ones changed; 3,416 tests in 104 modules OK. WTM39–WTM50 (`wt_t4.toml`) killed, each by the tests predicted; WTM15, whose line is gone, is aimed again, and WTM1–WTM38, THM15–THM24, CLM32 and CLM33 killed once more. Nothing is played.

### Task WT-T5 — Others see it
- **Goal:** a look and the short description show who is wet (WTD9).
- **Dependencies:** WT-T1.
- **Approach:** one part more in `get_display_desc`'s tuple, before `comfort_of(self).seen`. `sdesc._wet` reads `world/wet.py`. When the word others see changes, the memo is dropped and the room pushed, as `wear` does. *(Rev 5, 2026-12-27: `db.wet` is written in two places in `world/wet.py`, `advance` and `clear`, and `advance` no longer calls `clear`.)*
- **Testing:** the sentence at *wet* and *soaked* and not at *damp*, to others and to oneself; its place; the short description's word, a wound's before it and tiredness's after; the room's panel hears of it once; a statue; the length's rule still drops the build first.
- **Red before green:** the look says nothing.
- **Mutations:** *damp* shown; the part after the cold; the readers' order; the memo kept.
- **Commit:** `feat: a wet body is seen (WTD9)`
- **Shipped (Rev 6):** `e6abbd3` on `feature/wet`, tree `d97a753`, parent `6f4120e`. **STOPP 0** (Adam, 2026-12-27, as recommended): one table of what others see, which the look and the short description both read; the room pushed when what is seen moves, and not when *damp* comes or goes; the death drops the memo itself, just before it pushes the rooms; a statue and a body on the ground stay as they are. *Rejected:* two lists of words, which can come to differ; a push each time `advance` returns True; the memo dropped in `clear`, which would mend a wound's word too, but only as long as `clear` runs after the wounds are restored; the wet hidden on a statue, since the body on the ground would still show it. **What the source showed:** the short description is kept for a second and a death pushes its rooms within it, so one who died bleeding with nothing on was *a bleeding, lean, grey-eyed woman* on the temple's panel, before this slice too. A gauge that crosses into *haggard* still pushes nothing (Names NM-T17); wet does, by WTD9. A body on the ground is named by what its owner is now, so it is *soaked* when its owner walks in the rain. **Built:** `SEEN` and `seen_of` in `world/wet.py`, and the push in `advance`; `_wet` and `WET_WORDS` in `world/sdesc.py`; the part in `get_display_desc`; the memo's line in `at_character_death`. Eleven tests, all red before; 3,791 tests in 122 modules OK, one skipped. WTM51–WTM63 (`wt_t5.toml`) killed, each by the tests predicted; MLM115e, whose lines changed, is aimed again, `ml_t6.toml` names its module by the name it has now, and WTM1–WTM50, THM36, THM37, THM39–THM42, MLM15–MLM19 and MLM114–MLM115e killed once more. Nothing is played.

### Task WT-T6 — The panel
- **Goal:** the survival panel says the word `status` says (WTD10).
- **Dependencies:** WT-T1.
- **Approach:** `survival_snapshot` gets `wet`, the word or None. A row under *Warmth*, hidden without it; an older page without the row and an older snapshot without the key both keep the rest, as lock 7 has it. The state moves in the tick and at a death, and both push `survival` already, so no push is added.
- **Testing:** the snapshot's word is `status`'s; the row shown and hidden; the older page; the markup's ids; the contrast; `node --test tests/js/*.js`; the census of pushes unchanged.
- **Red before green:** the snapshot has no such key.
- **Mutations:** the row never hidden; the word taken from another reading.
- **Commit:** `feat(webclient): the survival panel says how wet you are (WTD10)`
- **Shipped (Rev 7):** `aa50fe3` on `feature/wet`, tree `cd84dc6`, parent `e6abbd3`. **STOPP 0** (Adam, 2026-12-27, as recommended): `wet` is the bare word or None; the row in the descriptions' grey, without a rule of its own, since it shows only while the body is wet; the cost left to `status`, as the warmth's is. *Rejected:* `{"word": …}` as the warmth has, since wet has no side; `seen_of`, which hides *damp*; the word in blue, which is the cold's on the row above; the thirst bar's water colour, whose contrast on the panel is 3.5 where text asks 4.5. **What the source showed:** the *Approach* holds, and no push is added: `db.wet` is written by `advance` and `clear` alone, and the tick and the death push `survival` after them, as a login does. **Built:** `wet` in `survival_snapshot`; the row in `webclient.html`; `writeWet` in `pw_survival.js`, with its lock 8. Three tests in `tests/test_wet.py`, one in the theme's and six in Node, and four of the panel's own changed; all red before but two that say what must not happen. 2,634 tests in 72 modules OK, one skipped; Node 227 of 227. WTM64–WTM71 (`wt_t6.toml`) and WTM72–WTM75 (`wt_t6_node.toml`, by hand) killed, each by the tests predicted, and THM53 and THM55–THM58 killed once more. **Seen in a browser** as a static page with made-up snapshots, wide and at a phone's width. **Not tried:** the panel against a running server. Nothing is played.

### Task WT-T7 — The suite, the mutants, the protocol and the merge
- **Goal:** the branch is tried whole, played and merged.
- **Dependencies:** WT-T1–WT-T6.
- **Approach:** the whole suite and the mutants in a worktree; the protocol first on a sandbox server and then by Adam. The staff command `weather <state>` makes the rain. **The tick is ten minutes, so the protocol calls `world.wet.advance` by `py`** where only the wet is asked for, and waits for one real tick for the lines. The weather is global: set it back at the end, and take off any pinned room.
- **To see in the protocol:** three words in the rain, in `status`, the panel and the lines; the hood beside a bare head; the temple; a fire after the rain; six garments in the snow; the look and the short description, with two characters; dry again. *(Rev 2, 2026-12-27: and a body that is brought down and dies lying, for `bd1a394`: in the temple it stands and can walk at once, and nobody reads that it scrambles up.)* *(Rev 4, 2026-12-27: and a body with nothing on, soaked in the rain, whose row says that it chills the bare skin. `advance` by `py` moves the wet and not the stress, so the cold's line waits for the tick; `status` is right at once.)* *(Rev 5, 2026-12-27: `advance` by `py` says the wet's own line at once, so only its order with the cold's needs a real tick. And: a death while soaked, after which nothing says dry; a logout and a login in the rain and under a clear sky; `help wet`.)* *(Rev 6, 2026-12-27: the look, the short description and the room's panel are read by the other character, who sees nothing at *damp*; one that logs out soaked is a statue *depicting a soaked* body; and a death while soaked with the other in the temple, whose panel says neither *soaked* nor *bleeding*.)* *(Rev 7, 2026-12-27: `advance` by `py` pushes the room and not one's own panel, so each such line is followed by a push or a step; the tick needs neither. `world` is no name in `py`; both lines were tried through the command: `py __import__("world.wet", fromlist=["x"]).advance(me)` and `py __import__("world.client_state", fromlist=["x"]).push(me, "survival")`. The panel has not been seen against a running server, and a browser may keep the old script until a forced reload.)*
- **Commit:** none of its own unless something is mended. Adam merges and tags. A `reload` is enough, unless OQ-WT2 ends in a migration. *(Rev 3: it did not. The hoods on `pw-alpha` are counted once more at the deploy, §7.)*
- **Shipped (Rev 8):** merged as `53ea1d4` by PR #63 with a merge commit (parents `80e5fa3` and `aa50fe3`), tree `1b26cb5`, the tree `git merge-tree --write-tree` gave before the PR and the one the suite ran on; tagged `alpha-20261228`, annotated (`533e08d`), on the merge commit. The tag carries PR #61 (`696174d`) and PR #62 (`b3b2675`) too. Not deployed. **STOPP 0** (Adam, 2026-12-27, as recommended): the suite in one run on the merge's tree; every mutant of the slice and the older specs that aim at what it changed; the protocol in four parts, one a reply; a test character dies, and not Adam's own. **The whole suite:** `Ran 6089 tests in 756.992s`, `OK (skipped=1)`, the number a count of `tests` gives. **Mutants,** in copies: 132 of 132 killed, each by the tests its spec names, eight of them (WTM72–WTM75, THM55–THM58) by hand in Node. Node 227 of 227. Nothing was mended. **The protocol:** all of it on a sandbox server with a database of its own, two characters and the panel in a browser beside `status`, a window 375 pixels wide among them; it was then typed by Adam at home, 2026-12-28: the rain and its words, the hood beside a bare head, the fire, the temple, and six garments in the snow, every answer as expected. **Not played at home** (Adam, on advice): part 4, which is the look and the statue, the logins and the two deaths, and a real tick that says the wet's line. They were seen on the sandbox alone, the tick twice, and nobody has seen the panel on a real phone. **Found:** (1) two bodies on the ground in the temple read *four bodies of a soaked, lean, broken-nosed woman* while their owner stood soaked, as Rev 6 says at WT-T8; (2) a body both soaked and bleeding is called *bleeding*, since the short description has one state word; (3) two characters left logged in over the day came to thirst 0, and one had lost 7 points in every vital location: the survival loop's own rule, and nothing of wet.

### Task WT-T8 — The documents
- **Goal:** the documents say what is built.
- **Approach:** this document's *Shipped* lines and status; Temperature Design (J5, KP7's departures, §15); BACKLOG: *Webclient: the warmth row has no icon* gets a second icon to order, and *A body's and a statue's name carry the owner's live state word* gets wet as a state a statue keeps until its owner is back *(Rev 6: and its *Why deferred* no longer holds: a body on the ground is *soaked* whenever its owner is, which no longer takes a new wound)*; *The mutant specs' `old`s that match other than once* gets a note *(Rev 7: CLM22, CLM39 and CLM40 match nothing in the panel's files, and did not before WT-T6)* *(Rev 6: beside the lost `old`s, 35 specs name a test module by its name from before COD5; `ml_t6.toml` was the thirty-sixth and is mended)*; *Survival loop tuning*, which owns the rates from now on; the source–sink ledger *(Rev 3: from WT-T2, the hood's use against the rain; no row there names the hood today)*; the System Map *(Rev 4: its two citations of `world/survival_ticker.py:136` are line 139 on the branch)*; Testing Reference *(Rev 8, 2026-12-28: what a protocol of wet must know: `me.search` finds only who is in the room unless it is given `global_search=True`; `advance` that answers `False` with no line, too early, means that the weather has been rolled again, which it is every thirty minutes; a body is made well first, by its gauges, `world.wounds.heal` and `world.fatigue.reset_clock`; `world.survival_ticker._deplete_character(me)` is a whole tick by hand and pushes by itself; a real Major Wound leaves the limb maimed after the death, so a bleeding is set by its clock alone)*; Lessons; the Alpha Runbook if anything must be run at the deploy *(Rev 3: the count of OQ-WT2)*; roadmap; HANDOFF; the board; README.
- **Split (Rev 9, 2026-12-28):** in two, as TH-T8 was: **WT-T8a**, what the documents say now, and **WT-T8b**, the close: Lessons, Testing Reference, roadmap, HANDOFF and the board.
- **Shipped (Rev 9), WT-T8a:** this commit, on `main`, after `3890803`. **STOPP 0** (Adam, 2026-12-28, as recommended): two commits (*rejected:* one, too large to read); a seam row and a node of its own for `world/wet.py` (*rejected:* the two line numbers alone, which would leave the one writer of `db.wet` off the map); one deploy for `alpha-20261227-2` and `alpha-20261228`; and the bodies' and the statues' names left as they are, as at WT-T5. **Written:** dated notes in Temperature Design; one BACKLOG entry DONE and five annotated; a row for the hood in the ledger; in the System Map the seam row, six edges, two line numbers and two notes; and the runbook's stanza, for a deploy that is not run. **Beyond the *Approach*:** *A body brought down and killed gets up where it comes back* is DONE, as its own annotation asked, and *Weather inertia* is told of §8's fifth point. **Corrected:** the survival tick's push of `char` is line 145 since WT-T3, and not the 139 that Rev 4 gave; and *How warm a body is* named `_warmth_line`, gone since PR #62. **Checked:** `tests.test_dev_board` and `tests.test_due`, 54 tests, OK; the directory-vs-list loop, 92/0; `tools/check_seams.py`, 41 rows, 184 symbols and the same eight with no use found; `tools/check_mermaid.mjs`, the diagram parses (mermaid 12.4.1); the material snapshot rendered again, the same to the character; the mutants' `old`s counted at `b3b2675` and `53ea1d4`, the same 180; and the runbook's claims of files read from `git diff` between the tags. **Not run:** the runbook's stanza, which is the deploy's to try.
- **Shipped (Rev 10), WT-T8b:** this commit, on `main`, after `236d350` (tree `c40d4af`). **STOPP 0** (Adam, 2026-12-28, as recommended): both lesson candidates get a number; the board's first card under *Done* says *cold, heat and rain* (*rejected:* a card of its own, since the board holds twenty, its limit); and *Next* says that no code is chosen between the first player and the decision on the reserve (*rejected:* choosing one here). **Written:** Lessons 884–885; Testing Reference §49; roadmap's *Next* and *Temperature & exposure*; HANDOFF; the board; and §9 below. **Needs nothing:** the Tone Guide, which the wet's lines follow and do not change, and Comfort Design, whose *dry* waits for its own decomposition. **Checked:** `tests.test_dev_board` and `tests.test_due`, 54 tests, OK; the directory-vs-list loop, 92/0; and each `py` line of Testing Reference §49.2 read against the functions it calls. Those lines were typed at WT-T7 and not again here.

---

## 7. Open questions

- ~~**OQ-WT1**~~ (WT-T3) — **Should a naked body that is wet be colder than a naked one that is dry?** Asked by Adam, 2026-12-27. By WTD3 it is not: wet takes a share of what the clothes warm, and a share of nothing is nothing. In the world it would be. *Leaning:* yes, at *soaked* alone: a body that wears no warmth and is soaked counts as warmth −1, one stack more. Run through `thermal_stress`: spring, *chilly* becomes *cold*; summer, *comfortable* becomes *chilly*; winter, still *very cold*, at five stacks and not four. A dressed body is untouched, so §4's table stands but for its first column. *Against:* the newcomer who has nothing to wear is who pays it, and in summer a rain would be the first thing to chill anyone. Then the row in `status` wants a parenthesis for that body too. **It is a stack more and not a faster cold:** nothing in the game has a pace until the reserve (KP3) exists, and there more stacks empty it faster by themselves. *Closed (Rev 4, Adam, 2026-12-27): yes, by the leaning.* One soaked garment that still warms at all keeps the step off, so a wet shirt is better than none; the row in `status` says *(it chills your bare skin)*.
- ~~**OQ-WT2**~~ (WT-T2) — **Hoods made before the slice.** A prototype gives its Attributes when a thing is made, so a hood in a pack today would protect from nothing. *Leaning:* an idempotent backfill by the prototype's tag, as `world/gear_migrations.py` does for weapons, run by hand once at home and once on `pw-alpha`. The alternative, a table in `world/wet.py` by prototype, needs no run and gives the reserved Attribute no use. Count the hoods in both databases first: if there are none, neither is needed. *Closed (Rev 3, Adam, 2026-12-27): neither is built.* No hood and no straw hat at home, read in the database opened read-only, and none on `pw-alpha`, counted by Adam. One can be sewn there before the deploy, so the same line is run again then; if it finds any, the backfill of the leaning is written, with the new text beside the protection:

  ```
  @py self.msg(str((len(evennia.search_tag("hood", category="from_prototype")), len(evennia.search_tag("straw_hat", category="from_prototype")))))
  ```

Of Temperature Design's: **KQ4** is closed by the roadmap, a slice of its own. **KQ7** is half answered by §4: six dry or damp garments meet a winter day, *wet* does not, and night is not built. **KQ9** stays Housing's.

---

## 8. Handed on

1. **To the reserve's decision** (KP3, KP4): wet raises the stacks where it snows, and so would empty a reserve faster with no rule of its own.
2. **To Housing** (KP6, KQ9): what a tent has to answer is one question, whether rain falls on this body; `fire.wet_over` asks it of the room today.
3. **To *Sticks as fuel*** (BACKLOG): read again as asked, and not taken. Fair weather dries without an axe, and in the rain no fire burns outdoors, of sticks or of wood.
4. **To *rainwear & waterproofing*** (HANDOFF's queue): protection 2 is free, and so is what oilcloth is made of.
5. **To *Weather inertia*, part (1)** (BACKLOG): weather that lasts makes the spells longer at the same share of rain, and §4's third table is then to be run again.

---

## 9. Lesson candidates

For the Lessons register at WT-T8, read against the register first. *(Rev 10, 2026-12-28: read against 1–883 in WT-T8b. The first is lesson 884, the second 885.)*

1. A set of rates is run to its steady state before it is locked: rain at two and drying at one, a step at a time, look mild and leave a body wet for most of its life (§4, 3).
2. A cause whose effect can be nothing, or a relief, needs a voice of its own: six garments soak through and all that is said is that the heat lets go (§4, 5).

# PolishedWorld — System Map

> **Rev 22 · 2026-12-18** — **a room with a `biome` reads the fragment library's lines after its own text** (Biome Fragments Decomposition BF-T8; docs only, on `main`, after the library's merge, PR #50, tagged `alpha-20261218`). The diagram gains `world/room_layers.py` and `world/room_fragments.py`, both reached from `Room.get_display_desc`, the one caller: the hook passes the key's words, `FRAGMENTS.get(biome)`, to `lines_for`, so the composition never imports the words. The seam table gains *The fragment library*. `tools/check_seams.py` and `node tools/check_mermaid.mjs` were run on the merge's tree.
> **Rev 21 · 2026-12-17** — **a part of the world is a map, spawned from the shell, and the seed passes over it** (World Grid Foundation Decomposition XG-T10a; docs only, on `main`, after the foundation's merge `3f3fb7c`, PR #47, tagged `alpha-20261217`). The diagram gains the grid: `world/maps/` spawned into `GridRoom` and `GridExit` (`typeclasses/gridrooms.py`) with the server stopped, a `GridRoom` being a `Room` with its hooks, and the seed's grid pass. The seam table gains *The grid pass*. Both tools were run: `tools/check_seams.py` and `tools/check_mermaid.mjs`.
> **Rev 20 · 2026-12-16** — **the hunt's flight walks through the exit with its hooks** (Hunt Reconciliation Decomposition HR-T5a; docs only, on `main`, after the reconciliation's merge `beedb3a`, PR #46, tagged `alpha-20261216`). The seam rows `hunt` touches were read against `tools/check_seams.py` at `2ad54c9`. One edge of the diagram goes — *the hunt's flight, no hook* — since the rooms' hooks and the creature's `at_post_move` now carry the flight, by edges already drawn; one dated note under *The map* says so. Two rows mended: *Creature turn*, whose hookless moves no longer count the hunt's flight (and whose respawn line, `at_character_death`, is `:2391`, as it has been since `9ba64d2`), and *Haven*, whose `hunt` asks the guard at `:118`. The diagram parses (`tools/check_mermaid.mjs`).
> **Rev 19 · 2026-12-14** — **the fight's module under its own name** (Combat Closeout Decomposition CO-T10b; docs only, on `main`, after the close-out's merge `9ba64d2`, PR #45, tagged `alpha-20261214`). Fifteen names in the running text take `world/fight.py`, `commands/fight_commands.py` and `fight.` — the diagram's two labels and one edge's, and the rows *Close combat* (its symbol `fight.begin`, its file and its consumers), *Creature turn*, *Distance*, *Character panel* and *Skill value* — with one dated note under *The map*; the thirty in Rev lines and dated notes keep their words, their line numbers standing under the new name. **The tools, before and after:** `tools/check_seams.py` — 32 rows and 135 symbols both times, seven with no use before and six after: row 13's `melee.begin` is gone, and `fight.begin` has four uses (`commands/fight_commands.py:325`, `:409`, `:530`; `world/creature_turn.py:722`); `tools/check_mermaid.mjs` — the block parses under `mermaid@12.4.1` both times. No row, node or edge is added or removed, and the node ids `MLCMD` and `MELEE` are kept.
> **Rev 18 · 2026-12-13** — **the modules no row or node named are drawn, given a row or listed** (Combat Closeout Decomposition CO-T3b, OQ-CO7; docs only, on `main`). Eighteen modules in `world/` were named by no row or node at `cd175e0`; their importers were counted with `ast` over `world/`, `commands/`, `typeclasses/`, `server/` and `web/`. **Ten are nodes** (CO-T3's STOPP 0, (4)): `world/skill_xp.py`, `world/progression.py`, `world/skill_base.py`, `world/chargen.py` with its menu in `world/chargen_menu.py`, `world/professions.py`, `world/character_migrations.py`, `world/combat_styles.py`, `world/recipe_mastery.py`, `world/weather.py` and `world/activity_log.py`, each edge read against an import and a call. `skill_xp` and `progression` hang from `IMPROVE`, because their importer is `Character.improve_skill_on_use`, the method `CRAFT`'s edge to `IMPROVE` names. The ten callers of `world/activity_log.py` that have a node draw one edge, written with `&`; its others are named in its label. A caller with no node (`sheet`, `progress`, the admin's `weather`, `world/client_state.py`, the account) draws no edge. **Four rows,** 29–32: *Activity log*, *Skill XP*, *Skill value* and *Recipe mastery*. **Eight modules** are listed under *Built, not drawn*. **Row 1's contract** gains a dated note: since Recipe Mastery M3.1 (`ab0579c`), `_can_transmit` counts completed crafts and does not read `min_skill`. **The seam checker**, from `feature/combat-closeout` at `90a4d32`, run before and after: 28 rows and 122 symbols, then 32 rows and 135 symbols; every new symbol is found, and the same six as before have no use. **The diagram** parses under 12.4.1, 12.3.0 and 11.17.2 before and after, and fails under all three with its first `]` removed; the line with `&` was tried alone under all three first.
> **Rev 17 · 2026-12-13** — **the seam table read against the seam checker** (Combat Closeout Decomposition CO-T3a; docs only, on `main`). `tools/check_seams.py`, from `feature/combat-closeout` at `90a4d32`, was run on this map before and after: 28 rows, 122 symbols, 130 files, and the same hits both times. Each row was read against its part of the report, and each difference was handled by its kind (CO-T3's STOPP 0): a consumer the row lacked is added in a dated note (rows 6, 8, 9, 11, 19, 22, 23, 27); a use the tool cannot see stays, and the row says why (rows 3, 10, 15, 16, 18, 23); a reader used only inside its own module is named as such (rows 10, 11, 12); and hits on other receivers of the same name are explained once, in *How to keep it honest*, with a note where a row's report is mostly such hits (rows 13, 20). *How to keep it honest* gains both tools beside its `grep`. Each of the six symbols the report finds no use of is now explained in its row. **Line numbers:** every one outside `world/melee.py` was read in its file at `cd175e0` — the table's 87, Evennia's four at `a89a9b94e` among them —. The 28 that had moved are corrected in place (rows 9, 10, 11, 13, 14), as is `world/crafting_base.py:314`, now `:422`. The nine in `world/melee.py` (rows 6, 14, 15, 18) stand as their Revs read them, and move with the module's new name at CO-T10; a consumer this Rev adds in `world/melee.py` is named by its function alone. **The diagram** is unchanged. It was parsed before and after with CO-T2's script, under `mermaid@12.4.1`, under 12.3.0 (GitHub's, read on 2026-12-13 with a block holding `info`) and under 11.17.2: it parses under all three, and the same block with its first `]` removed fails under all three. `ECON[@economy mint]`, the label lesson 487 names as known to fail, fails under 11.17.2 and parses under both 12s, so it no longer tells a broken parser from a working one. The modules no row or node names (OQ-CO7) are CO-T3b's, Rev 18.
> **Rev 16 · 2026-12-13** — **the character panel reads three things more, and a fight tells the body when its answer changes** (Character Panel Decomposition CL-T12b; merged as `bf8c278`, PR #44, tagged `alpha-20261213`). CL added no module, so the diagram gains no module's node: the edge from the fight to a creature's hooks gains `at_fight_changed`, which a creature answers with nothing, and a node for the character's same hook, which pushes `char` (`typeclasses/characters.py:1415`, `typeclasses/creatures.py:401`). `world/melee.py` calls it through `_changed` at each door where `fight_holds` may answer otherwise — `begin` (`:3239`, `:3241`), `turn_to` (`:3283`), `_tell` (`:3407`), `_over` (`:3639`), the slot's interrupt (`_interrupted`, `:3179`) and a logout (`fight_left`, `:2824`) — and never asks which class it holds. A new row, *Character panel*: what `char_snapshot` reads for `locations`, `hero_points` and `combat_actions`, who pushes each, and the census that holds it. Dated notes: at *Damage chokepoint*, whose Rev 11 note said `_mend` pushes and four doors stand in `NOT_PANEL`, untrue since CL-T1 (`_mend` stands in `RELAYS`, Testing Reference §37.2); at *Health display*, the reader `locations_of`, which `report` is built on; at *Hero Points*, whose *nothing of it is in a snapshot* is untrue since CL-T7; at *Close combat*, the panel's two readers and the hook; and at *Known gaps*, the Hero Points entry's panel half, built. The map still has no node for `world/client_state.py`: its pushers are every door's caller, held by `TestPushCensus` and not drawn. Each consumer was found by searching `locations_of`, `hero_points.`, `fight_holds`, `pool_size`, `at_fight_changed` and `_changed(` outside `tests/`, `docs/` and `tools/`, and every hit read as a call or as prose. Parsed with Mermaid 11 under jsdom (lesson 487).
> **Rev 15 · 2026-12-12** — **a pair of bodies stands at a step, read and written through one module, `world/distance.py`** (Projectiles Decomposition PJ-T27b; merged as `909de70`, PR #43, tagged `alpha-20261212`). The diagram gains the module and an edge for each way it is reached: every save of a body's location (`typeclasses/objects.py`, `at_db_location_postsave` → `moved`, `:58`), a body leaving a room (`Room.at_object_leave` → `strike`, `:452`), the fight's reader and step (`melee._stands_off` → `between`, `:3510`; `_beat` → `nearer`, `:3670`) and a pursuer meeting its prey (`creature_turn.came_in` and `_pursue` → `set_close`, `:539`, `:888`); the seed writes the room's `start_distance` Attribute (`world/seeding.py:176`), which `distance.start` alone reads — an Attribute, not an import. No edge leaves it: it imports nothing of the game, only Evennia's `logger`. `world/shooting_help.py`, the topic `help shooting`, is a second node: `world/help_entries.py` imports it while the server builds its commands (Evennia Reference §32), and it reads `distance` and `gear`. `commands/melee_commands.py` gains `shoot`, `load` and `aim`, and the sinks a fourth: a shot deletes its projectile, hit or miss, where the row is `spent` (`melee.exchange`, `:2376–2378`; Combat Design PJ9). A new row, *Distance*; *Close combat* names its new consumers by a dated note. *Skill improvement* stays at **twelve**: the shot learns through the attack's site in `exchange`, and the census is still `test_twelve_call_sites_in_the_game_code`. *Known gaps*: the guard's entry keeps its words with a dated note — `shoot` and `aim` ask it (`commands/melee_commands.py:385`, `:508`), and the beat asks it again (`melee.py:3620`). The counted `get`, `put`, `drop` and `give` (`commands/inventory_commands.py`, PJ-T1–PJ-T4) have no node, the map having none for the inventory commands. Each consumer was found by searching `distance` and `shooting_help` outside `tests/`, `docs/` and `tools/`, and every hit read as a call or as prose. Parsed with Mermaid 11 under jsdom (lesson 487).
> **Rev 14 · 2026-12-08** — **a creature takes a turn of its own, through one module, `world/creature_turn.py`** (Dangerous Rooms Decomposition DR-T27b; merged as `aad164a`, PR #42, tagged `alpha-20261208`). The diagram gains the module and an edge for each way it is reached and each module it reads: a room's two hooks when a body comes in (`came_in`, `look_about_soon`) and goes out (`left`); the creature's four hooks — the three `melee` calls on the body (`at_attacked`, `next_target`, `at_fight_ended`) and `at_post_move` — through which a creature reaches the turn, so `world/melee.py` never imports it; the three moves that run no hook and call the look themselves (the spawn script, the hunt's flight, `arrival.arrive`) and a character's two (a statue that wakes, a respawn); and the server's start, at every start and every reload (Evennia Reference §31). It reads `melee` (`begin` at its engage; `lies`, `attackers_of`, `opening_wait`, `beat_seconds`), the timed-action slot its flight, warning, pursuit and walk home hold, the haven (`attack_refusal` for its prey, `is_haven` for its range) and `creature_wounds.is_lame`. Two edges run back, as close combat's do: the module imports `capital` from `typeclasses/characters.py` when it loads, and the character imports the module at the call. A new row, *Creature turn*. *Skill improvement* reads **twelve** sites, not eleven: DR-T22's leap added a defence in `world/melee.py` (`9f0bcf4`), and the census's test is `test_twelve_call_sites_in_the_game_code` — this file named `test_eleven…` from Rev 12, true until then; found at DR-T27b's STOPP 0. *Haven* and *Close combat* name their new consumer by a dated note each. *Known gaps*: four entries keep their words, each with a dated note — Hero Points' `glancing` has its reader (`melee.py:2678`, DR-T17); the guard's half about player against player is still shut, and the turn is a third caller of the guard, for a creature's prey; healing's deepest rows are reached in play by a wolf's bite; a player's defence has its caller. A death that reads `character` for want of a `by` is the activity log's reading, not an edge, and is BACKLOG's. Each consumer was found by searching `creature_turn` outside `tests/`, `docs/` and `tools/`, and every hit read as a call or as prose. Parsed with Mermaid 11 under jsdom (lesson 487).
> **Rev 13 · 2026-12-04** — **coin can lie outside a character, as an object with a wallet of its own, `typeclasses/coin.py`** (Coin Decomposition DL-T7b; merged as `8a00fdd`, PR #41, tagged `alpha-20261204-2`). The `NOT BUILT` node the death-drop had stood as since Rev 2, with its dashed edge from the wallets, is replaced by the module, with an edge for each road coin takes: a death makes the pile in the body (`_leave_coin_in`) and moves the whole wallet into it; `get` makes it wallet again (`at_get`); its own guard hands it to the Treasury before it can be deleted (`at_object_delete`, then a `sweep` line); a body that crumbles moves it to the room, or deletes it with no room; the audit counts it. Nothing imports the module: the three that know it name it by path, as a string (`typeclasses/characters.py`, `typeclasses/corpse.py`, `world/encumbrance.py`), and the audit finds it by the Attribute `wallet` — found by searching `CoinPile`, `typeclasses.coin`, `PILE_PLACES`, `PILE_TAKER` and `resolve_treasury` outside `tests/`, `docs/` and `tools/`, each hit read as a call or as prose. A new row, *Coin pile*. *Treasury resolution* names its new consumer and *Audit invariant* its new holder, each by a dated note. *Known gaps*: the two ⚠️ entries about coin keep their words, each with a dated note — the death-drop is built and is no exit, and `copper` never names the pile (DL5); one gap is added, what lies on a floor has no end (OQ-DL1). The activity log and the weight reader are not drawn, as before. Parsed with Mermaid 11 under jsdom (lesson 487).
> **Rev 12 · 2026-12-04** — **a body can be fought, through two commands and one module, `world/melee.py`** (Close Combat Decomposition ML-T27b; merged as `bdf70be`, PR #40, tagged `alpha-20261204`). The `NOT BUILT` node close combat had stood as since Rev 8 is replaced by `commands/melee_commands.py` (`attack`, `stop`, `tactics`) and `world/melee.py`, with one edge for each door the fight calls and each module it reads: gear's `wear_weapon` and `damage_weapon`, and `mark_combat` through the body's `note_fought`; a character's chokepoint and a creature's door; the haven's guard and its switch at each beat; the timed-action slot the beat holds; the skill tests and the improvement; the wound module's readers; the body's Strike Rank. Two edges run back: both bodies' `at_pre_move` call `disengage`, and a character's `_attacking_line` reads `intent_of` — the character's two imported at the call, since `world/melee.py` reaches `typeclasses/characters.py` through `world/names.py` (Close Combat §12, 10). A new row, *Close combat*. *Damage chokepoint* names its new caller, `melee.exchange`, for both bodies; *Skill improvement* reads eleven sites, counted from `TestImprovementCallSiteCensus` (`test_eleven_call_sites_in_the_game_code`). *Known gaps*: the five entries that waited for ML keep their words, each with a dated note — Gear's fight and a creature's door have their caller; the haven's half about player against player has a second caller and is still shut; Hero Points' `glancing` is still read by nothing; healing's deepest rows are reached by a blow on oneself — and one is added: a player's defence has no caller in play before DR. Parsed with Mermaid 11 under jsdom after a label known to fail (`ECON[@economy mint]`) had failed.
> **Rev 11 · 2026-11-29** — **a hurt body can be treated, through two commands and one module of rules** (Healing Decomposition HL-T14b; merged as `d70b3b9`, PR #39, tagged `alpha-20261129`). The diagram gains `commands/healing_commands.py` (`treat`, `tend`, `operate`) and `world/treatment.py`, with the wound module's doors the rules call, the note `treat` sets on the patient, the healing module's `BLOCKING` and the skill test; the creature's edge to `healing.py` reads `book_interval_for`, wrong since HL-T2. The *Damage chokepoint* row names the callers `stop_clock` and `revive` have now; a *Treatment* row is added; the *Skill improvement* row counts the eight sites the census holds — it said five, wrong since `scribe`, before HL. One known gap is added: healing's deepest rows have no wound to treat until ML. Parsed with Mermaid 11 under jsdom (lesson 487).
> **Rev 10 · 2026-11-27** — **a room can be a haven, read through one function in `world/haven.py`, which also holds the one guard an attack asks** (Haven Decomposition HV-T7b; merged as `0f25d51`, PR #38). The diagram gains the module: the seed sets the flag on the Old Temple, `hunt` asks the guard before its claim, a player's body reads the flag through `grace_active` and the death line reads it for the body's room; close combat (ML, `NOT BUILT`) is the guard's caller to come, on a dashed edge written with its label between pipes, since a dashed edge's label written between its dashes ends at the first full stop. A new row, *Haven*, names the reader, the guard, the constant and their consumers. *Known gaps* gains the guard's half that nothing calls. Each consumer was found by searching `is_haven`, `attack_refusal`, `PVP_ENABLED`, `HAVEN_REFUSAL`, `from world import haven`, `grace_active` and `corpse_grace` outside `tests/`, `docs/` and `tools/`, and every hit read as a call or as prose: `typeclasses/corpse.py`, `world/death_contract.py` and `commands/hunting_commands.py` are the module's importers, the lock `corpse_grace()` (`server/conf/lockfuncs.py`) reaches the flag through `grace_active` without importing it, `world/seeding.py` writes the flag, and `world/seed_data.py:58` is prose. No row removed.
> **Rev 9 · 2026-11-26** — **a creature can be hurt, through one door in `world/creature_wounds.py`** (Creatures Decomposition CE-T8b; merged as `02238ac`, PR #37). The diagram gains the module beside the creature node: `Creature.apply_health_damage` calls its door and `look` reads it, the door and its alarm end in `at_death`, and it reads the body's two integers, the wound module's location check and Hit Points, the healing interval and the Resilience test; close combat (ML, `NOT BUILT`) is the door's caller to come. The *Damage chokepoint* row names the creature's door beside the character's, with its own writer; a new row, *Creature wounds*, names the readers and their callers. *Known gaps* gains the door that nothing calls. Each consumer was found by searching `creature_wounds` and `apply_health_damage` outside `tests/`, `docs/` and `tools/`, and every hit read as a call or as prose: `typeclasses/creatures.py` is the module's one importer, and `world/body.py`, `world/wounds.py` and `world/healing.py` do not import it. No row removed.
> **Rev 8 · 2026-11-25** — **weapons and armour are one module, `world/gear.py`, with two doors and one writer of the hands** (Gear Decomposition GR-T15b; merged as `e6c9e2b`, PR #36). The diagram gains the module, the two commands that write through `hold` and `release`, the garment's `wear` that asks the layer check, the body that reads the sum of Armour Points, the wear tick that reads the stamp of a fight, and close combat as a `NOT BUILT` node for the three doors no production code calls yet (`mark_combat`, `wear_weapon`, `damage_weapon`). A new row, *Gear*, names the readers, the doors and their callers, and says that `_write` is the one writer of `db.hands` and that a read reaches it. *Known gaps* gains the fight that has no fighter. Each consumer was found by searching `gear.<name>(` and `from world import gear` outside `tests/`, and every hit read as a call or as prose: `typeclasses/weapons.py:17` names `gear.weapon` in a docstring and calls nothing. No row removed.
> **Rev 7 · 2026-11-24** — **Hero Points have one writer, `world/hero_points.py`, with three doors** (Hero Points Decomposition HE-T9; merged as `3dc009d`, PR #35). The diagram gains the module and its three callers: the survival tick (`accrue`), the command `hero` (`set_glancing`) and the wound module, which asks before it writes a Major Wound (`take_for_glancing`). A new row, *Hero Points*, names the readers and the doors, each with one production caller (`tests/test_hero_points.py::TestHeroCensus`), and says that `tools/` — the mutation harness, HE-T1 — is outside the game. *Known gaps* gains what no one reads yet: `glancing` in a wound's outcome, and the points in the panel. Each consumer was found by searching `hero_points.<name>(` and `from world import hero_points` outside `tests/`, and every hit read as a call. No row removed.
> **Rev 6 · 2026-11-24** — **the damage path is one writer of hurt, in `world/wounds.py`** (Wounds Decomposition WN-T13; merged as `c3df740`, PR #34). The diagram's chokepoint now writes through the wound module's doors, and a clock that runs out reaches the death without the tick; the *Damage chokepoint* row gains the location argument and the doors, each with exactly one production caller (`tests/test_client_state.py::TestPushCensus`, `DOOR_WRITES`); a new row, *Health display*, names the readers. Each consumer was found by searching `wounds.<name>(` outside `tests/` and every hit read as a call. No row removed.
> **Rev 5 · 2026-11-16** — **four seam rows added by Names** (Combat Decomposition NM-T19; merged as `c4ac47a`, PR #31): the live short description, the character search, the names a line gives a player to type and to start with, and the room's character line with the panel's `{name, pose}` row. Each row's consumers were found by text search and every hit read as a call before it was credited. No row removed.
> **Rev 4 · 2026-11-15** — **one claim retired by Names NM-T1.** The `copper` entry in *Known gaps / dangling edges* said no object name can begin with a digit, because Evennia's disambiguation form was the suffix `copper-2`. The game's form is now the rpsystem contrib's prefix, `2-copper`, and `offer` asks the search's own `SEARCH_MULTIMATCH_REGEX` before it reads a digit-led segment as coin. Nothing else changed.
> **Rev 3 · 2026-08-03** — **graph fix: Rev 2's diagram did not render on GitHub.** `ECON[@economy mint / burn]` failed to parse, because Mermaid 11 reserves `@` for edge-ID and shape syntax (`a e1@--> b`, `a@{ shape: … }`) and so lexes a leading `@` in an *unquoted* node label as a `LINK_ID` token. Quoting the label fixes it; nothing else in the diagram was at fault — self-loops, `★`, em dashes, `Σ`, `==` inside quotes and dotted labelled edges all parse cleanly, verified one construct at a time against Mermaid 11.16. Both Mermaid blocks in the repo (this file and `roadmap.md`) now parse. **Rule of thumb: quote any node label that does not begin with a letter.** Rev 2's content is unchanged.
> **Rev 2 · 2026-08-03** — **two stages of drift closed, and the honesty method itself repaired.** Stage 4's currency layer is built and merged, so the `NOT BUILT` currency node is replaced by the real graph (Treasury, wallets, the single mint path, the ledger, the audit invariant) and five seam rows are added. **Three of the eight existing seam rows were wrong**, and the way they went wrong matters more than the rows: the §*How to keep it honest* recipe — plain `grep -rn` — is what produced two of the three. `typeclasses/books.py` was listed as a `_RECIPE_CLASSES` consumer on the strength of two comments that say Book is deliberately **not** one, and `world/material_registry.py` was credited with three runtime consumers when nothing in the codebase imports it at all. The reverse failure exists too: an AST-based check misses `crafting_base.py:314`, where `attempt_skill_improvement` is dispatched through a `getattr` **string literal** — which is why that row said four check-sites and the truth is five (`disassemble` became the fifth in Stage 3). §*How to keep it honest* now names both failure modes and requires the cross-check. Also fixed: the prose referred to a `BLOCKED` cluster that does not exist in the graph, and the currency gap note described a death-drop behaviour that Stage 4 does not implement (**S4-3** keeps the wallet on death; `CoinPile` is Stage 5).
> **Rev 1 · 2026-07-19** — first version. Structural (seam) view of how the built systems connect; a fourth view alongside the three altitudes.
> **Canonical:** `docs/PolishedWorld_System_Map.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

## What this is (and what it is not)

A **structural cross-section**: how the systems that exist *today* wire into each
other, and where the load-bearing seams are. It answers *"if I touch X, what
else moves?"* and *"what is missing / dangling?"*.

It is a **fourth view** alongside the three altitudes, on a different axis:

| Doc | Axis | Answers |
|---|---|---|
| `roadmap.md` | temporal | what's next, in what order |
| `*_Decomposition.md` | tactical | how to build one feature, task by task |
| `*_Evennia_Reference.md` | reference | how a contrib/API behaves |
| **this** | **structural** | **how the built systems connect right now** |

**Scope rule (keeps it from rotting into a lie):** describe only what is *built*.
Future systems (combat, magic, GameGold) appear **only** as dangling edges
marked `NOT BUILT`, never as if they exist. When one gets built, it moves into
the graph proper in the same revision — currency did in Rev 2.

**Built, not drawn** *(Rev 18)*. Eight modules in `world/` are built and have no node: what they hold is data or a helper read by one node or by commands that are not drawn, or code run beside the game rather than by it.

- `world/water.py` — where a body can drink or fill a vessel; read by `drink` and `fill`, neither of which is drawn.
- `world/prototypes.py` — the spawn prototypes, imported by nothing and read by Evennia through its default `PROTOTYPE_MODULES`.
- `world/harvest_templates.py` — what each creature yields, read by `hunt + harvest` alone.
- `world/crafting_quality.py` — the four quality bands, read by the craft engine, `world/recipes.py` and `repair`.
- `world/alpha_contract.py` — the cohort contract in player words, for the connection screen and a help entry.
- `world/activity_report.py` — the offline reader of the activity log, run as `python -m world.activity_report`.
- `world/report_export.py` — the in-game reports exported for the alpha's close-out, run by hand with `@py`.
- `world/test_gametime.py` — an old check of `custom_gametime()`'s indexing, run by hand with `@py` and kept as a regression check.

## How to keep it honest (grep-verifiable)

Every seam below names a real symbol + file. Start here:

```bash
grep -rn "_can_transmit" world/ commands/ typeclasses/
```

If the result no longer matches the "Consumers" column, the row is stale — fix
the row in the same commit (bump Rev). Same discipline `AGENTS.md` already
imposes on generated data.

**But do not stop at the grep, and do not trust it alone.** Rev 2 was needed
because this exact command produced two false rows, and it fails in *both*
directions:

- **It over-reports.** A comment or docstring that merely *names* a symbol looks
  identical to a call. `typeclasses/books.py` was listed as a `_RECIPE_CLASSES`
  consumer for two months on the strength of two lines that say Book is
  deliberately **not** one. (Same trap as the Stage 4 D regression guard, which
  grepped for `currency.add(` and matched the docstring forbidding it.)
- **It under-reports — and so does the obvious fix.** Parsing the AST for call
  sites removes the comment noise but cannot see dynamic dispatch:
  `world/crafting_base.py:422` (`:314` until Rev 17) reaches `attempt_skill_improvement` through a
  **string literal** inside `getattr()`. Only plain text search finds that one.

So neither method is sound on its own. **Cross-check:** text-search for the
candidate files, then confirm each one is a real reference and not prose. A hit
inside a comment is evidence about *intent*, sometimes the exact opposite of the
coupling it appears to prove — read the line before crediting it.

**The tools** *(Rev 17)*. Two programs read this file, on `feature/combat-closeout`
until it is merged (Combat Closeout Decomposition CO-T1, CO-T2; `tools/README.md`):

```bash
python3 tools/check_seams.py       # every symbol in the table: where the code uses it
node tools/check_mermaid.mjs       # the diagram through Mermaid's own parser
```

`check_seams.py` walks `world/`, `commands/`, `typeclasses/`, `server/` and `web/`
with `ast`, so a comment or a docstring is never a hit, and it sweeps the strings
in `getattr`, `hasattr` and `setattr`, so `world/crafting_base.py:422` is found. It
reports and never gates: read its report against *Consumers*, row by row. Two
things it cannot do, and the row says so in its own words. **It cannot see** a
path in a string (`CoinPile`), a setting read by a contrib (`CRAFT_RECIPE_MODULES`),
an Attribute's or a key's name (`start_distance`, `locations`), a test, JavaScript,
or Evennia's own callers. **It cannot tell receivers apart:** a method or an
attribute is matched by its bare name and grouped by the name it is called on, so
row 20's `.add` has 145 hits and row 25's `.get` 283. Read the group the row means —
`.add on treasury.currency` — and take the others for what they are, other things
of the same name. `check_mermaid.mjs` pins `mermaid@12.4.1`; GitHub rendered with
`v12.3.0` on 2026-12-13 (a block holding `info` shows it), and the two give the same
answers here. A changed diagram goes through it before it is sent (lesson 487).

---

## The map

*(2026-12-16, HR-T5a: the hunt's flight is a traverse through the exit with its hooks since `beedb3a` (Hunt Reconciliation Decomposition HR-T2, merged at HR-T4), so the edge *the hunt's flight, no hook: arrived, look_about_soon* is gone: the rooms' hooks (`ROOMS` to `TURN`) and the creature's `at_post_move` (`CREAT` to `TURN`) carry it.)*

*(2026-12-14, CO-T10b: the fight's module is `world/fight.py` and its commands are `commands/fight_commands.py` since `9ba64d2` (Combat Closeout Decomposition CO-T7, merged at CO-T9). The diagram's labels and the seam table's running text take the new names; the node ids `MLCMD` and `MELEE` are kept, being no file's name. A Rev line or a dated note that says `world/melee.py`, `commands/melee_commands.py` or `melee.` keeps its words, and its line numbers stand under the new name: CO-T7 changed no line's number. The six names in `ndb` that say `melee` keep theirs (BACKLOG, *The fight's names in `ndb` still say `melee`*).)*

```mermaid
graph TD
    %% ---- sources (world -> materials) ----
    FORAGE[forage cmd] -->|spawn yield_prototype| MAT[Materials]
    HUNT[hunt + harvest] -->|spawn part prototype| MAT
    SPAWNSCRIPT[CreatureSpawnScript] -->|spawn species| CREAT[Creatures]
    CREAT -->|death → create_object| CORPSE[Corpse<br/>tickerless decay]
    CORPSE -->|harvest before decay| MAT

    %% ---- registry governs the vocabulary both sides share ----
    REG[material_registry.py<br/>vocabulary + source/sink truth]
    REG -. governs tag-keys .-> MAT
    REG -. governs .-> RECIPES

    %% ---- crafting core ----
    MAT -->|consumable_tags| CRAFT[MongooseCraftRecipe<br/>crafting_base.py]
    RECIPES[recipes.py] -->|CRAFT_RECIPE_MODULES| REGISTRY[(_RECIPE_CLASSES<br/>contrib registry)]
    CRAFT -->|_resolve_recipe| REGISTRY
    CRAFT -->|skill_check| SKILL[skillcheck.py]
    CRAFT -->|improve_skill_on_use| IMPROVE[improvement.py]
    CRAFT -->|spawn output_prototypes| ITEMS[Finished items]

    %% ---- knowledge (Stage 3) ----
    GATE[_can_transmit<br/>knowledge.py]
    GATE -->|reads exact-get| REGISTRY
    GATE -->|reads .current| SKILLS[skills TraitHandler]
    INSCRIBE[inscribe / learn cmds] -->|gate| GATE
    DOCS2[scroll.py / books.py] -->|render_recipe_detail| GATE

    %% ---- survival (global ticker) ----
    TICKER[survival_ticker<br/>GLOBAL, at_server_startstop]
    TICKER -->|deplete| GAUGES[hunger / thirst / fatigue]
    TICKER -->|buff modifiers| BUFFS[survival_buffs]
    TICKER -->|thermal stress| THERMAL[thermal.py]
    TICKER -->|route damage, location ALL| DMG[apply_health_damage<br/>★ CHOKEPOINT]
    DMG -->|doors: damage, knock_out, start_clock| WOUNDS[world/wounds.py<br/>damage per location, states, clocks]
    HEALING[healing.py] -->|door: heal| WOUNDS
    %% ---- treatment (Stage 5, slice HL) ----
    HLCMD[commands/healing_commands.py<br/>treat, tend, operate] -->|rules| TREAT[world/treatment.py<br/>row_for, first_aid, surgery]
    HLCMD -->|note_treatment, before the time| WOUNDS
    TREAT -->|doors: mend through _mend, restore_use, mark_tended, cure_maimed, stop_clock, revive| WOUNDS
    TREAT -->|reads BLOCKING| HEALING
    TREAT -->|First Aid and Healing tests| SKILL
    DMG -->|lethal| DEATH[at_character_death]
    WOUNDS -.->|clock's alarm runs out| DEATH
    DEATH -->|door: restore_at_respawn, keeps maimed| WOUNDS
    TICKER -->|door: accrue, a point per game day| HERO[world/hero_points.py<br/>Hero Points, the counter, the switch]
    CMDHERO[hero command] -->|door: set_glancing| HERO
    WOUNDS -->|door: take_for_glancing, before a Major Wound| HERO
    DEATH -->|create_object| CORPSE

    %% ---- gear (Stage 5, slice GR) ----
    WIELD[wield / unwield cmds] -->|doors: hold, release| GEAR[world/gear.py<br/>rows by prototype tag, three layers, db.hands]
    WEARCMD[wear — ClothingWithBuffs.wear] -->|asks layer_conflict, shared_locations| GEAR
    BODY[world/body.py derived<br/>Strike Rank, Armour Penalty] -->|reads armour_total| GEAR
    GWEAR[garment_wear ticker] -->|reads fought_since| GEAR

    %% ---- creatures that can be hurt (Stage 5, slice CE) ----
    CREAT -->|door: damage, look reads hurt_of| CWOUNDS[world/creature_wounds.py<br/>General Hit Points, the state at 0, the table, healing at the read]
    CWOUNDS -.->|a blow or the alarm kills → at_death| CREAT
    CWOUNDS -->|reads general_hit_points, critical_rating| BODY
    CWOUNDS -->|reads check_location, hit_points, MINUTE| WOUNDS
    CWOUNDS -->|reads book_interval_for| HEALING
    CWOUNDS -->|Resilience test| SKILL

    %% ---- the haven (Stage 5, slice HV) ----
    HAVEN[world/haven.py<br/>is_haven, attack_refusal, PVP_ENABLED]
    SEED[seed_world] -->|sets the flag, Old Temple only| HAVEN
    HUNT -->|asks attack_refusal before the claim| HAVEN
    CORPSE -->|PlayerCorpse grace_active reads is_haven| HAVEN
    DEATH -->|death line reads is_haven| HAVEN

    %% ---- close combat (Stage 5, slice ML) ----
    MLCMD[commands/fight_commands.py<br/>attack, shoot, load, aim, stop, tactics] -->|begin, turn_to, set_tactics; shooting_with, cannot_shoot, change_act, end_aim| MELEE[world/fight.py<br/>the beat, the exchange, the pool, the fumble table]
    MLCMD -->|attack asks attack_refusal before the slot| HAVEN
    MLCMD -->|stop: interrupt| TIMED[world/timed_actions.py<br/>one slot per body]
    MELEE -->|start, claim, interrupt: the beat holds the slot| TIMED
    MELEE -->|asks attack_refusal at each beat, pvp_open for Hit Ally| HAVEN
    MELEE -->|doors: wear_weapon, damage_weapon; reads weapon, usable, held, armour_piece_at| GEAR
    MELEE -->|note_fought on a character: mark_combat| GEAR
    MELEE -->|door: a character's apply_health_damage| DMG
    MELEE -->|door: a creature's apply_health_damage| CREAT
    MELEE -->|opposed_check, compare_levels, attempt_skill_improvement| SKILL
    MELEE -->|reads location_for, out_of_the_fight| WOUNDS
    MELEE -->|reads derived: Strike Rank| BODY
    CHARMOVE[Character at_pre_move, _attacking_line] -.->|at the call: disengage, intent_of| MELEE
    CREAT -->|at_pre_move: disengage| MELEE

    %% ---- dangerous rooms (Stage 5, slice DR) ----
    TURN[world/creature_turn.py<br/>the look, prey, the warning, flight, pursuit, the walk home]
    ROOMS[typeclasses/rooms.py<br/>at_object_receive, at_object_leave] -->|a body comes in: came_in, look_about_soon; a body leaves: left| TURN
    MELEE -->|the body's hooks: at_attacked, next_target, at_fight_ended, at_fight_changed: nothing| CREAT
    MELEE -->|at_fight_changed, at each door where fight_holds may answer otherwise| CHARFIGHT[Character at_fight_changed<br/>push_soon: char]
    CREAT -->|at_attacked: attacked; next_target; at_fight_ended: look_about_soon; at_post_move: arrived| TURN
    SPAWNSCRIPT -->|placed with no hook: look_about_soon| TURN

    %% ---- the grid (Stage 6, foundation XG) ----
    GRIDMAPS[world/maps/<br/>alpha_north, the room's own data lists] -->|evennia xyzgrid spawn, server stopped| GRID[typeclasses/gridrooms.py<br/>GridRoom, GridExit]
    GRID -->|a GridRoom is a Room: at_object_receive, at_object_leave| ROOMS
    SEED -->|grid pass: the join, nodes by coordinate, clears what a prototype no longer states| GRID

    %% ---- the fragment library (Stage 6, BF) ----
    ROOMS -->|get_display_desc, a room with a biome: lines_for after the contrib's chain| LAYERS[world/room_layers.py<br/>lines_for, variant_for, MAX_SENTENCES, GIVE_WAY]
    ROOMS -->|the key's words: FRAGMENTS.get biome| FRAGS[world/room_fragments.py<br/>FRAGMENTS, BIOME_KEYS, RIVER_GRADES]
    STARTSTOP[at_server_start<br/>every start and every reload] -->|at the call: at_start| TURN
    CHARTURN[Character at_post_puppet, the respawn; arrival.arrive] -.->|at the call: look_about_soon| TURN
    TURN -->|imports capital when it loads| CHARTURN
    TURN -->|begin at its engage; reads lies, attackers_of, opening_wait, beat_seconds| MELEE
    TURN -->|start, claim, interrupt, is_busy: the flight, the warning, the pursuit, the walk home| TIMED
    TURN -->|asks attack_refusal for its prey, is_haven for its range| HAVEN
    TURN -->|reads is_lame| CWOUNDS

    %% ---- projectiles (Stage 5, slice PJ) ----
    DIST[world/distance.py<br/>a pair's step, a table on the room]
    OBJSAVE[typeclasses/objects.py<br/>at_db_location_postsave] -->|every save of a body's location: moved| DIST
    ROOMS -->|a body leaves: strike| DIST
    MELEE -->|reads between: the shot's reach; the step: nearer| DIST
    TURN -->|a pursuer meets its prey, came_in and _pursue: set_close| DIST
    SEED -. the room's start_distance Attribute, read by start .-> DIST
    HELPENT[world/help_entries.py<br/>built while the server builds its commands] -->|imports help_entry| SHOTHELP[world/shooting_help.py<br/>help shooting]
    SHOTHELP -->|reads STEPS, CLOSE, OPEN| DIST
    SHOTHELP -->|reads WEAPONS, AMMUNITION_KINDS, any_of_kind| GEAR

    %% ---- sinks (items leave the economy) ----
    ITEMS -->|eat/drink → delete| S1[consumed]
    ITEMS -->|disassemble → delete| S2[disassembled]
    ITEMS -->|repair fail → delete| S3[destroyed]
    ITEMS -->|a shot, hit or miss → delete, where the row is spent: fight.exchange| S4[spent]

    %% ---- currency (Stage 4) ----
    ECON["@economy mint / burn<br/>★ ONLY MINT PATH"]
    ECON -->|currency.add, source-validated| TREASURY[Treasury<br/>treasury.py]
    ECON -->|mint + burn appended| LEDGER[(EconomyLedgerScript<br/>mint + burn ONLY)]
    TREASURY -->|transfer_to, never add| WALLETS[character.currency<br/>one int, in Copper]
    WORK[work cmd<br/>temple faucet] -->|funded by Treasury transfer| WALLETS
    WALLETS -->|pay — same room only| WALLETS
    TRADE[PWTradeHandler.finish<br/>★ NO move hook fires] -->|settles coin delta| WALLETS
    ITEMS -->|offered as goods| TRADE
    TREASURY -. audited .-> AUDIT["audit<br/>Σ wallets + Treasury<br/>== Σ mint − Σ burn"]
    WALLETS -. audited .-> AUDIT
    LEDGER -. audited .-> AUDIT

    %% ---- coin on the body (Stage 5, slice DL) ----
    DEATH -->|_leave_coin_in: create_object in the body, owner and home| COINPILE[typeclasses/coin.py<br/>CoinPile, a wallet of its own, the guard]
    WALLETS -->|at a death: transfer_to, the whole wallet| COINPILE
    COINPILE -->|get, then at_get: transfer_to the taker| WALLETS
    COINPILE -->|at_object_delete: transfer_to, then a sweep line| TREASURY
    CORPSE -->|crumble: move_to the room, or delete with no room| COINPILE
    COINPILE -. audited, a wallet holder .-> AUDIT

    %% ---- skills, XP and character creation (Rev 18) ----
    SKXP[world/skill_xp.py<br/>SkillXPHandler, lifetime XP per skill]
    PROG[world/progression.py<br/>the XP curve, level_for_xp, the bar]
    IMPROVE -->|in Character.improve_skill_on_use: get, add| SKXP
    IMPROVE -->|xp_threshold, level_for_xp| PROG
    SKXP -->|an absent entry: xp_threshold| PROG
    SKBASE[world/skill_base.py<br/>a skill's value with or without its trait]
    HEALING -->|value_of: Resilience| SKBASE
    WOUNDS -->|value_of: Resilience| SKBASE
    TREAT -->|value_of, knows_healing, ensure_healing| SKBASE
    MELEE -->|value_of, ensure_style| SKBASE
    SKBASE -->|reads the trait, else the base| SKILLS
    CSTYLE[world/combat_styles.py<br/>weapon types and Combat Styles as data]
    SKBASE -->|reads STYLES, STYLE_LADDER, pair_for| CSTYLE
    GEAR -->|reads HANDS| CSTYLE
    MELEE -->|reads STYLES| CSTYLE
    CHARGEN[world/chargen.py<br/>Points Build, skill bases; the menu in chargen_menu.py]
    PROF[world/professions.py<br/>PROFESSIONS, grant_profession]
    CHARTURN -->|at_post_puppet: start_or_resume_chargen| CHARGEN
    HELPENT -->|imports help_entry| CHARGEN
    SKBASE -->|reads SKILL_BASE_PAIRS| CHARGEN
    CHARGEN -->|hit_points_max| BODY
    CHARGEN -->|reads PROFESSIONS; the menu: grant_profession| PROF
    MIGR[world/character_migrations.py<br/>one-off backfills, run by hand with @py]
    MIGR -->|ladder, trait_kwargs, the trait tables| SKBASE
    MIGR -->|skills.add| SKILLS

    %% ---- recipe mastery (Rev 18) ----
    MAST[world/recipe_mastery.py<br/>RecipeMasteryHandler, completed crafts per recipe]
    CRAFT -->|modifier; on a success: add, step| MAST
    GATE -->|count ≥ MASTERY_TRANSMIT_THRESHOLD| MAST
    MAST -->|recipe_names| GATE

    %% ---- weather (Rev 18) ----
    WEATHER[world/weather.py<br/>one global weather, rolled by WeatherScript]
    ROOMS -->|room_states: get_current_weather| WEATHER
    CORPSE -->|decay_modifier: get_current_weather| WEATHER

    %% ---- the activity log (Rev 18) ----
    ALOG[world/activity_log.py<br/>one JSON line per economic event; also consumption, repair, the craft commands, attempt_skill_improvement]
    CRAFT & HUNT & FORAGE & HLCMD & WORK & TRADE & DEATH & CREAT & CORPSE & COINPILE -->|record| ALOG

    %% ---- future / not built ----
    GAMEGOLD[GameGold chain + exchange<br/>STAGE 8 — NOT BUILT]:::todo
    GAMEGOLD -. 1:1 reversible swap; the only mint source .-> ECON

    classDef todo fill:#fdd,stroke:#c00,stroke-dasharray: 5 5;
```

---

## Load-bearing seams

The precise, grep-checkable contracts. These are the edges that, if broken,
break more than one system.

| Seam | Symbol | Defined in | Consumers (grep target) | Contract |
|---|---|---|---|---|
| Knowledge gate | `_can_transmit(char, name)` | `world/knowledge.py` | `commands/crafting_commands.py` | know-recipe AND permanent `craft.current ≥ min_skill`; no roll *(Rev 18: untrue since Recipe Mastery M3.1, `ab0579c` — `_can_transmit` asks `knows_recipe`, the registry, and then `char.recipe_mastery.count(name) ≥ MASTERY_TRANSMIT_THRESHOLD` (`world/knowledge.py:233`), and does not read `min_skill`; row 32)* |
| Recipe registry | `_RECIPE_CLASSES` / `_load_recipes()` | `evennia.contrib…crafting.crafting` | `commands/crafting_commands.py`, `world/knowledge.py` | exact `.get(name)`, None-guarded; **two consumers.** `world/crafting_base.py` has none, and `typeclasses/books.py` is deliberately *not* one — it stores canonical recipe names instead, and its two mentions of the symbol say so |
| Recipe module load | `CRAFT_RECIPE_MODULES` | `server/conf/settings.py` | `world/recipes.py` *(Rev 17: the module the setting names; the setting itself is read by Evennia's crafting contrib (`crafting.py:149`), which the seam checker does not walk, so it finds no use of `CRAFT_RECIPE_MODULES`)* | concrete recipes only; **`crafting_base.py` must NOT be listed** (phantom-registration trap) |
| Craft engine | `MongooseCraftRecipe` | `world/crafting_base.py` | `world/recipes.py` (subclass) | `pre_craft` gates (min_skill, requires_knowledge) → `do_craft` (roll→quality→spawn) → `post_craft` (consume) |
| Material vocabulary | `MATERIALS`, `by_status()`, `orphan_materials()` | `world/material_registry.py` | **none — nothing in the codebase imports this module**; its readers are humans and `AGENTS.md` | one tag-key per concept; source/sinks/status per entry. Load-bearing *as a contract*, not as an import edge: generated content is written against it, so breaking it breaks the content pipeline rather than the runtime |
| Damage chokepoint | `apply_health_damage(amount, *, location, source=None, made=None)` → the doors `wounds.damage`, `knock_out`, `start_clock` *(Rev 6)* | `typeclasses/characters.py` → `world/wounds.py`; a creature's *(Rev 9)*: `typeclasses/creatures.py` → `world/creature_wounds.py` | `survival_ticker.py` (`location=wounds.ALL`), (future: combat); a creature's: none until ML *(Rev 9)* *(Rev 12: and `world/melee.py` for both bodies — `exchange` opens the defender's door after its writes (`:1547`, ML6), and a fumble's *Hit Ally* the fumbler's own (`_land`, `:1243`), with `made=None` and the fumbler as `source`)* *(Rev 17: and `world/treatment.py` — a fumbled First Aid opens the patient's door at the location treated (`first_aid`, `:275`, HL7))* | single route to death → one corpse per lethal event; **one writer of hurt** *(Rev 6)*: `db.body_damage`, `db.wound_states`, the clock and the unconsciousness are written only by `world/wounds.py`'s doors, each with one production caller — the writer, `world/healing.py` (`heal`) and `at_character_death` (`restore_at_respawn`); `stop_clock` and `revive` had none until slice HL *(Rev 11: their caller is `treatment.first_aid`; the doors for one location — `mend`, through `treatment._mend`, its one caller, which pushes; `restore_use`, `mark_tended` and `cure_maimed` — are called by `world/treatment.py` alone; `stop_clock`, `revive`, `restore_use`, `mark_tended` and `cure_maimed` move nothing in the snapshot and stand in `NOT_PANEL`; neither command pushes of its own)*. *(Rev 16: untrue since Character Panel CL-T1 — `_mend` pushes nothing and stands in `TestPushCensus`'s `RELAYS`, `first_aid` and `surgery` each pushing `char` once after its last write, so First Aid's mark is read at the push; `stop_clock`, `restore_use`, `mark_tended` and `cure_maimed` are doors, since `char`'s `locations` shows the clocks, the states and the mark; `revive`'s waking, through `_come_to`, stays in `NOT_PANEL` — Testing Reference §37.2)*. **A creature has its own door** *(Rev 9)*, `Creature.apply_health_damage` with the character's arguments → `creature_wounds.damage`, the one writer of `general_damage`, `damage_source`, `heal_anchor` and `hurt_state`, with its alarm `_state_due`; it ends in `at_death`, as `hunt` does by its own road (Combat Design HQ2) |
| Health display *(Rev 6)* | `wounds.health_of` / `health_shown` / `report` | `world/wounds.py` | `typeclasses/characters.py` (`health_desc`), `commands/character_commands.py` (`status`, `sheet`), `world/client_state.py` (the `char` snapshot) *(Rev 16: and `wounds.locations_of` (`:269`), the seven locations as data, which `report` is built on (`:343`) and `char_snapshot` reads once for `locations` (`world/client_state.py:149`), so `status`' lines and the panel's rows cannot differ — Character Panel CL-T2, CL-T3)* | readers only; `health` is the worst location's margin, shown out of 100 (WN2, OQ-WN8); no `health` trait is created or read (WN2b) |
| Hero Points *(Rev 7)* | readers `hero_points.points` / `glancing_on`; doors `accrue`, `set_glancing`, `take_for_glancing` | `world/hero_points.py` | `world/survival_ticker.py` (`_deplete_character` → `accrue`), `commands/character_commands.py` (`CmdHero` → `set_glancing`; `CmdHero` and `CmdSheet` read `points`), `world/wounds.py` (`damage` → `take_for_glancing`) *(Rev 17: and `world/client_state.py` (`char_snapshot` → `points`, `:164`, CL-T7))* | **one writer** of `hero_points`, `hero_progress` and `hero_glancing_off` (P-2, HE6), each door with exactly one production caller, held by `tests/test_hero_points.py::TestHeroCensus`; a missing Attribute is two points and the switch on; `wounds` imports `hero_points`, never the reverse; `at_character_death` touches none of them (HE5); nothing of it is in a snapshot (HE7, WC12). *(Rev 16: untrue since Character Panel CL-T7 — `char_snapshot` reads `points` and `CAP` for `hero_points` (`world/client_state.py:164`); the tick pushes `char` in a call of its own when `accrue` lands a point (`world/survival_ticker.py:136`); a point spent in `take_for_glancing` is pushed by `apply_health_damage`'s push for the blow; the switch is not shown, and `set_glancing`'s caller pushes nothing (CLD4 (3)))* `tools/mutate.py` and `tools/mutants/` (HE-T1) are development tools outside the game's packages and every census's `PRODUCTION` tuple: nothing in the game imports them |
| Gear *(Rev 8)* | readers `gear.armour_total`, `held` / `hand_state`, `describe`, `layer_conflict` / `shared_locations`, `fought_since`; doors `hold`, `release` | `world/gear.py` | `world/body.py` (`derived` → `armour_total`, `:337`), `typeclasses/characters.py` (`_held_line` → `held`, `:1040`), `commands/inventory_commands.py` (`hand_state` `:150`, `held` `:159`), `typeclasses/durable.py` (`describe`, `:134`), `typeclasses/clothing.py` (`ClothingWithBuffs.wear` → `layer_conflict` `:108`, `shared_locations` `:112`), `world/garment_wear.py` (`fought_since`, `:110`) *(Rev 17: and `world/healing.py`, `accrue` → `fought_since` `:199`)*, `commands/gear_commands.py` (`CmdWield` → `hold` `:87`, `CmdUnwield` → `release` `:122`); the constants and tables only, `world/sdesc.py` and `world/gear_migrations.py` *(Rev 17: and the fight reads `held` — `world/melee.py` (`from_hands`, `launcher_from_hands`, `_in_hand`) and `commands/melee_commands.py` (`_broken_launcher`, `:231`))* | **one writer of `db.hands`**, `_write` (`world/gear.py:892`), reached by the two doors **and by a read**: `held` and `hand_state` write the table back when an entry has left the body, been deleted or been put on (`_entries`, `:885–888`), and a useless arm clears nothing (GR22). A row is found by the item's prototype tag (`from_prototype`), never its name, and handed out read-only. `gear.weapon` has no production caller — `typeclasses/weapons.py:17` asks code to use it rather than `isinstance(obj, Weapon)`. There is no census of the doors, as `TestHeroCensus` is for Hero Points |
| Creature wounds *(Rev 9)* | readers `general_hit_points_of`, `critical_rating_of`, `resilience_of`, `armour_points_of`, `damage_of`, `is_hurt`, `hit_points_of`, `state_of`, `hurt_of`; door `damage` | `world/creature_wounds.py` | `typeclasses/creatures.py` (`apply_health_damage` → `damage` `:544`, `get_display_desc` → `hurt_of` and `LOOK_LINES` `:159–162`); it reads `world/body.py` (`general_hit_points` `:259`, `critical_rating` `:278`), `world/wounds.py` (`check_location`, `hit_points`, `MINUTE`), `world/healing.py` (`interval_for`), `world/gametime_utils.py`, `settings.TIME_FACTOR` and `world/skillcheck.py` (`skill_check`, once, in `_resilience_test`) *(Rev 17: of the readers, `general_hit_points_of`, `critical_rating_of`, `resilience_of` and `damage_of` are read inside the module alone, and `is_hurt` and `hit_points_of` by no code — only by `tests/test_creature_wounds.py`, which the seam checker does not walk)* | no class declares the four Attributes; healing is counted at the read and no reader writes; a creature without CON is refused before anything is written, its figures answer `None` and `look` adds nothing (CE13), while `armour_points_of` answers `natural_ap` whatever CON is; `body`, `wounds` and `healing` never import it |
| Haven *(Rev 10)* | reader `haven.is_haven(room)`; the guard `haven.attack_refusal(attacker, target)`; the constant `PVP_ENABLED` | `world/haven.py` | `typeclasses/corpse.py` (`PlayerCorpse.grace_active` `:388`, `return_appearance` `:428`), and through `grace_active` the lock `corpse_grace()` (`server/conf/lockfuncs.py:62`); `world/death_contract.py` (`death_message` `:111`); `commands/hunting_commands.py` (`CmdHunt` → `attack_refusal` `:118`); *(Rev 14: `world/creature_turn.py` — `choose_prey` asks `attack_refusal` of each body it might take, through `_candidates` (`:574`, read at `:594`), and `_inside` reads `is_haven`, so a haven is outside every range (`:744`))*; the flag is written by `world/seeding.py` (`:160–161`, from the `is_haven` field of `world/seed_data.py`'s `ROOMS`) and by staff with `@set` *(Rev 17: and the fight — `commands/melee_commands.py` (`CmdAttack`, `CmdShoot`, `CmdAim` → `attack_refusal`, `:309`, `:385`, `:508`) and `world/melee.py` (`_may_strike_free`, `_beat`); `PVP_ENABLED` is read inside the module alone, by `pvp_open` (`world/haven.py:95`))* | `is_haven` is the one reader of `room.db.is_haven`: a room without the Attribute is no haven, no room at all answers False, and no other code names the Attribute (`tests/test_haven.py::TestHavenCensus`). `@set` stores a value `literal_eval` cannot read as a string, so `= no` is a haven (Haven Decomposition §11, 7; Evennia Reference §27). The guard reads both rooms, asks the haven first and player against player second, and sends nothing: it answers `None` or the line. `PVP_ENABLED` is read by the guard alone (`TestPvpCensus`) and never opens a haven. `hunt` asks the guard after the cooldown and the search and before the claim, so a refusal costs nothing (HV6, OQ-HV3) |
| Treatment *(Rev 11)* | readers `treatment.row_for`, `most_urgent`, `modifier_for`, `maimed_of`, `surgery_refusal`; rules `first_aid`, `surgery`; the patient's note `wounds.note_treatment` / `being_treated` / `treated_by` | `world/treatment.py`, `world/wounds.py` | `commands/healing_commands.py` (`CmdTreat` → `row_for`, `most_urgent`, `first_aid`, `note_treatment`; `CmdOperate` → `maimed_of`, `surgery_refusal`, `surgery`), and the alarm `wounds._clock_due` → `being_treated` *(Rev 17: `modifier_for` is read inside its module alone, by `first_aid` (`:271`))* | **everything is read again when the time is out** (TR2): the slot claimed, the patient in the room and no statue, the material or the kit sought again, the rule asked again — and a refusal then uses nothing and writes nothing; only the healer is busy, and the patient carries a note in `ndb` alone, believed while `timed_actions.is_current` holds and the healer stands in the room (HL4), so a reload loses it and nothing is stored; one `treat` line per test that is made (HL13); the module imports nothing of `commands/` or `typeclasses/` |
| Close combat *(Rev 12)* | `fight.begin`, `turn_to`, `disengage`, `exchange`; readers `intent_of`, `attackers_of`, `tactics_of`, `pool_size`, `fighting_with`; the body's readers by one name on both classes (`armour_at`, `evade_value`, `combat_actions_max`, `is_helpless`, `physical_modifier`, `note_fought`, `attempt_skill_improvement`, MLD8) | `world/fight.py`, `commands/fight_commands.py` | `commands/fight_commands.py` (`CmdAttack` → `names.find_other` `:300`, `haven.attack_refusal` `:309`, `turn_to` `:317`, `begin` `:325`; `CmdStop` → `timed_actions.interrupt` `:561`; `CmdTactics` → `set_tactics`, `set_standing`); `typeclasses/characters.py` and `typeclasses/creatures.py` (`at_pre_move` → `disengage`, imported at the call on the character); `typeclasses/characters.py` (`_attacking_line` → `intent_of`, the same); `world/healing.py` and `world/garment_wear.py` read the stamp through `gear.fought_since` *(Rev 14: and `world/creature_turn.py` — `_engage` → `begin` (`:687`), with readers `lies`, `attackers_of`, `opening_wait` and `beat_seconds`; `melee` calls the body's `at_attacked`, `next_target` and `at_fight_ended` on both classes, and the creature's alone reach the turn)* *(Rev 15: and the shot's three commands — `CmdShoot` and `CmdAim` → `names.find_other`, `haven.attack_refusal` (`:385`, `:508`), `shooting_with`, `cannot_shoot`, `intent_of`, `begin`, `CmdAim` also `change_act`, `turn_to`, `end_aim`; `CmdLoad` → `shooting_with`, `cannot_shoot`, `loaded`, `attackers_of`, `intent_of`, `_load`, `begin`; `world/shooting_help.py` reads `gear`, not `melee`)* *(Rev 16: and the panel — `client_state.combat_actions` reads `fight_holds` and `pool_size`, importing `melee` at the call (`world/client_state.py:177–179`); `melee` calls the body's `at_fight_changed` on both classes at each door where `fight_holds` may answer otherwise, as Rev 16's line names them)* *(Rev 17: the body's readers are read by more than the fight — crafting, the hunt, repair, treatment, the wounds and fatigue read `physical_modifier`, and row 18 is `attempt_skill_improvement`'s — so the seam checker lists those callers under these names; this row is the fight's)* | **one call per exchange** (ML6): from the attack roll to the last write there is no `yield` and no `delay`, and everything the exchange writes is written before the defender's door, whose death may start another; held by `tests/test_fight_census.py` (`TestOneThread`, `TestTheWebDoesNotImport`). The fight **never asks a body's class** (`TestNoClassAsked`) **nor its key** (`TestNoBodyByKey`, TR4). A fight's state is in `ndb` (`melee`, `melee_pool`, `melee_hold_until`, `melee_surprised_until`; CT7), so a reload ends every fight; the setting and the standing manoeuvres are `db.tactics`, `db.tactics_attack`, `db.tactics_defence`. `ROLL_SITES` counts three rolls in `world/fight.py` |
| Creature turn *(Rev 14)* | `creature_turn.look_about_soon`, `came_in`, `left`, `arrived`, `attacked`, `next_target`, `at_start`; readers `going_home`, `range_of`, `choose_prey` | `world/creature_turn.py` | `typeclasses/rooms.py` (`at_object_receive` → `came_in`, `look_about_soon` `:419–420`; `at_object_leave` → `left` `:451`); `typeclasses/creatures.py` (`at_post_move` → `arrived` `:326`, `at_attacked` → `attacked` `:376`, `next_target` `:391`, `at_fight_ended` → `look_about_soon` `:399`), the hooks `world/fight.py` calls on the body (`:2506`, `:2541`, `:2726`, `:2774`); the hookless moves that call the look themselves — `typeclasses/scripts.py` (`_spawn_one` `:298`), `world/arrival.py` (`arrive` `:145`) and `typeclasses/characters.py` (`at_post_puppet` `:713`, the respawn in `at_character_death` `:2391`), each of the last two importing it at the call *(Rev 20: the hunt's flight is a traverse with its hooks since HR-T2, merged as `beedb3a`, so `commands/hunting_commands.py` calls neither `arrived` nor `look_about_soon`)*; `server/conf/at_server_startstop.py` (`at_server_start` → `at_start` `:82`, at the call) | **no ticker**: a creature looks about when something changes (DR3), on a coalesced `delay(0)` flagged in the room's `ndb`, and every timed act — the flight, the warning's five seconds, the pursuit, the walk home — holds the body's timed-action slot, so a reload ends them and `at_start` sets the walks home again (OQ-DR9). The module **never asks a body's class nor its key**, and never yields or repeats (`tests/test_creature_turn_census.py`, `TestTheTurnAsksTheBody`); every move that runs no hook is in that census's table, and every one that moves a body calls the look (`TestTheWaysIntoARoom`, DRD6). `world/fight.py` never imports it: the body's hooks do. A species with a temper is one whose prototype carries `temper` (`_temper_species`, read through `search_prototype`, whose fields arrive in `attrs`; Evennia Reference §11.29) |
| Distance *(Rev 15)* | readers `distance.between`, `start`; doors `nearer`, `set_close`, `moved`, `strike`, all writing through one `_write`; the steps `CLOSE`, `OPEN`, `STEPS`; the room's Attribute `start_distance` | `world/distance.py` | `typeclasses/objects.py` (`at_db_location_postsave` → `moved` `:58`); `typeclasses/rooms.py` (`at_object_leave` → `strike` `:452`); `world/fight.py` (`_stands_off` → `between` `:3510`, `_beat` → `nearer` `:3670`); `world/creature_turn.py` (`came_in` → `set_close` `:539`, `_pursue` → `set_close` `:888`); `world/shooting_help.py` (`help_text` → `CLOSE`, `OPEN`, `STEPS`); the Attribute written by `world/seeding.py` (`:176`, where the seed gives it, The Den alone) and read by `start` alone *(Rev 17: `start_distance` is the Attribute's name, a string, read through `ATTRIBUTE` (`world/distance.py:113`, `:144`), so the seam checker finds no use of it)* | **a pair's step lives in the room's `ndb`** (PJD4), so a reload forgets it and a pair begins again at the room's start; a row counts only while both bodies carry the stamps it was written with, so a move that ran no hook — `move_hooks=False`, an assignment, a delete — still ends it (`at_db_location_postsave` runs after every save that names `db_location`; Evennia Reference §32). A pair not in one room reads `None`, and the fight counts `None` as close. The module imports nothing of the game, and `moved` and `strike` never raise, an exception in `at_object_leave` stopping the move |
| Character panel *(Rev 16)* | `client_state.char_snapshot`'s `locations`, `hero_points` and `combat_actions` (`client_state.combat_actions`); the body's hook `at_fight_changed` on both classes | `world/client_state.py`, `web/static/polishedworld/js/pw_char.js` | reads `wounds.locations_of`, `hero_points.points` and `CAP`, `fight.fight_holds` and `pool_size`; pushes `char`: each wound door's caller (`Character.apply_health_damage`, `healing.accrue`, `Character.at_character_death`, `treatment.first_aid` and `surgery`), the survival tick when a point lands (`world/survival_ticker.py:136`), and the fight through the character's `at_fight_changed` (`typeclasses/characters.py:1415`) *(Rev 17: `locations` and `hero_points` are the snapshot's keys, read by `pw_char.js` (`:247`, `:234`), which the seam checker does not walk; its hits for `hero_points` are the module of that name)* | the panel shows only what the server holds (WC12): every write that changes an entry is a door whose caller pushes `char` after the last write, or a relay whose named callers push (`RELAYS`), held by `tests/test_client_state.py::TestPushCensus`; nothing in `locations` moves with time alone (CLD3 (4), CLD9 (4)); `combat_actions` is the pool's size, not the number left (OQ-CL1); `hero_points` is shown always, the switch never; no new OOB name. The fight's doors are held by `tests/test_fight_panel.py` (`TestTheDoors`), a beat that changes nothing pushing nothing |
| Global survival tick | `deplete_all_survival_traits()` | `world/survival_ticker.py` | `server/conf/at_server_startstop.py` | picklable module-level callback; iterates puppeted sessions, dedupes multisession |
| Skill improvement | `attempt_skill_improvement` (gated) → `improve_skill_on_use` | `typeclasses/characters.py` → `world/improvement.py` | **eleven** sites *(Rev 12: the attack and the defence in `world/melee.py`, ML20, and the Resilience test in `world/wounds.py`, ML-T13b; `test_eleven_call_sites_in_the_game_code`)* *(Rev 14: **twelve** — DR-T22's leap added a third site in `world/melee.py`, the leap's defence (`:2093`, `9f0bcf4`), and the test is `test_twelve_call_sites_in_the_game_code`; the count above was true until DR-T22)* — **eight** sites *(Rev 11; it read five)*: craft (`world/crafting_base.py`), repair (`commands/repair_commands.py`), hunt-attack and hunt-harvest (`commands/hunting_commands.py`), disassemble and scribe (`commands/crafting_commands.py`), First Aid and surgery (`world/treatment.py`, HL-T9 and HL-T12a); held by `tests/test_improvement_engine.py::TestImprovementCallSiteCensus` (`test_eight_call_sites_in_the_game_code`), whose count is the one to read *(Rev 17: the census is a test, which the seam checker does not walk; it finds the twelve sites)* | reads/writes `.current` (permanent), not `.value` |
| Wallet handler | `character.currency` (`CurrencyHandler`) | `world/currency.py` | `commands/currency_commands.py`, `commands/work_commands.py`, `world/barter.py` *(Rev 17: and the three classes that carry a wallet build it — `typeclasses/characters.py:316`, `typeclasses/coin.py:86`, `typeclasses/treasury.py:129` — and coin moves through it in `Character._leave_coin_in` and in `CoinPile`'s hooks)* | sole writer of the `wallet` Attribute (**S4-R2**); no Attribute declared on the typeclass, so there is no bypass write to reach for (**D6**); `transfer_to()` returns `False` for *exactly one* reason — couldn't afford — and raises for everything else (**D7**); **no `yield` or `utils.delay` may ever separate `can_afford()` from the debit** (**S4-R1**) |
| Mint chokepoint ★ | `CurrencyHandler.add(amount, source)` | `world/currency.py` | `commands/currency_commands.py` (`@economy mint`) — **one production caller** *(Rev 17: `:710`, the seam checker's group `.add on treasury.currency`; its other `.add` hits are other things of that name)* | `source` validated against `MINT_SOURCES`; the faucet and barter *transfer*, never mint (**S4-1**) |
| Audit invariant | `economy_log.audit()` / `audit_report()` | `world/economy_log.py` | `commands/currency_commands.py` (`@economy audit`) | `Σ(wallets) + Treasury == Σ(mint) − Σ(burn)`. Only mint and burn are logged; transfers never are (**S4-4**) — the invariant *is* the proof, not the transaction history. *(Rev 13: a `CoinPile` is a holder — `_wallet_holders()` finds holders by the Attribute `wallet` (`world/economy_log.py:271`), so a pile is counted wherever it lies; the Treasury sweep is a transfer, never a burn.)* |
| Treasury resolution | `get_treasury()` / `resolve_treasury()` | `typeclasses/treasury.py` | `commands/work_commands.py`, `commands/currency_commands.py`; *(Rev 13)* `typeclasses/coin.py` (`CoinPile.at_object_delete`) *(Rev 17: and `world/economy_log.py` (`_read_treasury` → `get_treasury`, `:334`), for the audit)* | reads `settings.TREASURY_DBREF`; returns one of three problem codes (`unset` / `not_found` / `wrong_type`) — a caller that handles only "missing" will mis-report the other two |
| Coin pile *(Rev 13)* | `CoinPile` — `at_object_delete`, `at_pre_move` (`PILE_PLACES`, `PILE_TAKER`), `at_pre_get`, `at_get` | `typeclasses/coin.py` | by path, never by import: `typeclasses/characters.py` (`_leave_coin_in`), `typeclasses/corpse.py` (`crumble`, `_COIN_PILE`), `world/encumbrance.py` (`_is_skipped`, `_PILE_PATH`); through its hooks, the containers contrib's `get`; through the Attribute `wallet`, the audit *(Rev 17: the `get` is the game's own now, written in the contrib's order — `commands/inventory_commands.py` (`CmdGet._get` → `at_pre_get` `:249`, `at_get` `:280`); every use of `CoinPile` is a path in a string, so the seam checker finds none)* | the guard moves the whole sum to the Treasury, writes one `sweep` line, then deletes, in that order; with no Treasury, or a refused transfer, `delete()` answers `False` and the activity log gets nothing. A pile lies in a room (any `DefaultRoom`, so `clear_contents` is never refused), in a `Corpse`, or in a character by `get` alone, where `at_get` makes it wallet and deletes it. In play only a death makes one, filled in one call with `owner` and `home` set (DLD12) |
| Trade settlement ★ | `PWTradeHandler.finish()` | `world/barter.py` | barter `CmdTrade` | assigns `obj.location` **directly**, so **no move hook fires anywhere in a trade**. Anything that must happen when goods change owner has to live inside `finish()` itself — coin settlement already does |
| Short description (live) | `LiveSdescHandler.get()` / `sdesc.compose(char)` | `world/sdesc.py` | the contrib's readers — `get_sdesc`, under `Character.get_display_name` (Evennia `rpsystem.py:1604`), and the search's candidate map (`:391`); the project's `world/names.py`, `world/sdesc.py` (`core_word`), `commands/names_commands.py` (the `recog` list, `pose`), `commands/admin_commands.py` (`@appearance`); `forget()` from `typeclasses/clothing.py`, `commands/names_commands.py`, `commands/admin_commands.py`, `world/chargen_menu.py` | composed from `db.appearance` (sex, age, feature), a build from SIZ, one state and the outermost garment, ≤ 40 characters; a one-second memo; the stored `_sdesc` for a character without facts or a composer that raises. **A writer of what the eye sees calls `forget()`**, or a stranger reads the old text for up to a second |
| Character search | `Character.get_search_result` | `typeclasses/characters.py` | every `caller.search` (`DefaultObject.search`, Evennia `objects.py:870`) — `get`, `give`, `hunt`, `craft`, `teach`/`learn`, `pay`, `trade`, `recog` | exact matches first; for a character what the searcher sees, never its key; `N-name` counted in the narrowed list; a Builder falls back to the key only when no description matched |
| Names to type and to start a line | `name_to_type`, `name_to_type_here`, `line_start`, `pronoun` | `world/names.py` | `commands/crafting_commands.py`, `commands/currency_commands.py`, `world/barter.py` *(Rev 17: and `commands/healing_commands.py` → `line_start` (`_tell_patient` `:334`, `CmdTreat` `:451`))* | the reader's recog, else a word of the description, never the key; a line's first name takes `$You()`'s capital; a pronoun from `Character.gender` (`male`, `female`, `plural`) |
| Room line and panel row | `character_line` / `character_parts` | `world/room_text.py` | `typeclasses/rooms.py` (`get_display_characters`), `world/client_state.py` (`room_snapshot`) | one line per awake character with its pose; the panel gets `{name, pose}`, the pose `""` for the contrib's *is here.*, and `name + " " + pose` is look's line whenever a pose shows (Names NM-T8, NM-T17) |
| Activity log *(Rev 18)* | `record(kind, actor, **fields)`, `KINDS` | `world/activity_log.py` | `world/crafting_base.py` (`post_craft`), `world/barter.py` (`PWTradeHandler._finish_and_clear`), `typeclasses/characters.py` (`attempt_skill_improvement`, `_record_death`), `typeclasses/creatures.py` (`_record_slay`), `typeclasses/corpse.py` (`crumble`), `typeclasses/coin.py` (`at_object_delete`), and the commands in `commands/consumption_commands.py`, `commands/crafting_commands.py`, `commands/foraging_commands.py`, `commands/healing_commands.py`, `commands/hunting_commands.py`, `commands/repair_commands.py` and `commands/work_commands.py` — 22 calls in 13 files. Read offline by `world/activity_report.py`, which keeps a copy of `KINDS` (`:69`) and imports nothing of this module, so the seam checker does not see it; `tests/test_activity_report.py` fails if the two drift apart | called after the caller's own writes; a `kind` outside `KINDS`, or a field named in `RESERVED` (`ts`, `gt`, `kind`, `actor`, `room`), raises `ValueError` and writes nothing; an `OSError` on the append is logged and swallowed, so observing never changes the event; one synchronous append per call, no rotation; nothing in the game reads the file (Launch Minimum LM2) |
| Skill XP *(Rev 18)* | `SkillXPHandler`, `xp_threshold()`, `level_for_xp()` | `world/skill_xp.py`, `world/progression.py` | `typeclasses/characters.py` (the `skill_xp` handler, `:340`; `improve_skill_on_use`, `:1558`, the one caller of `add`), `commands/character_commands.py` (`CmdProgress` reads `char.skill_xp.get`, `progress_within_level` and `render_progress_bar`). The handler's own calls go through `char.skill_xp`, which the seam checker matches by bare name only | lifetime XP per skill is the only stored truth of progression (P-1); level and bar are derived from it and never stored; `add` is the single writer (P-2), takes a positive `int` only and returns the new total; a skill with no stored entry reads as `xp_threshold(.current)`, computed on read and never written, so no character is de-levelled; `improve_skill_on_use` banks first, then sets `.current` from `level_for_xp`; `world/progression.py` holds no Evennia objects and reads no traits |
| Skill value *(Rev 18)* | `value_of(char, key)`, `ensure_style()`, `ensure_healing()`, `knows_healing()` | `world/skill_base.py` | `world/healing.py` and `world/wounds.py` (Resilience), `world/treatment.py` (`value_of`, `knows_healing`, `ensure_healing`), `world/fight.py` (a style or Unarmed; `ensure_style`), `typeclasses/characters.py` (Evade, Athletics), `commands/character_commands.py` (`ensure_healing`, three calls) | a skill's value is the trait's `.value` when the character has it, else its base, the sum of two characteristics' `.base` (`SKILL_BASE_PAIRS`, a style's pair, the Healing table; Legend p. 14), else `None` when the key has no pair; `value_of` never adds a trait — only `ensure_style` and `ensure_healing` do; `world/character_migrations.py` backfills from the same tables (BD3, BD6) |
| Recipe mastery *(Rev 18)* | `RecipeMasteryHandler`, `MASTERY_TRANSMIT_THRESHOLD`, `MASTERY_CAP`, `MASTERY_STEP` | `world/recipe_mastery.py` | `world/crafting_base.py` (`_mastery_modifier`; `do_craft` adds on a success, `:452`), `world/knowledge.py` (`_can_transmit`, `:233`), `commands/crafting_commands.py` (`CmdRecipes` reads `MASTERY_CAP`, `MASTERY_STEP_SIZE`, `MASTERY_TITLES` and `DISCIPLINES`), `typeclasses/characters.py` (the `recipe_mastery` handler, `:355`). The handler's calls go through `char.recipe_mastery`, which the seam checker matches by bare name only | a count of successful crafts per recipe name, added to by `do_craft` alone; `step` is `count // MASTERY_STEP_SIZE` and the roll's modifier `min(MASTERY_CAP, MASTERY_STEP × step)`; a crafter without the handler neither counts nor errors (`getattr`-guarded); `_can_transmit` asks for `count ≥ MASTERY_TRANSMIT_THRESHOLD`, so a change to what `count` means moves the knowledge gate (row 1) |
| The grid pass *(Rev 21)* | `GRID_MAPS`; `ROOM_OWN_DATA`, `ROOM_OWN_TAGS`, `ROOM_OWN_TAG_CATEGORIES`; `GridRoom.objects` | `world/seed_data.py`; `world/maps/__init__.py`; `typeclasses/gridrooms.py` | `world/seeding.py` (`_grid_room`, `_xymap`, `_clear_rooms`) | the seed reads a map's rooms by coordinate through the subclass's manager, never `XYZRoom.objects` (Evennia Reference §14.12); a map with no room is passed and counted `unspawned`; a coordinate the seed names on a spawned map that has no room raises before anything is laid; what is in the three lists and not in a room's prototype is taken off the room (`cleared`), and a node not in a room of its map is reported (`stranded`) and left. A spawn itself never takes a tag away (§14.13) |
| The fragment library *(Rev 22)* | `lines_for`, `variant_for`; `FRAGMENTS`, `BIOME_KEYS`, `RIVER_GRADES` | `world/room_layers.py`; `world/room_fragments.py` | `typeclasses/rooms.py` (`Room.get_display_desc` → `fragment_lines`, `:339`, the one caller; `GridRoom` inherits it). `BIOME_KEYS` and `RIVER_GRADES` have no reader in the code: the form test reads them, and the checker does not walk `tests/` | a room with no `biome` reads exactly as the contrib's chain gives it; a non-empty `desc` is the room's own words and stands in the base's place, and its own season text in the season line's; an indoor room lays no lines; at most `MAX_SENTENCES` in all, own words never cut, the lines giving way in `GIVE_WAY`'s order; a variant is chosen by the place (`xyz`, or the dbref off the grid) with `blake2b`, never `hash()`; the lines are plain strings, never parsed; a failure in the library is logged and the room's own text stands. `tests/test_room_fragments.py` holds that every key a map states has its whole form |

★ = single point of failure worth guarding with extra care.

---

## Known gaps / dangling edges

- **Hero Points have one use and nothing reads it yet** *(Rev 7)*. Every wound's outcome carries `glancing`, True or False, for close combat to read — `NOT BUILT` (ML) — and no play reaches a Major Wound's test before it (HE2). The points are in `hero` and `sheet` only: the panel's `char` snapshot does not carry them, and when it does (CL, `NOT BUILT`) the tick must push `char` when a point lands, and `set_glancing`'s caller must push too (Hero Points Decomposition §11, point 8). *(Rev 12: ML is built and still reads no `glancing` — no line in `world/melee.py` does, so a Hero Point spent on *Glancing Blow* is said by nothing; BACKLOG, from ML-T27a.)* *(Rev 14: the line has its reader — `melee` tells the defender when a Major Wound became a Glancing Blow (`world/melee.py:2678`, DR-T17), and the BACKLOG entry is DONE. The panel's half waits for CL, as before.)* *(Rev 16: the panel's half is built — Character Panel CL-T7, merged as `bf8c278`: `char` carries the points, the tick pushes it when one lands, and `set_glancing`'s caller owes no push, the switch not being in the panel (CLD4 (3)). Both halves of this entry are closed.)*

- **Gear's fight has no fighter yet** *(Rev 8)*. `mark_combat`, `wear_weapon` and `damage_weapon` have no production caller — close combat, ML, `NOT BUILT` — so no play wears a weapon, stamps a fight or wounds an arm (Gear Decomposition §13, 1); the wear tick reads `fought_at`, which nothing writes. `migrate_gear()` (`world/gear_migrations.py`) is called by nothing in the game: it is run once per database made before `alpha-20261125`, by `py` (Alpha Runbook §7). *(Rev 12: closed for the three doors — `melee.exchange` wears the weapon and the parrying item (`wear_weapon`), a fumble's *Damage Weapon* calls `damage_weapon`, and both bodies' `note_fought` stamps a character through `mark_combat`, so `fought_at` has its writer; the *Close combat* row.)*

- **A creature's door has no caller yet** *(Rev 9)*. `Creature.apply_health_damage` is called by nothing in the game — close combat, ML, `NOT BUILT` — so no play hurts a creature, and every rule of slice CE is proven by tests and by `py` (Creatures Decomposition §11, 1). `hunt` kills by its own road, through `at_death`, and reads none of the damage (Combat Design HQ2). *(Rev 12: closed — `melee.exchange` opens the door; a club's blow felled rabbits in play at ML-T26, one of five seen *sagging* first.)*

- **The guard's half about player against player has no caller yet** *(Rev 10)*. `attack_refusal` has one production caller, `hunt`, whose target is always a creature, so in play only the haven's half is reached; the line that refuses a player target (`PVP_REFUSAL`, PV1) is proven by tests and by `py` (Haven Decomposition §11, 1). Close combat, ML, `NOT BUILT`, is the caller to come, and PJ's shot after it. *(Rev 12: `attack` is the second caller and asks it before the slot and at each beat, so `attack` at a player is refused in play by `PVP_REFUSAL`; the half stays shut while `PVP_ENABLED` is False (PV6), read by `haven.pvp_open` alone, which a fumble's *Hit Ally* asks too.)* *(Rev 14: a third caller, `creature_turn.choose_prey`, asks it for each body a creature might take, so a player in the temple is no prey; a creature against a player is not player against player, and the half stays shut.)* *(Rev 15: PJ's shot is a caller — `shoot` and `aim` ask it before the slot (`commands/melee_commands.py:385`, `:508`) and the beat asks it again (`world/melee.py:3620`), so a shot at a player is refused in play by `PVP_REFUSAL`, as `attack` is; `load` names no target and asks nothing.)*

- **Healing's deepest rows have no wound to treat yet** *(Rev 11)*. No play starts a clock, a wound's unconsciousness or *maimed* before ML, so the Major row, the alarm that waits while a location is treated and the whole of `operate` are proven by tests and by `py` (Healing Decomposition §14, 2); what play reaches from the merge is the Injured row on a body that starved and ate again. A location that has had its First Aid and is struck to a Major Wound again is refused by both commands — `treat` by the mark, `operate` by the clock — and bleeds out (OQ-HL10, ML's STOPP 0). *(Rev 12: a fumble's *Hit Ally* on oneself is the one blow play gives a player before DR, about two in a thousand, so `treat` has a patient and seldom a healer — a new character, tired, binds its own wound about one time in twenty (Close Combat §12, 9).)* *(Rev 14: reached in play — a wolf's bite starts clocks and lays bodies out, and at DR-T26's protocol a second player tried `treat` six times on First Aid 25 against the Major row and never stopped a clock; the data is BACKLOG's, at OQ-HL2.)*

- **A player's defence has no caller in play** *(Rev 12)*. Nothing strikes a player before DR — no creature takes a turn, and PvP is shut — so the fight's defending half on a character (the defence's choice, `guarded`'s Combat Action, Evade's price, leaving under attack and being caught at a chore, ML-T17, ML-T23, ML-T24) is proven by tests and by `py` with `PVP_ENABLED` patched (Close Combat §12, 1). DR's first wolf is its first caller. *(Rev 14: closed — the wolf strikes players in play from `aad164a`: the warning, the leap, a bite answered by the player's defence, a body laid down, and leaving under attack; DR-T26's protocol, Dangerous Rooms §12.)*

- **What lies on a floor has no end** *(Rev 13)*. Until DL a body that crumbled deleted what it held, the game's one sink for an item nobody uses; now `Corpse.crumble()` deletes only the carcass and leaves the rest in its room (DL1), and nothing ends an item that lies (Combat Design OQ-DL1; BACKLOG *Decay for an item that lies*). The Old Temple's floor gathers what the starved leave (Coin Decomposition §10, 3).

*(This is the "what's missing" section — the reason the doc exists. The material
layer's gaps are tracked in code and enumerated in
`docs/crafting/PolishedWorld_System_Backlog.md` (the 14 unbuilt systems, in build
order): smelting → smithing → steelmaking, kiln → charcoal/pottery, and so on.
That chain is deliberately **not drawn** — the scope rule keeps unbuilt systems
out of the graph, so the Backlog is its only home. The finished-goods side and
the `[SINK BLOCKED]` items live in the Source/Sink Ledger.)*

- **Currency is built (Stage 4) and is a single-mint, pegged currency board** —
  source/sink policy is owned by the economy docs
  (`PolishedWorld_Economic_Philosophy.md` principles 4–5,
  `PolishedWorld_GameGold_Economy.md`), not this map. Gold mints at *one* point
  (`crypto_exchange`, via `@economy mint`); the temple faucet redistributes
  Treasury holdings and never mints. **One true exit:** exchange back to
  GameGold. Circulation — repairs, fees, rent, a rival looting your corpse — is
  *not* a sink; it's another player's income.
- **The mint side is still dangling.** `@economy mint` exists, but the thing it
  is supposed to mint *against* — the GameGold chain and its exchange (Stage 8) —
  does not. Today an admin types the mint by hand; the 1:1 peg is a promise kept
  by a human, not by code. That is the intended Stage 4 shape, recorded here so
  it isn't mistaken for a hole.
- ⚠️ **Coin has no death behaviour yet.** Stage 4 keeps the wallet on the
  character through death (**S4-3**); nothing drops. `CoinPile` arrives in
  Stage 5 and lands on a **scheduled conflict**: `PlayerCorpse` deletes every
  item inside the body at expiry, which would be a second, *unlogged* exit and
  would show up in `@economy audit` as a discrepancy the invariant cannot
  explain. Full entry — including the three candidate resolutions — in
  `docs/BACKLOG.md` (*Death & Corpses*). **Do not resolve it here.**
  *(Rev 13: resolved and built — Stage 5 slice DL, merged as `8a00fdd`. A death
  leaves the whole wallet in the body as a `CoinPile`; a body that crumbles leaves
  the pile and what it held in its room (DL1); the pile hands its coin to the
  Treasury before anything can delete it, and refuses to be deleted with no
  Treasury, so no cleanup is an unlogged exit. The *Coin pile* row.)*
- ⚠️ **`copper` is both a material and a denomination.** Harmless while coin has
  no object form; the `offer` verb is settled by the digit-first rule, which
  since Names NM-T1 asks `SEARCH_MULTIMATCH_REGEX` first: the disambiguation
  form is a *prefix* (`2-copper`), so a numbered item is number-hyphen-name and
  coin is number-space-denomination. What remains open is `caller.search()` facing two
  `copper`s in one room, which needs `CoinPile` to exist at all. Entry in
  `docs/BACKLOG.md` (*Currency*).
  *(Rev 13: closed by DL5 — the pile's key is `coins`, its aliases `coin` and
  `pile`, and it answers to no denomination, so `copper` is only ever the metal.
  Coin laid down by amount, where the question would return, is BACKLOG *Coin
  laid down by hand, coin in a container, and what coin weighs*.)*
- **Knowledge has no sink.** `learn_recipe` is permanent; nothing un-learns.
  Intentional today, noted so it isn't mistaken for an omission.
- **Two independent tickers** (`survival_ticker`, `garment_wear`) — verify they
  never double-touch the same object per tick if a third is added.

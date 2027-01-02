# PolishedWorld — Testing Reference (`@py` idioms & gotchas)

> **Rev 59 · 2027-01-02** — **sleep and the bedroll**, docs only, in NI-T11b (`docs/PolishedWorld_Sleep_Decomposition.md` Rev 13), with Lessons Rev 54, roadmap Rev 165 and README Rev 303. New **§51**: the suite and the mutants at the merge, the lines of NI-T10's protocol that are worth typing again, and what was not tried. At §23's rows S3.4 and S3.5 a note each: `rest` stops at Winded, a collapse ends otherwise, and the death's sentence is another.
> **Rev 58 · 2026-12-31** — **shelter** (merged as `1e463d2`, PR #64, tagged `alpha-20261231`, not deployed), docs only, in RO-T9b (`docs/PolishedWorld_Shelter_Decomposition.md` Rev 11), with Lessons Rev 53, roadmap Rev 163 and README Rev 290. New **§50**: the suite and the mutants, and what a protocol of shelter must know.
> **Rev 57 · 2026-12-28** — **wet** (merged as `53ea1d4`, PR #63, tagged `alpha-20261228`, not deployed), docs only, in WT-T8b (`docs/PolishedWorld_Wet_Decomposition.md` Rev 10), with Lessons Rev 52, roadmap Rev 160 and README Rev 279. New **§49**: the suite and the mutants, what a protocol of wet must know, and a sandbox server that has to outlive a day.
> **Rev 56 · 2026-12-27** — **cold and heat** (merged as `b2d40de`, PR #60, tagged `alpha-20261227-2`, not deployed), docs only, in TH-T8b (`docs/PolishedWorld_Cold_And_Heat_Decomposition.md` Rev 9), with Lessons Rev 51, roadmap Rev 156 and README Rev 267. New **§48**: the suite in two halves, a fixture that mutes the weather's turn, and what to know when it is played. Dated notes in §22 and §44.3.
> **Rev 55 · 2026-12-27** — **a room reads a player's death** (merged as `75d1b88`, PR #59), docs only, with BACKLOG Rev 217, roadmap Rev 154 and README Rev 258. New **§47.4**, a death by hand with a watcher, and a dated note in §47.2: the watcher reads a line now.
> **Rev 54 · 2026-12-27** — one dated note in §47, docs only, with the Alpha Runbook Rev 45, roadmap Rev 152 and README Rev 256: the mends are tagged and on the box.
> **Rev 53 · 2026-12-27** — **The mends before the first player** (roadmap Rev 151; merged as `31a09fb`, PR #58, not tagged). New **§47**: the suite and the mutants, a creature's blow made by hand on a prepared body and its two traps, and a thing whose class is missing.
> **Rev 52 · 2026-12-26** — two dated notes in §46, docs only, in the commit that closes FI-T18 (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 22), with the Alpha Runbook Rev 43 and README Rev 252: the tag is deployed, and §46.4's line that sets the luck needs four values for a fish on the first cast, as played on the box.
> **Rev 51 · 2026-12-26** — **The shore and the fish** (`docs/PolishedWorld_Fishing_Decomposition.md` Rev 21, FI-T19b; merged as `e21a7ae`, PR #56, and `d84f6ec`, PR #57, tagged `alpha-20261226`, not deployed). New **§46**, in §45's form: the suite in a worktree, what the tests pin and the two things each beat's test holds still, the mutants, a protocol whose luck is set, and two traps, a setting that no one saw was missing and a server that will not start after the computer has. §18.1's `gather` row says what a cast writes. The facts are the FI slice's, sent here at FI-T19b.
> **Rev 50 · 2026-12-25** — **The water vessels** (`docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 7, VS-T6b; merged as `31a838d`, PR #55, tagged `alpha-20261225` and deployed). New **§45**, in §42's form: the suite run at home, what the tests pin, the mutants with `tools/due.py` beside them, the protocol at home and on the box, and a road back that is walked and not looked at. §18.1's `consume` row says what a draught from a bucket writes. The facts are the VS slice's, sent here at VS-T6b.
> **Rev 49 · 2026-12-25** — two dated notes, docs only, in VS-T6a (`docs/PolishedWorld_Water_Vessels_Decomposition.md` Rev 6), with BACKLOG Rev 204 and README Rev 227: §42's clock and §44's food, both written as *not deployed*, are on the box, since 2026-12-21 and 2026-12-25. The vessels' own section comes with the slice's close, VS-T6b.
> **Rev 48 · 2026-12-24** — **The food** (`docs/PolishedWorld_Food_Decomposition.md` Rev 7, FO-T14c; merged as `39b8b11`, PR #54, tagged `alpha-20261224`, not deployed). New **§44**, in §42's form: the suite run at home, what the ten test modules pin, the three shared expressions that move time and what each cannot show, the mutants with three older specs mended, the protocol as FO-T12 ran it with one real wait, and an older database read and a road back tried. §18.1's table gains what a `crumble`, a `consume` and a `craft` line are since the slice. The facts are the FO slice's, sent here at FO-T14c.
> **Rev 47 · 2026-12-21** — **The roe deer** (`docs/PolishedWorld_Roe_Deer_Decomposition.md` Rev 3, RD-T5; merged as `f8f6c30`, PR #53, tagged `alpha-20261221` and deployed). New **§43**, in §41's form: the suite counted in the sandbox and run at home, its one failure `main`'s and not the branch's (the dev board, mended in `927c700`), the merge's tree from `merge-tree`, what the tests pin — the deer's fields by value, its hunt, its body with the wound dice raising, its venison, the peninsula's counts, every row of `CREATURES` naming a prototype by its exact key — the mutants, a spec of generated data run against the plan's classes, and the protocol as RD-T3 and RD-T4 ran it. The facts are the RD slice's, sent here at RD-T5.
> **Rev 46 · 2026-12-20** — **The decay clock** (`docs/PolishedWorld_Decay_Clock_Decomposition.md` Rev 4, DK-T5c; merged as `ccefc03`, PR #52, tagged `alpha-20261220-2`, not deployed). New **§42**, in §41's form: the suite counted in the sandbox and run at home, the merge's tree from `merge-tree`, what the tests pin — the BACKLOG entry's case red on the old code, the writers through one setter, the record that holds the place, the adoption, the contract's words as strings — a body's age given with `decay.age_by` and not with `death_time`, the mutants, a spec's `modules` that name classes, and the protocol as DK-T4 ran it. Dated notes at §18.2 (L2.2b's *Crumble*) and §34.3 (DL-T6's form), whose `death_time = 1` no longer ages a body since `ccefc03`: each line stands as it was run. The facts are the DK slice's, sent here at DK-T5c.
> **Rev 45 · 2026-12-20** — **L6.3 on the box** (`docs/PolishedWorld_Launch_Minimum_Decomposition.md` Rev 8; run on `alpha-20261220` from the home machine). New **§18.10**: the protocol as it was run on the alpha's box — the unit read before and after a reload, the scrolls counted by their seed tags, accounts from a file, moderation from two staff accounts, the smoke test from two phones read as a before and an after, and the audit — with what trips a step. Nothing else changes.
> **Rev 44 · 2026-12-20** — **The large surfaces** (Stage 6; `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 14, LS-T12; merged as `623268e`, PR #51, tagged `alpha-20261220`). New **§41**, in §40's form: the suite counted in the sandbox and run at home, the merge's tree from `merge-tree`, the five new test modules and their counts; the generator held equal to the committed maps, the extraction and the maps tested as forms with oracles, the edge nodes on every map with their way back, a map's rooms counted without its edge nodes and never by its Z tag; the eight specs, 25 of 25, and the script that counts every `old` in `tools/mutants/`; the protocol played whole at home and walked on the box.
> **Rev 43 · 2026-12-18** — **The fragment library** (Stage 6; `docs/PolishedWorld_Biome_Fragments_Decomposition.md` Rev 9, BF-T8; merged as PR #50, tagged `alpha-20261218`). New **§40**, in §39's form and shorter: the suite counted in the sandbox and run at home, the merge's tree from `merge-tree`, and the timing test that skips; the words tested as a form, by made-up tables that must fail, and lines expected from `variant_for` layer by layer, never from `lines_for`; three mutants the harness skipped from BF-T2 to BF-T8 and how they were made again; a tag's effect on a spawned map tried through `evennia shell`, and the order that comparison must keep. What was there already is pointed at, not repeated.
> **Rev 42 · 2026-12-17** — **The world grid foundation** (Stage 6's foundation; `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 11, XG-T10a; merged as `3f3fb7c`, PR #47, tagged `alpha-20261217`). New **§39**, in §38's form: the grid helper `spawn_grid` and its two bases — the path matrix's folder made temporary, the grid deleted before `EvenniaTest`'s teardown, lookups through `GridRoom.objects`, a dict map's parent named by key; the suite's two failures from a census the neighbour runs never chose, and a mutant the harness skipped; a server started in the sandbox and a client of its own; and the protocol's form — a spawn played as the runbook writes it, a map's change made and taken back with `git apply`.
> **Rev 41 · 2026-12-14** — **The close-out** (the commit that closes Stage 5's close-out (`docs/PolishedWorld_Combat_Closeout_Decomposition.md` Rev 14, CO-T10c; merged as `9ba64d2`, PR #45, tagged `alpha-20261214`)). New **§38: The close-out**, in §37's form and shorter: the suite that counts as CO-T8's, and why the merge was not run again; the System Map's two tools and where they run; the work machine's session shell — no `sqlite3` binary, so the database is read read-only through Python, and a `/tmp` that can hold other sessions' files; and the protocol's facts — a `py` move without hooks shows no room, `FOLLOWED` is said where the wolf leaves, a wolf already in a fight warns no one, and a death makes the wolf forget. Rev 40 added no section; these facts were the lessons' to sort, and came here (Lessons Rev 36). What was there already is pointed at, not repeated.
> **Rev 40 · 2026-12-14** — **the fight's tests under their own name** (Combat Closeout Decomposition CO-T10b; docs only, on `main`, after the close-out's merge `9ba64d2`, PR #45, tagged `alpha-20261214`). Forty-one names in §33–§37 take `tests/test_fight_*`, `world/fight.py`, `commands/fight_commands.py` and, as a patch's target, `world.fight.*` — each module named read to exist at `9ba64d2` — with one dated note at §33; this register's Rev lines keep theirs. §35's line on what a reload loses gains the death, as a dated note (Combat Design DR14, CO-T6). No section is added: the close-out's suite and protocol (CO-T8) ran the sections there are.
> **Rev 39 · 2026-12-13** — **The character panel** (the commit that closes Stage 5's slice CL (`docs/PolishedWorld_Character_Panel_Decomposition.md` Rev 16, CL-T12b; merged as `bf8c278`, PR #44, tagged `alpha-20261213`)). New **§37: The character panel**, in §36's form — the merge's count and the suite at work in a worktree of the merge, its log through `tee` (2404.2 s), the merge's tree read in a throwaway clone where the work machine's shell has no `merge-tree --write-tree`, and the suite not run again; the count a component at a time (counted for this section with `CountRunner` in a detached worktree of each component's last commit, in Adam's terminal); Node at the base and at the merge; the mutant specs, committed this time; what the tests pin — the push census's relay and its four new doors, the two pushes one function makes, the fight's doors and the hook a creature answers with nothing, the template's and the theme's tests of the panel; and the browser protocol as CL-T11a ran it — the body the panel shows, a listener registered once, each line tried first, a bandage that pushes twice, a point at the second tick and a death as a reading. Dated notes at §22.1 (Node's count), at §27.2 (*each door's caller pushes*) and at §32.2 (*the censuses HL changed*), each said untrue by CL-T1 (Character Panel Decomposition Rev 2). What was there already is pointed at, not repeated. The facts are the CL slice's, sent here at CL-T12b.
> **Rev 38 · 2026-12-12** — **Projectiles** (the commit that closes Stage 5's slice PJ (`docs/PolishedWorld_Projectiles_Decomposition.md` Rev 32; merged as `909de70`, PR #43, tagged `alpha-20261212`)). New **§36: Projectiles**, in §35's form — the merge's count and the suite at work (2299.6 s), the merge's tree compared before the PR and the suite not run again, the count a component at a time (counted for this section with `CountRunner` at each component's last commit, no *Shipped* line having written it), the ring and the mutants as PJ wrote them, a census's planted line in a temporary copy, the server's load order for `help` in a fresh interpreter, and a probe that sets back what it taught; what the tests pin — the report's two new pins, the censuses PJ left as they were (twelve improvement sites, the roll sites); and the `py` protocol as PJ-T26a ran it — a line that imports the branch's module falls before the server stands on the branch, a line tried in `py`'s own form and through `CmdPy` with a third character, a new wolf by the game's own road, and the fixtures the suite wrote into the work log, with a dated note at §18.1. What was there already is pointed at, not repeated: `tblib` and `subTest` (§28.1, §32.1, §35.1), the count from the runner (§27.1), `py`'s locals and the walrus (§2–§3). The facts are the PJ slice's candidates sent here at PJ-T27b (Lessons Rev 32 lists them).
> **Rev 37 · 2026-12-08** — **Dangerous rooms** (the commit that closes Stage 5's slice DR (`docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` Rev 31; merged as `aad164a`, PR #42, tagged `alpha-20261208`)). New **§35: Dangerous rooms**, in §33's and §34's form — the merge's count and the suite at work (2006.8 s, and 1956.9 s after DR-T26b), the count a component at a time, the ring as DR wrote it, a rule in the *Shipped* line, and the sandbox's habits DR met (two runs in two copies, *(as expected)*, a TOML string in `'''`, a fresh database beside the work one); what the tests pin — the turn's delays and dice patched, the logger patch that counts every module, the census DR added and the censuses it changed (twelve improvement sites, the activity log's kinds), the test database's `DEFAULT_HOME`, `autocreate` and `call`'s `msg`; and the `py` protocol as DR-T26 ran it — the work database, two characters and one writer of `py`, the meters filled and the bodies read first, a kit by `spawn`, a wolf brought low without its table, `chr(59)` for a `;`, `stopall()` and `enterContext` in a one-off test, the echo it counts, and the server log in UTC. The facts are the DR slice's candidates sent here at DR-T27b (Lessons Rev 23–27 list them).
> **Rev 36 · 2026-12-04** — **Coin on the body** (the commit that closes Stage 5's slice DL (`docs/PolishedWorld_Coin_Decomposition.md` Rev 9; merged as `8a00fdd`, PR #41, tagged `alpha-20261204-2`)). New **§34: Coin on the body** — the merge's count and the suite at work (1680 s), the count a task at a time, the ring as DL ran it, and the two treasury tests the work machine's own setting failed, with why the test run reads `secret_settings.py`; what the tests pin — the census of `CurrencyHandler(` by the syntax tree, the transfer before the line by a spy, a pile counted as a holder, the taking through the game's `CmdGet`, and a `home` that only the test database keeps; and the `py` protocol as DL-T6 ran it — one character runs every line and another dies by `at_character_death()`, coin minted with `admin_correction`, expiry forced by `death_time`, `help death` after a reload as the receipt that the server read the new code, and a sum predicted from the wallet as it is. §18 gains a dated note: the fixtures wrote to the real log again at DL-T6, and the nine classes that do so are named. The superuser's pass is §11j's and only pointed at. The facts are the DL slice's candidates sent here at DL-T7b (Lessons Rev 22 lists them).
> **Rev 35 · 2026-12-04** — **Close combat** (the commit that closes Stage 5's slice ML (`docs/PolishedWorld_Close_Combat_Decomposition.md` Rev 31; merged as `bdf70be`, PR #40, tagged `alpha-20261204`)). New **§33: Close combat** — the merge's count and the whole suite at work (1608 s), against the sandbox's two halves; the count a component at a time; the ring as ML chose it, a reason per module; the harness's habits that ML met (a name counted once, *(as expected)* as an overlap, a stopped run that leaves its mutant, `modules` required, a spec per call); what the tests pin — the patched `delay` and dice, the clock at `world.melee._now`, the census module ML added and the censuses it changed (`ROLL_SITES` three, eleven improvement sites, `TestPvpCensus`); and the `py` protocols — the test rabbit with Evade 0, an exchange for another body, the target read once into `ndb`, act and read on one line, the fatigue meters filled before a measurement. §32.3 gains a dated note: the improvement is written on `current`, not `base` (`typeclasses/characters.py:1447`), seen on a screenshot at ML-T3. The facts are the ML slice's candidates sent here at ML-T27b (Lessons Rev 20 lists them).
> **Rev 34 · 2026-11-29** — **Healing** (the commit that closes Stage 5's slice HL (`docs/PolishedWorld_Healing_Decomposition.md` Rev 4; merged as `d70b3b9`, PR #39, tagged `alpha-20261129`)). New **§32: Healing** — the merge's counts and the count a task at a time; the whole suite at every task, where GR, CE and HV ran it at none; the harness never interrupted, `--parallel 1` for a failing subTest, and an older spec's `old` holding the code it spans; the clock patched at the module's one reader; debts written by name with a twin; the censuses HL changed, `TestSiteCensus` at nineteen counted from its table; the fixture's placeholders; the healer's session; what a mock shows; and the `py` protocols' form, numbers and state. §27.2's clock names `_now` in place of the module's `time`.
> **Rev 33 · 2026-11-27** — **Haven** (the commit that closes Stage 5's slice HV (`docs/PolishedWorld_Haven_Decomposition.md` Rev 9; merged as `0f25d51`, PR #38, tagged `alpha-20261127`)). New **§31: Haven** — the merge suite and its count from the runner, verbatim; the whole suite missed at every component boundary, the third slice in a row, and run in the sandbox first; a run past a foreground call waited for in the reply that starts it; the harness's count by method name and an `old` in a TOML literal string; what the tests pin (the census of the flag in two forms and its fixtures, the census of `PVP_ENABLED`, `char2` as a statue and the mixin that wakes it, a player known by the class's path, the body through the command, today's death line by hand, `hunt`'s order, red against a stub); the `py` protocols (a room made for the check, a command run inside the line, `@set`'s string, a method that is no property, an object chosen by its clock, a lock probed without `Developer`). §27.1 gains a dated note: `nohup` does not keep a run alive past the reply.
> **Rev 32 · 2026-11-26** — **Creatures** (the commit that closes Stage 5's slice CE (`docs/PolishedWorld_Creatures_Decomposition.md` Rev 9; merged as `02238ac`, PR #37, tagged `alpha-20261126`)). New **§30: Creatures** — the merge suite and its count from the runner, verbatim; the whole suite missed at every component boundary, the second slice in a row, and run in the sandbox first; the neighbour ring built from what the new code calls; a mutant's strings counted in every spec before the harness; what the tests pin (the census of CON, the base `_AtZero` that is not nested and the values it patches, `EvenniaTest` for an object, `look` below its first line, the roll census and one Resilience call for three uses, `FALL_ROOM`'s two homes); and the `py` protocols — one whole line per check, a die patched and released on the line, a short state printed by the line that causes it, the whole database read first, and the two rooms that spawn. §13's policy line gains a pointer to §30.1.
> **Rev 31 · 2026-11-25** — **Gear** (the commit that closes Stage 5's slice GR (`docs/PolishedWorld_Gear_Decomposition.md` Rev 8; merged as `e6c9e2b`, PR #36, tagged `alpha-20261125`)). New **§29: Gear** — the merge suite and its count from the runner, and the component boundaries at which the policy's whole-suite run was and was not taken (§13's policy unchanged); two rules found in the slice, a boundary moved by one tried in both directions and a number that pins a register searched before the register grows; what the eight modules pin (the census that reads only from row to prototype, the lines typed by hand, `db.hands` read and not hooked); and the `py` protocols — items made with `spawn`, a body and a ledger read before anything is predicted of them, a tired body rested, an arm made useless and cleaned, a forgotten password set with `userpassword`, a whole kit and the 20 ENC. §11b gains a pointer to §29.1.
> **Rev 30 · 2026-11-24** — **Hero Points** (the commit that closes Stage 5's slice HE (`docs/PolishedWorld_Hero_Points_Decomposition.md` Rev 3; merged as `3dc009d`, PR #35, tagged `alpha-20261124-2`)). New **§28: Hero Points** — the merge suite and its count from the runner; `tblib` and `subTest` in a parallel run; the mutation harness `tools/mutate.py` and its TOML specs, a string that comes to match twice, and HE-T5's P1, skipped since HE-T6; what the tests pin (the wound bases with *Glancing Blow* off and `_Glancing` without the net, a missing Attribute as two, the census `TestHeroCensus` and what it cannot read, the cap read in `get_help`); and the `py` protocols — `het6` made with `Account.create`, a reused body read before it is cleaned, the body's numbers first, and a write, an act and a read around the tick on one line.
> **Rev 29 · 2026-11-24** — **wounds** (the commit that closes Stage 5's slice WN (`docs/PolishedWorld_Wounds_Decomposition.md` Rev 5; merged as `c3df740`, PR #34, tagged `alpha-20261124`)). New **§27: Wounds** — the merge suite and a count from the test runner itself, the module set and the symbol search, the sandbox's background run and the mutation harness; what the tests pin (the two bodies, the dice, the patched clock and alarms fired by hand, the census of the wound Attributes and doors, a player gone as `char2`); and the `py` protocols that maim and kill, with their numbers read from the hurt body and their clean-up by removing Attributes.
> **Rev 28 · 2026-11-16** — **the skill-check forms** (the commit that closes Stage 5's slice SC (`docs/PolishedWorld_Skill_Check_Forms_Decomposition.md` Rev 2; merged as `d3d7ae1`, PR #32, not tagged)). New **§26: The skill-check forms** — the merge suite and why a static count of `def test_` is 21 short, the neighbours of a change to `world/skillcheck.py`, what the tests pin (dice and a coin pinned in rolling order with `call_count` read after, a made roll built by `skill_check`, the census of public forms, the hunt's outcome read in the world), and a protocol that pins the die: one `py` line with a `with` statement, not `py/edit`.
> **Rev 27 · 2026-11-16** — **Names** (Combat Decomposition NM-T19; merged as `c4ac47a`, PR #31, tagged `alpha-20261116`). New **§25: Names** — the merge suite with Node, the neighbours of a change that names someone, what the tests pin (a Builder's search falls back to the key, `EvenniaCommandTest.call` gives every command a Developer's account, `location.msg_contents` for a room line, the fixture's descriptions, the memo, a stripped fixture), and how a protocol targets and reads a stranger (by dbref; read on a player; three readers; facts first). §22.3 gains the receipt for a tab open across a deploy: the old `pw_room.js` writes *[object Object]* until the shell's `evennia reload` and a hard reload.
> **Rev 26 · 2026-11-15** — **the multimatch form is `N-name`** (Names NM-T1, NM9; on `feature/names`). §12's numbered-alias rule and the two craft steps that type it (§11's receipt block, §17's protocol) now read `1-fiber`, `1-rabbit`. §11's account of the Rev 5 run keeps `fiber-1`: it quotes what the protocol said then. The suffix form finds nothing after NM-T1, so any protocol written before it that types `name-N` is stale.
> **Rev 25 · 2026-11-14** — **arrival** (Arrival decomposition AV-T4; merged as `185a47a`, PR #30, tagged `alpha-20261114-2`). New **§24: arrival** — the neighbours each task ran and the census row AV-T1 added, a seeded database in a menu test and the shipped closing `look` through `_MenuFixture.on_exit`, the two-client protocol for AV-T2 as run (with `arrivaltest3`, and why), AV-T3's in-game check in the room where the dev Treasury stands, and the merge suite with `"#10"` stashed.
> **Rev 24 · 2026-11-14** — **the survival loop** (survival loop decomposition S4.2; merged as `98fa60e`, PR #29, tagged `alpha-20261114`). New **§23: the survival loop** — the three census tests in every neighbour run, the command with its runner written out, what the tests pin (the new modules, the readers on old `descs`, pinned rolls, the clock), how a protocol is built for this loop (a start where the opposite would show, a fill with a margin, a tick after a reload, its own starting state, every value it claims printed, staff logged out), and §23.3, the protocols as run, S1.1–S3.5 and S4.1. The suite is 1607 at the merge; Node 142 and the art tools' 46 are unchanged.
> **Rev 23 · 2026-11-12** — **the webclient visual pass** (visual decomposition V5.2; merged as `ea41a0f`, PR #28, tagged `alpha-20261112`). §21.1 gives the pipeline's count after the pass (46); new **§21.4 *Receiving a picture or icon family***, as run at V3.1–V3.4 and V2.2.1 (hash, `validate` in the repo, master byte for byte, `rm` and `clean` the whole family, the family test red before green, approval in the client); §22.1 gives the Node count (142); new **§22.5 *The visual pass's tests and the static render*** and **§22.6 *its protocols, as run***.
> **Rev 22 · 2026-11-11** — **the webclient (webclient decomposition W8.2; merged as `399e306`, tagged `alpha-20261111`).** **New §22: the webclient** — running the Node tests (`node --test tests/js/*.js`, 122 in nine files) and how they load browser files (`module.exports` for `pw_state`, otherwise a `vm` context, several files in page order); the four fakes (markup sinks that throw, `pw_state`, `window` with `matchMedia` and `localStorage`, a page with focus and key counters); registration tested by its call form; the parity table both layers read; on the Python side `ReactorMixin`, the push census, phantom values for a shared helper, the second-session test with its receipt, and the red receipt against a no-op renderer; how a browser protocol is run (two browsers, the `server/.static` receipt, one-value console receipts, `innerWidth`, `reboot` for a disconnect, the storage trap, the screen-reader control page); and an index of the protocols as run, W3.1–W8.1.
> **Rev 21 · 2026-11-06** — **the asset pipeline (Webclient decomposition W2.1–W2.4; merged as `37844da`).** **New §21: the asset pipeline** — running its tests outside `evennia test`, the three publishing commands and the shell `evennia reload` the browser check needs, what the tests read (the contrast formula pinned by the palette's own figures, three edge-rule fixtures that each reach one case, a mutation that survived on a fixture gap), and how a master from ChatGPT is received. **§13** gains one rule: read the parallel runner's result with `grep`, never `tail` — its teardown lines come after the result, one per worker.
> **Rev 20 · 2026-11-05** — **the dev board (BACKLOG Rev 66; merged as `fbbe222`).** **New §20: the dev board** — how the view's tests reach the file (a patched module global, read per request), the shipped-file test that catches a heading typo, a mutation that survived on a fixture gap rather than dead code, and the protocol as run on the work machine, with what each step proved and what it did not.
> **Rev 19 · 2026-11-05** — **the `ingame_reports` findings (BACKLOG Rev 65; merged as `588bc69`).** **New §19: in-game reports** — what the tests read through (the real cmdhandler, the reader's own lock check and the staff menu's node; EvenniaTest's `setUp` logs in, so `at_post_login` runs in every test), the three-client protocol as run, with the three menu predictions that missed and why, and how to read the menu (a cached list, `manage reports` is the player type, the menu creates hubs and the export does not). **§13** gains one rule: a GitHub Desktop step can stash the local `TREASURY_DBREF` line, which turns the suite green for the wrong reason — read `git --no-pager stash list` and the settings diff before judging a full run.
> **Rev 18 · 2026-11-04** — **the launch-minimum findings (decomposition Rev 3; merged as `df0dc4e`, tagged `alpha-20261104`).** **New §18: the launch minimum** — how to read the activity log in a protocol (the file, never `evennia test` alongside, before-and-after readings, the line shapes per kind), and the protocols as run: L2.2b's circulation sites, L2.3's report, L3.1's worn clothing (the stacks, not the sum; a statue as receiver), L3.2's `recipes` split, L3.3's scroll seed (the seed tag first; three runs around a `learn`; `reseed_scroll` twice), L4.1's three-client run (A–E, the throttle rule; outputs in the runbook), L4.2's connection screen and help, and L4.1b's filter. Steps not run in game name the unit tests that carry them.
> **Rev 17 · 2026-11-01** — **the trivial-work findings (decomposition Rev 2; merged as `d5450ad`).** **New §17: trivial work** — the in-game protocols of T2.1 (craft), T2.2 (disassemble) and T3.1 (`recipes` and help), written from the protocols as run at home, with `;`-chained lines split one statement per `@py` line (§2) and every cleanup written as one line per starting state (lesson 190, which recurred in T2.2's protocol); the `mod` technique for a near-certain roll without moving a `.current` gate; and the three-receipt pattern. Two steps of the decomposition's protocol shape were not run in game; §17 names the unit tests that carry them. Nothing else changes.
> **Rev 16 · 2026-10-31** — **the per-recipe mastery findings (decomposition Rev 2; merged as `abe9e6b`).** **New §16: per-recipe mastery** — the in-game protocol (the count, `recipes`, `recipes <discipline>`, `recipes <name>`, the teach threshold, and a cleanup written as one line per answer, lesson 190), run in the sandbox before it was written down, and M5.1's in-game check of `skill_check` over 10 000 rolls. **§11f** gains three: teach and accept in a unit test need `has_account` patched with a `PropertyMock` (Evennia Ref §11 has the cause); a craft driven as `char2` never rolls (unexplained, filed in BACKLOG); and a counting wrapper that finds every test reaching a shared primitive (13 candidate modules where greps found 8). **§13** gains how to count the suite without running it, and the run that closed the feature: 971 in 43 modules, OK.
> **Rev 15 · 2026-10-30** — **the weight feature's findings (decomposition Rev 11; merged as `7230823`), filed where they apply.** **New §15: weight and encumbrance** — the first check when `get` refuses (closes the decomposition's OQ4), the five silent paths, the five places a new object may land on the floor and the line order there, the builder rule for a missing `enc`, and the in-game protocol, run in the sandbox as a plain character and as a superuser before it was written down. **§13** gains the test policy (Adam, 2026-10-30): a task is received with a targeted run, the whole suite runs once per feature before its merge; and the parallel runner, `ForkTestRunner` with `--parallel auto`, and why `auto` must be written. **§3:** a lambda cannot see a name bound earlier on the same line. **§4:** the weight surface as one tuple, and a recipe's `msg` that is a tuple. **§7:** a protocol line runs as written, and what must survive a reload lives in `db`. **§11:** a craft's receipt is its result line. **§11b:** a mutation that restores the old line can survive once the work has moved. **§11f:** `self.call` returns every line, and a probe's `inspect.stack` attribution lands on a mixin's file. **§11j:** a superuser test calls `cache_lock_bypass`.
> **Rev 14 · 2026-10-29** — **Character creation's findings (decomposition Rev 2), filed where they apply.** **New §11l: a predicted value carries its type** — `30.0 == 30` and `"28/28" in "28/28.0"` both pass, so a protocol writes the repr it expects and a render assertion is anchored against a decimal tail. **§7** gains the builder escape from a persistent menu (from another character — the menu shadows `py`) and the step-0 probe that keeps placeholders out of command cells. **§11b** gains three mutation rules: probe between a table's keys, make every fixture value differ from its default, and test a guard where the stamp's writer lives. **§11c** gains four prose-loop rules: grep before counting existing tests as coverage, grep before locking "one home", spike a framework claim before locking it, and check every player-facing sentence against the code. **§11f**: the fixture puppets `char1` in every setUp, the `repuppet()` helper, and how to drive an EvMenu in a unit test. **§11h**: a reload does not call `at_post_puppet`, and a persistent menu eats the first line after it. **§12**: 6.1.0's login dialog, the unknown-command line, and `execute_cmd`'s Deferred. **§14**: the second `git am`'s first line is predictable, `--abort` needs the identity flags too, `diff --check` before `format-patch`, and bash-only syntax inside `bash -c`.
> **Rev 13 · 2026-10-20** — **Three findings from `feature/harvest-guard` (BACKLOG Rev 47).** **New §11k: a negative case proves its own type.** The protocol's "the fix does not over-reach" step was written against an object called `freshcorpse` on the strength of its name; it was a `PlayerCorpse`, and only the typeclass printed in step 0 showed it. **§13 gains:** the verdict of a piped suite run is read with `grep`, not `tail`, because the launcher's stdout is block-buffered and lands after unittest's stderr summary. **§14 gains:** the tree receipt is `git rev-parse HEAD^{tree}`, which worked in a terminal where `git log --format` printed nothing.
> **Rev 12 · 2026-10-19** — **Five findings from `feature/death-contract` (BACKLOG Rev 46).** **New §11j: a superuser walks through every lock.** Evennia's lock bypass made the developer's own character useless as the looter in the first time-conditioned lock's protocol; the protocol uses a plain account and moves `owner` between characters instead, and the unit tests assert the bypass is off before they assert a refusal. **§11b gains a fifth harness rule:** read *which* tests fell — a mutant that broke the module's syntax "died" by failing every test that imports it, which is a dead harness and not a killed mutant. **§13 names one known line of noise** (`Overwriting existing registered function stopWordFilter`, from `lunr` on the first help search). **§14 gains two delivery traps:** a patch glob that matches two files applies both, and a failed command in a `git stash && … && git stash pop` chain leaves the stash on the stack.
> **Rev 11 · 2026-10-19** — **Two new sections from the `feature/sweeper` in-game protocol (BACKLOG Rev 45).** **§11h: a unit suite cannot see a reload.** The sweeper's `TICKER_HANDLER` timer passed every unit test, including its registration and cleanup tests, and was gone after the first `reload`, because this project's startup code overwrites ticker storage before Evennia restores it. Persistence is a property of a server restart, so it is receipted in-game or not at all. **§11i: one sample of a periodic process cannot tell zero cycles from two.** A two-room patrol sampled once after "70–100 s" read *unchanged*, which fits both *never ticked* and *ticked twice*; the fix is timestamped polling that sees the change happen.
> **Rev 10 · 2026-10-18** — **New §11g: a final-state assertion cannot see a transient side effect.** From the `feature/janitor` mutation run (BACKLOG Rev 44): the mutant that restored the original bug's order — delete the corpse, *then* its contents — survived every test, because the database ended up clean either way. The teleport had still happened, and announced itself in the item's home. The test that kills it listens for that announcement.
> **Rev 9 · 2026-10-17** — **Epic A's fifteen candidates, filed in two groups, and one idiom Epic A made false.** Twelve candidates sat in the Timed Actions decomposition's §8 and three came from the session that wrote the D3 help-text commit; the decomp closes with this commit, so they land here or nowhere. **Writing tests and protocols.** New **§11f**: a spy that records what was said *during* the call under test (death sends lines of its own), patching a name where the code looks it up, a method spy that misses class-body aliases, and the single-value test that cannot tell a read from a hard-coded copy. **§11a** gains the `@py`-lowered gauge whose ticker line is the protocol's own echo. **§7** gains where `spawn` puts things. **§11b** gains two harness rules: a mutator applies all of its replacements or none, and a harness that finds no `Ran` line has not read a result — Django's runner writes it on stderr. New **§13**, what a suite run proves: an interrupted run counts for nothing, expected failures depend on the working tree's configuration and are checked by name, and `evennia test -v 2` runs no tests. **Delivering.** New **§14**: `git apply -R --check` locates hunks and proves nothing; a simulation reads its blocks out of the delivered file, where "exactly one match" is a substring count, so an ERSÄTT block that is a prefix of its MED block matches the already-patched file too; receipts quoted in prose are copied after the last regeneration. **The false idiom:** §7's *"deterministic cooldown abort"* stamped `craft:<name>`, a key `craft` has not read since TA2.2. It is struck through rather than deleted, and replaced with the way to make `craft` refuse now.
> **Rev 8 · 2026-10-08** — **Four findings from Epic A TA1.2, and three of them are Rev 5–7's failure in new clothes: an observation that cannot tell the code working apart from the code not running.** New **§1b**: in `@py`, `self` *is* the caller — the character — not a Command, so `self.caller` raises `AttributeError`. §1 already said `self` is injected; it never said what it is, and a protocol written by someone thinking in `Command.func()` reached for `self.caller` in two steps, one of which had to run inside a 20-second chore window. New **§11d**: `move_to(quiet=True)` silences the *room's* announcements but not the mover's arrival `look`, so "nothing was said during the move" cannot be asserted through it — and the tempting repair, "nothing *interrupt-shaped* was said", passes against a hook that never ran. Call the hook directly; its return value is the receipt. New **§11e**: an absence after a *timer* ("the stale callback paid nothing") reads the same at second 5 as at second 60, so the step needs a stated wall-clock margin or a receipt that cannot predate the timer; and wall-clock numbers in a protocol's expected outcome are read from source — the TA1.2 protocol said a chore's cooldown was five minutes, and `TEMPLE_TASKS` says 3600 seconds. **§11b** gains the harness trap: a mutation loop that restores with `git checkout -- <file>` restores to `HEAD`, which before the commit is the code *without* the change, so every mutant runs against the old code — and a mutator whose "exactly one match" assertion is swallowed by the shell loop lets a mutant that never applied run as a no-op. The tell is distinct mutants producing **identical** failure lists.
> **Rev 7 · 2026-08-24** — **Three verified findings from the Stage 4.5 D.2 run, and all three are ways a diagnostic can report success while proving nothing.** §1 gains the **exec-mode silence trap**: `py` compiles in `eval` mode and falls back to `exec` the moment the line contains a *statement* — an import, an assignment — and in `exec` mode `eval()` returns `None`, which `py` discards. So `@py from x import y; str(y())` prints **nothing**, and four steps of a protocol read as failures when the code had run correctly. Push the value with `self.msg(str(...))`. New **§11c** covers the prose-verification loop and two ways it lies: unquoted `--include=*.py` under **zsh** triggers `NOMATCH`, which aborts `grep` before it searches while the loop still prints its all-clear (bash passes the unmatched glob through, so the same line behaves differently in the two shells); and a *line*-based loop can never reach silence against a correctly superseded claim, because the superseding convention requires the retired text to stay in the file. The loop has to read a **block**. Also records the rule that makes the loop trustworthy at all: run it once *before* the fix, and confirm it produces hits — otherwise its later silence cannot be told apart from it never having searched.
> **Rev 6 · 2026-08-15** — **§11 gains two more cases from the Stage 4.5 Component D.1 run, and one of them is the protocol attacking itself.** Rev 5 established that a step expecting an absence needs a receipt that the code ran. D.1 found the mirror image: a step that *writes past a single-writer* manufactures a state production code never promised to handle, and then the prose describing that code reads as a bug report. The protocol told the tester to set `.current` by hand; a later tick moved the skill 40 points at once; the docstring saying "at most ONE point" was the fourth false claim of the epic. **State-mutating cleanup steps must run before the out-of-band writes, not after** — and any protocol step that bypasses a documented writer must say which invariant it is suspending. §11 also records the unit-test twin found by mutation: a guard that looks redundant because a second guard covers every input the tests happen to try (`int(inf * 160)` raises `OverflowError`; nothing else in the class reaches it), and the emptiness-receipt idiom catching a collection comprehension that walked the wrong shape and would otherwise have passed green on an empty set.
> **Rev 5 · 2026-08-13** — **Two new sections, from the Stage 4.5 Component C protocol run.** §11 records the run's most expensive mistake, which was not a bug in the code: a step whose expected outcome was *the level did not change* passed while the code under test was never reached, because the craft it used failed and the success-only gate returned first. Nothing happening and the guard working look identical from outside, so a step expecting an absence must carry an independent receipt that the code ran — and both receipts were available here and neither was demanded. It is the in-game twin of the unit-test trap in the same component (a write-guard cannot be tested by asserting the value afterwards, only by observing the write), and the same question finds both: *what else could produce this observation?* §12 records two argument-shape traps that surface as object-search failures rather than usage errors — `harvest <part> from <corpse>` and multimatch numbering (`rabbit-1`).
> **Rev 4 · 2026-08-03** — **§3's no-comprehensions rule was wrong and is corrected by measurement.** List, set and dict comprehensions *do* see `py`'s eval locals (PEP 709 inlining, Python 3.12+); generator expressions and lambdas do not. Verified on 3.12 and 3.14 during Stage 4.5 A.1. §3 now leads with the cause -- `eval(code, {}, available_vars)` leaves globals empty, so nested function scopes cannot reach the caller's locals -- because the cause is version-independent and the table is not. Adds three diagnostics that actually discriminate, and a warning about the shape of diagnostic that does not: a lambda referencing only its own parameter passes on every version and proves nothing. Adds the argument-passing idiom for verifying a pure module inside the running server, and notes what `evennia shell` cannot prove.
> **Rev 3 · 2026-07-26** — Three additions from Stage 3 Components G–H. §1 corrected: `evennia shell` has **no** `me`/`self`/`here` at all (pure-function use only), and the interactive `py` console **drops pasted lines** from a MUD client, so the rule of thumb now favours atomic one-shot `@py` over the console — the previous advice pointed straight at the trap. §7 hand-stamp harness extended to knowledge carriers and to `ndb` state (`nattributes.add`), which is what made H.1's regression tests deterministic. §10 gained the how of two-party testing: a consent handshake needs two *sessions*, and `@ipuppet` cannot provide them.
> **Rev 2 · 2026-07-13** — Added the lambda-scope `me` gotcha (§3) and a manual-stamp harness note for cooldown isolation (§7), both from Stage 3 Component E.2 disassemble testing.
> **Rev 1 · 2026-07-12** — First committed version. Consolidates the hard-won in-game `@py` testing conventions accumulated through Stage 2–3: one-shot vs interactive console, the `;` client-split gotcha + list-literal idiom, the no-comprehensions rule, reload vs live-data semantics, raw-colour inspection, state-reset idioms, and the `py_compile` fallback diagnostic. Supersedes the informal project-knowledge quick-ref for testing workflow; domain quick-ref tables (calendar/currency/survival) stay in their own docs.
> **Canonical:** `docs/PolishedWorld_Testing_Reference.md` @ G0dlet/PolishedWorld — git wins. If this project-knowledge copy's Rev is lower than the repo's, it's stale — re-upload from the repo.

## Purpose

How to test PolishedWorld systems **in-game** with `@py`, and the environment-specific traps that repeatedly cost time. Read this before writing test lines for any component.

## 1. The `@py` execution model

Two modes, different rules:

- **One-shot `@py <code>`** — a single game command; `py` execs/evals the whole line and returns once. **Namespace does NOT persist** between separate `@py` calls, so any import must be used on the *same* line/expression. `me`, `self`, `here` are injected fresh every call, so they're always available.
- **Interactive console** (`py` with no args → `>>>` prompt; `quit()` to exit) — a real `code.InteractiveConsole`. Namespace persists across lines; `;` and multi-line statements work like normal Python. ⚠️ **But it drops lines when you paste a block from a MUD client**: the client sends the lines faster than the console consumes them, the remainder leaks to the game parser, and you get a wall of `Command '...' is not available`. Reliable only when typed line by line, or over raw telnet.
- **`evennia shell`** (a Django shell outside the game) — ⚠️ **`me`, `self` and `here` do not exist here at all**; touching one raises `NameError`. There is no player session to inject them from. Use it *only* for pure functions and statistics (`skill_check` distributions, registry inspection), never for anything that needs a character. It has its own paste trap — see Evennia Reference §11.16.

### ⚠️ 1a. The exec-mode silence trap — a statement on the line means **no output**

`py` compiles your input in `eval` mode first and falls back to `exec` only if that
fails (`evennia/commands/default/system.py`):

```python
try:
    pycode_compiled = compile(pycode, "", mode)      # mode = "eval"
except Exception:
    mode = "exec"
    pycode_compiled = compile(pycode, "", mode)
...
ret = eval(pycode_compiled, {}, available_vars)
if ret is None:
    return
```

An `import`, an assignment, or anything else that is a **statement** forces `exec`
mode — and in `exec` mode `eval()` returns `None`, which the guard above discards.
**Nothing is echoed.** A *pure expression* echoes; anything else is silent:

    @py str(self.skills.craft.max)                              -> 100
    @py self.skills.craft.current = 100                         -> (silence, but it ran)
    @py from world.progression import xp_threshold as t; str(t(100))   -> (silence)
    @py from world.progression import xp_threshold as t; self.msg(str(t(100)))   -> 5274

⚠️ **This produces false negatives, not visible errors.** In the D.2 protocol four
steps were read as failures — including two that were checking whether a *band of
new arithmetic worked at all* — when the code had run correctly and only the echo
was missing. **Any `@py` step that contains a statement must push its own output
with `self.msg(str(...))`.** §4's wrap-before-`msg()` rule and this one compose:
the value needs both the `msg()` and the `str()`.

Two consequences worth internalising:

- A statement-bearing `@py` that "does nothing" may have done everything.
  Conversely, a silent line is **not** evidence of failure.
- Statements on one line execute **sequentially**, so a line that raises partway
  through has already applied its earlier statements. In the D.2 run
  `@py self.skills.craft.current = 40; self.skill_xp.add("craft", xp_threshold(40) - ...)`
  raised `NameError` on the un-imported `xp_threshold` **after** the assignment
  had landed, leaving the character in a state neither the tester nor the protocol
  expected. Read a mid-line traceback as "some of this took effect", never as
  "this was rejected".

Rule of thumb: prefer **atomic one-shot `@py`, one self-contained line per step** (§2's idioms make almost anything fit). Reach for the interactive console only when you must, and type rather than paste. Reach for `evennia shell` only for character-free maths.

### ⚠️ 1b. `self` in `@py` is the caller — there is no Command in scope

`py` builds its namespace from `evennia_local_vars(caller)`
(`evennia/commands/default/system.py`, pinned `v6.1.0`):

```python
return {
    "self": caller,
    "me": caller,
    "here": getattr(caller, "location", None),
    "evennia": evennia,
    "ev": evennia,
    "inherits_from": utils.inherits_from,
}
```

`self` and `me` are **the same object**: the character typing the command. The
reflex from writing `Command.func()` — where the character is `self.caller` —
fails loudly:

    @py self.msg(str(self.caller.ndb.working))   -> AttributeError: 'Character' object has no attribute 'caller'
    @py self.msg(str(self.ndb.working))          -> None

Write `self` or `me` wherever a command body would write `self.caller`. The
error is loud, so this is a *writing* trap rather than a reading one; its cost
is time. In Epic A TA1.2 the step had to run while a timed chore was still in
progress, and the chore paid out before the corrected line was typed — the
protocol had to be re-run against a different chore.

## 2. The `;` gotcha — client-side command splitting

Server `py` supports `;` to separate statements (its own help says so) and Evennia's cmdparser does **not** split on `;`. But **many MUD clients split input on `;` before sending**, so `@py a; b` arrives as two lines: `@py a`, then a bare `b` → `Command 'b' is not available`. (Verified 2026-07-12: single-statement `@py` worked; the same line with `;` failed in the client but worked via telnet.)

Portable, client-agnostic workarounds:

- **List-literal idiom** — wrap independent *expressions* (function calls) in one list, no `;`, not a comprehension:

  ```
  @py [me.tags.clear(category="known_recipe"), me.learn_recipe("Cloth")]
  ```

  Elements run left→right; the returned list is echoed harmlessly. Cannot hold statements (`import`, assignment).
- **Telnet** — connect with raw telnet instead of the client; `;`-chained `@py` then works verbatim. Best for import/assignment-heavy setups.
- **Import + assignment in one shot** (no `;`, no persistence) via `__import__`:

  ```
  @py setattr(__import__("commands.crafting_commands", fromlist=["CmdRecipes"]).CmdRecipes, "SHOW_HIDDEN_COUNT", True)
  ```

## 3. Nested scopes in one-shot `@py` — lambdas and generators cannot see `me`; comprehensions can

A bare `me`/`self`/`here` inside a **lambda body** in one-shot `@py` → `NameError:
name 'me' is not defined`. They're injected as eval **locals**, and a lambda's
free variables resolve against its `__globals__`, not the eval locals — so the
lambda can't see them. Fixes: bind the object with a walrus in a plain list
literal (everything stays top-level), e.g.
`@py me.msg(str([(o:=spawn("x")[0]).move_to(me), setattr(o.db,"k","v"), o.db.k]))`,
or pass `me` as a lambda **parameter** (`(lambda o, m: o.move_to(m))(obj, me)`).
A lambda that references only its own parameter is fine. **A name bound earlier on the same line is no better** (weight W3.1, twice): in `@py x = 5; (lambda: x)()` the assignment goes to the eval locals and the lambda reads the empty globals, so it is a `NameError` — after the statements before it have already run.

**Comprehensions are not in the same boat, and Rev 1-3's blanket rule was wrong.**
PEP 709 (Python 3.12) inlines list, set and dict comprehensions into the
enclosing scope, so they *do* see the eval locals. Generator expressions were
not inlined and still fail. Measured on 3.12 and again on 3.14 (Stage 4.5, A.1):

| Construct referencing an outer `me` / `self` | one-shot `@py` |
|---|---|
| list / set / dict comprehension | works |
| generator expression | `NameError` |
| `lambda` body | `NameError` |
| `map(lambda ...)` closing over an outer name | `NameError` |

⚠️ **A diagnostic that does not touch an outer name proves nothing.**
`@py self.msg(str([[n for n in (1,2)], list(map(lambda n: n, (1,2)))]))` returns
`[[1, 2], [1, 2]]` on every version, because neither half references anything
from the eval locals. These three do discriminate:

    @py self.msg(str([type(self).__name__ for n in (1,)]))      -> ['Character']
    @py self.msg(str((lambda n: type(self).__name__)(1)))       -> NameError
    @py self.msg(str(all(type(self).__name__ for n in (1,))))   -> NameError

**The rule worth remembering is the cause, not the table.** `py` runs
`eval(pycode_compiled, {}, available_vars)` (`evennia/commands/default/system.py`),
so *globals is an empty dict*. A nested function scope resolves free variables
against globals, never against the caller's locals. Therefore: **any name used
inside a lambda or generator expression must be passed in as an argument.** That
holds on every Python version; relying on comprehension inlining does not.

The argument-passing form generalises to verifying a whole pure module in one
line, which is how `world/progression.py` was checked inside the running server:

    @py self.msg(str((lambda m: m.xp_threshold(20))(__import__("world.progression", fromlist=["x"]))))

Note that a lambda *nested inside another lambda* is fine — it closes over the
outer lambda's parameter, which is a real closure. Only the step across the eval
boundary is broken. `evennia shell` has none of these problems, but it is a
separate process: it cannot prove that the running server can import a module or
that `@reload` picked up a settings change.

## 4. Wrap non-string returns before `msg()`

`me.msg(x)` reads a tuple as `(text, options)` and mis-renders other types. Always `str()`:

```
@py me.msg(str(sorted(me.known_recipes())))
```

**The weight surface, as one tuple** (weight W1.2): `@py self.msg(str((me.carried_enc, me.enc_limit, me.encumbrance_state)))`. `self.msg` and a tuple, because a statement on the line would silence the result (§1a); `str()`, because a bare tuple is read as `(text, options)`.

**The same reading, from the other side** (weight W5.1): a recipe's `msg` sends `(text, {"type": "crafting"})`. A test helper that collects lines takes `text[0]`; `str(text)` — what `captured_messages` does — gives the tuple's repr, and an `assertIn` on it passes on the wrong thing.

## 5. Reload semantics — module vs live data

- **`@reload` after module-level changes** (new class, new cmdset line, edited method body) — once, after applying the patch.
- **Live data needs no reload.** Tags, attributes and traits are read per-command-invocation, so after `me.learn_recipe(...)` / `me.tags.clear(...)` the *next* command reflects it immediately. No reload between a data change and re-checking.

## 6. Raw-colour inspection

Confirm a render contains only intended colour codes (no stray raw `|`) by echoing with pipes swapped:

```
@py me.msg(("  |wNeeds:|n   1x gourd, 1x twine").replace("|","!"))
```

→ `  !wNeeds:!n   1x gourd, 1x twine`. Any lone `!` that isn't a code marks a raw-pipe bug.

## 7. State-reset idioms

- Known-recipe set: `@py me.tags.clear(category="known_recipe")`
- Inventory (loop → interactive console): `for o in list(me.contents): o.delete()`
- ~~Deterministic cooldown abort: `@py me.cooldowns.add("craft:<name>", 9999)`~~ —
  **retired (Epic A TA2.2):** `craft` reads no `craft:<name>` cooldown any more, so
  the stamp changes nothing. To make `craft` refuse deterministically, occupy the
  timed-action slot first — `rest` (when tired) or `work <chore>` — and `craft`
  answers `You are already resting.` / `You are already working.`
- Cooldown **isolation** (e.g. testing a command's own cooldown gate): don't build
  the test item via a craft helper that calls `me.cooldowns.clear()` — that wipes
  the very cooldown under test. Instead spawn + hand-stamp the item
  (`spawn("cloth")[0]` → `o.db.recipe = "cloth"`) so no craft pipeline and no
  blanket `clear()` is involved. (Cost us Component E.2's Test F once.)
- **Hand-stamp knowledge carriers** the same way, bypassing `inscribe`/`scribe`
  (their material cost and cooldown are not what you're testing). The typeclass's
  `stamp()` owns identity, so one line produces a finished carrier:

```
  @py me.msg(str([(b := __import__("evennia.prototypes.spawner", fromlist=["spawn"]).spawn("book")[0]), b.stamp(["cloth", "leather"]), setattr(b, "condition", 100), b.move_to(me.search("Bob"), quiet=True), b.key]))
```

  `Book.stamp(list)` sets `db.recipes` + a real stored `key`; `Scroll.stamp(name)`
  takes a single string. Set `condition` directly (raw-int `AttributeProperty`,
  not a trait).
- **Hand-stamp `ndb` state** with `nattributes.add` — what `obj.ndb.x = y` is sugar
  for. Invaluable for anything with a wall-clock expiry: stamping the state
  directly removes both the timeout race and the sending command's cooldown from
  the test.

```
  @py str(me.search("Bob").nattributes.add("pending_teach", (me, "cloth", 9999999999)))
```

  Remove with `.nattributes.remove("pending_teach")`. Note `ndb` does **not**
  survive `@reload` — usually the point, but it means a reload mid-test silently
  clears what you stamped.
- Retrieve a tagged test object between calls: `search_tag(key)[0]`
- **`spawn` puts test material in the room, not in your hands.** The `spawn`
  command places the object at your location unless the prototype names one (none
  in `world/prototypes.py` does), so a step that spawns an ingredient and then
  crafts finds nothing to craft with. Pick it up first: `CmdGet` takes a count,
  `get 3 <name>`.
- **No placeholder in a command cell.** A `<dbref>` or `<name>` in a protocol line is a step the reader must edit, and the edit is where it goes wrong. Step 0 finds or creates the fixture and keeps it on the caller; later lines read it:

  ```
  @py self.ndb.probe = self.search("Tessa", global_search=True); self.msg(str((self.ndb.probe, self.ndb.probe.typeclass_path)))
  ```

  `ndb` dies with `@reload`, so a protocol that reloads re-runs step 0 after it.
- **A protocol line runs as written** (weight W3.2). A placeholder left in a line — `F` for a number to fill in — is a `NameError` *after* the statements before it have run, so the line half-happened. Write the value. A value that must survive a reload is kept in `db`, never `ndb`.
- **Releasing a character from a persistent menu (the builder escape).** A character inside an EvMenu cannot run `py` — the menu's cmdset shadows it (Evennia Ref §15.2). Run this from *another* character, over telnet because of the `;` (§2), with the stuck character's name:

  ```
  py from evennia.utils.evmenu import EvMenuCmdSet; c = self.search("Tessa", global_search=True); c.cmdset.remove(EvMenuCmdSet); c.attributes.remove("_menutree_saved"); c.attributes.remove("_menutree_saved_startnode"); c.ndb._evmenu = None; self.msg(str((c.cmdset.has(EvMenuCmdSet), c.attributes.has("_menutree_saved"))))
  ```

  Expected `(False, [])` — `attributes.has()` returns an empty list, not `False`. `db.chargen_complete` stays `False`, so the next puppet starts a fresh menu, which is what a test character wants. Verified in a unit spike (character creation CC3.2, S5: `before (True, True) after (False, False)`, the other character untouched); not yet run in game.

## 8. Diagnostic — silent `DefaultObject` fallback

When a typeclass mysteriously loads as `DefaultObject`, suspect a **syntax error in that file first** (Evennia swallows it and falls back). Verify from the shell:

```
python -m py_compile path/to/file.py
```

## 9. Evennia colour parser

`|_` = space, `|/` = line break, `|-` = tab, `||` = literal pipe. Never put a raw `|` in ASCII art / columns — use `!` or `║`. Codes like `|x…|n` (grey) are fine. In command `msg()` output, literal `\n` and literal spaces work (see any `Cmd*` in `commands/character_commands.py`); the `|_`/`|/` forms matter for stored strings (prototypes, attributes).

## 10. Multiplayer note

Read-only commands (e.g. `recipes`) touch no shared state on the single-threaded reactor → no race. For write paths always test: two players same command/same tick, act-on-object-in-use, disconnect mid-action, object deleted mid-use, 10+ in a room.

**Two-party tests need two sessions.** ⚠️ `@ipuppet` *switches* your session to the other character, so it cannot give you both parties at once — you cannot watch an offer arrive, walk the offerer out of the room, and then answer as the recipient. Open a second client (raw telnet is fine) on a second account and puppet the other character there. This also exercises a guard you would otherwise never hit: commands that require a *played* target read `target.has_account`, which is truthy only while a session is connected, so an unpuppeted body is correctly refused.

**Backstop coverage.** Any two-step handshake (offer → accept) must be tested against the world moving in between: offerer leaves the room, offerer logs out, the offer expires, the offer is answered twice. Validating only at offer time is the barter `finish()` bug (Evennia Reference §7.5, `world/barter.py`).

## 11. ⚠️ A step that expects "nothing changed" must prove the code ran

The most expensive kind of false pass: a test step whose expected observation is
an *absence*, satisfied because the code under test was never reached.

Stage 4.5 C.1 shipped a guard that stops a hand-raised skill level from being
written back down. The protocol step read:

```
@py str(self.skills.craft.__setattr__("current", 60))
craft twine from fiber-1, fiber-2, fiber-3
```

— expect the level to still be 60. It was. The craft had **failed**, the
success-only gate returned before the improvement engine was called, and the
guard was never exercised. Nothing happening and the guard working produce the
identical observation.

**The rule:** when the expected outcome is "X did not change", the step must also
carry an independent receipt that the code ran — a success message, a second
value that *did* move, a counter. Here both were available and neither was
demanded: the craft's own outcome line distinguishes success from failure, and
the XP total moves on any tick that reaches the engine. **A craft's receipt is its result line, not its item count** (weight W3.1): a `raw`-policy recipe makes an item on a failure too, so *1 made* proves nothing about the tier.

```
craft twine from 1-fiber, 2-fiber, 3-fiber
    You work the materials into length of twine.     <- success: the tick ran
    The work fights you; ...                          <- failure: it did not
    You botch the work badly ...                      <- fumble: it did not
@py str((int(self.skills.craft.current), self.skill_xp.get("craft")))
    (60, 1191)   <- level held AND the total moved: the guard actually fired
```

This is the in-game twin of a unit-testing trap from the same component. A guard
that writes a cache "only when it changed" cannot be tested by asserting the
value afterwards — the value is identical either way. Only observing the *write*
distinguishes them (spy on the property setter). Same question in both cases:
**what else could produce this observation?**

### 11a. A step that writes past a single writer suspends an invariant — say which

The other half of the same lesson, found in the Component D.1 protocol.

The protocol's cleanup steps set `self.skills.craft.current` directly, to restore
a value after a cap test. `.current` is a **cache with exactly one writer**
(P-2); the lifetime XP total is the truth (P-1). Setting the cache by hand leaves
it below what the total buys, and the next tick correctly snaps the level up to
the truth:

```
craft=20 xp=1195  ->  craft  ->  Your Crafting improves! (+40, now 60%)
```

Forty points in one tick. Nothing is broken — that is P-1 working — but the
production docstring three files away asserted *"a single tick can now move at
most ONE point"*, and it was **this protocol** that created the only state in
which the sentence is false. The claim had held under an assumption nobody wrote
down: that `.current` has no writer but the engine.

**Two rules follow.**

1. **Cleanup that restores a cached value runs *before* the out-of-band writes,
   not after.** A protocol that ends by desynchronising state leaves the next
   session's first observation looking like a regression.
2. **A step that bypasses a documented writer must name the invariant it is
   suspending.** "Set `.current = 40` to restore" is a lie of omission; "set
   `.current = 40`, which desynchronises it from the XP total until the next tick
   repairs it (P-1)" is the same keystroke and tells the reader what they are
   looking at.

This is the second time in one epic that a protocol step manufactured the state
its own spec said could not occur (the first was C.1's F7). Both were found in
play rather than in review, which is an argument for running the protocol, not
against writing it.

**A gauge lowered with `@py` echoes back as a game message.** The survival ticker
(`world/survival_ticker.py`) says `You feel <desc>.` whenever a gauge has dropped
into a worse `descs` bucket since its last tick, and it cannot tell a drop from
hunger apart from a drop the protocol wrote. Lower a gauge to set up a step and
the next tick announces it. That line is the protocol's own echo, not evidence
that the system under test did anything; a step that reads it as a finding is
measuring its own setup.

### 11b. Mutation testing finds guards that only *look* redundant

A unit-test corollary, from the same component.

`render_progress_bar` clamps its input twice — once on the incoming fraction,
once on the derived cell count. Deleting the first clamp broke **no test**, which
reads as a clear verdict: dead code, tidy it away. It is not. The second clamp
covers `-0.3`, `1.5`, `None` and NaN, and those were exactly the inputs the tests
happened to try. It does not cover infinity, because `int(float("inf") * 160)`
raises `OverflowError` *before* the second clamp is reached.

*(Rev 31: a boundary moved by one is tried in both directions, and the equivalent one is named in the spec — §29.1.)*

**The rule:** when a mutation kills a guard and nothing fails, the next question
is not "can it go?" but **"which input class does the surviving guard not
cover?"** Answer it before deleting, and write the test that distinguishes them —
otherwise the mutation run has certified the guard as removable for the next
reader.

The same run produced one more receipt-shaped catch worth copying. A test
collecting skill keys out of a nested data table walked the wrong shape (it
assumed a `"parts"` wrapper that does not exist) and found nothing. It failed
only because it carried an emptiness receipt:

```python
found = {...}
self.assertTrue(found, "no harvest skills found -- the table shape changed")
self.assertLessEqual(found, set(self.char1.improvable_skills))
```

Without line 2 the subset assertion is vacuously true against the empty set, and
the test passes green forever while proving nothing. **Any assertion of the form
"everything in this collection satisfies X" needs a prior assertion that the
collection is non-empty.**

**The harness can delete the change under test.** A mutation loop that undoes
each mutant with `git checkout -- <file>` restores the file to `HEAD` — and
before the change is committed, `HEAD` is the code *without* the change. In
Epic A TA1.2 every mutant therefore ran against the pre-migration code, under
tests already migrated to the new API: one "survived" with a clean `OK` and
three "died" with the **same thirteen failures**. The tell is worth knowing on
sight: **distinct mutants producing identical failure lists.** Five rules make
the harness trustworthy (the third and fourth from Epic A TA2.2 and TA3, the
fifth from `feature/death-contract`):

- Snapshot the known-good files *before* the first mutant and restore from the
  snapshot, never from git.
- Have the mutator assert that its target text occurs **exactly once** — and
  let that assertion **stop the run**. The TA1.2 mutator had the assertion; the
  shell loop around it caught the failure (`|| …`) and ran the suite anyway. A
  mutant that did not apply then runs as a no-op, and its "survival" reads as a
  missing test rather than a broken harness.
- Make the mutator **atomic**: validate *every* replacement in memory before
  writing any of them. In Epic A TA2.2 a two-replacement mutant whose second
  replacement missed had already written the first to disk, and `set -e` stopped
  the loop before the restore; only a `cmp` against the snapshot caught it.
- Give the harness a **receipt that it read a result**. Django's test runner
  writes `Ran N tests`, `FAIL` and `OK` to **stderr**, so a harness that captures
  only stdout reports an empty result for every mutant — a diagnostic that
  succeeds without having looked. Refuse to report a verdict for any run whose
  captured output has no `Ran` line.
- **Read which tests fell, not only that some did.** In `feature/death-contract`
  a mutant meant to delete an `if` and its body removed the line's text but not
  its indentation. The module no longer compiled, so every lock check in the
  file failed, and the mutant "died" — to tests that had nothing to do with the
  owner rule it targeted. A kill is a receipt only when the failing tests are
  the ones that pressure the mutated behaviour; a kill by everything that imports
  the file is a broken mutant. Print the failing names per mutant, and match a
  deletion's search text from the start of the line, indentation included.

**Probe between a table's keys, not on them.** A table-driven reader — a `descs` map, a band table — passes any test that probes exactly on its keys, whichever way it reads them: a value on a key lands in the same band under an upper-bound and a lower-bound reading. Probe a value strictly between two keys, where the two readings disagree.

**Every fixture value differs from the default it replaces.** A fixture of 10 in a characteristic whose default is 10 cannot tell a write from no write. Character creation's fixture has no 10 anywhere: STR 7 DEX 9 CON 14 SIZ 8 INT 12 POW 17 CHA 13 — and its derived values (health 28, Craft 21) differ from the defaults too.

**A guard lives with the stamp's writer, and is tested there.** A command that checks a stamp before calling a helper that writes it does not stop a direct second call to the helper; and a mutant that removes the helper's guard survives every command-level test while the command keeps its own check. Put the guard in the helper (P-2) and test the helper directly (`TestGrantOnce` in `tests/test_professions.py`).

**A mutation that restores the old line can survive once the work has moved** (weight W5.1). When a refactor moves a delivery to a new path, the old line put back may produce the same outcome by another route: restoring `do_craft`'s `obj.location = crafter` survived, because a `move_to` into the character of an object it already carries is refused just the same. Define the mutation against the new path (there: `post_craft` delivering by assignment instead of through `receive_or_set_down`).

### 11c. The prose-verification loop must read blocks, not lines — and must be proven to search

Four of this epic's five falsified production claims were found by grepping for
the retired wording across `*.py` after the code was believed finished. The loop
is the only net under prose, since no test reads a comment. It has two failure
modes, both of which end in a green all-clear.

**Failure 1 — the shell aborts the search and the loop still reports success.**
zsh has `NOMATCH` on by default: a glob with no match **aborts the command**
rather than being passed through as text, which is what bash does.
`--include=*.py` never matches a file, so under zsh:

    $ zsh -c 'grep -rn --include=*.py "old >= cap" . | head -2'
    zsh: no matches found: --include=*.py
    exit=0

`grep` never ran, the capture variable is empty, the loop prints its all-clear,
and `$?` is `0` because of the pipe. Quote the glob and terminate the options:
`grep -rn --include="*.py" -- "$p" .`. The same line behaves differently in the
two shells, so a loop that was verified in bash is **not** verified in zsh.

**Failure 2 — a line-based loop can never go quiet after correct work.** The
superseding convention requires the retired claim to stay visible in the file
next to its replacement. A `grep` for that wording therefore *always* matches
after a correct supersede, and `grep -v SUPERSEDED` does not help, because `grep`
is line-based and the marker sits on a different line from the quoted claim. Read
a **window** instead — a retired phrase is acceptable only inside a block that
carries a supersede marker within a few lines:

```zsh
for p in "(at maximum)" "old >= cap" "max=100" "maxed skill" "capped one"; do
  for h in ${(f)"$(grep -rn --include="*.py" -- "$p" . | cut -d: -f1,2)"}; do
    file=${h%%:*}; line=${h##*:}
    lo=$(( line > 6 ? line - 6 : 1 ))
    if ! sed -n "${lo},$(( line + 6 ))p" "$file" | grep -q "SUPERSEDED\|D\.2"; then
      echo "KVAR: $p -> $file:$line"; sed -n "${line}p" "$file"
    fi
  done
done
echo "-- loop klar --"
```

**⚠️ The rule that makes it trustworthy: run it once before the fix.** A loop's
silence is only evidence if you have seen the same loop produce hits. Run it
against the unpatched tree first, confirm it names the sites you are about to
change, then fix, then run it again. Without that first run, "clean" and "never
searched" look identical — which is §11's receipt rule applied to the tooling
instead of to the code, and the reason the catalogue loop in the working notes
says *the loop is run, not read*.

**Four more claims that are grepped or spiked, not assumed** (character creation):

- *"The existing tests keep passing"* is coverage only if they exist. `grep -rn "<function>" tests/` before counting them — the plan relied on `grant_profession()` tests there were none of.
- *"One home"* is locked after a grep for the expression across the repository. The plan counted two sites of `con.value * 2`; there were three.
- A claim about the framework's behaviour is spiked before it is locked, with a before/after receipt in the same test. The plan's *"`@py` is not shadowed for builders"* fell to `py self.db.before = 1`: `1` before the menu, `None` inside it.
- Every player-facing sentence — help text, menu text, a doc that promises — is checked against the code before it is written. The plan had `help chargen` promise that characteristics improve in play; nothing does.

### 11d. `quiet=True` silences the room, not the mover

`move_to(destination, quiet=True)` turns off the *emit* hooks — the
departure and arrival announcements other occupants see
(`evennia/objects/objects.py`, `move_to` docstring). It does **not** skip
`at_post_move`, which runs "regardless of quiet mode", and
`DefaultCharacter.at_post_move` sends the mover a `look` unconditionally. So a
unit test that captures the mover's messages always sees the room description:

```python
with captured_messages(self.char1) as seen:
    self.char1.move_to(self.room2, quiet=True)
self.assertEqual(seen, [])          # FAILS -- the arrival look is in `seen`
```

The tempting repair is to assert that nothing *interrupt-shaped* was said. That
is §11's trap exactly: it passes just as green against an `at_pre_move` that was
never reached. Test the hook as the unit instead, and let its return value be
the receipt that it ran:

```python
with captured_messages(self.char1) as seen:
    allowed = self.char1.at_pre_move(self.room2)
self.assertTrue(allowed)            # the hook ran and permitted the move
self.assertEqual(seen, [])          # ...and said nothing while doing it
```

The positive twin needs no such care. Asserting that a sentence **is** present
(`assertIn`) through `move_to()` is sound, because the extra `look` cannot
produce a false pass. (Origin: `tests/test_work_command.py`,
`test_moving_while_idle_is_silent` and `test_walking_out_tells_the_worker_so`.)

In-game, the same hook leaves a receipt of its own: an `at_pre_move` message
prints **before** the new room's description. A line that appears *after* the
description came from somewhere else.

### 11e. Absences after a timer, and numbers written from memory

Two traps from one in-game run, both about time.

**An absence after a timer has no timestamp.** "Walk out of a chore; the stale
callback fires and pays nothing" is checked by reading the wallet afterwards.
But the wallet reads the same at second 5, before the callback has fired, as at
second 60, after it fired and was refused — and the refusal is silent by design
(`claim()` returns `False` and nothing is said). The step needs one of:

- a **stated wall-clock margin** in the protocol — wait at least twice the
  action's duration before reading; or
- a **receipt that cannot predate the timer** — a second, uninterrupted action
  started in the same window that *does* pay, so the final balance separates
  "refused" from "not yet fired" (in the TA1.2 run: 110 Copper if the stale
  callback was refused, 145 if it paid).

**Wall-clock numbers in an expected outcome come from source.** The TA1.2
protocol told the tester a chore's cooldown was five minutes. `TEMPLE_TASKS`
says `3600`, and the board said 54 minutes remaining five minutes after the
payout. Nothing in the code was wrong; the protocol was. A protocol whose
expected values are routinely off trains its reader to wave deviations
through — the opposite of its job. Read the constant (`TEMPLE_TASKS`,
`craft_duration`, the `*_COOLDOWN` names) before writing the number.

### 11f. Unit-test spies, patch targets and premises

Four rules from Epic A's unit tests. Each is a way for a test to be green while
the thing it names goes untested.

**Measure what was said *during* the call, not what the capture holds.**
`at_character_death()` sends lines of its own besides `You have died.` —
`DeathWeakness` announces itself — so a TA1.3 test asserting that the capture was
just the death line failed against correct code, and the tempting repair, "no
line looks like an interrupt", passes with the `interrupt()` call deleted (§11d's
trap). Wrap the real function in a spy that slices the capture around its own
call; the spy's record is also the receipt that the call happened
(`tests/test_rest.py`, `test_an_idle_death_says_nothing_about_actions`):

```python
real_interrupt = timed_actions.interrupt
during = []
with captured_messages(self.char1) as seen:

    def spy(char, *args, **kwargs):
        before = len(seen)
        result = real_interrupt(char, *args, **kwargs)
        during.append((result, seen[before:]))
        return result

    with mock.patch("world.timed_actions.interrupt", side_effect=spy):
        self.char1.at_character_death()
self.assertEqual(during, [(False, [])])   # called once, on an empty slot, silently
```

**Patch a name where the code looks it up.** `world/timed_actions.py` and
`typeclasses/characters.py` each do `from evennia.utils.utils import delay`,
which binds a separate name in each module; patching `evennia.utils.utils.delay`
replaces neither. So `start()` is stubbed with
`mock.patch("world.timed_actions.delay")` and a rest tick's reschedule with
`mock.patch("typeclasses.characters.delay")`. The spy above is the same rule from
the other side: `characters.py` calls `timed_actions.interrupt(...)` through the
module, so patching the module attribute is what it sees.

**A method spy misses aliases bound in the class body.** `CooldownHandler`
defines `set = add` at class definition, so `mock.patch.object(CooldownHandler,
"add")` intercepts neither `set()` nor `extend()`, which goes through `set`. When
the question is "was anything written?", compare the state before and after
instead of spying on one writer (Epic A T21).

**One expected value cannot tell a read from a hard-coded copy.** A test whose
only recipe has `craft_duration = 20` passes against a renderer that prints a
literal 20, and a recipe whose value equals the base default passes against one
that reads the base. Use two values that differ from each other *and* from the
default, and assert that premise in the test, so that a recalibration fails the
test instead of quietly weakening it (Epic A T29: twine 20, cloth 25, base 30).

**The fixture puppets `char1` in every setUp.** `EvenniaTest` logs in with `testmode=True`, which still runs `at_post_login` → auto-puppet → `char1.at_post_puppet()` (Evennia Ref §11.32). Whatever that hook does, it does before all 700+ tests. A hook meant only for real players keys on a stamp the creation door writes, not on a flag being absent. To test the hook itself, puppet again on the fixture's session — `repuppet()` in `tests/test_chargen_launch.py` calls `account.unpuppet_object(session)` and then `account.puppet_object(session, char)`.

**Driving an EvMenu in a unit test.** Start it with `EvMenu(char1, "world.chargen_menu", startnode=...)`, send lines with `char1.execute_cmd(line, session=self.session)`, and read what the menu said by patching `char1.msg` with `mock.patch.object`: the node text arrives as the `text` keyword, a tuple `(nodetext, {"type": "menu"})` (`tests/test_chargen_menu.py`). A whole menu module can outlast a one-minute sandbox timeout; run it class by class.

**`self.call(cmd, args)` without `msg` returns every line**, joined with `\n`. `.splitlines()` turns it into the list a "exactly one line" assertion needs (weight W4.2, W5.1).

**A probe's `inspect.stack` attribution lands on the innermost `tests/` frame** — which is a mixin's file when the test inherits its body from one: `test_trade_ceiling`'s tests were counted under `test_barter_currency` (weight W5.1). Use a probe to find *which* modules reach a function; count tests per module with `unittest.TestLoader().loadTestsFromName("tests.<module>").countTestCases()` from a throwaway test file (§13).

**Teach and accept in a unit test need `has_account` patched.** `Object.has_account` is `self.sessions.count()` (Evennia Ref §11), and the harness gives only `char1` a session, so `teach cloth to Char2` is refused as *isn't someone you can teach*. `tests/test_knowledge.py::TestTeachGate` patches the property on the class for each test — `mock.patch.object(type(self.char1), "has_account", new_callable=mock.PropertyMock, return_value=1)` — and drives the student's side with `self.call(..., caller=self.char2)`, which works. Before recipe mastery M3.1 neither `CmdTeach` nor the accept path had a single test.

**A craft driven as `char2` never rolls.** In recipe mastery M2.1, a craft run with `self.call(..., caller=self.char2)` and finished by calling the timed action's callback made no call to `skill_check` and sent no message. The cause is not known (`docs/BACKLOG.md`, *A craft driven as `char2` in a unit test never rolls*). Until it is, craft as `char1`; a test that crafts as anyone else first asserts that the roll happened (§11).

**Before changing a shared primitive, count its calls while the tests run.** Greps for command names found 8 modules reaching `skill_check`; a temporary wrapper found 13 candidates, with calls through `craft`, `scribe` and `forage` in modules that never name the command (lesson 191). The wrapper goes at the end of the primitive's own module, under the same name, and logs each call's test id (`self.id()`, found by walking the stack — see the attribution caveat above), target, roll, and whether `randint` was patched. It is removed, and `git status` checked, before anything is committed. Recipe mastery M5.1's count: 80 calls from 44 tests in 8 modules, and no pinned roll flipped. One unpinned test rolls against target 0 and stays green only because `consume_policy = "raw"` produces at every tier (`test_felling_chain::TestClubRecipe::test_club_is_made_from_wood`). Look for the primitive's own test module as well: `skill_check` had none before M5.1 (lesson 192).

### 11g. A final-state assertion cannot see a transient side effect

From the `feature/janitor` mutation run. `Corpse.crumble()` deletes a corpse's
contents, then the body. The mutant that swapped the order — the exact bug it
replaced — **survived every test**. Each one asserted the end state
(`ObjectDB.objects.filter(id=...).exists()` is `False` for the corpse and the
ring), and the end state was clean: `crumble()` captures `list(self.contents)`
before it deletes anything, so the swapped version still deleted the ring.

But between the two steps, `delete()` had run `clear_contents()`, which
**teleports** every item to its `home` (`move_type="teleport"`). That move fired
the home room's receive hooks and printed *"janitorring arrives to Limbo from
janitorcorpse."* there — the very line the in-game protocol had caught on the
unfixed code. The database forgot the detour; the room did not.

**The rule:** when a bug's symptom is a *passage* rather than a destination —
something moved, announced or triggered on the way — an assertion on where
things ended up is not its receipt. Assert the passage itself: listen in the
place it would have been heard.

```python
self.char2.move_to(self.room2, quiet=True)      # stand in the ring's home
with captured_messages(self.char2) as seen:
    corpse.crumble()
self.assertFalse(any("arrives" in m for m in seen), seen)
```

This is §11b from the other side. There, a surviving mutant meant a guard
covered an input class the tests never tried; here it meant the tests measured
the wrong *moment*. Either way, a survivor is a question to answer before it is
filed as equivalent. (Origin: `tests/test_corpse_expiry.py`,
`test_loot_never_passes_through_its_home`.)

### 11h. A unit suite cannot see a reload — persistence is receipted in-game

From the `feature/sweeper` protocol. The NPC's timer was a persistent
`TICKER_HANDLER` subscription. Its unit tests asserted exactly what they could:
one subscription after creation, still one after a repeated
`at_object_creation`, none after deletion. All green. In-game, the first
`reload` removed it, with no traceback, because `at_server_start` re-adds the
global tickers — and each `add` saves the handler's storage — before Evennia's
`TICKER_HANDLER.restore()` runs (BACKLOG, *⚠️ `at_server_start` ticker re-adds
wipe every other persistent ticker*).

A test process never restarts the server, so it never runs `at_server_start`,
`at_post_portal_sync`, a Script's resume after restart, or anything else that
only happens across a restart. **The rule:** anything whose claim is "survives
`reload`" — a ticker, a Script, an `ndb` vs `db` choice, a cached handler — needs
an in-game step that reloads and then reads the same expression again, with the
identity checked (same Script id, not merely "one Script"). Write it in the
protocol as a mandatory step, not an optional extra, and say in the test
module's docstring that the unit tests do not cover it.

```text
@py ... self.msg(str([(x.dbref, x.interval, x.persistent, x.is_active) for x in s.scripts.get("sweeper_tick")]))
reload
@py ... (same line)          # same dbref, still active — then watch it act
```

**A reload does not call `at_post_puppet`, and a persistent menu eats the first line after it.** The session is re-attached without hooks; the EvMenu comes back lazily, on the first line the player sends, and that line is consumed by the restore (Evennia Ref §15.3). A protocol step after `@reload` sends a throwaway line (`l`) and predicts that it shows the node — not that `l` did anything.

### 11i. One sample of a periodic process cannot tell zero cycles from two

Same protocol. The sweeper alternates between two rooms once a minute. The step
"wait 70–100 s, then read his location" returned the starting room — which is
what *the timer never fired* predicts, and also what *the timer fired twice*
predicts: in any window between 60 and 120 s a 60 s timer fires once or twice,
depending on its phase. The step could not fail informatively.

**The rule:** a periodic effect is a passage (§11g), so sample it often enough
to see a change happen, and put the clock in the output instead of asking for
it to be noted by hand:

```text
@py import time; from typeclasses.npcs import Sweeper; self.msg(str((time.strftime("%H:%M:%S"), Sweeper.objects.first().location.dbref)))
```

Run it every ~20 s for more than two periods; the receipt is a change between
two timestamped lines. When the process must be exercised *once*, call its
callback directly in the same `@py` that sets up its input, so no real cycle can
land in between (the sweeper protocol's B2 step).

### 11j. A superuser walks through every lock

From `feature/death-contract`, the project's first lock with a time term. A
superuser's `LockHandler` has `lock_bypass` set, and `check()` returns True for
it before any lock function runs (`evennia/locks/lockhandler.py`, v6.1.0). A
refusal tested from the developer's own character therefore cannot fail, and a
pass tested from it proves nothing either. `quell` does drop the bypass — it
clears `is_superuser` and rebuilds the puppet's lock handler
(`CmdQuell._recache_locks`, `commands/default/account.py`) — but a quelled step
still needs its receipt, `@py self.msg(str(self.locks.lock_bypass))` reading
`False`, because the bypass is computed only when the handler is built.

**The rule:** a lock is exercised by a character whose account is not a
superuser, and the protocol says which. One plain account is enough when the
test can move the condition rather than the actor: the grace protocol let the
plain character die, and then set the corpse's `owner` to another character's
id and back in `@py`, so the same character played the stranger and the owner.
Unit tests assert the precondition before the refusal:

```python
self.assertFalse(self.char2.locks.lock_bypass)
```

**In a unit test, set the bypass as a login would** (weight W4.2). `is_superuser = True` on the account changes nothing by itself: `lock_bypass` is cached per object and refreshed when an account puppets (Evennia Ref §11.26). After it, call `char.locks.cache_lock_bypass(char)`, and assert `char.locks.lock_bypass` before the step that depends on it.

### 11k. A negative case proves its own type

From `feature/harvest-guard`. The protocol's over-reach step ("a creature corpse
still lists its parts") was first written against an object in Limbo called
`freshcorpse`, chosen because the name said *corpse* and not *corpse of
<player>*. Step 0 printed its `typeclass_path`, and it was a `PlayerCorpse`
left over from an earlier protocol. Run as written, the step would have shown
the refusal a fourth time and been read as proof that creature corpses were
untouched. The fixture was replaced by one created in the same `@py` that
printed its type, with the same expression as the unit test's negative case:

```
@py import time; from evennia import create_object; c = create_object("typeclasses.corpse.Corpse", key="protocol carcass", location=here); self.msg(str((time.strftime("%H:%M:%S"), c.id, c.typeclass_path, c.db.is_player_corpse, c.is_expired)))
```

**The rule:** a step whose job is to show that a change does *not* reach some
object prints that object's type (and the attribute the change keys on) before
it is used. A name is not a type, and dev-DB objects outlive the protocols that
named them. The unit test carries the same receipt:
`self.assertIsNone(corpse.db.is_player_corpse)`.

### 11l. A predicted value carries its type

`assertEqual(30.0, 30)` passes, and `assertIn("28/28", text)` passes on `28/28.0`. A unit test that compares numbers cannot see an int that became a float, and a substring test cannot see a trailing `.0`. Character creation shipped the floats past a green suite; the protocol was the only place they showed. Three rules:

- **A protocol prediction is written as the repr of what the expression returns** — `20` or `20.0`, `False` or `[]`. Read the line that renders the value, and the library's *read* path as well as its write path, before predicting it. Three misses in one epic: `False` predicted, `attributes.has()` gave `[]` (a known gotcha, not applied); `7` predicted, `sheet` gave `7.0` (`StaticTrait.value` is a float); a fractional hunger predicted, but `GaugeTrait` rounds `.current` on read when the base is an int (Evennia Ref §3.6).
- **A render assertion is anchored against a decimal tail, on both sides of a `/`.** `assertRegex(text, r"(?<![\d.])28/28(?![.\d])")` — the lookbehind refuses `128/28`, the lookahead `28/28.0`. Probing mutants found the gap in an `assertIn` version.
- **Where the type is the claim, assert the type**: `assertIsInstance(char.traits.health.base, int)` (`TestHealthIsInt`, `tests/test_chargen_help.py`).

## 12. Command-syntax traps that read as bugs

Two argument-shape errors from Stage 4.5's protocol that produce misleading
messages rather than usage hints:

- **`harvest` requires the connective.** `harvest <part> from <corpse>`. Typing
  `harvest hide from` alone yields `Could not find 'hide from'` — an object-search
  failure on the mis-parsed remainder, not a usage error. Read a `Could not find`
  naming *two* words that were meant to be separate as a syntax problem first.
- **Identical objects need the numbered alias, number first.** Six rabbits in
  a room make `hunt rabbit` return a disambiguation list; `hunt 1-rabbit` is
  the target. The form is the rpsystem contrib's prefix since Names NM-T1
  (`server/conf/settings.py`, *MULTIMATCH FORM*); Evennia's suffix,
  `rabbit-1`, now finds nothing, and a protocol written before NM-T1 that
  types it is stale. Evennia's multimatch numbering is per-search, so re-check
  the list after any kill or flight rather than assuming `1-` still names the
  same animal.
- **Evennia 6.1.0's connection screen creates an account in a dialog.** Type the new username at the prompt and answer its questions; `create <name> <password>` is not what it asks for. A login step is checked against the screen, not against memory.
- **An unknown command says `Command 'x' is not available.`** and may add `Maybe you meant …?` (Evennia Ref §11.33). A step for a retired command predicts the first sentence only.
- **`@py char.execute_cmd(...)` prints `<Deferred at … current result: None>`.** `execute_cmd` returns a Twisted Deferred; in expression mode `@py` echoes it. It is not an error — the receipt is the next line of output.

## 13. What a suite run proves

- **An interrupted run counts for nothing.** A suite cut off before it finished —
  a timeout, a closed terminal, a background job that was killed — has passed
  nothing, however many dots it printed. The receipt is the final `Ran N tests`
  line and the verdict under it, from the same run.
- **Expected failures depend on the working tree's configuration, and are
  checked by name.** With `TREASURY_DBREF` set in `server/conf/settings.py` —
  every tree someone plays on — two treasury tests fail (`docs/BACKLOG.md`,
  *Tooling & Process*, Rev 34); with the line stashed, none do. Read the
  configuration before judging a red (`git stash list`, the settings file), and
  compare the failing tests' *names* with the expected list, never their count: a
  new failure plus a fixed expected one leaves the count unchanged.
- **GitHub Desktop can take the settings line away.** A Desktop step with
  uncommitted changes in the tree stashes them under
  `!!GitHub_Desktop<branch>`, so `TREASURY_DBREF` is gone from the working tree
  without anyone typing `git stash`, and the suite turns green for the wrong
  reason. Seen at the `ingame_reports` close-out (2026-11-05): two green runs at
  1137 had run without the line, and with it restored the same command failed
  the two expected tests by name (BACKLOG Rev 34's entry). Before judging a
  full run, read `git --no-pager stash list` and `git --no-pager diff
  server/conf/settings.py`; a bare `git stash list` opens the pager, and its
  output is gone from the scrollback when it closes.
- **`evennia test --settings settings.py -v 2 …` runs no tests.** The `evennia`
  launcher defines `-v` as `--version` (`evennia_launcher.py`, `v6.1.0`): it
  prints the version and exits before the test command starts. Run single classes
  instead (`evennia test --settings settings.py tests.test_rest.TestDeathEndsTheRest`)
  and read `Ran N` as the receipt that the class ran.
- **Known noise: `Overwriting existing registered function stopWordFilter`.**
  A warning from `lunr`, the search library behind `help`, not a failure. `lunr`
  registers its default stop-word filter on import; Evennia builds its own (so
  that *get*, *who*, *about* stay searchable, `evennia/help/utils.py`) under the
  same label, and `lunr` warns as it replaces it. It is printed once per process,
  on the first help search. In the suite only `TestHelpDeath` searches help, so
  the line appears where that class runs; in-game it lands in the server log on
  the first `help` after a start or reload.
- **Read the verdict with `grep`, not `tail`.** In
  `evennia test --settings settings.py . 2>&1 | tee /tmp/full.log | tail -4`, the
  last four lines were the launcher's opening lines (*secret_settings…*,
  *Found 583 test(s).*, *System check…*), not the verdict. Unittest writes its
  summary to stderr, which is unbuffered; the launcher prints to stdout, which is
  block-buffered into a pipe and flushed when the process exits, so it lands
  last. The verdict is in the log, higher up:
  `grep -E '^(Ran|OK|FAILED|FAIL:|ERROR:)' /tmp/full.log`. (`PYTHONUNBUFFERED=1`
  restores the order; the `grep` is the receipt either way.)

- **The test policy (Adam, 2026-10-30; weight decomposition Rev 8).** A task is received with a **targeted run**: its own test module and the neighbours a probe and the greps name, with a predicted count. The **whole suite runs once per feature, before its merge** — and at component boundaries in a long feature. Predict the whole count before that run, per module: a throwaway test that calls `unittest.TestLoader().loadTestsFromName("tests.<module>").countTestCases()` for each module and writes the sum to a file. Weight: 894 in 40 modules, predicted and run (`7230823`). *(Rev 32: GR and CE both missed the component boundaries; a slice that has runs the whole suite in the sandbox before the merge's run at home — §30.1.)*
- **Counting without running.** A script outside the runner does it: set `DJANGO_SETTINGS_MODULE=server.conf.settings`, call `django.setup()` and `evennia._init()`, then sum `unittest.TestLoader().loadTestsFromName("tests.<module>").countTestCases()` over every `tests/test_*.py`. Count module by module: `loadTestsFromName("tests")` returns 0, because the package holds no tests itself. Recipe mastery: 971 in 43 modules, predicted per module, then run at home with `pwtest` (no label runs the whole suite too) on `129618e` before the merge and on `abe9e6b` after it, the same code: `Ran 971 tests in 110.872s`, OK. The second run's verdict is the receipt, because the first one's had scrolled off the screen — piping through `grep -E '^(Found|Ran|OK|FAILED|FAIL:|ERROR:)'` keeps it on one screen.
- **The parallel runner.** `server/test_runner.py::ForkTestRunner` (`e1decd5`). Python 3.14 made `forkserver` the default start method on Linux, and a forkserver worker starts without `evennia._init()`, so `evennia test --parallel` died in every worker; the runner selects `fork` before Django builds the pool. It is named with `--testrunner`, so `settings.py` is untouched:

  ```
  alias pwtest='evennia test --settings settings.py --testrunner server.test_runner.ForkTestRunner --parallel auto'
  pwtest tests                                         # the whole suite, ~100 s on 24 cores (~1250 s serial)
  pwtest tests.test_set_down tests.test_trade_ceiling  # targeted
  ```

  **Always write `auto` or a number after `--parallel`.** It takes an optional value, so the word after it is read as the process count: `--parallel tests` is refused with *'tests' is not an integer or the string 'auto'* (Django's `parallel_type`), not read as "parallel, run `tests`". A one-core sandbox gains nothing from it; run targeted modules serially there.

  **Read its result with the `grep` above, never with `tail`.** The parallel runner prints the result first and then one `Destroying test database for alias 'default'...` line per worker, so a `tail -4` on a machine with more than four workers shows only teardown lines. That happened at W2.4 (webclient, 2026-11-06): the branch-tip run's result was cut, and the receipt was taken again on `main` after the merge.

## 14. Verifying a delivery

Receipts for a patch or a guide, taken before it is handed over.

- **`git apply -R --check` locates; it does not prove.** It looks only at the
  hunks, so it says the patch's changed lines are present — not that the rest of
  each file matches what was tested. The receipt is a sha256 over the changed
  files, checked against the patched tree and checked negatively too: against the
  unpatched files, and against a copy with one byte changed. Both must fail.
- **A guide simulation reads its blocks out of the delivered guide, not out of
  memory**, and its "exactly one match" is a count of *substrings*: one line can
  be the prefix of another and match both.
- **A guide or patch must fail on second application — try it, do not assume
  it.** An ERSÄTT block that is a prefix of its MED block (a new method appended
  at the end of a class is the usual shape) still matches exactly once in the
  *already patched* file, so applying the guide twice succeeds and doubles the
  method. After patching, the generator asserts `count(old) == 0`; when that
  fails, extend the block to a whole unit that the patch changes. A `git am`
  that applied once must be refused the second time: run it and see.
- **A patch glob must match exactly one file.** Two patches named `0001-feat-…`
  and `0001-fix-…` both matched `0001-*.patch`, and `git am` applied the fix
  twice; the second application failed, which is the only reason it showed.
  Number patches in series (`git format-patch --start-number 2`) and give the
  receiver a glob that cannot reach a sibling.
- **A failed link in `git stash && git am … && git stash pop` leaves the stash on
  the stack.** A glob that matched nothing made zsh abort the chain after the
  stash had run (`nomatch`). The retry's `git stash` had nothing to save, so its
  `pop` restored the first attempt's entry — the right result, by luck of the
  order. After any failed chain, read `git stash list` before running it again.
- **The tree receipt is `git rev-parse HEAD^{tree} | cut -c1-7`.** After `git am`
  on `feature/harvest-guard`, `git log -1 --format='%h tree %T'` printed nothing,
  twice, in the developer's zsh; the cause was not established. `rev-parse` printed
  the tree in the same terminal, before and after, and goes through no pager or
  format string.
- **Receipts quoted in prose are copied from the delivered file after the last
  regeneration** — the sha256, the tree id, the test count. A receipt written down
  before the last edit is a receipt for a file nobody received.
- **The second `git am` must be refused, and its first line can be predicted.** `format-patch` writes files in path order, uppercase before lowercase; `grep '^diff --git' <patch>` shows it. A modified file fails with two lines — `error: patch failed: <file>:<N>`, where N is that file's first hunk's `@@ -N`, then `error: <file>: patch does not apply`; a new file fails with one, `error: <file>: already exists in index`. Predict the first line, run it, then `git am --abort`.
- **In a receipt chain every git command carries the identity flags** — `-c user.name=… -c user.email=…` — `git am --abort` included. On a clone without global config the abort fails otherwise and leaves the am in progress.
- **`git diff --check` before `git format-patch`.** Trailing whitespace becomes a `git am` warning on the receiving machine.
- **Bash-only syntax runs inside `bash -c`.** Under `/bin/sh`, `${PIPESTATUS}` is a *Bad substitution* that aborts the script — the `git am --abort` after it never ran. Cleanup goes in a call of its own.

## 15. Weight and encumbrance

From `docs/PolishedWorld_Weight_Decomposition.md` (§11 has every task's record); merged 2026-10-30 as `7230823`. The limit is STR + SIZ: 20 for development and test characters, 12–36 for a character made through chargen. **A protocol states the limit it was run at.**

**The first check when `get` refuses** (decomposition OQ4):

```
@py self.msg(str((me.carried_enc, me.enc_limit, me.encumbrance_state)))
```

`free` at or below the limit, `overloaded` above it up to twice the limit, `ceiling` above that. Only an arrival that would pass twice the limit is refused. A builder *character* is refused like anyone; a builder's `spawn` or `create` into a room is not. `inventory` ends in `Carrying N/L ENC`, with ` (overloaded)` above the limit.

**Five paths cross the limit without a line**, accepted (W2.2 Q4): `delete()`, a direct `location =`, `move_to(..., move_hooks=False)` (death moves that way), a change to STR or SIZ, and a barter trade (the contrib moves by assignment; BACKLOG *a trade that carries a party across the limit sends no crossing line*). The inventory line and `encumbrance_state` tell the truth after any of them.

**Where a new object may land on the floor.** Craft, forage, harvest, inscribe and scribe deliver through `Character.receive_or_set_down(objs)`: each object goes to the character through `move_to(..., enc_quiet=True)` (Evennia Ref §11.31: the keyword reaches the hook), a refused one goes to the room, and the command says so in one line *after* its own result line — *You cannot carry the stone; you set it down.*, or *You cannot carry 2 of them; you set them down.* The order at all five: the hook's crossing line, the result line, the set-down line, the rest. These five are the only places. An inscribe consumes before it delivers and changes no ENC, so it sets down only for a character already above the ceiling. **Craft at the ceiling is tested through the command** (`CmdCraftGated` with the real `_complete_craft`), because the crafting contrib assigns `obj.location = caller` after `craft()` (Evennia Ref §8.5) and a recipe-only test cannot see it.

**Builder rule:** a missing `enc` reads 0, silently. Test (g) in `tests/test_material_registry.py` keeps the prototypes complete; an object made by hand is weightless until someone sets it (`set <obj>/enc = 2`). A negative or malformed `enc` also reads 0, with a `[WW]` line.

**Writing a protocol.** Create test objects outside the character (`location=here`) and move them with `get` or `move_to`: `create_object(location=me)` runs `at_object_receive` before `enc` is written and never runs `at_pre_object_receive` (Evennia Ref §11.31). `evennia reload` after a patch that changes a hook, a cmdset or a typeclass. A hook's line comes before the command's own line.

**The in-game protocol** (W6.1). Run in the sandbox on 2026-10-30, as a plain character and as a superuser, with the same lines. L = 20, carrying nothing, in a room with an exit each way; the expected output is under each step.

0. Seed, in the room:
   ```
   @py from evennia import create_object; from evennia.prototypes.spawner import spawn; [create_object("typeclasses.objects.Object", key=k, location=here, attributes=[("enc", e)]) for k, e in (("w61a", 15), ("w61b", 10), ("w61c", 20))]; spawn("sack")[0].move_to(here, quiet=True); self.msg(str(sorted([(o.key, o.db.enc) for o in here.contents if o.key.startswith("w61") or o.key == "large sack"])))
   ```
   `[('large sack', 1), ('w61a', 15), ('w61b', 10), ('w61c', 20)]`
1. `inventory` → last line `Carrying 0/20 ENC`
2. `get w61a` → `You pick up a w61a.` and nothing else (15/20)
3. `get w61b` → `You are overloaded.`, then `You pick up a w61b.`
4. `inventory` → last line `Carrying 25/20 ENC (overloaded)`
5. `@py self.msg(str(me.traits.get("fatigue").value))`, walk out through an exit and back, the same line again → 2 less (one per room entered while overloaded; a teleport is free)
6. `get sack` → `You pick up a large sack.` and nothing else (26/20, already overloaded)
7. `put w61b in sack` → `You put a w61b in a large sack.` and nothing else: what is in a carried sack still counts
8. `get w61c` → `You cannot carry any more.` and nothing else (46 would pass 40)
9. `@py self.msg(str((me.carried_enc, me.enc_limit, me.encumbrance_state)))` → `(26, 20, 'overloaded')`
10. `get w61b from sack` → `You get a w61b from a large sack.` and nothing else
11. `drop w61b` → `You are no longer overloaded.`, then `You drop a w61b.`; step 9's line → `(16, 20, 'free')`
12. Clean up:
    ```
    @py [o.delete() for o in me.contents + here.contents if o.key.startswith("w61") or o.key == "large sack"]; self.msg(str([o.key for o in me.contents + here.contents if o.key.startswith("w61") or o.key == "large sack"]))
    ```
    `[]`

W5.1's forage protocol is the example of a set-down: at 40/40 in Old Temple, a forage gave *You forage stone from the w51outcrop.* and *You cannot carry the stone; you set it down.*, the stone on the floor.

## 16. Per-recipe mastery

From `docs/PolishedWorld_Recipe_Mastery_Decomposition.md` (§11 has every task's record); merged 2026-10-31 as `abe9e6b`. A character's counts are one Attribute, `recipe_mastery`, and only a successful craft check writes it. There is no backfill: every development character starts at 0, so testing the teach gate means five crafts first or a count set by hand. The `@py` surface is `self.recipe_mastery.count("cloth")`, `.add("cloth", n)` and `.all()`.

**The in-game protocol** (M4.2). Run in the sandbox on 2026-10-31 against a character who knew only the common recipes, with a second played character in the room for step 2. The counts in step 4's summary depend on what the character knows; the lines quoted do not.

0. `@py self.knows_recipe("cloth")` — note the answer; step 7 depends on it.
   - `False` → `@py self.learn_recipe("cloth")` → `True`
   - `True` → nothing to do
1. `@py self.recipe_mastery.add("cloth", 4)`, then `recipes cloth` → under *Skill:*, `Made:    4, roll +0, next step at 5`
2. `teach cloth to <second character>` → `You haven't made enough of these to teach it.`
3. `@py self.recipe_mastery.add("cloth")`, then `recipes cloth` → `Made:    5, roll +5, next step at 10`, and under it `you can teach this`. `teach cloth to <second character>` now offers: `You offer to teach <name> the cloth recipe. They have 60s to take you up on it.` Let it lapse.
4. `recipes` → under *Disciplines*, `Weaving: N known, 1 you can teach. Apprentice Weaver`
5. `recipes weaving` → every weaving recipe you can see, with `cloth                made 5 (+5)` among them, then `Apprentice Weaver` (unless another weaving recipe already has a higher count)
6. `@py self.recipe_mastery.add("cloth", 15)`, then `recipes cloth` → `Made:    20, roll +20` with no next step, and `you can teach this`; `recipes weaving` now ends `Master Weaver`
7. Clean up. Removing the Attribute removes **every** count, not only cloth's: on a character with counts worth keeping, read `@py self.recipe_mastery.all()` first.
   - Always: `@py self.attributes.remove("recipe_mastery")`
   - Only if step 0 answered `False`: `@py self.tags.remove("cloth", category="known_recipe")`
   - Check: `@py self.recipe_mastery.count("cloth")` → `0`

**`skill_check`'s bands, in game** (M5.1, at home, 2026-10-31). One line per target, no `;` (§2); the generator inside `Counter(...)` reads no name from the `@py` scope, so §3 does not bite:

```
@py __import__("collections").Counter(__import__("world.skillcheck", fromlist=["x"]).skill_check(0)["result"] for _ in range(10000))
```

At target 0 (01 critical, 02–05 automatic success, 96–98 automatic failure, 99–00 fumble): failure 9273, success 413, fumble 213, critical 101, against an expected 93 / 4 / 2 / 1 %. At target 120 (01–12 critical, 13–95 success, 96–99 automatic failure, 00 fumble): success 8320, critical 1188, failure 383, fumble 109, against 83 / 12 / 4 / 1 %. Every count lies within about one percentage point of its band; a band off by more than that is a resolution-order bug, not chance.

## 17. Trivial work

From `docs/PolishedWorld_Trivial_Work_Decomposition.md` (§10 has every task's record); merged 2026-11-01 as `d5450ad`. A recipe is *routine* for a crafter when `current − min_skill > SKILL_TRIVIAL_BAND` (30) and its floor is below the registry's top rung (`world.knowledge.routine_for`, which reads `.current`, never `.value`). A routine craft or dismantle still completes, but attempts no improvement roll; `recipes` marks it and `recipes <name>` says so.

The three protocols below were run at home during E.2 (2026-10-31 – 11-01). They were run with `;`-chained `@py` lines in a client that does not split on `;`; here each statement has its own `@py` line (§2), otherwise the expressions are as run. `@reload` first, then `inventory` (lesson 71). Two steps of the decomposition's protocol shape were **not** run in game, and the unit tests carry them: the ticking side of a craft at Craft 30 (`tests/test_craft_command.py::TestRoutineCraftDoesNotTeach.test_at_30_twine_still_teaches`; a tick banks Craft XP on the development character), and the top rung at Craft 150 (`tests/test_trivial_work.py::TestTopRungExemption`, and `test_the_top_rung_exemption_reaches_the_craft` in the same class as above).

**The three-receipt pattern** (§11, lesson 185). A step whose point is that something did **not** happen, here that no improvement roll was attempted, first proves the code path ran, with receipts read before the absence: for a craft, the product and the mastery count (and a worn tool where there is one); for a dismantle, the recipe learned, the piece gone from `ObjectDB` and `disassemble` on cooldown. Only then is `cooldowns.ready("improve_craft")` → `True` evidence; alone, it is also what a command that bailed early leaves.

**The `mod` technique.** To make a roll near-certain in game without moving a gate that reads `.current`, raise `mod`: the roll reads `.value` (`current + mod`), the gate `.current`. The ceiling is about 95 %, because 96–00 always fail (§16's bands), so a target of 95 or more is as good as it gets, and about one attempt in twenty still fails. Each use is TD2 live as well: T2.2's value of 115 at 50 still ticked, and T3.1's value of 70 at 30 drew no tag. A negative `mod` needs `base` set first, because `CounterTrait.mod` clamps `base + mod` against the minimum using **base**, not current (lesson 199).

**Craft** (T2.1: the routine side, twine at Craft 31 with `mod` 70).

0. Note where you stand; step 4 restores it:
   ```
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").mod)))
   ```
1. Spawn the material, three times:
   ```
   @spawn plant_fiber
   ```
2. Set the skill and read the count:
   ```
   @py self.cooldowns.clear()
   @py self.skills.get("craft").current = 31
   @py self.skills.get("craft").mod = 70
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").value, self.recipe_mastery.count("twine"))))
   ```
   → current 31, value 101, and the twine count *n*.
3. Craft:
   ```
   craft twine from 1-fiber, 2-fiber, 3-fiber
   ```
   When it completes (about 20 s), read the receipts:
   ```
   @py self.msg(str((self.recipe_mastery.count("twine"), self.cooldowns.ready("improve_craft"))))
   ```
   - `(n+1, True)`, and no *Crafting improves* line → passed: the count proves the roll succeeded and `do_craft` ran, and `True` proves no roll was attempted although `.value` was 101.
   - `(n, True)` → the roll failed (96–00) and the step proves nothing: run steps 1–3 again.
4. Clean up. The twine count keeps its +1; §16's cleanup removes every count if that matters.
   ```
   @py self.skills.get("craft").mod = <mod from step 0>
   @py self.skills.get("craft").current = <current from step 0>
   ```

**Disassemble** (T2.2: cloth, floor 20, at Craft 50, which teaches, and 51, which is routine; `mod` 65 and 64 keep the value at 115).

0. Note where you stand, and snapshot the XP the step at 50 will bank:
   ```
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").mod, self.knows_recipe("cloth"))))
   @py self.db.pw22_xp = dict(self.attributes.get("skill_xp", default={}))
   ```
   - cloth `True` → the dismantle has to teach it, so `@py self.tags.remove("cloth", category="known_recipe")`
   - cloth `False` → nothing to do
1. At 50:
   ```
   @py self.cooldowns.clear()
   @py self.skills.get("craft").current = 50
   @py self.skills.get("craft").mod = 65
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").value)))
   @py evennia.create_object("typeclasses.objects.Object", key="tw22bolt", location=self).db.recipe = "cloth"
   disassemble tw22bolt
   @py self.msg(str((self.knows_recipe("cloth"), self.cooldowns.ready("disassemble"), self.cooldowns.ready("improve_craft"))))
   ```
   - current 50, value 115; *…You now know the cloth recipe.*, then the Crafting improvement line with its bar; `(True, False, False)` → passed.
   - *The piece falls apart…* → the roll failed (96–00): run the cooldown line, the `create_object` line and `disassemble` again.
2. At 51:
   ```
   @py self.cooldowns.clear()
   @py self.tags.remove("cloth", category="known_recipe")
   @py self.skills.get("craft").current = 51
   @py self.skills.get("craft").mod = 64
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").value)))
   @py evennia.create_object("typeclasses.objects.Object", key="tw22bolt", location=self).db.recipe = "cloth"
   disassemble tw22bolt
   @py self.msg(str((self.knows_recipe("cloth"), self.cooldowns.ready("disassemble"), self.cooldowns.ready("improve_craft"))))
   ```
   - current 51, value 115; the learn line and **no** improvement line; `(True, False, True)` → passed: three receipts that the command ran, then a ready `improve_craft`.
   - *The piece falls apart…* → as in step 1.
3. Clean up, always:
   ```
   @py self.skills.get("craft").mod = <mod from step 0>
   @py self.skills.get("craft").current = <current from step 0>
   @py self.attributes.add("skill_xp", self.db.pw22_xp)
   @py del self.db.pw22_xp
   @py self.cooldowns.clear()
   ```
   Then one line per answer from step 0:
   - cloth was `False` → `@py self.tags.remove("cloth", category="known_recipe")`
   - cloth was `True` → nothing to do: step 2 taught it again.

**`recipes` and help** (T3.1: twine at 30 and 31, then 30 with `mod` 40). Nothing here writes state but the skill.

0. Note where you stand; step 5 restores it:
   ```
   @py self.msg(str((self.skills.get("craft").current, self.skills.get("craft").mod)))
   ```
1. At 30:
   ```
   @py self.skills.get("craft").current = 30
   recipes
   recipes twine
   ```
   → twine without a tag; in the detail, `Teaches you: yes` between *Skill* and *Made*.
2. At 31:
   ```
   @py self.skills.get("craft").current = 31
   recipes
   recipes twine
   ```
   → `twine (routine)`, and every rung-0 recipe you know tagged, rung 20 not; in the detail, `Teaches you: no -- this is routine work for you`.
3. TD2 live: at 30 with `mod` 40 the value is 70, and twine is still untagged:
   ```
   @py self.skills.get("craft").current = 30
   @py self.skills.get("craft").mod = 40
   recipes
   ```
4. The help:
   ```
   help craft
   help recipes
   ```
   → each has one paragraph on routine work, with no number in it; `help craft` shows the gated command's text (`CmdCraftGated`), not the contrib's.
5. Clean up:
   ```
   @py self.skills.get("craft").mod = <mod from step 0>
   @py self.skills.get("craft").current = <current from step 0>
   ```

## 18. The launch minimum — activity log, registration, moderation

From `docs/PolishedWorld_Launch_Minimum_Decomposition.md` (§12 has every task's record; each task's *Shipped* line has what the build changed); merged 2026-11-04 as `df0dc4e`, tagged `alpha-20261104`. The protocols below are the ones run during the launch-minimum sessions, at home (L2.2–L3.1) and at work (L3.2–L4.2b), written here in the form they were run; where a step was not run in game, the unit test that carries it is named. L4.1's commands and their exact outputs live in `docs/PolishedWorld_Alpha_Runbook.md`, which was written from that run, so they are not repeated here.

### 18.1 Reading the activity log in a protocol

- **The file** is `server/logs/activity.jsonl` (gitignored). Read one line with `tail -n 1 server/logs/activity.jsonl` after each step, or the whole file with `python -m world.activity_report server/logs/activity.jsonl`, which needs no running server.
- **Never run `evennia test` while a protocol reads the dev log** (lesson 215). Tests that pass a site without `ActivityLogMixin` write fixture lines into the developer's own file — actor `#6`/`Char`, game-year 229 — by decision (L2.2's isolation option (a); the instance runs no tests). It happened twice during the sessions. The order that works: tests first, then `rm server/logs/activity.jsonl` if a clean file is wanted, `evennia reload`, then the protocol. *(Rev 36: seen again at DL-T6, 2026-12-04 — the protocol ran at work while the suite ran, and the log carried four `crumble` lines from the fixtures, `["#9", "oldcorpse"]`, game year 229, `"owner": null`, between its own. The nine classes that crumble without the mixin are named in §34.2. The decision stands; the order above is the remedy.)* *(Rev 38: seen again at PJ-T26a, 2026-12-12 — the suite at work wrote 548 fixture lines into the work log; the protocol was read after its `OK`, as the order above has it (§36.3).)*
- **Read before and after, never absolute counts.** A dev log carries old protocol and fixture lines. The report's month key is `"YYYY-MM"` with a zero-padded year, so fixture lines (`0229-xx`) and live lines (`0001-xx`) sort into different rows.
- **Line shapes, as the protocols showed them.** Every line has `ts`, `gt {year, month, day, hour}` (1-based display values), `kind`, `actor [dbref, key]` and `room`, then:

| kind | written by | fields |
| --- | --- | --- |
| gather | `forage`, `harvest` *(Rev 51: and a cast)* | `command`, `node`, `prototype`, `yields` (list), `success`; harvest also `part` (on a clean take and a botch, not on a plain failure) *(Rev 51: and `fish`, one line a cast, written when it ends: `node`; `prototype`, the species, or null when none was hooked; `success`; a landed fish has `species`, `length_cm`, `weight_kg` and `damage`, and every other cast `spent`, the worm and with it the line when that is lost. A cast that a `reload` or a log-out ended writes none)* |
| craft | `post_craft` *(Rev 48: and `build fire`, and the drying rack when a piece gets dry)* | `recipe`, `consumed`, `product`, `quality`, `tier`, `duration` *(Rev 48: a fire and a dried piece have `quality`, `tier` and `duration` null; the actor of a dried piece is who hung it, or the rack, and it has `in_room`, where the rack stands)* |
| dismantle | `disassemble` | `target`, `recipe`, `learned` |
| repair | `repair` | `item`, `consumed`, `tier`, `before`, `after` |
| knowledge | `inscribe`, `scribe`, `learn` ×3 | `verb` (inscribe/scribe/learn/teach), `recipe` (scribe: a list), `medium` (scroll/book/lesson), `carrier` or `counterpart`; inscribe and scribe `consumed`; scribe `condition`; a book's `crumbled` |
| trade | `_finish_and_clear` | `part_a`, `part_b` (`[dbref, key]`), `a_items`, `b_items` (keys), `a_copper`, `b_copper` (agreed gross); the actor is `part_a` |
| work | `_finish_task` | `task`, `copper`, `treasury` (paid path only) |
| consume | `eat`, `drink` *(Rev 48: and `feed fire`)* | `verb`, `item`, `gauge`, `delta` (the gain after the clamp); drink `charges_left` *(Rev 50: from a bucket it falls by four a draught, one drunk and three spilled; a fill and a `pour` write no line)* *(Rev 48: eat `stage`, *fresh* or *turning*; `feed` has `verb` and `item` alone)* |
| crumble | `Corpse.crumble` *(Rev 48: and `Food.crumble` and `Fire.crumble`)* | the corpse is the actor; `owner` (id or null), `lost` *(Rev 48: three things write the kind, each its own actor, told apart by their fields: a corpse as here; a food `stage` and `in_room`; a fire's ash `put_out_by`, the weather or null, and `hours_lost`)* |
| improve | `attempt_skill_improvement` | `skill`, `old`, `new`, `xp` (only when a tick fired) |

### 18.2 L2.2b — the circulation sites (home, 2026-11-01)

`tail -n 1 server/logs/activity.jsonl` after each step.

0. `inventory` (lesson 71).
1. **Eat.**
   ```
   @py f = evennia.create_object("typeclasses.consumables.Food", key="logbread", location=me); me.traits.hunger.current = 50
   eat logbread
   ```
   → `kind` consume, `verb` eat, `delta` 20.
2. **Drink.**
   ```
   @py d = evennia.create_object("typeclasses.consumables.Drink", key="logskin", location=me); me.traits.thirst.current = 50
   drink logskin
   ```
   → `verb` drink, `delta` 15, `charges_left` 4.
3. **Improve**, the unit test's own expression:
   ```
   @py me.attempt_skill_improvement("craft", {"success": True, "result": "success", "crit_score": 0})
   ```
   → `kind` improve, `skill` craft, `xp` above 0 (the run: `old` 20, `new` 21, `xp` 4). Run the same line again at once: the cooldown writes nothing, and `tail` shows the same line.
4. **Crumble.**
   ```
   @py c = evennia.create_object("typeclasses.corpse.Corpse", key="logcarcass", location=here); c.db.death_time = 1; evennia.create_object("typeclasses.objects.Object", key="logtrinket", location=c, home=here)
   harvest logcarcass
   ```
   → the corpse crumbles; the line's `actor` is the corpse, `lost` `["logtrinket"]`, `owner` null.
   *(Rev 46: the line stands as it was run on 2026-11-01. Since the decay clock (`ccefc03`) a body's age is its record's, started when it is made, and `death_time = 1` ages it by nothing, so the harvest would not crumble it. Today the body is aged with `decay.age_by(c, 144)` before `harvest`, after `from world import decay`, as the suite's three such tests do with 1 000 hours since DK-T3 (§42.2).)*
5. **Trade** needs a second account and **work** a Treasury; at home neither existed, so both were left to their unit tests (`TestTradeIsLogged`, `TestPaidWorkIsLogged`, `TestDryWorkWritesNothing`) and taken later in game: work at work during L3.1–L3.2 (`work candles`: the report's `work` 1 → 2, 25 copper), trade in L4.1 (a length of twine for 5 copper, the price list's first row).
6. `wc -l server/logs/activity.jsonl` → 4. `git status` clean.

L2.2a's protocol (forage, harvest, craft, dismantle, the knowledge sites) wrote five lines the same way; each of its ten sites is carried by its own `Test…IsLogged` class and by `TestSiteCensus`.

### 18.3 L2.3 — the report (home, 2026-11-02)

Tests first; then `rm server/logs/activity.jsonl`, `evennia reload`; then in game `forage` and `eat` one food; then

```
python -m world.activity_report server/logs/activity.jsonl
```

→ two lines, both in month `0001-02` (the live clock), no malformed lines. This run found the month-order bug before the push: unpadded keys sorted `"10-01"` before `"9-13"`, which the fixture's years 229/230 could not show (lesson 218).

### 18.4 L3.1 — worn clothing leaves the body (home, 2026-11-02)

**R** is the reading, the same expressions the tests use, and it reads without recomputing:

```
@py b = me.buffs.get("cold_stress"); from world.thermal import worn_warmth; self.msg(str((worn_warmth(me), b.stacks if b else 0)))
```

1. `inventory` and `look`: no other hood (lesson 71).
2. Pin the room cold and set the baseline:
   ```
   @py here.db.thermal_regime = "cold"
   @py from world.thermal import apply_thermal_stress; apply_thermal_stress(me)
   ```
   **R** → `(0, 4)`.
3. `spawn hood`, `get hood`, `wear hood`; **R** → `(1, 3)`.
4. `drop hood`; **R** → `(0, 4)`. **The receipt**: without the hook the stacks read 3 until the next tick — `worn_warmth` drops on its own, the stacks do not.
5. `get hood`; `inventory` shows it carried, not worn.
6. **Give to a statue** (no second login needed: `CmdGive` does not check puppeting, lesson 224). Note where the statue stands, then bring it:
   ```
   @py self.msg(str(me.search("Test2", global_search=True).location))
   @tel Test2 = here
   wear hood
   give hood to Test2
   @py t = me.search("Test2"); from world.thermal import worn_warmth; h = me.search("hood", candidates=t.contents); self.msg(str((worn_warmth(t), h.db.worn, h.dbref)))
   ```
   → `(0, False, #N)`; **R** → `(0, 4)`.
7. Clean up: `@tel #N = me`, `@tel Test2 = <the place from step 6>`, `@py here.attributes.remove("thermal_regime")`.

The covering layer and the trade guard are carried by `TestCoveringLayerLeaves` and `TestTradeRefusesWornGarment`.

### 18.5 L3.2 — `recipes` splits by what you can craft (work, 2026-11-03)

1. Read Craft first and keep the numbers: `@py self.msg(str((me.skills.get("craft").current, me.skills.get("craft").mod)))`.
2. Move `.value` with `mod` (the floor reads `.value`) to put known recipes on both sides of their floors, and read `recipes` at each: recipes at or below the value stand under *Recipes you can craft:* with no floor note; the rest under *Recipes you know but cannot craft yet:* with `(needs Craft N%)`; `(routine)` only in the first group.
3. `recipes weaving` → the heading *Weaving recipes you know:* (L3.2b).
4. `help recipes` → the paragraph on the two headings.
5. **Restore `mod` to the value step 1 read**, not a value shown later (lesson 223 — the run set 20 where step 1 had read 0, and had to set it again).

### 18.6 L3.3 — the scroll seed (work, 2026-11-03)

1. **Check the seed tag first** (lesson 227): `@py from world.seeding import find_seeded; self.msg(str(find_seeded("alpha.room.temple")))`. On the work DB it was `None` — a hand-built temple — so the area was seeded in this run (backup first: `sqlite3 server/evennia.db3 ".backup $HOME/evennia-pre-L3.3.db3"`).
2. `@py from world.seeding import seed_world; self.msg(str(seed_world()))` → the scrolls entry `created: 15` (the run: rooms, nodes, … and 15; Old Temple `#120`).
3. `look scroll of tent` → the recipe block (4× cloth, Craft 60 %, 45 s): the stamp holds.
4. A second `seed_world()` → scrolls `{'created': 0, 'skipped': 15}`.
5. `learn` the tent scroll → *the scroll crumbles away*.
6. A third `seed_world()` → still `created: 0`, and `look` shows fourteen scrolls: the ledger, not the tag, keeps the learned scroll out.
7. `@py from world.seeding import reseed_scroll; self.msg(str(reseed_scroll("tent")))` → `scroll of tent`; the same line again → `None`.
8. The report: month `0001-02` gained `knowledge 1` (the `learn`); a test run in between had added three fixture lines in `0229-02` (lesson 215, again).

### 18.7 L4.1 — the runbook's live run (work, 2026-11-03/04)

**Three clients**, each `telnet localhost 4000` in its own terminal: **G** = the Developer account (logged in throughout part C), **W** = `warden` (Admin), **T** = `tester` (player). Rules: no `evennia test` between A4 and E1 (lesson 215); every refused login from 127.0.0.1 counts against `LOGIN_THROTTLE` (five per five minutes), so the protocol made only two — type passwords right, and on *Too many login failures* wait five minutes.

- **A — the shell, nothing changes:** `sqlite3 --version`; `.backup` to `~/evennia-pre-L4.1.db3`; `PRAGMA integrity_check` → `ok`; the report and `wc -l` as the before-reading (64 lines).
- **B — accounts, as G:** `Account.create` with a weak password → `(None, [...])` with the validators' texts; then `warden` (`permissions=["Admin"]`), `tester` and `scratch` → `(account, [])`; `@accounts`. Log W and T in; both meet chargen. `Account.create` had already made each character as a statue in Limbo.
- **C — moderation:** `ban` from W is refused (*Command 'ban tester' is not available*): Developer-locked, and the receipt is the refusal. `wall`, `boot`, `ban <name>:<reason>` then `boot`, the refused login, `bans`, `unban 1`; `ban tester : smoke` with spaces stores `'tester '` and T logged straight back in (lesson 228); `ban/ip 127.0.0.*` refuses new local logins while G and W stay connected — **never let go of G in part C**; `@accounts/delete` from W refused inside the command, from G it deletes the account and leaves the statue. `channel/boot` crashed (Evennia Ref §16.5).
- **D — the economy and the trade:** `@economy`, `@economy audit`; a trade between G and T, a length of twine against 5 copper.
- **E — after:** the report and `wc -l` again: 64 → 66 lines, knowledge 11, trade 1, and the first price row.

Every command's exact output is in the runbook (§1–§5); none was copied from a docstring.

### 18.8 L4.2 — `help alpha` and the connection screen (work, 2026-11-03)

1. Disconnect and reconnect several times (the run: seven): the connection screen is whole every time and always carries the line *This is a closed alpha — read `help alpha` after you log in.* A second, partial screen on some connects would mean a public string in the screen module (Evennia Ref §16.6, lesson 229).
2. At the login prompt, before logging in, any text is a username: `help alpha` there prints *Registration is currently disabled.* — the command is typed **after** login (lesson 230).
3. Logged in: `help alpha`, `help cohort`, `help contract` → the same entry; `help death` → the death contract, which `help alpha` points to.
4. `pub <message>` → the Public channel answers, as `help alpha` tells players to use it.

### 18.9 L4.1b — the automated-player filter (work, 2026-11-04)

The runbook's §9 holds the filter line; this is how it was proved. With `tester`'s character `#168` listed (a stand-in for an automated account — it had played the trade and a `learn`):

1. Before: `wc -l` (66), `grep -c '"#168"' server/logs/activity.jsonl` (2), and the report.
2. Run §9's filter into a copy. In zsh with `interactivecomments`, an unquoted `#168` is a comment: dbrefs are always quoted.
3. After, on the copy: 64 lines; `grep -c` → 0; the report: trade 1 → 0 **and its price row gone**, knowledge 11 → 10, malformed 0 in both. Predict a dropped line's effect in every view of the report, not only the line count (lesson 235).

### 18.10 L6.3 — on the box (home, 2026-12-20)

Run on `pw-alpha` on `alpha-20261220` from the home machine, with four clients: **G** = `G0dlet` and **S** = `steward` (Admin) in the web client on the computer, **P1** = `smoke1` and **P2** = `smoke2` on two phones. Every step was run first in the sandbox on the tag, from a fresh database. The commands and their outputs are the Alpha Runbook's (§1–§4, §9, §11; Rev 36); the run's record is Launch Minimum L6.3's *Shipped (Rev 8)* line.

1. **The unit, before and after** anything that reloads: `systemctl show evennia -p ActiveEnterTimestamp -p NRestarts -p MainPID` as `adam`. `evennia reload` restarts the Server, and the unit's main PID is the Portal's, so all three read the same (`08:23:10 UTC`, `17739`, `0`).
2. **The scrolls**, counted by their seed tags, not by reading `look`: `@py self.msg(str(__import__("collections").Counter(o.location.key for o in __import__("evennia").search_tag(category="seed") if any(t.startswith("alpha.scroll.") for t in o.tags.get(category="seed", return_list=True)))))` → `Counter({'Old Temple': 20})`.
3. **Accounts** from a file the server reads (runbook §1), the dbref line read before the first login.
4. **Moderation**: S's `ban` refused, S's `boot`, G's `ban <name>:smoke` with the name read inside the quotes, the banned login refused after its password (the text comes from `authenticate`), `bans`, `unban 1`, a login again.
5. **The smoke test**, read as a before and an after: `wc -l server/logs/activity.jsonl` and the report's census line, then the report whole. Steps that trip: `forage` waits 60 s between attempts and yields one fibre; `craft twine from 1-fiber, 2-fiber, 3-fiber` — three `plant fiber` ask to be narrowed; `eat` is refused while hunger is full, which a character is until its first survival tick; `trade` names its party by appearance, so two test characters need appearances that differ (in the sandbox both were *a lean, red-bearded man*; lesson 470); `get` before `learn`. The death is a staff line on the door a blow takes, `apply_health_damage(100, location="all")`, cause `unknown`. On the box the steps wrote ten lines in seven kinds, as in the sandbox.
6. **The audit** after: `OK (delta 0)`.

## 19. In-game reports (`ingame_reports`)

*(BACKLOG *In-game bug, idea and player reports*, DONE; code `commands/report_commands.py`, `Account.at_post_login`, `world/report_export.py`; tests `tests/test_report_commands.py`. The Evennia findings behind it are Evennia Ref §17.)*

### 19.1 What the tests read, and what they must not

- **File through the real cmdhandler.** `char1.execute_cmd(line, session=self.session)` runs merging, so a test of "`bug` works inside chargen" proves the cmdset reaches the menu. `.call()` skips the merge and the locks, and would pass with the cmdset on the wrong priority.
- **Read locks from the reader's side.** Who can read a report is read with `msg.access(account, "read")` and, for staff, from the staff menu's own node: `menu.menunode_list_reports(account, "")` with `account.ndb._evmenu = SimpleNamespace(hub=hub)`. Access to `manage` is `Command.access(account, "cmd")`. Each of the three locks has its own reader that a mutation turns: the Admin `warden` (a Developer bug lock empties its list), a Builder (upstream's Builder idea lock lets it read), and a plain player (an `all()` lock).
- **EvenniaTest logs in.** Its `setUp` goes through `SESSION_HANDLER.login` (`utils/test_resources.py:244`), so `at_post_login` runs in every test: "the login put the cmdset on the stack" needs no call of its own, and a test that calls `at_post_login` again sees one `log_trace` from the fixture's missing default channel beside its own. Count the trace calls that carry your text, not all of them.

### 19.2 The protocol, as run (work, 2026-11-05)

Three clients: G = `G0dlet` (Developer), W = `warden` (Admin, `#167`), C = `tester` (`#168`), later `probe`.

0. After `evennia reload`, C, still connected from before: `bug before relogin` → *Command 'bug before relogin' is not available.* The cmdset arrives at login, never at a reload. All three log out and in.
1. C: `inventory`, `bug the well is dry`, `bug me = testing a bug with a target`, `idea rope bridges over the river`, `ideas`, `report warden = protocol test, please ignore`; then `ooc`, `idea an ooc idea`. Each answers *Your report has been filed.* or *Thank you for your suggestion!*; `ideas` lists the idea with its time.
2. G: `@py from typeclasses.accounts import Account; r = Account.create(username="probe", password="..."); self.msg(str(r))` → `(probe(account#6), [])`. C logs in as `probe` and meets chargen at *Spent 70 of 80*; `bug stuck in character creation` → *filed*; then `str 12` → *Spent 72 of 80.* The menu answers after the report.
3. W: `manage bugs` lists the three bugs. Open the one with a target, *Mark as in progress*, `q`. Then `manage ideas` (2) and `manage reports` (1).
4. G: `@py from world.report_export import export_reports; self.msg(str(export_reports()))` → `('…/server/logs/reports-20261105T173947Z.jsonl', 6)`. In the shell, `cat` it: six lines, oldest first; the targeted bug carries `"status": ["in progress"]` and `"target": [["#168", "tester"]]`, the player report `[["#3", "warden"]]`, and no line carries `report` as a status.

**Three predictions that missed, all at step 3.** The detail line read *by tester(account 4) about stone statue of tester*, not *by tester about tester*: the menu prints senders with `str()` (`menu.py:145`) and targets through `get_display_name(caller)` (`:148`), which is the project's own `Character.get_display_name`, and `tester` was logged out, so a statue. The tag line read *in progress and report*: the menu shows every tag (`:146`), the contrib's creation tag included; only the export leaves it out. Predict a menu's output through the project's overrides of the hooks it calls.

### 19.3 Reading the menu

- A list is cached in `ndb` when it is first shown (`menu.py:41`): a report filed while W has the menu open appears after `q` and `manage <type>` again.
- `manage reports` is the **player** reports (`reports.py:117`). Bugs and ideas are `manage bugs` and `manage ideas`.
- The export reads every hub with a type's key and never creates one; the menu does create (`_get_report_hub`), so the first `manage <type>` of an unused type leaves an empty hub behind, which is harmless.

## 20. The dev board (`/board/`)

*(BACKLOG *Public dev board*, DONE; code `web/website/views/board.py`, `web/templates/website/board.html`, `web/templates/website/_menu.html`; data `docs/board.md`; tests `tests/test_dev_board.py`. The template findings are Evennia Ref §18.)*

### 20.1 What the tests read

- **The file through a patched global.** The view reads `board.BOARD_PATH` inside `get_context_data`, so `patch.object(board, "BOARD_PATH", tmp_path)` points every request at a test file. A path bound at import (a default argument, a module-level `read_text()`) would ignore the patch, and the per-request tests would read the real file.
- **Per request, from the response.** `self.client.get("/board/").context["columns"]` is the parsed board of that request; writing the file between two GETs and comparing the two contexts is the test of "no `reload`". A mutation that caches the first read fails it.
- **The shipped file as data.** `TestShippedBoard` counts the top-level bullets in the real `docs/board.md` and requires every one to reach a column. A heading typo (`## Inprogress`) closes the column and drops its cards silently; the count catches it on the commit that moves a card.
- **A surviving mutation can mean a fixture gap.** `if card:` → `if True:` first survived: the fixture's empty bullet was a bare `-`, which never passes the `"- "` bullet test and so never reaches the guard. The line was live; the data never arrived at it. The fix is a test with `"- \n"` written as an escape, so the source has no trailing blank for `git diff --check` to flag.
- **No login, stated by the test.** `test_renders_cards_without_login` calls `self.client.logout()` before the GET, so it holds whatever the fixture's client carries; a `LoginRequiredMixin` mutation turns its 200 into a redirect.

### 20.2 The protocol, as run (work, 2026-11-05)

0. `evennia reload`.
1. `http://localhost:4001/board/` → *Dev board*, Planned 4, In progress 1, Done 10. The browser was logged in as staff (the menu showed *Admin*), so this step did **not** prove the page needs no login; step 4's `curl`, which sends no cookie, and `test_renders_cards_without_login` do.
2. `http://localhost:4001/` → Evennia's links, then *Dev board* last: the extending `_menu.html` keeps the parent's block.
3. Move `- Combat` from Planned to In progress in `docs/board.md`, reload the browser page only → Combat under In progress. `git --no-pager diff docs/board.md` showed the one move; `git restore docs/board.md`; `git status -s` showed only `server/conf/settings.py`.
4. `mv docs/board.md docs/board.md.off`; `curl -s -o /dev/null -w '%{http_code}\n' http://localhost:4001/board/` → `200`; `curl -s http://localhost:4001/board/ | grep -c "Board unavailable"` → `1`; `mv` back, and the cards returned without a reload.
5. In game, `help alpha` → its last paragraph names `/board/`, after the reports paragraph.
6. Full suite, after `git --no-pager stash list` and `git --no-pager diff --stat` (only `settings.py`): 1159, `FAILED (failures=2)`, exactly the two treasury tests the local `TREASURY_DBREF` line fails.

## 21. The asset pipeline (`art/tools/assetpipe.py`)

*(Webclient decomposition W2.1–W2.4; code `art/tools/assetpipe.py`, tests `art/tools/test_assetpipe.py`; what it enforces is the style guide §10. The pipeline is offline tooling: the game server never imports it.)*

### 21.1 Running it

- **Tests run outside `evennia test`,** which never sees `art/`: `python -m unittest discover -s art/tools` from the repository root, with Pillow from `art/tools/requirements.txt` in the venv. 32 tests on `main` after W2.4; 43 on `feature/webclient` after W2.3. *(Rev 23)* 46 on `main` after the visual pass: the picture rules (`room_` at 96×54, no `#FF00FF` in a `banner_` or `room_` file) and the four UI families in `TestPublishedUpToDate`. A full-suite receipt for a branch that touches the pipeline is therefore two lines: this one, and the suite's.
- **Publishing is three commands,** in this order, after any change to a body master: `validate` the masters, `clean art/body/body_base.png --out web/static/polishedworld/characters/body`, `split-body --out web/static/polishedworld/characters/body`. `TestPublishedUpToDate` regenerates both into a temporary folder and compares pixels with what is committed, so a master committed without re-running the pipeline fails a test.
- **The browser check needs the shell's `evennia reload`.** Only the launcher runs `collectstatic` (Webclient decomposition §3), and static files are served from `server/.static`; the in-game `reload` leaves the old file in place. Then open `http://localhost:4001/static/polishedworld/characters/body/body_base.png` (work machine, W2.2: the eight files were served).

### 21.2 What the tests read

- **Images are built in a temporary folder,** pixel by pixel, except `TestRealMasters` and `TestPublishedUpToDate`, which read the committed files. A fixture is a few pixels on a magenta canvas of the prefix's native size.
- **The contrast formula is pinned by the palette.** `TestContrast` recomputes every `contrast_panel` figure in `palette.json` and compares at two decimals; a formula that drifts from the one the palette was written with fails 27 subtests, not one.
- **The edge rule's three cases each have a fixture that reaches only that case** (W2.3): a dark pixel on a side edge fails, the same pixel with background only at a corner passes, and a pixel whose only background contact is the image border fails. The border fixture first had magenta above and below its pixel as well, so the border never decided anything and mutation WM3 (*the border is not background*) survived; with figure on three sides the border is the only contact, and WM3 is killed. Same shape as §20.1: the line was live, the data never reached it.
- **The threshold is the palette's.** `test_threshold_is_the_palettes` validates with `dataclasses.replace(palette, edge_min_contrast=…)` at 1.0 and 10.0, so a hard-coded 3.0 fails it.

### 21.3 Receiving a master from ChatGPT (W2.3, as run 2026-11-06)

1. **Compare with the committed master pixel by pixel** before running anything: how many pixels changed, from which colour to which, whether the magenta positions are identical (if not, the zone map must change too), and whether the zone map still covers exactly the figure's pixels.
2. **Then `validate`.** On `main` before W2.3 the edge rules did not exist, so step 1 was the only check of what the brief asked for.
3. **Check the property, not the brief's procedure.** The first delivery did exactly what the brief said — recolour the dark pixels that touch the background, 156 of them — and passed every check above, but eight hair pixels at the top of the head had never had an outline and stayed at 1.35:1 against Panel. The brief described a procedure where it should have stated the property (*every edge pixel reaches 3:1*); the second brief named the eight pixels, and W2.3 turned the property into a `validate` rule so the next master is held to it by the tool.

### 21.4 Receiving a picture or icon family (visual pass, as run 2026-11-11 → 2026-11-12)

1. **Hash the delivery** and compare it with what is committed or was delivered before (`sha256sum`). A file sent again is often byte for byte the old one: the outdoor picture V2.2.1 came back inside a later review zip unchanged, which answered "is it deployed?" before anything else was read.
2. **`validate` in the repository,** never the delivery's own report, then the brief's checks the tool cannot make (edge contrast for icons, the banners' shared geometry, night by shape), each by a script or a picture.
3. **Put the master in `art/ui/<family>/` byte for byte, then republish the whole family:** `rm web/static/polishedworld/ui/<family>/*.png` and `clean art/ui/<family>/*.png --out web/static/polishedworld/ui/<family>`. `git status` must then show only the intended files in both folders: `clean` writes untouched files byte-identical, so the republish is its own receipt that nothing else moved.
4. **Red before green for data, too:** with the master replaced and the published file not, `TestPublishedUpToDate` fails with *"<name> is stale"*; after `clean` it passes. That shows the test catches a forgotten publish, not only a changed tool.
5. **Approval is in the client,** at ×1 and 200 % nearest-neighbour, in colour and greyscale, where the picture is used (a location picture beside each banner), and it is Adam's: `validate` passing is necessary, not sufficient (style guide §5 *Approval*).

## 22. The webclient

*(Webclient decomposition W3.1–W8.1; merged as `399e306`, tagged `alpha-20261111`. Code `web/static/polishedworld/`, `web/templates/webclient/`, `world/client_state.py`, `world/room_text.py`; Python tests `tests/test_client_state.py`, `tests/test_room_look.py`, `tests/test_webclient_template.py`, `tests/test_webclient_theme.py`, `tests/test_time_command.py`; JavaScript tests `tests/js/`. What the client relies on in Evennia is Evennia Ref §19.)*

### 22.1 The JavaScript tests (Node)

- **Run them outside `evennia test`,** which never sees `tests/js/`: from the repository root, `node --test tests/js/*.js` (Node 20 or later; the work machine has v20.20.2). 122 tests in nine files at the merge (*(Rev 23)* 142 after the visual pass, which added the `icons` and `banner` groups in `test_pw_world.js` and the `picture` group in `test_pw_room.js`) (char 14, gauge 5, inventory 9, room 12, state 21, survival 10, tabs 17, text 18, world 16). *(Rev 39: 215 in the same nine files at CL's merge, `bf8c278` — char 83, gauge 5, inventory 9, room 20, state 21, survival 10, tabs 17, text 18, world 32 — against 146 at CL's base `e8e61cb`, where char had 14; counted at CL-T12b with Node 22 in the work machine's shell. CL's 69 are all `test_pw_char.js`'s, §37.1.)* A directory argument fails on Node 22 (`node --test tests/js/` → *Cannot find module*) and a bare `node --test` finds none of the `test_*.js` files, so glob the files.
- **How a browser file is loaded.** `pw_state.js` exports its factory through `module.exports` when `module` exists, so each test builds its own store with `require(FILE).create()`. Every other file runs as the page runs it: read as text and executed with `vm.runInContext` in a `vm.createContext` sandbox that holds only the globals the file uses (`pw_state`, `plugin_handler`, `document`, `window`, `console`). Files the page loads together run in **one** context in page order — `pw_gauge.js` before the panel that reads it — so a test catches a script that depends on load order.
- **The fakes, one per kind of page contact:**
  - *a fake element whose markup sinks throw* (`fakeElement` in the panel tests): `innerHTML` and `outerHTML` are setters that throw, `insertAdjacentHTML` throws, so a renderer that writes markup fails the test that drives it, not just a static grep;
  - *a fake `pw_state`* whose `on` records `[domain, fn]`, so a test calls the renderer it registered;
  - *a fake `window`* (W6.1, `test_pw_text.js`): `matchMedia` returns a query object with `matches`, `change` listeners and a `fire(now)` that flips it; `localStorage` is a store with `readThrows`/`writeThrows` options and a `writes` list, or a getter that throws (a browser that refuses storage);
  - *a fake page with focus and key counters* (W6.2, `test_pw_tabs.js`): elements record `page.focused` on `focus()`, and a `keyEvent` counts `prevented` and `stopped`, so a test reads how many times each was called — "stopped and never prevented" is a pair of numbers.
- **Registration is tested by the call form.** `TestCharScript.test_registers_for_char` looks for `pw_state.on("char", function`, not the bare name: the header comment names the call too, and the first version passed with the registration removed (W-M112).
- **One table, two test layers** (W5.3 lock 3B). `tests/js/fixtures/world_cases.json` holds 16 cases on period, week, month, season and year boundaries plus one fractional second, with `_calendar()`'s output; `tests/test_time_command.py` checks it against `gametime_utils` and `tests/js/test_pw_world.js` against `pw_world.js`. The case count is a literal on both sides: a loop over an empty table is vacuously green.

### 22.2 What the Python tests read

- **`ReactorMixin`** (`tests/test_client_state.py`) patches `client_state.delay` with a fake reactor **before** `EvenniaTest.setUp` builds its rooms and characters. Their creation already schedules room pushes; a send scheduled on the real reactor never runs in a test, and its pending mark (`ndb.client_state_pending`) swallows every later push of the same kind. The fixture's own sends are run, with `push` patched, and discarded at the end of `setUp`. A test then calls `self.reactor.run()`, which returns how many callbacks ran — the receipt that the deferred path executed.
- **The census.** `TestPushCensus` walks the production modules' ASTs: every push call by function, every `.location =` (each must sit in a function that pushes, or in a list of exceptions with reasons), and every write to a trait a panel shows mapped to its domain. A new site fails it until it is named.
- **A shared helper is tested with phantom values** (`tests/test_room_look.py::TestOneHelper`). Counting calls to `room_lists` stays green while any one caller uses it; patching it to answer with entries the real room does not hold (`"a phantom"`, a non-character under *Characters*) and reading **each** caller's output shows which callers read it.
- **A second session on the same puppet.** `test_look_command_answers_only_the_typing_session` gives the character a second, mocked session, takes a receipt that it is reachable (`char1.msg("receipt")` reaches it once), then runs the command and asserts it heard nothing. Without the receipt the mock could be unreachable and the test vacuous; without the second session the mutation "answer every session" (W-M143) survived.
- **Red first, and red for each test's own reason.** New webclient tests ran red against empty stubs before any code. A stub that registers nothing makes every writer test red for one shared reason, so W7.1's Node writer tests also ran against a stub that registers a renderer that does nothing: each then failed on its own assertion. A test added after the red run takes its red receipt from a mutation that removes exactly what it guards (W7.1 `test_names_are_plain`, W-M202/W-M203).

### 22.3 Running a browser protocol

- **Two browsers, two accounts**: Firefox as `G0dlet`, Chrome as `tester`. DevTools open on *Network → WS* (the socket on 4002; open a frame to read a field at its end — the list view cuts the line) and *Console*.
- **After a change, the shell's `evennia reload`, then a receipt that it took**: the new file or string is in `server/.static`, not only "the page loads". W5.4's first receipt was a 404 for both new scripts: patch applied, tests run, no reload.
- **A console receipt evaluates to one value** (`every(...)` → `true`, not a collapsed `Array(4)`), the code span holds only the expression and the expected value stands outside it, and the expression reads the exported object (`pw_state.latest`, not the factory's inner `getLatest`).
- **A predicted frame reads the sender's kwargs handling**: an `|lc` link's `{}` leaves as `{"cmdid": n}` (Evennia Ref §19.6 *msg kwargs*).
- **A width is read from `innerWidth`**, not DevTools' width field. They differed by 29 px both times it was read (W6.1: field 1200, `innerWidth` 1229; W7.1: field 361, `innerWidth` 390); the cause is not read.
- **A disconnect is `evennia reboot`**, not `reload`: `reload` keeps the Portal and the websocket, so the client's *connection closed* line never comes (Evennia Ref §19.6 *reload and reboot*). A page reload or `Evennia.connection.close()` ends the browser's login: the next connection shows the login screen (Evennia Ref §19.6 *auto-login*).
- **Stored values.** An expected `null` in `localStorage` assumes nobody wrote. When a stored value differs: clear it, reload without touching the page, and arm a trap that prints a stack on every write, after each login:

  ```
  (s => { Storage.prototype.setItem = function (k, v) { console.trace("pw write", k, v); return s.call(this, k, v); }; return "armed"; })(Storage.prototype.setItem)
  ```

  At W6.1 the first read gave `"false"` with the toggle untouched; after clearing, the trap showed only Adam's own writes, each from the toggle's `change` listener. The first `"false"` is unexplained.
- **Objects for a protocol**: start with `inventory` (lesson 71); a step that moves a number picks an object whose value moves (`enc` 0 items do not); a garment to wear needs a type without a cap (`CLOTHING_TYPE_LIMIT`, `server/conf/settings.py:210`: `undershirt` is capped at one), so W7.1 spawned an `accessory` with a unique key; `spawn` places by assignment (`building.py:4620`), so a step after it predicts no room-panel frame.
- **A tab open across a deploy keeps the old scripts** *(Rev 27, Names NM-T17)*. The server runs the new Python at once; `server/.static` keeps the old JavaScript until the shell's `evennia reload`, because the in-game `reload` does not run `collectstatic`. When a snapshot changes shape, the old `pw_room.js` writes *[object Object]* where a name should be, and no error shows. Receipt: `grep -c <new string> server/.static/polishedworld/js/<file> web/static/polishedworld/js/<file>` gives the same count for both; then hard-reload every window. A step run before the receipt does not count: run it again and read its picture on its own (NM-T17's first `recog`). *(Rev 56: a page opened after the `reload` can keep an old script too. At TH-T7 one browser lacked the panel's *Warmth* row though the server sent the new page and script, and another had it; the server sends no `Cache-Control`, so the browser's own cache is the likely cause.)*
- **A Shipped claim needs a picture of it, or "per Adam"** — and a claim about *how* something was done (Tab, Space, Enter) needs a picture of the way, not just of the result.
- **A screen reader that says nothing**: try a control page with the same markup and no project code (W8.1: `/tmp/live.html`, one `#messagewindow` with `role="log"` and `aria-live="polite"`). Silent there too → the tool, not the page. Next time, read Firefox's `about:support` → *Accessibility* → *Activated* first (BACKLOG, the Orca entry).

### 22.4 The protocols, as run (work machine, 2026-11-06 → 2026-11-11)

Each task's protocol is written out in its *Shipped* line in the decomposition; the table is the index.

| Task | What the protocol showed |
| --- | --- |
| W3.1 | ten requests, all `localhost` (websocket 101 on 4002); `jQuery.fn.jquery` `"3.7.1"`; coloured `look`; Shift+↑ recall |
| W3.2 | twelve requests, all `localhost`; the banner's spaces collapsed until `#messagewindow > div` got `pre-wrap` (fixed before push) |
| W4.1 | the four frames on login, printed as *Error or Unhandled event* until W4.3 claimed them |
| W4.2, W4.2b | five steps (step 2's item weighed 0, so `carried` did not move); then trade, craft and spawn each pushing |
| W4.3 | six steps; the frames claimed, nothing printed; after a close the next connection asked for a login (Evennia Ref §19.6 *auto-login*) |
| W5.1, W5.1b | damage 20 → 14 moved panel and `status` together in one `char` frame; `@destroy` of a worn 3-ENC shirt left 3/20 before W5.1b, 0/20 after |
| W5.2 | `eat` and `drink` moved the bars; the tick moved them without a command; panel and `status` agreed on labels; one character's push reached no other socket |
| W5.3 | panel and `time` agreed minute by minute; `weather snowing` sent one `world` frame |
| W5.4 | exit keys beside *Exits:*; a second character arriving, leaving as a statue and returning |
| W6.1 | the room-lists toggle and its storage; Enter on a text link sent one frame with `cmdid` and kept focus on the link; the `TypeError` on Enter while disconnected (BACKLOG) |
| W6.2 | steps 0–11: channel lines in *Channels*, `say`/`pose`/`whisper` in *Talk*, the *new* marks; `reload` against `reboot` |
| W7.1 | steps 1–10: carrying and wearing lists, `give` of a worn garment, stacking, `@destroy`, the drawer at `innerWidth` 390, no storage write |
| W8.1 | the Orca pass, timeboxed, fell to its fallback: Orca read no page text, the control page included |

### 22.5 The visual pass's tests and the static render

*(Visual decomposition V1.1–V3.4; tests `tests/test_webclient_theme.py`, `tests/test_webclient_template.py`, `tests/js/test_pw_world.js`, `tests/js/test_pw_room.js`, `art/tools/test_assetpipe.py`.)*

- **The theme tests read the stylesheet as text,** through `_ThemeTest`'s reader, which also sees rules inside `@media` (`TestCssReader` guards it). The pass added `TestHeadingFont`, `TestChrome`, `TestFrames`, `TestIcons`, `TestWorldIcons`, `TestPictures`, `TestGaugesAndLists`, `TestCommandLine` and `TestStockOverrides.test_connecting_box_is_hidden`; the template tests gained `TestAlphaMark`, `TestBannerMarkup`, `TestGaugeMarkup`, `TestCommandLineMarkup` and `TestSkeleton.test_connecting_block_is_empty`. Each class's docstring names the bug it pressures. Targeted run at the merge: theme 78 + template 89 = 167.
- **Every `url()` resolves,** and every published file is used: the icon and picture tests fail on a rule naming a missing file and on a file in a published family that no rule names.
- **A table shared with the server is read out of the script's file** (`_js_table` in `TestWorldIcons`) and compared with the server's own values; the Node test pins the same table as literals. Two loose literals, one per side, catch only one side's change (Lessons 300).
- **A rule that must not exist is a test too:** every `#pw-room-name` rule is free of `display` (Evennia Ref §19.7, the specificity trap).
- **The static render (sandbox pre-receipt, not the protocol).** A few lines render the real page in Chromium through Playwright: `django.setup()` with `server.conf.settings`, `render_to_string("webclient/webclient.html", …)`, static files answered through `finders.find` in a `page.route`, every `.js` refused, and the `data-*` attributes and panel text set by hand. It measures boxes, overflow and wrapping before a patch leaves. Two rules from the pass: a stylesheet served to it is served as `text/css` (a copy named `.orig` never loaded, and the measurement seemed to hold — Lessons 298), and a measurement tries the longest value the game can give, not a typical one (Lessons 297).
- **A console receipt is `JSON.stringify(…)`** of the array it reads: Firefox folds an array into `Array(3) […]` on a screenshot (Lessons 265).

### 22.6 The visual pass's protocols, as run (work machine, Firefox 159, 2026-11-11 → 2026-11-12)

Each task's protocol is written out in its *Shipped* line in the visual decomposition; the table is the index.

| Task | What the protocol showed |
| --- | --- |
| V1.1 | headings in Alegreya, tabs, ▶ and text unchanged; one font request, from the game's host |
| V1.2 | five boxes, ruled headings, the ALPHA mark and the tabs at full width; at 900 px the drawer buttons Copper-edged, the open *World* drawer opaque |
| V1.3, its fix | two faults the tests could not see: *Fatigue 0/100 exhausted* pushed its row 7 px out of the panel, and the exit arrow sat against its word; fixed before push |
| V1.4 | the green ▶ and the Copper field, a Gold edge on focus; ▶ and Enter both send, history works, one row at 900 px; the button's accessible name not read in the *Accessibility* panel |
| V3.1 | frames on sections, text area, tabs and ▶ at 100 % and 200 %; both drawers at 900 × 800 |
| V3.2 | all twelve heading and gauge icons in place, square and sharp at 200 % |
| OQ-V4 | `[929, "connecting", "block"]` before, `[900, "BUTTON"]` after; one stale reading thrown away (an inline style from the console lasts until the page reloads) |
| V3.3, V3.3b | indoors no weather row; dawn shows the day icon; the four states follow `weather`; *Year 1, Brightdawn 3* broke with *3* alone until V3.3b |
| V3.4 | banner by season at the header's right end, the location picture by `indoor`, the other seasons set by hand; none at 900 px, the picture in the drawer |
| V2.2.1 | `["room_indoor","Old Temple"]`, `["room_outdoor","Temple Clearing"]`, the drawer at 900, both sharp at 200 %, the outdoor picture beside the winter banner set by hand |
| V5.1 | the full suite on the local merge result, tree `43de079`: 1447 OK in 751 s; Node 142; art tools 46 |

## 23. The survival loop

*(Survival loop decomposition S1.1–S4.1, 2026-11-13 → 2026-11-14; merged as `98fa60e` (PR #29, tagged `alpha-20261114`). Tests `tests/test_water.py`, `tests/test_full_gauges.py`, `tests/test_healing.py`, `tests/test_fatigue.py`, and the census rows in `tests/test_client_state.py`, `tests/test_activity_log.py` and `tests/test_encumbrance.py`. What the code does is Evennia Ref §20 and the decomposition's locks.)*

### 23.1 Running the neighbours

- **The three census tests run with every task**, whatever the task's own file imports: `TestPushCensus` (`tests/test_client_state.py`; every push, every gauge write and every `.location =`), `TestSiteCensus` (`tests/test_activity_log.py`; every activity-log call site) and `TestRollCensus` (`tests/test_encumbrance.py`; every physical roll). A new call breaks a census its own module never touches: S1.1's `TestSiteCensus` was red from `4f35175` until S1.3's run found it (`625c9eb`).
- **The command spells out its runner:** `evennia test --settings settings.py --testrunner server.test_runner.ForkTestRunner --parallel auto tests.test_fatigue …`. `--parallel auto` without the runner does not run (§13). The `pwtest` alias (§13) was not defined at work during the survival loop's sessions, and a `grep` on its output printed nothing at all: an empty filtered output is not a result (lesson 28).
- **A default changed for everyone is counted against the tests that start there.** New characters have 100 in every gauge, so S1.2b's refusal at a full gauge met four tests, one of which would have passed on the refusal. Count them before the lock, and give each fixture the value its test needs.
- **The suite at the merge:** 1607 `def test_` under `tests/`, `Ran 1607 tests in 681.073s`, `OK` on the merge result at work; Node 142, unchanged since the visual pass (§22.1; S3.1 changed `tests/js/test_pw_survival.js`'s words, not its count); the art tools' 46 (§21.1) not run, since nothing under `art/` changed.

### 23.2 What the tests pin

- **Readers on old characters.** Characters made before S3.1 keep their stored fatigue `descs` (keys 0/20/40/60/80/95), and `fatigue_desc()` reads the level table instead. The reader tests run on the old `descs` and first assert that the old path says another word there (S3.1, lock F1), so a reader that fell back to `trait.desc()` fails.
- **Rolls are pinned at `randint`.** The awake tests and the collapse roll are driven with a pinned d100 (`97` fails, `1` passes), and a protocol pins the same way from `@py` and ends with `mock.patch.stopall()`, read back as the bound method (S3.3).
- **Clamps and returns.** A gauge's write clamps silently (Evennia Ref §20), so a mutation past max is killed on `accrue()`'s return value, not on the trait (SL-M17).
- **The clock is read by its two fields.** `db.awake_seconds` and `db.awake_tests` are asserted together: a rolled hour is not rolled again (SL-M27, five unit tests).
- **A mock is read from the mock.** A helper that reads `char.method.call_args_list` after the `with` has closed reads the real method; keep the patcher's object and read `call_args_list` from it (S3.3–S3.4).
- **A pure constant goes green against a stub with the same value.** `RESPAWN_AT`'s pin is not a red-before-green receipt; the rule it guards is (S3.5).

### 23.3 Building a protocol for the loop

- **A "nothing happens" step starts where the opposite would show.** At full health `accrue` zeroes either way, so S2.2's first logout under *Dehydrated* proved nothing; it was run again from 18/20, and the receipt was the counter standing still to the second.
- **Fill with a margin.** The tick's game seconds are 2399 or 2400 (Evennia Ref §20), so a counter is set to its interval − 1 or − 60, not to the unit test's − 2400.
- **A reload takes the warnings' baseline with it.** After a `reload` the first check only takes a baseline; a step that predicts *You feel …* runs one tick first (S3.4).
- **Predict from the protocol's own start.** The wake read 45, not 41: the protocol started at 0 and rose by `rest`'s fives, the unit test at 36 (S3.4).
- **A step that says "X should be Y" prints X.** S3.3's repeat printed the clock but not `awake_tests`, so *a rolled hour is not rolled again* has no in-game receipt.
- **Log staff out.** The survival tick runs on every puppeted character: G0dlet died between sessions, and `tester`, left logged in overnight, ran the whole loop unpinned (S3.4). Runbook §10 has the same rule for the instance.
- **Order with the suite.** A protocol that reads the activity log runs with no suite running (§18, lesson 215): S1.1's log carried one fixture line from a parallel run.

### 23.4 The protocols, as run (work machine, 2026-11-13 → 2026-11-14)

Each task's protocol is written out in its *Shipped* line in the decomposition; the table is the index. G0dlet at Brook (`#123`) unless a row says otherwise.

| Task | What the protocol showed |
| --- | --- |
| S1.1 | thirst 10 → 55 → 100 at the spring, then *You aren't thirsty.*; `drink water` and `drink spring` both drank; *Drink from what?* in Temple Clearing; `consume` lines with delta 45 and no `charges_left` |
| S1.2 | a skin filled `fresh`; `@set` to `brine`, refused at the spring; `empty`, then *already empty*; five draughts to *runs dry*, the kind gone; found: the skin drank at thirst 100 (OQ-S6) |
| S1.2b | at 100 *You aren't thirsty.* and *You aren't hungry.*, nothing spent; at 99 one draught, one meal |
| S1.3 | a skin from before read 100 %; a fill, 92 %; at 8 and filled, 0 % in red, still a draught; the next dip split it; `repair` → *You can't mend waterskin.*, cloth and twine kept |
| S2.1 | 18/20 and the counter at the interval − 1; the first tick only stamped; the second healed once, *Your wounds ache a little less.*, 19/20 in the panel, 2399 game seconds between ticks |
| S2.2 | about 46 s away → the line once at login, 19/20; away under *Dehydrated* from 18/20 → no line and the same read to the second |
| S3.1 | fatigue 0 → *debilitated (-50% to physical tests)* in `status`, `sheet` and the panel; 35 → *wearied*; 100 → *fresh*; the warning at 60, silent at 61 and 59 |
| S3.2 | `physical_modifier()` −50, −30, 0; overloaded at 0 → −70; a craft at 40 went through |
| S3.3 | the tick no longer lowers fatigue; `rest` to full → `(100, 0, 0)`; an hour past the day → one real roll; a pinned 97 → the line, *You feel winded.*, `(80, 2)` |
| S3.4 | a pinned fall → the line and `tester` hearing it; walk, drink and empty refused, `say` heard; the wake at 45; a reload kept the collapse; `rest` to full → `(100, 0, 0)` *(Rev 59: since `68ea5e9` a collapse lets go at the first point, 15 seconds on the ground, and `rest` stops at 80; §51)* |
| S3.5 | a death → the line with *Rest mends the weariness that comes with it.*, no *You feel*; respawn at 40, clock 0, `fatigue_rate` 125; `help death` with the sentence; after the buff, still 40 *(Rev 59: since `68ea5e9` the sentence is* Sleep mends the weariness that comes with it.*)* |
| S4.1 | the full suite on the local merge result, tree `2271ab3`: 1607 OK in 681 s; Node 142 |

## 24. Arrival

*(Arrival decomposition AV-T1–AV-T5, 2026-11-14; merged as `185a47a` (PR #30, tagged `alpha-20261114-2`). Tests `tests/test_arrival.py`, the arrival classes at the end of `tests/test_chargen_menu.py`, two tests in `tests/test_work_command.py::TestTaskTable`, and one census row in `tests/test_client_state.py`. What the code does is Evennia Ref §21 and the decomposition.)*

### 24.1 Running the neighbours

- **AV-T1:** `tests.test_arrival tests.test_client_state tests.test_seeding tests.test_chargen_menu tests.test_death_contract tests.test_rest` — 206 OK. The census (`TestPushCensus`, §23.1) is why `test_client_state` is there: `arrive()`'s two `push_room_soon` calls are a row in `SITES`, and mutation AVM4b (the pushes removed) is killed by the census as well as by the push test.
- **AV-T2:** those six plus `tests.test_chargen tests.test_chargen_help tests.test_chargen_launch tests.test_professions` — 281 OK.
- **AV-T3:** `tests.test_work_command` — 79 OK.
- **The merge:** 1635 `def test_` under `tests/`; `Ran 1635 tests`, `OK` on the local merge result, `"#10"` stashed (§13). In the sandbox, the same suite with `"#10"` appended stopped in a worker on *An Account with the name 'TestAccount' already exists* (BACKLOG, the dbref-failures entry). Node and art not run: nothing under `web/` or `art/` changed.

### 24.2 What the tests pin

- **A seeded database in a test:** `seed_world(limbo=self.room1)`, as `tests/test_seeding.py` does, then `find_seeded(seed_data.ARRIVAL_ROOM)`. `room1` stands in for Limbo and is every fixture character's `home`, so "`home` untouched" reads `room1`.
- **The shipped closing `look`.** `_MenuFixture` builds its menu with `cmd_on_exit=self.on_exit`, `None` unless a class sets it; `TestArrivalFirstScreen` sets `"look"` and asserts the temple's key appears once, after *Your character is made*. With hooks on the move it would appear twice.
- **Order inside `node_done`:** `client_state.push` patched with a side effect that records `obj.location` at call time; the last call must see the temple (AVM6).
- **A miss that is caught must say which way it was caught.** `arrive()` turns any exception into `None`, so a mutation that raises on a miss also returns `None`; the unseeded test reads that `log_warn` was called once and `log_trace` not at all (AVM3).
- **"well" as a word.** The Brook's own text has the spring *wells up*, so the chore test matches `\bwell\b`, not a substring.

### 24.3 The protocols, as run (work machine, 2026-11-14)

**AV-T2, two clients.** S = staff (G0dlet) in the webclient; N = the newcomer's client.

1. S: `@py from typeclasses.accounts import Account; a, e = Account.create(username="arrivaltest3", password="…"); self.msg(str((a, e)))` → `(arrivaltest3(account#9), [])`.
2. S: `@py from evennia import search_object; c = search_object("arrivaltest3")[0]; self.msg(f"{c.location} {c.home} {c.db.chargen_complete}")` → `Limbo Limbo False`.
3. S: to the Old Temple (`#120`); the look lists no awake character (`arrivaltest2`'s statue is among the things).
4. N: log in, the menu as a tanner. After *Your character is made.*: *Old Temple*, its description, exits and contents, once; no Limbo text.
5. S, typing nothing: the room panel lists `arrivaltest3`; no line in S's text (AV8).
6. S: step 2's line with `{c._get_respawn_location()}` → `Old Temple Old Temple Old Temple`.
7. S: the same for `arrivaltest`, made before the slice → `Limbo Limbo Limbo` (AV7).
8. Terminal: `grep -c "arrival:" server/logs/server.log` → `0`.

The first run used `arrivaltest2`, which finished the menu before S had read step 2, so the protocol began again with a new account; `arrivaltest2`'s statue stands in the temple. N played from a text client, so the Location panel on arrival (AV5) was not seen; `test_the_push_already_sees_the_temple` carries it (Adam's ruling).

**AV-T3.** `work` is gated on the Treasury's room, not on a room named temple: on the work dev database the Treasury `#10` stands in the hand-built `temple` `#4`, and the seeded Old Temple answers *There is no work to be had here.* In `#4`: `work water` → *You shoulder the yoke and set off for the spring.*, the closing line, 35 Copper.

## 25. Names

*(Combat Decomposition, slice NM, NM-T1–NM-T17, 2026-11-15 → 2026-11-16; merged as `c4ac47a` (PR #31, tagged `alpha-20261116`). Tests `tests/test_multimatch.py`, `tests/names_fixture.py` and the `tests/test_names_*.py` modules; one census of its own, `tests/test_names_census.py`, and seven rows in `TestPushCensus`. What the code does is Evennia Ref §22 and the decomposition; the multimatch form is §12.)*

### 25.1 Running it

- **The merge:** `Ran 2012 tests`, `OK` on the local merge result at work, `"#10"` stashed (§13); the sandbox, 2012 OK with `--parallel 2` and no `"#10"` line. **Node too:** the slice changes `pw_room.js` and `webclient.css`, so `node --test tests/js/*.js` (§22.1) — 146/146.
- **Neighbours of a change that names someone:** `tests.test_names_census` and `tests.test_client_state` with the module the change is in. The census fails a new room message that names a character until it goes through `$You()` or `mapping`, or is pinned with the reason it names none; `TestPushCensus` fails a new push until it is a row.

### 25.2 What the tests pin

- **A Builder's search finds anyone by key.** The contrib falls back to a key search for a Builder when no description matched (`rpsystem.py:1339`, `:1346`). A test of what a player can find calls `search` with a player as the caller, or a Builder's fallback hides the miss (NM-T3).
- **`EvenniaCommandTest.call` gives every command `self.account`,** a Developer, whatever the caller (`utils/test_resources.py:432`). A test of a player's account command swaps the account for the call (NM-T14, `who`).
- **`obj.msg_contents` messages `obj`'s contents.** A room line goes through `location.msg_contents`; a test reads it on a bystander, not on the actor.
- **Characters with descriptions:** `tests/names_fixture.py` gives `Char`–`Char4` distinct short descriptions, so a line that names someone by key fails. A character without appearance facts reads *a quiet traveller* and takes singular *they*; those lines are pinned word for word.
- **The description is memoised for a second.** A test that changes what is worn and reads the description fills the memo first, so a missing `forget()` shows (NM-T17).
- **A fixture that strips Attributes reloads the handlers.** One loaded while the Attributes existed holds a `_SaverDict` whose root Attribute is gone, and the next write raises (NM-T4).

### 25.3 Building a protocol for names

- **Target by dbref, never by name** (Names UP18). A player cannot type another player's key; an `@py` recipe reads a character as `evennia.search_object("#168")[0]`. A Developer types a key and gets a match the player would not.
- **Read a stranger on a player.** G0dlet is a Developer and knows people by recog; what a stranger reads is read on `tester` (`player`) or a third account. A reader with a recog reads the recog, so `forget` first when the step is about the description (NM-T15: G0dlet read tester by recog, so the text was read through `@appearance`).
- **Three readers when the step is "this one and no other":** A acts, B is the reader who should see it, C the one who should not (NM-T17 in Limbo: G0dlet, `tester` `#168`, `arrivaltest6` `#276`, made with `Account.create` and taken through the menu).
- **Facts first.** `@appearance <character> = sex:female, age:adult, feature:grey-eyed` (Builder) gives a dev character the facts a new one gets in the menu; it answers with the text the facts read as.
- **Bodies and statues made before the slice** keep the old key (*corpse of <key>*) until they crumble; rename them with `@py` before a step that reads one (NM-T11).
- **After a change to the webclient's script:** §22.3's receipt before the step, not after.

## 26. The skill-check forms

*(Skill-Check Forms decomposition, slice SC, SC-T1–SC-T6, 2026-11-16; merged as `d3d7ae1` (PR #32), not tagged. Tests `tests/test_skillcheck.py` (the bands and the three opposed forms), `tests/test_hunt_resolution.py` (hunt through `CmdHunt`) and `tests/test_encumbrance.py::TestRollCensus`. What the code does is the decomposition; how `py` runs a line is Evennia Ref §23.)*

### 26.1 Running it

- **The merge:** `Ran 2050 tests`, `OK` on the local merge result at work, `"#10"` stashed (§13), 925 s; the sandbox 2050 OK with `--parallel 2`, 974 s. Read the result with `grep -E "^(Ran|OK|FAILED)"`: `tail -n 5` showed only the test databases being destroyed (lesson 247).
- **A static count of `def test_` is 21 short.** It gives 2029 under `tests/`; `test_names_trade.TestTradeNamesKnown` and `test_names_trade_start.TestTradeStartKnown` inherit 13 and 8 tests from their parents and run them again. Predict from the last run, or add what the classes inherit (lesson 386).
- **Neighbours of a change to `world/skillcheck.py`:** `tests.test_skillcheck`, `tests.test_hunt_resolution` and `tests.test_encumbrance` (the census, and hunt's modifier tests) — 141 at SC-T6, about a minute in the sandbox.

### 26.2 What the tests pin

- **The dice and the coin, pinned in rolling order:** `mock.patch("world.skillcheck.randint", side_effect=[…])`. `opposed_check` rolls the attacker, the defender, and a coin only on a dead heat; `opposed_against` rolls the resisting side and a coin only on a dead heat. Read `call_count` after the call: a spare entry in the list hides a roll that never happened, and a short list raises `StopIteration` inside the code under test.
- **A made roll is built by `skill_check` at a pinned die,** not written as a dict, so its keys are what the function returns.
- **The census of forms.** `TestRollCensus.test_every_public_form_is_named` fails a new public function in `world/skillcheck.py` until its name is in `ROLL_NAMES` or `NON_ROLL_NAMES`; take that red before adding the name (SC-T5, SC-T6).
- **The hunt's outcome is read in the world,** not in its lines: a `Corpse` in the room for a kill; neither corpse nor creature for a flight (the fixture's `room1` has an exit, so the quarry moves to `room2`; a room without one deletes it); the creature in place for a stalemate. The hunter's value is set through the trait's `mod`, after `physical_modifier()` is read as 0 — the fixture sets fatigue to 100. A kill writes the improvement line to the activity log: `ActivityLogMixin` first in the bases.
- **A mutation's killer is counted per test file.** SCM6 (the excess taken off the lesser side only) is killed by the judge's tests and survives the hunt's, where both hunts end as they should (lesson 389).

### 26.3 A protocol that pins the die

- **One `py` line, a `with` statement its only statement:** `py with __import__("unittest.mock").mock.patch("world.skillcheck.randint", side_effect=[5, 4]) as die: …; self.msg(str(die.call_count))`. The count printed is the receipt that the pinned dice were the ones used. A command run inside it with `self.execute_cmd("hunt scdeer")` rolls under the patch.
- **Not `py/edit`.** A command sent with `execute_cmd` from an executed buffer is appended to the buffer and never runs, and `:q` with any answer but *no* runs the buffer again (Evennia Ref §23; lesson 388).
- **Read the hunter first.** `physical_modifier()` is part of the target: step 1 read −30 on a *wearied* G0dlet, and the line that sets the target subtracts it.
- **No placeholder in a line** (lesson 162): the restore is the number read back in step 1, written out, or a value saved in `self.db` there.
- **Read the whole picture.** The location panel still listed a quarry that had fled, which no step asked about (lesson 394; BACKLOG *Webclient: a quarry that flees stays in the location panel*).

## 27. Wounds

*(Wounds decomposition, slice WN, WN-T1–WN-T12 and a fix before WN-T11, 2026-11-23 → 2026-11-24; merged as `c3df740` (PR #34), tagged `alpha-20261124`. Tests `tests/test_wounds.py` (the module's pure functions, the doors, the screens), `tests/test_wound_states.py` (the Resilience test and the states), `tests/test_wound_unconscious.py`, `tests/test_wound_clocks.py`, `tests/test_wound_report.py` (WN-T11), `tests/test_survival_death.py` (starvation to death, WN-T1's net), with `tests/wounds_fixture.py`. What the code does is the decomposition; how staff read and mend a body is the Alpha Runbook §2; how a persistent alarm wakes is Evennia Ref §24.)*

### 27.1 Running it

- **The merge:** `Ran 2327 tests`, `OK` at home on the branch tip after `reload`, `ForkTestRunner` with `--parallel auto`, 258.2 s; `node --test tests/js/*.js` 146/146. The merge's tree differed from the tip only in four documents, none read by a test (lesson 246: `tests/test_dev_board.py` reads `docs/board.md`, and nothing else in `docs/` is read).
- **The count from the runner, not from `grep`.** A runner that builds the suite and prints `suite.countTestCases()` without running it gives the number the run will give: 2187 on `main` (the BD merge's run) and 2327 on the branch, where a static count of `def test_` says 2166 and 2306 (lesson 442; 386). Put the class in a module under the game directory — `evennia test` does not pass `PYTHONPATH` on — and run `evennia test --settings settings.py --testrunner server.countrunner.CountRunner tests`; delete the file after.

```python
from evennia.server.tests.testrunner import EvenniaTestSuiteRunner
class CountRunner(EvenniaTestSuiteRunner):
    def run_tests(self, test_labels, **kwargs):
        self.setup_test_environment()
        print("COLLECTED", self.build_suite(test_labels).countTestCases())
        return 0
```

- **The module set per task:** `git grep -l -i -E 'health|at_character_death|survival_ticker|starv|respawn' -- 'tests/test_*.py'` (twenty-five modules at WN-T10), **and** `git grep -l <every changed symbol> -- tests` — the names modules patch `has_account` and fell outside the first set in WN-T10 (lesson 440); WN-T11 added `test_progress_command`. An untracked new test file is in neither `git grep`.
- **In the sandbox** (2 CPU): thirty-seven modules, 1296 tests, about 620 s with `--testrunner server.test_runner.ForkTestRunner … --parallel 2` — past the 600 s a foreground call may take, so the run goes under `nohup` with a done-file and the turn waits for it (lesson 426). The mutation harness is chained after it in the same `nohup`, never beside it: it writes the file back itself. *(Rev 33: `nohup` does not keep a run alive past the reply. At HV-T6 a run started under `nohup` with a done-file was stopped a few minutes after the reply that started it ended, and wrote no done-file. A run longer than 600 s starts in the background, the same reply waits for it with `sleep` in the foreground, and the reply never ends while it runs (§31.1; lesson 520).)*
- **The harness:** `evennia test` with `PYTHONDONTWRITEBYTECODE=1`; the source restored from a copy in memory with a sha256 check; `__pycache__` emptied before and after each mutant (lesson 430); each mutant's string must match exactly once or the mutant is not run; stderr captured (lesson 70).

### 27.2 What the tests pin

- **Two bodies.** The fixture's `char1` is CON 10 + SIZ 10 — head 4, chest 6, abdomen 5, arms 3, legs 4 — and the new tests set CON 10, SIZ 11, POW 11 for the decomposition's numbers: head 5, chest 7, abdomen 6, arms 4, legs 5, a limb's clock of 1260 s and a head's of 52.5 s. Every maximum is read from `body.hit_points_max`, never typed.
- **The dice:** `tests.test_wound_states` exports `ROLL` (the patch target, `world.wounds.randint`), `MADE` (an attack roll), `WIN` (15) and `LOSE` (98) for the Resilience test. `made=None` is no test (OQ-WN1).
- **The clock:** `world.wounds.time` *(Rev 34: `world.wounds._now` since Healing HL-T1, §32.2)* and `world.wounds.delay` are patched, and `world.timed_actions.delay` too; an alarm is fired by calling `wounds._wake_due` or `wounds._clock_due` by hand. **Hand-fired alarms come in the order the test writes:** two due at the same instant fire in either order in the reactor, and only a test that fires them in both orders — and a test of a command typed between the deadline and its alarm — sees the race (lesson 436; the fix's `TestNoWakingWhileAClockIsDue`).
- **The census.** `tests/test_client_state.py::TestPushCensus` holds `WOUND_ATTRIBUTES` against what `world/wounds.py` writes, `DOORS`, `DOOR_WRITES` and `NOT_PANEL`: a new Attribute fails it until it is listed, which in WN-T9 and WN-T10 was the only test that saw the new one (lesson 438). Each door has exactly one production caller, and that caller pushes. *(Rev 39: since Character Panel CL-T1 a door's one caller may be a* relay *that pushes nothing, standing in `RELAYS` with the callers it hands the push to, each of which pushes — `treatment._mend`, `mend`'s caller, whose callers are `first_aid` and `surgery`, since First Aid writes its mark after `_mend` returns; and no door's write may stand in `NOT_PANEL`, which `test_no_door_write_stands_in_not_panel` holds (§37.2).)*
- **A player gone is `char2`,** which has no session: the statue, the stone line and `holds_body` are tested on it. The names modules' fixtures patch `has_account`, not `is_statue` (lesson 437).
- **The screens are read by their row:** an assert on *100/100* is anchored on *Health* (`r"Health\s+100/100(?![.\d])"`), since Hunger's row can read the same (lesson 444; 130).

### 27.3 The `py` protocols

- **They maim and kill:** run them on a character made for it, on a development database, never on the alpha server. A Major Wound with no `made` is survived (no test), so `py self.apply_health_damage(8, location="head")` on a CON + SIZ 20 body knocks it out for its clock — (CON + POW) / 2 × 5 seconds, 50 s at CON 10 and POW 10 — and kills it; a limb's survived Major Wound starts a clock of (CON + POW) minutes and knocks nothing out.
- **The numbers are the hurt body's,** read from `hit_points_max(CON, SIZ)` over all seven locations: at one point of starvation the worst margin is the smallest location's, an arm, not the head (lesson 433).
- **A lost test on demand:** `made={"result": "success", "success": True, "roll": 1, "target": 200}` — a Resilience test that all but never beats it. If the state is missing, the test was won: remove the damage and repeat.
- **Clean up by removing Attributes** — `py self.attributes.remove("body_damage")`, `"wound_states"`, `"starve_progress"` — never by setting `None`, which stores a `None`. **A `py` write pushes nothing:** the panel keeps the old figure until something pushes `char` (lesson 435).
- **A fresh character is a player and has no `py`:** read its trait from a Developer with `evennia.search_object("<name>")[0]` (WN-T6; lesson 412).

## 28. Hero Points

*(Hero Points decomposition, slice HE, HE-T1–HE-T8, 2026-11-24; merged as `3dc009d` (PR #35), tagged `alpha-20261124-2`. Tests `tests/test_hero_points.py` (the constants, the readers, the import census, `accrue` and the tick, `TestHeroCensus`, `set_glancing`, the command `hero`, `TestDeathLeavesThem`), `tests/test_glancing_blow.py` (the third door and the trim), the row in `tests/test_sheet_combat.py`, and the net in the four wound modules' base classes.)*

### 28.1 Running it

- **The merge:** `Ran 2399 tests in 266.793s`, `OK` at home on the branch tip, `ForkTestRunner` with `--parallel auto`; `node --test tests/js/*.js` 146/146. The count was read first by §27.1's `CountRunner` in the sandbox, on a fresh clone of the tip, and not added up from the tasks (lesson 442).
- **`tblib` and `subTest`.** Without `tblib` in the venv, a parallel worker cannot send a failure back — *cannot pickle 'traceback' object* — and the run names nothing: at home every mutant of HE-T1 reported no tests until `tblib` was installed (2026-11-24). A failing `subTest` cannot be sent even with it (`MaybeEncodingError`), so a parallel run that reports no tests is run again serially, and HE's own tests loop over their values without `subTest` (lesson 348).
- **The mutation harness is `tools/mutate.py`** (HE-T1), a top-level directory outside every census's `PRODUCTION` tuple. A spec per task, `tools/mutants/he_t<n>.toml`, is data read with `tomllib` and never executed: `modules`, then a `[[mutant]]` table each with `id`, `file`, `old`, `new` and `expect`. In the sandbox: `python3 tools/mutate.py tools/mutants/he_t<n>.toml --parallel 2` (`--only HEM1 HEM3` for a few). It holds §27.1's rules: the unmutated tree runs first and a red baseline stops it; each `old` must match exactly once or the mutant is SKIPPED with the count; every file is restored from memory and checked by sha256; `__pycache__` is emptied. Each line is KILLED, SURVIVED, SKIPPED or NO-RUN; a kill by another test than `expect` is marked *(other: …)* (lesson 181), and a mutant whose parallel run reports nothing runs once more serially and is marked *(serial)*. It exits 0 only when every mutant is killed.
- **A mutant's string can match twice after the next task:** HE-T3's HEM13b matched the `sheet` row once HE-T4 added it and was SKIPPED as a double match; its string spans two lines since (lesson 452).
- **HE-T5's P1 is SKIPPED since HE-T6, and that is correct.** P1 prototyped *Glancing Blow* in `world/wounds.py`; once the rule was the code, its `old` matched nothing. It is not to be repaired: the net's proof is HE-T5's run, and after HE-T6 the wound modules green with the rule in place (lesson 458).

### 28.2 What the tests pin

- **Two kinds of base, two kinds of body.** The four wound bases — `_Clock`, `_Body`, `_Report` and `_Out` — switch *Glancing Blow* off in `setUp` through `hero_points.set_glancing`, for every body they wound (`char1` and `char2` in `_Clock`, `char1` in the others), so they keep reading Major Wounds (HE-T5). `tests/test_glancing_blow.py::_Glancing` does not: its body is a new player's — nothing stored, two points, the switch on — which is the case it tests. **A new test of a Major Wound on any other base meets that default body and gets a Serious Wound** (Hero Points Decomposition §11, point 3).
- **A missing Attribute is two points and the switch on; zero is a stored 0.** `points` tests `is None`, never `or START` (HEM1), and `hero glancing on` removes `hero_glancing_off` rather than storing `False` (HEM11).
- **Every number in `_Glancing` is read from the body** with `wounds.maxima_of`: on the fixture the head is 4, a Major Wound 8, one short 7, and the blow 2 × max + 2 = 10 (lesson 433).
- **The census is `TestHeroCensus`,** in `tests/test_hero_points.py`, not a block in `TestPushCensus`, whose door rule requires the caller to push, which no hero door does (lesson 454): `HERO_ATTRIBUTES` are exactly what `world/hero_points.py` writes; no other production file writes an Attribute whose literal name starts `hero_`; `DOORS` maps `accrue`, `set_glancing` and `take_for_glancing` to one caller each. **It reads literal names,** so a name in a variable passes it: HE-T7's HEM25b–HEM27b are that form and are killed by the death tests alone (lesson 459).
- **The cap in `help hero` is read, not typed.** A docstring cannot be an f-string, so `CmdHero.get_help` formats `CAP` when asked, and a test patches `CAP` to 7 (lesson 453).
- **`TestDeathLeavesThem` holds the tick's clock still,** so every span is 0 and the counter after a death is the one stored before it; earning is `TestAccrue`'s and `TestTheTickEarns`'s.

### 28.3 The `py` protocols

- **Read on `adam`, wound on `het6`.** `het6` is a Developer account made at home with `Account.create`, in the runbook's form (Alpha Runbook §1, with `permissions=["Developer"]`); `create.create_account` makes no character (lesson 447). At CON 10, POW 10 and SIZ 10 its head is 4 and its head's clock 50 s. Never on the alpha server (§27.3).
- **Read a reused body's Attributes before cleaning it,** on one line: `py self.msg(str(list(filter(lambda t: t[0].startswith(("hero", "body", "wound", "starve")), map(lambda x: (x.key, x.value), self.attributes.all())))))` — each lambda uses only its own argument (§3). A respawn empties the damage and WN9 keeps the state: at HE-T8 `het6` held `wound_states` `{'head': 'maimed'}` and no `body_damage`.
- **Clean up by removing,** then read back on the same line: `py a = self.attributes; a.remove("hero_points"); a.remove("hero_glancing_off"); a.remove("hero_progress"); a.remove("wound_states"); from world import hero_points; self.msg(str((hero_points.points(self), hero_points.glancing_on(self))))` → `(2, True)`. Removing an Attribute that is not there does nothing.
- **The numbers from the body first:** `py from world import wounds; m = wounds.maxima_of(self)["head"]; self.msg(str((m, 2*m+2, 2*m-1, wounds.clock_seconds(self.stats.con.value, self.stats.pow.value, "head"))))` → `(4, 10, 7, 50.0)`.
- **Write, act and read around the survival tick on one line,** so that no tick falls between: `py self.db.hero_points = 3; self.db.hero_progress = 43200; self.at_character_death(); self.msg(str((self.db.hero_points, self.db.hero_progress, self.db.hero_glancing_off)))` → `(3, 43200, True)` (lesson 460). **Earning waits for the tick on purpose:** `py self.db.hero_progress = 86000`, then at most ten minutes for the line, then `(3, 2000)`; the first tick after a reload adds nothing.
- **A vital Major Wound's step says its time and what stops it:** the head's clock kills after (CON + POW) / 2 × 5 s — 50 s at 20 — unless `wounds.stop_clock` is called first. HE-T6's protocol lets it run, and the respawn shows HE5 in play (lesson 450).

## 29. Gear

*(Gear decomposition, slice GR, GR-T1–GR-T13, 2026-11-24 → 2026-11-25; merged as `e6c9e2b` (PR #36), tagged `alpha-20261125`. Tests `tests/test_gear.py` (64: the two tables, the readers, the `Weapon` class, the layers, one piece per layer and location, the sums and Strike Rank, the stamp of a fight), `tests/test_gear_hands.py` (47: the store), `tests/test_gear_commands.py` (27: `wield`, `unwield`), `tests/test_gear_display.py` (18: who sees the hands), `tests/test_gear_wear.py` (17: a weapon's wear), `tests/test_gear_goods.py` (14: the five items), `tests/test_gear_describe.py` (13: what an item says of itself) and `tests/test_gear_migrations.py` (9: `migrate_gear`) — 209 tests, counted with §27.1's `CountRunner` — and the rows GR changed in `test_combat_styles`, `test_garment_wear`, `test_seeding`, `test_sheet_combat`, `test_names_sdesc`, `test_skill_ladders` and the goods modules.)*

### 29.1 Running it

- **The merge:** `countrunner` collected 2623, as predicted at GR-T13 (2569 + 17 + 13 + 15 + 9). In the sandbox at `c2d5bce`, `Ran 2623 tests in 1495.577s`, `OK`, with `--parallel 2`; at home on `f2b6db0`, `Ran 2623 tests in 296.461s`, `OK`, with `ForkTestRunner` and `--parallel auto`; `node --test tests/js/*.js` 146/146 (the slice touches no JavaScript). `git merge-tree` predicted the merge's tree, `dde8040`, before the PR was merged.
- **The whole suite at a component boundary is §13's policy, and GR did not follow it.** It ran at the end of G3 (GR-T9) and at GR-T14, not at the end of G1 (GR-T2), G2 (GR-T6), G4 (GR-T11) or G5 (GR-T13). The cost: `tests/test_skill_ladders.py` was red from GR-T1 to GR-T9. GR-T1's seventh style, Staff, changed `world/combat_styles.py` and `world/skill_base.py` (`9c20b89`), the test counted 9 + 6 ladders where Staff makes 16, and no neighbour ring reached it; the run at G1's end would have (fixed in `8f7946a`). The policy is not changed: it would have been enough (lesson 475, which refines 380).
- **An untracked new test module is in no `git grep`** (§27.1): from GR-T7 on, each new module was added to the ring by hand.
- **A boundary moved by one is tried in both directions.** GR-T10's floor (a blow below `ap` keeps the condition): moved down by one it is an equivalent mutant, since at `ap` the formula itself gives `ceil(0) = 0`; moved up by one it shows only at one past `ap`, which no listed test read. The red that GR-T10 first named could not be red. So the equivalent direction is named in the spec's head and not run, and the other gets a test at the value where it shows (GRM35; Gear Rev 5; lesson 480, which refines 1).
- **A number that pins a register can stand in more tests than the one you know of.** GR-T12's five recipes moved the recipe count from 29 to 34 in `tests/test_min_skill_ladder.py`, twice, and in `tests/test_recipe_mastery.py`. Before a register grows: `git grep -n -w '<the number>' -- tests` (lesson 483).

### 29.2 What the tests pin

- **The census reads one way.** `TestTheCensus` (`tests/test_gear.py`) fails a row whose prototype does not exist, a key two tables share and a key with a capital letter. It does not fail a weapon or armour prototype without a row: that item logs `NO_WEAPON_ROW` (`world/gear.py:424`) and reads as no weapon. A new weapon is therefore not caught by the suite unless its row is added (`AGENTS.md` §3, Rev 11).
- **The pure weapons are a list, not a census.** `PURE_WEAPONS` in `tests/test_gear.py` pins quality → condition (100, 90, 70, 50) for the weapons it names; a new pure weapon's recipe without `_apply_quality_condition` passes until it is added there. The stone knife and the stone axe stay `Tool`s at 40 at every band (GR21).
- **Lines are typed by hand,** never built from the module's constants (`test_gear_describe`, `test_gear_hands`, `test_gear_commands`), so a reworded line fails whole. `test_gear_display` pins *is holding stone knife in the right hand*, with no article (`:142`, `:150`, `:158`), and *is wearing* before *is holding* (`:165`); a change to those lines changes these tests (BACKLOG *What a looker reads of a dressed and armed body*).
- **`db.hands` is read, not hooked.** Every way an item leaves the hand — dropped, given, put away, moved by assignment, deleted, left behind at a death, or worn — is tested against the read alone (`TestEveryWayOut`, `TestWornIsNotHeld`): `gear.held` clears what has gone and writes the table back. A useless arm clears nothing (`TestAUselessArm`).
- **A collapsed or senseless body is refused before the hands are asked** (`TestTheBodyFirst`, `tests/test_gear_commands.py`).
- **`migrate_gear`'s second run answers `(0, 0)`,** and that is its red (GR-T13): `swap_typeclass` never touches an Attribute that exists, so a condition cannot show a second swap (Evennia Reference §25).

### 29.3 The `py` protocols

- **Make each item with `spawn` in `py`, one line per item and no list comprehension** (lesson 71): `py from evennia.prototypes.spawner import spawn; o = spawn("club")[0]; o.location = self; self.msg(str(o))`. A crafted item needs the material, the skill and the scroll; `spawn` tests the same rule without them.
- **Read the body before predicting anything of it** — fatigue, `collapsed`, `wound_states`, `hands`, `contents`: `py self.msg(str((self.traits.fatigue.current, self.db.collapsed, self.db.wound_states, self.db.hands, [o.key for o in self.contents])))`. At GR-T14 `wnt12`'s *maimed* arm was gone and `adam` was *exhausted*, so G5's Strike Rank of 8 read 6; both states had been taken from documents (lesson 463).
- **Read the ledger before predicting `seed_world()`:** `py from evennia.server.models import ServerConfig; self.msg(str(len(ServerConfig.objects.conf("seed.scrolls_placed") or [])))` → 19 at GR-T14, then `created 0`.
- **Rest a tired body:** `py self.traits.fatigue.current = 100; from world import fatigue; fatigue.reset_clock(self)`, then read it. A collapsed body is refused before the hands are asked, so G3's checks need a fresh one.
- **Make an arm useless, and clean it after:** `py self.db.wound_states = {"left_arm": "maimed"}` — what `wounds.states_of` reads — and afterwards `py self.attributes.remove("wound_states")`. Nothing in `world/wounds.py` removes *maimed*.
- **A forgotten password** is set by an Admin with `userpassword <account> = <password>` (Evennia Reference §25). Write the real password in the command: at GR-T14 the placeholder was pasted as written and became the password (lesson 162).
- **A whole kit does not fit beside anything else.** The six pieces are 16 ENC against STR + SIZ 20 on a fresh body; GR-T12's reading — Strike Rank 9 → 6, *Armour Penalty* −4 at 17 Armour Points — was taken with the club, the staff and the knife removed first.
- **`migrate_gear()` answers a tuple,** so the line sends it as a string: `py from world.gear_migrations import migrate_gear; self.msg(str(migrate_gear()))` (§4; `self.msg` shows a tuple's first element only).

## 30. Creatures

*(Creatures decomposition, slice CE, CE-T1–CE-T6, 2026-11-25 → 2026-11-26; merged as `02238ac` (PR #37), tagged `alpha-20261126`. Tests `tests/test_creature_wounds.py` (75, in fifteen classes and the base `_AtZero`: the census, the rabbit's figures, Resilience, a creature without CON, the door, the state at 0, the table and its roll, healing, `look`) and two in `tests/test_body.py` (the integers) — 77 tests, counted with §27.1's `CountRunner` — and the row CE-T3 added to `ROLL_SITES` in `tests/test_encumbrance.py`.)*

### 30.1 Running it

- **The merge:** `CountRunner`, as §27.1 writes it, collected 2700 at `ec2eb6c` and 2623 on `main` at `f7a13d6`, 2623 + 77. In the sandbox `Ran 2700 tests in 1711.008s`, `OK`, with `ForkTestRunner` and `--parallel 2`; at home `Ran 2700 tests in 323.008s`, `OK`, with `--parallel auto`; `node --test tests/js/*.js` 146/146 in both. `git merge-tree --write-tree origin/main origin/feature/creatures` gave the merge's tree, `4497632`, before the PR was opened.
- **The whole suite ran at no component boundary in CE** — the second slice in a row after GR (§29.1). It was green at the merge, but the 538 tests outside CE-T6's ring of sixty-nine modules had not run on the branch until then. **When a slice has not run the whole suite, it runs in the sandbox before the run at home:** a red in a test nobody has read for a while is found there for nothing (lesson 510).
- **The ring is built from what the new code calls, not from the topic's names.** CE-T4's fifty-one modules added eighteen that call what the new code calls (`skill_check`, `randint`, `msg_contents`, Attribute writes, `MINUTE`) and three censuses that walk the source; `TestRollCensus` caught CE-T3's `skill_check`, which a ring built on *creature* and *rabbit* would not have run (lesson 499; §27.1).
- **A mutant's strings are counted in every spec before the harness runs.** A later task's rewrite stops an earlier spec's string from matching, as it can make one match twice: CE-T5 found three of CE-T1–CE-T4's that way (lesson 500).

### 30.2 What the tests pin

- **The census of CON.** `TestCreatureCensus.test_every_creature_prototype_names_its_con` fails a creature prototype without a whole `con` above 0; it finds a creature by `issubclass` of its typeclass, not by the string. `AGENTS.md` §3.4 says so to the content agent.
- **The base `_AtZero` patches six things, and a class takes it once.** `world.creature_wounds.time` and `.delay`, the Resilience roll, the table's die, the room's `msg_contents` (with `autospec=True`) and the game clock where the module reads it, `world.gametime_utils.get_absolute_gametime`. Two `autospec` patches on one attribute cannot be nested, so a class that needs another value sets the mock's `return_value` and does not patch again.
- **The values it patches are chosen** (lesson 503): the die at 1, row 01, which tests and stores nothing, so a test of another rule sees only that rule; the game clock at 0, so a check written `if anchor:` instead of `if anchor is None:` is red.
- **A test that makes an object runs under `EvenniaTest`.** Under `EvenniaTestCase` a creature with no home took `settings.DEFAULT_HOME`, `#2`, from the worker's idmapper cache after an earlier test's `#2` was gone: an `IntegrityError` at teardown, seen twice in CE-T2's parallel runs (`9562c1a`; Evennia Reference §26).
- **`look` is compared below its first line.** The first line carries the dbref a builder sees (`get_extra_display_name_info`), so two creatures' appearances differ there and nowhere else when they fare the same.
- **The roll census counts call sites.** A new `skill_check` in any module turns `TestRollCensus` red until `ROLL_SITES` names it (CE-T3). `world/creature_wounds.py` has one, `_resilience_test`, for three uses — the test at 0 and rows 07, 14 and 17–19 — so the count stays 1; a use that ever takes a modifier is a call of its own (lesson 504).
- **`FALL_ROOM` names two constants,** `creature_wounds.FALL_ROOM` and `fatigue.FALL_ROOM`; each is reached through its module, never imported bare.

### 30.3 The `py` protocols

- **Each check is one whole line** (lesson 502): it imports `spawn` and the module, makes its own rabbit and moves it in with `r.move_to(here, quiet=True)`, and needs nothing from a line before it. The lines are each task's *In-game check* in the Creatures decomposition (Rev 8), each run through `CmdPy` in the sandbox.
- **A die is patched and released on the same line:** the table's as `cw.randint = lambda a, b: 1` and the Resilience test's as `sc.randint` (`from world import skillcheck as sc`), both set back to `random.randint` before the line ends. A lambda uses only its own parameters (§3; Evennia Reference §23). After a block, `py import random; from world import creature_wounds as cw, skillcheck as sc; self.msg(str((cw.randint is random.randint, sc.randint is random.randint)))` gives `(True, True)`.
- **A state seconds long is printed by the line that causes it** (lesson 508): the fall and the death are five seconds apart, so `r.get_display_desc(self)` follows the blow on the same line.
- **Read the whole database before deleting or predicting** (lesson 507; Alpha Runbook §7): `Creature.objects.all_family()` listed seventeen creatures in three rooms where the handoff named one.
- **Temple Clearing does not spawn.** Only the Meadow (3 rabbits) and the Edge of the Woods (1) have `spawn_creatures` (`world/seed_data.py`); the protocols' rabbits are made with `spawn` in `py`, and the spawn script refills only those two rooms.

## 31. Haven

*(Haven decomposition, slice HV, HV-T1–HV-T5, 2026-11-26 → 2026-11-27; merged as `0f25d51` (PR #38), tagged `alpha-20261127`. Tests `tests/test_haven.py` (28, in five classes: the reader, the census of the flag, the census's own fixtures, the guard, and the census of `PVP_ENABLED`), sixteen in `tests/test_death_contract.py` (a body in a haven, on `HavenTestBase` and through the command), four in `tests/test_hunt_resolution.py` (`TestHuntInAHaven`) and one in `tests/test_seeding.py` — 49 tests, the difference §27.1's `CountRunner` gave, 2749 − 2700. Twenty-six mutants, HVM1–HVM18 with their suffixes, in `tools/mutants/hv_t1.toml`–`hv_t5.toml`, all killed; two of HV-T4's predicted counts were wrong and are corrected in its spec. What the code does is the decomposition; the lines for a database made before the tag — the bodies' and the flag's — are the Alpha Runbook's §7 and are not repeated here; what Evennia does under them is Evennia Ref §27.)*

### 31.1 Running it

- **The merge:** `CountRunner`, as §27.1 writes it, collected 2749 at `f5c3305` and 2700 at `c668a56`. In the sandbox `Ran 2749 tests in 1350.146s`, `OK`, with `ForkTestRunner` and `--parallel 2`; at home `Ran 2749 tests in 315.343s`, `OK`, with `--parallel auto`; `node --test tests/js/*.js` 146/146 in both — the branch touches no JavaScript. `git merge-tree --write-tree origin/main origin/feature/haven` gave the merge's tree, `42f18b5`, before the PR was opened.
- **No task of HV ran the whole suite** — the third slice in a row, after GR and CE (§29.1, §30.1). The 1736 tests outside HV-T5's ring of thirty-three modules had not run on the branch until HV-T6 ran them in the sandbox first (lesson 510).
- **A run longer than a foreground call is waited for in the reply that starts it.** The sandbox's 1350 s run starts in the background, the same reply waits for it with `sleep` in the foreground, and the reply does not end while it runs. The first run, under `nohup` with a done-file, was stopped a few minutes after the reply that started it ended and wrote no done-file (§27.1, *Rev 33*; lesson 520).
- **The harness counts a test by its method name.** `tools/mutate.py` gathers the names from the runner's `FAIL:` and `ERROR:` lines into a set (`classify`), so two tests of one name in two classes count once in a mutant's line, and a predicted count names methods, not cases.
- **An `old` in a TOML literal string, `'''…'''`, reads no escape:** a `\n` there is the two characters of the source, which is what an `old` cut from a Python string literal needs (HV-T3's HVM9b). An `old` that spans a comment is cut from the source by a script, not typed (HV-T5; lesson 518).

### 31.2 What the tests pin

- **The census of the flag finds it in two forms:** `<x>.db.is_haven` and the string `"is_haven"` anywhere, since the seeder's `("is_haven", True)` is a tuple in a list and no `attributes` call. It walks `PRODUCTION`'s five directories, `web/` with the four, as every census does, and `TestHavenCensusFixtures` holds the census itself against fixtures: a read, a write, an `attributes` call, a `getattr` and the seeder's tuple are found, and the reader called, imported or named in prose is not (lesson 514).
- **`PVP_ENABLED` is named in code only in `world/haven.py`** (`TestPvpCensus`), and another test holds that it is False. Tests that need it True patch the module's attribute.
- **In a bare `EvenniaTest`, `char2` is a statue**: it has no session. A case about a stranger who is awake takes `SecondSessionMixin` (`tests/test_currency_commands.py`), as `TestAttackRefusal` does (lesson 145).
- **A player is known by `inherits_from` and the game class's path,** `typeclasses.characters.Character`; Evennia's `DefaultCharacter` is no player, and a case of its own holds it.
- **The body is tried through the command, not only through the lock.** `TestLootInAHavenThroughTheCommand` runs `get … from` as a player types it; `put` asks `get_from` first (`containers.py:265`), and `ObjectParent.at_pre_put_in` refuses whoever passes it with the same words (lesson 165).
- **Today's death line is held word for word by a test written by hand** before the haven's branch was added, so the branch could not change it unseen (lesson 515). The line every body stores on creation is held by `TestTheStoredRefusal`.
- **`hunt`'s order is held:** the cooldown is read before the guard, so a hunter still out of breath in a haven is told so first; HVM18b moves it.
- **The red run of a new module is made against a stub** that holds its constants and answers the neutral value, so each test fails on its own assertion and none on an import (HV-T4; lessons 286, 254).

### 31.3 The `py` protocols

- **Each check is one whole line, tried through `CmdPy` in the sandbox, and runs in a room made for it** — `create_object("typeclasses.rooms.Room", key="haven probe")` — which the line flags, uses and deletes. A command is run inside the line with `self.execute_cmd(...)`, the character moved in and out with `move_to(..., quiet=True, move_hooks=False)`, and the room's contents deleted before the room (lesson 519). The lines are each task's *In-game check* in the Haven decomposition (Rev 8), as run.
- **`@set` keeps what `literal_eval` reads:** `= True` stores the `bool`, and a value it cannot read is stored as a string, so `= no` is a haven too (Haven §11, 7; Evennia Ref §27). The runbook writes `True`, and `@set here/is_haven =` removes the Attribute.
- **`owner_character` is a method, not a property:** a draft line that read it as one failed in the sandbox through `CmdPy`, not at home (HV-T6; lesson 388).
- **In a real database an object for a check is chosen by its clock.** At home `#240`–`#242` were past the 288 game hours that spring and fog leave unscaled and would crumble at the first `look`, entry or sweep, so HV-T2's check in the temple used `#246` (266 hours). Read the database first (lesson 507): the seeded temple held nine player bodies the handoff had not counted.
- **A probe that asks a lock removes the test account's `Developer` first,** since `EvenniaCommandTest` gives every caller a Developer account (lesson 370); P1's first form passed for that reason. `lock_bypass` reads `None` for a character with no account, so a line reads it with `bool(...)` (Evennia Ref §27; lesson 164).

## 32. Healing

*(Healing decomposition, slice HL, HL-T1–HL-T12b, 2026-11-27 → 2026-11-28; merged as `d70b3b9` (PR #39), tagged `alpha-20261129`. Tests: `test_wound_runtime`, `test_first_aid`, `test_bandage`, `test_healers_kit`, `test_wound_mend`, `test_wound_treatment_hold`, `test_treatment`, `test_treat_command`, `test_surgery` and `test_operate_command`, with the censuses of the modules they touch; specs `tools/mutants/hl_t2.toml`–`hl_t12b.toml`, each with its run written in its head.)*

### 32.1 Running it

- **The merge:** `CountRunner`, as §27.1 writes it, collected 3012 on the branch's tip. In the sandbox `OK` in 1553 s with `ForkTestRunner` and `--parallel 2`; at home `Ran 3012 tests`, `OK`, 343.9 s with `--parallel auto`; `node --test tests/js/*.js` 146/146. The merge's tree was the tip's own, since the branch began at `main`'s tip and changed no document, so the run before the PR tried exactly what was merged.
- **The count, a task at a time:** 2749 on `main`; 2757 (HL-T1), 2760, 2764, 2780, 2786, 2803, 2824, 2838, 2881, 2923, 2936, 2964 (HL-T12a) and 3012 (HL-T12b). The whole suite took 1400–1940 s in the sandbox.
- **HL ran the whole suite at every task**, in the sandbox, where GR, CE and HV ran it at none (§29.1–§31.1). The run starts in the background and the same reply waits for it with `sleep` (lesson 520); the harness is chained after it, never beside it.
- **The harness, as HL ran it:**
  - It counts tests, not subTests: a prediction over a `subTest` is written in tests (HL-T5). New tests write a loop with the message as `assert`'s third argument and no `subTest` (§28.1).
  - **It is never interrupted.** It writes the file back from a copy in memory only when it ends; a `timeout` stopped it at HL-T7 and left HLM25 in `world/wounds.py`, seen only when the baseline was red. It starts in the background.
  - A mutant that fails a `subTest` runs with `--parallel 1`: from a worker the failure cannot be sent back (`MaybeEncodingError`), and the run ends with no result (HL-T7).
  - It cuts a long list of failed tests (`+2`); such a list is run by hand, and the source's sha256 read before and after (HL-T11, HL-T12a).
  - **An older spec's `old` holds the code it spans.** An `old` that matches twice is skipped, so new code in a file with older specs repeats none of their strings (HL-T12a); an `old` that spans a whole function locks that function's text, so a sibling command is written beside it with its own text and constants (HL-T12b); a mutant that carries a value from the start to the end is one contiguous replacement over `func` and `_finish`, and the older specs then skip theirs, which the spec's head says (HL-T10, HL-T11).

### 32.2 What the tests pin

- **The clock is the module's one reader:** tests patch `world.wounds._now` and `world.creature_wounds._now`; `tests/test_wound_runtime.py` alone patches the runtime's inputs (`time.time` and the globals of `evennia.utils.gametime`) to prove that `_now` reads `gametime.runtime()`. Under `evennia test` the runtime is the wall clock, so a test of a stored value's size patches it.
- **Only the book's printed table is typed in hours** (`healing.ROWS`, `book_interval_for`); a character's interval is read from `interval_for`, and the fastest row's guard reads the tick from `SURVIVAL_TICK_INTERVAL` and `TIME_FACTOR`.
- **Debts are written by name, with a twin:** `AWAITING_CONSUMER` (the registry's rule (c), HL-T5 to HL-T6) and `AWAITING_CALLER` (the push census, HL-T7 to HL-T9) named what was owed, and a twin test failed the day it was paid, so the table could not outlive its reason. Both are gone; the form stands for the next slice that builds a thing before its user.
- **The censuses HL changed:** `TestPushCensus` (`WOUND_ATTRIBUTES` with `wound_tended`; `DOORS`; `DOOR_WRITES`, one caller per door — `mend`'s is `treatment._mend`; `NOT_PANEL` with `stop_clock`, `revive`, `restore_use`, `mark_tended` and `cure_maimed`; `WOUND_NDB_WRITES`, the note's one writer); *(Rev 39: untrue since Character Panel CL-T1 — `_mend` pushes nothing and stands in `RELAYS`, `first_aid` and `surgery` pushing after their last write; `stop_clock`, `restore_use`, `mark_tended` and `cure_maimed` are doors, their seven writes in `DOOR_WRITES` under the rule that calls them, since `char`'s `locations` shows the clocks, the states and the mark; `revive`'s waking, through `_come_to`, stays in `NOT_PANEL` (§37.2).)* `ROLL_SITES` (`world/treatment.py`: 2); `TestImprovementCallSiteCensus` (eight); `TestSiteCensus` (`commands/healing_commands.py`: 2 — nineteen sites in all, counted from the table, not from a handoff); `TestAwaySinceCensus`. A census that counts calls changes with a new caller even where nothing new is written (HL-T11).
- **The fixture's placeholders hide:** its characteristics are all 10, so INT + DEX and INT + POW agree on a character made by `create_object` and a pair's mutant shows only where a test sets them (HL-T4); and a census that reads each row of a table on a fixture character (`TestEveryBand`) cannot take a row the fixture lacks, so Healing's ladder stands in a table of its own, `ADVANCED` (HL-T6).
- **The healer has a real session:** `SecondSessionMixin`, with a real `timed_actions.start`, so `is_current` holds; `world.timed_actions.delay` and `world.wounds.delay` patched and the callbacks fired by hand. The alarm that waits asks again after `TREATMENT_RECHECK_SECONDS`, 5.
- **What a mock shows:** a snapshot push to a mocked `msg` is a call with no text, so a helper that reads `text` writes `None` — `_lines` keeps text lines only (HL-T10); a global patch of `client_state.push` also catches the writer's push, so a spy is reset after the set-up's blow (HL-T9); a spy that keeps the result is `side_effect` calling the real function taken before the patch, since `wraps` has no `spy_return` (HL-T9); `delete()` on an object already deleted raises (Evennia Reference §28).
- **The log is the mixin's:** every `treat` and `operate` test runs under `ActivityLogMixin`, on the test base and not on a class; a site test without it writes the clone's real `server/logs/activity.jsonl` (HL-T11).

### 32.3 The `py` protocols

- **The form:** each line whole, in a code block of its own, never in running text and never given as a change to another line; no `;` — an import is `__import__("world.wounds", fromlist=["wounds"])` inside the expression, and a value used twice is bound with `:=` in a list; tried through `CmdPy` in the sandbox, in the form it is written, with hits and not only with *0 found*. `CmdPy`'s `print` puts each argument on a line of its own, so one string per printed line; an f-string with the same quotes inside needs Python 3.12. `py` prints nothing for `None`, and `has_account` reads as a number of sessions.
- **The numbers are the body's:** an arm's maximum is 3, so 1D3 heals any Minor Wound on it whole and the mark, refused on a whole location, never shows; a check that wants *tended* hurts a chest (6) or makes an arm Serious (HL-T11, HL-T13). Read the healer's `physical_modifier()` first: at −40, First Aid 20 on oneself is the automatic successes alone (HL-T9).
- **The state is set as the act meets it:** the writer with no `made` sets no *disabled*, and a second blow that would be a Major Wound costs a Hero Point under *Glancing Blow* — so state for a door is set by assignment, and `hero glancing off` comes first for a Major Wound (HL-T7, HL-T13). `py` that writes a gauge lifts no buff: `healing.is_blocked` reads `Starving` and `Dehydrated`, which go at the next tick. A line that writes and then reads writes even when the read raises, and again when it is run again.
- **Not against the clock:** a treatment can be noted before the blow, so a head's 50 seconds do not race the lines (HL-T8). A skill is raised for a long check by `mod` and set back to 0 after — the improvement is written on `base` (HL-T12b, HL-T13). *(Rev 35: on `current` — `skill.current = new`, `typeclasses/characters.py:1447`; a screenshot at ML-T3 read Healing `base` 20 and value 21. Raising by `mod` and setting it back holds.)*
- **At home:** a Builder's `#dbref` reaches a body in any room, and `treat` and `operate` read the room only when the time is out, so a check can begin from Limbo and fail at the end; two of one ingredient are typed `1-bandage, 2-bandage` (NM-T1); one screenshot for each step that is to be read, each read before the task closes (HL-T11).

## 33. Close combat

*(Close combat decomposition, slice ML, ML-T1–ML-T26, 2026-11-29 → 2026-12-04; merged as `bdf70be` (PR #40), tagged `alpha-20261204`. Tests: `tests/test_melee_*.py`, twenty modules from `test_fight_stop` (ML-T5) to `test_fight_look` (ML-T25), with the censuses of the modules they touch; twenty-seven specs, `tools/mutants/ml_t1.toml`–`ml_t25.toml` with ML-T13 and ML-T14 in two halves each, MLM1–MLM115e, each with its run written in its head.)*

*(2026-12-14, CO-T10b: since `9ba64d2` the fight's tests are `tests/test_fight_*.py`, its module `world/fight.py` and its commands `commands/fight_commands.py` (Combat Closeout Decomposition CO-T7, merged at CO-T9), and §33–§37 take the new names, a patch's target included (`world.fight.delay`, `world.fight._now`, `world.fight.randint`). A Rev line or a dated note keeps its words. The suite's count did not move with the files — 4 828 found, run and passing before the move and after it (CO-T7). The mutation specs `tools/mutants/*.toml` and the six `ndb` names `melee_*` keep theirs.)*

### 33.1 Running it

- **The merge:** `CountRunner` (§27.1) collected 3519 at the branch's tip `49eb642` and at the merge's tree `f455409`. At work: `Found 3519`, `Ran 3519 tests`, `OK`, **1608.4 s** with `ForkTestRunner` and `--parallel auto`; `node --test tests/js/*.js` 146/146 (v20.20.2). In the sandbox the same suite took 2397 s and 2279 s in two copies (MC4's end) — and 344 s at home for HL's 3012. Plan the wait by the machine.
- **The count, a component at a time:** 3012 on `main` at `407d84d`; 3076 at MC1's end (ML-T7), 3159 at MC2's (ML-T12), 3325 at MC3's (ML-T16) and 3519 at MC4's (ML-T25). ML ran the whole suite at each component's end, as Testing Reference §13 asks, and a ring at each task — where HL ran the whole suite at every task (§32.1).
- **The ring, as ML chose it:** the test modules three `git grep --untracked -l` give over `tests/*.py` — the slice's words (`melee|tactics|manoeuv|fumble|damage_weapon|armour_piece_at`), the source readers (`read_text\(|getsource|ast\.parse|__doc__`), and the name of each production module the task changes; when that name is in nearly every test (`characters`), the name of what changes instead (`refuse_if`, `get_display_desc`). `--untracked`, or a new test file is missed. Each module counted with `countTestCases()` before the run, and the ring split in two copies by count, not by line; a list file is read before `nohup` starts, since an empty list runs the whole suite. A new word can widen a ring a great deal (`fumble`: 39 → 52 modules).
- **Counting without running:** a script outside the run (`DJANGO_SETTINGS_MODULE=server.conf.settings`, `django.setup()`, `evennia._init()`, `countTestCases()` per module), run with `python3 -I` in the clone's root. Its warnings (*secret_settings.py file not found*, *Gametime offset…*) go to stdout: keep the lines that begin with a number. The same script is an import probe — it loads `at_server_startstop` as the server does (Evennia Reference §29).
- **The sandbox:** a background process does not outlive the reply, so a long run is started and waited for in the same turn, in calls under 600 s (`until grep -q '^Ran' …; do sleep 15; done`); the dots in the log (`tr -cd '.EF' < log | wc -c`) show its progress. `Ran` is written before the test database is torn down: wait until the process is gone (`ps -eo pid,args | grep 'evennia test' | grep -v grep` — a `pgrep -f` in the same shell finds itself) before the harness starts. The sandbox can restart under a long run and take the `nohup` processes with it: read `uptime` when a run stands still.
- **The harness, as ML met it:**
  - It names tests by method, so a name in two classes or two modules counts once (MLM63c reported 3 and felled 5); unique names, or the mutant run by hand and FAIL and ERROR counted per module.
  - *(as expected)* means at least one overlap with the prediction, not the count; the count is compared with the spec's.
  - A run stopped by an outer `timeout` leaves its mutant in the file, and the next spec's baseline reads NORUN: one spec per call, a `timeout` of at least 590 s, and a new copy after a stop.
  - A spec without `modules = [...]` is refused.
  - `expect` in a spec makes the prediction machine-read.
  - The `tomllib` check of every spec's `old` against the changed files runs after every rewrite, and straight after a change to production code, before the ring: a rewrite of a door's arithmetic or of `_beat` broke older specs' quoted lines (GRM35, GRM36, MLM59). An `old` that is a substring of a more deeply indented line matches twice; take the line before it. `he_t5.toml`'s P1 matches nothing (BACKLOG).

### 33.2 What the tests pin

- **The beat is patched, not waited for:** `world.fight.delay` and `world.timed_actions.delay` (`_Beat` in `tests/test_fight_beat.py`), the callbacks fired by hand; the clock is `world.fight._now`; `world.fight.randint` is the Initiative's 1D10 and the hit location's 1D20; `_fumble_die`, `_weapon_damage` and `_damage_modifier` are patched where a row or a figure must be fixed. A helper that patches a new die with an empty list by default turns every unexpected roll into an ERROR in every caller — wanted; a die patched with `return_value` makes a table that rolls again loop for ever, so a table that rerolls has a cap (`FUMBLE_ROLLS`).
- **The fixture's bodies:** EvenniaTest's characters have a Damage Modifier that is not 0; set STR and SIZ in `setUp` for a known +0 (STR 10, SIZ 12). Their short descriptions are stored text, so a state word shows only in a test that writes `db.appearance`. A fight between two characters ends at PV1's guard: use a creature, or patch `haven.PVP_ENABLED` for the test. A test of a slot's exclusion passes the action's own gates first (`rest` answers *You are not tired.* before the slot).
- **The census module ML added,** `tests/test_fight_census.py`, reads the syntax tree, not the text (the module's own docstring names the forbidden words): `TestNoClassAsked` (no `isinstance`, `inherits_from` or `is_typeclass` in `world/fight.py` and `commands/fight_commands.py`; MLD8), `TestOneThread` (no `yield`, `repeat` or `TICKER_HANDLER`; ML6), `TestTheWebDoesNotImport` (ML6) and `TestNoBodyByKey` (no `.key`, `.name` or `db_key`, a NamedTuple's own field and a slot's record included; TR4). Each has a planted line that it must find.
- **The censuses ML changed:** `ROLL_SITES` (`world/fight.py`: 3, `tests/test_encumbrance.py`); `TestImprovementCallSiteCensus` (eleven — `world/fight.py` 2, the attack and the defence, and `world/wounds.py` 1, the Resilience test); `TestPvpCensus` (`PVP_ENABLED` read by `haven.pvp_open` alone, which the guard and *Hit Ally* ask; it counts per file, so a new reader in the same file changes its message, not its colour).
- **Readers and classes:** a test class that inherits another test class runs its tests twice — helpers live on a base with no tests (`_Lines`, `_SelfBlows`). A module-level read in a test module stops the module loading, and no single test goes red; read inside the tests. `EvenniaCommandTestMixin.call` with `""` asks for an empty answer, where `None` reads nothing; `call` separates the echo from the answer with a newline, and does not catch `self.msg` from inside `py` — a `py` line is proven by reading its effect on the object afterwards.

### 33.3 The `py` protocols

- **The form is §32.3's,** each line tried through `CmdPy` in a throwaway `EvenniaCommandTest` (`character_typeclass = "typeclasses.characters.Character"`, Developer, fatigue 100). A `lambda` does not see `self` or the line's names (§23): pass `self` in, or bind with `(e := …) and (…)`, which opens no scope. Read with `attributes.get`, not `has`.
- **The target is read once, into `ndb`:** `py self.ndb.foe = …` — a spawn, or the last rabbit in the room — so no later line has a placeholder to type (`#<id>` was typed as it stood, twice). Give it a name no other body in the room answers to: a rabbit's aliases are *bunny* and *coney*. A line that needs a living body reads `pk` first; `delete()` on a dead rabbit raises.
- **The test rabbit:** `py self.ndb.foe.evade = 0` on one rabbit, read before and after; a rabbit of 4 Hit Points dies outright to a six on a club's 1D6, so a step that wants *sags* plans more than one try (ML-T26: the third rabbit).
- **An exchange for another body:** `py` with a `with` on one line (the patches hold for that line alone, safer than `start()` on a live server) and nested `lambda`s calls `fight.exchange` for a second character and says its lines through `_say`. A dice list that runs out raises and writes nothing; *Drop Weapon* needs the item in the hand.
- **Act and read on one line.** A pool refills while the next line is typed (one Combat Action in 2.5 s), so a spend and its read, or an exchange and its stamp, stand in one tuple; a later read goes through `evennia.utils.utils.delay(n, module.function, obj)`, with no lambda.
- **Read before promising:** the fatigue meters, filled with `py` before every measurement on a database where bodies tire (the work database's fell from 100 to 25 within an hour; *Tester* at 40 strikes at −5 %); the Damage Modifier before a blow is promised damage; `progress` or `sorted(self.skills.all())` before a lesson is promised, since a character from an older database may lack the trait and `improve_skill_on_use` then answers `None` (Alpha Runbook's backfills); the room's haven flag, and its exits, before a walk; which names the second character already knows (*Tester* reads `G0dlet` as *Liar*). A screenshot has no times: a step that measures tempo notes the clock.

## 34. Coin on the body

*(Coin decomposition, slice DL, DL-T1–DL-T6, 2026-12-04; merged as `8a00fdd` (PR #41), tagged `alpha-20261204-2`. Tests: `tests/test_coin.py` (53, in seventeen classes on four bases — the pile, the guard, the taking and the death) and nine in `tests/test_corpse_expiry.py` (`TestCrumbleLeavesWhatItHeld`, eight, and `TestHelpDeathSaysWhatIsLeft`); the censuses DL changed in `tests/test_activity_log.py` (`SITES`) and `tests/test_activity_report.py` (the missing kinds, *8 of 12*), and `tests/test_harvest_guard.py`, which held the old sink. Five specs, `tools/mutants/dl_t1.toml`–`dl_t5.toml`, DLM1–DLM19 with DLM4b, all killed. What the code does is the decomposition; that a database made before the tag needs nothing is the Alpha Runbook's §7 (Rev 20); what Evennia does under it is Evennia Ref §30.)*

### 34.1 Running it

- **The merge:** `CountRunner` (§27.1) gave 3581 on the branch's tip `026f2d8`, 3519 + 62. At work: `Ran 3581 tests in 1679.781s`, `OK`, `ForkTestRunner` with `--parallel auto`. No JavaScript changed, so `node --test` was not run.
- **The count, a task at a time:** 3532 (DL-T1), 3554 (DL-T2), 3562 (DL-T3, the end of component A), 3572 (DL-T4), 3581 (DL-T5, the end of B). The fix between A and B changed no count.
- **The ring, as DL ran it:** the modules §4 of the decomposition greps (forty, once `test_coin` exists), and those `git grep -l` gives for each changed symbol — `KINDS`, `at_pre_move`, `CmdGet`, `_is_skipped`, `at_character_death`, `death_contract`, `sweep_expired_corpses` and the like — 41 to 55 modules a task and 1335 to 1722 tests, in the sandbox with `--parallel 2` (DL-T2's 1551 in 725 s, DL-T4's 1722 in 723 s). A module the decomposition did not name was in the ring and failed there: `tests/test_harvest_guard.py`, which held the old sink, at DL-T5.
- **The whole suite at the component boundary found what the ring could not:** two treasury tests failed on the work machine's `feature/coin` and nowhere else, because they read whatever `TREASURY_DBREF` the machine holds. Four tests of the unset default now force it with `override_settings(TREASURY_DBREF=None)` — `None`, the shipped value, not `""` (`tests/test_treasury.py`, `342ba1f`; BACKLOG *Two treasury tests…*). A test of a default proves it by setting it, and is tried with a local value that exists, not only with one that is missing.
- **`secret_settings.py` hides nothing from the test run:** `server/conf/settings.py` imports it last (`:259`), so a value set there is read by `evennia test` as by the server. It keeps the working copy clean; it does not keep the suite neutral.
- **The run's settings are part of its receipt:** read `git stash list` before a run that is to prove something with a local setting. At DL-T6 `stash@{0}` held GitHub Desktop's copy of the old `TREASURY_DBREF` line, and was read and dropped before the suite ran (lesson 277).

### 34.2 What the tests pin

- **The census of `CurrencyHandler(` reads the syntax tree** over `commands/`, `server/`, `typeclasses/`, `web/` and `world/`, and holds it to exactly three modules, once each — `characters.py`, `coin.py`, `treasury.py` (`TestHandlerCensus`, DLD3). `world/currency.py`'s `__repr__` spells the name inside an f-string, which a text search would count.
- **The order of the guard is held by a spy on `activity_log.record`:** the Treasury already holds the sum when the `sweep` line is written. A final-state test cannot see the order (§11g). A mutant that *moves* a line removes the old one: DLM5's first form copied the line, and a third test killed it, 3 against the 2 predicted — the mutant was wrong, not the prediction.
- **A pile is a holder:** the audit is `ok` with a filled pile and counts it, since `_wallet_holders()` finds holders by the Attribute `wallet`. A deleted pile without the guard leaves `delta` equal to its sum — the red run of DL-T2.
- **The taking is tried through the game's `CmdGet`,** from the floor and from a body, the owner inside the grace and a stranger refused by the body's lock with the body's line; the room's line holds no sum. `get` moves the pile into the taker before `at_get` makes it wallet (Evennia Ref §30, 4), so a move into a character is allowed for `move_type="get"` alone, and `give`, `teleport` and a plain move are tried and refused.
- **A `home` set by the class survives only in the test database.** `create_object` gives a new object `DEFAULT_HOME` when no `home=` is passed, but sets none when `DEFAULT_HOME` does not exist in a test environment, so `at_object_creation`'s value stands there and is overwritten in play (Evennia Ref §30, 3; probe P6). A test of `home` passes `home=` as the game's maker does.
- **A death with an empty wallet logs nothing,** and a test says so: without it DLM14, a pile made for nothing, differs from the code only by a traceback in the log, and survives.
- **The fixtures that crumble write to the real log.** Of the classes in `tests/test_corpse_expiry.py` and `tests/test_sweeper.py` only `TestCrumbleIsLogged` and `TestCrumbleLeavesWhatItHeld` take `ActivityLogMixin`; `TestCrumbleIsTheSingleWriter`, `TestEveryPathReachesCrumble`, `TestHarvestLeavesPlayerLoot`, `TestRoomSweep`, `TestSweepMethod` and the four classes of `test_sweeper` run without it, by L2.2's decision (§18).

### 34.3 The `py` protocol

- **The form is DL-T6's:** one character, the superuser `G0dlet`, runs every `py` line, and another, `Tester`, dies by `at_character_death()` through `py`, twice, in Limbo, which is no haven. Each line was tried through `CmdPy` in the sandbox first. The coin is minted with `admin_correction`, since it comes from no exchange; a line moves the dead character back to the body when the respawn is elsewhere; the body's expiry is forced by `death_time = 1` on the newest `PlayerCorpse` in the room, and `look body` is the trigger. *(Rev 46: so it was until the decay clock (`ccefc03`). Since then `death_time = 1` ends a player's body's grace, which still reads the unscaled clock (`typeclasses/corpse.py:425`), and ages it by nothing; `look body` would show a body open to anyone that does not crumble. Its expiry is now forced with `decay.age_by(b, 288)` — a player's body goes at 288 hours, a creature's at 144 — and the grace, where a step needs it over, with `death_time = 1` as before (§42.4).)*
- **`help death` after `evennia reload` is the receipt that the server read the new code:** the file help is built when the server process imports it (Evennia Ref §30, 5), and DL-T6's step 0 read the new sentence before anything else.
- **A lock is tried by an account without the bypass.** The superuser took the pile inside the grace, since the bypass is decided before any lock function runs; `quell`, and `lock_bypass` read as `False`, are the receipt (§11j; lesson 164).
- **A sum is predicted from the wallet as it is,** not from what the protocol minted: the whole wallet goes into the pile (DL2), and `Tester`'s own 80 Copper went with the minted sum.
- **Not while the suite runs:** a protocol that reads the activity log is run after the tests, not beside them (§18; lesson 215). DL-T6's was run beside them, and its lines were told from the fixtures' by the game year and the owner.

## 35. Dangerous rooms

*(Dangerous rooms decomposition, slice DR, DR-T1–DR-T26 with DR-T26b, 2026-12-05 → 2026-12-08; merged as `aad164a` (PR #42), tagged `alpha-20261208`. Tests: twenty new modules — the turn's seven, `tests/test_creature_turn_flight.py`, `_home`, `_look`, `_prey`, `_attack`, `_pursuit` and `_census`; the body's, `test_fight_prone`, `test_fight_knockback`, `test_fight_leap`, `test_fight_legs`, `test_fight_natural`, `test_fight_strike_rank`, `test_fight_creature_rows` and `test_fight_creature_fumbles`; the species', `test_creature_species`, `test_creature_spawn` and `test_wolf`; the log's, `test_death_log` and `test_slay_log` — with the censuses of the modules they touch; twenty-six specs, `tools/mutants/dr_t1.toml`–`dr_t25.toml` and `dr_t26b.toml`, DRM1–DRM141, each with its run written in its head. What the code does is the decomposition; what a database made before the tag needs is the Alpha Runbook's §7 (Rev 21); what Evennia does under it is Evennia Ref §31.)*

### 35.1 Running it

- **The merge:** `CountRunner` (§27.1) collected 4125 at the branch's tip `f02680f`. At work: `Ran 4125 tests in 2006.837s`, `OK`, `ForkTestRunner` with `--parallel auto`, `git stash list` and `git status --short` empty first (§34.1); and on `0dd2a26`, after DR-T26b's three tests, `Ran 4128 tests in 1956.876s`, `OK`. No JavaScript changed, so `node --test` was not run. In the sandbox the same 4125 took 2807 s at DR-T25.
- **The count, a component at a time:** 3581 on `main` at `8a00fdd`; 3603 at DR-T1; 3673 at DC1's end (DR-T7), 3733 at DC2's (DR-T12), 3936 at DC3's (DR-T19) and 4125 at DC4's (DR-T25), each the whole suite in the sandbox in two halves; 4128 with DR-T26b. A task's ring stood between.
- **The ring, as DR wrote it:** a rule in the *Shipped* line, not a list (lesson 664): DR-T13's modules by name — `client_state`, `creature_`, `hunt`, `melee_`, `names_census`, `seeding`, `timed_actions`, `wolf`, `sweeper` — and from DR-T14 on, each task's rule as the one before plus every test module that names the hooks or readers the task touches (`at_post_puppet`, `at_object_receive`, `at_server_start` at DR-T15; `attackers_of`, `is_prey`, `attack_refusal` at DR-T16; and so on). The ring was counted with `countTestCases()` before the run and predicted; a test written late changes the prediction by one (lesson 664).
- **Two runs at once in the sandbox go in two copies of the clone,** never in one, and none beside the mutation harness, which writes into the source files while it runs; `pgrep -f 'evennia test'` finds no run left before the harness starts (candidate 17).
- **The harness, as DR met it:**
  - *(as expected)* means that a name the spec predicted fell, not that the count is the spec's: read the number before it against the prediction, and run the mutant by hand for the whole list when they differ (candidate 33; §33.1 says the same of an overlap).
  - A string inside `'''` in a TOML spec has no escape sequences: a backslash is a backslash, and an `old` that quotes `\n` in the source is written as it stands there (candidate 42; DRM38 first ran no test).
  - A failing subtest is not sent back from a parallel worker: a mutant killed by a subtest is run again serially to be counted (DC3's end).
- **A fresh database beside the work one** (DR-T19, candidate 77): a detached `git worktree` of the commit with its own `evennia.db3`, the work server stopped first, since both use the same ports. It proves what a database made after the tag meets — the den stamped at the spawn script's first tick and empty for six hours of the server's runtime (`spawn_wait`, Alpha Runbook §7) — and nothing of a database made before it, which DR-T26 read on the work database.

### 35.2 What the tests pin

- **The turn is patched, not waited for:** `world.creature_turn.delay` is the look's `delay(0)`, fired by hand (`_Look` in `tests/test_creature_turn_look.py`); `world.timed_actions.delay` and `world.fight.delay` the slot's and the beat's, as in §33.2; `world.creature_turn.choice` the exit's die (`CHOICE`, `tests/test_creature_turn_flight.py`). A coalescing flag in `room.ndb` stays set in a test whose reactor never runs the call: every test that reads it clears it in `setUp` (lesson 666).
- **A patch on `world.creature_turn.logger.log_trace` patches Evennia's logger module,** not the turn's: `logger` is `evennia.utils.logger`, so the mock counts every module that logs through it while it holds (candidate 52): a count of traces is read with that in mind.
- **The census module DR added,** `tests/test_creature_turn_census.py`, reads the syntax tree in `tests/test_fight_census.py`'s form: `TestTheTurnAsksTheBody` (no class asked, no `yield` or `repeat`, no key or name read in `world/creature_turn.py`; a planted line found by each reader) and `TestTheWaysIntoARoom` (every `.location =` and every `move_hooks=False` in `world/`, `typeclasses/`, `commands/` and `server/` is in its table as *moves a body, and calls the look* or *moves an item*, keyed by function and what it moves; a planted site, and a planted body without the look, are found; DRD6).
- **The censuses DR changed:** `TestImprovementCallSiteCensus` — **twelve**, `world/fight.py` 3 with the leap's defence (DR-T22; `test_twelve_call_sites_in_the_game_code`); the activity log's `KINDS` and the report's copy of them, with `death` and `slay` (DR13; `tests/test_activity_log.py`, `tests/test_activity_report.py`), and `NOT_SPECIES` beside `_cause_of`, which its test holds as a second copy (DR-T6).
- **The test database's `DEFAULT_HOME` is `Room2`:** Evennia's default `"#2"`, and the fixture creates `Room` first and `Room2` second, so a creature spawned with no home is at home in `Room2` (candidate 24).
- **`autocreate=True` writes the row when the object is created,** not at the first read (candidate 40).
- **`EvenniaCommandTest.call` replaces `caller.msg`** for the call, so a line's output is read from `call`'s return value (candidate 78).

### 35.3 The `py` protocol

- **The form is DR-T26's:** the work database, where the branch and the bodies were; `Tester` plays, a second character made by the runbook's §1 and the creation menu (`Tester2`), and `G0dlet` writes `py` lines only and stays out of the three rooms. Each body's meters are filled by `py` and read before each step, and its wounds read (§33.3; lesson 681): a body worn down by earlier steps tests the body, not the wolf (lesson 698).
- **Each line is tried through `CmdPy` first,** in a one-off `EvenniaCommandTest`, not committed. `mock.patch.stopall()` stops every patch started with `start()`, the fixture's too, so the test's own patches are entered with `self.enterContext(mock.patch(…))`, which ends them alone (candidate 86). The answer counts the echo of the line typed (candidate 28): read the line after the echo, not the first.
- **A `;` in a quoted text is written `chr(59)`:** a client that splits a line at `;` would cut it there, so the runbook's lines hold none (D4's old sentence, *bare rock; to the east*; candidate 98).
- **The kit by `spawn`,** moved into the body in the same line (`spawner.spawn(…)` then `move_to(…, quiet=True)`); its dbrefs printed, so a later line names them.
- **A creature brought low without its table:** `apply_health_damage` in steps no larger than its Critical Wound rating (the wolf's 6; 6 then 5 to leave 1 Hit Point), so no Critical Wound is rolled and the fight's own blow ends it (DR-T26 (4)).
- **What a reload loses:** `_met` lives in the creature's `ndb`, so after a reload a wolf warns again; a walk home is set again by `at_start` (Evennia Ref §31). *(2026-12-14, CO-T10b: and a death — every creature forgets the body that died (Combat Design DR14; `world/creature_turn.py:681`, `died`, called from `Character.at_character_death`), so whoever goes back for their corpse is warned again, and a body that walks out alive and back still is not; `TestADeath` in `tests/test_creature_turn_attack.py` holds it.)*
- **The report** runs with the system's `python3 -m world.activity_report`, since the module imports no Evennia (§5 of the runbook), after the protocol and not beside the suite.
- **`server/logs/server.log` is in UTC,** and the work computer in UTC+1: a window read in the log is read in its own zone before it is compared with the clock on a screenshot (candidate 104; DR-T26's finding 5).

## 36. Projectiles

*(Projectiles decomposition, slice PJ, PJ-T1–PJ-T25 with PJ-T5b and PJ-T18b, and PJ-T26a and PJ-T26b, 2026-12-09 → 2026-12-12; merged as `909de70` (PR #43), tagged `alpha-20261212`. Tests: twenty new modules — the counted commands', `tests/test_counted_get_put.py` and `_drop_give`; the batch's, `test_craft_batch`; the distance's, `test_distance`, `test_fight_step` and `test_fight_reach`; the shot's, `test_gear_ammunition`, `test_fight_shooting_with`, `test_fight_shot`, `test_fight_spent`, `test_fight_load`, `test_fight_load_command`, `test_fight_shoot`, `test_fight_aim`, `test_fight_aim_bonus`, `test_fight_shot_modifiers` and `test_fight_shot_fumbles`; the range's edge, `test_creature_turn_edge` and `_back`; and `test_shooting_help` — with fifteen modules changed; two probes on the game's own code, `tools/sim/probe_pj_edge.py` and `probe_pj_shield.py`; the mutants PJM1–PJM130, given out in blocks in the decomposition's §5 and each task's run in its *Shipped* line, with no spec committed under `tools/mutants/`. What the code does is the decomposition; what a database made before the tag needs is the Alpha Runbook's §7 (Rev 23); what Evennia does under it is Evennia Ref §32.)*

### 36.1 Running it

- **The merge:** `CountRunner` (§27.1) collected 4706 at the branch's tip `c161584`. At work: `Found 4706 test(s)`, `Ran 4706 tests in 2299.586s`, `OK`, `ForkTestRunner` with `--parallel auto`, `git stash list` and `git status --short` empty first (§34.1); the log kept as `~/Hämtningar/pj-t26-svit.log`. Against DR's 4125 in 2006.8 s, 581 tests more took 293 s more. No JavaScript changed, so `node --test` was not run.
- **The merge's tree before the PR:** `git merge-tree --write-tree origin/main origin/feature/projectiles` gives the tree the merge will have. It was the branch's code with `main`'s documents, differing from the tip only in five documents that no test reads (`tests/test_dev_board.py` reads `docs/board.md` alone; lesson 246), so the suite was not run on the merge (PJ-T26b). The merge's tree, `ac07d30`, is the one `merge-tree` gave.
- **The count, a component at a time:** 4128 on `main` at the merge base `3cadbd5`; 4275 at PC1's end (PJ-T7, `c61f1dd`), 4407 at PC2's (PJ-T12, `76de6e2`), 4520 at PC3's (PJ-T18b, `acf59de`) and 4706 at PC4's (PJ-T25, `c161584`). These were counted at PJ-T27b with `CountRunner` in a detached `git worktree` of each commit, a few seconds each; no *Shipped* line had written them, the tasks counting their ring alone.
- **The ring, as PJ wrote it:** each task's *Shipped* line names its modules and their count, the task's own first and its neighbours after (PJ-T1: four modules, 144 tests, then eight neighbours, 251), counted with `countTestCases()` and not with `grep "def test_"`, which misses inherited tests (§27.1, lesson 442; met again at PJ-T20b).
- **The harness, as PJ met it:** a parallel run sends no failure back without `tblib`, and a failure inside a `subTest` does not come back from a worker (§28.1, §32.1, §35.1; met again at PJ-T14 and PJ-T20). A census's planted line is written in a temporary copy, never in the source tree, which the mutation harness shares (PJ-T7).
- **The server's load order, in a fresh interpreter:** `world/help_entries.py` is imported while Evennia builds its default commands, so an import it makes is made in that order (Evennia Ref §32). A script outside the server reproduces it in a few seconds — `DJANGO_SETTINGS_MODULE=server.conf.settings`, `django.setup()`, `evennia._init()`, then `evennia.help.filehelp.FILE_HELP_ENTRIES.all()` read for every topic — where a test, run after the server's modules are loaded, cannot see the order at all (PJ-T25).
- **A probe that rolls skills teaches them:** `improve_skill_on_use` moves a skill the probe's body uses, and every later row then reads a better body (PJ-T24's first run, *Knife* parrying at 23 where its cell said 22). The probe sets each skill back and takes away `skill_xp` before each row, and a run that stops on its own premise is thrown away by its pid (PJ-T24).

### 36.2 What the tests pin

- **The report's two new pins** (`tests/test_activity_report.py`): `TestPairHowPinned` holds `PAIR_HOW` to the damage door's words and the alarm's (`creature_wounds.DOOR_HOWS | {HOW_WOUNDS}`), as `KINDS` is held, so a new `how` fails it until it is listed (PJ-T2; `shot`, PJD16); `TestCrafted` holds the new view, crafted by recipe.
- **The censuses PJ left as they were:** `TestImprovementCallSiteCensus` stays at **twelve** — the shot learns through the attack's site in `fight.exchange`; the roll sites (`tests/test_encumbrance.py`'s `ROLL_SITES`) are unchanged, the shot rolling through the exchange's calls; `tests/test_fight_census.py` and `tests/test_creature_turn_census.py` are not changed, `world/distance.py` moving no body and calling no look.

### 36.3 The `py` protocol

- **The form is DR-T26's** (§35.3): the work database, `Tester2` with the sling and `tester` with the shield, `G0dlet` writing `py` lines alone; each body's meters filled and read before each step.
- **A line that imports the branch's module falls before the server stands on the branch:** `ModuleNotFoundError: No module named 'world.distance'` at PJ-T24's line A, tried before the server stood on the branch; the same line answered after `evennia reload`. A receipt that the server reads the new code comes first (§34.3's `help death`).
- **Each line is tried in two forms** before it is given (lesson 706): in `py`'s own, `eval(compile(line[3:], "", "eval"), {}, evennia_local_vars(char))`, and through `CmdPy` in a one-off `EvenniaCommandTest` with a third character as the caller — not one of the bodies the line changes, since a line that swaps a body's `msg` takes the test's mock with it (PJ-T26a). `CmdPy.func` is a generator: the call runs nothing until it is iterated (Evennia Ref §32). A line that runs twice is tried twice.
- **A new wolf by the game's own road:** the den's `spawn_missing_since` written back by the den's own `spawn_wait`, then `evennia.GLOBAL_SCRIPTS.creature_spawn.at_repeat()` run once; a second run makes no second wolf (PJ-T26a; DR-T26's P5).
- **The suite writes into the work log:** at PJ-T26a it wrote 548 fixture lines (game year 229, `#6 Char`) into the work database's `server/logs/activity.jsonl` (§18.1), which is why the protocol's lines were read after the suite's `OK` and not beside it.

## 37. The character panel

*(Character Panel decomposition, slice CL, CL-T1–CL-T9 with CL-T5 split in two, CL-T10 struck, and CL-T11a and CL-T11b, 2026-12-12 → 2026-12-13; merged as `bf8c278` (PR #44), tagged `alpha-20261213`. Tests: two new modules — `tests/test_wound_locations.py`, the reader of the seven locations, and `tests/test_fight_panel.py`, the fight's field and its doors — with eight changed (`test_client_state`, `test_treatment`, `test_surgery`, `test_hero_points`, `test_glancing_blow`, `test_fight_body`, `test_webclient_template`, `test_webclient_theme`) and one JavaScript file (`tests/js/test_pw_char.js`); the mutants CLM1–CLM53, in fourteen specs committed under `tools/mutants/` (`cl_t1.toml`–`cl_t9_node.toml`, the `_node` specs for `pw_char.js`), each task's run in its *Shipped* line. What the code does is the decomposition; the Alpha Runbook's §7 (Rev 24) needs no entry for a database made before the tag, the slice storing nothing.)*

### 37.1 Running it

- **The merge:** run whole at work at CL-T11a, in a `git worktree` of the merge of `cfd10c1` into `7911eae` (`6321446`, tree `e7fa5bf`), the log through `tee` into `~/Hämtningar/cl-t11-svit.log`: `Found 4792 test(s)`, `Ran 4792 tests in 2404.157s`, `OK`, `ForkTestRunner` with `--parallel auto`. Against PJ's 4706 in 2299.6 s, 86 more took 105 s more. Two runs in the sandbox were stopped first — one at a time limit set too short, at about 4240 with no error, one at Adam's question — and it ran at work instead (§27.1's limit on a run past 600 s). Node, `node --test tests/js/*.js`: 215/215.
- **The merge's tree before the PR:** the work machine's shell has git 2.34, which has no `merge-tree --write-tree` (§36.1). The same tree comes from a `git merge --no-ff --no-edit origin/feature/character-panel` on a detached `origin/main` in a throwaway clone under `$HOME`, never in the working clone: `f1e48da`, the branch's code with `main`'s documents, no file outside `docs/` differing from the tip's. `git diff --stat 7911eae origin/main` gave one document that no test reads (§27.1, lesson 246), so the suite was not run again on the merge, `bf8c278`, whose tree is the one read (CL-T11b).
- **The count, a component at a time:** 4706 at the base `e8e61cb` (the decomposition's commit, after PJ's merge, so PJ's 4706); 4727 at LC1's end (CL-T3, `8004462`), 4750 at LC2's (CL-T5b, `b6f1207`) and 4792 at LC3's (CL-T9, `cfd10c1`), the merge's. Counted at CL-T12b with `CountRunner` (§27.1) in a detached `git worktree` of each commit under `/tmp`, removed after, by a script Adam ran in his own terminal (`~/Hämtningar/cl-t12b-count.sh`, the log beside it): the shell the work machine gives the sandbox runs Python 3.10, and the game's `evenv` points at the machine's own Python. LC4 adds no test. Node: 146 at the base, 215 at the merge, every new test `test_pw_char.js`'s (14 → 83).
- **The ring and the mutants, as CL wrote them:** each *Shipped* line names its modules and their count, counted with `countTestCases()` (§27.1, lesson 442), and its mutants by number with how many tests each killed; the specs are committed, unlike PJ's (§36). A mutant run beside a ring in the same tree spoils both (lesson 718; met again at CL-T8).

### 37.2 What the tests pin

- **The push census and its relay** (`tests/test_client_state.py::TestPushCensus`). The census reads a door's *direct* caller, so a push placed in `_mend` alone made the seven rows under `first_aid` and `surgery` fail it (Character Panel Rev 2). Since CL-T1, `RELAYS` names a function that calls a door and pushes nothing, with the callers it hands the push to: `treatment._mend` → `first_aid`, `surgery`. `test_every_relay_has_its_named_callers_and_pushes_nothing` holds both halves; that the push follows the last write is held by the rules' own tests (`TestThePushFollowsTheLastWrite` in `test_treatment.py` and `test_surgery.py`), the census reading no order. `stop_clock`, `restore_use`, `mark_tended` and `cure_maimed` joined `DOORS`; `test_no_door_write_stands_in_not_panel` holds what `test_every_current_write_is_known` could not, since it reads the three tables as one set and passed a row left in both `NOT_PANEL` and `DOOR_WRITES` (CL-T1).
- **Two pushes in one function are two calls.** The census reads only string constants: the survival tick pushes `char` in a call of its own after the survival push, when `accrue` says a point landed (`TestTheTickPushesThePanel`), so it counts two pushes in `_deplete_character`; one call with its domains in a variable would hide the second (CL-T7, choice 1).
- **The fight's doors** (`tests/test_fight_panel.py`): `TestTheField` reads `combat_actions` — None outside a fight, the pool's size in one, a second hand's one more, an aim's target in a fight only once told (`fight.fight_holds`); `TestTheDoors` holds each door that tells both bodies through `at_fight_changed()` — `begin`, `turn_to`, `_tell`, `_over`, the slot's interrupt and a logout — and that a beat which changes nothing pushes nothing; a creature's hook answers nothing, so a creature is never pushed.
- **The reader:** `tests/test_wound_locations.py::TestLocations` holds `wounds.locations_of` — seven entries in the body's order, each level at its boundary the more severe, `hp` the book's figure below 0 — and `report` is rebuilt on it, so `status`' lines and the panel's rows cannot differ (CL-T2). The snapshot's tests read `locations` as one read of the reader (`test_locations_are_one_read`).
- **The page's tests read the server's words:** `test_webclient_template.py` holds the level words, `bleeding` and `tended`, and the zones' keys against the server's tables, the order of the figure, table, key and states, and four Hero Points squares held to `hero_points.CAP`; `test_webclient_theme.py::TestCharacterZones` holds each zone's own mask, every published mask used, `pixelated` at the figure's size, each level its colour, and that the Hero Points and Combat Actions squares take no wound level's colour.

### 37.3 The browser protocol

- **The form is the wolf's** (§35.3, §36.3) with a browser beside it: the body the panel shows is `tester` in Firefox, at Adam's 70 %, and `G0dlet` writes the `py` lines in Chrome (lesson 751); a line for one body run in another's browser reads the wrong panel.
- **A listener, registered once,** in the panel's console, that logs the rows, the Combat Actions row, the Hero Points and the chips at every `char`; registered twice, every line comes twice (CL-T9). After a merge the page is reloaded hard first: a page not reloaded hard showed what looked like a fault in the code at CL-T9.
- **Each `py` line and each command is tried first,** through `CmdPy` and the command in a one-off test, not committed (§36.3; lesson 706). A value set with `py` pushes nothing (lesson 435): the protocol pushed `survival` by hand after filling Fatigue.
- **One act can push twice.** A bandage gave two `char` in the same second: the rule's push after its last write, and the spent bandage's, through `Object.at_object_delete` → `client_state.push_after_removal` → `push_soon` — the second carrying the inventory one bandage less. A step that counts pushes counts both.
- **A point lands at the second tick after a login,** since the first tick after a puppet counts 0: wait for it rather than write it.
- **A death is a reading:** a door ending the fight pushes `combat_actions` None, and the body's death is such a door, so the protocol read *CA dold* there when the walk out of the range was not reached. `status`, `hero` and `sheet` after the death agreed with the panel.

## 38. The close-out

*(Combat Close-out decomposition, Stage 5's row 14, CO-T1–CO-T10c with CO-T3, CO-T4 and CO-T10 split, 2026-12-13 → 2026-12-14; merged as `9ba64d2` (PR #45), tagged `alpha-20261214`. Tests: one new module, `tests/test_check_seams.py`, plain `unittest` that imports nothing of the game (OQ-CO3); DR14's tests in `tests/test_creature_turn_attack.py` (CO-T6); the forty-one `tests/test_melee_*.py` moved, unchanged, to `tests/test_fight_*.py` (CO-T7); the mutants' records `tools/mutants/co_t1.toml` and `co_t6.toml`.)*

### 38.1 Running it

- **The suite:** run whole once, at CO-T7's end, in Adam's terminal at `f05a45e`, and counted as CO-T8's, since nothing changed after it: 4 828 tests, `OK`, in 2 285.3 s (`ForkTestRunner`, `--parallel auto`); Node, `node --test tests/js/*.js`, 215/215 in the sandbox. The merge's tree differs from `f05a45e`'s in 23 files, all under `docs/`, none read by a test or a tool, so the merge was not run again (CO-T9; §27.1, lesson 246).
- **The map's tools,** from the repository root, in the work machine's session shell: `python3 tools/check_seams.py` (the standard library's `ast`, no game import) and `node tools/check_mermaid.mjs` (Node and the npm registry; `mermaid@12.4.1` and `jsdom@31.3.0` pinned in the script and installed into a temporary directory removed after; exit 0 parses, 1 broken, 2 could not try). Both report and neither gates (`tools/README.md`). At `6b2ef16` (System Map Rev 19): 32 rows, 135 symbols, six with no use found; the block parsed at CO-T10b.

### 38.2 The work machine's session shell

- **git 2.34 and Python 3.10, no Evennia** (§37.1), **and no `sqlite3` binary.** The database is read read-only through Python: `python3 -I` with `sqlite3.connect("file:<the database>?mode=ro", uri=True)` (CO-T9).
- **`/tmp` can hold other sessions' files that cannot be written over,** and a `cat >` into one fails silently in an `&&` chain. Commit texts and scripts go under `$HOME`, written there by heredoc, and the commit's message is read with `git log -1 --format=%B` before the patch is made (lesson 773).

### 38.3 The protocol

- **The form is the wolf's** (§35.3, §36.3): `G0dlet` writes the `py` lines and never enters the wolf's rooms; each line is tried through `CmdPy` first in a one-off test on the branch's code (CO-T8, `~/Hämtningar/co-t8-protokoll.txt`).
- **A `py` line that moves a body without its hooks shows it no room:** `Character.at_post_move`, which looks around (`typeclasses/characters.py:2700`), is a hook, and the client still reads the old one. The protocol says `look` after such a move (CO-T8).
- **`FOLLOWED` is said to the room the wolf leaves,** so the body it follows never reads it, and **a wolf already in a fight takes its next body at its beat through `next_target`, with no warning.** Both were copied from PJ-T26a's protocol, not read in the code (CO-T8; lesson 771).
- **A death makes the wolf forget** (Combat Design DR14): whoever comes back for their corpse is warned again; a body that leaves alive and returns is met with no warning (§35, its dated note).

## 39. The world grid foundation

*(World Grid Foundation decomposition, Stage 6's sub-step 2, XG-T1–XG-T10, 2026-12-16 → 2026-12-17; merged as `3f3fb7c` (PR #47), tagged `alpha-20261217`. Tests: `tests/test_grid_room.py`, `tests/test_grid_commands.py`, `tests/test_grid_map.py`, `tests/test_grid_walk.py` and the grid classes of `tests/test_seeding.py`; the mutants' records `tools/mutants/xg_t1.toml`–`xg_t7.toml`, XG-T4 without one.)*

### 39.1 The grid helper

- **`spawn_grid(*maps)`** (`tests/test_grid_walk.py:112`, imported by `tests/test_seeding.py`) makes the grid's script, adds each map — a module path as `evennia xyzgrid add` adds it, or a map's data as a dict — and spawns them all; it returns the script, whose `delete()` removes every room and exit it made.
- **Two bases use it:** `_GridWalkBase` (`alpha_north`, a character at The Stile) and `_GridSeedBase` (the maps in `MAPS` spawned before each test, none if `MAPS` is empty). Each points `xymap._CACHE_DIR` at a temporary folder, so a test never writes the path matrix into the tree (Evennia Reference §14.13).
- **The grid is deleted before `EvenniaTest`'s own `tearDown`:** a deleted room moves what stands in it home and tells a character so, which needs its account (`objects.py` `clear_contents`).
- **Look a grid room up through `GridRoom.objects`,** never `XYZRoom.objects`: the family query sees only the subclasses a process has imported (Evennia Reference §14.12; lesson candidate 3).
- **A dict map embeds no `prototype_parent`** (Evennia Reference §14.13): a test map given as a dict names its parent by key, `"xyz_room"`. `WALK_MAP`'s two rooms, Open Ground and Safe Ground at (0, 0) and (1, 0), are such a map, and the one that tells a wildcard lookup from the first map's (XGM12).

### 39.2 Running it

- **The suite:** whole, on the branch, on Adam's machine (`ForkTestRunner`, `--parallel auto`): 4 941 tests in 591 s with two failures, then 4 941 `OK` in 590 s after two mends (XG-T9). The two were `tests/test_material_registry.py`'s (g) at `xyz_room` and `xyz_exit`, red since XG-T1 put the contrib's prototype module in `PROTOTYPE_MODULES` (a census: it reads every module prototype through `search_prototype()`). **The neighbour runs of XG-T1–XG-T7 chose modules by the word *Census*** and never ran it: a census is found by what it reads — `search_prototype(`, `PROTOTYPE_MODULES`, a walk of a production folder — not by its name (lesson candidate 16).
- **`test_seeding` takes about 130 s** in the sandbox, and the neighbours — the seventeen modules with *Census* in them, `test_initial_setup_hook`, `test_grid_walk`, `test_grid_map`, `test_forage_tools` and `test_recipe_sources`, and from XG-T9 `test_material_registry` — about 11 minutes, run in the background.
- **Mutants:** `python3 tools/mutate.py tools/mutants/<spec>.toml --parallel 2` in a copy of the repository. **A skipped mutant was not run:** the harness skips one whose `old` matches nothing, and XGM14's matched nothing from XG-T6, which renamed its list, to XG-T9. A spec's `old` is read again after every task that touches its file (lesson candidate 17).

### 39.3 A server in the sandbox

- **It starts** (XG-T8, the first time in this series): a copy of the branch, a `secret_settings.py` with a `TREASURY_DBREF`, `evennia migrate`, and `evennia start` with the superuser from `EVENNIA_SUPERUSER_USERNAME`, `EVENNIA_SUPERUSER_PASSWORD` and `EVENNIA_SUPERUSER_EMAIL`. A `migrate` that applies nothing warns that Evennia's typeclass proxies have no migration: Evennia's, not the game's.
- **A client of the sandbox's own,** outside git: a socket on port 4000 that drops the telnet negotiation, answers the login menu with the name and then the password (there is no `connect` command), and goes through the creation menu like a player. A `py self.msg("PONG <n>")` every 0.2 s, timed on its return, shows whether the reactor is held; strip the colour codes before matching a line.
- **The sandbox has no `sqlite3` binary:** the backup is Python's form (Alpha Runbook §6).
- **A line count read before a command, `L=$(wc -l < file)`, is followed by `tail -n +$((L+1))`,** not `+$L`, which starts at the last line already there (XG-T9's step 2 counted one line too many).

### 39.4 The protocol

- **A spawn is played as the runbook writes it:** `wall`, `evennia stop`, `evennia xyzgrid spawn` answered `Y`, `evennia start`, the seed in the game (Alpha Runbook §7, *A grid map*). Each stop closes every session; log in again after it.
- **What a map stops stating is read through a diff of the map module,** applied and taken back with `git apply` and `git apply -R`: the tag stays through the spawn and goes at the seed, `cleared 1`, then `cleared 0` (XG-T7, XG-T9). `git status` is read at the end.
- **When the grid is loaded** is read in `server.log`, `|grid|` lines, after `evennia reload` and again after the first `look` in a grid room (OQ-XG9).

## 40. The fragment library

*(Biome Fragments Decomposition, Stage 6, BF-T1–BF-T8, 2026-12-18; merged as PR #50, tagged `alpha-20261218`. Tests: `tests/test_room_fragments.py` (26), `tests/test_room_layers.py` (38), `tests/test_room_fragments_hook.py` (26), `tests/test_grid_fragments.py` (9) with its map `tests/grid_fragment_map.py`, and the library's classes in `tests/test_grid_map.py`, `tests/test_grid_room.py` and `tests/test_seeding.py`; the mutants' records `tools/mutants/bf_t1.toml` and `bf_t3.toml`–`bf_t7.toml`, BF-T2 without one.)*

### 40.1 Running it

- **The suite:** counted in the sandbox with `CountRunner` (§27.1), 5 064 at the branch's tip, and run whole on Adam's machine, not in the sandbox, where 5 064 would take about an hour at `--parallel 2` (lesson 757): `Found 5064 test(s)`, `Ran 5064 tests in 602.656s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, on `db9bc0c` (tree `78e8a93`) with the `settings.py` line stashed, the log through `tee` into `~/Downloads/bf-t8-svit.log`. Against the foundation's 4 941 in 590 s, 123 more took 13 s more.
- **The one skip** is `tests/test_room_fragments_hook.py`'s timing of a look, which runs only with `PW_TIME_LOOK=1` (`skipUnless`); a skip in the count is read for its name before the run is called green.
- **The merge's tree** was read before the PR with `git merge-tree --write-tree origin/main origin/feature/biome-fragments`, `344b5cc`: the branch's code with `main`'s documents, differing from the tip only under `docs/`, which no test reads (`git grep` for `docs/` in `tests/` finds docstrings and `tests/test_dev_board.py`'s `docs/board.md`; lesson 246). So the suite was not run again on the merge.
- **Neighbours of a task** were the modules that read the hook, the map or the seed: `test_room_look`, `test_grid_map`, `test_grid_room`, `test_grid_fragments`, `test_seeding` and `test_names_room_messages` beside the task's own (BF-T7: 258 in the sandbox). `test_seeding` is the slow one, about 70–130 s.

### 40.2 What the tests pin

- **The words are tested as a form.** `form_errors(table, map_keys)` checks every written key and every key a map states: the five layers, a line for every state the game rolls and none for `clear`, one sentence a line, no markup, no sky in a time line. Each rule has a made-up table that must fail it, so the check cannot pass by reading an empty or a partial table (lesson 266); the maps' test reads each map's own prototype, never the flattened one, which gives a room that states no `desc` the contrib's *An empty room.* (BF-T5).
- **A line a test expects is taken from `variant_for` and the key's words, layer by layer, never from `lines_for`,** the function under test. A variant quoted in prose is worked out the same way first (BF-T7's Hut).
- **Lines are compared on made-up words of one line a state** in `tests/test_room_layers.py`, so a text reads as the layers it laid; `clear` has a line there, which no written key may have, so that the rule against it is pressed on.
- **A test module's names are one namespace:** a constant added for new classes is given a name no older class uses (BF-T4's `FOUR`; lesson 823).

### 40.3 The mutants

- **BFM1–BFM3 were skipped from BF-T2 to BF-T8:** they wrote a whole key into BF-T1's empty `FRAGMENTS = {}`, and BF-T2 filled it, so their `old` matched nothing. At BF-T8 each makes the same mistake in `forest` as written — the `foggy` line taken away, a night line naming the moon, a base variant of two sentences — and was killed by the two tests that read the module, as predicted. Every `old` in every spec of a slice is counted after each task that touches its file (lesson 500, which this recurs).
- **The six specs were run one after another,** never two at once (they share the test database). All 21 were killed as predicted; each spec's header carries its run line (`13d12b1` in the sandbox, `db9bc0c` at home).

### 40.4 A tag tried on a spawned map

- **What a tag does to a running database's map** was tried in a sandbox server through `evennia shell`, with the server stopped between steps, so no login and no character creation were needed (lesson 805): the deployed tag spawned and seeded as the runbook writes it, then the merge's code with a start and no spawn, then a spawn on the merge's code. A probe read every room of `alpha_north` — the room's own data, a `look` by a plain character, and the seed's answer — into a JSON file per step, and the files were compared.
- **Both sides of a comparison are read at the same point of their steps.** The first read of the old tag looked before its own seed and the merge's after it, so three of twelve looks differed by the seed's join and nodes, not by the code; read again after the seed, twelve of twelve were alike (lesson 828).
- **What it showed** is in the Alpha Runbook §7, *The fragment library on a running database*.

## 41. The large surfaces

*(Large Surfaces Decomposition, Stage 6, LS-T1–LS-T12, 2026-12-18 – 2026-12-20; merged as `623268e`, PR #51, tagged `alpha-20261220`. New tests: `tests/test_atlas_extraction.py` (20), `tests/test_atlas_maps.py` (85), `tests/test_direction_commands.py` (21), `tests/test_room_refusals.py` (12) and `tests/test_grid_edges.py` (3) with its two maps in `tests/grid_edge_atlas.py`; the large surfaces' classes in `tests/test_grid_map.py`, `tests/test_seeding.py` and `tests/test_grid_creatures.py`; the mutants' records `tools/mutants/ls_t1.toml`–`ls_t8.toml`. Counts by `CountRunner` at `442de82`.)*

### 41.1 Running it

- **The suite:** counted in the sandbox with `CountRunner` (§27.1), 5 230 at the branch's tip and again on `main` after the merge, and run whole on Adam's machine (lesson 757): `Found 5230 test(s)`, `Ran 5230 tests in 625.387s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed, the log through `tee` into `~/Downloads/ls-t11-svit.log`. The handoff had said 5 134, from a sum that began where the count stood before LS-T1 and left out LS-T1–LS-T4's 96 tests: a suite's figure is read from the runner (lesson 442, refined by 744). Against the fragment library's 5 064 in 602.7 s, 166 more took 22.7 s more.
- **The one skip** is still `tests/test_room_fragments_hook.py`'s timing of a look (§40.1).
- **The merge's tree** was read before the PR with `git merge-tree --write-tree origin/main origin/feature/large-surfaces`, `5a5a90d`: `main`'s changes since the merge base are documents, none read by a test, so the suite was not run again on the merge.
- **The generator and the extraction need no database:** `tests/test_atlas_extraction.py`, `tests/test_atlas_maps.py` and `tests/test_room_refusals.py` are `unittest.TestCase` or `SimpleTestCase` and read the committed files under `world/atlas/` and `world/maps/`; the walks (`test_direction_commands`, `test_grid_edges`) spawn maps through §39.1's helper.

### 41.2 What the tests pin

- **The committed maps are the generator's.** `TestTheCommittedModules.test_every_open_map_is_committed_as_the_generator_writes_it` runs `tools/atlas_maps.py` on `world/atlas/knagoz.json` and holds its output equal to the five modules, so a change to the generator or the extraction is a diff in a map before a deploy (LSD2); a changed copy is seen and left as it was.
- **The extraction is a form:** QP2's columns, the water cells with id and point, a lake that names its cells, marker 0 kept (lesson 833), no struck field, the provenance, and the same export giving the same bytes (`TestTheImporter`, `TestTheCommittedFile`).
- **Rooms, nodes and creatures against oracles:** each cell's rooms, nodes and creatures are worked out a second way in the test module and compared; and what a guarantee is about is tested where it holds — a spring never more than ten steps away and no world block holding two nodes of a prototype across the five cells, not cell by cell, since a block cut from each map's frame still gave each cell its spring (lesson 837).
- **Opening a neighbour moves nothing:** the origin, the nodes and the creatures of a cell stand still when a neighbour is opened (LSD10; `test_the_origin_stands_still_when_a_neighbour_is_opened` and its twins), and 4115's rooms stand where they stood alone.
- **Every edge node leads somewhere and back:** on every map in `GRID_MAPS` and on the two maps of `tests/grid_edge_atlas.py`, an `EdgeNode`'s target is a room on a map the grid knows, with a node back (`tests/test_grid_map.py` `TestEveryEdgeNode`, LSD9, LSD16 (c)); walked across in `test_grid_edges`, where a missing target fails at the `add`.
- **A map's rooms leave its edge nodes out.** The tests that walk a map's nodes take every node but an `EdgeNode` (`tests/test_grid_map.py`, the helper at `:164`), and `MAX_ROOMS = 625` is a ceiling on those (LSD11). In the game a map's rooms are counted with `GridRoom.objects.filter_xyz(xyz=("*", "*", <map>))`, never by its Z tag, which its exits carry too (Evennia Reference §14.1, Rev 57).
- **A refused step answers in words, never *Command 'north' is not available*:** an exit wins by its key and its alias, and each direction gives its own kind's line (`test_direction_commands`); every kind a map states has words, and the words are a form (`test_room_refusals`).
- **A test that adds a map to a grid already loaded reloads after `add_maps`,** as `evennia xyzgrid add` does (`launchcmd.py:285–287`): `tests/test_seeding.py` adds 4115's stand-in so before it spawns (LS-T5), and without the reload the spawn spawned nothing (lesson 836). §39.1's `spawn_grid` needs none, since a new grid loads its maps the first time they are asked for.

### 41.3 The mutants

- **Eight specs, `ls_t1.toml`–`ls_t8.toml`, LSM1–LSM25,** one to each of LS-T1–LS-T8; LS-T9 generated data and has none. At LS-T11 every `old` in them matched once, and the eight ran in the sandbox one after another, 25 of 25 killed (the counts are in the decomposition's LS-T11 *Shipped* line). Predicted from the tests as they stood, with *at least* where a spec's modules had gained tests since its header was written; LSM22 and LSM24, given 6 exactly, killed 11 and 8 (lesson 838).
- **Every `old` in every spec** is counted before a spec runs (lessons 500, 657). At `442de82`, 182 of 648 in 49 of the 140 specs match other than once, and 33 of those specs name a file that is gone, which `tools/mutate.py` refuses whole (BACKLOG *The mutant specs' `old`s that match other than once*). The count, from the game directory:

```
python3 -I - <<'EOF'
import collections, glob, pathlib, tomllib
total, bad, refused = 0, [], set()
for spec in sorted(glob.glob("tools/mutants/*.toml")):
    for m in tomllib.load(open(spec, "rb")).get("mutant", []):
        total += 1
        path = pathlib.Path(m["file"])
        n = path.read_text().count(m["old"]) if path.is_file() else None
        if n != 1:
            bad.append((spec, m["id"], m["file"], n))
        if n is None:
            refused.add(spec)
print(total, "olds,", len(bad), "match other than once, in", len({b[0] for b in bad}), "specs;", len(refused), "specs refused whole")
for (f, n), k in collections.Counter((b[2], b[3]) for b in bad).most_common():
    print(k, f, "missing" if n is None else n)
EOF
```

It answers `648 olds, 182 match other than once, in 49 specs; 33 specs refused whole` at `442de82`; `missing` is a file that is gone, `0` an `old` that matches nothing.

### 41.4 The protocol

- **Played whole at home and walked on the box** (LS-T11): LS-T5's, LS-T6's, LS-T7's and LS-T9's in-game checks together — the walk from the Old Temple to Open Heath and north into the cell, the square's hedge and the sea's lines, the dens read by their prototype tag and not visited, the walks to a spring, `hunt rabbit`, the seven borders crossed and crossed back, the bog's line and the sea's, and the time-of-day layer at evening and at dusk. The box answered as home did.
- **A step taken with the server stopped is checked in the shell just before it** — `evennia status` at home, `systemctl is-active evennia | grep -qx inactive` on the box (lesson 839).
- **A figure from the sandbox is not promised for the box:** the box ran the same steps about twice as long (lesson 840; Alpha Runbook §7, *The peninsula on the box, measured*).

## 42. The decay clock

*(Decay Clock Decomposition, Decay Design's step 1, DK-T1–DK-T4, 2026-12-20; merged as `ccefc03`, PR #52, tagged `alpha-20261220-2`, not deployed — the roe deer's RD-T4 takes it to the box. New tests: `tests/test_decay.py` (30: the two counters, then an item's record) and `tests/test_corpse_clock.py` (14: the corpse on the clock); changed: `tests/test_death_contract.py`, and one line each in `tests/test_corpse_expiry.py`, `tests/test_harvest_guard.py` and `tests/test_sweeper.py`. The mutants' records `tools/mutants/dk_t1.toml`–`dk_t3.toml`; DK-T4 has none.)* *(Rev 49, 2026-12-25: the decay clock is on the box since 2026-12-21, inside `alpha-20261221`.)*

### 42.1 Running it

- **The suite:** counted in the sandbox with `CountRunner` (§27.1), 5 274 on the branch and 5 230 on `main`, +44 — DK-T1 and DK-T2's 31 and DK-T3's 13 net, as predicted, and the same +44 by a static count of `def test_` in `tests/` (5 201 → 5 245). Run whole on Adam's machine (lesson 757): `Found 5274 test(s)`, `Ran 5274 tests in 632.749s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed and back, the log through `tee` into `~/Downloads/dk-t4-svit.log`. Against the large surfaces' 5 230 in 625.4 s (§41.1), 44 more took 7.4 s more. The skip is still §40.1's.
- **The receipt is the log, not the screen.** A screenshot of the run ends in *Destroying test database…*, after the lines that say what ran; the run is read with `grep -E "^Ran |^OK|^FAILED|^Found"` on the log `tee` wrote.
- **The merge's tree** was read before the PR with `git merge-tree --write-tree origin/main origin/feature/decay-clock`, `f6900d9`, in the sandbox and at home: the branch's own, since `docs/` on the branch was `main`'s. The suite was not run again on the merge.

### 42.2 What the tests pin

- **The BACKLOG entry's case, red on the old code.** `TestTheEntrysHundredHours` (`test_decay`) takes a hundred hours of summer rain and then clear: a clock that read the whole span at today's rate would fall from 300 to 200. `TestTheEntrysCase` (`test_corpse_clock`) takes it on a body — the age does not fall when the rain stops, the stage never steps back, an expired body does not come back.
- **Many reads say what one says, and a read writes nothing:** the counters between two wakes, many wakes against one, a season turning between wakes (booked at the rates frozen at the stamp), a game clock set back by up to a minute after a crash; an item's `age` equal before and after a reading (`TestManyReadsAndOne`, `TestASeasonTurningBetweenWakes`, `TestAClockSetBack`, `TestAReadWritesNothing`).
- **Both writers of the weather go through the one setter,** `WeatherScript.set_weather`: the admin command and the wake each book the hour after a change at the new weather's rate (`TestTheWritersGoThroughTheSetter`). A fault in the clock is caught apart from the roll, so the weather still turns (`TestAFaultInTheClockLeavesTheWeather`, OQ-DK1).
- **The record holds the place.** `age` reads the record and not the room: a cellar flag cleared under a lying thing, or a raw assignment of `location` (Decay DKP15), is not read until a settle (`TestTheRecordHoldsThePlace`); a move settles and keeps the age (`TestAMoveIntoACellar`, `TestAMovedBody`, with `move_to` and a staff `tel`); two settles in a row book the span once.
- **A body from before the clock is adopted at its first reading** at the old product's age, and only more after; a reading leaves its record as it was; a move adopts first, at the place it reached, and never reaches the log (`TestAdoption`, `TestAMoveAdoptsFirst`).
- **The contract's words are strings written out by hand,** equal to what they were before the clock (`eeab16d`), so a change is a decision and not a drift (`TestTheContractsWords`); its fastest rate is `decay.fastest_rate()`, read and not typed (`TestTheContractReadsTheClock`); the grace still reads the unscaled clock (`test_death_contract`'s `TestGraceClockIsUnscaled`).
- **A test gives a body its age with `decay.age_by`, never with `death_time`.** The game clock is pinned by `mock` (`clock_at()` in `test_death_contract`), and `NOW` lies before the test database's game time, so the counters, which are read lazily from the weather script, stand still inside the block, and a body's age is exactly what `age_by` gave. `death_time` is set as well where the grace is read (`make_corpse`). The three tests that forced an expiry with `death_time = 1` give `decay.age_by(corpse, 1000)` since DK-T3.

### 42.3 The mutants

- **Three specs, `dk_t1.toml`–`dk_t3.toml`, DKM1–DKM17,** one to each code task (DK-T1's two extra mutants renamed DKM16 and DKM17 in `b121fd7`). At DK-T4 every `old` was counted first and matched once (§41.3), and the sandbox's test database was read before the run — the season, the weather and the game time that `dk_t3.toml`'s prediction rests on, written in the spec. 17 of 17 were killed, each count as predicted, 74 failures; the counts are in the decomposition's DK-T4 *Shipped* line.
- **A spec's `modules` may name a test class as well as a module.** `dk_t1.toml` is held to DK-T1's ten classes of `tests.test_decay`, since DK-T2's record tests in the same module read the counters too and would add to every count; `dk_t3.toml` names `tests.test_corpse_clock` whole and three classes of `test_death_contract` and `test_decay`; `dk_t2.toml` names `tests.test_decay` whole. A spec held to classes stays its task's as the modules grow, and its baseline is the classes' count. A test class that is renamed is searched for in the older specs that name it: DK-T3 renamed `TestTheTablesStandInTwoPlaces` to `TestTheContractReadsTheClock`, and `dk_t1.toml` was mended in the same commit.

### 42.4 The protocol

- **Played at home in one sitting** (DK-T4, 19.35–19.57, summer), each `py` line tried through `CmdPy` in the sandbox first: the bodies with no record listed without reading their age, since a reading adopts; the counters, the stamp and the frozen rates printed before; a body from before the clock read twice beside the old code's formula; a change of weather at the body; the body taken into the Old Temple in rain by `tel`; a reload between two wakes, with both counters before and after; `decay.age_by` as the protocol's own expression; `help death`; the body's end. What each step showed is in the decomposition's DK-T4 *Shipped* line.
- **The listing line prints each body's `typeclass_path`,** and a prediction of when a body goes out reads it first: a player's body (`PlayerCorpse`) goes at 288 hours, a creature's at 144. The body taken was Adam's own, and the prediction had read 144.
- **`tel` in a protocol takes a dbref,** since a room's name can match more than one room (`tel #13164 = #3`).
- **Between two STOPPs whose game time is not measured, relations are predicted, not values:** the counters only forward, in the ratio of their rates (3 : 2 in summer rain), not a figure they will read. The estimate *about 5.9* before the reload was too low by the time between the STOPPs, not by the code.
- **A body's expiry is forced with `decay.age_by`, its grace with `death_time`** (§34.3's note): `age_by(b, 140)` took a player's body at 149.91 hours to 290.45, and it crumbled at the next arrival in its room.

## 43. The roe deer

*(Roe Deer Decomposition, Forest Species Design's wave 1a, RD-T1–RD-T4, 2026-12-21; merged as `f8f6c30`, PR #53, tagged `alpha-20261221` and deployed on `pw-alpha`. New tests: `tests/test_roe_deer.py` (11: the deer, its hunt, its body, its venison). Changed: `tests/test_atlas_maps.py` (the peninsula's counts, 4115's module and a new `test_the_warrens_an_earlier_row_took`) and `tests/test_creature_spawn.py` (a new `test_every_row_of_the_creature_table_names_a_creature_prototype`). The mutants' records `tools/mutants/rd_t1.toml` and `rd_t2.toml`; RD-T3 and RD-T4 have none.)*

### 43.1 Running it

- **The suite:** counted in the sandbox with `CountRunner` (§27.1), 5 287 on the branch's tip and 5 274 on `main`, +13 — RD-T1's 11 and RD-T2's two. Run whole on Adam's machine: `Ran 5287 tests in 630.704s`, `FAILED (failures=1, skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed, the log in `~/Downloads/rd-t3-svit.log`. The one failure was not the branch's: `test_dev_board`'s `test_card_count_is_lock_b`, 23 cards against lock B's 20, red on `main` since DK-T5c's docs commit (`6ba578f`; lesson 246). It was mended on `main` before the merge (`927c700`), and `test_dev_board` run on the merge's tree, 22 OK; the rest of the suite was not run again, since only `docs/board.md` differed. The skip is still §40.1's.
- **A docs commit that touches `docs/board.md` runs `test_dev_board`** before it is delivered, as RD-T5 did.
- **The merge's tree** was read before the PR with `git merge-tree --write-tree`, `b79b5e3`, and the merge `f8f6c30` gave it.
- **`tests.test_atlas_maps` runs under plain `unittest`,** with SciPy and without Django (its docstring), so a test that needs a prototype goes in a module that already has Evennia's (lesson 861): the table's test is in `tests/test_creature_spawn.py`.

### 43.2 What the tests pin

- **The deer's fields as a table, cell by cell** (`TestTheRoeDeer`), so a number that drifts fails by its name; its figures by CE4 and CE7 (10 General Hit Points, Critical Wound 5); Resilience worked out, not stored. The value is read, not `attributes.has()`: `flee_skill` is an `AttributeProperty` with `autocreate`, and the class writes its 30 at creation (lesson 857).
- **It is hunted, not fought** (`TestItIsHuntedNotFought`): `hunt` rolls against 50, the opposed check spied as `tests/test_hunt_resolution.py` does, and a won hunt leaves a body named *roe deer corpse* with `creature_type` `roe_deer`.
- **Its body** (`TestItsBody`): the listing names three parts, and `harvest` through the command gives four `deer_meat`, two `raw_hide` and two `bone` at SIZ 8. `setUp` has the wound dice raise where the path should roll none: at minus 3 on a rating of 6 the Resilience test decides whether the deer dies, which made RDM3's count move between runs (lesson 592).
- **Its venison** (`TestItsVenison`): `eat venison` restores 15 and deletes the portion; `venison` names the deer's meat alone beside a rabbit's; `look deer` finds the animal beside venison. The test carries one portion; four carried ask which (lesson 858; BACKLOG *`eat` asks which of several identical portions*).
- **The peninsula's counts** (`tests.test_atlas_maps`): rabbit (12, 82), deer (4, 36); 4115's module, 80 rooms of its own, seven with a wait; and the warrens the deer's row took from an earlier row named by their coordinates — (15, 1) of 4114 and (8, 10) of 4116 to the deer, (3, 5) of 4116 to the wolf — so that a later row that moves them is seen.
- **Every row of `CREATURES` names a creature prototype** found by its exact key — `search_prototype` matches a part of a key too (lesson 860) — whose typeclass is `Creature` or a child, with the species tag `_count_species` reads. Red on a scratch commit with the row and without the prototype, `('forest', 'roe_deer', '0 prototypes')`, not kept.
- **The registry's test (h) checks six pairs,** since `raw_hide`'s and `bone`'s `source` name the three templates by key (`world/material_registry.py:201`, `:215`); its floor of 2 is unchanged.

### 43.3 The mutants

- **Two specs, `rd_t1.toml` (RDM1–RDM4) and `rd_t2.toml` (RDM5–RDM9).** RD-T1's: RDM1 2, RDM2 3, RDM3 5, RDM4 1, after two corrections (a test of `attributes.has` that survived RDM1 was removed; the wound dice made to raise). RD-T2's: RDM5–RDM8 2 each, RDM9 3, baseline 27. At RD-T3 every `old` was counted once on the tip and all nine were killed as predicted.
- **A mutant of the data a generated file mirrors is run against the plan's classes, not the drift test** (lesson 859). `rd_t2.toml` changes `CREATURES` alone, and its `modules` name `TestTheCreatures`, `TestTheCommittedExtraction` and the table's test's class, leaving out `TestTheCommittedModules`: its drift test and `main --write` would kill every mutant whatever the row's tests said. *Rejected* at RD-T2's STOPP 0: a `prepare` step in `tools/mutate.py`, and the mutants run by hand with `--write` between.
- **The older specs that run a changed module** (`dr_t2`, `dr_t3`, `ls_t2`, `ls_t4`–`ls_t8`) were not run; their headers predate RD-T2's two tests, and their counts are read again before they are next run (lesson 689).

### 43.4 The protocol

- **At home, the running database's order rehearsed first** (RD-T3): stop, backup, `migrate` (*No migrations to apply.*, with Django's note, Alpha Runbook §7), the spawn in 389 s, start, the seed — `created 0` throughout, `joined 6`, `cleared 0`, `stranded 0`.
- **The half hour met by the stamp** (OQ-RD3): the room's stamp written 1 800 s back in the server's runtime, and a tick run by hand, `GLOBAL_SCRIPTS.creature_spawn.at_repeat()`; *a roe deer*, the stamp `{}`. Forest `#877` (8, 18) of 4115 at home, `#1036` on the box.
- **A hunt planned with its odds** (lesson 602): seven `hunt roe deer` at Adam's Hunting gave flights and stalemates and no kill, FA6's 50 at work, so the protocol raises Hunting for one hunt with `trait.mod = 150 - t.current` and puts it back, read back as `mod` 0.
- **Harvest, then eat with the whole harvest in hand** (lesson 858): 4 of meat, 2 hides, 2 or 3 bones; *Lean and chewy raw*.
- **The rabbits of a warren that became a deer room** are read by a line of dbref, room and home, written with no `;` and each `lambda` on its own parameter, and proven through `CmdPy` on `tests.grid_creature_map`'s warren before it is typed on the box; what it read at home and on the box is in BACKLOG *A creature whose home no longer names its species*.

## 44. The food

*(Food Decomposition, Decay Design's step 2 and Cooking's slice 1, FO-T1–FO-T12, 2026-12-21 – 2026-12-24; merged as `39b8b11`, PR #54, tagged `alpha-20261224`, not deployed — the water vessels' VS-T5 takes it to the box. New tests, 166 in nine modules: `tests/test_food_clock.py` (15), `test_food_statue.py` (5), `test_food_inheritance.py` (7), `test_eat_stage.py` (11), `test_food_sweep.py` (12), `test_drying_rack.py` (22), `test_drying.py` (26), `test_fire.py` (39) and `test_roast.py` (29); and `tests/test_decay.py` from 30 to 47. Changed: `test_activity_log`, `test_client_state`, `test_corpse_expiry`, `test_min_skill_ladder`, `test_recipe_mastery` and `test_sweeper`, none with a test more or less. The mutants' records `tools/mutants/fo_t1.toml`–`fo_t11.toml` and `fo_t7b.toml`; FO-T12 has none of its own.)* *(Rev 49, 2026-12-25: the food is on the box since 2026-12-25, inside `alpha-20261225`.)*

### 44.1 Running it

- **The suite:** 5 470, +183 on the roe deer's 5 287 (§43.1), and +183 by a static count of `def test_` in `tests/` (5 258 → 5 441). Run whole on Adam's machine on the branch's tip, `2bf923d`: `Ran 5470 tests in 659.999s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed. The merge's tree differs from the branch's in four documents, so it was not run again; `test_dev_board` and `test_activity_report` were run on it. The skip is still §40.1's.
- **A task's targeted run** is its own module with `tests.test_decay`, `tests.test_corpse_clock` and what a search of the tests for the changed names gives; for FO-T8 and FO-T11 that was 91 and 86 modules. Two counts of the recipe catalogue follow every new recipe: `test_min_skill_ladder` and `test_recipe_mastery`.

### 44.2 What the tests pin

- **A record from birth, and a place of its own for what is carried** (`TestAFoodIsBornOnTheClock`; `test_decay`'s `TestACarriedThing`): a pack reads the sheltered counter at 1 in any room, so a carrier who walks in from the rain needs no hook. A food with no record is adopted once, fresh (`TestAFoodWithNoRecord`).
- **The statue** (`test_food_statue`): the pack holds its age through the stone while a food on the floor beside it goes on; a gift to a statue stops; a player's corpse is settled after the death's move, which runs no hooks.
- **Meat as old as its body** (`test_food_inheritance`): one for one from the body's age on the clock, on every meat part; hide and bone carry no record.
- **`eat`** (`test_eat_stage`): the oldest portion that is not off; half for turning, seven of fifteen; an off food refused to a full eater for what it is; unlike foods under one word asked about; pieces past their end ended with one line.
- **One sweep** (`test_food_sweep`): one line to the room for all its food, the bearer alone told of a pack, once for each stage; a food in a chest on a floor is not swept (`test_a_food_in_a_chest_on_the_floor_is_not_swept`, OQ-FO6), pinned so that it is a choice.
- **The drying counter** (`test_decay`'s `TestTheDryingCounter` and the two after it): it stands still in rain and snow, runs at half in fog and with the season, and every weather in `WEATHER_STATES` has a row; a script from before it, with two counters, loses nothing of them.
- **The rack** (`test_drying_rack`, `test_drying`): what may hang and each refusal's own line; the stamp set on arrival and taken off when the piece leaves; twelve drying hours in each weather and season; hours past dry not counted against a piece (`TestALateReading`); a rack no one looks at through the rain after (`TestTheWeathersWake`); a dried piece named in the same `get` that dried it.
- **The fire** (`test_fire`): rain puts it out as the weather turns, by the wake and by the admin's command, and a reading is the net; under a roof it is left alone; its cap, its words by what is left, its ash.
- **The roasts** (`test_roast`): the fire asked for at the start and again at the end, the meat untouched if it has gone out; the roast born at the share of its life the meat had used; the oldest good portion taken when none is named.

### 44.3 Moving time

- **Three expressions, each shared by the tests and the protocol,** beside the thing it moves: `decay.age_by(obj, hours)` makes a thing older; `drying_rack.dry_by(piece, hours)` is that many hours of clear weather for a piece that hangs, dried and older; `fire.burn_by(fire, hours)` lets a fire have burned or lain cold.
- **Each moves its thing past the weather.** `dry_by` dries in any weather, so it cannot show that rain stops the drying; `burn_by` meets no rain. Those take a test that turns the weather and moves the clock (`ClockMixin`, `DryingMixin`), or real time in play (lesson 868). *(Rev 56: `ClockMixin` mutes `broadcast_weather_change`, §48.2.)*
- **`Fire` is made cold.** One made with `create_object` and never given `kindle()` reads as ash of long ago and ends at the first look; `build fire` is the road.

### 44.4 The mutants

- **Twelve specs, FOM1–FOM77,** the document's numbers first and each task's own after the range. At FO-T12 all seventy-seven were killed on the tip, with DKM1–DKM17 again, 94 of 94, each by the tests expected. `FOM8` falls to two and not the one in its header, since `look` ends a food (FO-T6).
- **Three specs had stopped matching on the branch and nobody had seen it:** `FOM34` twice since FO-T9, `DKM2` not at all since FO-T7 and `DKM16` since FO-T9, each `SKIPPED` without a fault. They were re-aimed in `8b79ce4`. Every `old` of every spec is counted when production code changes, §41.3's script (lesson 657). 182 of the 751 in the 157 specs still match other than once, none of them this slice's, as before it (BACKLOG *The mutant specs' `old`s that match other than once*).

### 44.5 The protocol

- **Played at home in twenty minutes** (FO-T12, 2026-12-24, 18.01–18.22, summer), tried through in the sandbox first: a hunt, a body cut sixteen hours old, the rack, the fire, a roast, rain, a log-out, the pack and a sweep. Its figures are in the decomposition's FO-T12 *Shipped* line.
- **One real wait carries everything that needs one:** 704 seconds of summer rain, with meat on the ground as the control. It aged by 2.35 hours and the exposed counter with it, while the drying counter stood and the pack of a character logged out moved by the seconds of the log-in alone.
- **A step that is to show which portion is taken names none of them:** `eat venison`, never `eat 1-venison` (lesson 862). A step that waits for a refusal by a lock says `quell` first.
- **The activity report shows little of it:** `consume` has no view and `crumble` counts three kinds of thing as one, so `stage`, `put_out_by` and `hours_lost` are read with `tail` (BACKLOG *The activity report does not show what is eaten, or what a `crumble` was*).

### 44.6 An older database, and the road back

- **A database from the box's tag is made by starting that tag,** in a clone of its own with `EVENNIA_SUPERUSER_USERNAME`, `_PASSWORD` and `_EMAIL` set, and spawning what the older code would have made; then `git checkout` of the newer tag over the same `server/evennia.db3`. Each step runs as `evennia shell -c`, a process of its own, so nothing is left in memory from the code before. That is not a running server's reload, and says so in the runbook.
- **`CmdPy` by hand is run to its end,** `list(cmd.func())`, and needs a session to send an error to (§36.3; Evennia Reference §32); without either it answers nothing, which looks like an empty answer.
- **What it showed** is in Alpha Runbook §7, *The food on a running database*.

## 45. The water vessels

*(Water Vessels Decomposition, Water Design's slice 2, VS-T1–VS-T5, 2026-12-24 – 2026-12-25; merged as `31a838d`, PR #55, tagged `alpha-20261225` and deployed on `pw-alpha`, with the food in it. New tests, 80 in three modules: `tests/test_leather_vessels.py` (22), `tests/test_pour.py` (26) and `tests/test_due.py` (32: the tool of §45.3, no game in it). Grown: `tests/test_water.py` from 50 to 62, `test_recipes_command` from 29 to 33, `test_names_room_messages` from 25 to 27 and `test_seeding` from 88 to 89. Changed with none more or less: `test_activity_sites`, `test_full_gauges`, `test_min_skill_ladder`, `test_names_census` and `test_recipe_mastery`. The mutants' records `tools/mutants/vs_t1.toml`–`vs_t4.toml`, `vs_t3b.toml` and `vs_t4b.toml`, with `recipe_gate.toml` and `due.toml`; VS-T5 has none.)*

### 45.1 Running it

- **The suite:** 5 569, +99 on the food's 5 470 (§44.1), and +99 by a static count of `def test_` in `tests/` (5 441 → 5 540). Run whole on Adam's machine on the branch's tip, `ffbbf42`: `Ran 5569 tests in 671.623s`, `OK (skipped=1)`, `ForkTestRunner` with `--parallel auto`, the `settings.py` line stashed. The merge adds three documents to the tip, so it was not run again. The skip is still §40.1's.
- **A task's targeted run** is `tests.test_water`, `tests.test_leather_vessels`, `tests.test_pour`, what a search of the tests for the changed names gives, **and every census that walks the source**: VS-T4 wrote two room lines in an old file, and only `tests/test_names_census.py` saw it (lesson 499).

### 45.2 What the tests pin

- **Two classes by one difference** (`test_water`'s `TestAPlainVessel`): a plain `WaterVessel` is filled, worn and emptied as a `Drink` is, is not mended, and has no `restore_amount`; a `Drink` keeps its stored path, so a skin from before needs no migration.
- **The two recipes** (`test_leather_vessels`): what each asks for, that who has not learned it keeps the ingredients, and the bands' draughts, condition and fills. `skin` with both skins carried asks which, and `waterskin` alone is the gourd (`TestWhichSkin`).
- **What a bucket drunk from costs** (`TestDrinkingFromTheBucket`): the test that holds the number is a comparison, a bucket of each make against the gourd's draughts, so it falls for a new spill and for a new capacity alike. Its loop is bounded (lesson 870).
- **`pour`** (`test_pour`): as much as there is room for, or all there is; the vessel filled wears as at a source and the other not at all, so that a skin filled from a bucket lasts no longer than one filled at a spring; unlike kinds are refused either way; a spent vessel splits and the water stays where it was; no line in the activity log and no push.
- **How full, in words** (`test_water`'s `TestHowFull`, `TestLookSaysHowFull`): every draught of a vessel of 5, 8 and 20 has its sentence written out, the kind named, and the line stands between the description and the condition.
- **The recipes' visibility gate** (`test_recipes_command`'s `TestTheVisibilityGate`): each of two characters, one who has learned a recipe and one who has not, asks both the list and the detail, since a test of either cannot see the two drift apart.
- **The seed** (`test_seeding`): 22 scrolls on a new database, and exactly the vessels' two on one seeded before them.

### 45.3 The mutants, and `tools/due.py`

- **Six specs, 34 mutants:** VSM1–VSM21 are the document's numbers and VSM22–VSM34 the tasks' own after the range, with `VSM4b` beside them and without `VSM3`, which aimed at `drink`'s refusal of the bucket and was taken out when the refusal was. Each was run at its own task and all were killed; the whole was not run again at the merge.
- **`python3 tools/due.py <files>`** prints what a change makes due: BACKLOG triggers, mutants whose `old` no longer matches once, and System Map lines. It is the first line of a STOPP 0 and is run again before the commit. In this slice it found the gate's missing test at VS-T2, and `GRM40` of the gear slice at VS-T4b before the change that would have moved it.
- **It reads and does not judge:** at the close it gives `DRM99`, which has matched nothing since the projectiles, and a BACKLOG entry about another class's `get_display_desc`. Each line is read.

### 45.4 The protocol

- **Played at home at each task, and whole on the box** (VS-T5, 2026-12-25; Alpha Runbook §7, *The water vessels on a running database*): a gourd from before the tag filled, drunk from and emptied, 8 less on its condition; a bucket filled at the Brook and poured a room away; `drink bucket`.
- **`look` is the reading,** not `py`: *It is more than half full of fresh water.* Until VS-T4b the steps read the draughts with `py`, which was the sign that a player could not know them (lesson 872).
- **Two pairs of alike things are typed by number:** `craft leather bucket from 1-leather, 2-leather, 1-stick, 2-stick, twine using needle`.
- **A scroll is placed with `reseed_scroll`,** not with a whole `seed_world()`, which holds the server for minutes.

### 45.5 The road back, walked

- **The trial of a road back walks out of the room** with the new thing standing in it, on the old code, and not only looks at the thing (lesson 869). A class the old code lacks gives Evennia's own `DefaultObject`, and no one can leave a room it stands in. The two lines that mend it are the runbook's, *The road back from the vessels*, and a tag with a new class for a thing that can stand in a room adds its path to the first.
- **The older database** is made as §44.6 says.

## 46. The shore and the fish

*(Fishing Decomposition: the Coast note whole and the Fishing note's slice 1, FI-T1–FI-T17, 2026-12-25 – 2026-12-26; merged as `e21a7ae`, PR #56, and `d84f6ec`, PR #57, tagged `alpha-20261226`, not deployed *(Rev 52: deployed on 2026-12-26, FI-T18)*. New tests, 236 in seven modules: `tests/test_fishing_skill.py` (15), `tests/test_fishing_draw.py` (25), `tests/test_fish.py` (19), `tests/test_fishing_ground.py` (16), `tests/test_hand_line.py` (18), `tests/test_rotting_log.py` (21) and `tests/test_fishing.py` (122). Grown: `test_atlas_maps` from 86 to 96, `test_seeding` from 89 to 101, `test_water` from 62 to 75, `test_roast` from 29 to 41, `test_drying` from 26 to 33, `test_drying_rack` from 22 to 23 and `test_room_fragments` from 26 to 27. The mutants' records are `tools/mutants/fi_t2.toml`–`fi_t16.toml`; FI-T1, FI-T5 and FI-T13 have none.)*

### 46.1 Running it

- **The suite:** 5 861, +292 on the vessels' 5 569 (§45.1), and +292 by a static count of `def test_` in `tests/` (5 540 → 5 832). Run whole in a worktree on the merge's tree: `Ran 5861 tests in 1007.927s`, `OK (skipped=1)`. The shore's merge had 5 603. The skip is still §40.1's.
- **In a worktree** the local line of `settings.py` is not there, so nothing is stashed, and the game's own tree is left alone (`CLAUDE.md`, *Tests*).

### 46.2 What the tests pin

- **The shore's rooms** (`test_atlas_maps`): the counts on the five maps typed by hand, 152 rooms, 52 grounds and 52 logs, and `room_keys` against the plan's own coast, reached by two roads.
- **The seed's pass** (`test_seeding`): bare it counts and names, with `remove_gone=True` it deletes; the settlement's nodes, and a creature whose home is off the map, are never asked.
- **The draw** (`test_fishing_draw`, no database): the table's words are the world's own, a season or a floor shuts a species out, and an hour or a weather never does.
- **A beat** (`test_fishing`): both `delay`s are mocked and each beat is called by hand, so no reactor runs. Two things are held still, the die (`random.random`: 0.99 for no fish and a rest, 0.0 for a fish and a run) and the tests (`skill_check`, `opposed_check`).
- **Names** (`test_fishing_ground`, `test_hand_line`, `test_rotting_log`): what `eat fish`, `drink water`, `line` and `look log` find beside the new things (lesson 878).
- **What they cannot show:** a reload in the middle of a cast, and the pace of eight real seconds. Both were read on a server.

### 46.3 The mutants

- **Thirteen specs, 99 mutants,** FIM1–FIM103 without FIM39, FIM47, FIM77 and FIM78, which later tasks took out with the code they aimed at. All were killed: the shore's sixteen and the 37 of FI-T6 to FI-T12 again at their merge, the 46 of FI-T14 to FI-T16 at their own tasks the same day.

### 46.4 The protocol, with its luck set

- **Set and shown in one line.** Until the next `reload`, a value of `world.fishing` can be set in the game. This one makes a fish come on every beat that may have one, always a cod, and answers `(1, 'cod')`; it was tried through `CmdPy`:

```
@py self.msg(repr((lambda m: (setattr(m, "SIGN_CHANCE", 1), setattr(m, "draw", lambda *a: "cod"), m.SIGN_CHANCE, m.draw())[2:])(__import__("world.fishing", fromlist=["x"]))))
```

- **Four values, for a fish at the first cast** *(Rev 52, 2026-12-26; FI-T18)*. With the two above the bite can still fail, which reads the same below Fishing 40, and the fish can still run. This line sets the bite and the run too, and answers `(1, 0, 'cod', 100)`; played on a copy and on the box, a cod on the first cast both times, with `reel` at each new line about the fish:

```
@py self.msg(repr((lambda m: (setattr(m, "SIGN_CHANCE", 1), setattr(m, "RUN_CHANCE", 0), setattr(m, "draw", lambda *a: "cod"), setattr(m, "bite_modifier", lambda *a: 100), m.SIGN_CHANCE, m.RUN_CHANCE, m.draw(), m.bite_modifier())[4:])(__import__("world.fishing", fromlist=["x"]))))
```

- **It holds for everyone on the server** until the `reload`. This line shows that the real values are back, `(0.33, 0.5, 'draw', 'bite_modifier')`:

```
@py self.msg(repr((lambda m: (round(m.SIGN_CHANCE, 2), m.RUN_CHANCE, m.draw.__name__, m.bite_modifier.__name__))(__import__("world.fishing", fromlist=["x"]))))
```

- **No answer, no cast** (lesson 881). `reload` puts the real values back, and that is also how the protocol ends.
- **Below Fishing 40 both signs read *Something stirs on the line.*** A protocol for a new character says to strike at that line. *The line draws tight and slides away to one side.* is never read there.
- **Begin with no fish in the pack,** or `look 2-cod` is not the one just landed (lesson 71).
- **Seen at home:** a new character from the forest's log to a roast fish, two players at one ground, a large fish landed before another's eyes, and a log-out. **Not seen by anyone:** one player landing a fish while the other logs out.

### 46.5 `evennia start` refuses after the computer was restarted

- **What it is:** a computer that goes down with the game running may leave `server/portal.pid` and `server/server.pid`. When other programs have been given those numbers since, `evennia start` refuses: Twisted reads the file, finds a live process of that number and says that another server is running (`twisted/scripts/_twistd_unix.py`, `checkPID`).
- **The way out:** see that the numbers in the two files are not Evennia's (`ps -p <number>`), remove the two files, and start.
- **The way round it:** `evennia stop` before the computer is shut down.

## 47. The mends before the first player

*(Roadmap Rev 150, *Next*; seven commits on `feature/first-player`, 2026-12-27; merged as `31a09fb`, PR #58, not tagged *(Rev 54: tagged `alpha-20261227` and deployed the same day)*. New test module: `test_missing_class`.)*

### 47.1 Running it

- **The suite:** 5 883, +22 on §46.1's 5 861. Run whole in a worktree on `4d2d230`, whose tree is the merge's: `Ran 5883 tests in 722.617s`, `OK (skipped=1)`.
- **The mutants:** FPM1–FPM15 in `first_player.toml`, `first_player_fight.toml` and `first_player_missing.toml`, all killed by as many tests as predicted. `ml_t1.toml`'s MLM1 is aimed at `row_for`'s new order and killed.

### 47.2 A creature's blow by hand

- **What it is for:** the lines of one blow, on a body prepared first, with a second character watching. A creature does not attack in a haven, so the Old Temple is still between the blows. `hero glancing off` first, or a Hero Point turns the Major Wound.

```
@py self.db.body_damage = {"right_arm": 7, "left_arm": 7, "right_leg": 9, "left_leg": 9}
```

```
@py self.db.wound_unconscious = {"location": "head", "until": __import__("world.wounds").wounds._now() + 600}
```

```
@py __import__("world.fight").fight._say(self.search("wolf"), self, __import__("world.fight").fight.exchange(self.search("wolf"), self), self.location)
```

- **The bite can kill,** at the head, the chest or the abdomen. Then *You have died.* stands for the bite (MLD11), and the watcher reads nothing (BACKLOG, *A blow that kills a player tells the room nothing*) *(Rev 55: since `71b7e29` the watcher reads the death's own line, §47.4)*. A protocol says so before the step: at the first playing the first bite killed. Set the two values again and bite again.
- **Five seconds between two bites.** A creature with no Combat Action left makes `exchange` answer None, and `_say` raises *'NoneType' object has no attribute 'hit'*. That is the line typed by hand, not the game: the beat asks first.
- **The blood's line comes once a limb,** at the blow that starts its clock.
- **Healed again:**

```
@py [self.attributes.remove(name) for name in ("body_damage", "wound_states", "wound_tended", "wound_clocks", "wound_unconscious")]
```

### 47.3 A thing whose class is missing

- **Made in the game:** `create pot`, `drop pot`, the line below, then `reload`. The pot is Evennia's own `DefaultObject` from then on, and an `ImportError` in `server.log` is expected. Name the thing something no other object is called: the line changes every object of that key. `destroy pot` ends it.

```
@py __import__("evennia").ObjectDB.objects.filter(db_key="pot").update(db_typeclass_path="typeclasses.gone.Pot")
```

### 47.4 What a room reads at a death

*(`71b7e29`, merged as `75d1b88`, PR #59; suite 5 893, +10 on §47.1's: `Ran 5893 tests in 718.738s`, `OK (skipped=1)`, in a worktree on the branch, whose code is the merge's. New test module: `test_death_room_line`; mutants DTM1–DTM7 in `room_death.toml`, all killed as predicted.)*

- **By hand, with a second character to die:** both in the Old Temple, where a body comes back. `NAME` is the second character's. The whole body at once, `location="all"`, kills every time; 99 to the head alone does not: with no attack roll there is no test, and the body lies senseless with its clock running.

```
@py self.search("NAME").apply_health_damage(99, location="all", source=self)
```

- **Hunger's door** is the same line with `source="survival"`. After a `rest` the room reads *… gets up.* first.
- **A body that lies already:** the line below, then the first one within 25 seconds. The room reads *… gives a last shudder and is still.* and, when the fall's time is out, *… scrambles up.* where the body came back (BACKLOG, *A body brought down and killed gets up where it comes back*).

```
@py __import__("world.fight").fight.fall(self.search("NAME"), extra=5)
```

- **Each death leaves a body,** a `death` line in the activity log and the second character Wearied.

## 48. Cold and heat

*(Cold and Heat Decomposition TH-T1–TH-T7; seven commits on `feature/cold-and-heat`, 2026-12-27; merged as `b2d40de`, PR #60, tagged `alpha-20261227-2`, not deployed. New test modules: `test_drain_remainder`, `test_comfort_words`, `test_comfort_lines`, `test_fire_warmth`, `test_comfort_seen` and `test_warmth_panel`, 72 tests.)*

### 48.1 Running it

- **The suite:** 5 968, run in two worktrees of the merge's tree at the same time, half the modules in each: `Ran 2986 tests in 1118.701s`, `OK`, and `Ran 2982 tests in 1094.448s`, `OK (skipped=1)`. The sum is read against a count of `tests`, since two halves can miss a module between them.
- **The mutants:** THM1–THM54 in `th_t1.toml` to `th_t6.toml`, all killed as predicted. THM55–THM58, in `th_t6_node.toml`, are the panel's script and are run by hand in a copy, as its header says: `tools/mutate.py` runs `evennia test`, which never starts Node (§22.1).

### 48.2 A test of the weather's turn

- **`ClockMixin` mutes it.** The mixin in `tests/test_decay.py` puts a mock in place of `broadcast_weather_change` for both who turn the weather, the script and the admin's command. What that function does is then not tried, and a test that something else happens *in spite of it* is green for nothing: the test that a room hears the snow take its fire was (lesson 185).
- **Put the real one back** after `super().setUp()`, under both names, as `tests/test_warmth_panel.py` does: `mock.patch(name, broadcast_weather_change)` for `world.weather.broadcast_weather_change` and `commands.admin_commands.broadcast_weather_change`. The receipt that it ran is the weather's own line to someone outdoors.

### 48.3 In play

- **Pin the room,** or the season decides what is read: §18.4's `@py here.db.thermal_regime = "cold"`, or `"temperate"` or `"hot"`, and the pin taken off at the end as there.
- **At a fire, wear one garment.** Naked in the cold a fire takes *very cold* to *chilly*, and an easing says nothing (THD7), so the fire looks as if it did nothing. With one garment on, *The cold lets go of you.*
- **`status` is right at once; a line waits.** `status`, a look and the panel read the room and the clothes as they are. A line comes at the tick, at `wear`, `remove` and `repair`, and when a fire is lit or put out, and never from a step.
- **The panel is up to ten minutes behind** when clothes wear thin, the season turns, a fire burns out by itself, or the room is pinned by hand (the docstring of `world/client_state.py`). Pin first and walk in after, or read `status`.
- **A new row in the panel that does not show** may be the browser's old script and not the code (§22's *A tab open across a deploy keeps the old scripts*). Compare with `status`, then reload with the cache bypassed.

## 49. Wet

*(Wet Decomposition WT-T1–WT-T7; seven commits on `feature/wet`, 2026-12-27, one of them the mend of a body that dies lying; merged as `53ea1d4`, PR #63, tagged `alpha-20261228`, not deployed. New test module: `test_wet`, 80 tests.)*

### 49.1 Running it

- **The suite:** 6 089, in one run in a worktree of the merge's tree: `Ran 6089 tests in 756.992s`, `OK (skipped=1)`, the number a count of `tests` gives.
- **The mutants:** WTM1–WTM71 in `wt_t1.toml` to `wt_t6.toml`, and WTM72–WTM75 in `wt_t6_node.toml`, run by hand in Node (§22.1). With the older specs that aim at what the slice changed, 132 of 132 were killed, each by the tests its spec names.
- **Node:** 227 of 227.

### 49.2 In play

- **A tick is ten minutes, so the wet is stepped by hand.** The first line below moves the wet alone, says its line and pushes the room. The second then sends one's own panel, which the first does not. The third is a whole tick, cold and gauges too, and pushes by itself:

```
py __import__("world.wet", fromlist=["x"]).advance(me)
```

```
py __import__("world.client_state", fromlist=["x"]).push(me, "survival")
```

```
py __import__("world.survival_ticker", fromlist=["x"])._deplete_character(me)
```

- **`advance` answers whether the word moved.** `False` with no line, earlier than the step foretells, means that the weather has been rolled again, which it is every thirty minutes: read `weather`, set it, and go on.
- **The weather is global and a room's pin is not.** `weather raining` holds for everyone and does not outlast the next roll. In a summer or a winter the cold's words in rain want `@py here.db.thermal_regime = "temperate"`; snow wants no pin, since a pin hides the cold it brings. At the end: `weather clear`, and the pin to `None`.
- **Make the body well first,** by its gauges, `world.wounds.heal(me, 99)` and `world.fatigue.reset_clock(me)`. A character with a session ticks whether anyone types or not: two that stood logged in over a day came to thirst 0, and one was dying when the second part was to begin.
- **`me.search` finds only who is in the room.** For the other character, `me.search("name", global_search=True)`.
- **A linen shirt comes off only after the robe over it,** so clothes are taken off in the order they cover.
- **Bleeding is set by its clock alone,** `T.attributes.add("wound_clocks", {"left_arm": 9e12})` and then `T.sdesc.forget()`, where `T` is the character. It writes past `world/wounds.py`, the one writer, so it is for a test character and the death takes it away; a real Major Wound leaves the arm maimed after the death.
- **One state word:** a body both soaked and bleeding is called *bleeding*, so the two are looked for one at a time.
- **A statue is looked at by a word of its description.** `look statue` finds nothing.

### 49.3 A sandbox server that has to outlive the day

- **`/tmp` is emptied when the computer restarts,** and the sandbox of WT-T7 went with it between the protocol's first part and its second. Its scripts are kept with the notes, outside `/tmp`, when a protocol runs over two days; the database can be made again, and the tree is a commit.
- **What stands for what is written down** (lesson 692): parts 1 to 3 were played at home, and part 4 with a real tick's line on the sandbox alone.

## 50. Shelter

*(Shelter Decomposition RO-T1–RO-T8; seven commits on `feature/shelter`, 2026-12-28 – 2026-12-29; merged as `1e463d2`, PR #64, tagged `alpha-20261231`, not deployed. New test modules: `test_shelter`, `test_lean_to`, `test_lean_to_wear`, `test_fire_under_shelter`, `test_tent`, `test_tent_wear` and `test_shelter_words`, 241 tests.)*

### 50.1 Running it

- **The suite:** 6,330 in 236 modules, in four shards of a copy of the merge's tree: 1,571, 1,606, 1,601 and 1,552, all `OK`, one skipped.
- **The mutants:** ROM1–ROM156 without ROM116, which never ends (lesson 888), in `ro_t1.toml` to `ro_t7.toml`. With the older specs that aim at what the slice changed, 351 were killed, each by the test its spec names, and none survived.
- **Node:** 227 of 227.

### 50.2 In play

What §49.2 says of the weather, of making a body well first and of `global_search=True` holds here.

- **Places are dealt out at the tick,** so a look before it says that there is room though it rains on whoever looks. A `reload` forgets the places, and a log-out gives one up. The builder of a lean-to alone has a place at once. The first line below is a whole tick for everyone who is on, the second for oneself:

```
py __import__("world.survival_ticker", fromlist=["x"]).deplete_all_survival_traits()
```

```
py __import__("world.survival_ticker", fromlist=["x"])._deplete_character(me)
```

- **The line that says why one has no place comes once,** and again after a place, a walk or a login. A step out and in brings it back.
- **A lean-to is aged by its clock.** From new, 90 makes it *sagging* and 170 *failing*; past 240 it falls at the next look, and the fire beside it goes out in the rain. A renewal sets it to nothing:

```
py __import__("world.decay", fromlist=["x"]).age_by(me.search("lean-to"), 90)
```

- **A tent is worn through its stamp,** twelve hours a point; `age_by` is not for it, since it has no record. 360 is thirty points:

```
py me.search("tent").attributes.get("pitched").update({"exposed": me.search("tent").attributes.get("pitched")["exposed"] - 360})
```

- **The tent is searched for in the room and in the hands,** so whoever types these lines stands where it is pitched and carries no other. While it is being pitched nobody else finds it.
- **An empty-handed start takes time:** `forage` waits a minute between two tries, and a lean-to from nothing took 634 seconds. A protocol shows the first try and spawns the rest: `stick` and `plant_fiber`, whose tag is `fiber`.
- **A new character's looks are the player's to choose,** so `invite` and `give` in a protocol say *a word from their looks* (lesson 470).

### 50.3 What was not tried

Snow on a running server, which the tests do; the webclient's panel at the moment of a renewal; and wear in real time.

## 51. Sleep and the bedroll

*(Sleep Decomposition NI-T1–NI-T10; ten commits on `feature/sleep`, 2027-01-01; merged as `68ea5e9`, PR #65, tagged `alpha-20270102`, not deployed. New test modules: `test_sleep`, `test_sleeping`, `test_collapse`, `test_sleeper_and_others`, `test_refused_alike`, `test_night_away`, `test_bedroll` and `test_sleep_words`.)*

### 51.1 Running it

- **The suite:** 6,736 in 244 modules, in eight parts at `07a3565`: 795, 822, 849, 896, 841, 920, 753 and 860, all `OK`, one skipped.
- **The mutants:** NIM1–NIM191 without NIM9 and NIM27, 189, in `ni_t1.toml` to `ni_t9.toml`. With 462 older ones that aim at the files the slice changed, 651 were killed and none survived.
- **Node:** 227 of 227.
- **A test run's clock follows the real one,** and a game year is 91 real days: a test that reads the season holds it still (`07a3565`).

### 51.2 In play

`NAME` is the second character's. What §49.2 says of making a body well first and of `global_search=True` holds here.

- **Set the gauge and the clock, never the game's time.** The pair answers `[None, 60]`. 79 is a point under Winded, 98 two under full, and the clock is in seconds:

```
py [setattr(me.traits.get("fatigue"), "current", 60), me.traits.get("fatigue").current]
```

```
py [setattr(me.db, "awake_seconds", 5 * 3600), me.db.awake_seconds]
```

- **A night away is made by moving its stamp, while the player is out.** The next login then gives eight hours. One who is on and awake has no stamp, and the line raises:

```
py me.search("NAME", global_search=True).db.sleep.update({"at": me.search("NAME", global_search=True).db.sleep["at"] - 8 * 3600})
```

- **Ten seconds away say nothing** and are not logged: it was no night, and gave no point.
- **A collapse leaves fifteen seconds on the ground, and eight on bedding.** The gauge is set to 0, and then the line below; `get stick` (*Your hands will not obey you.*), `east` (*Your legs will not carry you.*) and the friend's `wake` come **at once, in that order** (lesson 678). Later the same commands answer *You are asleep.*, which is right for a sleeper:

```
py me.collapse()
```

- **A wolf that warns wakes a sleeper.** It is made beside the typist, moved to the sleeper and gone after four seconds:

```
py [(wolf.move_to(me.search("NAME", global_search=True).location), __import__("evennia.utils.utils", fromlist=["x"]).delay(4, wolf.delete)) for wolf in __import__("evennia.prototypes.spawner", fromlist=["x"]).spawn("wolf")]
```

- **A wolf that bites without a warning** is one that has met its prey: the same line, with `setattr(wolf.ndb, "creature_met", [me.search("NAME", global_search=True)])` first in the tuple and 6 for 4. A miss wakes too. At *the world goes dark* the bite has knocked the sleeper out, and then nobody wakes, which is right as well.
- **The bedroll near its end:** `condition` 1, a log-out in the middle of a sleep, the stamp moved, and the login tells of the night first and of the roll last:

```
py setattr(me.search("NAME", global_search=True).search("bedroll").db, "condition", 1)
```

- **After a `reload` in the middle of a sleep** `status` shows more than before; typed at once it may show the same. A collapse outlives its `reload` too.
- **`help tired` answers with sleep's text:** the receipt that `world/help_entries.py` was read.
- **A temple seeded before the slice has no pallets** until the Alpha Runbook's lines are typed (§7, *Sleep on a running database*), and `sleep` there is on bare ground.

### 51.3 What was not tried

On a running server: a shot at a sleeper, a crash in the middle of a sleep, and the road back to an older tag, which was tried in test databases.

## Domain quick-refs

Calendar (13 months / seasons), currency (Gold/Silver/Copper) and survival thresholds live in their domain docs; not duplicated here to avoid drift.

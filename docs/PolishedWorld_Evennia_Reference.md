# PolishedWorld Evennia Reference

> **Rev 60 · 2026-12-24** — two dated notes (docs only, on `main`, in FO-T14b, Food Decomposition Rev 6, with README Rev 222), both from the food and both read in the `v6.1.0` wheel: §11.12, an object whose class cannot be imported keeps its path and has its class back when the code is back; §11.29, every dict at the top level of a prototype module is read as a prototype.
> **Rev 59 · 2026-12-20** — **the location is set before `at_object_creation` runs** (docs only, on `main`, in DK-T5b, Decay Clock Decomposition Rev 3, with README Rev 213). Found by DK-T3's probe and read again in the `v6.1.0` wheel: `create_object` builds the object with `db_location` (`evennia/objects/manager.py:710`) before its first save (`:734`) runs `at_first_save`, which calls `at_object_creation` (`objects.py:1939`), sets the location again only if the hook changed it (`:1956–1958`), and then calls `at_post_move(None)` (`:1976`). §11.31's line that `at_first_save` *sets the location* gains a dated note; nothing else changes. *(DK-T3's commit message cites `manager.py:97`, which is in `get_object_with_account`.)*
> **Rev 58 · 2026-12-20** — **a password changed from the shell does not hold against a running server, and what the Game Index client sends** (docs only, on `main`, in the commit that closes L6.3, Launch Minimum Rev 8, with Lessons Rev 45 and README Rev 206). Two facts from L6.3, read at `v6.1.0` and in the sandbox: §16.9 and §16.10, new. Nothing else changes.
> **Rev 57 · 2026-12-20** — **an exit carries its room's Z tag, and the Server's shutdown is run from `SIGINT`** (docs only, on `main`, in the commit that closes the large surfaces, `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 14, LS-T12, with Lessons Rev 44 and README Rev 205). Two facts that were candidates for the Lessons register and are not working rules, each read at `v6.1.0`. §14.1 gains a paragraph: a spawned `XYZExit` carries the three `room_*` tags of the room it leaves, so a count by the Z tag counts a map's exits with its rooms (LS-T11's candidate 18). §33 gains a point from L6.2's restore rehearsal (Alpha Runbook §6): the Server runs its `shutdown` from `SIGINT` and registers no `before shutdown` trigger, so on `SIGTERM` its reactor stops without the shutdown hooks. Candidate 4, two commands that share a key or an alias are one to a merge, is §14.16 already (Rev 56).
> **Rev 56 · 2026-12-18** — **a direction with no exit, and a map spawned without its neighbour** (docs only, on `main`, with `docs/PolishedWorld_Large_Surfaces_Decomposition.md` Rev 1 and README Rev 190). A new §14.16, read at `v6.1.0` and tried on the project's `GridRoom` in the test database, before the large surfaces were cut into tasks: a character's command for a direction gives way to an exit of that name and answers where there is none, but only as one command to a direction; and a map with transition nodes, spawned alone before its neighbour, raises and is left with no exits.
> **Rev 55 · 2026-12-18** — **a spawned grid room's description has two defaults** (docs only, on `main`, with `docs/PolishedWorld_Biome_Fragments_Decomposition.md` Rev 1 and README Rev 181). A new §14.15, read at `v6.1.0` and tried on the project's `GridRoom` in the test database, before the fragment library was cut into tasks (Biome Fragments Design OQ-BF1).
> **Rev 54 · 2026-12-18** — **Extended Room's description chain, and `$timeofday()` is not a function** (docs only, on `main`, with `docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` Rev 1 and README Rev 180). A new §2.7, read at `v6.1.0` and its parser tried in a bare interpreter, for the fragment library's design session: the chain shows one description, it reads the database, `$state()` is the only overlay, and a comma in its text is kept. §2.1 and §2.4 named `$timeofday()` as a working funcparser tag; at `v6.1.0` it is not registered, and both carry a dated note.
> **Rev 53 · 2026-12-18** — **what a grid map costs, and a border crossed anywhere** (docs only, on `main`, with World Grid Design Rev 12 and README Rev 179). A new §14.14, read at `v6.1.0` and tried in a bare game at Stage 6's fourth sub-step (World Grid Design XG5, XG10, Appendix A).
> **Rev 52 · 2026-12-18** — **what the alpha box read** (docs only, on `main`, with Lessons Rev 40 and README Rev 178). A new §33: how `evennia start` daemonizes and why the box's unit is `Type=forking`, read at `v6.1.0`. A dated note at §19.1: `WEBSOCKET_CLIENT_URL` may carry a path, which the settings comment does not say. Both from L6.1 (Alpha Runbook Rev 29, §7 and §11).
> **Rev 51 · 2026-12-17** — **a dict in a grid map's prototype, settled** (World Grid Design Rev 8, OQ-XG12 closed; docs only, on `main`). §14.13's ⚠️ bullet gains a dated note: the value is emptied only on a map added as a dict; a map added from its module, as the game adds one, keeps it whole (`tests/test_grid_creatures.py`, on `feature/oq-xg12`). Nothing else changes.
> **Rev 50 · 2026-12-17** — **XYZGrid in the game: what Stage 6's foundation found** (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 11, XG-T10a; docs only, on `main`, after the foundation's merge `3f3fb7c`, PR #47, tagged `alpha-20261217`). §14's status line gains a dated note (XYZGrid is in use), and §14 gains **§14.13**: what XG-T3–XG-T8 read while the first map was built, walked and deployed — a room's own prototype replaces the wildcard, the grid passes a dict, a dict map embeds no parent, a dict or a list in a prototype reaches the room empty (OQ-XG12), the dbref shown twice, `teleport`'s family query, the path matrix's folder, exits a spawn leaves, home, a spawn that never takes a tag away, when the grid is loaded (OQ-XG9), a spawn beside a running server, and the launcher's answers.
> **Rev 49 · 2026-12-16** — **XYZGrid's second spawn tried, its commands and launcher read** (Stage 6's foundation decomposed; `docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` Rev 1; docs only, on `main`). §14 gains **§14.12**: a second spawn writes and changes what a prototype states and does not remove what it stops stating; `spawn` needs a database that has been started; a lookup by coordinate sees only the subclasses a process has imported; what `XYZGridCmdSet` adds and replaces; the path matrix is built at every load; the exit's override; the `extra` install's SciPy pin. Nothing else is changed.
> **Rev 48 · 2026-12-16** — **the three grid contribs read together, and XYZGrid measured** (Stage 6's design session; `docs/PolishedWorld_World_Grid_Design.md` Rev 1, XG1–XG9; docs only, on `main`). §14 gains three subsections and a dated note at its status line: **§14.9**, the wilderness contrib against what Stage 5 built — its step is not a `traverse`, `move_obj` sets the location with no hook, a room with no account in it is recycled, and its lines are written from `key`; **§14.10**, XYZGrid measured on a bare game at `v6.1.0` — spawn, parse, the pathfinding matrix and a step, at 100 to 4,900 rooms; **§14.11**, how the project's look reaches `XYZRoom`'s map, and what `get_display_name` does. §14.1–§14.8 stand as read on 2026-08-14. `main` was not diffed against the tag again.
> **Rev 47 · 2026-12-14** — **the fight's module under its own name** (Combat Closeout Decomposition CO-T10b; docs only, on `main`, after the close-out's merge `9ba64d2`, PR #45, tagged `alpha-20261214`). Three names in §29 and §31 take `world/fight.py` and `tests/test_fight_census.py`, with one dated note at §29; the Rev lines keep theirs. Nothing in the pinned `v6.1.0` was read again: the move changed no call into Evennia.
> **Rev 46 · 2026-12-12** — **what projectiles read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice PJ (`docs/PolishedWorld_Projectiles_Decomposition.md` Rev 32; merged as `909de70`, PR #43, tagged `alpha-20261212`)). New **§32: What projectiles read** — a field's `postsave` hook runs after every save that names the field, however the save came, and its `new` is True at every save without `update_fields`, not at the first alone; an exit's `at_traverse` does not ask where the exit stands; `CmdPy.func` is a generator, and a line's answer goes to the caller's sessions alone; the road by which the file help is imported while `default_cmds` is still `None`, and why a contrib's command class met on it stops the server; and the stacked search, which compares the first match's key alone, with the containers contrib's `get` and `put` searching without it. An exception in `at_object_leave` and a `delete()` that runs no leave hook are §11's and Rev 6's table's, and are pointed at. Each line read in the installed 6.1.0 at PJ-T27b.
> **Rev 45 · 2026-12-08** — **what dangerous rooms read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice DR (`docs/PolishedWorld_Dangerous_Rooms_Decomposition.md` Rev 31; merged as `aad164a`, PR #42, tagged `alpha-20261208`)). New **§31: What dangerous rooms read** — `at_server_start` runs at every start, a reload included, and `at_server_reload_start` and `at_server_cold_start` are the hooks that tell them apart, so the creatures' walks home are set again after `evennia reload` (DR3's *Not read*, closed at DR-T15); when the start-stop module is imported, which is §29's start order and the reason DR's call is made at the call; and `spawn` takes `create_object`'s road, so a room hears a spawned body before its tags and Attributes are written. `move_hooks` is §11's and only pointed at: what DR added to it is the game's census of hookless moves (Testing Ref §35.2). Dated notes point here from §11's *`create_object(location=…)` is not a move* (`spawn` the same), from §11.29 (a prototype's `temper` is among its `attrs`) and from §29's start order (DR's import at the call). Each line was read in the installed source at DR-T27b; the facts are the DR slice's candidates 57 and 58 and the two findings of DR-T15's STOPP 0.
> **Rev 44 · 2026-12-04** — **what coin on the body read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice DL (`docs/PolishedWorld_Coin_Decomposition.md` Rev 9; merged as `8a00fdd`, PR #41, tagged `alpha-20261204-2`)). New **§30: What coin on the body read** — `clear_contents` sends each object home by a teleport that runs its hooks, so a refused `at_pre_move` leaves it in what is being deleted, and with no default home it stops the loop (`return`) and leaves the rest unmoved; `move_to(None)`; what `at_first_save` overwrites after `at_object_creation` — the key unless none is given, the location, the `home` — and the `home` a test database gives; the containers contrib's `get`, whose room line names the container once, for the taker, with `msg_contents`' `mapping` as the per-reader road; and the file help built when the server process imports it, so a reload shows a changed `help death`. Dated notes point there from the anchor row *delete* (the veto comes before the exits and the contents are touched, and the hook is not told who deletes), from *`create_object(location=…)` is not a move* (`attributes=` lands in the same call), from *`get` runs `move_to` first* and from the file-help line. The superuser's pass is §11j and the Rev 26 note at the lock bypass, and is not repeated. Each line was read in the installed source at DL-T7b; the facts are the DL slice's candidates 14, 15, 19, 20, 30, 33 and 34 and the room line found at DL-T6.
> **Rev 43 · 2026-12-04** — **what close combat read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice ML (`docs/PolishedWorld_Close_Combat_Decomposition.md` Rev 31; merged as `bdf70be`, PR #40, tagged `alpha-20261204`)). New **§29: What close combat read** — the single thread and the admin's edge (Combat Design ML6), with one line made exact: a command's `func()` is called at `cmdhandler.py:631`, where the Combat Design §3.6 cites `:630`, the comment above it; `get_search_direct_match` and the candidates, and what `here` does to rpsystem when the room is not among them; rpsystem's own key for a body that looks at itself; a Builder's search by key; `$You()`'s capital and a colour code; `py`'s raw output; `help_category` in lower case; and the start order that keeps the clothing contrib out of a module the survival tick loads. §28's `#dbref` line is pointed at the condition (`:585`) and not repeated. §11.25 gains a line that points here, since its candidate set says nothing of `me` and `here`. Each line was read in the installed source at ML-T27b; the handoffs' facts are the ML slice's candidates 10, 29, 30, 33, 82, 92 and 93 and ML-T7's note.
> **Rev 42 · 2026-11-29** — **what Healing read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice HL (`docs/PolishedWorld_Healing_Decomposition.md` Rev 4; merged as `d70b3b9`, PR #39, tagged `alpha-20261129`)). New **§28: What Healing read** — `gametime.runtime()` and the order at a start, with Healing §4's three runs; a persistent task's save and removal; `ndb` and the idmapper; the stored `set`; `delete()` twice; `attributes.has()` exactly (`True` or `[]`, which the handoffs had called a list); a `#dbref` as a global search; the multimatch list numbered per display name; what `py` prints. §24 gains a line that points here.
> **Rev 41 · 2026-11-27** — **what the Haven read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice HV (`docs/PolishedWorld_Haven_Decomposition.md` Rev 9; merged as `0f25d51`, PR #38, tagged `alpha-20261127`)). New **§27: What the Haven read** — `CmdContainerGet` asks the container's lock before it searches for the item, so a stored refusal is read at an empty body too; `lock_bypass` is `None`, not `False`, for a character with no account; `@set` keeps what `literal_eval` reads and stores the rest as a string, and an empty value removes the Attribute; `@set`'s own lock.
> **Rev 40 · 2026-11-26** — **what Creatures read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice CE (`docs/PolishedWorld_Creatures_Decomposition.md` Rev 9; merged as `02238ac`, PR #37, tagged `alpha-20261126`)). New **§26: What Creatures read** — `autocreate=True` as `AttributeProperty`'s default, and the row a `default=None` still writes; the home an object takes through the idmapper cache in a test; a persistent alarm's object once it is deleted; the blank line `format_appearance` takes away; the dbref in `look`; and `all_family()`. §23 gains a line measured at CE-T8 on Python 3.13.18: a list comprehension in `py` sees the line's names, and a generator expression and a lambda body do not.
> **Rev 39 · 2026-11-25** — **what Gear read, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice GR (`docs/PolishedWorld_Gear_Decomposition.md` Rev 8; merged as `e6c9e2b`, PR #36, tagged `alpha-20261125`)). **§9's status line was stale:** it called the clothing contrib *Planned*; it is in use, with fourteen types, Gear's three armour layers among them, and the limit that counts per type is why the layers are left out of it. New **§25: What Gear read** — the prototype tag an item is found by; `swap_typeclass` and the Attributes that exist; when an `AttributeProperty(autocreate=True)` is saved; `search_prototype`'s normalised form; `AttributeHandler.has()` for a missing key; the contrib's order within a type; `iter_to_str`'s comma; the article `get_numbered_name` puts on a plural key; `TICKER_HANDLER.add`'s keyword arguments; a tuple through `msg`; and `userpassword`. Three of them were run as a probe in the sandbox (`swap_typeclass`, the clothes' order, `iter_to_str`). §8's two lines on the garments' quality function name it as GR-T2 renamed it.
> **Rev 38 · 2026-11-24** — **persistent alarms, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice WN (`docs/PolishedWorld_Wounds_Decomposition.md` Rev 5; merged as `c3df740`, PR #34, tagged `alpha-20261124`)). New **§24: Persistent alarms — `delay(..., persistent=True)` and the TaskHandler**: what is saved, what an argument that cannot be saved does, how the tasks are set again at a start (a passed time at once), and the shape the wound clocks use — the deadline in `db` is the truth and the alarm only wakes the check, so two alarms due together, and every reader, must agree.
> **Rev 37 · 2026-11-16** — **`py` and `py/edit`, verified against the pinned `v6.1.0`** (the commit that closes Stage 5's slice SC (`docs/PolishedWorld_Skill_Check_Forms_Decomposition.md` Rev 2; merged as `d3d7ae1`, PR #32, not tagged)). New **§23: The `py` command and `py/edit`** — how a line is compiled and run, a `with` statement on one line, the editor's save that executes the buffer, the quit prompt that saves on anything but *no*, and a command sent from inside an executed buffer that becomes a line of it.
> **Rev 36 · 2026-11-16** — **Names, verified against the pinned `v6.1.0`** (Combat Decomposition NM-T19; merged as `c4ac47a`, PR #31, tagged `alpha-20261116`). New **§22: Names, `rpg/rpsystem` on the character** — the contrib's command set added at creation, the word-start search and the Builder's fallback to the key, the description's fallback to the key, `$You()` and a leading colour code, `msg_contents` per `mapping` entry per receiver, `"neutral"` as *it*, `$conj()` and `$pconj()`, the parser's leftover number, a pose that stores text, and `EvenniaCommandTest.call`'s account. §19.3's `room` snapshot carries `characters` as `{name, pose}`, and §19.4 names Names' push sites; *`cover` and `uncover` change nothing the panel shows* is no longer true.
> **Rev 35 · 2026-11-15** — **the multimatch form is `N-name`** (Names NM-T1, NM9; on `feature/names`). §11.6's crafting example and its regex are the prefix form now, with what an exact-first search does to keys that themselves hold a digit and a hyphen (OQ-NM7, run in the sandbox). The barter paragraph's digit-first rule (Stage 4 Component E) no longer rests on "no object name begins with a digit": `offer` asks `SEARCH_MULTIMATCH_REGEX` first.
> **Rev 34 · 2026-11-14** — **arrival, verified against the pinned `v6.1.0`** (Arrival decomposition AV-T4; merged as `185a47a`, PR #30, tagged `alpha-20261114-2`). New **§21: where a new character stands, and what `home` is** — `START_LOCATION` and `DEFAULT_HOME` both `"#2"`, `create_character` placing at `START_LOCATION`, the hooks a hookless `move_to` skips (the rooms' too, so the mover pushes the rooms itself), `home =` saving through the idmapper's foreign-key setter, and respawn reading `home` last. §19.4's list of push sites gains `world.arrival.arrive`. What was already here is pointed to: every public function in a menu module is a node (§15.1), `cmd_on_exit` after `close_menu` (§15.3).
> **Rev 33 · 2026-11-14** — **the survival loop, verified against the pinned `v6.1.0`** (survival loop decomposition S4.2; merged as `98fa60e`, PR #29, tagged `alpha-20261114`). New **§20: the survival loop** — which stops run the unpuppet hooks (`stop` and `reboot` do, `reload` and `reset` do not, a crash late), a game clock that counts runtime only, `ndb` through an unpuppet, where each `move_type` comes from and what a refused walk prints, a gauge's `current` clamped on write, `search_object`'s exact pass, an `AttributeProperty` read off its class, and the project's truncated game seconds. What was already here is pointed to, not repeated: a gauge's rounding on read (§3.6), the hooks' `move_type` and `traverse` (§11.31), a reload without `at_post_puppet` (§11.32).
> **Rev 32 · 2026-11-12** — **the webclient visual pass** (visual decomposition V5.2; merged as `ea41a0f`, PR #28, tagged `alpha-20261112`). New **§19.7: font, frames, icons and pictures** — no payload changed; one self-hosted heading font; art only as CSS backgrounds from `polishedworld/ui/<family>/`, named by a script's `data-*` attribute and mapped to a file by the stylesheet; frames as `border-image` over a double Copper border; the banner in the wide layout only; the id-plus-attribute specificity trap; and Evennia's `#connecting` box hidden, with the check to repeat at an Evennia upgrade (OQ-V4).
> **Rev 31 · 2026-11-11** — **the webclient, verified against the pinned `v6.1.0`** (webclient decomposition W8.2; merged as `399e306`, tagged `alpha-20261111`). New **§19: the PolishedWorld webclient** — the page replaces Evennia's `base.html` and its script order is load-bearing (plugins first-claim-wins, renderers deferred); the websocket URL behind TLS; keys (Shift history, `default_in`'s claims), the grandparent scroll, message classes and `color-NNN`; the four OOB domains with their payload shapes and the `pw_state` API; every push site and why hook sites defer (`push_soon`); the two-message room look, `room_contents`, `room_lists` and `numbered_names`; and §19.6, the decomposition's §3 anchors (31 rows) copied as the lasting record. §10.1's mixin paragraph names `ClothingWithBuffs(ObjectParent, DurableObject, ContribClothing)`; §13 gains a webclient row.
> **Rev 30 · 2026-11-09** — **§2.5 corrected: random room broadcasts cannot start at the pinned `v6.1.0`** (BACKLOG Rev 89, *⚠️ Room echoes cannot start*; found in the comfort design chat, `docs/system_designs/PolishedWorld_Comfort_Design.md` Rev 1). The section said the feature starts in `at_init()` and survives a reload; the contrib hands `repeat()` a method name that does not exist, the rate is a class attribute rather than an Attribute, and the section now says so. Verified by reading the 6.1.0 wheel and Evennia's `main`, not by running it.
> **Rev 29 · 2026-11-05** — **the website's templates, verified against the pinned `v6.1.0`** (BACKLOG Rev 66; merged as `fbbe222`). New **§18: website templates and the menu** — `base.html` includes `_menu.html`, so its blocks cannot be overridden from a page; the game's `web/templates` comes first in `TEMPLATES["DIRS"]`; and a game template may extend Evennia's template of the same name, which is how the dev board's menu link is added without a copy.
> **Rev 28 · 2026-11-05** — **what `ingame_reports` learned, verified against the pinned `v6.1.0`** (BACKLOG Rev 65; merged as `588bc69`). New **§17: in-game reports and the cmdset merge** — the contrib's shape (hubs, per-report read locks, a menu that filters silently, `manage reports` meaning the player type, `report` searching accounts, what the menu prints) (17.1); session, account and puppet cmdsets merge in one pool, so an EvMenu replaces the AccountCmdSet, and a Union cmdset above priority 1 on the account's own stack reaches into menus (17.2); docstring inheritance in commands, `at_post_login` and reloads, and the flat API's `CmdSet` before `_init()` (17.3). §15.2 now says the account's cmdset is shadowed too.
> **Rev 27 · 2026-11-04** — **what the launch minimum learned, verified against the pinned `v6.1.0`** (`docs/PolishedWorld_Launch_Minimum_Decomposition.md` Rev 3; merged as `df0dc4e`). New **§16: accounts, registration, moderation and logs** — registration's three doors and why the route cannot simply be dropped (16.1); `Account.create` against `create_account` (16.2); `ban`'s kept space before the colon (16.3); `ban` does not disconnect, refused logins count against the login throttle, and `@accounts/delete` checks Developer inside (16.4); `channel/boot` and `channel/ban` crash (16.5); every public string in the screen module is a connection screen (16.6); `log_file`'s thread and rotation (16.7); and five smaller findings (16.8). §13 gains two rows.
> **Rev 26 · 2026-10-30** — **what the weight feature learned, verified against the pinned `v6.1.0`** (`docs/PolishedWorld_Weight_Decomposition.md` Rev 11; merged as `7230823`). **§11.31 grows:** `move_to` passes `move_type` and its `**kwargs` to eight hooks, which is how a caller's own keyword (the project's `enc_quiet`) reaches `at_pre_object_receive`; what each hook's exception does (abort before the move, `False` after it, and the exit's *You cannot go there.*); `move_to(None)` returns before any hook; an exit moves with `move_type="traverse"`; `create_object(location=…)` runs `at_object_receive` before the attributes are written; the containers contrib's base is `settings.BASE_OBJECT_TYPECLASS`, `put` is permitted by `get_from` and asks `at_pre_put_in` only through `hasattr`. Its sentence *crafting output arrives that way* (by assignment) is corrected: crafting output now goes through `move_to`, and the assignments left are the crafting contrib's `CmdCraft.func` and barter's swap. **§8.5** gains the contrib's own assignment after `craft()` and `post_craft` in a `finally`. **§11.26** gains where the superuser bypass is decided and cached. **§3.5 corrected:** it gave `(current + mod) * mult` as `.value` for counters *and* gauges; a gauge's `.value` is its `current`.
> **Rev 25 · 2026-10-29** — **what character creation learned, verified against the pinned `v6.1.0`** (`docs/PolishedWorld_Character_Creation_Decomposition.md` Rev 2). New **§3.6**: trait numbers — `.value` is a float whenever `mult` is (always, by default), counters and gauges round `.current` on read only when `.base` is an int, `GaugeTrait.value` is `.current`, `base` setters drop or clamp silently, and any property set on a trait is stored. New **§11.30** `utils.percent()` never divides by zero; **§11.31** `move_to`'s nine hooks and the containers contrib's two (filed from the weight decomposition's §3); **§11.32** which doors call `at_post_puppet` — login does, every `EvenniaTest` setUp does, `@reload` does not — and the one door every account-born character passes; **§11.33** file-help entries and the unknown-command line. New **§15 EvMenu**: the node contract, the cmdset that is the gate and shadows `py`, and persistent menus — what is saved, what a second `EvMenu` destroys, and the lazy restore that swallows a line. §13 gains two rows.
> **Rev 24 · 2026-10-26** — new **§11.29: `search_prototype(no_db=True)` returns homogenized prototypes**, verified against the pinned `v6.1.0` (`evennia/prototypes/prototypes.py`). Filed by the Alpha Content epic (Decomp §3 finding 6 (iv)) and written in its close-out (AC6): a test or seeder that reads a loaded prototype by the module dict's top-level keys reads a shape the spawner never sees.
> **Rev 23 · 2026-10-17** — **§11.27 now opens with the slot, not the flag.** Epic A (merged `34b2ee4`) built the pattern this section describes into `world/timed_actions.py` and moved `rest`, `work` and `craft` onto it, which left four sentences describing a repo that no longer exists: the provenance line ("shipped in `commands/work_commands.py`"), the claim that the `rest`/`at_pre_move` interrupt uses `ndb.working`, point 2's "a move hook … does not catch teleport", and point 3's `_rest_tick` guarding itself. The mechanism stays — why a string cannot tell two attempts apart, why the comparison is `is` — because the module depends on it and its reader needs it; what changes is that the section first says *use the slot, do not hand-roll a new flag*. Point 2 was read against Evennia `v6.1.0` rather than copied from the decomp's note: `@tel` moves with hooks, but `CmdTeleport` also has two direct `location =` writes (`tel/tonone`, and teleporting out of a None-location), and neither can reach a character playing in a room. That is said in the text, because a reader who checks the source will find them.
> **Rev 22 · 2026-08-14** — new **§14: XYZGrid & Wilderness**, pre-implementation source verification for roadmap Stage 6. No code written and neither contrib is in use, so the section carries an explicit status banner — but the reading answered the "verify at source" note that has sat in the Stage 6 entry since Rev 2, so it is written down while it is fresh rather than re-derived later. Read against Evennia `main` and then **diffed against the `v6.1.0` tag: all five relevant files are byte-identical**, so the findings apply to the pinned version rather than only to upstream. Four have teeth. **§14.2** `spawn_nodes()` deletes any XYZRoom whose coordinate has left the map string, and re-applies the prototype over survivors with `exact=False` — a `desc` edited in-game is lost at the next spawn, so grid areas are authored in map modules, not with `dig`/`desc`. **§14.5** wilderness room recycling resets `contents` and exit locks but **not Tags or Attributes**, which is precisely where ExtendedRoom keeps room states and seasonal descs — state leaks between coordinates on a shared shell. **§14.6** `get_objs_at_coordinates()` is an O(n) scan over the whole wilderness and runs on effectively every step, which rules out resource nodes as objects. **§14.7** the grid side composes with ExtendedRoom for free (the two contribs override different hooks and `XYZRoom.return_appearance` calls `super()`), while the wilderness side inherits the behaviour but cannot use the storage. Also §14.3: a misspelled `taget_map_xyz` on the `TransitionMapNode` base class, harmless via the registered legend class and an `AttributeError` if you subclass the base directly.
> **Rev 21 · 2026-08-05** — **§3.5 contained a statement this repo had already measured to be false.** Its `@py` note said comprehensions and generators both fail in `@py`; Testing Reference Rev 4 established on measurement that **comprehensions work** (PEP 709 gave them their own scope in 3.12) and that generators and lambda bodies are what fail. Two documents contradicting each other is worse than one saying nothing, so §3.5's note is corrected and now points at the Testing Reference rather than restating it. §3.5 also gains the fact that **`CounterTrait.current` returns a float** (20.0, not 20) — harmless until a value is stored or compared, at which point the float propagates somewhere it does not belong. New **§11.28**: Evennia deserialises Attribute containers into `_SaverDict`/`_SaverList`, for which `isinstance(x, dict)` is **False**, and `AttributeHandler.has()` returns a **list**, not a bool. Both verified live against Evennia 6.1.0 during Stage 4.5 Component B (363 tests green, 2026-08-05); the `_SaverDict` trap had bitten this project twice before and was not in this document at all.
> **Rev 20 · 2026-08-03** — **§7 rewritten; it was not merely stale but actively wrong.** The status line said *Planned* while `world/barter.py` has been merged since Stage 2, but the damage was further down: **§7.2** told the reader to add `CmdOffer`/`CmdAccept`/`CmdDecline`/`CmdEvaluate`/`CmdStatus` to `CharacterCmdSet`, which would make `offer` typable outside a trade and turn the §11.20 `status` collision from scoped into permanent — only `CmdPWTrade` is global, the rest arrive with `CmdsetTrade` at trade start. **§7.4** described coins as typeclassed objects offered like any other item, the architecture S4-2 explicitly rejected; it now documents the handler-level bridge shipped in Stage 4 Component E (digit-first segment classification, gross re-validation, net settlement, one-shot flag, unledgered per S4-4). New **§7.3** documents the module-global patch mechanism and its seven swaps; new **§7.5** tabulates the five confirmed upstream bugs, of which the direct `obj.location` assignment in `finish()` is the one with teeth — **no move hook fires in a trade, ever**. **§7.6** records that the trade cmdset is added rather than Replace, which is why the staleness guards must exist. Also: the contrib status table was wrong on five rows (Barter, CooldownHandler, BuffHandler, Crafting, Clothing all read *Planned* while in use) — corrected against a grep of the repo, not from memory. `TickerHandler` is deliberately left untouched: whether the survival ticker goes through it or through a Script has not been verified, and correcting an unchecked row is the same failure this Rev is fixing.

> **Rev 19 · 2026-08-02** — One lesson from Stage 4 Component D, verified live against Evennia 6.1.0 with the suite running in-sandbox (256 tests green, 2026-08-02): **§11.27** the identity-marker pattern for cancelling a `utils.delay` from somewhere that never saw the task. A string or task-key flag is **not** sufficient — start an action, abandon it, start the same action again, and the first callback wakes up, recognises the flag value, and completes against the second attempt. A per-attempt `object()` compared with `is` cannot collide. Carries the four constraints that come with it: `ndb` and the delay must be non-persistent *together*; the callback must re-check the world and not only the marker; `has_account` is the "still playing" guard under statue-logout; and the callback belongs at module level so it is testable without a reactor. Also records that a delayed action moving currency must keep its **whole** check-and-commit sequence inside the callback (S4-R1) — a precondition checked before the delay and committed after it reopens a window `duration` seconds wide.

> **Rev 18 · 2026-08-02** — One lesson from Stage 4 Component C, verified live against Evennia 6.1.0 with the suite running in-sandbox (184 tests green, 2026-08-02): **§11.26** `EvenniaCommandTestMixin.call()` does **not** run command locks — it goes straight from `at_pre_cmd()` to `func()` with no `access()` check anywhere — so a "this command refuses an unprivileged caller" test written with `.call()` passes **vacuously**, having silently asserted the opposite of what it claims. Permission tests must call `Command.access(caller, "cmd")` directly, which is what the real cmdhandler uses.

> **Rev 17 · 2026-07-30** — Two new lessons from Stage 4 Component B, both verified live against Evennia 6.1.0 with the suite running in-sandbox (129 tests green, 2026-07-30): **§11.24** in the stock `EvenniaTest` fixture `char2` cannot be puppeted, because its puppet lock is `puppet:pperm(Developer)` while `create_accounts()` grants Developer to `account` only — and the auto-puppet fails the lock **silently**, so every test that needs a *played* second party quietly becomes a refusal test instead; **§11.25** `Object.search()`'s local candidate set is `self.contents + [location] + location.contents`, which both gives same-room scoping for free (a target inside a container is a clean miss) and includes the room object itself, and a `#dbref` makes the search global *before* the `use_dbref` permission check, so room scoping is not airtight against Builder+.

> **Rev 16 · 2026-07-27** — Three new lessons from Stage 4 Component A, all verified live against a real test database (82 tests green, 2026-07-27): **§11.21** `typeclass_search(cls, include_children=True)` is literally `cls.objects.all_family()`, and `get_by_attribute()` is the better primitive when the question is "everything that has X" rather than "everything that is X"; **§11.22** a `GLOBAL_SCRIPTS` entry with no `interval` is pure persistent world storage, not a ticker, and is auto-recreated after a database reset; **§11.23** an Attribute row does not exist until first write, so a handler reading with `default=` makes backfill unnecessary rather than merely guarded — the structural escape from the §3.5 family of traps.

> **Rev 15 · 2026-07-26** — **§11.20 corrected — the tie-break was inverted.** Rev 14 derived it from `cmdsethandler.update()` (`new_current = cmdset + new_current`, accumulator on the right), whose own docstring disclaims matching runtime. The real runtime merge is `cmdhandler.get_and_merge_cmdsets()`: `tempmergers[prio] = tempmergers[prio] + cmdset` puts the *incoming* set on the right, and `__add__` gives the right operand the tie. `DefaultObject.get_cmdsets()` returns the raw `cmdset_stack`, so a runtime-added set enters as its own entry, after `CharacterCmdSet`. **Correct rule: on a priority tie the LATER-merged cmdset wins**, and hands the key back when removed. Empirically confirmed in game 2026-07-26 — our `CmdStatus` (`status`/`vitals`) and barter's `CmdStatus` (`status`/`offers`/`deal`) coexist, vitals outside a trade, offer table inside. Stage 3 H.1's mechanical premise therefore did not hold (the decision stands on UX grounds; see Recipe-Knowledge Rev 11). §11.14 re-verified independently: its collision is real but goes through `CmdSet.add()`, not `_union` — same direction, different code path, cross-ref corrected.

> **Rev 14 · 2026-07-26** — New §11.20 (verified live against Evennia `main` — `commands/cmdset.py`, `cmdsethandler.py`, `commands/command.py`): a duplicate command key across two cmdsets at **equal priority** is *silently deleted*, not shadowed, and the survivor is the **already-merged (lower) set**, not the one added last — the opposite of the natural intuition. `Command.__eq__` matches on key+alias **intersection** and `__hash__` on key alone, so an alias overlap is enough. Worked example: a global `accept` in `CharacterCmdSet` would erase barter's `CmdAccept` (and our `CmdPWAccept` ownership backstop) for the whole trade session. §11.14's `look`/`ExtendedRoomCmdSet` collision is the same lesson's first instance; cross-referenced. Drove Stage 3 H.1's decision to extend `learn` rather than key a new `accept`.
> **Rev 13 · 2026-07-11** — New §11.19 (verified live): `TagHandler` key normalisation (`add`/`get`/`has` lower-case + strip; internal spaces kept), `add()` DB-level idempotency, and `get(category=…, return_list=True)` → list-of-key-strings (`[]` when empty) / `has(single_key)` → `bool`. Underpins the Stage 3 Component A known-recipe set (`Character.knows_recipe`/`learn_recipe`/`known_recipes`).
> **Rev 12 · 2026-07-11** — Doc hygiene: §8.8's "is wearing nothing" backlog candidate trimmed to a pointer at `docs/BACKLOG.md` (the technical finding stays; only the backlog note moved). No other change.
> **Rev 11 · 2026-07-11** — Crafting Progression Component G (superior-tool scaling), verified live: §8.7 updated — `_tool_modifier` now has a **superior branch** reading the tool's OWN `db.quality` (stamped by `do_craft` on every output, tools included, *before* `_finalize_item`), banded via `quality_band`: `superior` (>100) → `+tool_bonus` (10), plain present → 0, absent/broken → penalty; **`db.quality` is `None`-guarded** (an uncrafted/admin tool like the metal `KNIFE` has no quality stamp → short-circuits to baseline 0 before banding, else `quality_band(None)` raises). §8.7 `CmdRepair` gap CLOSED — `_tool_modifier(caller, target)` is generalised per target via `target.db.repair_tool_tag` (unset → needle default; `""` → no tool; verified the spawner stores an empty-string top-level prototype key faithfully, so the `""` sentinel is reliable), target excluded from the search, broken tools skipped. §8.9 max-quality note **110 → 111** (a superior tool's +10 with `skillcheck` never clamping `target`). **Stage 2 closed.**
> **Rev 10 · 2026-07-11** — Crafting Progression Component E (quality → capability): new §8.9 (verified live) — a shared `_finalize_item` body must be a **plain module-level function**, not a `CraftingRecipe` subclass, or `_load_recipes()` registers it as a phantom recipe; `_finalize_item` runs in `do_craft` after `obj.db.quality`/`crafted_by` are stamped and before `obj.location = crafter`, so writing `obj.db.condition` there overrides the `DurableObject` autocreate default; the craft quality scale is discrete (`{25, 50, 100, 100+crit_score}`, max **110** post-A-flip) with `superior = quality > 100`; and to force a tier in tests, monkeypatch **`world.crafting_base.skill_check`** (the bound name), not `world.skillcheck.skill_check`.
> **Rev 9 · 2026-07-10** — Component D repair/tuning verified: §8.7 updated — `CmdRepair` gate is now `isinstance(target, DurableObject)` (tools + garments repairable), materials data-driven via `target.db.repair_materials or REPAIR_MATERIALS`; and the §10.1 prototype-key-vs-autocreate override is **confirmed** (spawn `stone_knife`/`bone_needle` with `"condition": 40/30` → `db.condition` 40/30; prototype top-level key wins over the mixin's AttributeProperty default). Clears the "unverified" flags in §8.7 and the §10.1 corollary.
> **Rev 8 · 2026-07-10** — Crafting Progression Component D (wear/repair): new §8.8 (verified live) — `self.validated_tools` is ALWAYS empty for `MongooseCraftRecipe` (tools live only in `self.inputs`, read via `_used_tool()`); `craft()` lifecycle (side-effects in `do_craft`, emit in `post_craft`); broken tools linger (no delete); `ContribClothing.get_display_desc` describes a *wearer* so a looked-at garment says "is wearing nothing"; `condition_line()` colour bands (|g>66 |y33–66 |r<33). Corrects §9's `validated_tools` wording (Decomposition Rev 4).
> **Rev 7 · 2026-07-10** — Crafting Progression Component C (tool bootstrap): new §8.7 (verified live) — `MongooseCraftRecipe._tool_modifier` returns 0 for `tool_tag=None` *before* the penalty path (bootstrap-safe, no −20); the base has **no** `min_skill`/skill-floor (ungated by default — Component F adds gating); `CmdHarvest` iterates template parts dynamically, so adding a part is pure data and existing corpses gain it live after reload; `CmdRepair` is gated to `ClothingWithBuffs` only (tools not yet repairable — Component D convergence). §10.1 corollary — a crafted/spawned `Tool` autocreates `condition=100` free (confirmed end-to-end); prototype-key-vs-autocreate override still unverified (flag for Component D.5).
> **Rev 6 · 2026-07-10** — Crafting Progression Component B (shared durability): §10.1 AttributeProperty-on-a-mixin (init_evennia_properties walks full __mro__ → autocreate fires on the host; MRO gives the mixin's descriptor precedence, no migration), §11.17 exec/shell-defined throwaway typeclasses fall silently to DefaultObject, §11.18 ContribClothing.wear stores wearstyle *as* db.worn (pass True for style-less wear).
> **Rev 5 · 2026-07-10** — Skill-improvement Session C: §3.5 `desc()`-reads-`.value` corollary — tier-lookup på permanent nivå måste ske på råa `.current`-ints via `tier_for`, inte `skill.desc()`.
> **Rev 4 · 2026-07-06** — Stage-1 skill-improvement session: §3.5 CounterTrait setter-clamps addendum, §6.2 cooldown real-time-seconds note, §11.16 `evennia shell` interactive-console paste gotcha.
> **Canonical:** `docs/PolishedWorld_Evennia_Reference.md` @ G0dlet/PolishedWorld — git wins. If this project-knowledge copy's Rev is lower than the repo's, it's stale — re-upload from the repo.
 
**Purpose:** Curated reference of Evennia modules and contribs used (or planned) in PolishedWorld. This is a working document — extend as new systems are integrated. Verified against Evennia `main`; per-copy freshness is tracked in the Rev header above.
 
**How to use:** Treat this as the primary lookup for Evennia API in this project. When something is missing or unclear, fall back to:
1. `web_fetch` against `https://raw.githubusercontent.com/evennia/evennia/main/...` for ad-hoc deep dives
2. Per-session zip upload for navigating the full source tree
---
 
## 1. GameTime — Standard vs Custom
 
PolishedWorld uses a **13-month, 364-day fantasy calendar at 4× real-time speed**. Two related modules handle time, and the distinction matters.
 
### 1.1 `evennia.utils.gametime` (built-in, real-world calendar)
 
**Path:** `evennia/utils/gametime.py`
 
**Use for:** Server uptime, runtime, raw timestamps. **Not** for in-game date display in PolishedWorld — its date math assumes a 12-month real-world Gregorian calendar.
 
Key functions:
 
```python
from evennia.utils import gametime
 
gametime.runtime()              # Total server runtime in seconds (excluding downtimes)
gametime.uptime()               # Time since last reload
gametime.gametime(absolute=False)   # Float seconds; if absolute=True, includes TIME_GAME_EPOCH
gametime.server_epoch()         # Real-world unix epoch when the server first started
gametime.game_epoch()           # In-game epoch (settings.TIME_GAME_EPOCH or server_epoch)
```
 
**Critical:** `gametime.gametime()` returns a flat seconds count. To convert to a date, the docstring suggests `datetime.fromtimestamp(...)` — but that assumes a real-world calendar and **will break for a 13-month year**. Use `custom_gametime` instead.
 
Settings used:
- `TIME_FACTOR` (default 1.0) — speedup multiplier. PolishedWorld uses 4.0
- `TIME_IGNORE_DOWNTIMES` — if True, in-game time keeps advancing during server downtime
- `TIME_GAME_EPOCH` — the absolute in-game start datetime (unix timestamp)
### 1.2 `evennia.contrib.base_systems.custom_gametime` (custom calendar)
 
**Path:** `evennia/contrib/base_systems/custom_gametime/custom_gametime.py`
 
**Use for:** All in-game date arithmetic in PolishedWorld.
 
Configured via the `TIME_UNITS` settings dict, where each unit is expressed in seconds. Default:
 
```python
TIME_UNITS = {
    "sec": 1,
    "min": 60,
    "hr": 60 * 60,
    "hour": 60 * 60,
    "day": 60 * 60 * 24,
    "week": 60 * 60 * 24 * 7,
    "month": 60 * 60 * 24 * 7 * 4,    # 28 days
    "yr": 60 * 60 * 24 * 7 * 4 * 12,
    "year": 60 * 60 * 24 * 7 * 4 * 12,
}
```
 
Adapt for the 13-month / 364-day calendar (28 days × 13 months = 364):
 
```python
# In settings.py
TIME_UNITS = {
    "sec": 1,
    "min": 60,
    "hr": 3600,
    "hour": 3600,
    "day": 86400,
    "week": 86400 * 7,           # 7-day weeks
    "month": 86400 * 28,         # 28-day months (4 weeks)
    "yr": 86400 * 28 * 13,       # 13-month year = 364 days
    "year": 86400 * 28 * 13,
}
```
 
Public API:
 
```python
from evennia.contrib.base_systems import custom_gametime
 
# Get current in-game time as a tuple (year, month, week, day, hour, min, sec)
custom_gametime.custom_gametime(absolute=False)
# absolute=True returns time since TIME_GAME_EPOCH; otherwise since server start
 
# Convert in-game time to real seconds
custom_gametime.gametime_to_realtime(days=2)            # → real seconds for 2 in-game days
custom_gametime.gametime_to_realtime(days=2, format=True)  # → (yr, month, week, day, hr, min, sec)
 
# Convert real time to in-game time
custom_gametime.realtime_to_gametime(days=3, mins=34)
custom_gametime.realtime_to_gametime(days=3, mins=34, format=True)
 
# Schedule a callback at an absolute in-game time
custom_gametime.schedule(callback, repeat=True, hour=10)         # next 10:00 in-game
custom_gametime.real_seconds_until(hour=5, min=10, sec=0)        # seconds until that time
```
 
### 1.3 ⚠️ Critical indexing gotcha
 
**`custom_gametime()` returns 0-indexed values.** This is easy to miss because the source comment around `real_seconds_until` says *"day/week/month start from 1, not from 0"* — but that comment refers only to the **kwargs you pass in** when scheduling (calendar-style: "schedule for day 5"), not to what `custom_gametime()` **returns**.
 
The math is just integer division on elapsed seconds:
 
```python
# In time_to_tuple():
results.append(seconds // divisor)
seconds %= divisor
```
 
So at exactly server start, `custom_gametime()` returns `(0, 0, 0, 0, 0, 0, 0)` — year 0, month 0, day 0.
 
**Implication for `gametime_utils.py`:**
 
| Use case | Indexing |
|---|---|
| Reading current time → tuple | 0-indexed (add +1 for "Month 1, Day 1" UI display) |
| `schedule(month=3, day=5)` | 1-indexed (calendar-style input) |
| `real_seconds_until(month=3, day=5)` | 1-indexed |
 
**Verification command** to run in-game:
 
```python
@py from evennia.contrib.base_systems import custom_gametime; print(custom_gametime.custom_gametime())
```
 
Run this immediately after a fresh server start — if the first values are zeros, indexing is confirmed 0-based.
 
---
 
## 2. ExtendedRoom
 
**Path:** `evennia/contrib/grid/extended_room/extended_room.py`
 
**Status in PolishedWorld:** Currently being integrated; `typeclasses/rooms.py` overrides `get_time_of_day()` and `get_season()` to delegate to `gametime_utils`.
 
### 2.1 Class structure
 
```python
from evennia.contrib.grid.extended_room import ExtendedRoom
 
class Room(ExtendedRoom):
    pass
```
 
`ExtendedRoom` extends `DefaultRoom` and adds:
 
- **Seasonal descriptions** via `desc_spring`, `desc_summer`, `desc_autumn`, `desc_winter` Attributes
- **Time-of-day embedded text** via `$state(roomstate, txt)` and `$timeofday(morning, txt)` funcparser tags *(Rev 54, 2026-12-18: only `$state()`. `$timeofday()` is not registered at `v6.1.0` — §2.7.)*
- **Room states** as Tags with category `"room_state"` (e.g., `on_fire`, `flooded`)
- **Details** — look-targets without database objects (e.g., `look mural`)
- **Random room broadcast messages** at a configurable rate
### 2.2 ⚠️ Default time/season methods do NOT use custom_gametime
 
Built-in implementation (lines 224–260 of source):
 
```python
def get_time_of_day(self):
    timestamp = gametime.gametime(absolute=True)
    datestamp = datetime.datetime.fromtimestamp(timestamp)   # ← real-world calendar!
    timeslot = float(datestamp.hour) / self.hours_per_day
    # ...
 
def get_season(self):
    timestamp = gametime.gametime(absolute=True)
    datestamp = datetime.datetime.fromtimestamp(timestamp)   # ← real-world calendar!
    timeslot = float(datestamp.month) / self.months_per_year
    # ...
```
 
`datetime.fromtimestamp()` cannot represent month 13, so for PolishedWorld you **must override** both methods. The contrib's docstring confirms this: *"Override to customize."*
 
Override pattern (already what's planned in `typeclasses/rooms.py`):
 
```python
from evennia.contrib.grid.extended_room import ExtendedRoom
from world import gametime_utils
 
class Room(ExtendedRoom):
    # Match PolishedWorld's 7-period day
    times_of_day = {
        "night":     (0,           4 / 24),    # 00:00 - 04:00
        "dawn":      (4 / 24,      6 / 24),    # 04:00 - 06:00
        "morning":   (6 / 24,     11 / 24),    # 06:00 - 11:00
        "day":       (11 / 24,    14 / 24),    # 11:00 - 14:00
        "afternoon": (14 / 24,    18 / 24),    # 14:00 - 18:00
        "evening":   (18 / 24,    20 / 24),    # 18:00 - 20:00
        "dusk":      (20 / 24,     0),         # 20:00 - 00:00 (wrap)
    }
    # Override months_per_year on the class for season math
    months_per_year = 13
 
    def get_time_of_day(self):
        return gametime_utils.get_time_of_day()
 
    def get_season(self):
        return gametime_utils.get_season()
```
 
The exact period boundaries above are illustrative — adjust to PolishedWorld's finalized 7-period spec.
 
### 2.3 Room state API
 
```python
room.add_room_state("on_fire", "smoky")
room.remove_room_state("on_fire")
room.clear_room_state()
room.room_states                     # → sorted list of active states
```
 
Add a description that only shows when a state is active:
 
```python
room.add_desc("Flames lick the walls.", room_state="on_fire")
```
 
### 2.4 Embedded conditional text
 
Within any `desc` you can use funcparser tags:
 
```
The marketplace is bustling. $state(on_fire, Smoke chokes the air.) $timeofday(night, Lanterns flicker overhead.)
```
 
These resolve at look-time per viewer — no extra plumbing needed.

⚠️ **`$timeofday()` does not resolve at `v6.1.0` (Rev 54).** The example above shows `$timeofday(night, Lanterns flicker overhead.)` to the player as written: the room's funcparser knows one function, `state` (§2.7). Write `$state(night, …)`; a time of day is a room state in this project (`typeclasses/rooms.py:203`).
 
### 2.5 Random room broadcast
 
```python
class TavernRoom(Room):
    room_message_rate = 60  # seconds (real time)
    room_messages = [
        "A drunk laugh erupts from a corner.",
        "The fire crackles softly.",
    ]
```
 
⚠️ Rate is in **real seconds**, not in-game time. The repeat is started from `at_init()` (and `start_repeat_broadcast_messages()`) on Evennia's non-persistent `repeat()`.

⚠️ **Broken at `v6.1.0` (Rev 30).** `_start_broadcast_repeat_task` passes `self.repeat_broadcast_msg_to_room` (`evennia/contrib/grid/extended_room/extended_room.py:198–202`), but the method is named `repeat_broadcast_message_to_room` (`:216`): any room with a non-zero rate and a non-empty list raises `AttributeError` when it starts — still so on Evennia's `main` (2026-11-09). `room_message_rate` is a **class attribute** (`:186`), not an Attribute: `db.room_message_rate` (which `typeclasses/rooms.py:355–356` writes) is never read, and setting `room.room_message_rate` from `@py` lasts only until the instance leaves the cache. `room_messages` is an `AttributeProperty` (`:187`). Fix and options: BACKLOG *⚠️ Room echoes cannot start*.
 
### 2.6 Built-in commands (added via `ExtendedRoomCmdSet`)
 
- `look` — extended (handles details + room state desc)
- `desc` — interactive desc editor with seasonal support
- `detail` — add/remove look-targets
- `roomstate` — toggle room states
- `gametime` — show in-game time/season

### 2.7 The description chain, read at `v6.1.0` (Rev 54)

Read for the fragment library's design session (`docs/system_designs/PolishedWorld_Biome_Fragments_Design.md` §2), `evennia/contrib/grid/extended_room/extended_room.py`.

- **`get_display_desc` is three calls** (`:462`): `get_stateful_desc` (`:475`), the legacy `<morning>…</morning>` markup, and the funcparser (`:479`).
- **`get_stateful_desc` answers with one text** (`:356`): the first room state in alphabetical order that is not a season and has a `desc_<state>` (`:392`); else a season pinned as a state; else the current season's `desc_<season>` (`:412–413`); else `desc`, and `fallback_desc`, `"You see nothing special."`, when there is none (`:417`, `:145`). So a `desc_raining` replaces the whole text, the season's description included, and of `desc_foggy` and `desc_night` the first in the alphabet wins. Whole descriptions per state do not add up.
- **It reads the database.** The descriptions come from a query on the room's stored Attributes (`:386–390`), one for each look. A text in a module is not seen unless the project's code puts it there.
- **`$state(x, text)` is the only overlay.** The text is shown when `x` is among `room.room_states` or is the current time of day (`:103`). `_get_funcparser` registers `state` and nothing else (`:191–196`); `$timeofday` is named in a comment (`:169`) and is not a function.
- **A comma in the text is kept.** `func_state` joins its arguments with `", "` (`:97`). *Tried* in a bare interpreter on 6.1.0, with the stock `FuncParser` and a stand-in callable that joins as `func_state` does: `$state(raining, Rain drips, slow and cold, from the oaks.)` gives `Rain drips, slow and cold, from the oaks.`; `Rain drips,slow` gives `Rain drips, slow`; brackets in the text are kept; and an unknown `$timeofday(night, Lanterns flicker.)` is left in the text as written.
- **The project's `room_states`** (`typeclasses/rooms.py:203–257`) adds the time of day, the season and the global weather but `clear` to the room's own state tags, each unless one of its kind is pinned by hand. No room in the seed's data or in a map uses `$state()` or a description for a weather state today (read at `8c75135`).

---
 
## 3. TraitHandler (already in use)
 
**Path:** `evennia/contrib/rpg/traits/traits.py`
 
**Status in PolishedWorld:** Implemented in Phase 1 — Mongoose Legend stats, survival gauges, percentile skills.
 
### 3.1 Installation pattern
 
```python
from evennia.utils.utils import lazy_property
from evennia.contrib.rpg.traits import TraitHandler
 
class Character(DefaultCharacter):
    @lazy_property
    def traits(self):
        return TraitHandler(self)
 
    def at_object_creation(self):
        # Mongoose Legend characteristics
        self.traits.add("str", "Strength",     trait_type="static", base=10)
        self.traits.add("dex", "Dexterity",    trait_type="static", base=10)
        self.traits.add("con", "Constitution", trait_type="static", base=10)
        # Survival gauges
        self.traits.add("hunger",  "Hunger",  trait_type="gauge", min=0, max=100, base=100)
        self.traits.add("thirst",  "Thirst",  trait_type="gauge", min=0, max=100, base=100)
        self.traits.add("fatigue", "Fatigue", trait_type="gauge", min=0, max=100, base=100)
        # Percentile skill
        self.traits.add("athletics", "Athletics", trait_type="counter", min=0, max=100, base=20)
```
 
### 3.2 Built-in trait types
 
| `trait_type` | Class | Use case |
|---|---|---|
| `"static"` | `StaticTrait` | Fixed value with bonuses (e.g., STR, DEX) |
| `"counter"` | `CounterTrait` | Bounded value that increments (e.g., XP, percentile skill) |
| `"gauge"` | `GaugeTrait` | Counter where `current` defaults to `max` (e.g., HP, hunger) |
| `"trait"` | `Trait` | Base trait — has `value` only |
 
### 3.3 Common operations
 
```python
char.traits.str.value       # → current effective value (base + mod) * mult
char.traits.str.base        # → base value only
char.traits.str.mod         # → modifier only
char.traits.str += 2        # works on most trait types
char.traits.hunger.current  # gauge: current value (drinking/eating modifies this)
char.traits.hunger.max      # gauge: cap
 
char.traits.all             # → list of all trait keys
char.traits.get("str")      # → trait or None
char.traits.remove("str")
char.traits.clear()
```
 
### 3.4 Custom trait classes
 
For something Mongoose-Legend-specific (e.g., a wound trait that handles serious/major wounds), subclass and register:
 
```python
from evennia.contrib.rpg.traits import StaticTrait
 
class WoundTrait(StaticTrait):
    trait_type = "wound"   # registers it; use this string in .add()
 
    @property
    def is_serious(self):
        return self.value >= self.serious_threshold
```
 
In `settings.py`:
 
```python
TRAIT_CLASS_PATHS = ["world.traits.WoundTrait"]
```
 
Then: `char.traits.add("left_arm", "Left Arm", trait_type="wound", base=0)`.
 
### 3.5 ⚠️ Counter/gauge `.value` läser `.current`, inte `.base`

`CounterTrait`: `value = (current + mod) * mult` (`traits.py:1466–1468`). `GaugeTrait`: `value = current` (`:1695–1697`) — på en gauge flyttar `mod` och `mult` bara `max`. *(Rättat i Rev 26: Rev 1–25 gav counter-formeln för båda.)* Gettern för `current` är
`self._data.get("current", self.base)` — den faller tillbaka på `base` **bara om `current`
är osatt**. Men `traits.add(..., base=N)` pinnar `current=N` redan vid skapandet, så att
sätta `.base` i efterhand lagras men flyttar **inte** `.value`.

```python
skill = char.skills.get("hunting")   # added with base=25 -> current pinned to 25
skill.base = 100                      # stored, but ignored by .value
skill.value                           # -> 25.0   (reads current, not base)
skill.current = 100                   # THIS moves it
skill.value                           # -> 100.0
```

**Regel:** för att ändra en counter/gauge-traits effektiva värde, sätt `.current` (eller
`.mod`), aldrig `.base`. Gäller skills, survival-gauges och allt counter-baserat. (Static
traits skiljer sig: där *är* `value = (base + mod) * mult`, jfr 3.3.)

**`@py`-not (separat gotcha) — RÄTTAD i Rev 21:** `@py` bygger om sitt namespace per rad och
skriver aldrig tillbaka — inga namn överlever mellan rader. Spelvärld/DB-state persisterar dock.
⚠️ Rev 1–20 påstod här att *"comprehensions/generators failar"*. Halva påståendet var fel, och
det mättes: `py` kör `eval(code, {}, available_vars)`, alltså **tom globals-dict**, men PEP 709
gav comprehensions egen scope i 3.12, så de **fungerar**. Det som failar är generator-uttryck och
lambda-*kroppar*, som slår upp fria namn i de tomma globals. Bärande regel: *varje namn som
används inuti en lambda eller generator måste komma in som argument.* Fullständig tabell och de
diskriminerande testformerna: **Testing Reference Rev 4 §3** — den är källan, det här är en
pekare.

**Settern klampar också (verifierat 2026-07-06):** `current`-*settern* kör `_enforce_boundaries`,
så `skill.current = X` klampas till `[min, max]` vid tilldelning (max via `>=`). En read-modify
-write som `skill.current = skill.current + gained` auto-kappar därför vid traitens max (skills
använder `max=100`) — ingen manuell `min(cap, …)` krävs för säkerhet, men explicit klampning i
Python håller ett returnerat `old/new/delta` exakt. **Progression läser `.current`** (permanent
nivå), **resolution läser `.value`** (`(current + mod) * mult`, situationell) — en tool-`.mod`-buff
ska hjälpa själva checken men inte höja en improvement-rolls target.
**Corollary — `desc()` läser också `.value`:** `CounterTrait.desc()` slår upp descs-etiketten mot `self.value` (buffad), inte `.current`. En aktiv `.mod` (t.ex. +20 tool-buff) kan därför få `desc()` att rapportera fel tier. För tier-lookup på *permanent* nivå (t.ex. desc-tier-celebration som ska spegla verklig rang, inte tillfällig buff): använd en ren `tier_for(value, descs)` som speglar Evennias övre-gräns-inklusive-loop men tar en explicit int (`world/improvement.tier_for`), matad med de råa `old`/`new`-ints från `improve_skill_on_use`. Samma `.current`/`.value`-regel, en gång till.

**`.current` är en `float` (verifierat 2026-08-05):** `CounterTrait` lagrar 20.0, inte 20 — synligt
redan i exemplet ovan (`skill.value  # -> 25.0`), men lätt att läsa förbi. Ofarligt så länge värdet
bara jämförs, men så fort det *lagras* eller matas in i en ren funktion propagerar floaten dit den
inte hör hemma. Coerca explicit vid anropsstället, inte inuti mottagaren, så trunkeringen syns där
den sker: `improve_skill_on_use` skriver `int(skill.current)`, och `world/skill_xp.py` gör samma sak
innan nivån går in i `xp_threshold()`. Riktningen spelar roll där: `int()` trunkerar nedåt, vilket är
rätt för ett golv som ska vara det *minsta* värde som är förenligt med nivån.

### 3.6 ⚠️ Trait numbers: floats, read-time rounding, silent setters

*(Verified against the pinned `v6.1.0`, `evennia/contrib/rpg/traits/traits.py`, 2026-10-29. Filed by character creation.)*

- **`.value` is a float even when every input is an int.** `mult` defaults to `1.0` (`default_keys` at `:1183`, and the counter and gauge defaults at `:1274`, `:1563`). `StaticTrait.value` is `(base + mod) * mult` (`:1228`), `CounterTrait.value` is `(current + mod) * mult` (`:1466`), `GaugeTrait.max` is `(base + mod) * mult` (`:1663`). So a base-10 characteristic reads `10.0`, and anything built from `.value` — a skill base of `dex.value + int.value`, a health base of `con.value * 2` — is a float as well. A sheet then prints `10.0` and `28.0/28.0`. Fix it at the home: write ints into `.base`, and truncate for display in one helper. `assertEqual(30.0, 30)` passes, so only a typed protocol prediction sees this (Testing Ref §11l).
- **Counters and gauges round `.current` on read — only when `.base` is an int.** `_update_current()` ends `if self.base is not None and isinstance(self.base, int): return round(current)` (`:1373` counter, `:1594` gauge). The stored current keeps its fraction: the read path rounds, the write path does not. With a float base, fractional depletion shows (`27.5`); with an int base it does not, which is what the survival ticker's per-tick arithmetic assumes.
- **`GaugeTrait.value` is `.current`** (`:1695`) — no `mod` or `mult` on that read. §3.5's `(current + mod) * mult` is `CounterTrait`'s formula; the gauge overrides it and applies `mod`/`mult` to `.max` instead.
- **`base` setters drop or clamp, silently.** `StaticTrait.base` stores only an `int` or `float` (`:1197`): `= "12"` does nothing and raises nothing; `= None` resets to the default. `CounterTrait.base` clamps so that `base + mod` stays inside `[min, max]` (`:1383`); `GaugeTrait.base` clamps against `min` only (`:1615`). A write that "did not take" is usually one of these.
- **Any property set on a trait is stored.** `Trait.allow_extra_properties = True` (`:859`): `stats.str.current = 12` on a `StaticTrait` raises nothing and is saved as an extra key that no getter reads — and a test that reads it back passes. Know the trait's class before writing a property a plan prescribes (character creation CC1.1, B3).

---
 
## 4. BuffHandler (planned)
 
**Path:** `evennia/contrib/rpg/buffs/buff.py`
 
**Status in PolishedWorld:** Planned for environmental effects (cold, exhaustion buffs from weather/state).
 
### 4.1 Installation
 
```python
from evennia.utils.utils import lazy_property
from evennia.contrib.rpg.buffs import BuffHandler
 
class Character(DefaultCharacter):
    @lazy_property
    def buffs(self) -> BuffHandler:
        return BuffHandler(self)
```
 
### 4.2 Defining a buff
 
`BaseBuff` is the parent class. Class-level attributes are immutable; cache values are mutable per-instance.
 
```python
from evennia.contrib.rpg.buffs import BaseBuff
 
class Frostbite(BaseBuff):
    key = "frostbite"
    name = "Frostbite"
    flavor = "Your fingers ache from the cold."
 
    duration = -1            # -1 = permanent until removed; 0 = instant; >0 = seconds
    refresh = True           # Reapplying refreshes timer
    unique = True            # Replace existing buff with same key
    maxstacks = 3            # Up to 3 stacks
    tickrate = 30            # Tick every 30 seconds (0 = no tick)
 
    triggers = ["take_damage"]   # Will respond to handler.trigger("take_damage")
    mods = []                    # Stat modifications (see samplebuffs.py)
 
    def at_apply(self, *args, **kwargs):
        self.owner.msg("|cYour skin tightens against the cold.|n")
 
    def at_tick(self, initial=True, *args, **kwargs):
        if not initial:
            self.owner.traits.hp.current -= 1 * self.stacks
 
    def at_trigger(self, trigger, *args, **kwargs):
        # Called when handler.trigger(trigger) is invoked
        pass
 
    def at_remove(self, *args, **kwargs):
        self.owner.msg("|cThe cold subsides.|n")
```
 
### 4.3 Handler operations
 
```python
char.buffs.add(Frostbite)
char.buffs.add(Frostbite, stacks=2, duration=300)
char.buffs.add(Frostbite, to_cache={"intensity": 0.7})  # extra runtime data
 
# Modify a value through buffs
modified_damage = char.buffs.check(damage, "incoming_damage")
 
# Trigger event
char.buffs.trigger("take_damage")
 
# Inspection / removal
char.buffs.get("frostbite")
char.buffs.remove("frostbite")
char.buffs.clear()
```
 
### 4.4 `playtime` flag for offline players
 
```python
class StarvationBuff(BaseBuff):
    playtime = True   # Pauses while character is unpuppeted
```
 
Useful so logged-out players don't starve to death.
 
---
 
## 5. TickerHandler (for global survival ticker)
 
**Path:** `evennia/scripts/tickerhandler.py`
 
**Status in PolishedWorld:** Planned for the global survival depletion ticker. **Memory-flagged decision: one global ticker, not per-character** — more efficient and aligns with Evennia best practice.
 
### 5.1 Access pattern
 
```python
from evennia import TICKER_HANDLER as ticker
```
 
### 5.2 Adding a ticker
 
```python
ticker.add(
    interval=60,                          # seconds between calls
    callback=world.survival.tick_all,     # global function
    idstring="survival_global",           # disambiguator
    persistent=True,                      # survives server reload
)
```
 
The callback can be a top-level function **or** a method on a typeclassed entity. For "global" tickers, use a top-level function — it doesn't tie the ticker to a specific object's lifetime.
 
### 5.3 Removing
 
```python
ticker.remove(
    interval=60,
    callback=world.survival.tick_all,
    idstring="survival_global",
    persistent=True,
)
# Or: ticker.remove(store_key=stored_key)   # store_key returned by .add()
```
 
### 5.4 Implementation sketch for global survival ticker
 
```python
# world/survival.py
from evennia import search_object
from evennia.objects.objects import DefaultCharacter
 
def tick_all():
    """Called every N seconds by TickerHandler. Decrements survival gauges
    on all puppeted characters."""
    for char in DefaultCharacter.objects.filter(db_account__isnull=False):
        if not char.has_account:   # not currently puppeted
            continue
        char.traits.hunger.current -= 1
        char.traits.thirst.current -= 1
        char.traits.fatigue.current -= 1
        # Trigger buffs based on thresholds
        if char.traits.hunger.current <= 20:
            char.buffs.add(StarvingBuff)
```
 
Register once at server start (e.g., in a server-start hook or a one-shot `@py` command):
 
```python
@py from evennia import TICKER_HANDLER; from world.survival import tick_all; \
    TICKER_HANDLER.add(interval=60, callback=tick_all, idstring="survival_global", persistent=True)
```
 
⚠️ **Multiplayer note:** Don't iterate over *all* characters — only **puppeted** ones. Otherwise an idle DB with thousands of unused characters drags every tick. The `playtime` flag on buffs (section 4.4) can complement this for offline pause behavior.
 
⚠️ **Don't double-register.** TickerHandler doesn't deduplicate by callback identity alone; the same `(interval, callback, idstring, persistent)` tuple is the unique key. Use a unique `idstring` so re-running the registration doesn't silently spawn a second ticker.
 
### 5.5 Tickers vs Cooldowns vs delay()
 
| Use case | Tool |
|---|---|
| Recurring server-wide event (every N seconds) | `TickerHandler` |
| One-shot delayed callback | `evennia.utils.delay()` |
| Rate-limit player actions (no callback needed) | `CooldownHandler` (section 6) |
| Buff with periodic effect on one character | `BaseBuff.tickrate` (handled by buffs internally) |
 
---
 
## 6. CooldownHandler
 
**Path:** `evennia/contrib/game_systems/cooldowns/cooldowns.py`
 
**Status in PolishedWorld:** Planned for skill use rate-limiting and Mongoose-Legend-style real-time-with-cooldowns combat.
 
### 6.1 Installation
 
```python
from evennia.utils.utils import lazy_property
from evennia.contrib.game_systems.cooldowns import CooldownHandler
 
class Character(DefaultCharacter):
    @lazy_property
    def cooldowns(self):
        return CooldownHandler(self, db_attribute="cooldowns")
```
 
### 6.2 API
 
```python
char.cooldowns.ready("power_attack")          # → bool
char.cooldowns.time_left("power_attack")      # → float (seconds)
char.cooldowns.time_left("power_attack", use_int=True)  # → int
 
char.cooldowns.add("power_attack", 10)        # 10s cooldown
char.cooldowns.extend("power_attack", 5)      # add 5s
char.cooldowns.reset("power_attack")          # clear specific
char.cooldowns.clear()                        # clear all
char.cooldowns.cleanup()                      # purge expired entries
 
char.cooldowns.all                            # → dict of all cooldowns
```

**Enhet = realtidssekunder** (`time.time()`), inte speltid. En saknad cooldown räknas som ready.
Rätt enhet för att strypa spelarens wall-clock-action-spam (t.ex. Stage-1:s on-use-improvement-gate).

### 6.3 ⚠️ No callbacks
 
> *"This module does not register or provide callback functionality for when a cooldown becomes ready again. Users of cooldowns are expected to query the state of any cooldowns they are interested in."*
 
So cooldowns are pull-based. If you need "when ready, do X", combine with `delay()` or `TickerHandler`. For typical use (gating commands), polling at command time is exactly the right pattern.
 
### 6.4 Pattern for commands
 
```python
class CmdPowerAttack(Command):
    key = "power attack"
    cooldown_seconds = 10
 
    def func(self):
        if not self.caller.cooldowns.ready("power_attack"):
            remaining = self.caller.cooldowns.time_left("power_attack", use_int=True)
            self.caller.msg(f"Not ready! ({remaining}s left)")
            return
        self.do_power_attack()
        self.caller.cooldowns.add("power_attack", self.cooldown_seconds)
```
 
---
 
## 7. Barter contrib

**Path:** `evennia/contrib/game_systems/barter/barter.py`
**Hardening layer:** `world/barter.py` (project)

**Status in PolishedWorld:** **In use.** The contrib ships as-is; every fix we
needed lives in a thin subclass layer, never a fork.

### 7.1 Concept

A two-party negotiation. Each side offers, both must `accept`, and goods swap
only when both have accepted the **current** offer set — any change to an offer
resets both accepts. PolishedWorld extends "offer" to include coin (§7.4).

### 7.2 Installation — ⚠️ ONLY THE ENTRY COMMAND IS GLOBAL

```python
# commands/default_cmdsets.py
from world.barter import CmdPWTrade      # NOT from the contrib directly

class CharacterCmdSet(default_cmds.CharacterCmdSet):
    def at_cmdset_creation(self):
        super().at_cmdset_creation()
        self.add(CmdPWTrade())
```

That is the whole installation. Do **not** add `CmdOffer`, `CmdAccept`,
`CmdDecline`, `CmdEvaluate` or `CmdStatus` to `CharacterCmdSet`: they belong to
`CmdsetTrade`, which the contrib attaches to both parties when a trade starts
and deletes when it ends. Adding them globally would make `offer` typable
outside a trade and would turn the `status` key collision (§11.20) from
scoped-to-a-trade into permanent.

The import path is load-bearing. `world/barter.py` installs its fixes by
reassigning the contrib's own module globals, and **importing the module is what
runs those assignments** — routing the cmdset's import through it is what
guarantees they are in place at server start.

### 7.3 The module-global patch mechanism

The contrib resolves helper names from its own module namespace *at call time*:
`CmdTrade.func` does `part_a.scripts.add(TradeTimeout)`, and
`CmdsetTrade.at_cmdset_creation` does `self.add(CmdOffer())`. Reassigning those
names makes the unmodified contrib pick up our subclasses:

```python
barter_module.TradeTimeout = PWTradeTimeout
barter_module.TradeHandler = PWTradeHandler
barter_module.CmdOffer    = CmdPWOffer
barter_module.CmdAccept   = CmdPWAccept
barter_module.CmdDecline  = CmdPWDecline
barter_module.CmdEvaluate = CmdPWEvaluate
barter_module.CmdStatus   = CmdPWStatus
```

Seven swaps. A dropped assignment is a **silent** no-op — the contrib keeps
working, just with its own buggy class — so `tests/test_barter_currency.py`
asserts all seven and asserts that `CmdsetTrade()` is built from them.

### 7.4 Money in barter — ⚠️ NOT COIN OBJECTS

The contrib's own documentation suggests letting the goods on one side be coin
objects. **PolishedWorld does not do this**, and the reason is S4-2: a wallet is
a single `int` in Copper, and Stage 4 ships no coin objects at all. There is
nothing to put on the table.

Coin reaches a trade through a **handler-level bridge** instead
(Stage 4 Component E):

- `offer` takes currency segments alongside item names —
  `offer iron sword, 5 silver`. A comma-segment whose first character is an
  ASCII digit is coin unless `SEARCH_MULTIMATCH_REGEX` matches it; then it is a
  numbered item. Everything else is an item. Since Names NM-T1 the
  multimatch form is a *prefix* (`2-copper`, §11.6), so coin is number, space,
  denomination and a numbered item number, hyphen, name; `offer` compiles the
  setting itself, as `evennia/objects/manager.py:28` does, so the two cannot
  drift. Before NM-T1 the form was the suffix `copper-2` and the first
  character alone decided.
- The amount is recorded as `part_a_currency` / `part_b_currency` on the trade
  handler. **No wallet is touched at offer time** — an offer is a promise.
- Settlement happens inside `finish()`, alongside the item moves (§7.5), gated
  by a one-shot flag (S4-R3) and by a re-validation that each side still holds
  what it promised (S4-R4). The check is **gross** per side; the transfer is
  **net**, because one `transfer_to` cannot half-settle the way two can.
- Settlement is a transfer, so it is **not ledgered** (S4-4).

### 7.5 ⚠️ Upstream bugs, all confirmed against 6.1.0

| Bug | Effect | Our fix |
|---|---|---|
| `TradeTimeout` reads `ndb.tradeevent`, never assigned (it is `ndb.tradehandler`) | a timed-out invite is never cleaned up; the inviter is stuck in a phantom trade | `PWTradeTimeout` |
| `CmdTrade`'s no-args branch reads the same missing attribute | `AttributeError` on bare `trade` while already trading | `CmdPWTrade` |
| `finish()` assigns `obj.location` directly | **no move hooks fire at all**, and ownership is never re-checked — offer an item, have it accepted, dispose of it, then complete the accept, and the contrib teleports it from wherever it now is | `PWTradeHandler.finish()` + `CmdPWAccept` re-validate |
| `CmdEvaluate` renders `offer.db.desc` | a dynamically-described item shows its stale prototype desc — a scribed book evaluates as "a blank book", hiding the recipes and condition a buyer needs | `CmdPWEvaluate` uses `get_display_desc()` |
| `CmdDecline`'s emptiness gate reads `list()`, which returns item lists only | a coin-only offer reads as "no offers have been made yet" while `status` shows the money | `CmdPWDecline` |

The direct-assignment bug is the one to remember: **any behaviour that must
happen when goods change hands in a trade has to live in `finish()` itself.** A
move hook will never fire.

### 7.6 ⚠️ Concurrency

`TradeHandler` ties two characters together and `join` fails if either is
already trading — desired, but it means "the other player won't trade with me"
needs UX consideration.

The trade cmdset is **added, not Replace**, so `drop`, `give`, `pay` and the
rest stay available mid-trade. That is deliberate (it would be worse to trap
players), and it is exactly why the staleness guards in §7.5 exist.

Settlement and the item moves happen in one unbroken synchronous block with no
yield point, which is what makes them atomic — Evennia's reactor is
single-threaded, so nothing can interleave (S4-R1). Introducing a `yield` or a
`utils.delay` anywhere inside `finish()` would reopen the window for the whole
economy.

---
 
## 8. Crafting contrib
 
**Path:** `evennia/contrib/game_systems/crafting/crafting.py`
 
**Status in PolishedWorld:** Planned — base for the 320+ recipe system.
 
### 8.1 Installation
 
In `settings.py`:
 
```python
CRAFT_RECIPE_MODULES = [
    "world.recipes.smithing",
    "world.recipes.cooking",
    "world.recipes.tailoring",
    # ...
]
```
 
In `commands/default_cmdsets.py`:
 
```python
from evennia.contrib.game_systems.crafting import CraftingCmdSet
 
class CharacterCmdSet(default_cmds.CharacterCmdSet):
    def at_cmdset_creation(self):
        super().at_cmdset_creation()
        self.add(CraftingCmdSet)
```
 
### 8.2 Defining a recipe
 
```python
from evennia.contrib.game_systems.crafting.crafting import CraftingRecipe
 
class IronSwordRecipe(CraftingRecipe):
    name = "iron sword"
    tool_tags = ["forge", "hammer"]              # not consumed; in inventory OR location
    consumable_tags = ["iron ingot", "wood"]     # consumed on success
    output_prototypes = [{
        "key": "iron sword",
        "typeclass": "typeclasses.weapons.Sword",
        "desc": "A serviceable iron sword.",
        "tags": [("weapon", "item_type")],
        "attrs": [("damage", "1d8"), ("weight", 1.5)],
    }]
```
 
Materials/tools are identified by **tags with categories `"crafting_material"` and `"crafting_tool"`** — name doesn't matter, the tag does. So multiple "iron ingot"-named objects from different sources all qualify if they carry the right tag.
 
### 8.3 Calling from code
 
```python
from evennia.contrib.game_systems.crafting import crafting
 
results = crafting.craft(crafter, "iron sword", iron_ingot, wood, hammer, forge)
# results is a list — empty on failure
```
 
### 8.4 In-game
 
```
> craft iron sword from iron ingot, wood with hammer
```
 
The `with` keyword separates tools from consumables in the command syntax.
 
### 8.5 Override hooks
 
`CraftingRecipe` has three lifecycle methods to override:
 
| Method | Purpose |
|---|---|
| `pre_craft(**kwargs)` | Validate inputs before crafting; raise `CraftingValidationError` to fail |
| `do_craft(**kwargs)` | Build the output objects (override for custom logic) |
| `post_craft(craft_result, **kwargs)` | Post-process; e.g., apply quality based on skill |
 
Mongoose-Legend skill check integration goes in `pre_craft` (gate on success) or `post_craft` (modify quality based on roll margin).

⚠️ **The contrib places what `craft()` returns, by assignment** (verified `v6.1.0`, weight W5.1): `CraftingRecipeBase.craft` runs `post_craft` in a `finally` and returns its value (`crafting.py:326–347`), and `CmdCraft.func` then sets `obj.location = caller` on every object in it (`:1096–1098`) — no hook runs. A recipe that delivers its products itself must return only what the crafter holds, or the command carries a set-down product back. `MongooseCraftRecipe.post_craft` does exactly that: it consumes, delivers through `Character.receive_or_set_down`, then returns the held products only.
 
### 8.6 ⚠️ Recipe loading is module-level
 
Recipes are discovered at startup by walking `CRAFT_RECIPE_MODULES`. Adding a new recipe requires either a server reload or a manual `_load_recipes()` call. For a 320+ recipe system, organize recipes into focused submodules to keep load times reasonable and merge conflicts manageable.

### 8.7 ⚠️ MongooseCraftRecipe bootstrap findings (Component C, verified live)

- **`tool_tag=None` skips the penalty path.** `_tool_modifier()` opens with `if not self.tool_tag: return 0` — *before* the has-tool loop — so a recipe with `tool_tag=None` gets modifier 0, **not** `improvised_penalty`. This is what makes tool-free bootstrap recipes (stone knife, bone needle) craftable without a −20. A plain present tool is likewise baseline 0 (Component A flip). **Superior branch (Component G, Rev 11, verified):** a present tool crafted at the critical tier (`quality > 100`) grants `+tool_bonus` (10) — read live from the tool's OWN `db.quality` (which `do_craft` stamps on every output, tools included, *before* `_finalize_item`), banded via `quality_band`. **`db.quality` is `None`-guarded**: an uncrafted/admin-spawned tool (the metal `KNIFE` prototype has no craft recipe) carries `db.quality = None`, which short-circuits to baseline 0 before banding (a plain tool *is* baseline, and `quality_band(None)` would raise). A broken tool never reaches this branch — `_used_tool()` skips `is_broken` tools, so a broken *superior* tool returns `None` → penalty (broken = absent, by design).
- **No `min_skill` in the base.** `MongooseCraftRecipe` has no skill-floor mechanism at all — recipes are ungated by default. "Ungated bootstrap" means simply *not adding one*. A `min_skill` gate is Component F's job (it adds it to `pre_craft`).
- **A crafted/spawned `Tool` gets `condition=100` for free** unless a prototype overrides it. Spawning `stone_knife`/`bone_needle` (both `Tool(DurableObject, Object)`) with no `condition` key yields `db.condition=100` (no `at_object_creation`), confirming §10.1 end-to-end. **Prototype override confirmed (D.5):** with `"condition": 40`/`30` set as a top-level prototype key, a fresh spawn reads `db.condition == 40`/`30` — the prototype value wins over the AttributeProperty autocreate default, no `at_object_creation` stamping needed.
- **`CmdHarvest` iterates template parts dynamically.** It validates `get_part(creature_type, part_name)` and lists `get_template(...)` keys — no hardcoded meat/hide. Adding a part to `world/harvest_templates.py` is pure data; the command picks it up, and **existing corpses gain the part live after reload** (parts are read at harvest-time from the corpse's `creature_type`, not baked in at spawn).
- **`CmdRepair` is gated to `DurableObject`** (`isinstance(target, DurableObject)`, ~line 88), so tools *and* garments are repairable — the Component D wear→repair convergence (D.4). Materials are data-driven: `func` reads `target.db.repair_materials or REPAIR_MATERIALS` (garments fall through to the cloth/twine default; `stone_knife` → stick+fibre, `bone_needle` → bone). **Tool modifier generalised (Component G.2, Rev 11, verified):** `_tool_modifier(caller, target)` now reads `target.db.repair_tool_tag` (parallel to `repair_materials`) instead of always looking for a needle — unset (`None`) → `DEFAULT_REPAIR_TOOL = "needle"` (garments keep the old behaviour with no prototype change), `""` → no tool needed (flat 0; `STONE_KNIFE`/`BONE_NEEDLE` set `repair_tool_tag=""`, so a carried needle no longer wrongly shifts a stone-knife repair), `"<tag>"` → that `crafting_tool` tag-key. A *superior* repair tool grants `+SUPERIOR_TOOL_BONUS` (10, matching the craft side); the target is excluded from the tool search (`obj is not target`) and broken tools are skipped, consistent with `_used_tool()`. Verified the spawner stores a `""` top-level prototype value faithfully (no truthiness filter), so the sentinel is reliable.
- **Known limitation (backlog):** distinct crafted tools keep the tool-word in their `key` (`stone knife` / `bone needle`), so `get knife` / `get needle` can multimatch the metal versions. Crafting is unaffected (tool match is tag-based, consumables are named explicitly in `from …`). See §12.5 — fix identity, not the number.
 
### 8.8 ⚠️ MongooseCraftRecipe wear/repair findings (Component D, verified live)

- **🔴 `self.validated_tools` is ALWAYS empty for `MongooseCraftRecipe`.** Concrete recipes set only `consumable_tags` plus our own `tool_tag` (singular) — never the contrib's required `tool_tags`. During validation `_check_completeness([], …)` returns `[]`, and `exact_tools=False` skips the excess check, so `validated_tools == []` even when a matching tool was supplied via `using`. The tool lives **only in `self.inputs`**. Every tool-side operation — the check modifier, the D.1 wear sink, and Component G's superior-tool scaling — must read `self.inputs`, done once via the shared `_used_tool()` helper (scans `self.inputs` for `tool_tag`/`tool_tag_category`, and excludes `is_broken` tools). This contradicts the original §9 D.1 wording (`validated_tools`); reconciled in Decomposition Rev 4.
- **`craft()` lifecycle** (contrib `CraftingRecipeBase.craft`, ~line 320): `pre_craft` (runs validation → fills `validated_consumables`/`validated_tools`) → `do_craft` → `finally: post_craft` (always, even on abort). Both `self.inputs` and the `validated_*` lists are live in `do_craft` and `post_craft`. Pattern: mutate/capture side-effects (wear, improvement, break-flag) in `do_craft` after `rolled=True`; emit player messages in `post_craft` after the craft-result line, so "you make X / skill improves / tool breaks" reads in order. A broken tool is **not** deleted — it lingers at `condition 0`, counts as absent next craft (improvised penalty), and stays repairable (D.4).
- **`ContribClothing.get_display_desc` (contrib ~line 348) describes a *wearer*.** It lists `get_worn_clothes(self)`, so `look`ing at a *garment* (which wears nothing) already emits "X is wearing nothing." — a pre-existing contrib quirk, now visible above the D.3 condition line. `DurableObject.get_display_desc` uses `super()` to preserve that base and append the condition line; for a `Tool` the same `super()` resolves to `DefaultObject.get_display_desc` (plain desc). The mixin sits before the real base in every host's MRO, so its override wins while still deferring via `super()`. → backlog: bare-garment "is wearing nothing" suppression, tracked in `docs/BACKLOG.md`.
- **`condition_line()` colour bands (D.3):** `|g` > 66, `|y` 33–66, `|r` < 33, via class attrs `_COND_GOOD=66`/`_COND_WORN=33` on `DurableObject`. No prior code consumed `condition_line()`, so colouring it was safe. Player-facing wear now shows on `look` for both tools and garments (ordinary players lack `examine`).

### 8.9 ⚠️ MongooseCraftRecipe quality→capability findings (Component E, verified live)

- **🔴 A shared `_finalize_item` body must be a plain module-level function, not a subclass.** `LinenShirtRecipe` and `LeatherBootsRecipe` share one quality→condition mapping. Factoring it into a `GarmentRecipe(MongooseCraftRecipe)` base *defined in* `world/recipes.py` would make `_load_recipes()` register that base as a phantom recipe — `callables_from_module()` returns it and it passes the `inspect.isclass` + `issubclass(CraftingRecipeBase)` guard (unlike the *imported* `MongooseCraftRecipe`, whose `__module__` differs — see §8.6). The fix is a plain function, `_apply_garment_quality(obj)` (*Rev 39:* `_apply_quality_condition` since Gear GR-T2), which fails the `isclass` guard and is never registered. Same trap, same escape as the base-import exclusion.
- **`_finalize_item` write-point.** It runs inside `do_craft` **after** `obj.db.quality`/`obj.db.crafted_by` are stamped and **before** `obj.location = crafter`. Writing `obj.db.condition = N` there overrides the `DurableObject` autocreate default (100) — the write lands on the very Attribute `apply_wear`/`is_broken`/`condition_line` read back, so a shoddy garment is born already worn-in. Capability values (waterskin `max_charges`/`durability`, garment start-`condition`) live in the **recipe layer** (`_WATERSKIN_STATS_BY_BAND`, `GARMENT_CONDITION_BY_BAND` — *Rev 39:* `CONDITION_BY_BAND` since Gear GR-T2, read by garments and pure weapons); `world/crafting_quality.py` owns only classification (`quality_band`) and the superior alias (`band_alias`).
- **The craft quality scale is discrete; max is 111 (with a superior tool).** `_quality_for` yields only `{25 fumble, 50 failure, 100 success, 100+crit_score critical}`. With a plain tool no positive modifier survives (present = 0 baseline), so max `target` = skill-cap 100 → `crit_score = 10` → **quality 110**. **Component G (Rev 11)** reintroduces the positive modifier: a *superior* tool (`quality > 100`) grants `+tool_bonus` (10), and `skillcheck` never clamps `target` (see `world/skillcheck.py` docstring), so max `target` = 110 → `crit_score = 11` → **max quality = 111**. (The Decomposition's earlier "112" assumed a +20 tool; the locked +10 lands the real ceiling at 111.) Hence `superior = quality > 100` *is* the critical tier — with one deliberate edge: a critical at modified skill 0–9 has `crit_score = 0` → quality exactly 100 → bands `serviceable`. That is capability-banding (the item's capability equals a success), not a bug.
- **Forcing a tier in tests: patch the bound name.** `do_craft` calls `skill_check` resolved from `crafting_base`'s module globals (bound by `from world.skillcheck import skill_check`). Monkeypatch **`world.crafting_base.skill_check`**, not `world.skillcheck.skill_check` — the latter cannot touch the already-bound reference. Restore by re-pointing to the real function (`cb.skill_check = skill_check`), not `importlib.reload(cb)` (reload redefines the class while the registered recipe keeps referencing the old one).

---

## 9. Clothing contrib
 
**Path:** `evennia/contrib/game_systems/clothing/clothing.py`
 
**Status in PolishedWorld:** in use — `typeclasses/clothing.py`, `ClothingWithBuffs` *(Rev 39; until then this line read: Planned — 11-slot clothing system with material-determines-function approach)*. Fourteen types in `CLOTHING_TYPE_ORDERED` (`server/conf/settings.py:206–211`, the key the contrib reads, with its extra D: `clothing.py:104–106`), among them Gear's three armour layers, `armour_rigid`, `armour_flexible` and `armour_padding`, just before `top`, so the body reads from the outside in. `CLOTHING_TYPE_LIMIT` (`settings.py:220–223`) allows one of each of nine types. **The limit counts per type** (`clothing.py:502–504`), and armour's rule is one piece per layer *and* Hit Location — a helm and a breastplate share a layer — so the layers are left out of it and the garment's own `wear()` checks them (Gear GR6; `typeclasses/clothing.py:83`). The overall limit, `CLOTHING_OVERALL_LIMIT` 20 (`clothing.py:126`), is Combat Design OQ-GR1.
 
### 9.1 Installation
 
```python
from evennia.contrib.game_systems.clothing import ClothedCharacter, ClothedCharacterCmdSet
 
class Character(ClothedCharacter):
    pass
 
class CharacterCmdSet(default_cmds.CharacterCmdSet):
    def at_cmdset_creation(self):
        super().at_cmdset_creation()
        self.add(ClothedCharacterCmdSet)
```
 
### 9.2 Default settings (override in `settings.py`)
 
```python
CLOTHING_TYPE_ORDER = [
    "hat", "jewelry", "top", "undershirt", "gloves",
    "fullbody", "bottom", "underpants", "socks", "shoes", "accessory",
]
CLOTHING_TYPE_LIMIT = {"hat": 1, "gloves": 1, "socks": 1, "shoes": 1}  # max per type
CLOTHING_OVERALL_LIMIT = 20
```
 
For PolishedWorld's planned 11 slots, override `CLOTHING_TYPE_ORDER` with the project-specific list. Limits per slot go in `CLOTHING_TYPE_LIMIT` (e.g., `{"head": 1, "torso": 1, ...}`).
 
### 9.3 Creating clothing items
 
```
@create a leather tunic : evennia.contrib.game_systems.clothing.ContribClothing
@set tunic/clothing_type = top
```
 
### 9.4 Style-of-wear
 
Adds free-form descriptive text:
 
```
wear scarf draped loosely around the neck
```
 
Renders as: *"...wearing a scarf draped loosely around the neck"* in descriptions. Useful for the customization layer without needing per-slot description code.
 
### 9.5 Coverage / layering
 
`CLOTHING_TYPE_AUTOCOVER` (defined further down in source) controls auto-coverage rules — e.g., putting on pants automatically covers underpants. ⚠️ Note from the source: *"clothing only gets auto-covered if it's already worn when you put something on that auto-covers it"*. Order of dressing matters in display.
 
### 9.6 Material-determines-function
 
The contrib doesn't natively know about materials. The PolishedWorld design plan adds a `material` Attribute on each clothing item, which downstream systems (cold protection, water protection, abrasion) read for environmental buff modification. This is layered logic on top of the contrib, not a contrib feature.
 
---
 
## 10. AttributeProperty pattern
 
**Path:** `evennia/typeclasses/attributes.py` (line 165+)
 
Modern Evennia pattern that replaces the old `self.db.foo` access for typeclass attributes. Used heavily in `ExtendedRoom` and recommended for all new typeclasses.
 
```python
from evennia.typeclasses.attributes import AttributeProperty
 
class Character(DefaultCharacter):
    desc = AttributeProperty("", autocreate=False)
    custom_field = AttributeProperty(default=None, category="game_data")
    inventory_slots = AttributeProperty(default=lambda: {})  # use callable for mutables!
```
 
Constructor signature:
 
```python
AttributeProperty(default=None, category=None, strattr=False, lockstring="", autocreate=True)
```
 
Key parameters:
 
- `default` — value if attribute is unset. Use a **callable** for mutable defaults (`lambda: []`, `dict`, `list`) to avoid the standard Python mutable-default trap
- `autocreate=False` — don't write to DB until first explicit set; the default is read-only until then. Recommended for descriptions and other "may stay empty" fields
- `category` — optional Attribute category (use to namespace groups)
Access pattern is plain attribute syntax — no `.db.` prefix:
 
```python
char.desc                     # read
char.desc = "A new desc."     # write — auto-persists
```
 
Compared to `self.db.desc`: identical persistence, cleaner syntax, IDE-friendly (typecheckers can see it), and supports defaults declaratively.

### 10.1 AttributeProperty on a *mixin* (shared durability foundation)

An `AttributeProperty` can live on a plain, non-typeclass mixin and still autocreate on the host at object-creation. `evennia/typeclasses/models.py::init_evennia_properties()` walks the **entire `type(self).__mro__`** and collects every `AttributeProperty` in `vars(base)` for *each* base — including a bare `class Mixin:` that never touched the typeclass metaclass — then `getattr`s each once so `autocreate=True` fires. The descriptor becomes db-backed only through a real host (one whose instances have an `.attributes` handler); a bare `Mixin()` has none, so test the mixin through a host, never a bare instance (§11.17).

This is the mechanism behind `typeclasses/durable.py::DurableObject` (`condition`, `apply_wear`, `is_broken`, `condition_line`), inherited by `ClothingWithBuffs(ObjectParent, DurableObject, ContribClothing)` and, later, `Tool(DurableObject, Object)`. *(Rev 31: `ObjectParent` was added first by the webclient's W5.1b, because `ContribClothing` is a plain `DefaultObject` and so never inherited the project's deletion push; a class statement's bases are not its MRO, §19.6 *contrib bases*.)* MRO order `(Mixin, ContribBase)` puts the mixin **first**, so its descriptor takes precedence while the base's methods (clothing's `wear`/`remove`) resolve unchanged. A default identical to a previously-local `AttributeProperty` (here `condition=100`) means **no migration** of already-spawned objects. Django/Evennia allow a non-model mixin ahead of a model base; the most-derived metaclass (`TypeclassBase`) is selected automatically.

**Corollary (Component C confirmed; D.5 verified):** `Tool(DurableObject, Object)` shipped exactly this way — spawning `stone_knife`/`bone_needle` with no `condition` key yields `db.condition=100`, no `at_object_creation` on `Tool` (it stays a thin, empty typeclass; the wear *trigger* lives in the recipe, Component D). **Prototype override now verified (D.5):** setting `"condition": 40`/`30` as a top-level prototype key makes a fresh spawn read `db.condition == 40`/`30` — the prototype value wins over the AttributeProperty autocreate default, so lowering a bootstrap tool's start condition is pure prototype data (no `at_object_creation` stamping required).
 
---
 
## 11. Useful patterns and gotchas
 
### 11.1 `lazy_property` for handlers
 
All handler installations use `@lazy_property` from `evennia.utils.utils`:
 
```python
from evennia.utils.utils import lazy_property
 
@lazy_property
def traits(self):
    return TraitHandler(self)
```
 
This caches the handler instance per object, instantiating only on first access. **Don't** use `@property` here — it would re-instantiate every access, breaking handler state caching.
 
### 11.2 Server reload vs restart
 
| Action | Effect on tickers/scripts |
|---|---|
| `@reload` | In-memory state preserved; persistent tickers continue |
| `@reset` (server only) | Server process restarts; non-persistent tickers gone |
| `@shutdown` | Full stop |
 
When testing tickers and scripts, use `@reload` to verify state survives — but verify `@reset` for full server-restart behavior before relying on persistence.
 
### 11.3 `at_init` vs `at_object_creation`
 
| Hook | When called |
|---|---|
| `at_object_creation` | Once, when object first created |
| `at_init` | Every time object loads into memory (creation + every reload) |
 
Use `at_object_creation` for one-time setup (initial trait values). Use `at_init` for things that need re-establishing on reload (like `ExtendedRoom`'s broadcast task). Don't put DB-modifying code in `at_init` — it runs on every reload.
 
### 11.4 Picklable callback args
 
Both `TickerHandler` and `BuffHandler` store callback args via Python pickling. Anything passed as `*args` or `**kwargs` to these handlers must be picklable. Typeclassed objects (Characters, Rooms, etc.) are fine — they serialize as DB references. Lambdas, open file handles, and database cursors are not.
 
### 11.5 Querying puppeted characters
 
The pattern from section 5.4 — `DefaultCharacter.objects.filter(db_account__isnull=False)` — gets characters that have an Account set. To find currently *puppeted* (i.e., a player is connected to and playing as) characters, check `.has_account` on the result. Just having an account doesn't mean the player is online.
 
For online sessions specifically:
 
```python
from evennia.server.sessionhandler import SESSIONS
for session in SESSIONS.get_sessions():
    char = session.puppet
    if char:
        # char is currently being puppeted
```
 
This is more correct for "every active player" queries on a global ticker.
 
### 11.6 `object_search` is exact-first, then fuzzy — and what it means for `craft`

`DefaultObject.search(name)` (and the manager's `object_search`) runs an **exact**
key/alias pass first, and only falls back to **partial/fuzzy** word-start matching if the
exact pass returns zero hits (`evennia/objects/manager.py` — "always run first check
exact - we don't want partial matches").

Consequences, both seen live:

- **An exact alias beats a partial key.** Searching `"leather"` while carrying *piece of
  leather* (alias `leather`) **and** wearing *leather boots* returns only the material —
  the boots is just a partial match, and a non-empty exact pass excludes it.
- **The same query resolves differently as inventory changes.** Once the leather is
  consumed, `search("leather")` finds no exact hit, so the fuzzy fallback now returns
  *leather boots*. A post-consume "is it gone?" check via the material's name can therefore
  return the boots instead of `[]`. Check by **tag** or **dbref** if you need certainty.

**Crafting impact (`CmdCraft`):** the command does one `caller.search(token)` **per
ingredient token**. Two objects sharing a key/alias multimatch → the search aborts and the
craft fails. Supply identical ingredients with the numbered disambiguation, which in this
game is `number-name` since Names NM-T1 (`server/conf/settings.py`, *MULTIMATCH FORM*:
regex `(?P<number>[0-9]+)-(?P<name>[^-]*)(?P<args>.*)`, the rpsystem contrib's
`README.md:80–81`). Evennia's default is the suffix `name-number`
(`settings_default.py:417`, `:425`), and it no longer works here:

    craft leather from 1-hide, 2-hide using knife
    craft leather boots from 1-leather, 2-leather using needle

The search tries the whole string as an exact key first (`manager.py:470`), so a key that
itself starts with a digit and a hyphen (*2-handed sword*) is still found whole, and
`1-2-handed sword` picks the first. The name group stops at the first hyphen: `1-half-cloak`
is found through the fuzzy pass on `half`, and a partial `2-handed` reads as *the second
"handed"*.

dbrefs (`craft X from #140, #141`) are the bulletproof alternative — exact and unambiguous.

### 11.7 TICKER_HANDLER vs GLOBAL_SCRIPTS — which for a global periodic system
Both the survival ticker (`world/survival_ticker.py`) and the garment-wear ticker
(`world/garment_wear.py`) are **module-level callables registered with
`TICKER_HANDLER.add(...)` in `server/conf/at_server_startstop.py`**, NOT
`settings.GLOBAL_SCRIPTS` scripts. Use TICKER_HANDLER when the job is "run this
function every N seconds over the online population" — the callback must be a
picklable module-level function (no closures/lambdas) for `persistent=True`.
Reserve GLOBAL_SCRIPTS for systems needing their own persistent Attribute state and
lifecycle hooks (e.g. `WeatherScript` holding `db.current_weather`). Re-adding with
the same `idstring` is idempotent, so calling `.add` on every `at_server_start` is safe.

### 11.8 Driving commands from `@py`, and cooldown cleanup in tests
`caller.execute_cmd("repair linen shirt")` runs a full command (parse + func + its
own messaging) inside a `@py` one-liner — the way to integration-test a Command
without a live client. Reset a cooldown between runs with
`caller.cooldowns.reset("<key>")`; without it the cooldown gate fires first and masks
the branch you meant to test. Keep RNG out of unit tests by extracting the pure
decision (e.g. `CmdRepair._resolved_condition(current, outcome)`) so tier maths can be
asserted deterministically, separate from the random `skill_check`.

### 11.9 Command structure: validate-then-commit ordering
Order a command so every *free bailout* (missing/ambiguous target, wrong type,
nothing to do, missing materials, on cooldown) returns BEFORE anything is consumed.
Only once the attempt is irrevocably resolved do you consume materials and set the
cooldown — on success, failure AND fumble alike. The single-threaded reactor makes
the collect→roll→consume sequence atomic against concurrent runs, so no locking is
needed. (See `CmdRepair`, `CmdHarvest`.)

### 11.10 Repair mutates in place → command, not recipe
`MongooseCraftRecipe`/`CraftingRecipe` are strictly input→**new** output (`do_craft`
spawns from `output_prototypes`). A task that must target an existing object and
mutate one of its Attributes (garment repair raising `db.condition`) has no clean
recipe path — write a dedicated Command instead. Bonus: resolving one named object
also sidesteps the `craft` ingredient multimatch problem (§11.6).

### 11.11 Condition-scaled sums: round the total, not the parts
When several worn items each contribute a small fractional value, scale each
fractionally, sum, and round **once** at the end. Rounding per item first makes two
worn-1 garments at 49% both round to 0 → total 0, when the true stacked value is
round(0.98)=1. `world/thermal.py::worn_warmth` follows this. Distinct from
"sum-then-scale", which is wrong because the scale (condition) is per item.
 
### 11.12 Typeclass compile failure → silent `DefaultObject` fallback

A `SyntaxError`/`ImportError` in a typeclass module means Evennia can't import the class, and
objects using it fall back to base `DefaultObject`. The symptom surfaces *far from the cause*:
a broken `characters.py` shows up as `'DefaultObject' object has no attribute 'buffs'` fired by
the survival ticker every tick — not as an error in `characters.py`. First diagnostic for any
`'DefaultObject' object has no attribute '<your-custom-attr>'`: `python -m py_compile <file>`.
A clean compile rules the module out. Don't debug the code that happens to crash; find the
module that won't load.

*(Rev 60: the fallback changes the object in memory and not its row. `set_class_from_typeclass` (`evennia/typeclasses/models.py:286–295`) tries `db_typeclass_path`, falls back to the default class and leaves the path as it stood, so the object has its own class again in the next process that can import it, with its Attributes and contents. That is what a deploy taken back does to a class the older code lacks: tried with a rack and a fire over the food's tag and back (Food Decomposition FO-T14a; Alpha Runbook §7). What the older code writes in the meantime is another matter — it rewrote a script's dict without the key it did not know. A traceback is logged each time.)*

### 11.13 `return_appearance` lists contents via the `{things}` slot

`DefaultObject.return_appearance` fills its `appearance_template` with
`things=self.get_display_things(looker)`, so looking at *any* object already lists its contents.
Consequence for containers: `look <container>` shows what's inside for free — you do **not** need
`CmdContainerLook` to display contents. (PlayerCorpse relies on this for loot display, skipping
`CmdContainerLook` to avoid the collision in §11.14.)

### 11.14 Containers contrib — locks, backward-compat, and the `look` collision

`evennia.contrib.game_systems.containers`:

- `CmdContainerGet(CmdGet)` (key `get`) is backward-compatible: no `from` clause → `location =
  caller.location`, i.e. plain `get <obj>` behaves exactly like stock. With `from`, it searches
  the container and checks `location.access(caller, "get_from")`.
- Two **orthogonal** locks: `get` governs picking up the object itself; `get_from` governs taking
  items *out* of it. `get:false()` + `get_from:true()` = can't be pocketed, but freely looted.
- Import commands from the submodule (`...containers.containers import CmdContainerGet`) — they
  are **not** re-exported from the package `__init__.py` (same pattern as `CraftingCmdSet`).
- ⚠️ `ContainerCmdSet` bundles `CmdContainerLook`, which replaces `look` and **collides** with
  extended_room's `CmdExtendedRoomLook` (seasonal descriptions). With extended_room in use, add
  the individual commands you need (e.g. just `CmdContainerGet`), not the bundle. Both classes
  inherit `key = "look"` from `default_cmds.CmdLook`, so they compare equal (§11.20).
- ⚠️ The *mechanism* here is **not** §11.20's merge operator. `self.add(SomeCmdSet)` inside
  `at_cmdset_creation` is not a merge at all: `CmdSet.add()` copies the other set's *commands*
  into ours, removing any equal command already present before appending ("later added commands
  will simply replace existing ones" — its own docstring). Verified live 2026-07-26 against
  `evennia/commands/cmdset.py::CmdSet.add`. In `commands/default_cmdsets.py`
  `ExtendedRoomCmdSet` is added early and `ContainerCmdSet` would be added last, so the seasonal
  `look` would lose. Same *direction* as §11.20 (later wins), different code path — and a
  different lifetime: this deletion is permanent for the life of the cmdset, whereas a merge-time
  loss lasts only while the winning set is present.

### 11.15 `search_object()` resolves `#dbref` strings

`evennia.utils.search.search_object(searchdata)` accepts a `#dbref` string or int, not just a key
(docstring: "Object key or dbref to search for."). Handy for resolving a configurable dbref from
settings into an object:

```python
matches = search.search_object(getattr(settings, "DEFAULT_RESPAWN_DBREF", None))
dest = matches[0] if matches else (self.home or self.location)
```

### 11.16 `evennia shell` interactive-console paste-fälla

`evennia shell` är en vanlig Python `InteractiveConsole` (`code`/`codeop`). Att klistra in ett
flerradigt compound statement — en `for`/`if` vars kropp spänner över flera rader, *särskilt* med
en implicit radbrytning inuti parenteser — följt av ett dedenterat top-level-statement utan tom rad
emellan, får den inkrementella kompilatorn att ackumulera allt till ETT block och kasta
`SyntaxError` (Python 3.14 fel-hintar till och med "Did you mean 'not'?"). Det är en paste-artefakt,
inte ett kodfel.

**Fix — två paste-säkra former:**
- En fysisk rad per statement: `for x in seq: a = f(x); print(a)` (hela kroppen på raden).
- Eller wrappa flerradig kod i `exec("""…""")` så konsolen ser en enda sträng, aldrig indraget.

Skild från §3.5:s `@py`-not (rad-isolerat namespace). Tumregel för stat-/loop-tester: en fysisk
rad per statement, eller `exec` en sträng.

### 11.17 `exec`/shell-defined throwaway typeclasses fall silently to `DefaultObject`

Evennia resolves a typeclass by **importable dotted path**, not by class identity. A class defined inside `exec("""...""")` or the `evennia shell` `InteractiveConsole` has `__module__` = `builtins`/`__console__` — no importable path — so `create_object(ThatClass, ...)` cannot re-import it and falls back **silently** to `settings.BASE_OBJECT_TYPECLASS` (`DefaultObject`) per §11.12. The object then lacks any `AttributeProperty` the throwaway declared, surfacing later as `AttributeError: 'DefaultObject' object has no attribute '<field>'`.

Fix: to functionally test a mixin/typeclass in the shell, put a real host in an **importable scratch module** (`typeclasses/_scratch.py`, delete after, never commit) and `create_object("typeclasses._scratch.HostClass", ...)` by path. (Also: the flat API exposes `create_object`, not a `create` module — `from evennia import create_object`, not `from evennia import create`.)

### 11.18 `ContribClothing.wear` stores `wearstyle` *as* `db.worn`

`wear(self, wearer, wearstyle, quiet=False)` does `self.db.worn = wearstyle` verbatim, and `get_worn_clothes` (hence `world/thermal.worn_warmth`) filters on truthy `db.worn`. So `wear(wearer, "")` sets `db.worn = ""` (falsy) and the garment reads as **un-worn** — contributes 0 warmth, absent from worn listings. For style-less wearing pass `True` (the contrib's documented sentinel: "just the name will be shown"); reserve a non-empty string for an actual wear-style suffix. Bites any code that calls `wear` programmatically (tests, scripts, NPC dressing).

### 11.19 `TagHandler` normalises keys and category-queries (known-recipe set, Component A)

*(Verified live against Evennia `main`, 2026-07-11 — `evennia/typeclasses/tags.py`.)* The Stage 3 known-recipe set stores recipe names as Tags on the `Character` under a category. Three non-obvious behaviours:

- **Keys are normalised on write AND read** — `add()` does `str(key).strip().lower()` (and `_getcache`/`has`/`get` lower-case identically). Leading/trailing space is stripped but **internal** space is kept, so `"linen shirt"` survives. Net: storage is case-insensitive and round-trips cleanly, but the *stored* form is always lower-case. Store the canonical recipe-registry name (`MongooseCraftRecipe.name`), never a `prototype_key`.
- **`add()` is idempotent at the DB level** — a matching key+category re-uses the existing Tag, never duplicates. A `learn_recipe` guard (`if knows_recipe(): return False`) is therefore only for the *return signal* ("already knew it"), not to prevent duplicate rows.
- **`get(category=X, return_list=True)` returns a list of key strings** — with `key=None` it takes the category branch (`_getcache`: `key = … if key else None`) and returns every tag key in that category as `to_str(tag.db_key)`, or `[]` when empty. `has(single_key, category=X)` returns a plain `bool` (a single match unwraps). Exactly what `known_recipes()`/`knows_recipe()` rely on.

Multiplayer: a `learn` is a read-then-write on the tag set, but Evennia's single-threaded reactor serialises commands, so concurrent learns can't race — worst case the second sees the tag present and returns `False`.

### 11.20 ⚠️ Duplicate command keys are *deleted*, not shadowed — and the LATER-merged set wins ties

*(Verified live against Evennia `main`, 2026-07-26 — `evennia/commands/cmdset.py`, `cmdhandler.py`, `cmdsethandler.py`, `commands/command.py`, `objects/objects.py`. **This section corrects Rev 14**, which had the tie-break backwards; see the meta-lesson at the end.)* Two cmdsets carrying the same command key do **not** produce a multimatch or a polite override. One command disappears — that much Rev 14 got right. *Which* one survives is the opposite of what it said.

- **Equality is by key+alias intersection.** `Command.__eq__` returns `self._matchset.intersection(cmd._matchset)` where `_matchset = {key} | set(aliases)`, and `__hash__` is `hash(self.key)`. Two commands that share *only an alias* compare equal. So collisions are wider than the key alone suggests.
- **Union merge drops the incoming duplicate.** `CmdSet._union` does `existing_commands = set(cmdset_a.commands)` then extends with `[cmd for cmd in cmdset_b if cmd not in existing_commands]` — anything already present is never added.
- **The tie goes to the right-hand operand.** `_union`'s own docstring names `cmdset_a` as "Cmdset given higher priority in the case of a tie", and `__add__(self, cmdset_a)` — i.e. `C = B + A` — takes the `self.priority <= cmdset_a.priority` branch on a tie and calls `_union(cmdset_a, self)`. So in `B + A`, **A wins**.
- **The runtime merge puts the *later* set on the right.** `cmdhandler.get_and_merge_cmdsets()` groups same-priority sets with `tempmergers[prio] = tempmergers[prio] + cmdset` — accumulator left, incoming right. And `DefaultObject.get_cmdsets()` returns `self.cmdset.current, list(self.cmdset.cmdset_stack)`, i.e. the **raw stack**, so every set on the object arrives as its own entry in stack order; `CmdSetHandler.add()` does `cmdset_stack.append(...)`. A cmdset added at runtime therefore merges last and **does** override a same-keyed command at equal priority — for its lifetime, handing the key back when deleted. The function's docstring says as much: "Object's cmdset is merged last (and will thus take precedence over same-named and same-prio commands on Account and Session)." (`.current` is used here only for the `no_objs`/`no_exits` flags, never for the command merge.)
- **Where Rev 14 went wrong.** It derived the rule from `cmdsethandler.update()`, which folds the stack the *other* way (`new_current = cmdset + new_current`, accumulator on the right) — true for that function, and irrelevant. `update()` disclaims itself: its result "will likely not match the true current cmdset as determined at run-time by `cmdhandler.get_and_merge_cmdsets()`". `.current` is bookkeeping; `cmdhandler` decides what runs.
- Both `default_cmds.CharacterCmdSet` and contrib cmdsets such as barter's `CmdsetTrade` are `priority = 0`, so this tie is the default case, not an edge case.

**Empirical confirmation (in game, 2026-07-26):** `commands/character_commands.py::CmdStatus` (key `status`, alias `vitals`) and barter's `CmdStatus` (key `status`, aliases `offers`/`deal`) coexist correctly. Outside a trade, `status` prints vitals; inside a trade it prints the offer table; when the trade ends, vitals come back. Both sets are `priority = 0`, so this is the tie case, and the runtime-added set wins it non-destructively. Under the Rev 14 rule this pairing should have been broken since Stage 2 — it never was.

**Consequence for Stage 3 H.1:** the mechanical premise was wrong. A global `accept` in `CharacterCmdSet` would **not** have erased barter's `CmdAccept` (nor our `CmdPWAccept` stale-offer backstop, §7.5) — it would have *lost* to it inside a trade and worked outside one. An inversion, not a silent erasure. The decision to extend `learn` instead stands, but on UX grounds only: `learn` is the student's verb for every knowledge carrier, so a second verb would have split one concept across two keys. Corrected in `PolishedWorld_Recipe_Knowledge_Decomposition.md` Rev 11. Note barter itself still avoids owning a global `accept` for its *invite* handshake, using `trade <person> accept`: same verb, accept as an argument.

**Rule for this project:** every new command gets a key and aliases verified unique against the default `CharacterCmdSet` *and* every contrib cmdset we merge, including ones added at runtime — a collision still *deletes* a command, it just deletes the other one now. Deliberate temporary override by a runtime cmdset is a supported technique (that is exactly how barter's trade verbs work), but it is not a substitute for owning a key: when a second command genuinely needs to answer an existing verb *permanently*, extend the command that already owns it (H.1 extended `learn` to a third carrier). Raising `priority` to "win" only moves the casualty.

**Related:** §11.14 (`ContainerCmdSet`'s `CmdContainerLook` vs `extended_room`'s `look`) is a **different mechanism** with the same direction — `CmdSet.add()`, not `_union`. Read both before assuming either explains the other.

**Meta-lesson (why this section needed correcting):** Rev 14 was written after source verification against Evennia's actual code, and was still wrong — right code, wrong function. Source verification is necessary but not sufficient. For any claim about *runtime* behaviour, prove it in a running game before writing it down as a lesson; here a two-minute `status`-inside-a-trade check would have caught it.

---

### 11.21 Enumerating objects: `typeclass_search` is `all_family`, and often the wrong question

*(Verified against Evennia `main` 2026-07-27 — `evennia/typeclasses/managers.py`.)*

`ObjectDB.objects.typeclass_search(cls, include_children=True)` does exactly one
thing in that branch: `return typeclass.objects.all_family()`. It is not a
different or better query than the `Character.objects.all_family()` already used
in `world/character_migrations.py` — just one more layer. Pick either; do not
imagine the longer one is doing more.

The more useful point is **which question you are asking.** Typeclass
enumeration answers *"everything that IS an X"*. When what you actually need is
*"everything that HAS an X"*, use the Attribute query instead:

```python
from evennia.objects.models import ObjectDB
ObjectDB.objects.get_by_attribute(key="wallet")   # one indexed filter on db_key
```

**Why it matters (Stage 4 A.3).** The currency audit sums every wallet in the
world. Written as "all Characters" it would have been complete only while
Characters were the only wallet holders — and the Treasury already is not one.
The first future wallet-holder (guild bank, shop, Stage 5's purse-keeping
corpse) would have made the audit under-count and report an invariant failure
that was really a bug in the audit. A false alarm in the one tool that exists to
be trusted is worse than no tool. The Attribute query is complete by
construction, needs no maintenance, and is the cheaper query besides.

**Rule:** when a query exists to be exhaustive over a *capability*, enumerate the
capability, not the class that currently happens to have it.

---

### 11.22 A `GLOBAL_SCRIPTS` entry with no `interval` is persistent storage, not a ticker

*(Verified live 2026-07-27 — `evennia/utils/containers.py::GlobalScriptContainer`.)*

`interval` is optional. A global Script registered in `settings.GLOBAL_SCRIPTS`
without one never fires `at_repeat` and simply exists — which makes it the right
home for world-level state that belongs to no object. The container
auto-(re)creates anything declared in settings on access, so the Script comes
back by itself after deletion **or after a full development-database reset**,
with no migration path to write and nothing to remember to switch on.

```python
# settings.py
"economy_ledger": {
    "typeclass": "typeclasses.scripts.EconomyLedgerScript",
    "persistent": True,
    "desc": "Mint/burn ledger for the currency economy",
},
```

Server log confirms it: `GLOBAL_SCRIPTS: (Re)creating economy_ledger (...)`.

⚠️ **`at_script_creation` must still be idempotent.** Seed state behind a
`if self.db.x is None:` guard, exactly like every backfill in this project — an
unguarded seed would zero a live ledger the first time the Script is recreated
for any reason.

**Design note:** an append-only list in an Attribute deserialises wholesale on
every access, so keep any running totals as their own integer Attributes. The
frequent reader then never touches the list, and only the rare writer pays.

---

### 11.23 An Attribute row does not exist until first write — so design the backfill away

*(Verified live 2026-07-27 — asserted directly in `tests/test_currency.py`.)*

`obj.attributes.get("wallet")` on an object that never wrote one returns `None`,
and **no Attribute row exists in the database**. Combined with a handler that
reads through a default:

```python
return self.obj.attributes.get(self._db_attribute, default=0) or 0
```

…an object that has never touched the value behaves identically to one holding
the default, without anything ever having been written for it.

**The consequence is structural, not cosmetic.** §3.5 and
`world/character_migrations.py` document the recurring trap: state added in
`at_object_creation` must be backfilled onto existing objects, and the backfill
must be guarded because `TraitHandler.add()` defaults to `force=True` and will
happily wipe live progress. Stage 4's wallet has **no** `at_object_creation`
entry and **no** `AttributeProperty` declaration, so there is no backfill to
guard and nothing that could clobber a live balance. The trap is not avoided by
care; it is absent.

A second benefit falls out: with no `AttributeProperty`, there is no
`char.wallet = 500` shortcut for code outside the owning module to reach for.
"Only this module writes this state" stops being a review convention and becomes
a property of the code. Both effects are worth the trade wherever a value has a
meaningful default and a single owner.

**Trade-off, stated honestly:** you lose the self-documenting declaration on the
typeclass and the tab-completion that comes with it. For a value with one owner
and one writer that is a good trade; for ordinary descriptive state it is not.

---

### 11.24 `EvenniaTest`'s `char2` cannot be puppeted — and it fails silently

*(Verified live 2026-07-30 against Evennia 6.1.0, `evennia/utils/test_resources.py`
and `evennia/accounts/accounts.py::puppet_object`. Cost one debugging cycle in
Stage 4 Component B.)*

`EvenniaTestMixin.setup_session()` logs in **only `self.account`**, on sessid 1,
and `create_accounts()` grants `Developer` to **`self.account` only**. `char2`
does get `account2` and an `_last_puppet` pointer, so the auto-puppet on login
*attempts* to run — and then fails, because a Character's puppet lock is
`puppet:pperm(Developer)`.

The failure mode is the problem. `puppet_object()` does not raise on a lock
refusal; it calls `self.msg("You don't have permission to puppet …")` and
`return`s. In a test there is no session to read that message, so nothing
surfaces. `char2` is simply still a body afterwards.

**Why this bites specifically.** `Object.has_account` is `self.sessions.count()`
— sessions puppeting *that object*, not sessions logged into its account. So any
command that requires a played target (`pay`, `teach`, any consent handshake)
refuses `char2`, and the test that was meant to exercise the happy path passes
while asserting the refusal branch. Under our statue-logout the symptom is
legible if you read it: the expected-vs-returned diff says
`stone statue of Char2 …`, because `get_display_name` is telling the truth about
an unpuppeted character.

**The fix, and the assertion that keeps it honest:**

```python
self.account2.permissions.add("Developer")   # mirrors create_accounts() for account1
# ... portal_connect + login on sessid 2 ...
if not self.char2.sessions.count():          # do not depend on AUTO_PUPPET_ON_LOGIN
    self.account2.puppet_object(session2, self.char2)
self.assertTrue(self.char2.has_account, "...")
```

The final assert is the load-bearing line. A fixture mixin whose entire job is
establishing a precondition must fail loudly when it stops establishing it,
because the alternative is a suite that stays green while testing the wrong
branch. Tear the session down in `tearDown` — `SESSION_HANDLER` is global, and a
leaked session makes `char2`'s connected-ness depend on test execution order
(the same bug class as ledger and cooldown bleed).

Reference implementation: `tests/test_currency_commands.py::SecondSessionMixin`.

---

### 11.25 `Object.search()`'s candidate set — room scoping for free, with two edges

*(Verified live 2026-07-30 against Evennia `main`,
`evennia/objects/objects.py::get_search_candidates`.)*

With no `location`/`global_search` override, the local candidate set is exactly:

```python
candidates = self.contents
if location:
    candidates = candidates + [location] + location.contents
```

Three consequences worth knowing before writing a targeted command:

1. **Same-room scoping is free — don't build it.** A target in another room is
   not a candidate, and `search()` emits its own miss and multimatch messages, so
   a falsy return is already fully reported to the player. Just `return`.
2. **A target inside a container in the room is also not a candidate**, because
   `container.contents` is not included. That resolves as a clean miss rather
   than a surprise hit — the right answer for vehicles and enterable containers,
   ahead of having either.
3. **The room object itself is a candidate.** So `pay 1 copper to <room name>`
   reaches your command body. Any guard that assumes a Character target
   (`hasattr(target, "currency")`, `target.has_account`) is load-bearing, not
   decorative — without it the call falls through to a handler that raises.

**The edge that is not tight:** the dbref branch runs *before* the permission
check —

```python
if kwargs.get("global_search") or dbref(searchdata):
    return None            # None == search everything
```

— while `use_dbref` is resolved separately from a `perm(Builder)` lockstring. A
plain player typing `#42` gets a global candidate set but cannot match it as a
dbref; a Builder+ can, and so can reach across the world. For staff-reachable
holes this is usually acceptable (they have `@py` already), but state it in a
comment rather than assuming the scoping is airtight.

*(Rev 43: two more edges, `me` and `here`, are answered before the candidates are searched and only when the caller or its room is among them — §29.)*

---

### 11.26 ⚠️ `.call()` does not run command locks — permission tests written with it pass vacuously

*(Verified live 2026-08-02 against `evennia/utils/test_resources.py`; asserted in `tests/test_economy_command.py`.)*

`EvenniaCommandTestMixin.call()` assigns the command's properties and then runs:

```python
if not cmdobj.at_pre_cmd():
    ...
    ret = cmdobj.func()
```

There is **no `access()` call anywhere in the sequence.** Lock checking lives in
the cmdhandler, which `.call()` bypasses entirely by constructing and invoking
the command directly.

The consequence is a test that fails in the most expensive way available — by
passing:

```python
# WRONG. This does not test the lock. It never touched the lock.
def test_plain_character_is_refused(self):
    self.char2.permissions.remove("Developer")
    output = self.call(CmdEconomy(), "", caller=self.char2)
    self.assertIn("refuse", output)      # <- asserts against the command
                                         #    having RUN, not been refused
```

`.call()` happily executes the command as `char2`, the command body does not
consult permissions (that is the lock's job), and the assertion then measures
whatever the command printed. Written the other way round — `assertNotIn`, or
asserting an empty return — it passes for the same wrong reason.

The correct form checks the lock the way the cmdhandler does:

```python
def test_plain_character_is_refused(self):
    self.char2.permissions.remove("Developer")
    self.assertFalse(CmdEconomy().access(self.char2, "cmd"))

def test_developer_is_allowed(self):
    self.assertTrue(CmdEconomy().access(self.char1, "cmd"))
```

`Command.access(srcobj, access_type="cmd")` delegates to
`self.lockhandler.check(...)` — the same call the cmdhandler makes — so this
tests the real thing and needs no fixture beyond a caller.

**Two corollaries worth holding onto.**

First, this is the same shape of trap as §11.24 (`char2` cannot be puppeted): a
test-harness convenience quietly diverges from the runtime, and the divergence
surfaces as green. Whenever a test needs to assert that something is *refused*,
check whether the refusal is enforced by a layer the harness skips.

Second, the inverse is a *feature* and is what makes `.call()` usable at all: a
Developer-locked command can be exercised from a test without granting
permissions to the fixture. Just never mistake that convenience for coverage of
the lock.

⚠️ In-game, remember that a **superuser bypasses every lock**, command locks and
object locks alike. *(Rev 26: the bypass is decided in `LockHandler.check`, before any lock function runs, `lockhandler.py:563–568`; it is cached per object as `lock_bypass`, and refreshed when an account puppets, `accounts.py:552`. A test that sets `is_superuser = True` must call `char.locks.cache_lock_bypass(char)` as that login would — Testing Reference §11j.)* Verifying `cmd:perm(Developer)` or `get:false()` while logged
in as the superuser proves nothing; it needs a second, unprivileged character
(Testing Reference §10 — two *sessions*).

---

### 11.27 Cancelling a `utils.delay` you have already scheduled — the identity-marker pattern

**In this repo: use the slot, do not hand-roll it.** `world/timed_actions.py`
(Epic A, merged `34b2ee4`) is this pattern, built once: one slot per character,
`ndb.timed_action`, with `start()`, `is_current()`, `claim()` and `interrupt()`.
`rest`, `work` and `craft` all run on it, and a new timed action joins by passing
its own messages to `start()` — it adds no flag and does not edit `at_pre_move`.
The rest of this section is the mechanism the module is built on: read it to
understand the module, not as a recipe for a second one.

*(Verified live 2026-08-02 against Evennia 6.1.0; first shipped in
`commands/work_commands.py` on `ndb.working`, and since Epic A implemented once in
`world/timed_actions.py`, asserted in `tests/test_timed_actions.py`.)*

`utils.delay(seconds, callback, *args)` returns a task, but in practice a timed
*player action* is not cancelled by holding the task object — the cancellation
usually has to happen somewhere that never saw it (`at_pre_move`, a death hook,
a second invocation of the same command). The workable pattern is to let the
callback fire on schedule and **decide for itself whether it is still wanted**.

The naive version stores a flag:

```python
caller.ndb.working = "sweep"          # start
...
if caller.ndb.working != "sweep":     # in the callback
    return
```

⚠️ **This is broken, and it is broken in a way that pays out twice.** Start a
task, abandon it, start the *same* task again: the first callback is still in
flight, wakes up, finds a flag whose value it recognises, and completes against
the second attempt. A string cannot distinguish two attempts that share a name.

The fix is an identity token that cannot collide, compared with `is`:

```python
marker = object()                      # fresh per attempt
caller.ndb.working = marker
delay(duration, _finish, caller, task_key, marker)

def _finish(caller, task_key, marker):
    if not caller.pk or caller.ndb.working is not marker:
        return                         # cancelled, superseded, or reloaded away
    caller.ndb.working = None
    ...
```

Cancelling from anywhere is then a single assignment — `self.ndb.working = None`
— with no reference to the task and no import of the command module. In this
repo that assignment has one home, `timed_actions.interrupt()`, and both
`at_pre_move` and `at_character_death()` in `typeclasses/characters.py` call it.
(Before Epic A each action carried its own flag — `ndb.working`, `ndb.resting` —
and its own `at_pre_move` branch.)

**Four properties of this arrangement worth knowing before reusing it:**

1. **`ndb` holds arbitrary Python objects by reference.** NAttributes are an
   in-memory dict on the typeclass instance with no serialisation, so `object()`
   round-trips by identity. This is precisely why it must not be combined with
   `delay(..., persistent=True)`: a persistent task is serialised to the
   database, and it would wake in a process where the marker no longer exists.
   Keep `ndb` and the delay non-persistent **together**, so a `@reload` kills
   both and the action is cleanly abandoned rather than half-alive.
2. **The callback must re-check the world, not just the marker.** A move hook
   catches walking out, and it catches `@tel`, which moves with hooks
   (`CmdTeleport` calls `move_to(..., move_type="teleport")`, `building.py`,
   `v6.1.0`; its two direct `location =` writes — `tel/tonone`, which refuses a
   puppeted object, and teleporting out of a None-location — cannot reach a
   character playing in a room). It does not catch death, which relocates with
   `move_hooks=False` (in this repo `at_character_death()` interrupts the slot
   itself, Epic A D7); it does not catch any other direct `location =` or
   `move_to(..., move_hooks=False)`; and it never catches the target object being
   moved. The marker proves the *attempt* is current; it proves nothing about
   whether the preconditions still hold.
3. **`has_account` is the guard for "still actually playing".** Under a
   statue-logout scheme the body stays in the room, so a callback firing after
   logout finds a perfectly valid character. `_rest_tick` in `characters.py`
   guarded itself this way from Stage 2; since Epic A it is a module-level
   function (T10) and the guard lives in `timed_actions.is_current()` and
   `claim()`, which empty the slot when `has_account` is false (T3).
4. **Make the callback a module-level function, not a closure or a bound
   method.** It is then directly callable from a test, which is the difference
   between testing the action and testing the reactor. Read the marker off the
   object under test rather than fabricating one — a fabricated marker passes
   even with the identity check deleted.

⚠️ **The race rule interacts with this.** If the delayed action moves currency
(or anything else with a check-then-commit shape), the *entire* check-and-commit
sequence must sit **inside** the callback. Checking a precondition before the
delay and committing after it reopens exactly the window that a single
synchronous block closes — and the window is `duration` seconds wide. See the
Currency decomposition's S4-R1.

---

### 11.28 ⚠️ Attribute containers are `_SaverDict`/`_SaverList`, and `has()` returns a list

Two type surprises in the same API, both verified live against Evennia 6.1.0.

**A stored dict does not come back as a `dict`.** Evennia deserialises Attribute
containers into `_SaverDict` / `_SaverList` — proxies that write through to the
database on mutation. They implement the full mapping/sequence protocol, so
`.get()`, `in`, iteration and `dict(x)` all behave, but:

```python
char.attributes.add("skill_xp", {"craft": 170})
got = char.attributes.get("skill_xp")

type(got).__name__                      # -> '_SaverDict'
isinstance(got, dict)                   # -> False        ⚠️
isinstance(got, collections.abc.Mapping)  # -> True       ✅
got.get("craft")                        # -> 170
dict(got)                               # -> {'craft': 170}   (detached copy)
```

`isinstance(x, dict)` is the natural thing to write and it silently takes the
**wrong branch**. The failure is quiet by nature: a handler that guards its reads
with `isinstance(..., dict)` behaves as though the store were permanently empty,
re-deriving or re-initialising after every write and losing everything the
previous write put there. Nothing raises.

**Rule:** test containers with `collections.abc.Mapping` / `Sequence`, never with
`dict` / `list`. Return `dict(x)` from any accessor whose caller should get
something detached from the database.

This has now bitten the project twice — the survival layer and Stage 4.5's XP
store — and was not in this document until Rev 21.

**`AttributeHandler.has()` returns a list, not a bool.**

```python
char.attributes.has("skill_xp")   # -> []   when absent, not False
```

Falsy, so `if char.attributes.has(...)` reads correctly and `assertFalse` passes.
But `assertIs(..., False)`, `is True`, and `== False` all fail on a value that is
semantically correct. In tests use `assertTrue`/`assertFalse`; in `@py` wrap it as
`bool(self.attributes.has("skill_xp"))` so the output is legible.

**Related:** §11.23 — an Attribute row does not exist until first write, which is
what lets a handler reading with `default=` design the backfill away rather than
merely guard it. §11.28 is the trap you hit *after* taking §11.23's advice: the
row now exists, and the type it comes back as is not the type you put in.

### 11.29 ⚠️ `search_prototype(no_db=True)` returns homogenized prototypes, not your module dicts

Verified against `v6.1.0`, `evennia/prototypes/prototypes.py`.

`load_module_prototypes()` runs every dict in `settings.PROTOTYPE_MODULES`
through `homogenize_prototype()` (lines 254, 262) before storing it, and
`search_prototype()` returns copies of those stored dicts. With `no_db=True`
it skips the database prototypes and returns module prototypes only — the
same set the spawner resolves a `prototype_key` against. *(Rev 60: "every dict" is meant to the letter. With no `PROTOTYPE_LIST` in the module, each dict at its top level is taken for a prototype, and one with no `prototype_key` is given its variable's name as one (`_prototypes_from_module`, `prototypes.py:223–263`). A lookup table that is a dict becomes a prototype nobody wrote, with no error; `DRIED_FORMS` in `world/prototypes.py` is a tuple of pairs for that reason, Food Decomposition FO-T8.)* Two things differ
from the dict you wrote:

- **Tags arrive as 3-tuples** `(key, category, data)` (lines 120–131). A bare
  `"knife"` becomes `("knife", None, None)`; a tag's category is `t[1]`.
- **Every non-reserved key becomes an attr** `(key, value, category,
  lockstring)` (line 172). Reserved keys (`_PROTOTYPE_RESERVED_KEYS`, line 44:
  `key`, `typeclass`, `tags`, `aliases`, `prototype_parent`, …) stay top-level;
  a custom key such as `yield_prototype`, `harvest_template`,
  `required_tool` or `enc` does not. *(Rev 45: and `temper` — slice DR asks a creature's prototype whether it has one, and reads it among `attrs` (`_has_temper`, `world/creature_turn.py:726`); `prototype.get("temper")` alone found nothing, and a test that spawned a real wolf caught it at DR-T15; candidate 57, §31.)*

```python
from evennia.prototypes.prototypes import search_prototype

proto = search_prototype("tree", no_db=True)[0]
proto.get("required_tool")                       # None -- not a top-level key
dict((a[0], a[1]) for a in proto.get("attrs", []))["required_tool"]  # "axe"
{t[0] for t in proto.get("tags", []) if t[1] == "crafting_tool"}
```

Read loaded prototypes through helpers that know the shape — this repo's are
`_tags()` and `_attr()` in `tests/test_material_registry.py`. Scanning the
module's own dicts instead would test a different shape than production uses
(Alpha Content Decomp, T1).

**The copy is shallow** (`match.copy()`, lines 599 and 611). Replacing a
top-level key on the returned dict is safe — `world/seeding.py` does exactly
that, adding `location` and its seed tag before `spawn()` — but mutating a
nested list (`proto["tags"].append(...)`) writes through to the cached
module prototype for the rest of the process.

### 11.30 `utils.percent()` never divides by zero

`evennia.utils.utils.percent(value, minval, maxval, formatting="{:3.1f}%")` (`utils/utils.py:1905`, `v6.1.0`) answers every degenerate interval instead of raising: a `None` bound → `100.0`; `minval > maxval` → `0.0`; `minval == maxval == value` → `100.0`; `minval == maxval != value` → `0.0`; a value outside the interval is clamped to it first. `GaugeTrait.percent()` calls it with `(current, min, max)`. So a reader that maps `percent()` onto a table (`Character.health_desc()`) needs no zero-max guard of its own, and a test expecting `ZeroDivisionError` from an empty gauge will never see one. `formatting=None` returns the raw float.

### 11.31 `move_to`'s hook order — and the two hooks only the containers contrib's commands call

*(Verified against `v6.1.0`, 2026-10-29; the anchors were first read for `docs/PolishedWorld_Weight_Decomposition.md` §3.)*

`DefaultObject.move_to()` (`objects/objects.py:1173`) runs, in order, with `move_hooks=True`:

1. `self.at_pre_move(destination)` — abort on `False`
2. `source_location.at_pre_object_leave(self, destination)` — abort on `False`
3. `destination.at_pre_object_receive(self, source_location)` — abort on `False`
4. `source_location.at_object_leave(self, destination)`
5. `self.announce_move_from(destination)` — skipped when `quiet`
6. the move (`self.location = destination`)
7. `self.announce_move_to(source_location)` — skipped when `quiet`
8. `destination.at_object_receive(self, source_location)`
9. `self.at_post_move(source_location)`

`quiet=True` silences only 5 and 7 (Testing Ref §11d). `move_hooks=False` skips 1–4, 8 and 9 (the blocks at `:1260`, `:1288`, `:1318` and `:1329`). A plain assignment `obj.location = x` runs none of them. *(Rev 26: Rev 25 named crafting output as arriving that way; since weight W5.1 it goes through `move_to`. The assignments left are the crafting contrib's `CmdCraft.func`, `crafting.py:1096–1098`, which the project's recipe neutralises (§8.5), and the barter contrib's swap, `barter.py:369, 371`.)*

**Every hook gets `move_type` and the caller's `**kwargs`** — `at_pre_move` (`:1263`), `at_pre_object_leave` (`:1271`), `at_pre_object_receive` (`:1280`), `at_object_leave` (`:1290`), `announce_move_from` (`:1298`), `announce_move_to` (`:1313`), `at_object_receive` (`:1322`) and `at_post_move` (`:1331`); the docstring says the same (`:1208`). A keyword of your own passed to `move_to` is therefore a channel to the hooks: `Character.receive_or_set_down` calls `move_to(char, enc_quiet=True)`, and the character's `at_pre_object_receive` refuses without its line. An exit moves with `move_type="traverse"` (`:3734`); `"move"` is only the default of a bare `move_to`.

**What a hook's exception does.** Each call is wrapped; the exception is logged and `move_to` returns `False`. In 1–4 that is before the move: nothing happens. In 8 (`:1324–1325`) and 9 (`:1333–1334`) the object has *already arrived*, and `move_to` still returns `False` — so an exit, which reads that return, tells a character who did move *"You cannot go there."* (`:3759`). A hook that runs after the move must not raise: read with a default and skip, as the weight fatigue cost reads `traits.get("fatigue")`.

**`move_to(None)` returns before any hook** (`:1244–1251`): with `to_none=True` it sets `location = None` and returns True; without, it says *"The destination doesn't exist."* and returns False.

**`create_object(location=…)` is not a move.** `at_first_save` sets the location *(Rev 59: the location is already set when the object is built — `db_location` in `create_object` (`evennia/objects/manager.py:710`), before the first save (`:734`) — so `at_object_creation` (`objects.py:1939`) reads `self.location` as the room it is made in; `at_first_save` writes it again only if the hook changed it (`:1956–1958`). The decay clock's corpse starts its record there (Decay Clock DK-T3))*, then calls `location.at_object_receive(obj, None)` (`:1975`) *before* it writes the tags (`:1979`) and attributes (`:1982`); `at_pre_object_receive` never runs. A receiver that reads the arriving object's attributes sees their defaults, and a refusal cannot happen. Create the object elsewhere (`location=here`) and `move_to` it. *(Rev 44: `attributes=` still lands within the one call, so a stamp is on the object before `create_object` returns; and what `at_first_save` overwrites after `at_object_creation` — the key, the location, the `home` — is §30.)* *(Rev 45: `spawn` takes the same road, through `_createdict` (`evennia/prototypes/spawner.py:861`, `:870`); §31.)*

The containers contrib adds two hooks that `move_to` never calls: `ContribContainer.at_pre_get_from(getter, target)` (`contrib/game_systems/containers/containers.py:66`), called by `CmdContainerGet` (`:205`), and `at_pre_put_in(putter, target)` (`:83`), called by `CmdPut` (`:279`) — the default refuses when `len(self.contents) >= self.capacity`, with `capacity = AttributeProperty(default=20)`. `give`, `@py obj.move_to(...)` and any other path into the container pass neither. A rule that must hold for *every* way in belongs in `at_pre_object_receive` (step 3).

Three more contrib facts (verified `v6.1.0`, weight W4.1–W4.2): `ContribContainer`'s base is `settings.BASE_OBJECT_TYPECLASS` (`containers.py:41`), so it already inherits the project's `ObjectParent` — `(ObjectParent, ContribContainer)` has no consistent MRO, and a subclass names `ContribContainer` alone. `CmdPut` is permitted by the target's **`get_from`** lock (`:265`), not a lock of its own, so anything that can be looted can be filled — a `PlayerCorpse` too, which is why the project refuses there (weight W4.2 Q3); a refusal shows `db.put_err_msg`, or the contrib's generic line. And it asks `at_pre_put_in` only `if hasattr(container, "at_pre_put_in")` (`:279`): an object without the method (a character, a room, an exit) takes whatever a lock-bypassing caller puts in it. The project's `ObjectParent.at_pre_put_in` refuses for everything but its `Container`.

### 11.32 ⚠️ Which doors call `at_post_puppet` — and the one door every account-born character passes

*(Verified against `v6.1.0`, 2026-10-29; filed by character creation CC3.2.)*

- **Login puppets.** `AUTO_PUPPET_ON_LOGIN = True` (`settings_default.py:809`); `Account.at_post_login` puppets the last character (`accounts/accounts.py:1735`), and `puppet_object` ends with `obj.at_post_puppet()` (`:554`) — called without a session, so the hook cannot address the session that caused it.
- **Every `EvenniaTest` setUp runs it.** The fixture logs in through `SESSION_HANDLER.login(session, account, testmode=True)` (`utils/test_resources.py:244`); `testmode` skips only the portal sync (`server/sessionhandler.py:547`) and still calls `account.at_post_login`, so `char1.at_post_puppet()` runs before every test. A hook meant for real players keys on a stamp the creation door writes, not on a flag being absent (Testing Ref §11f).
- **`@reload` does not.** `ServerSession.at_sync()` re-attaches the puppet after a reload "without any hooks, echoes or access checks" (`server/serversession.py`, the `if self.puid:` branch). Anything that must happen whenever a player is in the character cannot live in `at_post_puppet` alone (§15.3 for how EvMenu covers the reload).
- **Character creation's door.** `Account.create_character()` (`accounts.py:931`) creates through `Character.create()` and then calls `self.at_post_create_character(character)` (`:974`). Every account-born character passes it: auto-create at account creation (`:1120`; `AUTO_CREATE_CHARACTER_WITH_ACCOUNT = True`, `settings_default.py:802`), guest login (`:2045`) and `charcreate` (`commands/default/account.py:152`). `create_object`, `@create` and test fixtures do not. Guests are `DefaultGuest`, which does not inherit the project's `Account`, so an override on `typeclasses/accounts.py` does not reach them.

### 11.33 File-help entries, and the unknown-command line

- `FILE_HELP_ENTRY_MODULES = ["world.help_entries"]` is Evennia's default (`settings_default.py:731`): a module-level `HELP_ENTRY_DICTS` list of dicts (`key`, `aliases`, `category`, `text`) becomes help topics with no database row (`help/filehelp.py`). An alias finds the topic under its key: `help profession` renders *Help for chargen (aliases: profession, professions)* (`commands/default/help.py:175`). Build the text from the constants it describes and it cannot drift from them (`world/chargen.py::help_entry()`). *(Rev 44: the entries are read once per server process, so a reload shows a changed text, §30.)*
- An unknown command answers *Command 'x' is not available.* and adds *Maybe you meant …?* when `string_suggestions` finds a key or alias within a cutoff of 0.7 (`commands/cmdhandler.py:745`, `:755`). A test for a retired command asserts the first sentence; the suggestion depends on what else is installed.

---

## 12. Search multimatch & disambiguation UX

*(Verified against live Evennia `main`, 2026-07-01. §11.6 covers the search-*resolution* mechanic — exact-first, then fuzzy — and the crafting-ingredient angle; this section covers the multimatch *UX*: why `ball-1`/`ball-2` appears and the three ways to tune it.)*

The default multimatch prompt is **intentional and fully tunable**. It's a *symptom* of two objects sharing an identical key, so the best fix is usually to make multimatch rare rather than to prettify the number (see §12.5).

### 12.1 What produces `ball-1` / `ball-2`

When a search returns >1 match, Evennia routes the result through the pluggable hook named by `SEARCH_AT_RESULT` (default `evennia.utils.utils.at_search_result`). For a multimatch it prints a `More than one match...` header, then one line per match rendered by `SEARCH_MULTIMATCH_TEMPLATE`. The *input* syntax the player types to disambiguate is defined by `SEARCH_MULTIMATCH_REGEX` (§11.6 shows this regex from the crafting side — here is the full trio):

```python
# evennia/settings_default.py
SEARCH_MULTIMATCH_REGEX = r"^(?P<name>.*?)-(?P<number>[0-9]+)(?P<args>(?:\s.*)?)$"
SEARCH_MULTIMATCH_TEMPLATE = " {name}-{number}{aliases}{info}\n"
SEARCH_AT_RESULT = "evennia.utils.utils.at_search_result"
```

Internally `at_search_result` groups matches by `get_display_name(caller)` (case-insensitively), strips pluralization aliases, and fills the template per match. Fields: `{number}` (ordinal from 1), `{name}` (display key), `{aliases}` (`[a;b]`), `{info}` (e.g. `#dbref`, staff only).

### 12.2 Lever 1 — reskin via settings (cheapest, global)

Change `SEARCH_MULTIMATCH_TEMPLATE` **and** `SEARCH_MULTIMATCH_REGEX` together. ⚠️ **They must stay in sync** — Evennia warns about this explicitly: the regex must keep the `(?P<name>...)` and `(?P<number>...)` capture groups (and may keep the optional `(?P<args>...)`), and the template must render a form the regex can parse back. This only *reskins* the number; the player still types a numeric disambiguator, and it's global (affects every search in the game).

```python
# settings.py — ILLUSTRATIVE ONLY: numbered-list style ("  1. a steel dagger").
# Verify the round-trip (template output -> regex parse) in a test before shipping.
SEARCH_MULTIMATCH_REGEX = r"^(?P<number>[0-9]+)[.\s-]+(?P<name>.*?)(?P<args>(?:\s.*)?)$"
SEARCH_MULTIMATCH_TEMPLATE = "  {number}. {name}{aliases}{info}\n"
```

### 12.3 Lever 2 — replace `SEARCH_AT_RESULT` (full message control)

Point the setting at your own function for total control over *both* nomatch and multimatch output (it serves command- **and** object-searches). Signature and contract:

```python
# world/search.py
def at_search_result(matches, caller, query="", quiet=False, **kwargs):
    # matches: list of 0 / 1 / >1 entities (or Commands).
    # Must MSG appropriate errors (unless quiet) and RETURN a single match or None.
    # Respect kwargs["nofound_string"] / kwargs["multimatch_string"] if callers pass them.
    ...
```
```python
# settings.py
SEARCH_AT_RESULT = "world.search.at_search_result"
```

Easiest path: copy `evennia.utils.utils.at_search_result` verbatim and edit only the `len(matches) > 1` branch. The single-match (`return matches[0]`) and nomatch branches must be preserved or every search in the game breaks.

### 12.4 Lever 3 — `quiet=True` + your own resolver (best UX, most work)

`caller.search(query, quiet=True)` suppresses the default error and **returns the raw list**, letting a specific command resolve ambiguity interactively instead of forcing the player to re-type `dagger-2`. Evennia commands support generator `yield` for input:

```python
def func(self):
    matches = self.caller.search(self.args, quiet=True)
    if not matches:
        self.caller.msg(f"You see no '{self.args}'.")
        return
    if len(matches) > 1:
        for i, m in enumerate(matches, 1):
            self.caller.msg(f"  {i}. {m.get_display_name(self.caller)}")
        resp = yield ("Which one? (number)")      # command-level input
        try:
            target = matches[int(resp.strip()) - 1]
        except (ValueError, IndexError):
            self.caller.msg("Cancelled.")
            return
    else:
        target = matches[0]
    # ... use target
```

⚠️ `yield`-based input needs a session-backed command context (the default cmdhandler provides it; batch/unit-test contexts may not). Scope it to the few commands that need pretty disambiguation, not globally.

### 12.5 Design stance for PolishedWorld — fix identity, not the number

The prompt is ugly because the game can't tell two objects apart. Preferred order:

1. **Individuate crafted items** — give them distinguishing adjectives/aliases (material, quality tier, maker's mark) so an exact search (`steel dagger`, `bjorn's dagger`) returns a single hit and no prompt appears. Per §11.6, `object_search` runs the **exact key/alias pass first**, so a unique alias short-circuits multimatch entirely. Rides free on the crafting-quality progression hook (crit-craft → superior/named items) and recipe work.
2. **Stack truly-identical consumables** (arrows, twine) into one quantity-bearing object rather than N disambiguable ones — fewer objects also means lighter DB load with many players. Evennia has no built-in stacking; it's a custom `quantity`-attr + merge-on-same-key pattern (verify the contrib landscape at design time).
3. **Reskin / interactive resolver** (§12.2–12.4) is then only *residual polish* for the few remaining collisions, not the primary fix.

Roadmap cross-ref: backlog item *"Search / disambiguation UX + item identity"*.

---

## 13. Quick-reference table
 
| System | Module path | Status |
|---|---|---|
| GameTime (custom calendar) | `evennia.contrib.base_systems.custom_gametime` | Phase 2, indexing verified pending |
| ExtendedRoom | `evennia.contrib.grid.extended_room` | Phase 2, in progress |
| TraitHandler | `evennia.contrib.rpg.traits` | Phase 1, complete |
| BuffHandler | `evennia.contrib.rpg.buffs` | In use (`world/survival_buffs.py`) |
| TickerHandler | `evennia.scripts.tickerhandler` (built-in) | Planned (survival ticker) |
| CooldownHandler | `evennia.contrib.game_systems.cooldowns` | In use (`typeclasses/characters.py`) |
| Barter | `evennia.contrib.game_systems.barter` | In use, hardened (`world/barter.py`, §7) |
| Crafting | `evennia.contrib.game_systems.crafting` | In use (Stage 3; `world/crafting_base.py`) |
| Clothing | `evennia.contrib.game_systems.clothing` | In use (`typeclasses/clothing.py`, `world/garment_wear.py`) |
| AttributeProperty | `evennia.typeclasses.attributes` (built-in) | Use throughout |
| DurableObject mixin (`condition`/`apply_wear`/`is_broken`/`condition_line`) | `typeclasses/durable.py` (project) | Stage 2 Component B, complete |
| Search multimatch UX | settings `SEARCH_MULTIMATCH_*` / `SEARCH_AT_RESULT` | Backlog — item-identity + optional reskin (§12) |
| XYZGrid | `evennia.contrib.grid.xyzgrid` | Not in use — source-verified for Stage 6 (§14) |
| Wilderness | `evennia.contrib.grid.wilderness` | Not in use — source-verified for Stage 6 (§14) |
| EvMenu | `evennia.utils.evmenu` (built-in) | In use (`world/chargen_menu.py`, `world/chargen.py`; §15) |
| File help entries | `FILE_HELP_ENTRY_MODULES` (built-in) | In use (`world/help_entries.py`; §11.33) |
| Accounts, bans, moderation commands | `evennia.accounts.accounts.DefaultAccount.create`; `evennia.commands.default.admin` (built-in) | In use — staff-made accounts, account-level moderation (§16; `channel/boot|ban` broken in 6.1.0, §16.5) |
| Webclient (own `base.html`, plugins, OOB state) | `evennia/web/static/webclient/js/` (built-in) + `web/static/polishedworld/`, `world/client_state.py` (project) | In use (§19) |
| Menu login | `evennia.contrib.base_systems.menu_login` | In use (`CMDSET_UNLOGGEDIN`; registration closed, §16.1; screens §16.6) |
 
---
 
## 14. XYZGrid & Wilderness

> **Status: neither contrib is in use.** This section is pre-implementation source verification for
> roadmap Stage 6, done 2026-08-14. Every claim below was read out of
> `evennia/contrib/grid/xyzgrid/{xyzroom,xymap,xymap_legend}.py` and
> `evennia/contrib/grid/wilderness/wilderness.py`. All five files involved (those four plus
> `extended_room.py`) are **byte-identical between Evennia `main` and the `v6.1.0` tag** as of that
> date, so these findings hold for the pinned version this project runs. Nothing here has been
> exercised against a running server — it is source reading, not measurement, and the distinction
> matters until Stage 6 actually starts.
>
> *(Rev 48, 2026-12-16: Stage 6's design session read the contribs again at `v6.1.0`, this time
> against Stage 5's code, and measured XYZGrid on a bare game — §14.9–§14.11. Neither contrib is
> in use yet. XYZGrid is chosen as the base and the wilderness contrib is not taken up now
> (`docs/PolishedWorld_World_Grid_Design.md`, XG1). Still nothing has run on a server.)*
>
> *(Rev 50, 2026-12-17: **XYZGrid is in use** — Stage 6's foundation is merged at `alpha-20261217`, one
> map of twelve rooms north of the Meadow, and it has run on a server, in the sandbox and on the home
> machine (§14.13). The wilderness contrib is not in use.)*

The working shape is the two contribs side by side: **XYZGrid for authored, persistent structure**
(roads, villages, anything a player should be able to return to and find unchanged) and
**wilderness for large homogeneous resource areas** (forest, mountain, anywhere the rooms are
interchangeable). They are independent systems with independent coordinate spaces and no built-in
bridge between them.

### 14.1 XYZGrid — coordinates are Tags

`XYZRoom` (a `DefaultRoom` subclass) stores its position as three Tags, categories
`room_x_coordinate` / `room_y_coordinate` / `room_z_coordinate`; `XYZExit` additionally carries
`exit_dest_x_coordinate` and siblings for its destination.

*(Rev 57)* **An exit carries the three `room_*` tags too** — those of the room it leads out of — whenever it is made from a coordinate (`XYZExit.create`, `xyzroom.py:614–620` at `v6.1.0`), and a spawn makes every exit so (`xymap_legend.py:420–425`). A count by the Z tag is therefore rooms and exits together: at LS-T11, `search_tag("knagoz_4115", category="room_z_coordinate")` gave 1,988, 404 rooms and 1,584 exits. A map's rooms are counted with `GridRoom.objects.filter_xyz(xyz=("*", "*", <map>))` (`docs/PolishedWorld_Large_Surfaces_Decomposition.md` §12, candidate 18).

**Z is not height — it is the map's name** (a string, matched `__iexact`). Each Z is a separate 2D
map string living in a Python module. X and Y are ints.

The custom manager gives coordinate queries directly:

```python
XYZRoom.objects.get_xyz(xyz=(3, 7, "byvagen"))          # exactly one, no wildcards allowed
XYZRoom.objects.filter_xyz(xyz=("*", "*", "byvagen"))   # a whole map in one query
```

Both find subclasses of `XYZRoom`, not only exact matches. `'*'` is the wildcard and is accepted by
`filter_xyz` only.

`XYZRoom.xyz` caches into `self._xyz`, but **deliberately skips caching when any of the three tags
reads back `None`** — tags may not have finished saving on a freshly created room. Don't
reintroduce an unconditional cache.

For a future web atlas this is the cheap half: one tag query returns every room on a map with its
coordinates.

### 14.2 The map module is the source of truth, not the database

This is the fact with the largest operational consequence, and it inverts how this project has
built rooms so far.

`XYMap.spawn_nodes()` (`xymap.py`) begins by **deleting** rooms:

```python
for existing_room in _XYZROOMCLASS.objects.filter_xyz(xyz=(x, y, self.Z)):
    roomX, roomY, _ = existing_room.xyz
    if (roomX, roomY) not in map_coords:
        self.log(f"  deleting room at {existing_room.xyz} (not found on map).")
        existing_room.delete()
```

Any XYZRoom whose coordinate is no longer present in the map string is destroyed. Then, per node,
`MapNode.spawn()` (`xymap_legend.py`) either creates the room or — if one already exists — runs:

```python
spawner.batch_update_objects_with_prototype(self.prototype, objects=[nodeobj], exact=False)
```

`exact=False` means attributes *absent* from the prototype survive, but **everything the prototype
does define is rewritten**. A `desc` edited in-game with the `desc` command is therefore lost at the
next `xyzgrid spawn` if the prototype defines `desc`.

Practical rule: **grid areas are authored in map modules and prototypes under version control, not
with `dig` / `desc` in-game.** That suits this project's commit discipline, but it is a habit
change, and `spawn` is destructive rather than additive.

A node whose prototype is falsy is a *virtual* node — `spawn()` returns early and no room is built.

### 14.3 Map-to-map transitions, and the `taget_map_xyz` typo

Grid-to-grid transitions are solved in-contrib. `MapTransitionNode` (legend symbol `T`) is never
spawned as a room; its `get_spawn_xyz()` returns `target_map_xyz`, so the exit built toward it lands
on another Z-map instead. At most one link may connect to a `T` node; a two-way crossing needs a `T`
on each map, each pointing at the *real* `#` node on the other map — not at the other `T`.

⚠️ The base class `TransitionMapNode` (`xymap_legend.py:485`) misspells its own class attribute as
`taget_map_xyz`, while `get_spawn_xyz()` reads `self.target_map_xyz`. The class actually registered
in the default legend, `MapTransitionNode` (`:1184`), defines the name correctly, so ordinary use of
`T` is fine. **Subclass `MapTransitionNode`, never `TransitionMapNode` directly** — via the base
class the intended `MapParserError` never fires and you get a bare `AttributeError` instead.

Grid-to-wilderness has **no** contrib support: the wilderness is not a Z-map. That transition is
project code at designated trailhead rooms, in both directions.

### 14.4 Wilderness — rooms are recycled shells

`WildernessScript` holds the whole system on three Attributes: `db.rooms` (`(x, y)` → room),
`db.itemcoordinates` (object → `(x, y)`), and `db.unused_rooms`. Coordinates are 2D `(x, y)`, a
separate namespace from XYZGrid's `(x, y, z)`; several named wildernesses may coexist.

Movement does not move the character between rooms — it re-points a room at new coordinates.
`WildernessScript.move_obj()` assigns `obj.location` directly (`= None`, then `= room`), so **no
move hooks fire from the assignment itself** — the same failure family as the Barter `finish()` bug
in §7.5. The saving grace is that `WildernessExit.at_traverse()` calls `at_pre_move(None)` and
`at_post_move(None)` explicitly, so guards on those hooks do run — but with `None` as the
destination, so any guard that inspects where the mover is going gets nothing.

`_destroy_room()` returns a room to `unused_rooms` once no account remains in it. With the default
`preserve_items=False`, leftover objects get `location = None` but **keep their `itemcoordinates`
entry**, so they reappear when someone next stands on that coordinate. `preserve_items=True`
instead blocks recycling while any object is present. Dropped items and corpses therefore do
persist by coordinate — that part works.

### 14.5 ⚠️ What recycling does *not* reset

`WildernessRoom.set_active_coordinates()` reassigns the room's `contents` and rewrites the exits'
traverse/view locks. It does **not** touch Tags or Attributes on the room object.

Everything ExtendedRoom stores lives in exactly those two places: `room_states` are Tags
(`tags.batch_add`, category `room_state`), and `desc_*` seasonal descriptions and details are
Attributes. On a recycled shell they leak across coordinates. Set `on_fire` at `(5, 5)`, walk away,
let the room recycle — and the next occupant of that same shell at `(99, 99)` is still on fire.

**Rule for the wilderness: per-place state is coordinate-keyed data held by the map provider or the
script. Never a Tag or an Attribute on the room.** The same rule is what rules out scattering
resource nodes as objects (§14.6).

### 14.6 Wilderness performance is O(n) per step

`WildernessScript.get_objs_at_coordinates()` iterates the entire `itemcoordinates` dict — its own
docstring calls this a *"naive iteration through every object inside the wilderness"* — and it is called
from `set_active_coordinates()`, i.e. whenever a room is activated for a coordinate it was not
already showing.

For a lone traveller that is **every step**: the room behind them is recycled, the coordinate ahead
has no room, so a room is claimed and re-pointed. The cost of one step therefore scales with the
total object count of the whole wilderness, multiplied by concurrent movers. `itemcoordinates` is
also a single pickled Attribute on a single Script — one write hotspot for every object entering or
leaving.

Consequence for Stage 6: **resources in the wilderness should be coordinate-keyed data in the map
provider, materialised into an object only when a player actually harvests.** Objects-per-node does
not scale to the resource density this project wants.

### 14.7 Composing both with ExtendedRoom

Both `XYZRoom` and `WildernessRoom` inherit `DefaultRoom`, not `ExtendedRoom`, so neither brings
this project's weather, seasonal descriptions or room states along. The two sides cost very
different amounts to fix.

**Grid side — composes cleanly.** The hooks do not collide: `XYZRoom` overrides `return_appearance`
and `get_display_name`; `ExtendedRoom` overrides `get_display_desc` and does **not** touch
`return_appearance`. `XYZRoom.return_appearance()` opens with
`room_desc = super().return_appearance(looker, **kwargs)`, so under MRO
`PWGridRoom → XYZRoom → Room(ExtendedRoom) → DefaultRoom` the call reaches `DefaultRoom`'s version,
which calls `self.get_display_desc()` — resolving to ExtendedRoom's. Seasonal descriptions and the
minimap both work. Lock the MRO with a test rather than trusting it to stay accidental.

**Wilderness side — behaviour composes, storage does not.** `WildernessRoom.get_display_desc()` is
the *same* hook as ExtendedRoom's; it returns `ndb.active_desc` when set and otherwise falls through
to `super()`. So simply never setting `active_desc` lets ExtendedRoom answer. But per §14.5 the
underlying storage is unusable on a shared shell, so the behaviour has to be re-implemented in
memory — biome from the map provider by coordinate, season from `world/gametime_utils.py` — rather
than via `desc_*` Attributes. Writing Attributes per step would also defeat the contrib's entire
`ndb`-based no-DB-write-on-move design.

### 14.8 Two things XYZGrid gives away free

`XYZRoom.return_appearance()` renders an in-game ASCII minimap: `map_display`, `map_mode`
(`'nodes'` or `'scan'`), `map_visual_range` (default 2), `map_character_symbol`. Each is a class
attribute overridable per room and further overridable per-call via kwargs and per-map via
`xymap.options`. The map is emitted as a **separate `msg()` tagged `type='xymap'`**, which makes it
straightforward to route into its own client pane later.

Pathfinding across a map is also built in — `InterruptMapNode` (`I`) marks a node the auto-stepper
stops at, `InterruptMapLink` (`i`) the same for a link.

*(Rev 48: neither is free of cost — the map is sent before every description (§14.11), and the
pathfinder keeps a matrix that grows with the square of the map's rooms (§14.10).)*

### 14.9 The wilderness contrib against Stage 5's hooks

Read 2026-12-16 at `v6.1.0` against the project at `c7ce1cc`. §14.4 said the wilderness's move fires
no hook from the assignment and calls `at_pre_move(None)` and `at_post_move(None)` by hand. What
that meets since Stage 5:

- **The step is a `"move"`, not a `"traverse"`.** `WildernessExit.at_traverse` passes no `move_type`
  (`wilderness.py:710`, `:724`), so the hooks see the default. Every refusal in
  `Character.at_pre_move` and `Creature.at_pre_move` asks `move_type == "traverse"` — the collapsed
  body, the body on the ground, the free exchange for leaving under attack — and none runs. The
  fatigue of an overloaded step is not charged either.
- **No hook on the room.** `move_obj` assigns `obj.location` twice (`:332`, `:360`). The setter
  (`objects/models.py:307`) updates the two contents caches and calls nothing, so the room's
  `at_object_receive` and `at_object_leave` do not run whatever class `room_typeclass` names.
- **A room is kept only for an account.** `_destroy_room` returns early for an object with
  `has_account` (`:428`), or for any object when `preserve_items` is set. A logged-out character and
  a creature alone get `location = None` and stay in `itemcoordinates` until someone stands there.
- **The lines are the contrib's own.** `"{} leaves to {}"` and `"{} arrives from {}"`, formatted
  with the mover's `key` and the coordinate tuples (`:713`, `:720`).
- **`ndb` follows the shell too.** §14.5 named Tags and Attributes; anything kept on the room's
  `ndb` is likewise not cleared when the shell is re-pointed.

The map provider names both classes (`room_typeclass`, `exit_typeclass`, `:735–736`), so each has a
place to be mended.

### 14.10 XYZGrid measured

2026-12-16, a bare `evennia --init` game on 6.1.0 (Python 3.13.18, Django 6.0.11, SciPy 1.17.0),
SQLite, two cores, no server running; square maps with every room linked to four neighbours, built
through `XYZGrid.add_maps`, `reload` and `spawn`. **A model, not the game:** no project hook ran.

| Rooms | Exits | First spawn | Spawn again, unchanged | Database | Parse | Matrix on disk |
|---|---|---|---|---|---|---|
| 100 | 360 | 10.5 s | 3.1 s | 0.5 MB | — | — |
| 625 | 2,400 | 81 s | 27 s | 3.4 MB | 2.4 s | 4.7 MB |
| 2,500 | 9,800 | 499 s | 238 s | 13.9 MB | 9.8 s | 75 MB |
| 4,900 | — | — | — | — | 21.8 s | 288 MB |

- **A step is flat:** 2.1–2.7 ms for a `DefaultCharacter` through an `XYZExit`, at every size.
  `XYZRoom.objects.get_xyz` took 1.0, 1.7 and 4.4 ms.
- **The pathfinding matrix is dense and quadratic.** `calculate_path_matrix` builds
  `zeros((nnodes, nnodes))` (`xymap.py:632`) and keeps Dijkstra's distances and routes for every
  pair, pickled beside the game's cache. Peak memory at 4,900 rooms was 875 MB.
- **Loading the grid parses every map and loads its matrix** (`xyzgrid.py:172–174`), about 4 ms a
  room; the script's `reload` docstring places it at a server reload. When exactly, and whether it
  holds the reactor, was not measured.
- **`spawn` is slow and not cheap to repeat:** an unchanged map costs about half its first spawn,
  since every node is updated from its prototype again (§14.2).
- **XYZGrid needs SciPy** (`pip install evennia[extra]`); the project's `requirements.txt` pins
  `evennia==6.1.0` without the extra.

Not measured: 10,000 rooms, a spawn of 4,900, PostgreSQL, a running server.

### 14.11 The project's look, and the room's name, on a grid room

- **The look reaches the map.** `world/room_text.room_look` sends the description by
  `char.at_look(room, …)` (`world/room_text.py:199`), which calls the room's `return_appearance`.
  With `XYZRoom` first in the MRO that is `xyzroom.py:395`, which sends the map itself, as
  `looker.msg(text=(map_display, {"type": "xymap"}), options=None)` (`:516`) — so the map arrives
  *before* the description `room_look` sends on return. `map_display` is `True` by default (`:278`);
  a map's `options` turn it off.
- **`room_look` takes a grid room for a project room** when the class inherits `Room`
  (`world/room_text.py:196`, `inherits_from(room, settings.BASE_ROOM_TYPECLASS)`).
- **`XYZRoom.get_display_name` does not call `super()`** (`:376`): a Builder sees
  `name[#id(x,y,z)]`, anyone else the bare name. A `get_display_name` further down the MRO is never
  reached.
- **The class.** §14.7's `PWGridRoom` is `GridRoom(XYZRoom, Room)` (World Grid Design XG7), set by
  `XYZROOM_PROTOTYPE_OVERRIDE` (`xyzgrid/prototypes.py:21`), which extends the `xyz_room` parent.

### 14.12 XYZGrid's second spawn, its commands and its installation

Read at `v6.1.0` and tried on a bare game, 2026-12-16 (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` §3, §4). A model, not the game.

- **A second spawn writes and changes; it does not take away.** A node that exists is updated with
  `batch_update_objects_with_prototype(..., exact=False)` (`xymap_legend.py:346`). Tried: a key, an
  attribute or a tag changed by hand is written back; an attribute changed or a tag added in the
  prototype is written; an attribute or a tag the prototype does not name is left; an object in the
  room and a hand-made exit are left. **A tag or an attribute taken out of the prototype stays on
  the room.** A room taken off the map is deleted (`xymap.py:688`) and what lay in it goes to its
  `home` (`objects/objects.py:1348`).
- **`spawn` needs Limbo.** On a database that has never been started it fails with
  `settings.DEFAULT_HOME (= '#2') does not exist`. It also asks *Do you want to continue? [Y]/N?* on
  standard input (`launchcmd.py:294`).
- **⚠️ A lookup by coordinate sees only imported subclasses.** `XYZRoom.objects.get_xyz` and
  `filter_xyz` filter on the typeclass paths of `XYZRoom` and of its subclasses *that the process has
  imported* (`xyzroom.py:60`; `typeclasses/managers.py:787`, `:816`). In a process that had not
  imported the game's subclass, a room that was there raised `DoesNotExist`. Look up through the
  subclass's own manager.
- **The commands.** `XYZGridCmdSet` (`commands.py:495`) adds `CmdXYZTeleport` (`:28`) and `CmdXYZOpen`
  (`:113`), which keep the default commands' keys and locks and so replace them; `CmdMap` (`:445`,
  `cmd:perm(Builders)`); and `CmdGoto` (`:177`, key `goto`, alias `path`, `cmd:all()`), which walks a
  step every two seconds (`:201`) by `execute_cmd` of the exit's name — an ordinary traverse.
- **The path matrix is built at every load** (`xyzgrid.py:174`, in `reload`), read from a pickle
  under `server/.cache` when the map string is unchanged (`xymap.py:600`). Leaving `goto` out saves
  none of it.
- **The exit has an override too:** `XYZEXIT_PROTOTYPE_OVERRIDE` updates the parent `xyz_exit`
  (`xyzgrid/prototypes.py`). `XYZExit` (`xyzroom.py:521`) defines no hook.
- **SciPy:** Evennia's `extra` pins `scipy==1.17.0` among thirteen packages (the wheel's `METADATA`).

### 14.13 XYZGrid in the game: what the foundation found

Read at `v6.1.0` while the first map was built, walked and deployed (`docs/PolishedWorld_World_Grid_Foundation_Decomposition.md` XG-T3–XG-T8, 2026-12-16 → 2026-12-17); merged at `alpha-20261217`.

- **A room's own prototype replaces the wildcard.** `xymap.py:521` takes the coordinate's prototype
  *instead of* `("*", "*")`, so each room names the wildcard as its `prototype_parent`. Flattening
  merges `attrs` key by key and moves `desc` into them (`spawner.py` `_inherit_attrs`), and searches
  for a parent named by key (`xyz_room`) without `no_db` (`spawner.py:245`), so a test that flattens a
  map reads the database.
- **The grid passes a dict, never a module path.** `XYMap` given a module path raises in 6.1.0
  (`xymap.py:363`, `.get` on a string); the grid reads `XYMAP_DATA` and passes a dict (`xyzgrid.py:125`,
  `:172`).
- **A map added as a dict cannot embed a `prototype_parent`.** The grid's Attribute gives a
  `_SaverDict` back, and `validate_prototype` takes an embedded parent only when it is a `dict`
  (`prototypes.py:913`), so it searches for it by key and finds none. A map added from a module is
  read from the module again at every load (`xyzgrid.py:160`, the `module_path` that
  `maps_from_module` writes) and is not caught — and a module already added needs no second `add`
  when it changes.
- **⚠️ A dict or a list in a map's prototype reaches the room empty.** `value_to_obj`
  (`prototypes.py:1235`) rebuilds what is not a plain `dict` or `list` from its type, with nothing in
  it, and the grid's Attribute gives a `_SaverDict` or `_SaverList` back. World Grid Design OQ-XG12.
  *(Rev 51, 2026-12-17: only on a map **added as a dict**. A map added from its module is read from
  the module again at every load (the bullet above), so the spawner gets the module's plain dicts
  and lists, and they reach the room whole, at a second spawn too — `tests/test_grid_creatures.py`;
  OQ-XG12 closed.)*
- **A Builder saw the dbref twice:** `The Stile[#8(1,0,alpha_north)](#8)`. The contrib puts it in the
  name (`xyzroom.py:392`) and the room template adds `get_extra_display_name_info` after it
  (`objects.py:1673`, `:1913`); `GridRoom.get_extra_display_name_info` returns nothing.
- **`teleport` finds a room through `XYZRoom.objects`** (`commands.py:84`), §14.12's family query: a
  server that had not imported the game's subclass answered *Found no target XYZRoom* for a room that
  was there. The project imports `typeclasses.gridrooms` at every start
  (`server/conf/at_server_startstop.py`).
- **The path matrix is written under `server/.cache/`** when a map is loaded and its matrix is not
  there (`settings_default.py:202`, `xymap.py:254`). The project ignores the folder, and its tests point
  `xymap._CACHE_DIR` at a temporary one.
- **A spawn leaves an exit the map did not make.** `spawn_links` finds a node's exits by their
  coordinate tags (`xymap_legend.py:382`, `:391`), which `create_object` does not write, so the seed's
  two exits at the join stand through every spawn.
- **Home.** The spawner gives an object whose prototype names no `home` `settings.DEFAULT_HOME`
  (`spawner.py:968`). A deleted room's `clear_contents` moves what stands in it to its `home`, and an
  object whose home is that room to `DEFAULT_HOME` (`objects.py:1369`), and tells a character so —
  which needs its account, so a test deletes the grid before `EvenniaTest` takes the account away.
- **A spawn never takes a tag away.** It applies a prototype with `exact=False`: a prototype without
  `tags` is passed over for them, and an attribute no prototype names is left (`implicit_keep`). What a
  map stops stating stays on the room until the seed's grid pass takes it (World Grid Foundation XGD2).
- **When the grid is loaded** (World Grid Design OQ-XG9). Not at a reload or a start: `XYZGrid.reload`
  says *This is done on a server reload* (`xyzgrid.py:138`), and nothing calls it there. The grid is
  loaded the first time something in the server asks for it, through the `grid` property (`:44`) or
  `get_xyzgrid` (`:304`) — the first `look` in a grid room (`XYZRoom.return_appearance` fetches the map
  before it asks whether to draw it, `xyzroom.py:451`, so a minimap that is off does not spare it), the
  seed, `teleport` or `map`. It runs in the reactor: 53 ms, and 106 ms with a matrix built, for
  `alpha_north` and a 25 × 25 test map.
- **⚠️ A spawn from the shell beside a running server leaves the server's memory as it was.** The
  server shows a changed description as before, and keeps a deleted room for whoever stands in it —
  they can look and walk out of it — while the database has moved them home. The launcher advises a
  reload (`launchcmd.py:339`); the project stops the server for a spawn (Alpha Runbook §7, Rev 27).
- **The launcher's answers:** `init` → *The grid is initalized as the Script 'XYZGrid'(#4)*; `add` →
  *Loaded and linked 1 map(s).* and *Added (or readded) 1 XYMaps to grid.*; `list` draws each map with
  its size and node count; `spawn` asks *Do you want to continue? [Y]/N?* (`launchcmd.py:330`).

### 14.14 What a grid map costs, and a border crossed anywhere

Read at `v6.1.0` and tried in a bare game at Stage 6's fourth sub-step (World Grid Design Rev 12, XG5, XG10 and Appendix A, which holds the trial's module).

- **A map costs by its rooms, not its extent.** The matrix is `nnodes × nnodes` (`xymap.py:632`); `spawn_nodes` and `spawn_links` walk `node_index_map` (`:683`, `:692`, `:720`); the grid parses each map and builds its matrix at its load (`xyzgrid.py:172–174`). The extent costs the parse's loop over characters, where an empty one is a `continue` (`xymap.py:453`), and `display_map`, a list of spaces (`:509`).
- **`MapTransitionNode` names one target.** `target_map_xyz` is a class attribute (`xymap_legend.py:1178`), a legend key is one character (`xymap.py:341`), and `build_links` raises when a second link reaches the node (`xymap_legend.py:503`). A border crossed at every room would need a class and a symbol for each crossing.
- **A subclass can find its target.** The exit toward a node is built to its `get_spawn_xyz` (`:487`). A subclass that reads `self.xymap.options` — a map's `options` may hold keys of the project's beside the contrib's (`xymap.py:359`; the room reads only its `map_*` keys, `xyzroom.py:453`) — and returns the neighbour's coordinate serves every crossing with one symbol. Overriding `build_links` to call `MapNode.build_links` alone lets two or three rooms on a stepped border step into one edge node; each reaches the same room, so nothing is ambiguous.
- **Every map's rooms before any map's exits.** `XYZGrid.spawn` builds the nodes of every map, then the links of every map (`xyzgrid.py:269`, `:274`), so an exit into another map finds its room whichever map comes first.
- **A map's origin is the least of its rooms and its edge nodes.** An edge node lies outside its cell, and a map's coordinates start at 0; the trial's first run stopped on an edge node at −1.
- **The pathfinder does not cross a transition** (`xymap_legend.py:462`), so `goto` and `path` stop at a map's edge.

### 14.15 A spawned grid room's description: two defaults (Rev 55)

Read at `v6.1.0` and tried on the project's `GridRoom`, in the test database, on 2026-12-18 (Biome Fragments Decomposition §4, whose Appendix A holds the trial's two files).

- **The typeclass's hook runs before the prototype is applied.** A node with no room creates one (`xymap_legend.py:327`), and the create runs `at_first_save` and so `at_object_creation` (`evennia/objects/objects.py:1939`); only then is the node's prototype laid on the room (`xymap_legend.py:346`, `exact=False`). The project's `Room.at_object_creation` writes *You see nothing special.* when there is no `desc` (`typeclasses/rooms.py:374–375`), so every new grid room holds that text for a moment.
- **The contrib's parent prototype states a description of its own.** `xyz_room` holds `"desc": "An empty room."` (`xyzgrid/prototypes.py:35`). A room whose prototype states no `desc` therefore ends with *An empty room.*, not with the project's default, and a `desc` removed by hand is written back at the next spawn.
- **An empty `desc` is kept.** A prototype that states `"desc": ""` leaves the Attribute empty, at a first and at a second spawn; one that states the attribute as `None` leaves `None`.
- **Extended Room's fallback answers only when there is no `desc` Attribute** (`extended_room.py:417`, `attributes.get("desc", self.fallback_desc)`). An empty `desc` is shown as nothing, not as *You see nothing special.*

| The prototype states | `db.desc` after a spawn | Shown |
|---|---|---|
| no `desc` | `'An empty room.'` | `An empty room.` |
| `"desc": ""` | `''` | nothing |
| `desc` as an attribute holding `None` | `None` | nothing |
| `"desc": "Oaks."` | `'Oaks.'` | `Oaks.` |

**For the project:** code that asks whether a grid room has words of its own asks whether its `desc` is empty, and a map that wants a room to have none states the empty string (Biome Fragments Decomposition BFD3). **Not tried:** `evennia xyzgrid spawn` as its own process against a game's database.

---

### 14.16 A direction with no exit, and a map spawned without its neighbour (Rev 56)

Read at `v6.1.0` and tried in the project's test database on 2026-12-18, before the large surfaces were cut into tasks (`docs/PolishedWorld_Large_Surfaces_Decomposition.md` §4, Appendices C and E).

**A command named as an exit is.** An exit's command set has priority 101 (`objects/objects.py:3536`), and two commands are the same command to a merge when a key or an alias of one is a key or an alias of the other (`commands/command.py:249–264`). So a character's command keyed `north` with the alias `n` gives way to a room's exit `north`, by either word, and answers where the room has no such exit — which is how a direction with no exit can say something other than *Command 'north' is not available*. **But one command keyed `north` with `south`, `east` and `west` as its aliases is replaced whole by a room's single exit `north`,** and `west` in that room is then no command at all. A direction that is to answer where there is no exit is a command of its own.

**`spawn` for one map needs that map's neighbours.** `evennia xyzgrid spawn "(*,*,<map>)"` spawns one map (`launchcmd.py:294`, `xyzgrid.py:239`). A map with transition nodes toward a map whose rooms are not spawned raised `DoesNotExist` when its links were spawned, after its rooms were made, and left them with no exits. Spawned again once the neighbour stood, it was whole, and the neighbour's own exits across the border had come at the neighbour's spawn. A spawn makes the rooms of every map it is given before the exits of any (`xyzgrid.py:269–277`), so a spawn with no coordinate has every neighbour's rooms to link to.

| Step, on two maps of 405 and 436 rooms with 23 transition nodes each | Time, in the sandbox | Rooms, exits, exits across the border |
|---|---|---|
| Both at once, first | 134.5 s | 841, 3,226, 58 |
| Both at once, unchanged | 47.7 s | the same |
| The first alone, its neighbour not spawned | 14.8 s | 405, 0, 0 — raised |
| The second alone | 61.9 s | 841, 1,671, 29 |
| The first alone, again | 53.1 s | 841, 3,226, 58 |
| The second alone, unchanged | 21.0 s | the same |

The rooms were the project's `GridRoom` and the exits its `GridExit`; the two maps' add and load, parse and matrix together, took 0.7 s, and a step across the border with the project's hooks on 14 ms.

**For the project:** maps that border each other are added and spawned together, with no coordinate; a single map is spawned alone only when its neighbours stand (Large Surfaces LSD16). **Not tried:** the alpha's box; `evennia xyzgrid spawn` as its own process against a game's database.

---

## 15. EvMenu (`evennia.utils.evmenu`)

*(Verified against the pinned `v6.1.0`, `evennia/utils/evmenu.py`, 2026-10-29. First used by character creation — `world/chargen_menu.py`, `world/chargen.py`; its decomposition's B11–B18 are the decisions this section explains.)*

### 15.1 The node contract

- A node is `def node(caller, raw_string, **kwargs)` returning `(text, options)`; `text` may be `(text, helptext)`. Fewer parameters also work: `_safe_call` reads the signature with `getfullargspec` (`:776`) and passes what fits.
- `options` is a list of dicts (`key`, `desc`, `goto`). The key `_default` catches any input no other key matched, and its goto receives `raw_string` with its case intact — only the matching is lowercased.
- `goto` is a node name or a callable `(caller, raw_string, **kwargs)` returning `"node"` or `("node", kwargs)`. Returning `None` re-runs the current node; raising `EvMenuGotoAbortMessage(text)` stays and shows `text` (`:345`, `:1134`).
- **A node that returns no options closes the menu** after it is shown (`:999`), and `cmd_on_exit` runs. A refusal node without options therefore ends the menu.
- `_safe_call` catches only `EvMenuError` (`:804`); any other exception in a node propagates.
- **Every public function in the menu module is a node.** `_parse_menudata` takes each `isfunction` whose name does not start with `_` (`:745`) — functions *imported* into the module included. Prefix helpers with `_`, and import modules rather than functions.

### 15.2 The cmdset is the gate — and it shadows `py`

`EvMenuCmdSet` is `Replace` at priority 1 (`:453–461`), added with `persistent=persistent` (`:702`). It holds one command, `CmdEvMenuNode`, whose alias is the no-match command (`:372`), so every line the player types goes to `menu.parse_input()`. The character's own commands — `inventory`, `quit`, and `py` for a builder inside the menu — are shadowed while it is up, **and so is the account's cmdset**: session, account and puppet cmdsets are merged in one pool (§17.2). The escape runs from another character (Testing Ref §7).

`parse_input` (`:1096`) tries, in order: an option key → `look`/`l` if `auto_look` → `help`/`h` if `auto_help` → `quit`/`q`/`exit` if `auto_quit` → `_default` → a no-match line. `auto_look`, `auto_help` and `auto_quit` all default to `True` (`:497–499`). With `auto_quit=False`, `quit` falls through to `_default`; `look` and `help` stay with the menu.

### 15.3 Persistent menus: what is saved, what a second menu destroys, how a reload comes back

- `persistent=True` saves `_menutree_saved = (MenuClass, (menudata,), calldict)` when the menu starts (`:687`) and `_menutree_saved_startnode = (nodename, (raw_string, kwargs))` at every goto (`:930`). Goto kwargs survive a reload; `caller.ndb._evmenu` does not — keep menu state in kwargs.
- `close_menu()` (`:1002`) removes the cmdset, deletes `ndb._evmenu`, removes both saved attributes, then runs `cmd_on_exit(caller, menu)`.
- ⚠️ **A new `EvMenu` on a caller that has `ndb._evmenu` closes the old one first** (`:659–663`): its saved attributes are deleted and its `cmd_on_exit` runs. "Start the menu again" on reconnect throws the player's progress away. To resume, read `_menutree_saved*`, drop the reference (`del caller.ndb._evmenu`) so `__init__` finds nothing to close, and construct `MenuClass(caller, *saved[1], **saved[2])` with `startnode`/`startnode_input` taken from the saved tuple — what the contrib's own `_restore` does (`world/chargen.py::start_or_resume_chargen`).
- `_restore` is nested inside `CmdEvMenuNode.func` (`:400`) and cannot be called from outside; resuming code mirrors it.
- ⚠️ **After `@reload` the restore is lazy and eats a line.** Nothing rebuilds the menu at reload (`at_post_puppet` does not run, §11.32). The persistent cmdset is back, `ndb` is empty; the first line the player sends reaches `func`, which finds no menu, calls `_restore` and **returns without `parse_input`** (`:423–426`). The menu reappears at its saved node and that line is lost.
- Restoring replays the saved kwargs exactly — including a stale one-off message carried in them.
- `menu._session` is set at construction (`:612`) and again on every command (`:448`); after a reconnect it names the old session until the next command.


## 16. Accounts, registration, moderation and logs (launch minimum)

*(Verified against the pinned `v6.1.0`, 2026-11-01 – 11-04, and live on the work dev DB in launch minimum L4.1; re-read for this section on 2026-11-04. Filed by the launch-minimum close-out, `docs/PolishedWorld_Launch_Minimum_Decomposition.md` Rev 3. The staff lines that use these findings are `docs/PolishedWorld_Alpha_Runbook.md` §1–§2.)*

### 16.1 Registration has three doors, and the setting closes two

`NEW_ACCOUNT_REGISTRATION_ENABLED` (`settings_default.py:40`, `True` as shipped) is read by Evennia's telnet `create` (`commands/default/unloggedin.py:178`) and by the menu_login contrib (`contrib/base_systems/menu_login/menu_login.py:93`). The website's `AccountCreateView` (`web/website/views/accounts.py:33`, `form_valid` `:43`) never reads it: the template hides the form (`general_context.py:72` sets `REGISTER_ENABLED`), but a POST to `auth/register` (`web/website/urls.py:20`) still creates an account.

- **Which door is live depends on `CMDSET_UNLOGGEDIN`.** The project's is the menu_login contrib, whose cmdset installs no telnet `create`; at its prompt any text is a username, and a new one with the setting off gets *Registration is currently disabled.* — so `help alpha` typed there gets the same answer.
- **The route cannot simply be removed.** `website/registration/login.html:41` (and `_menu.html:95`) reverse `{% url 'register' %}` without a guard, so dropping the name breaks the login page; and the root `evennia/web/urls.py:28` includes `evennia.web.website.urls`, which a game's `web/urls.py` appends after its own patterns by default — a route filtered out of the game's include is served by Evennia's.
- **The project's answer:** route `auth/register` first, under the same path and name, to a subclass that answers 404 while the setting is off (`web/website/views/accounts.py` `GatedAccountCreateView`). One setting closes every door, and `tests/test_registration_closed.py` notices if an upgrade reopens one.

### 16.2 `Account.create`, not `create_account`

`evennia.utils.create.create_account` (`utils/create.py:240`) is the raw manager call: no username or password validation, no default channels, no character. `DefaultAccount.create(username=, password=, permissions=…)` (`accounts/accounts.py:999`, a classmethod) is what the website and `create` use, and returns `(account, errors)`:

- it validates the username and the password and returns `(None, [messages])` on a weak password (the validators' texts — too short, too common, entirely numeric);
- it joins the new account to `DEFAULT_CHANNELS` (Public);
- with `AUTO_CREATE_CHARACTER_WITH_ACCOUNT = True` (`settings_default.py:802`) it creates the character at once — before any login it stands as a statue in Limbo in this project.

Permissions default to Player; pass `permissions=["Admin"]` for staff.

### 16.3 `ban` keeps the space before the colon

`CmdBan` splits name and reason with `self.args.rsplit(":", 1)` and lower-cases the name, but never strips it (`commands/default/admin.py:200–204`). `ban tester : smoke` stores `'tester '`. At login `is_banned` compares the stored name to the stripped, lower-cased username (`accounts/accounts.py:659`), so the ban **never matches**. The `bans` table does not show the trailing space; only the confirmation prompt does (*Are you sure you want to Name-ban 'tester ' [Y]/N?*). `boot` (`args.split(":", 1)` with a strip) and `@accounts/delete` (`system.py:485`, the same) are not affected. **Rule: `<name>:<reason>`, no space before the colon.**

### 16.4 `ban` does not disconnect, and refused logins count

Nothing in `CmdBan` touches a session: a ban only refuses the **next** login (`accounts.py:737–747` in `authenticate`, `:1065` in `create`). Staff boot after banning. Each refused login of a banned name or address calls `LOGIN_THROTTLE.update(ip, …)` (`accounts.py:747`), so it counts toward `LOGIN_THROTTLE_LIMIT` (5 per 5 minutes per IP, `settings_default.py:840–841`) like a wrong password — a protocol run from one address can lock itself out. `ban/ip` with a subnet that covers your own address refuses your next login, not your current one.

`@accounts` is locked `cmd:perm(listaccounts) or perm(Admin)` (`commands/default/system.py:466`), but `/delete` checks `Developer` inside the command (`:477`): an Admin sees the command and is refused at *You are not allowed to delete accounts.* `account.delete()` (`:523`) leaves the account's character behind; staff find and destroy it separately.

### 16.5 ⚠️ `channel/boot` and `channel/ban` crash

`CmdChannel.boot_user` (`commands/default/comms.py:610`) collects the target's channel nicks with `target.nicks.get(category="channel", return_tuple=True)` and reads `nick.value[3]` on each (`:632`); the values returned are tuples, so the comprehension raises before the account is disconnected from anything. `ban_user` (`:647`) calls `boot_user` first (`:663`) and crashes the same way. Found live in L4.1 with `channel/boot Public = tester:smoke` against `tester`, an account `Account.create` had joined to Public; the same lines stand on Evennia's `main` (read 2026-11-04). The project moderates at account level instead (`boot`, `ban`); BACKLOG *Channel boot/ban crash upstream* owns the rest.

### 16.6 The connection screen is any public string in its module

Both the menu login (`menu_login.py:100–104`) and the default unloggedin look (`unloggedin.py:289–293`) call a `connection_screen()` callable if the module has one, and otherwise `utils.random_string_from_module(CONNECTION_SCREEN_MODULE)` (`utils/utils.py:1572`) — a random choice among the module's globals that are strings, do not start with `_` and are not modules (`variable_from_module`, `:1531–1534`, through `string_from_module`, `:1543`). **Every public string global is a screen.** A string imported into the screen module for use inside it (the project's `CONNECTION_LINE`) must be imported under a leading underscore, or it becomes a second screen shown on some connects.

### 16.7 `log_file` rotates and runs on a thread

`evennia.utils.logger.log_file` (`utils/logger.py:557`) writes through `deferToThread` (`:585`) on a handle cached by `_open_log_file` (`:516`), which rotates at `CHANNEL_LOG_ROTATE_SIZE` (1 MB, `settings_default.py:198`; at least 1000 bytes, `logger.py:534`) through `EvenniaLogFile` (`:439`), whose `rotate` copies the last `CHANNEL_LOG_NUM_TAIL_LINES` (20, `settings_default.py:195`) into the new file. Right for a channel log a human scrolls; wrong for an event log a reader counts — lines are duplicated across a rotation and can arrive out of order. The activity log (`world/activity_log.py`) appends synchronously with `open(path, "a")` instead.

### 16.8 Smaller findings from the same sessions

- **A deleted object's dbref reads `"#None"`** (`typeclasses/models.py:479–483`, `"#%s" % self.id`): read keys and dbrefs before `delete()` if a record needs them.
- **`get` runs `move_to` first and `at_get` after** (`commands/default/general.py:472–475`; the containers contrib's get, `containers.py:209–224`): an `at_post_move` hook runs before `at_get`. *(Rev 44: and the contrib's room line names the container once, for the taker, §30.)*
- **The clothing contrib's `get_worn_clothes` is a module function** (`contrib/game_systems/clothing/clothing.py:174`), not a character method: `hasattr(character, "get_worn_clothes")` is always false.
- **`ServerConfig.objects.conf(key, value)`** (`server/manager.py:21`) is a small persistent key-value store (pickled values) that survives reloads and needs no Script: L3.3 keeps its scroll ledger there, and `server_bans` lives there too.
- **Evennia 6.1.0 requires Python ≥ 3.12** (`pyproject.toml`, `requires-python`).

### 16.9 A password changed from the shell while the server runs *(Launch Minimum L6.3, 2026-12-20)*

`evennia changepassword <name>` is Django's command, run by the launcher in a process of its own: it writes a new hash and answers *Password changed successfully for user '<name>(account N)'*. In the sandbox (`v6.1.0`, a fresh database, the account logged in once) the running server went on taking the old password and refusing the new one, before and after an `evennia reload`, and the database held the old hash when read afterwards — so the account the server had loaded was saved back over the change. Which save did it was not traced. What holds: a password on a running instance is changed inside the server, on the object `search_account` returns — `set_password(p)`, `save()`, then `check_password(p)` as the receipt (Alpha Runbook §1). `set_password` (`accounts/accounts.py`) logs *Password successfully changed for …* without the password and validates nothing; `validate_password(password, account=…)` does, and returns `(valid, error)`. `userpassword` (Admin) shows the new password in clear to staff and player alike (runbook §1).

### 16.10 The Game Index client *(Launch Minimum L6.3, 2026-12-20)*

`GAME_INDEX_ENABLED` is read when the server's service starts (`server/service.py:176`), so `evennia reload` starts the client; it reports 10 s after and then every 30 minutes (`server/game_index_client/service.py:15, 17`), by POST to `http://evennia-game-index.appspot.com/api/v1/game/check_in` (`client.py:24–25`), and logs *Successfully sent game details to Evennia Game Index.* (`client.py:59`). Beside `GAME_INDEX_LISTING` it sends the connected and total account counts, the Evennia, Python and Django versions and `platform.platform()` (`client.py:85–117`). `game_status`, `short_description` and `listing_contact` are required — a `KeyError` otherwise — and a literal `\n` in `long_description` becomes a line break. Evennia's documentation says `listing_contact` is not shown publicly, so a listing that tells strangers how to ask for an account says it in its description (runbook §11). The index is read at `games.evennia.com`, which shows the connected count.

## 17. In-game reports and the cmdset merge (`ingame_reports`)

*(Verified against the pinned `v6.1.0` — `contrib/base_systems/ingame_reports/reports.py` and `menu.py`, `commands/cmdhandler.py`, `commands/command.py`, `utils/containers.py` — 2026-11-04, and live on the work dev DB 2026-11-05. Filed by the `ingame_reports` close-out, BACKLOG Rev 65; the project's code is `commands/report_commands.py`, the protocol Testing Ref §19, the staff lines runbook §2.)*

### 17.1 The contrib's shape

- One global script per type, key `<type>_reports` (`bug`, `idea`, `player`), created on first use by `_get_report_hub` (`reports.py:57`). It is not in `settings.GLOBAL_SCRIPTS`; `GLOBAL_SCRIPTS.get` falls back to `ScriptDB.objects.filter(db_key__iexact=key, db_obj__isnull=True).first()` (`utils/containers.py:237`), so a duplicate hub never raises — and never shows up either. Creation runs inside one command's `func` on the reactor thread, so two players cannot race it.
- Each report is a `Msg` from the account to the hub (and the target, if any), tagged `report`, with the command's `report_locks` as its lock: upstream `read:pperm(Developer)` for bugs (`:249`), `read:pperm(Builder)` for ideas (`:282`), the base `read:pperm(Admin)` for player reports (`:141`). `manage` is `cmd:pperm(Admin)` (`:94`).
- ⚠️ **The staff menu filters by read lock** (`menu.py:57`), silently: an Admin account opens `manage bugs` under upstream's locks and sees an empty list. A superuser passes every lock and cannot show it.
- **`manage reports` is the `players` type** (`reports.py:117`); bugs and ideas are `manage bugs` and `manage ideas`. Leaving `players` out of `INGAME_REPORT_TYPES` leaves the command's own key answering *'players' is not a valid report category.*
- **`report <player>` searches accounts.** `CmdReport.account_caller = True` (`:265`) makes `caller` the Account, so `target_search` (`:185`) is `Account.search`. `bug <thing> =` searches from the caller as-is: the character in play, the account OOC.
- The menu prints senders with `str()` (`menu.py:145`, *tester(account 4)*), every tag including `report` (`:146`), and targets through `get_display_name(caller)` (`:148`), which is a game's own override. The list is cached in `caller.ndb._evmenu` when first shown (`:41`). `CmdManageReports.func` lacks a `return` after *You cannot manage that.* (`reports.py:126`); harmless, since the hub is created on demand.

### 17.2 One merge pool: why the AccountCmdSet does not reach a menu

`generate_cmdset_providers` (`cmdhandler.py:281`) collects the session, the account and the puppet, and `get_and_merge_cmdsets` puts every cmdset of all three into **one list** (`:415`), groups it by priority and merges from lowest to highest (`:468`). The AccountCmdSet is priority −10; an EvMenu's cmdset is Replace at priority 1 (§15.2). So while a menu is open on the character, **every account command is replaced**, OOC commands included.

To reach into menus, a cmdset needs a priority above the menu's and mergetype `Union`, which adds its commands and removes nothing. It has to sit on the cmdset stack **as its own cmdset**: a cmdset `add`ed inside another cmdset's `at_cmdset_creation` is flattened into the outer one and takes its priority (`commands/cmdset.py:557–565`). The project's `ReportsCmdSet` is priority 2, Union, on the account's stack. Seen in a probe: with upstream's `ReportsCmdSet` (priority 0) on the account and chargen open, the merged set held one command, the menu's; with the project's, `bug` filed and the menu still answered `str 12`.

### 17.3 Smaller findings

- **A command subclass without a docstring inherits its parent's.** The command metaclass copies the first parent docstring when `cls.__doc__ is None` (`commands/command.py:99–102`), so `help` survives a subclass that only changes a lock.
- **`at_post_login` does not run on `evennia reload`.** A cmdset added there reaches a connected player at their next login; a cmdset added `persistent=True` is reloaded from `cmdset_storage` after that. Add it lazily with `if not account.cmdset.has(CmdSetClass)` (`has` compares `.path`, which the cmdset metaclass sets on the class) and no account needs a backfill.
- **`from evennia import CmdSet` is `None` until `evennia._init()`** (`evennia/__init__.py:61`). A typeclass module that imports a contrib doing so at module level can see `None`; import inside the hook, or import `CmdSet` from `evennia.commands.cmdset`.
## 18. Website templates and the menu (dev board)

*(Verified against `v6.1.0` (`e5265b7`) on 2026-11-05: in the sandbox on Django 6.0.10 and live on the work machine. Code: `web/templates/website/_menu.html`, `web/templates/website/board.html`.)*

- **The menu is an include, not a block.** `website/base.html` pulls in `{% include "website/_menu.html" %}` (`base.html:36`). An included template renders on its own, so a page that extends `base.html` cannot override `navbar_left` or `navbar_right` (`_menu.html:26`, `:49`). The blocks `base.html` itself offers a page are `header_ext`, `titleblock`, `body`, `sidebar`, `content` and `footer`.
- **The game's templates come first.** `TEMPLATES["DIRS"]` lists `GAME_DIR/web/templates` (and its `website`, `webclient` subfolders) before `EVENNIA_DIR/web/templates` (`settings_default.py:1060–1066`), so `web/templates/website/_menu.html` in the game replaces Evennia's.
- **Extend, don't copy.** A game template may `{% extends "website/_menu.html" %}`, the same name: Django skips the template doing the extending and finds the next one in `DIRS`, Evennia's. The override is a block with `{{ block.super }}` plus the new link. `_menu.html`'s own comment says to copy the file into `web/website`; that path is stale, and a copy drifts from Evennia's menu at the next upgrade. `{% extends %}` must be the first tag, so a `{% comment %}` goes after it.
- **What the menu shows depends on the visitor.** *Admin* appears for `user.is_staff` (`_menu.html:40`): a protocol run in a staff browser does not see what a visitor sees.
- **Styling is Bootstrap 4.6** (`base.html:16`): `card`, `list-group` and `col-md-*` are available to a page without adding CSS.

## 19. The PolishedWorld webclient

*(Verified against `v6.1.0` (`e5265b7`) during the webclient epic, 2026-11-06 → 2026-11-11, and merged to `main` as `399e306` (PR #27, tagged `alpha-20261111`). The decisions and the task history are `docs/PolishedWorld_Webclient_Decomposition.md`; this section is what stays true of the code. Code: `web/templates/webclient/base.html`, `web/templates/webclient/webclient.html`, `web/static/polishedworld/`, `world/client_state.py`, `world/room_text.py`, `server/conf/inputfuncs.py`.)*

### 19.1 The page and its script order

The project's `web/templates/webclient/base.html` **replaces** Evennia's (it does not extend it): the upstream file loads jQuery, Bootstrap, GoldenLayout, favico.js and popper from third-party hosts, partly outside its blocks, so `{% extends %}` could not remove them. Everything is served from the game's own host; `tests/test_webclient_template.py` fails on any `src` or `href` that starts with `http` or `//`, comments included. jQuery is vendored at 3.7.1 (`web/static/polishedworld/vendor/`); Evennia's `webclient/css/webclient.css` is still linked, first, for its `color-NNN` classes, and the project stylesheet `polishedworld/css/webclient.css` after it, so the project's rules win by source order without `!important`.

Plugins run in `<script>` order and the first `true` wins (the anchors table below, *plugin order*). The order, pinned by `TestScriptOrder`:

1. `webclient/js/evennia.js`, `webclient/js/webclient_gui.js` (Evennia's core);
2. `polishedworld/js/pw_state.js` — claims the four state domains before `default_out` can print them;
3. `polishedworld/js/pw_text.js` — decides whether a `room_contents` line reaches the text area, and claims Enter on a link inside `#messagewindow`;
4. `polishedworld/js/pw_tabs.js` — claims nothing; adds a tab class to `kwargs.cls` and passes the line on;
5. `webclient/js/plugins/history.js`, `default_in.js`, `default_out.js` (Evennia's; `default_out` stays the last catch-all).

Then, with `defer` and in this order, the scripts that are **not** plugins: `layout.js` (the drawers below the breakpoint), `pw_gauge.js` (the bar rule both gauge renderers read), and the renderers `pw_char.js`, `pw_survival.js`, `pw_world.js`, `pw_room.js` and `pw_inventory.js`, each registering with `pw_state.on`. Deferred scripts run in document order and before jQuery's `ready`, where `Evennia.init` opens the socket, so every renderer is registered before the first frame can arrive.

**The websocket URL.** The page sets `wsurl` from `{{ websocket_url }}` when the setting is given and otherwise builds `"ws://" + hostname + ":" + websocket_port` (`base.html`, the websocket globals). Evennia's default is `WEBSOCKET_CLIENT_URL = None` (`settings_default.py:118–123`: "If given it must be on the form `ws[s]://hostname[:port]`"). Served over https, the built `ws://` URL is mixed content and the browser refuses it, so an instance behind a TLS proxy sets `WEBSOCKET_CLIENT_URL = "wss://…"` in `secret_settings.py` (alpha runbook §7). *(Rev 52, 2026-12-18: the value may carry a path. The page uses it as written (`web/templates/webclient/base.html:73–74`), and the script appends only `?` and the session's query (`web/static/webclient/js/evennia.js:231`), so `wss://polishedworld.online/ws` works behind a proxy that strips `/ws` — Caddy's `handle_path /ws*` (Alpha Runbook §7, run in L6.1). `settings_default.py:120`'s *must be on the form "ws[s]://hostname[:port]"* is narrower than the code.)*

**Static files.** The game's `web/static` wins over Evennia's, and the browser is served from `STATIC_ROOT` (`server/.static`), which only the launcher fills (anchors: *static and templates*, *collectstatic*): a changed or new script reaches the browser after the shell's `evennia reload`, not the in-game `reload`.

### 19.2 Keys, history, scrolling, colour

- **Every keydown goes to `default_in`** unless an earlier plugin claims it (anchors: *key claims*). Enter on any focused element sends `#inputfield`'s text and prevents the browser's own action; every other key except Tab and the modifiers moves focus to the command line. A control the project adds therefore stops Enter and Space at itself and never prevents them, so the browser still turns them into a click (`layout.js`, the room-lists toggle, the tabs). `pw_text.onKeydown` claims plain Enter on an `<a>` inside `#messagewindow` and prevents nothing, so the link activates. `pw_tabs.js` stops and prevents ArrowLeft/ArrowRight, Home and End on a tab, and leaves any key with Alt, Ctrl, Meta or Shift alone.
- **Command history is Shift+↑ / Shift+↓**, not the bare arrows (`plugins/history.js:54, :57` check `event.shiftKey`). `history` must load before `default_in`, which claims every key.
- **`default_out` scrolls the grandparent** of `#messagewindow` (`default_out.js:15–16`, `mwin.parent().parent()`). In the project's markup that is `<main>` (`#main > #main-sub > #messagewindow`), so `<main>` is the scroll container and `#messagewindow` must not scroll; `pw_tabs.js` scrolls `<main>` to the newest line on a tab switch.
- **Text lines carry no class of their own** (anchors: *message class*): the project styles `#messagewindow > div` (with `white-space: pre-wrap`, so the banner and EvTables keep their columns), and `pw_tabs.js` sets `kwargs.cls` to `pw-tab-channels`, `pw-tab-talk` or `<client class> pw-tab-every` before `default_out` reads it. A tab is a filter on the one log (`data-pw-tab` on `#messagewindow`); a line hidden by it is `display: none`.
- **Colour.** The server's ANSI-to-HTML output uses Evennia's `color-NNN` classes. The project stylesheet keeps Evennia's values except the dark variants (`|X |R |G |Y |B |M |C`) and bright blue (`|b`), each tinted toward white just far enough to reach 4.5:1 on the text area. Links lose to Evennia's `a:link, a:visited { color: inherit; }` unless the selector names the element (anchors: *link colour*).
- **One live region.** `#messagewindow` is `role="log"`, `aria-live="polite"`; a panel is never a live region (`TestMessageLog`).

### 19.3 The four state domains

**Wire.** `obj.msg(<domain>=((snapshot,), {}))` arrives as `[domain, [snapshot], {"options": {}}]`: the snapshot rides in `args[0]` because the server adds `options` to every message's kwargs (anchors: *OOB kwargs*). The domains are `char`, `survival`, `world`, `room` (`world/client_state.py` `DOMAINS`; `pw_state.js` carries the same list and a test compares them). Every name in a snapshot is plain text (`strip_ansi(strip_mxp(...))`), written in the browser with `textContent` only; a test fails any renderer that names `innerHTML`, `outerHTML`, `insertAdjacentHTML` or `document.write`.

**Payloads** (`world/client_state.py`; a gauge is `{"current": int, "max": int, "desc": str}`, or `null` when the trait is missing):

| Domain | Shape | Read from |
| --- | --- | --- |
| `char` | `{"name", "health": gauge, "encumbrance": {"carried", "limit", "band"}, "inventory": {"carried": [str], "worn": [str]}}` | `status` (health's label is `health_desc()`, not `trait.desc()`), `inventory` (encumbrance read once, band computed from those reads); `inventory_lists` splits on `db.worn` and groups with `room_text.numbered_names` |
| `survival` | `{"hunger": gauge, "thirst": gauge, "fatigue": gauge}` | each trait's own `desc()` (each `descs` key is an inclusive upper bound, anchors *trait descs*) |
| `world` | `{"game_seconds", "time_factor", "server_ms", "weather": str, "calendar": {"units", "month_names", "seasons", "times_of_day"}}` | `gametime_utils`, `settings.TIME_FACTOR`, the global weather script; the calendar tables let the browser advance and name the time itself |
| `room` | `{"name", "indoor": bool, "exits": [{"name", "key"}], "characters": [{"name", "pose"}], "things": [str]}` *(Rev 36; `[str]`, look's lines, until Names NM-T17)* | `room_text.room_lists` for this viewer; each character through `room_text.character_parts` — the name as look writes it without the pose, and the pose, `""` when it is the contrib's *is here.* (`name + " " + pose` is look's line whenever a pose shows); statues of logged-out characters last in `things`; no location gives the empty shape |

**Pull.** `server/conf/inputfuncs.py` `pw_state(session)` sends all four to the asking session only (a second session on the same puppet gets nothing). The client never asks on connect: `at_post_puppet` already pushes all four on every puppet, a page reload included (anchors: *puppet hook*, *login order*).

**`pw_state` in the browser** (`pw_state.js`, the global `pw_state`):

- `pw_state.on(domain, fn)` registers a renderer, called as `fn(snapshot, previous)`; several per domain; one registered late is called at once with the latest snapshot (`previous` null). An unknown domain or a non-function throws `TypeError`.
- `pw_state.latest(domain)` returns the last snapshot or `null` (the inner name `getLatest` is not exported — a console receipt reads the exported object).
- `pw_state.DOMAINS` is a copy of the list.
- A snapshot equal (same JSON) to the last one is claimed but not rendered; a connection close forgets the comparison, not the snapshots. The four names are always claimed, a malformed frame included (logged), and a renderer that throws is logged and skipped, so nothing of the project's ever reaches `default_out`'s *Error or Unhandled event* (anchors: *unhandled OOB*).

### 19.4 Where the server pushes

`push(obj, *domains, session=None)` builds and sends each domain on its own and never raises: an exception in `at_post_move` makes `move_to` log and return False after the move has happened (`objects/objects.py:1331`), and the player is told a completed move failed. Commands, the survival tick, chargen's end and the weather change call `push` (or `push_online`) after their last write. Hooks that run inside a `move_to` or a `delete()` use the deferred forms, because `at_object_leave` runs before `location` is set (anchors: *move hooks*):

- `push_soon(obj, *domains)` — `push` on the next reactor turn (`delay(0, ...)`), each domain at most once per character until it is sent (pending keys in `ndb.client_state_pending`), and nothing for an object deleted in between;
- `push_room_soon(room)` — the same for a room's fan-out, coalesced per room; `push_room(room)` sends each awake character in the room its own `room` snapshot (names depend on the looker);
- `push_after_removal(location)` — for `at_object_delete`, which has no leave hook (anchors: *delete*): the first character up the location chain gets `char`, a room gets its fan-out;
- `push_online(*domains)` — every puppeted character once (the weather change).

The sites, pinned by function in `tests/test_client_state.py::TestPushCensus` (which also lists every `.location =` in production code and every write to a panel's trait): `CmdEat.func`, `CmdDrink.func`, the `pw_state` inputfunc; `Character.at_post_puppet`, `.at_post_unpuppet`, `.update_health_max`, `.apply_health_damage`, `.at_character_death`, `.at_post_move`, `.at_object_leave`, `.at_object_receive`, `_rest_tick`; `ObjectParent.at_object_delete`; `Room.at_object_receive`, `.at_object_leave`; chargen's `node_done`; `world.arrival.arrive` (two `push_room_soon`, after its hookless move — §21, Rev 34); the survival ticker's `_deplete_character`; `broadcast_weather_change`; and, after placements by assignment, which run no hook (anchors: *assignment moves*), `_complete_craft`, `CreatureSpawnScript._spawn_one` and `PWTradeHandler._finish_and_clear`. **Worn state** pushes from `ClothingWithBuffs.wear` and `.remove` (`push_soon`, `char`), the only two methods that write `db.worn` (anchors: *worn state*); a `wear <garment> = <style>` restyle, `cover` and `uncover` change nothing the panel shows. *(Rev 36: since Names the short description is live (§22), so what is worn changes what the room panel shows: `wear` and `remove` also forget the wearer's memo and `push_room_soon` the wearer's room, and the project's `cover` and `uncover` (`commands/names_commands.py`) do the same when a worn garment's covering changed (`_layers_changed`). Names adds `recog` and `forget` (`push`, the reader's `room` only), `introduce` (`_remember`, one `push` per hearer whose recog it wrote), and `pose` and `pose reset` (`push_room`). A gauge crossing that changes the description's state pushes nothing; the panel catches up at the room's next push. Names NM-T17.)* Skill writes push nothing: no panel shows skills (W7.2 cut to BACKLOG).

A test that exercises a deferred push needs the fake reactor installed **before** `EvenniaTest.setUp` (Testing Ref §22.2, `ReactorMixin`).

### 19.5 The room look and `room_contents`

`world/room_text.room_look(char, room)` sends a look at the room you stand in as two text messages: the description as `type: "look"`, then the exits, characters and things as `type: "room_contents"`, the second only when there is at least one entry. Joined with a newline the two are exactly the old single message, because `format_appearance` collapses newline runs and strips the ends (anchors: *the look message*). Three callers: the `look` command with no argument (`commands/world_commands.py` `CmdRoomLook`), `Character.at_post_move` and `Character.at_post_puppet`, which no longer pass up to `DefaultCharacter`'s hooks (the puppet hook copies its *You become* and *has entered the game* lines). Looking at anything else is one message, lists included.

`room_text.room_lists(room, viewer)` is the one place the lists are chosen: the Room's `get_display_characters`/`get_display_things` format them for look, and `client_state.room_snapshot` sends them as data. `room_text.numbered_names(objs, viewer)` is the one grouping — by display name, numbered as `get_display_things` does ("two stones"), sorted — read by the room's things and by the inventory panel's lists. (`inventory`'s own table groups by name *and* description, so two cloaks in different condition are one row in the panel and two in the text.)

`room_contents` is the project's only own text `type` (anchors: *type census*). `pw_text.js` hides it from the text area only while the location panel is shown (the stylesheet's breakpoint, `matchMedia("(min-width: 80rem)")`) and the player has not ticked *room lists in text* (`localStorage` `pw.roomListsInText`, `"true"`/`"false"`; anything else is off). Every other client, and the webclient below the breakpoint, shows both messages.

### 19.6 Anchors (Evennia `v6.1.0`)

Copied from the webclient decomposition's §3 (Rev 16) when the epic closed. *Rev N* marks, task names and *§3* inside a row refer to the decomposition; *anchors: X* in the subsections above names a row of this table.

| Anchor | Where | What it establishes |
| --- | --- | --- |
| wire format | `server/portal/webclient.py` (`v1.evennia.com` negotiated, `:195, :203`); `wire_formats/evennia_v1.py:103, :118–131` | `msg(name=(args, kwargs))` reaches the browser as `[name, args, kwargs]`; the name `options` is never sent; `options` is popped from text kwargs, every other kwarg (e.g. `type`) is kept. |
| emitter | `web/static/webclient/js/evennia.js:181–201` | `emitter.on(name, f)` replaces the listener for `name`; unknown names fall to `default`. |
| plugin dispatch | `webclient_gui.js:135–178, 292–301` | `default` → `onDefault` → each plugin's **`onUnknownCmd(cmdname, args, kwargs)`**; returning `true` claims the message. `onText` likewise lets a plugin claim text. |
| plugin order *(Rev 3)* | `webclient_gui.js:41–51` (`ordered_plugins.push`, no sort), `:59–72, 135–178`; `plugins/default_in.js:12, 78`; `plugins/default_out.js:10–19, 43–54`; `plugins/history.js:48–86` | Plugins run in `<script>` order and the first `true` wins. `default_in.onKeydown` returns `true` for every key; `default_out` claims every text and unknown command; `history` acts only on Shift+↑/↓. So `history` loads before `default_in`, `default_out` loads last, and a project plugin that must see text or OOB loads before both. |
| key claims *(Rev 4)* | `webclient_gui.js:307` (`$(document).keydown(plugin_handler.onKeydown)`); `plugins/default_in.js:14–17, 38–46, 62–72` | `default_in` sees every keydown on the page. **Enter** on any focused element sends `#inputfield`'s text — empty when the input does not have focus — and calls `preventDefault`, so a focused button or link never activates from Enter; **every other key** except Tab and the modifiers, Space and Escape included, moves focus to `#inputfield`. Any control the project adds (W3.2's panel buttons, W5's panels, W6.1's links) must stop Enter and Space at itself — the browser still turns them into a click — as `layout.js` does. *(Rev 12)* A link inside the text area is claimed instead by `pw_text.js`'s `onKeydown`, which returns `true` for plain Enter on an `<a>` inside `#messagewindow` before `default_in` runs and prevents nothing, so the browser follows the link (W6.1 lock 3A). |
| message class *(Rev 4)* | `plugins/default_out.js:13–14`; `wire_formats/evennia_v1.py:83, 103` | `cls = kwargs == null ? 'out' : kwargs['cls']`, but the server always sends an object (`{}` at least, `options` popped), so every text line is `<div class='undefined'>` and Evennia's `.out` rule (`white-space: pre-wrap`) never applies. `parse_html` leaves runs of spaces raw (no `&nbsp;`), so without a rule of its own the browser collapses them: the banner and every EvTable lose their columns. The project styles `#messagewindow > div`, which does not depend on the class. *(Rev 13)* `pw_tabs.js` (W6.2) sets `kwargs.cls` before `default_out` reads it, since every plugin is handed the same `kwargs` object (`webclient_gui.js:135–145`): a channel, talk or client err/sys line arrives as `pw-tab-channels`, `pw-tab-talk` or `<client class> pw-tab-every`; only an untagged line is still `class='undefined'`. |
| links | `utils/text2html.py:101–102, 179–197`; `utils/ansi.py:427–439, 514–515`; `settings_default.py:238, 243` | `\|lc cmd \|lt text \|le` → `<a href="#" onclick="Evennia.msg('text',[cmd])">`; stripped to the visible text in screen-reader mode and without MXP; `MXP_ENABLED = True`, `MXP_OUTGOING_ONLY = True`. |
| OOB kwargs *(Rev 5)* | `server/sessionhandler.py:280`; `wire_formats/evennia_v1.py:118–131`; `server/portal/webclient.py:561` | Every outgoing message's kwargs gain `options` (`{}` when none), and `encode_default` sends it: `msg(survival=((), snap))` arrives as `["survival", [], {…snap, "options": {}}]`, `msg(survival=((snap,), {}))` as `["survival", [{…snap}], {"options": {}}]` (encoded in the sandbox through the real `clean_senddata`). Evennia's own docstring says to put data in the arguments. |
| inputfunc registry *(Rev 5)* | `utils/utils.py:1492` (`callables_from_module`); `server/sessionhandler.py:73`, `:873–882` | Only callables *defined* in an `INPUT_FUNC_MODULES` module register (imports do not), names starting `_` are skipped, and every other module-level function becomes something a client can call. An exception in an inputfunc is logged, not raised. |
| puppet hook *(Rev 5)* | `accounts/accounts.py:554`; `server/serversession.py:127` | `at_post_puppet` runs on every puppet — login, takeover, sharing, page reload — and only *already puppeting this object* (same session) returns before it. `evennia reload` restores the puppet in `at_sync` without the hook. |
| login order *(Rev 7)* | `accounts/accounts.py:1731–1738` (`at_post_login`) | `session.msg(logged_in={})` is sent before `puppet_object`, so by the time the client handles `logged_in` and could ask for anything, the auto-puppet's `at_post_puppet` has pushed all four domains. |
| close dispatch *(Rev 7)* | `webclient_gui.js:183–192`, `:286–322` | `onConnectionClose` reaches every plugin that has it (no claiming), then prints *The connection was closed or lost.*; plugins' `init` runs at `document.ready`, after `Evennia.init()` and every `<script>` has added its plugin. |
| auto-login *(Rev 7)* | `server/portal/webclient.py:264–279` (connect reads `webclient_authenticated_uid` from the Django session), `:323–331` (`disconnect` clears it), `:356–359` (`onClose`), `:441–449` (`websocket_close`) | A close with `CLOSE_NORMAL` or `GOING_AWAY` — a page reload, `Evennia.connection.close()` — calls `disconnect`, which clears the browser session's login, so the next connection shows the login screen. Only an abnormal close keeps it, and the next connection resumes the old session. Found by W4.3's protocol, step 4. |
| unhandled OOB *(Rev 5)* | `plugins/default_out.js:43–53` | `default_out`'s `onUnknownCmd` claims every name no earlier plugin claimed and appends `"Error or Unhandled event:<br>" + cmdname + JSON.stringify(args) + JSON.stringify(kwargs)` as HTML. `JSON.stringify` does not escape `<`, so markup in a name would be parsed — unlike text, which goes through `text2html`. Until W4.3 claims the four domains, every snapshot prints there. |
| move hooks *(Rev 6)* | `objects/objects.py:1288–1334` | `move_to` calls `source.at_object_leave` (`:1290`) *before* it sets `location` (`:1305`), and `destination.at_object_receive` (`:1322`) and `at_post_move` (`:1331`) after; a snapshot built in a leave hook still shows the object. `move_hooks=False` skips every hook, which is how death relocates. |
| creation receive *(Rev 6)* | `objects/objects.py:1974–1976` | `create_object(location=X)` calls `X.at_object_receive(obj, None)` and `obj.at_post_move(None)` in `at_first_save`, before the new object's Attributes are set — a carrier's receive hook sees the newcomer weigh 0. |
| delete *(Rev 6)* | `objects/objects.py:1538–1552` | `delete()` asks `at_object_delete()` first (returning False vetoes) and runs no leave hook, so a room or carrier hears nothing unless that hook tells it. *(Rev 44: the veto comes before the exits and the contents are touched, `:1552` before `:1577` and `:1579`, so a refused delete leaves everything as it was; the hook is not told who deletes. §30.)* |
| contrib bases *(Rev 8)* | `contrib/game_systems/containers/containers.py:41, 44`; `contrib/game_systems/clothing/clothing.py:249` | The containers contrib builds `ContribContainer` on `class_from_module(settings.BASE_OBJECT_TYPECLASS)`, so the project's `Container` inherits `ObjectParent` without naming it; `ContribClothing` is a plain `DefaultObject`, so `ClothingWithBuffs` must name it (W5.1b). A class statement's bases are not its MRO. |
| trait descs *(Rev 9)* | `contrib/rpg/traits/traits.py:1498–1524` (`CounterTrait.desc`, inherited by `GaugeTrait`, `:1527`) | Each `descs` key is an inclusive **upper** bound: `desc()` returns the first text whose `value <= bound`, and the last text above the highest key. The project's hunger descs therefore read `starving` at exactly 0, `famished` 1–20, … `full` 81–95 and above; the panel shows `trait.desc()` and needs no copy of the table (W5.2). |
| assignment moves *(Rev 6)* | `objects/models.py:307–372` (the `location` setter saves `db_location`); `contrib/game_systems/barter/barter.py:369, 371`; `contrib/game_systems/crafting/crafting.py:1098`; `typeclasses/scripts.py` (`CreatureSpawnScript._spawn_one`) | `obj.location = X` runs no hook at all. The barter swap, the crafting contrib's product placement and the project's silent creature spawn place this way; each pushes itself since W4.2b, and `TestPushCensus` lists every `.location =` in project code. |
| static and templates | `settings_default.py:1038–1041` (`STATIC_ROOT = server/.static`, `STATICFILES_DIRS` = game `web/static`); templates DIRS game-first (Evennia Ref §18) | Game files win; served from `STATIC_ROOT`. |
| collectstatic | `server/evennia_launcher.py:802–804, 866, 907, 980, 990, 1011`; `server/service.py:249` | Only the launcher collects (WC16). |
| the look message | `contrib/grid/extended_room/extended_room.py:632`; `objects/objects.py:3230–3236` (`DefaultCharacter.at_post_move`), `:2657` (`at_look(target, **kwargs)` → `return_appearance(looker, **kwargs)`), `:407–415` (`appearance_template`), `:1878–1919` | WC4's two callers, and the kwargs path into `get_display_exits/characters/things`. *(Rev 11: a third sender, `DefaultCharacter.at_post_puppet` (`objects.py:3280–3289`), which does not call its parent. `format_appearance` (`:1864–1876`) collapses runs of newlines with `compress_whitespace` (default `max_linebreaks=1`) and strips the ends, so cutting the appearance template between `{desc}` and `{exits}` and formatting each half the same way gives the old text joined by one newline; the telnet portal sends each message as a line and appends a colour reset per message (`server/portal/telnet.py` `send_text`, `sendLine`), the one byte-level difference.)* |
| command names | `commands/cmdparser.py:66, :162–165`; `commands/command.py:328` (`_noprefix_aliases`); `commands/cmdset.py:596–598` | `CMD_IGNORE_PREFIXES` (`@&/+`, `settings_default.py:437`) is stripped only in a second pass, when nothing matched the name as typed, so a project `time` never collides with `@time`. A later `CmdSet.add` of a command that shares a key or an alias replaces the earlier one, a nested cmdset's commands included. So what a typed name reaches is read in the merged cmdset, contribs included (W5.3). |
| link colour | `web/static/webclient/css/webclient.css:30–31` (`a:link, a:visited { color: inherit; }`); `utils/text2html.py:179–194` (`sub_mxp_links`) | *(Rev 11)* A class alone loses to `a:link` (specificity 0,1,1 against 0,1,0), so a project link colour names the element: `a.pw-room-exit` ties and the project stylesheet, loaded later, wins. An `|lc` link in the text area is `<a … onclick="Evennia.msg('text',[cmd],{})">`; the location panel's exit links send the same. |
| msg kwargs *(Rev 12)* | `web/static/webclient/js/evennia.js:123–137` | `Evennia.msg(cmdname, args, kwargs)` adds `kwargs.cmdid`, a running counter, whenever kwargs are given, so an `\|lc` link's `{}` leaves as `{"cmdid": n}`. A protocol that predicts an outgoing frame predicts the counter; W6.1's predicted `{}` and saw `{"cmdid":11}`. |
| idle timer *(Rev 12)* | `webclient_gui.js:310–316`; `evennia.js:123–137` (`msg`), `:279–283` (`websocket.send`) | Every three minutes the page sends `["text",["idle"],{}]` through `Evennia.msg`, which checks no connection. A browser raises `InvalidStateError` from `send()` while a socket is still connecting (not checked against the WebSocket standard here), so a tick that falls during a reconnect throws — BACKLOG *Webclient: `TypeError` on Enter while disconnected*, Rev 98. |
| jQuery focus *(Rev 12)* | jQuery 3.7.1 `dist/jquery.js:5328` (`leverageNative`), `:5388` (`saved.slice( 1 )`), `:5589, :5611` (`focus` and `blur` set up through it); jQuery 3.2.1 (no `leverageNative`); `plugins/default_in.js:38–57`; `webclient_gui.js:204–212` | Enter in the command line calls `onSend` and then `inputfield.blur()` (`default_in.js:56`: Enter toggles focus); while disconnected, `onSend` opens `confirm()` first. Under 3.7.1 that `.blur()` runs through `leverageNative`, and after the modal it raises `n.slice is not a function`; Evennia's page pins 3.2.1 (*CDN loads*), which has no such path. BACKLOG Rev 98. |
| type census *(Rev 13)* | `objects/objects.py:2914–2917, 2948, 2973, 2993` (`at_say`), `:2346, :2419` (move announcements), `:3236, :3281`; `commands/default/general.py:93, 381, 772`; `help.py:137, 141`; `building.py:2674`; `system.py:196, 215, 273, 279`; `utils/evmenu.py:1094`; `contrib/grid/extended_room/extended_room.py:632`; `contrib/game_systems/clothing/clothing.py:699`; `accounts/accounts.py:1326–1330` (`channel_msg`); `commands/default/comms.py:1436` (`page`); project `world/room_text.py:120–126` | The `type` values Evennia 6.1.0 and the project send as text kwargs: `look` (the look command, the extended room, the auto-looks; the project's three senders through `room_look`), `room_contents` (the project's only own type, WC4), `say` and `whisper` (both the speaker's and the hearers' lines), `pose`, `inventory` (the project's `CmdInventory` adds one untyped line after it), `help` (through EvMore's `text_kwargs`), `examine`, `menu`, `py_input`/`py_output`, and a move's `move_type` on its arrive/leave announcements (`move`, `traverse`, `teleport`; `get`, `drop` and `give` move `quiet`). **A channel line has no `type`:** `Account.channel_msg` sends `{"from_channel": <channel id>}`, so the stock `goldenlayout.js` routing, which reads only `type`, files channels as untagged. MudInfo, the connection log, is a channel (Admin listens), so every staff login brings a `from_channel` line. Untyped: `page` (both ends), every other project command, system messages such as `SERVER_RESTART_MSG`, and the client's own lines, which carry `cls` (`'err'`, `'sys'`, `webclient_gui.js:192, 208`) instead. |
| reload and reboot *(Rev 13)* | `server/sessionhandler.py:419` (`announce_all(SERVER_RESTART_MSG)`), `settings_default.py:324`; `server/evennia_launcher.py:944` (`reboot_evennia`); `web/static/webclient/js/evennia.js:241–247` (`websocket.onclose` → `connection_close`); `webclient_gui.js:185–193` | `evennia reload` restarts the Server only; the Portal keeps the browser's websocket, so the page never sees a close and gets *... Server restarted.* as plain, untyped text. `evennia reboot` stops Portal and Server ("an evennia stop && evennia start"), the socket closes, and `onConnectionClose` writes *The connection was closed or lost.* with `cls: 'err'`. A protocol step that needs a disconnect uses `reboot` (W6.2's step 10 first ran with `reload` and showed nothing). |
| worn state *(Rev 15)* | `contrib/game_systems/clothing/clothing.py:487` (`CmdWear` restyle), `:593`, `:632` (`CmdCover`, `CmdUncover`); project `typeclasses/clothing.py` `ClothingWithBuffs.wear`, `.remove`; `world/garment_wear.py` `_wear_one` | `db.worn` is written by the contrib's `wear()`/`remove()` and, for a garment already worn, by `CmdWear` itself (`wear <garment> = <style>` stores the style string, no method runs); `db.covered_by` is written only inside `CmdCover`/`CmdUncover`; wear on condition writes `db.condition` and does nothing more at 0 (the garment stays worn). Only `wear()` and `remove()` are methods a push can sit in. Carried-set changes all reach `Character.at_object_leave`/`at_object_receive` (the containers contrib's `CmdPut` searches only the caller, `containers.py:251`), a craft or trade push, or `ObjectParent.at_object_delete`; the one other `.location =` in the project (`typeclasses/scripts.py:208`) places a creature in a room. |


### 19.7 The visual pass: font, frames, icons and pictures

*(Webclient visual pass, 2026-11-11 → 2026-11-12, merged as `ea41a0f` (PR #28, tagged `alpha-20261112`). The decisions are `docs/PolishedWorld_Webclient_Visual_Decomposition.md`; the rules the art follows are `docs/PolishedWorld_Art_Style_Guide.md`. Code: `web/static/polishedworld/css/webclient.css`, `js/pw_world.js`, `js/pw_room.js`, `web/templates/webclient/webclient.html`.)*

- **No payload changed.** The pass reads only what §19.3's four domains already carry: the season and the period of the day are worked out in the browser from `world`'s calendar (`pw_world.js`), indoors or outdoors from `room.indoor`. Players apart from NPCs, and active conditions, were cut (BACKLOG *Webclient: players and NPCs apart, and active conditions*).
- **One heading font.** Alegreya Bold, a single `woff2` at weight 700 (`polishedworld/fonts/alegreya-bold.woff2`, beside its `OFL.txt`), loaded by `@font-face` with `font-display: swap` and asked for only at 700, so the browser never synthesises another weight. Only the title and the panel headings use it, with `Georgia, "DejaVu Serif", serif` behind it; body and game text keep their stacks. Nothing comes from another host (§19.1).
- **Art is CSS backgrounds, never `<img>`.** Every file sits in `polishedworld/ui/<family>/` — `icons/`, `frames/`, `world/`, `pictures/` — published by `art/tools/assetpipe.py clean` from `art/ui/<family>/` (style guide §10). A background is decoration by construction: a screen reader meets the word beside each icon and nothing else (WC14). Everything is drawn at ×1 with `image-rendering: pixelated`.
- **A script names the picture; the stylesheet maps the name to a file.** `pw_world.js` sets `data-icon` on the season and weather rows (`season_summer`, `weather_night_raining`; night is the period `night` only, as the server's `is_nighttime()`) and `data-banner` on `#pw-banner`; `pw_room.js` sets `data-picture` (`room_indoor`, `room_outdoor`) on `#pw-room-name`. Each writer removes its attribute when it has no name. One rule per name gives the file, so a key the script does not know sets nothing and nothing shows (visual WV4). The script's three tables (`WEATHER_KEYS`, `SEASON_KEYS`, `NIGHT_PERIODS`) are read from the file and compared with the server's by `TestWorldIcons`.
- **Frames** are 9-slice `border-image` (slice 16, `stretch`) on the panel sections, the text area, the tabs, the drawer buttons and ▶, over `border: 16px double var(--pw-copper)`, which is what shows if an image does not load. `border` is a shorthand that also resets `border-image`, so no later rule for those boxes, and no state of them, may declare a border.
- **The banner** shows only in the wide layout and only with a name (`#pw-banner[data-banner] { display: block; }` inside the 80 rem breakpoint); the header is 40 px. Below the breakpoint the header holds the drawer buttons and the location picture still shows, inside its drawer.
- **A specificity trap.** `#pw-room-name[data-picture]` (an id plus an attribute) is exactly as specific as `#pw-room [hidden]` (an id plus an attribute selector); standing later in the stylesheet it wins, so a `display` declared on it would show a hidden room name. The name's `display: flex` is declared on the class `.pw-room-name`, and a theme test keeps every `#pw-room-name` rule free of `display` (Lessons 299).
- **Evennia's `#connecting` is hidden** (`#connecting { display: none; }`). In 6.1.0 the stock stylesheet gives it `position: absolute; width: 100%; padding: .5em .9em` (`web/static/webclient/css/webclient.css:225`): 28.8 px wider than the page, which made the open drawer lose 29 px at 900 px, and 16 px high over the header, where it took the pointer. Nothing removes it after connecting. **At an Evennia upgrade, re-read the stock stylesheet** for any box with `width: 100%` plus padding or a border — in 6.1.0 `#connecting` is the only one, and the project's tests pin only the project's own rule (visual OQ-V4).

## 20. The survival loop (Stage 4.6)

*(Survival loop decomposition S1.1–S3.5, 2026-11-13 → 2026-11-14; merged as `98fa60e` (PR #29, tagged `alpha-20261114`). The decisions are `docs/PolishedWorld_Survival_Loop_Decomposition.md` (SL1–SL13); code `world/water.py`, `world/healing.py`, `world/fatigue.py`, `world/survival_ticker.py`, `typeclasses/characters.py`. Read against the pinned `v6.1.0`, 2026-11-14.)*

- **Which stops run the unpuppet hooks (OQ-S1).** `evennia stop` and `evennia reboot` shut the Server down (`SSHUTD`; `reboot` is a stop and a start, `server/evennia_launcher.py:944–981`), and shutdown runs `unpuppet_all()` for every cached account (`server/service.py:541–549`), so `at_post_unpuppet` runs for each puppet (`accounts/accounts.py:569–578`). `evennia reload` (`service.py:515–524`) and `evennia reset` (`:535–540`; the launcher's `reset`, `evennia_launcher.py:2303–2304`) keep the sessions and run no unpuppet hook. After a crash the Server's maintenance, from its second pass, runs `at_pre_unpuppet` and `at_post_unpuppet(None, reason=" (connection lost)")` for every object tagged `puppeted` with no account (`service.py:115–127`). The project stamps `db.away_since` in `at_post_unpuppet` and credits it to healing at the next puppet (SL7; `typeclasses/characters.py`, `_credit_time_away`).
- **The game clock counts runtime only.** `gametime` is built on `runtime()`, *the total runtime of the server since first start (minus downtimes)* (`utils/gametime.py:78–91`). Time the Server is down passes for nobody, so downtime heals nobody whichever stop it was.
- **`ndb` survives an unpuppet.** `unpuppet_object` only calls the hooks and moves the session (`accounts.py:569–578`); the object stays cached, and its `ndb` with it. A value meant to start fresh at the next login has to be cleared by a hook that runs there: the project's `at_post_puppet` clears `ndb.survival_tick_at` (S2.1, lock C1). A reload empties `ndb`, including the survival warnings' baseline (`ndb.survival_buckets`), so the first warning check after a reload only takes its baseline (S3.4).
- **Where each `move_type` comes from (OQ-S2).** An exit moves with `traverse` (`objects/objects.py:3734`). `teleport` comes from `@tel` (`commands/default/building.py:3948`), `@dig/teleport` (`:1133`), `home` (`commands/default/general.py:56`, locked to `perm(home)` or Builder) and a deleted room's contents going home (`objects.py:1393`). A bare `move_to` says `move`. The project's death moves with `move_hooks=False` and reaches no hook. So the collapse refuses `traverse` only, in `at_pre_move` (S3.4, lock A1), and staff teleports stay open.
- **A refused walk prints the exit's line after yours.** When `at_pre_move` returns `False`, `move_to` returns `False`, and the exit calls `at_failed_traverse` (`objects.py:3742`), whose default says *You cannot go there.* (`:3744–3760`). A refusal that has said its own line silences it: the project's `Exit.at_failed_traverse` says nothing to a collapsed body (`typeclasses/exits.py`; S3.4, lock B1). §11.31 has the same line after a hook that raises.
- **A gauge's `current` clamps on write, silently.** The setter stores `_enforce_boundaries(value)` (`contrib/rpg/traits/traits.py:1684–1687`), so a write past `max` stores `max` and raises nothing. A test of "not past max" reads what the writer returns, not the trait: `world/healing.py`'s `accrue()` caps the points at the room below max and returns them (S2.1, SL-M17). With §3.6's rounding on read, a gauge with an int base moves only by whole points (BACKLOG *A `rate` multiplier below ×1.5 is lost to the gauges' rounding*).
- **`search_object` tries an exact match first.** `_searcher(…, exact=True)` runs before the fuzzy pass, which runs only when nothing matched (`objects/manager.py:471`, `:489–492`). So `drink water` meets the spring's alias `water` before it can prefix-match `waterskin` (S1.1).
- **An `AttributeProperty` cannot be read off its class.** Its `__get__` calls `_get_and_cache_default(instance)` (`typeclasses/attributes.py:279–284`), which needs an instance. A default that another module must know (a draught's 15) is written out as a constant and pinned to an instance by a test: `world/water.py` `DRAUGHT` against a fresh `Drink`'s `restore_amount` (S1.1, lock B1).
- **The project's game seconds are whole.** `world/gametime_utils.get_absolute_gametime()` truncates Evennia's float to `int`, so two survival ticks 600 real seconds apart are 2399 or 2400 game seconds apart, not always 2400. A protocol fills a counter with a margin (the interval − 1, − 60), not with a unit test's exact offset (S2.1).

## 21. Where a new character stands, and what `home` is (arrival)

*(Arrival decomposition AV-T1–AV-T3, 2026-11-14; merged as `185a47a` (PR #30, tagged `alpha-20261114-2`). The decisions are `docs/PolishedWorld_Arrival_Decomposition.md` (AV1–AV8); code `world/arrival.py`, called from `world/chargen_menu.py::node_done`. Verified against `v6.1.0`, read from the wheel.)*

- **`START_LOCATION` and `DEFAULT_HOME` are both `"#2"`, Limbo** (`settings_default.py:623`, `:625`), and the project sets neither. `DefaultAccount.create_character` puts the character at `START_LOCATION` unless a `location` is passed (`accounts/accounts.py:961–962`), so a character born through `Account.create` stands in Limbo as a statue until its first login, and its `home` is Limbo. Limbo's text is Evennia's stock welcome (`server/initial_setup.py:29`, `:115`). The project leaves both settings alone and moves a character once it is made (AV1): pointing `START_LOCATION` at the temple would stand every unmade character there as a statue.
- **A hookless `move_to` skips the rooms' hooks too.** With `move_hooks=True` the order is `at_pre_move`, the source's `at_pre_object_leave`, the destination's `at_pre_object_receive`, the source's `at_object_leave`, the move, the destination's `at_object_receive`, `at_post_move` (`objects/objects.py:1220–1230`). `move_hooks=False` runs none of them. The project's `Room.at_object_leave` and `.at_object_receive` push every other viewer's room list (§19.4), so a hookless move of a character pushes both rooms itself: `at_character_death` (`typeclasses/characters.py:1495–1503`) and `arrive()` each call `client_state.push_room_soon` for the room left and the room entered. `quiet=True` only silences the two announce hooks.
- **`obj.home = room` saves.** `home` is the idmapper's wrapper on the foreign key `db_home`; its setter assigns and calls `save(update_fields=["db_home"])`, and also accepts a `#dbref` string (`utils/idmapper/models.py:151–177`). A fresh read (`refresh_from_db()`) sees it (`tests/test_arrival.py::test_home_survives_a_fresh_read`).
- **Respawn reads `home` last.** `Character._get_respawn_location()`: the character's `db.respawn_location`, then `settings.DEFAULT_RESPAWN_DBREF`, then `home`, then the current location (`typeclasses/characters.py:1333–1351`). With `home` set to the temple at arrival, the setting is an override, not a requirement (AV3; runbook §7). `home` is also where Evennia's `home` command goes and where `delete()` sends an object's contents.
- **The arrival room is found by seed tag at runtime.** `world.seeding.find_seeded(seed_data.ARRIVAL_ROOM)`; on a duplicated tag `find_seeded` warns and uses the first match, it never raises (`world/seeding.py:96–102`). A database without the seed — every unit-test database — finds nothing, and `arrive()` logs one `arrival:` warning and leaves the character where it is (AV6).
- **The closing `look` is the first room text.** The chargen menu is built with `cmd_on_exit="look"` (`world/chargen.py`); `close_menu` runs it after the menu's last node (§15.3), so the newcomer reads the closing line and then the temple — once, because the move ran no `at_post_move`.

## 22. Names: `rpg/rpsystem` on the character

*(Combat Decomposition, slice NM, NM-T1–NM-T17, 2026-11-15 → 2026-11-16; merged as `c4ac47a` (PR #31, tagged `alpha-20261116`). The decisions are `docs/PolishedWorld_Combat_Decomposition.md` §3 (NM1–NM15) and §10 (OQ-NM9); the design is `docs/system_designs/PolishedWorld_Names_Design.md`. Code `typeclasses/characters.py`, `commands/names_commands.py`, `world/names.py`, `world/sdesc.py`, `world/room_text.py`. Verified against `v6.1.0`, read from the wheel.)*

- **The contrib's command set arrives at creation.** `ContribRPCharacter.at_object_creation` adds `RPSystemCmdSet` to every new character, persistently (`contrib/rpg/rpsystem/rpsystem.py:1565`), and that set carries `sdesc` and `mask`. Leaving the commands out of `CharacterCmdSet` is not enough: the project's `at_object_creation` removes the set after `super()`, and a removed set stays removed after `cmdset.update(init_mode=True)` (NM3; OQ-NM2). `emote`, `say` and `pose` are added one at a time, subclassed.
- **Only `Character` takes the contrib.** `ContribRPCharacter(DefaultCharacter, ContribRPObject)` (`:1500`), so `Character(ObjectParent, ClothedCharacter, ContribRPCharacter)` keeps `DefaultCharacter` before `ContribRPObject`; rooms and items keep their keys (UP16).
- **The search matches the start of any word.** `parse_sdescs_and_recogs` builds `\b(word).*` per word (`:437`, `:460`), so `get strap` finds a *leather strap*, and `get leather` beside it is a multimatch. The project's `Character.get_search_result` keeps only the exact key or alias matches when there are any — for a character, what the searcher sees, never its key (NM10). A query the contrib's parser cannot read finds nothing for a player: `fiber-1` is one word to it, so the game's multimatch is `N-name` (`SEARCH_MULTIMATCH_REGEX`, `server/conf/settings.py`; §11.6). **A Builder falls back to the key** only when no description matched (`:1339`, `:1346`), so a Builder's search can still find a stranger by key.
- **A description falls back to the key.** Without `_sdesc` the handler reads `self.obj.key` (`:690`); every character made before the contrib needed a placeholder (`backfill_names`, NM8). The contrib's own default is *A normal person*, capital A (`:1567`). In the project the handler is `world/sdesc.py::LiveSdescHandler`: `get()` composes from the facts behind a one-second memo, falls back to the stored text when the character has no facts or the composer raises, and `forget()` drops the memo after a write the eye would see.
- **`$You()` capitalises the first character, and nothing else.** Its last branch is `name[:1].upper() + name[1:]` for a receiver who is not the caller (`utils/funcparser.py`, `funcparser_callable_you`), so a name that starts with a colour code (`|b…`) is not capitalised. The contrib paints a description `|b` and a recog `|m` (`rpsystem.py:1651`, `:1670`); the project paints neither (NM11). `$You()` cannot be swapped by a setting: `msg_contents` builds its parser from `ACTOR_STANCE_CALLABLES` at import (`objects/objects.py:51`).
- **`msg_contents` resolves each `mapping` entry per receiver.** For every receiver it formats `{key: obj.get_display_name(looker=receiver)}` for each entry (`objects/objects.py:1163`), and `$You()` reads once more, so a `say` to a room of fifteen made 28 reads of the speaker's description in the sandbox's measure — the reason for the memo (OQ-NM9 (5)). `obj.msg_contents` messages `obj`'s *contents*, so a room line goes through `location.msg_contents`.
- **`"neutral"` is *it*.** Evennia's pronoun table gives `"neutral"` the pronoun *it* (`utils/verb_conjugation/pronouns.py:84`). The project's `Character.gender` is `"male"`, `"female"` or `"plural"` (singular *they*), never `"neutral"` (OQ-NM9 (7), NM-T15b).
- **`$conj()` never reads `gender`; `$pconj()` does.** `$conj()` is the verb after a name: it conjugates without the `plural` flag (`funcparser.py:1383`), so `$pron(you) $conj(stand)` reads *they stands*. `$pconj()` (`:1429`, registered as `"pconj"`, `:1701`) is the verb after a pronoun, and reads the actor's gender.
- **The contrib's parser leaves the number of a numbered reference behind.** With `/2-tall` the reference's `head` is cut two characters after the `/` (`rpsystem.py:426–431`), so the room read *nods to /2a tall man.*; the project's `parse_emote` removes the leftover `/N` (NM-T7, lock 1 C). The same lines are on Evennia's `main` at `98b9df2`. The contrib's `pose` calls the parser without catching `EmoteError` (`:1107`), so a bad reference was a traceback until the project's subclass caught it.
- **A pose with a reference stores text.** The contrib maps each reference to `sdesc.get()` when the pose is set (`:1107–1111`), so a live description goes stale inside a pose.
- **`EvenniaCommandTest.call` gives every command `self.account`,** a Developer, whatever the caller (`utils/test_resources.py:432`); a test of a player's account command swaps it for the call (Testing Ref §25).


## 23. The `py` command and `py/edit` (`evennia/commands/default/system.py`)

*(Verified at `v6.1.0` for the skill-check forms' protocol, 2026-11-16; Skill-Check Forms decomposition §3 and §4.4. How a protocol uses it is Testing Ref §26.3.)*

- **How a line runs.** `_run_code_snippet` compiles the line in `eval` mode and, if that fails, in `exec` mode (`system.py:228–231`), then evaluates it with empty globals and `self`, `me`, `here`, `evennia` and `ev` as locals (`:286–293`). A compound statement such as `with` therefore runs when it is the line's only statement; its body may be simple statements joined by `;` after the colon. *(Rev 40: measured at CE-T8 on Python 3.13.18 with empty globals: `[x + k for x in a]` sees `k`, `list(x + k for x in a)` and `(lambda y: y + k)(1)` raise `NameError`, and `(lambda y: y + 1)(k)` works — so a lambda takes the line's names as arguments. The Creatures decomposition's CE-T7 *Shipped* line, which says a comprehension fails too, holds only before Python 3.12.)*
- **`py/edit` saves by running.** `CmdPy.func` opens an `EvEditor` with `savefunc=_py_code` and `codefunc=_py_code` (`:396–408`), and `_py_code` executes the buffer (`:153–164`); `save_buffer` always saves when a `codefunc` is set (`evennia/utils/eveditor.py:1039–1043`). So `:w`, `:wq` and `:!` all run the buffer.
- **`:q` on a changed buffer asks, and any answer but *no* saves** — here, runs the buffer again: `CmdSaveYesNo` treats only `no` or `n` as no (`eveditor.py:195`). `:q!` leaves without saving (`:510–512`).
- **While the editor is open its command set is on the caller.** A line sent with `self.execute_cmd(...)` from inside an executed buffer is taken as input to the editor and appended to the buffer; it never runs as a command (run, the decomposition's §4.4).

## 24. Persistent alarms — `delay(..., persistent=True)` and the TaskHandler

*(Wounds decomposition, slice WN, WN-T9 and WN-T10, 2026-11-23 → 2026-11-24; merged as `c3df740` (PR #34, tagged `alpha-20261124`). Read in Evennia 6.1.0; the users are `world/wounds.py`'s two alarms, `_wake_due` and `_clock_due`.)*

- **`delay(timedelay, callback, *args, persistent=True)`** (`evennia/utils/utils.py:1145`) hands the task to `TASK_HANDLER.add` (`evennia/scripts/taskhandler.py:358`), which saves the callback, its arguments and the time it is due to the database. **An argument that cannot be serialised is dropped with a log line, and the task still runs** without it — pass a module-level function and plain values (a typeclassed object, numbers, strings), never a closure or an `ndb` marker (§11.27, point 1).
- **At the start** the server calls `TASK_HANDLER.load()` and `create_delays()` (`evennia/server/service.py:664–665`); `create_delays` (`taskhandler.py:617–627`) schedules each task after `max(0, time left)`, so **an alarm that fell due while the server was down fires at once**. A real-time clock therefore runs on through a stop (Alpha Runbook §7, *A longer stop of the server*; Combat Design OQ-WN4).
- **The shape the wounds use:** the deadline is stored in `db` (`wound_clocks`, `wound_unconscious`) and is the truth; the alarm carries the deadline it was set for and, when it fires, reads `db` again and does nothing if the deadline is gone or not the same — so a stop, a death or a later deadline needs no handle on the task. If it fires early (`left > 0`) it sets itself again for what is left.
- **Two alarms due at the same instant fire in either order,** and with lazy evaluation every reader of the stored time is a waker as well (`wounds.unconscious`, asked by the refusal, the move check, `exits.py` and `timed_actions.start`). WN-T10 knocked a body out until its clock's deadline, and the in-game check heard it wake before it died; the fix sits in the reader — no waking while a clock is due — so the alarm order, and a command typed in between, cannot matter (Wounds Decomposition WN-T10, the fix; Testing Ref §27.2).
- **In a test** `world.wounds.delay` is patched and the alarm functions are called by hand: the reactor's order is not tested, so a test of a race fires the alarms in both orders.
- *(Rev 42: deadlines are stored in the server's runtime since Healing HL-T1, a clock stands still while the server is down, and the alarm set again while a treatment holds it is persistent — §28.)*

## 25. What Gear read

*(Gear decomposition, slice GR, GR-T1–GR-T14, 2026-11-24 → 2026-11-25; merged as `e6c9e2b` (PR #36, tagged `alpha-20261125`). Read in Evennia 6.1.0; three points run again as a probe in the sandbox at GR-T15b, said where. How a protocol uses them is Testing Ref §29.3.)*

- **An item is found by its prototype tag, never its name.** The spawner tags every object it makes with its `prototype_key` in the category `PROTOTYPE_TAG_CATEGORY`, `"from_prototype"` (`evennia/prototypes/spawner.py:146`; it reads the tag back at `:312` and finds objects by it at `:676`). `world/gear.py` keys its rows by that tag (GR16), so a renamed key keeps its rules and a renamed prototype orphans every item made from it (Gear §13, 7).
- **`swap_typeclass` never touches an Attribute that exists** (`evennia/typeclasses/models.py:594`). With `run_start_hooks="all"`, the default, it calls `at_first_save` (`:673`), which runs `init_evennia_properties` (`evennia/objects/objects.py:1929`, `:1941`), and that saves an `AttributeProperty(autocreate=True)` at once; with `None` the Attribute is saved only when it is first read. Probe (GR-T15b), `Object` → `typeclasses.weapons.Weapon`: a stored `condition` of 60 stays 60 with either; on an object with none, `attributes.get("condition")` is 100 at once with `"all"`, and `None` until `obj.condition` is read with `None`. So `migrate_gear`'s second run cannot be seen in a condition, and its red is the answer `(0, 0)` (Gear Rev 6).
- **`search_prototype(key, no_db=True)` gives the normalised form.** A module prototype is homogenised as it is loaded (`load_module_prototypes`, `evennia/prototypes/prototypes.py:201`, passes each through `homogenize_prototype`, `:79`, at `:254`): every key that is not reserved moves into `attrs` as `(key, value, category, lockstring)` (`:172`). `proto["repair_materials"]` is a `KeyError`; read it from `attrs` (GR-T13).
- **`AttributeHandler.has()` gives `[]` for an Attribute that is missing, not `False`** (`evennia/typeclasses/attributes.py:1198–1203`: a list built from what the backend found, returned whole when it is not one element). Test with `attributes.get(key) is None`, or predict `[]`.
- **The clothing contrib reverses the order within a type.** `order_clothes_list` (`clothing.py:146`) walks the types backwards (`:160`) and moves each matching garment to the front of the list it is iterating; two pieces of one type come out in the reverse of `contents` order. Probe (GR-T15b): three of one type in, `a, b, c`, out `c, b, a`.
- **`iter_to_str` puts the Oxford comma at three or more, not at two** (`evennia/utils/utils.py:421`; the `len_iter < 3` branch drops the comma): `"a and b"`, `"a, b, and c"` — probe (GR-T15b).
- **A plural key gets *a*.** `group_objects_by_key_and_desc` (`utils.py:1817`) names each group with `get_numbered_name` (`:1844`; `evennia/objects/objects.py:1677`), which puts inflect's article on the key at a count of one: *a hard leather vambraces*, *a leather boots* (BACKLOG *Article and number in messages built from item keys*).
- **`TICKER_HANDLER.add` passes its keyword arguments to the callback, and they are not part of the key** (`evennia/scripts/tickerhandler.py:489`): the store key is built from the object, path, interval, callback, `idstring` and `persistent` (`:530`), and the arguments are stored beside it (`:533`). Two tickers that differ only in their arguments are one ticker; tell them apart by `idstring`.
- **A tuple through `msg` reaches the client as arguments.** `DefaultObject.msg` passes a tuple on as `text` unchanged (`objects.py:1015–1021`); the session handler reads a sequence as the command's arguments (`evennia/server/sessionhandler.py:171–184`), and the telnet sender sends the first and considers no other (`evennia/server/portal/telnet.py:420–426`). A `py` line whose answer is a tuple sends `str(...)` (Testing Ref §4, §29.3).
- **`userpassword <account> = <password>`** (`evennia/commands/default/admin.py:370–414`; lock `cmd:perm(newpassword) or perm(Admin)`) runs the account's own `validate_password` and sets it. It writes the new password **in clear text** to the caller, and to the account if the caller is not its character; the security log gets *Password Changed: … (Caller: …, IP: …)*, without the password. Use it at home, never where the line is shared.

## 26. What Creatures read

*(Creatures decomposition, slice CE, CE-T1–CE-T7, 2026-11-25 → 2026-11-26; merged as `02238ac` (PR #37, tagged `alpha-20261126`). Read in Evennia 6.1.0; the alarm's object was run as a probe (Creatures §4, P1). How a protocol uses them is Testing Ref §30.)*

- **`AttributeProperty`'s `autocreate` is `True` by default** (`evennia/typeclasses/attributes.py:208`), **and with `default=None` that is still a row.** `init_evennia_properties` (`evennia/typeclasses/models.py:346`, called at creation, `evennia/objects/objects.py:1941`) writes a row holding `None` for it, and so does the first read of an object made before the property existed. A field that may stay empty is declared `autocreate=False` — CE-T1's `con` and `resilience` (§25 for `swap_typeclass`).
- **An object made with no home takes `settings.DEFAULT_HOME`, looked up through the idmapper cache** (`evennia/objects/manager.py:687–690`, `dbid_to_obj`). In a test, a `#2` that an earlier test in the same worker left in the cache is found though its row is gone, and the object's home is then not in the database: an `IntegrityError` at teardown. The `TEST_ENVIRONMENT` branch (`:692`) catches only a missing row. `EvenniaTest` makes its rooms first, so `#2` is a row of the test (Testing Ref §30.2).
- **A persistent alarm whose object is deleted** (§24): in the same process the task still holds the object, whose `pk` is `None`; after a reload `dbunserialize` gives `None` in its place. So an alarm's first line takes both — `world/creature_wounds.py`'s `_state_due` returns for either, and a creature with an alarm pending can be deleted.
- **`format_appearance` takes blank lines away:** it returns `compress_whitespace(appearance).strip()` (`evennia/objects/objects.py:1876`), and `max_linebreaks` is 1 by default (`evennia/utils/utils.py:495`). A line joined to the description by a blank line, as `typeclasses/durable.py:111` and `Creature.get_display_desc` join theirs, reads on the next line in `look`; `get_display_desc` called by `py` still shows the blank.
- **The dbref after a name in `look` is `get_extra_display_name_info`'s** (`evennia/objects/objects.py:1657`): `(#id)` for a looker who passes `perm(Builder)`, else nothing. Two objects' `return_appearance` differ by it in the first line alone.
- **`Model.objects.all()` gives the typeclass itself and not its children** (`evennia/typeclasses/managers.py:711`, a filter on `db_typeclass_path`); **`all_family()`** (`:843`) gives the subclasses too. CE-T7 deleted every living creature with `Creature.objects.all_family()`.

## 27. What the Haven read

*(Haven decomposition, slice HV, HV-T1–HV-T6, 2026-11-26 → 2026-11-27; merged as `0f25d51` (PR #38, tagged `alpha-20261127`). Read in Evennia 6.1.0; `@set` was run as a probe (Haven §4, P1). How a protocol uses them is Testing Ref §31.)*

- **`CmdContainerGet` asks the container's `get_from` lock before it searches for the item** (`evennia/contrib/game_systems/containers/containers.py:181`, then the search at `:189`), and on a refusal prints the container's own `db.get_from_err_msg` if it has one (`:183–184`). So whoever is refused reads the stored line whatever item they named, at an empty body too. HV-T6 read the stored lines of the bodies in the home Old Temple for that reason. `CmdPut` asks the same lock first (`:265`), and the project's `ObjectParent.at_pre_put_in` refuses whoever passes it.
- **`lock_bypass` is `None`, not `False`, for a character with no account.** `cache_lock_bypass` stores `hasattr(obj, "is_superuser") and obj.is_superuser` (`evennia/locks/lockhandler.py:321`), and `DefaultObject.is_superuser` starts with `self.db_account and …` (`evennia/objects/objects.py:469–476`), which is `None` when there is no account. A test's `assertFalse` passes either way; a line that prints it reads it with `bool(...)`.
- **`@set` keeps what `literal_eval` reads, and stores anything else as a string** (`_convert_from_string`, `evennia/commands/default/building.py:1689`, called at `:2134`): `= True` is the `bool` True, while `= yes` and `= no` cannot be read and are stored as the strings `'yes'` and `'no'`, with a red note that the value *was converted to a string* — both true to `bool()`. **An empty value after `=` removes the Attribute** (`:2092–2100`); with no `=` at all the command shows it. A flag read with `bool(room.db.<flag>)` is therefore set with `True` and taken off with `@set here/<flag> =` (Alpha Runbook §7).
- **`@set`'s lock is `cmd:perm(set) or perm(Builder)`** (`building.py:1780`): a `Player` account is refused and a `Builder` passes, which is what staff-only flags rest on (Haven HV3). A probe that asks the lock removes the test account's `Developer` first, or it passes for that reason (Testing Ref §31.3).

## 28. What Healing read

*(Healing decomposition, slice HL, HL-T1–HL-T13, 2026-11-27 → 2026-11-29; merged as `d70b3b9` (PR #39, tagged `alpha-20261129`). Read in the installed Evennia 6.1.0, again at HL-T14 for the lines below.)*

- **`gametime.runtime()` is the server's total time up**, `SERVER_RUNTIME + time.time() - SERVER_RUNTIME_LAST_UPDATED` (`evennia/utils/gametime.py:91`; the function begins at `:78`). The counter is read back from `ServerConfig` in the maintenance loop's first pass (`evennia/server/service.py:88–93`); the loop is started with `now=True` (`:458`), saves the counter every pass (`:103`) and last in the shutdown (`:588`); the persistent tasks are loaded after it (`:664`; `:662` is the comment above). A task whose wall-clock date has passed is scheduled for 0 seconds (`evennia/scripts/taskhandler.py:626`). So an alarm restored at a start reads the restored counter, a clock stands still while the server is down, and after a crash up to a minute — the counter's last save — is given back (Healing §4: a clean stop, a `pkill -9` and a reload, run on a real server). The first start of a new database starts, stops and starts again within three seconds. Under `evennia test` the counter is never restored, so `runtime()` is the wall clock (Testing Reference §32.2).
- **A persistent task saves every persistent task at each `add`** (`taskhandler.py:354`) and removes itself once it has run (`:597`), so an alarm set again every five seconds does not pile up (§24).
- **An object with non-persistent Attributes is not flushed from the idmapper's cache:** `at_idmapper_flush` resets the Attribute cache and refuses the flush while `nattributes` holds anything (`evennia/typeclasses/models.py:512`). A note in `ndb` is lost only at a reload — which is HL4's *nothing is stored*.
- **A stored `set` comes back as a `_SaverSet`** (`evennia/utils/dbserialize.py:346`), a `MutableSet` and not a `set`: a reader tests `collections.abc.Set`.
- **`delete()` on an object already deleted raises:** Evennia replaces it with `_deleted`, which raises `ObjectDoesNotExist` (`typeclasses/models.py:762`), and does not answer `False`.
- **`attributes.has(key)` answers `True` when the Attribute exists and `[]` when it does not** — never `False` — since it gathers a list and returns `ret[0] if len(ret) == 1 else ret` (`evennia/typeclasses/attributes.py:1203`). A probe tests its truth, not `is False`. *(The handoffs said "a list"; the source is exact.)*
- **A `#dbref` is a global search:** `get_search_candidates` returns `None` for one — *dbref-searches are always global* (`evennia/objects/objects.py:586`) — and the manager matches it before anything else (`evennia/objects/manager.py:446`). *(Rev 43: the condition is at `:585`; `:586` is the comment quoted. Close combat's `find_other` reads the same edge, §29.)* `CmdTreat` and `CmdOperate` take their target through `caller.search`, so a Builder reaches a body in any room; a player types no dbref.
- **The multimatch list is numbered per display name:** `at_search_result` groups the matches by `get_display_name(caller)` and numbers each group from 1 (`evennia/utils/utils.py:2433`, `:2436`), so candidates whose descriptions differ each read `1-`, and the caller, when among the candidates, is listed under the description others see and not as *you*. At HL-T12b `operate youth` listed the surgeon himself as `1-a lean, grey-eyed youth`, and `2-` reached the patient — the `N-name` the game's search reads counts in the narrowed list (BACKLOG).
- **`py` prints nothing for `None`, shows `has_account` as a number of sessions, and its `print` puts each argument on a line of its own** (§23; Testing Reference §32.3).

## 29. What close combat read

*(2026-12-14, CO-T10b: `world/melee.py` is `world/fight.py` since `9ba64d2` (Combat Closeout Decomposition CO-T7, merged at CO-T9), and its census is `tests/test_fight_census.py`; §29 and §31 take the new names, and a Rev line or a dated note keeps its words. The start order they read is the one CO-T7's suite ran under the new name.)*

*(Close combat decomposition, slice ML, ML-T1–ML-T26, 2026-11-29 → 2026-12-04; merged as `bdf70be` (PR #40, tagged `alpha-20261204`). Read in the installed Evennia 6.1.0, again at ML-T27b for the lines below.)*

- **One thread, and the admin's edge (Combat Design ML6).** `delay` schedules with `deferLater` on the reactor (`evennia/scripts/taskhandler.py:434`; its `clock` is the reactor, `:255`); the TickerHandler is a `LoopingCall` on the same reactor (`evennia/scripts/tickerhandler.py:170`, `evennia/scripts/scripts.py:20`); a command's `func()` is called synchronously at **`evennia/commands/cmdhandler.py:631`**, and a generator is run a step per call (`:632`). *(The Combat Design §3.6 cites `:630`, which is the comment above the call; the design is not changed.)* The web server runs Django in a thread pool (`evennia/server/service.py:240`, `evennia/server/webserver.py:35`), and a `save()` from another thread is sent to the reactor's (`evennia/utils/idmapper/models.py:467`). So an exchange that neither yields nor delays is one call; the one writer outside the reactor is Django's admin, staff only, which can write an object's Attributes — and a fight's state lives in `ndb` (CT7), which the admin does not show. The census in `tests/test_fight_census.py` (`TestOneThread`, `TestTheWebDoesNotImport`) holds the first two of ML6's guards.
- **`me`, `self` and `here` are answered before the search, and only from the candidates.** `get_search_direct_match` (`evennia/objects/objects.py:539`) reads `candidates` at `:556`; `me`/`self` answers the caller (`:559–560`) and `here` the caller's location (`:561–562`) only when the search is global or that object is among the candidates. Otherwise the object is handed on as the search's text. A search over the room's contents *without* the caller — the form that keeps a caller from finding itself by a shared word — therefore never answers `me` itself.
- **rpsystem cannot read an object as search text:** its `get_search_result` builds `_PREFIX + searchdata` (`evennia/contrib/rpg/rpsystem/rpsystem.py:1344`), so `here` handed on as the room raises `TypeError`. `attack here` raised it before ML-T16; `world/names.py::find_other` reads `me`, `self` and `here` itself, before the search (Close Combat MLD11).
- **A Builder's search falls back on the key** when no short description matches (`rpsystem.py:1346–1348`, *builders get to do a search by key*). A test or a check run as staff can find a body by its key where a player could not; name bodies by their short descriptions in tests.
- **rpsystem gives a body its own key when it looks at itself** (`get_display_name`, `if looker == self`, `rpsystem.py:1409`). A line built for the room from `get_display_name(looker)` reads the key to its subject; close combat names bodies through `name_in_sentence` and never reads `.key` (TR4, `TestNoBodyByKey`).
- **`$You()` capitalises the first character of the name for a third-person reader** (`name[:1].upper()`, `evennia/utils/funcparser.py:1275`). A colour code at the start takes that capital, so an article stands outside the colour: *the |wstone statue…|n* (ML-T4). `$your(key)` with the same key as a `$You(key)` earlier in the line names the subject again to the others (*Char1 falters, off Char1's stroke.*); a line that opens with `$You(key)` uses a pronoun for the possessive.
- **`py` sends its echo and its result raw** (`evennia/commands/default/system.py:197`, `:275`), so a colour code reads as `|w…|n`, not as a colour; nothing is wrong with the line.
- **`help_category` is lower-cased at class creation** (`evennia/commands/command.py:104`); a test reads `"general"`, not `"General"`.
- **Start order: `at_server_startstop` runs before `default_cmds` exists** (`evennia/__init__.py:292` against `:404`), and the clothing contrib builds its cmdset from `default_cmds` at import. A module the survival tick loads therefore imports `world.gear` — which imports the contrib — inside the function that needs it, not at the top (`world/healing.py`, ML-T7). A cycle between `typeclasses/` and `world/` shows the same way: only in the import order the server uses, so a new import between them is tried in a clean interpreter in every order (`world/fight.py` → `world/names.py` → `typeclasses/characters.py`, imported at the call in `at_pre_move` and `_attacking_line`). *(Rev 45: and `world.creature_turn`, which imports `world.melee`, is imported at the call in `server/conf/at_server_startstop.py` (`:81`), in `arrival.arrive` and in two of the character's hooks; why the start-stop module loads so early is §31.)*
- **A `#dbref` is global for a Builder whatever the candidates** (§28; the condition is at `objects.py:585`); `find_other` keeps the room check after the search (ML17), so only a Builder's `#dbref` reaches another room, and is refused there as *not here*.

## 30. What coin on the body read

*(Coin decomposition, slice DL, DL-T1–DL-T6, 2026-12-04; merged as `8a00fdd` (PR #41, tagged `alpha-20261204-2`). Read in the installed Evennia 6.1.0, again at DL-T7b for the lines below. How the tests and the protocol use them is Testing Ref §34.)*

- **`clear_contents` sends each object to its `home` by a move that runs the hooks.** It reads `obj.home`, falls back to `DEFAULT_HOME` when there is none or when the home is the object being deleted (`evennia/objects/objects.py:1366–1371`), and moves with `obj.move_to(home, move_type="teleport")` (`:1393`). A `False` from the object's `at_pre_move` therefore leaves it inside what is being deleted: **no room may be refused by an object's `at_pre_move`**, and a room is known by Evennia's `DefaultRoom`, not by the game's class (Coin Decomposition DLD7). When the default home cannot be found either, the object's location is set to `None`, an error is logged, and the method **returns** (`:1374–1382`), so the objects after it in the loop are not moved at all. `delete()` calls it after `at_object_delete()` has answered and after `clear_exits()` (`:1552`, `:1577`, `:1579`).
- **`move_to(None)` is refused** with *The destination doesn't exist.*, unless `to_none=True`, which sets the location to `None` and runs no hook, since there is no destination to ask (`objects.py:1244–1251`).
- **`at_first_save` runs `at_object_creation` first, then lets `create_object`'s arguments overwrite what the hook set** (`objects.py:1938–1961`): the key, unless `create_object` was given none — `key=None` is stored as `""`, and the hook's key then stands (`:1949–1952`) — the location, and the `home`. `create_object` passes `DEFAULT_HOME` when no `home=` is given (`evennia/objects/manager.py:683–688`), and in a test environment where `DEFAULT_HOME` does not exist it passes `None` (`:690–695`), which overwrites nothing. **A `home` set by a class survives in the test database and is overwritten in play;** whoever makes the object passes `home=`. `tags`, then `attributes`, are written after `at_object_receive` (§11.31's step), but in the same call: a stamp given as `attributes=[…]` is on the object before `create_object` returns (DLD12).
- **The containers contrib's `get`** moves with `obj.move_to(caller, quiet=True, move_type="get")` (`evennia/contrib/game_systems/containers/containers.py:209`), reads the object's name for the taker (`:213`), and calls `obj.at_get(caller)` last (`:224`): an object that is to vanish when taken vanishes in its own `at_get`, not in the taker's `at_object_receive`, which runs while `get` still has lines to read. **The room's line names the container once, as the taker sees it:** `location.get_numbered_name(1, caller)` is rendered and the string sent to the whole room with `msg_contents` (`:219–222`), so the owner of a body reads it by the name the taker uses, and the room reads *your body* when the owner takes. `msg_contents` renders per reader only what is passed in `mapping` — `obj.get_display_name(looker=receiver)` for each key (`objects.py:1160–1168`) — which is the road a fix takes; it calls `get_display_name`, not `get_numbered_name`, so the article is the fix's to settle (BACKLOG, *UX & Item Identity*).
- **The file help is built when the server process imports it:** `FILE_HELP_ENTRIES = FileHelpStorageHandler()` at module level (`evennia/help/filehelp.py:269`), imported by the help command (`evennia/commands/default/help.py:17`), and the game's `world/help_entries.py` calls `help_text()` at its own import (`:33`). A text built from code is read once per server process, so `evennia reload`, which restarts the process, shows a changed `help death` — the receipt that the server read the new code (Testing Ref §34.3).

## 31. What dangerous rooms read

*(Dangerous rooms decomposition, slice DR, DR-T1–DR-T26 with DR-T26b, 2026-12-05 → 2026-12-08; merged as `aad164a` (PR #42, tagged `alpha-20261208`). Read in the installed Evennia 6.1.0, again at DR-T27b for the lines below. How the tests and the protocol use them is Testing Ref §35.)*

- **`at_server_start` runs at every start, a reload included.** The AMP client calls `run_init_hooks(mode)` once the Portal has synced (`evennia/server/amp_client.py:233`; `evennia/server/service.py:446`). It calls `at_server_init` (`:469`), then by the mode `at_server_reload_start` (`:474`, a reload alone) or `at_server_cold_start` (`:477` for a reset, `:482` for a shutdown), and then, *always call this regardless of start type*, `at_server_start` (`:488`); the global scripts start after it (`:491`). So `creature_turn.at_start`, called last in the game's `at_server_start` (`server/conf/at_server_startstop.py:82`), runs after `evennia reload` as after a cold start, and sets the walks home again for every creature away from a flagged home (OQ-DR9). A hook meant for one kind of start goes in the hook of that kind. The Combat Design's DR3 had it as *Not read*; it was read at DR-T15's STOPP 0.
- **The start-stop module is imported when the server service is built.** `EvenniaServerService.__init__` imports each module of `settings.AT_SERVER_STARTSTOP_MODULE` (`evennia/server/service.py:69–73`), and the service is built at `evennia/__init__.py:292`, before `default_cmds` exists (`:404`) — §29's start order. `world/creature_turn.py` imports `world/fight.py`, which reaches the dice contrib's commands, so a top import in `server/conf/at_server_startstop.py` stops the test run with `'NoneType' object has no attribute 'MuxCommand'`; the game imports it at the call (`:81`; candidate 58).
- **`spawn` takes `create_object`'s road.** `batch_create_object` gives each object a `_createdict` (`evennia/prototypes/spawner.py:861`) and saves it (`:870`), so `at_first_save` runs as for `create_object` (§11): with a location, the room's `at_object_receive(obj, None)` and the object's `at_post_move(None)` (`evennia/objects/objects.py:1974–1976`) come before the tags (`:1979`) and the Attributes (`:1982`) are written, and `at_pre_object_receive` never runs. A room hook that reads the arriving body sees it without its species tag and its prototype's fields: DR's look is a `delay(0)` (`world/creature_turn.py:353`), which runs after the call has returned (DRD6). The game's spawn script spawns with no location and places the body by assignment (`typeclasses/scripts.py:290–291`), so no hook runs at all, and it calls the look itself (`:298`).
- **`move_hooks`** is §11's (*`DefaultObject.move_to()` … runs, in order*, and *What a hook's exception does*) and is not repeated here. Which of the game's moves run without hooks, and whether each calls the look, is the game's census (`tests/test_creature_turn_census.py`, `TestTheWaysIntoARoom`; Testing Ref §35.2).

## 32. What projectiles read

*(Projectiles decomposition, slice PJ, PJ-T1–PJ-T25 with PJ-T5b and PJ-T18b, and PJ-T26a and PJ-T26b, 2026-12-09 → 2026-12-12; merged as `909de70` (PR #43, tagged `alpha-20261212`). Read in the installed Evennia 6.1.0, again at PJ-T27b for the lines below. How the tests and the protocol use them is Testing Ref §36.)*

- **A field's `postsave` hook runs after every save that names the field, however the save came.** `SharedMemoryModel.save` calls `at_<fieldname>_postsave(new)` for each field in `update_fields`, or for every field when there are none (`evennia/utils/idmapper/models.py:474–491`), so `ObjectDB.at_db_location_postsave` (`evennia/objects/models.py:374`) runs after a `move_to` with or without hooks, a `location =` assignment, a creation and the `location = None` that `delete()` writes (`objects/objects.py:1538`; the delete runs no leave hook, Rev 6's table). The game stamps a body's change of room there (`typeclasses/objects.py:41–58`, `world/distance.py`; PJ-T13). **`new` is True at every save without `update_fields`,** not at the first alone (`:479–482`): Evennia's docstring, *not yet been saved before*, and the game's, *True at the first save of a location*, both say otherwise. The game does not read it.
- **An exception in `at_object_leave` stops the move:** §11, *What a hook's exception does* (`objects/objects.py:1288–1293`). A hook there that writes something of its own catches what it raises (`distance.strike`).
- **An exit's `at_traverse` does not ask where the exit stands.** `DefaultExit.at_traverse(traversing_object, target_location)` calls `traversing_object.move_to(target_location, move_type="traverse", exit_obj=self)` (`objects/objects.py:3721`, `:3734`) and reads neither the mover's location nor the exit's; the traverse lock is checked before, by the exit's command. Code that walks a body through an exit by calling `at_traverse` moves it wherever it stands, so the caller asks first: `tools/sim/probe_pj_edge.py` walks its exits that way and asserts the room (PJ-T18). The game's pursuit calls `move_to` itself and checks `exit_.location` first (`world/creature_turn.py`, `_pursue`).
- **`CmdPy.func` is a generator.** It holds `yield` for the console's prompts (`commands/default/system.py:427`, `:508`), so a call runs nothing until it is iterated: a test that calls it reads nothing (Testing Ref §36.3). `_run_code_snippet` (`:172`) sends the answer, and an error too, to the caller's sessions alone (`caller.sessions.all()`, `:188`), so a test patches the sessions or reads `msg` with a session given.
- **The file help is imported while the default commands are built.** `evennia._init` builds `DefaultCmds` (`evennia/__init__.py:356–404`), whose import of `commands/default/help.py` imports `help/filehelp.py`, which builds `FILE_HELP_ENTRIES` at module level (`:269`) and so imports each module of `FILE_HELP_ENTRY_MODULES` through `variable_from_module` (`:217`) — `world/help_entries.py` and what it imports — while `evennia.default_cmds` is still `None` (`__init__.py:62`; §29's start order). A module reached from there that imports a contrib whose commands subclass `default_cmds.MuxCommand` at import raises `AttributeError`; `mod_import` swallows `ImportError` alone (`utils/utils.py:1441`), so the error stops the server. `HELP_ENTRY_DICTS` is built at that import (§30), and `help` suggests topics whose names come within `suggestion_cutoff` 0.6 (`commands/default/help.py:101`). The game's topic imports `world/gear.py`, which imports the clothing contrib inside its two readers, not at the top (PJ-T25; `world/shooting_help.py`).
- **The stacked search compares the first match's key alone.** `get_stacked_results` re-runs an exact search for `results[0].key` among the matches and stacks them when every one answers (`objects/objects.py:676–697`): two objects with one key or alias are a stack whatever their Attributes, so bullets of different quality are one stack, which PJ7 allows (PJD10's *truly identical* has its note). The containers contrib's `get` and `put` search without `stacked` (`contrib/game_systems/containers/containers.py:189`, `:251`), so five identical things are *more than one match*; the game's counted commands search with it (`commands/inventory_commands.py`; PJ-T1–PJ-T4).

## 33. What the alpha box read (L6.1, `v6.1.0`)

Read at `v6.1.0`, from the wheel, when the alpha box was set up (Alpha Runbook §11, *The unit*), and again for this section (Rev 52).

- **`evennia start` forks and exits.** `start_evennia` (`server/evennia_launcher.py:807–867`) asks for the Portal's status; when none answers, it starts the Portal with `Popen`, all three standard streams on `DEVNULL` (`:853–860`), waits for its status, has it start the Server (`SSTART`), waits for the Server's reply and stops its own reactor. Portal and Server run under `twistd` with `--pidfile` (`:528–531`): `server/portal.pid` and `server/server.pid` (`:1833–1834`). Only the interactive start adds `--nodaemon` (`:1031`). A `systemd` unit for it is therefore `Type=forking` with `PIDFile=…/server/portal.pid`, and its `PATH` names the venv, where the launcher finds `twistd` (Alpha Runbook §11).
- **`evennia reload` restarts the Server alone.** `reload_evennia` (`:870`) has the Portal shut the Server down in reload mode and start it again. The Portal, the unit's main process, stays, so the unit sees nothing. `evennia start`, `stop` and `reboot` act behind the unit's back, which is why the box never uses them (Alpha Runbook §10).
- *(Rev 57; L6.2)* **The Server's shutdown is run from `SIGINT`, not from `SIGTERM`.** `EvenniaServerService` sets `reactor.sigInt = self._wrap_sigint_handler` (`server/service.py:67`), which empties the web thread pool, runs `shutdown("reload", _reactor_stopping=True)` and stops the reactor (`:30–37`); it registers no `before shutdown` trigger, as the Portal's service does (`server/portal/service.py:73`). So a process sent `SIGTERM` stops its reactor without the shutdown hooks. The box's unit stops with `ExecStop=… evennia stop` (Alpha Runbook §11, *The unit*), and the restore rehearsal's transient unit was given the same line with `systemd-run -p ExecStop=` (Alpha Runbook §6, *The restore rehearsal*); tried in the sandbox, a copy stopped by `SIGTERM` closed both processes without an error.

---

**Freshness:** tracked in the Rev header at the top of this file (Evennia baseline: `main`; §12 spot-checked 2026-07-01; §14 verified against `main` **and** the `v6.1.0` tag, 2026-08-14).
**Maintained alongside:** `PolishedWorld_GDD_v2.md`, `PolishedWorld_Functional_Decomposition.md`, `PolishedWorld_Code_Standards.md`.

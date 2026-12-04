# PolishedWorld — Coin Decomposition (Stage 5, slice 10: DL)

> **Rev 2 · 2026-12-04** — docs only, on `main`, with README Rev 117: *Shipped* for DL-T1 on `feature/coin` (tree `4895c42`), component A; the status line. The choices taken at its STOPP 0 (Adam, each as recommended, one at a time: DLD1–DLD4) are at the task. **Departures from Rev 1, recorded at the task and not yet in its text:** `home` is not chosen by the class but by whoever makes a pile, since `create_object` overwrites a `home` set in `at_object_creation` (DLD2; a dated note at DL-T4); the *In-game check* as one whole line, tried through `CmdPy`. No lock changes. Catalogue loop 73/0.
> **Rev 1 · 2026-12-04** — first version, docs only, with `docs/PolishedWorld_Combat_Design.md` Rev 22 (§4.17, the slice's locks DL1–DL8 in short, and OQ-DL1–OQ-DL2 in §7), `docs/PolishedWorld_Combat_Decomposition.md` Rev 33, roadmap Rev 99 (the death-consequence policy's point (ii) is changed in two sentences, by a dated note), BACKLOG Rev 134, `docs/PolishedWorld_Economic_Philosophy.md` Rev 5, `docs/PolishedWorld_Currency_Decomposition.md` Rev 9, `docs/PolishedWorld_Weight_Decomposition.md` Rev 13, `docs/system_designs/HANDOFF.md` Rev 24 and README Rev 116. Decomposes Stage 5's tenth slice, DL, from the two BACKLOG entries the slice map gave it, read whole, and from the death-consequence policy (roadmap Rev 26): a `CoinPile` that holds its own wallet, made in the body when a character dies; a body that leaves what it held in its room when it crumbles, coin and gear alike; a pile that hands its coin to the Treasury before anything can delete it. Eight locks (Adam, 2026-12-04, one at a time; DL1 is his own decision and reopens the policy, the others each as recommended). Five code tasks, a merge and a close-out (DL-T1–DL-T7) on `feature/coin`. Anchors read at `main` `d3ac45e`; six probes run in the sandbox (§4), and one reading of the source after the locks corrected what the design chat had said (§4, F1).
> **Canonical:** `docs/PolishedWorld_Coin_Decomposition.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Design source:** roadmap, the decision log's *[RESOLVED] Death-consequence policy* (points (ii), (iii) and (v), with the Rev 99 note); `docs/PolishedWorld_Currency_Decomposition.md` S4-1–S4-4, S4-R1, S4-R2 and D6; `docs/PolishedWorld_Economic_Philosophy.md` §5; `docs/PolishedWorld_Weight_Decomposition.md` WD4, WD7; `docs/PolishedWorld_Launch_Minimum_Decomposition.md` LM2 (the activity log); `docs/PolishedWorld_Haven_Decomposition.md` HV4; `docs/PolishedWorld_Combat_Decomposition.md` §2 (row 10, ST3); BACKLOG *`CoinPile` vs the corpse's atomic content delete* and *`copper` is both a material and a denomination* (both read whole before DL1), *Per-item corpse decay*, *Bank / post office* and *Player shops and market stalls*.
**Status:** **IN PROGRESS** (Rev 2). DL1–DL8 are locked; DL-T1 is shipped on `feature/coin`, not merged; DL-T2 is next.
**Feature branch:** `feature/coin` — one branch, one merge (ST2). Create it with `git switch -c feature/coin --no-track origin/main` when DL-T1 writes code.
**Rough scope:** five code tasks, a merge and a close-out; about five to six hours of code. One new typeclass (`typeclasses/coin.py`), a few lines in `at_character_death()`, a changed loop in `Corpse.crumble()`, one exception in the weight reader, one new kind in the activity log, seven texts. No new command.
**Philosophy:** skynda långsamt — the pile before anything makes one; the guard before the death that fills a pile, so that no commit on `main` can lose coin; a text is changed in the task that makes it false.
**Labels:** DL (locks, here in §2 and in short in the Combat Design §4.17), DL-T (tasks), DLD (the choices tasks take at their STOPP 0, should they need a label), DLM (mutations), OQ-DL (open questions, in the Combat Design §7). All were free across the repository at `d3ac45e`: `git grep -n -I -E '\bDL[0-9]|DL-T[0-9]|DLD[0-9]|DLM[0-9]|OQ-DL[0-9]'` gave no line, before they were used. The components are A–C.

---

## 1. What the slice is

The death-consequence policy says coin goes with the body. Until now the wallet stayed with the character through a death (S4-3, staged), because no object existed that could carry coin outside a character. This slice builds that object and the two moments it is for: the death that fills it, and the day the body is gone.

**What a player meets after the merge:**

- A character who dies leaves their coin in the body, with everything else, and rises with an empty wallet. The body is theirs alone to take from for the grace window, then anyone's (policy (iii), unchanged; HV4 in a haven).
- `look` at the body shows *a pile of coins* among what it holds. `look coins` shows the sum. `get coins from body` puts the sum in the taker's wallet and tells the taker how much; the room sees coins taken, not how many (DL5, DL8).
- A body that crumbles leaves what it held in the room: the pile and every item, free for anyone (DL1, DL7). Nothing is destroyed by the body's end any more.
- `help death` and the room's line at the crumbling say so (DL8).

**What the slice builds, for later slices and stages:**

- `CoinPile`, an object with a wallet of its own behind `CurrencyHandler`, which the audit counts without being told (DL2).
- The pile's own guard: before it can be deleted it hands what it holds to the Treasury, and with no Treasury it refuses to be deleted (DL1, DL7). Every cleanup that is ever written inherits it, Stage 6's room recycling included.
- The activity-log kind `sweep`, written once per such hand-over (DL4).

**What the slice does not build:** `drop <amount>`, coin in a container, part of a pile taken, two piles made one (DL3; BACKLOG *Coin laid down by hand, coin in a container, and what coin weighs*); weight for coin (DL6; the same entry); decay for an item that lies on a floor (OQ-DL1; BACKLOG *Decay for an item that lies*); what a recycled room does with the items on its floor (OQ-DL2); a bank (BACKLOG *Bank / post office*, whose block this slice lifts); any combat code (ST3).

---

## 2. The locks

Taken on 2026-12-04, one at a time. DL1 is Adam's own decision; DL2–DL8 were each taken on the recommendation given. In short, with what was rejected:

- **DL1 — When a body crumbles, what it held is left in its room: the pile and the items. The pile guards itself.** Adam: this is where the game is going — *players find treasure where other players died, a dangerous cave* — and an item's end is to be wear and weather, not the body's. **This changes the death-consequence policy's point (ii) in two sentences** (roadmap Rev 99): the pile goes to the room and not to the Treasury, and the items go with it and are not deleted. **The policy's rule stands and is held more strongly:** *currency is never deleted by any cleanup path*. The policy sent the pile to the Treasury because a pile on a floor could be deleted by a cleanup that did not know of it. Evennia asks an object before it is deleted — `delete()` calls `at_object_delete()` and stops on `False` (`objects/objects.py:1552`) — so the pile itself hands its coin to the Treasury first, whoever deletes it; the rule is held by the object and not by each cleanup. The Treasury becomes the last resort and not the first. *Why now and whole:* the costly half, the coin's safety, is solved by the hook either way, and a sweep in `crumble()` built to the policy's letter would be built to be torn out. *The cost, taken knowingly:* an item on a floor has no end until OQ-DL1 is built; today only test players exist. *Rejected:* the coin now and the items when decay exists (a treasure of coin alone, and a crumble line half true); the direction only, with the Treasury sweep built as locked.
- **DL2 — A pile is an object with a wallet of its own, as the Treasury is.** `CoinPile` holds its sum in the Attribute `wallet` behind `CurrencyHandler`. A death is `transfer_to()` from the character to the pile, and a taking is `transfer_to()` from the pile to the taker; the empty pile is then deleted. Nothing in `world/currency.py` changes, nothing is minted or burned, and S4-3's invariant (`wallet_delta + pile_amount == 0`) holds by construction. The audit finds wallet holders by the Attribute and not by the class (`world/economy_log.py:304`), so it counts a pile unchanged (§4, P1). A character who dies with an empty wallet leaves no pile; the whole wallet goes, not a part (policy (ii): *everything drops to the body*). *Rejected:* a pile with a number of its own (the coin would leave the wallet system — a mint and a burn, which S4-1 forbids, or a third term in the audit); a wallet on the body and a pile only after it crumbles (two forms of one thing, two ways to loot).
- **DL3 — Only a death makes a pile.** A pile lies in a body, or in the room where a body crumbled. It is always taken whole and becomes wallet when it is taken; it is never carried, given or put in a container. Two bodies that crumble in one room leave two piles, and they are not made one. *Why:* the treasure in the cave needs nothing more, and `drop <amount>` is a feature of its own — a parser that must tell `5 copper` from `2-copper`, part sums, merging, and a way to store coin that costs no journey, which is what *Bank / post office* exists to price. *Adam: he wants both `drop <amount>` and coin in containers later;* they are filed in BACKLOG with the bank's design as their trigger. *Rejected for now:* both.
- **DL4 — A sweep to the Treasury leaves a line in the activity log, not in the currency ledger.** A new kind, `sweep`, written by the pile's guard once per hand-over. S4-4 is not touched: the ledger holds mint and burn, a sweep is a transfer, and the audit balances on the transfer alone. The policy's *ledger entry* was there so that somebody can later see why the Treasury grew, which is what the activity log is for (Launch Minimum LM2). The body's `crumble` line no longer says what was lost; it says what was left. *Rejected:* a third kind in `world/economy_log.py` (it changes the module that carries the invariant, for an event that does not change the money supply); no trace.
- **DL5 — The pile is named for what it is, not for a denomination.** Its key is `coins`, shown as *a pile of coins*, with the aliases `coin` and `pile`. It never answers to `copper`, `silver` or `gold`: a pile is a sum shown in all three, and it is always taken whole. `get copper` is then always the metal and `get coins` always the money, and BACKLOG's *`copper` is both a material and a denomination* closes without the metal or the recipes being touched. `coins` was kept free for this (`commands/default_cmdsets.py:165–167`). **The name does not say how much:** the sum shows on `look` at the pile and in the taker's line. *Rejected:* a name after the largest denomination (the collision stays, and the name changes with the sum); renaming the metal.
- **DL6 — Coin weighs nothing, in a pile as in a wallet.** A pile has no `enc`, and the weight reader never counts it, not even as one of the twenty light items (WD4). So it can always be taken: without this an overloaded character is refused coin that would weigh nothing a moment later (§4, P4). WD7's second half — *`CoinPile` … an item prototype … an `enc` like any other* — is not built, and a note at WD7 says so. *Rejected:* coin that weighs by the book (the wallet must then weigh too, which opens WD7's first half and makes every `pay` a change of weight — filed with the bank, where heavy coin is a reason to want one); a pile that weighs only while it is lifted.
- **DL7 — Who may take a pile, and where it may go.** (1) In a body it lies behind the body's own lock, `get_from:corpse_grace()`, with everything else: no lock and no grace of its own. (2) On the floor, after the body, the pile and the items are free for anyone, with no grace — in a haven too, where HV4's protection ends when the body does. (3) The pile itself refuses a move to anywhere that is not a room, a body or a character (`at_pre_move`), so DL3 is held by the object and not by every command. (4) A pile that holds coin cannot be deleted while no Treasury can be found: the guard answers no and logs it. (5) At a death the pile is made in the body first and the wallet is moved after; if either fails the character keeps the coin and the failure is logged — the same safe failure the items have. *Rejected at (2):* nothing left on a haven's floor (an exception to DL1 in the one place newcomers die); an owner's first claim on the floor as well (a new clock, for a promise the policy made finite on purpose).
- **DL8 — The player is told what is true, and the edges.** (1) `help death` says that coin goes with the body, and that what the body held is left where it lay, for anyone, when it crumbles. Each text is changed in the task that makes it false (§3, the prose sites); the wording is taken there, against the Tone Guide. (2) The room's line at the crumbling is decided by state, as today: it says something was left only when something was. (3) The taker sees the sum; the room does not. (4) A body with no room has no floor: its items are deleted as today, and its pile goes to the Treasury through the guard — the one place in ordinary play where DL4's sweep happens. (5) A creature's carcass shares `crumble()` and holds nothing today; the rule is the same if it ever does.

---

## 3. Verified source anchors (read 2026-12-04, `main` at `d3ac45e`; Evennia 6.1.0 from the wheel)

**The book.** No page of *Legend* is read for this slice. What *Legend* gives coin for ENC is not read; DL6 does not need it and the BACKLOG entry that would says so.

| Where | What it says | Used by |
| --- | --- | --- |
| `evennia/objects/objects.py:1538–1552` | `delete()`: `if not self.pk or not self.at_object_delete(): return False`. | DL1, DL-T2 |
| `evennia/objects/objects.py:1579`, `:1348` | `delete()` calls `clear_contents()`, which sends each held object to its `home` and deletes none. | §4 P3, §10, 4 |
| `evennia/objects/objects.py:1263`, `:2221` | `move_to()` asks `at_pre_move(destination, move_type=…)` and stops on `False`. | DL7 (3), DL-T2 |
| `evennia/objects/objects.py:1322`, `:1331` | `move_to()` calls the destination's `at_object_receive`, then the object's `at_post_move`. | §4 F1 |
| `evennia/contrib/game_systems/containers/containers.py:181–184` | `get … from`: the container's `get_from` lock, and its `get_from_err_msg`. | DL7 (1) |
| `…/containers.py:209–224` | After `obj.move_to(caller, quiet=True, move_type="get")` the command reads `obj.get_numbered_name(1, caller)`, tells the room, and calls `obj.at_get(caller)`. | §4 F1, DL-T3 |
| `typeclasses/objects.py:25–38` | `ObjectParent.at_object_delete`: pushes the web panel and never vetoes. | DL-T2 |
| `typeclasses/treasury.py:89`, `:111–129` | `Treasury` is a `DefaultObject` whose `currency` is `CurrencyHandler(self, db_attribute="wallet")`: the form DL2 takes. | DL2, DL-T1 |
| `typeclasses/treasury.py:165–172` | `resolve_treasury()` answers `(treasury, problem)`, exactly one of them `None`. | DL7 (4), DL-T2 |
| `world/currency.py:400`, `:594–650` | `CurrencyHandler`; `transfer_to()`: synchronous, not logged, `False` only when the wallet cannot cover the sum, raises for a sum that is not positive or a target with no handler. | DL2 |
| `world/currency.py:391`, `:520` | `MINT_SOURCES`; `add()`, the mint, which the slice never calls. | DL2 |
| `world/economy_log.py:85`, `:268`, `:304`, `:340` | `append()` takes mint and burn only; `WALLET_ATTRIBUTE = "wallet"`; the holders are `ObjectDB.objects.get_by_attribute(key=WALLET_ATTRIBUTE)`; `audit()`. | DL2, DL4 |
| `world/activity_log.py:60–74`, `:95` | `KINDS`, eleven of them, `crumble` among them; `record(kind, actor, **fields)`. | DL4, DL-T2 |
| `world/activity_report.py:44–58`; `tests/test_activity_report.py:8` | The report's own copy of `KINDS`, and the test that fails when the two differ. The report reads no `lost` field. | DL4, DL-T2 |
| `typeclasses/corpse.py:172–233` | `Corpse.crumble()`, the one expiry writer: the room line with its *lost with it* clause (`:212`), the contents deleted in a loop (`:219–221`), the `crumble` line with `lost=` (`:226–231`), then the carcass. | DL1, DL-T5 |
| `typeclasses/corpse.py:274`, `:346`, `:351` | `_PLAYER_EXPIRY_HOURS = 288`; the lock `get_from:corpse_grace()`; the refusal line stored on the body. | DL7 (1) |
| `server/conf/lockfuncs.py:35–62` | `corpse_grace`: the owner first, then `not grace_active`. It asks nothing about what is being taken. | DL7 (1) |
| `typeclasses/rooms.py:380–393`, `:434–455` | The room's sweep of expired bodies fires on puppeted arrivals only; an item that arrives triggers none. | DL-T5 |
| `typeclasses/characters.py:1894`, `:1953`, `:1970–1984`, `:2036` | `at_character_death()`: the body made; every item that is not `soulbound` moved in with `move_hooks=False`, a failed move logged and the item kept; the death line. | DL7 (5), DL-T4 |
| `typeclasses/characters.py:246` | `Character.currency`. | DL2 |
| `typeclasses/characters.py:2357–2402` | `at_pre_object_receive`: refuses whatever would put the character above the ceiling, asked before the move. | DL6, §4 P4 |
| `typeclasses/characters.py:2430–2454` | `at_object_receive`; its docstring: `create_object(location=self)` calls it before the new object's Attributes are set. | DL-T4 |
| `world/encumbrance.py:50`, `:54`, `:107–109`, `:112–142` | `SMALL_ITEMS_PER_ENC = 20`; `OVERLOAD_FACTOR = 2`; `_is_skipped` (characters and exits are never carried weight); `_walk`, which counts an item at `enc` 0 as a light one. | DL6, DL-T3 |
| `commands/inventory_commands.py:130–163` | The game's `CmdGet` over the contrib's `CmdContainerGet`. | DL-T3 |
| `commands/default_cmdsets.py:165–167` | `coins` is not an alias of `wallet`, kept free for the pile. | DL5 |
| `world/material_registry.py:303–304` | The material `copper`, `status: BLOCKED`. | DL5 |

**The prose sites DL makes false,** counted before a line is written (Testing Reference §11c). Seven, in five files:

| Where | Says today | Changed at |
| --- | --- | --- |
| `world/death_contract.py:138` (`help death`) | *Coin in your purse stays with you.* | DL-T4 |
| `commands/currency_commands.py:66–68` (module docstring) | *Today the wallet is an Attribute and stays with the character through death -- `help death` says so.* | DL-T4 |
| `typeclasses/characters.py:1894` ff. (`at_character_death()` docstring) | moves the items; says nothing of coin | DL-T4 |
| `commands/currency_commands.py:104–106` (`wallet`'s help) | *if you die it stays with your remains for whoever finds them first* — written ahead of the code, and false today; read against the grace at the task | DL-T4 |
| `world/death_contract.py:141–142` (`help death`) | *Then it crumbles, and whatever is still inside is lost.* | DL-T5 |
| `typeclasses/corpse.py:212` (the room's line) | *…, and what it held is lost with it* | DL-T5 |
| `typeclasses/corpse.py:172–200` (`crumble()` docstring) | that the contents are deleted, and what Stage 5 must change | DL-T5 |

The death line (`death_message()`, `world/death_contract.py:91–126`) says *belongings* and names no coin; it is read word for word at DL-T4.

**What is not in the code** (`git grep`, 2026-12-04, outside `tests/` and comments): a class `CoinPile`; a command, key or alias `coins`, `coin`, `pile` or `money`; a project `drop` or `give` (they are Evennia's).

---

## 4. What was run (sandbox: Evennia 6.1.0; a fresh clone of `d3ac45e`)

**The baseline.** The whole suite ran 3519 OK at ML-T26's merge. It is counted again by the runner's own collection at DL-T1 (Testing Reference §27.1), not added up here. Thirty-nine test modules name what the slice touches (`git grep -l -i -E 'PlayerCorpse|crumble|CurrencyHandler|economy_log|death_message|help_text|carried_enc|activity_log|resolve_treasury' -- 'tests/test_*.py'`); they are the neighbour set for every task, with each task's changed symbols searched on top (lesson 440).

The probe pile was a `DefaultObject` with the Treasury's `currency` property, a switchable veto in `at_object_delete` and an `at_pre_move`.

**P1 — the audit counts a pile.** 500 copper minted to a character; the audit is `ok` with one holder. After `transfer_to()` into a pile on the floor the audit is `ok` with two holders, the character at 0 and the pile at 500. After `transfer_to()` on to a second character and the empty pile's deletion it is `ok` again.

**P1c — what the guard is for.** The same, but the pile is deleted while it holds 500: `minted 500`, `held 0`, `delta −500`, `ok False`. This is the unlogged exit the policy named, seen.

**P2 — the veto.** With `at_object_delete` answering `False`, `delete()` answers `False` and the pile is still there, in its room.

**P3 — a deleted container.** A pile inside a box that is deleted is not deleted: it is sent to its `home`. So a body or a room that is deleted by some other road does not take a pile with it, and does not sweep it either (§10, 4).

**P4 — the twentieth light thing.** A character carrying exactly its ceiling and nineteen items at `enc` 0 is refused a pile with no `enc`: `move_to()` answers `False`. DL6's exception in the reader is needed, not a nicety.

**P5 — the pile's own refusal.** With `at_pre_move` answering `False` for a destination, `move_to()` there answers `False` and the pile stays.

**F1 — a finding after the locks, which corrects the design chat.** The chat said at DL2 and DL3 that a pile *becomes wallet when it reaches a character*, in `Character.at_object_receive`, one place for every road in. The `get` command reads the object after the move — `obj.get_numbered_name(1, caller)` and `obj.at_get(caller)` (`containers.py:213`, `:224`) — so a pile deleted inside the move would be read after it was gone. **The proposal for DL-T3 is therefore:** the pile becomes wallet in its own `at_get(getter)`, the last thing the command calls, and its `at_pre_move` lets it into a character only for `move_type="get"`. `get` is then the one road in, and DL3 (*never carried*) holds for all but the few synchronous lines between the move and `at_get`. No lock changes: DL7 (3) is made narrower, not wider. Taken at DL-T3's STOPP 0.

The probes were `tests/test_zz_probe_dl.py`, written, run and removed in one command each time; `git status` was clean afterwards.

**Mutations** are run in the sandbox by `tools/mutate.py` with a TOML spec per task under `tools/mutants/` (Testing Reference §28.1).

---

## 5. Dependency graph

```
DL-T1 ──> DL-T2 ──┬─> DL-T3 ──┐
                  └─> DL-T4 ──┴─> DL-T5 ──> DL-T6 ──> DL-T7
```

The pile comes first and nothing makes one. The guard is second, before the death that fills a pile: BACKLOG's entry asked that the rule never be false on `main` for a single commit, and on the branch it is never false either. The taking (DL-T3) and the death (DL-T4) both need a guarded pile and do not need each other. The body's end is last in the code, since it is the task that changes a shipped rule (the loot sink) and should be a commit that can be read and reverted alone.

**The order the tasks are taken in is their number.** The mutants are given out here in blocks, one per task (lesson 498): DLM1–DLM3, DLM4–DLM8, DLM9–DLM12, DLM13–DLM15, DLM16–DLM19.

**The names below are proposals** — the functions, the fields, the lines' own wording. Each is taken at its task's STOPP 0, the wording against the Tone Guide. **Each task's *In-game check* says what is done and what is seen; the whole line is written and tried through `CmdPy` in the sandbox at the task** (lessons 502 and 509).

---

## 6. Component A — The pile

### Task DL-T1 — `CoinPile`
- **Goal:** an object exists that holds coin in a wallet of its own, is named *a pile of coins*, and shows its sum to whoever looks at it.
- **Dependencies:** none.
- **Approach:** a new module, `typeclasses/coin.py`, with `CoinPile(ObjectParent, DefaultObject)`. `currency` is the Treasury's property, word for word (DL2). `at_object_creation` sets the key `coins` and the aliases `coin` and `pile` (DL5); how the Names slice's naming methods (`get_display_name`, `get_numbered_name`) give *a pile of coins* is read in source at STOPP 0. `return_appearance` ends with the sum through `format_copper`, the form `wallet` prints. No `enc` is set. What `home` a pile gets — the default is `settings.DEFAULT_HOME` — is a choice at STOPP 0, since P3 shows a pile can be sent there. Nothing creates a pile in play yet.
- **Testing:** a new `tests/test_coin.py`: a pile's wallet starts at 0 and takes a transfer; the audit is `ok` with a filled pile in a room and counts it as a holder (P1); the key and the aliases; the pile is found by `coins`, `coin` and `pile` and not by `copper`, `silver` or `gold`, with a `copper`-keyed object beside it; `look` shows the sum and the name does not. **A census:** `CurrencyHandler(` is constructed in three modules of the game and no more — `typeclasses/characters.py`, `typeclasses/treasury.py`, `typeclasses/coin.py` (D6).
- **Red before green:** the audit test, against a stub class with no `currency`.
- **Mutations (DLM1–DLM3):** the handler on another Attribute than `wallet` (the audit no longer counts it); an alias `copper`; the sum in the name.
- **In-game check:** a pile made by `py` in a room made for the check, filled by `transfer_to()` from the tester, looked at, `@economy audit` read, emptied back and removed.
- **Commit:** `feat(coin): CoinPile, an object with a wallet of its own (DL2, DL5)`
- **Shipped (Rev 2):** on `feature/coin`, tree `4895c42` (the sandbox commit and a `git am` on a fresh clone of `origin` gave the same tree; Adam's `git am` is the commit pushed). Choices at STOPP 0 (Adam, each as recommended, one at a time): **DLD1 — the name:** `get_display_name` answers `"pile of coins"` for every looker and every sum, and Evennia's own `get_numbered_name` puts the article and the plural on it — *a pile of coins*, *two piles of coins* — since the room's list (`world/room_text.py`, `numbered_names`) and `get` group by the display name and pass it on as `key`; with the key alone Evennia gives *a coins*. Evennia stores the two forms as aliases in its plural category; both hold `pile` and `coins`, so nothing new is searchable, and `Corpse` wrote its own method only because its alias leaked a recog. **DLD2 — `home`:** the room the pile lies in when it is made, passed as `home=` by its maker (DL-T4), so that a body deleted by any road leaves its pile on that floor (`clear_contents`), as DL1's crumble does; a deleted room still sends it to `DEFAULT_HOME` (OQ-DL2). Not in the class: `at_first_save` runs `at_object_creation` first and then sets the `home` that `create_object` was given, or `settings.DEFAULT_HOME` — and in the test database #2 does not exist, so a `home` set by the class survives there and is overwritten in play (a probe in the sandbox, P6). The Treasury as `home` was rejected: DL-T2's `at_pre_move` refuses it, and `clear_contents` would leave the pile nowhere. **DLD3 — the census:** calls spelled `CurrencyHandler(` by the AST over `commands/`, `server/`, `typeclasses/`, `web/` and `world/`, held to exactly `characters.py`, `coin.py` and `treasury.py`, one each, as `TestSiteCensus` in `tests/test_activity_log.py` holds its sites; `world/currency.py`'s `__repr__` spells the name inside an f-string, which is no call. **DLD4 — `look`:** a fixed description, *Coins in a loose heap, worn smooth by other hands.* (`default_description`), then the sum in a sentence of its own, *They come to 1 Gold, 2 Silver, 3 Copper.*, through `currency.format()` — the figure `wallet` prints, without its *Carried*; an empty pile reads *They come to nothing.* The sum is in `get_display_desc`, never in the name. Thirteen tests in a new `tests/test_coin.py`: the wallet (empty, a transfer, the audit `ok` with two holders and the Attribute `wallet`), the words (key and aliases, no denomination, found by `coins`, `coin` and `pile` and not by `silver` or `gold`, with a `copper`-keyed object beside it that `copper` alone finds), the name (singular and plural, the room's list, unchanged by a fill), `look` through `CmdRoomLook` (the description and the sum, the name line, an empty pile), and the census. Red: against a stub with no `currency`, the audit test met *#8 has no currency handler; cannot receive a transfer*, and the name read `#8`; the `look` tests were written after DLD4 and were red against the class without `get_display_desc` (*You see nothing special.*). DLM1–DLM3 killed with the predicted counts (1, 2, 4) by the tests named in `tools/mutants/dl_t1.toml`. Neighbours: the thirty-nine modules of §4, `tests.test_room_look` and the new one — `Ran 1335 tests`, OK; `COLLECTED 3532` (3519 + 13). The *In-game check*, tried through `CmdPy` in the sandbox, as a Developer with coin: `py from evennia import create_object as co; from typeclasses.coin import CoinPile; from typeclasses.rooms import Room; r = co(Room, key="DL-T1 check"); p = co(CoinPile, location=r, home=r); self.ndb.dl_pile = p; self.msg(f"moved: {self.currency.transfer_to(p, 1)}"); self.msg(p.return_appearance(self))` gave *moved: True* and the pile's three lines with *They come to 1 Copper.*; `@economy audit` read `OK (delta 0)`; `py p = self.ndb.dl_pile; r = p.location; self.msg(f"back: {p.currency.transfer_to(self, p.currency.value)}"); p.delete(); r.delete(); self.msg("removed")` gave *back: True* and *removed*. The patch is `dl-t1.patch`.

### Task DL-T2 — The guards
- **Goal:** nothing can delete a pile that holds coin without the coin going to the Treasury, and a pile cannot be moved to where it must not lie.
- **Dependencies:** DL-T1.
- **Approach:** `CoinPile.at_object_delete`: with an empty wallet, `super()`. With coin: `resolve_treasury()`; with no Treasury, log and answer `False` (DL7 (4)); else `transfer_to()` the whole sum, write one `sweep` line (the sum, whose pile it was, read from an `owner` Attribute the death stamps as the body's is stamped), then `super()`. The transfer comes before the line and the line before the deletion, as the mint's ledger line comes before the wallet (S4-4's order, for the same reason). `sweep` joins `KINDS` in `world/activity_log.py` and in the report's copy. `CoinPile.at_pre_move`: a room, a `Corpse` or a character, and nothing else (DL7 (3); F1 makes the character's case narrower at DL-T3).
- **Testing:** a filled pile deleted: the Treasury holds the sum, the audit is `ok`, one `sweep` line with the sum; an empty pile deleted: no line, the Treasury unchanged; no Treasury: `delete()` answers `False`, the pile and its sum are there, nothing is logged to the activity log (P2); a filled pile inside a container that is deleted is at its `home` with its sum (P3); a move into a container and into a creature refused, into a room and a body allowed (P5); the two `KINDS` agree.
- **Red before green:** the filled pile deleted, against DL-T1's class — the audit's `delta` is the sum (P1c).
- **Mutations (DLM4–DLM8):** the guard answers `True` with no Treasury; the line written before the transfer; the transfer of the sum less one; `at_pre_move` allowing any destination; `sweep` in one `KINDS` only.
- **In-game check:** a filled pile deleted by `py`, then `@economy audit` and the last line of the activity log read.
- **Commit:** `feat(coin): a pile hands its coin to the Treasury before it can be deleted (DL1, DL4, DL7)`

### Task DL-T3 — The taking
- **Goal:** `get coins` and `get coins from <body>` put the pile's sum in the taker's wallet, tell the taker how much, and leave no pile; an overloaded taker is not refused.
- **Dependencies:** DL-T2.
- **Approach:** as F1 proposes: `CoinPile.at_get(getter)` moves the whole sum with `transfer_to()`, tells the getter the sum, and deletes the now empty pile; `at_pre_move` admits a character only for `move_type="get"`. The room's line is the command's own (*… gets a pile of coins from …*), which names no sum (DL8 (3)). `world/encumbrance.py`'s `_is_skipped` gains the pile, by the class's path as it knows a character (DL6). What the taker's line is, and whether the command's own *You get …* line to the taker stays beside it, are choices at STOPP 0. A getter with no `currency` handler is refused in `at_pre_get`.
- **Testing:** through the command, from a room and from a body: the wallet rises by the sum, the pile is gone, the audit is `ok`; the taker's line holds the sum and the room's does not; a stranger inside the grace is refused by the body's lock with the body's line, and the owner is not (DL7 (1)); P4's character takes the pile; `carried_enc` is the same with a pile in the contents and without; a `give`-typed and a `teleport`-typed move into a character are refused.
- **Red before green:** P4, against DL-T2's code.
- **Mutations (DLM9–DLM12):** the pile not deleted after the transfer; the sum in the room's line; `_is_skipped` not knowing the pile; `at_pre_move` admitting a character for any `move_type`.
- **In-game check:** a pile made and filled by `py` on the floor, taken with `get coins`; `wallet` before and after.
- **Commit:** `feat(coin): taking a pile makes it wallet, and coin weighs nothing (DL3, DL6, DL8)`

---

## 7. Component B — The death

### Task DL-T4 — A death fills a pile
- **Goal:** a character who dies with coin leaves it in the body as a pile and rises with an empty wallet.
- **Dependencies:** DL-T2. (DL-T3 is taken first by number; this task does not read it.)
- **Approach:** in `at_character_death()`, where the items go into the body: with a body and a wallet above 0, `create_object(CoinPile, location=corpse)` *(Rev 2: with `home=corpse.location`, DLD2 at DL-T1; a test that a body deleted by another road than `crumble()` leaves the pile on its floor)* — the body is no character, so the receive hook's warning about Attributes does not reach it — stamp `owner`, then `self.currency.transfer_to(pile, self.currency.value)`. Any failure is caught as an item's is: the empty pile is deleted, the coin stays with the character, the failure is logged (DL7 (5)). With no body, nothing is done and the wallet stays. Four prose sites change here (§3): `help death`'s coin sentence, the two docstrings, and `wallet`'s help read against the grace.
- **Testing:** a death with coin: the body holds one pile with the sum, the wallet is 0, the audit is `ok`; a death with an empty wallet: no pile; a death with no room: the wallet untouched; a pile whose creation raises, and a transfer that raises: the wallet untouched, no pile left, the death goes on; `help death` held by its own test, with today's coin sentence gone; the death line unchanged, word for word, unless STOPP 0 changes it.
- **Red before green:** the death with coin, against the code as it is.
- **Mutations (DLM13–DLM15):** the transfer of the sum less one; a pile made for an empty wallet; the failure not caught.
- **In-game check:** a test character with coin is brought to its death by `py`, then `look` at the body, `wallet`, `get coins from body`, `wallet`; a second character is refused inside the grace.
- **Commit:** `feat(coin): a death leaves the wallet in the body as a pile (policy (ii), DL7, DL8)`

### Task DL-T5 — The body leaves what it held
- **Goal:** a body that crumbles leaves its contents in its room, and deletes nothing but itself.
- **Dependencies:** DL-T3, DL-T4.
- **Approach:** in `Corpse.crumble()`, with a room: each held object is moved to the room in place of being deleted; an object that will not move stays in the carcass and so goes to its `home` when the carcass is deleted (P3) — logged, never deleted. With no room: the items are deleted as today and a pile is deleted through its guard, which sweeps it (DL8 (4)). Whether the moves run the hooks (the room's viewers are then pushed, W4.2; the room's sweep ignores an item that arrives, `typeclasses/rooms.py:390`) is read in source at STOPP 0. The room's line says what is true by state (DL8 (2)). The `crumble` line's field is `left`; whether a body with no room still writes `lost` is a choice at STOPP 0. Three prose sites change here (§3).
- **Testing:** in `tests/test_corpse_expiry.py`: a body with items and a pile crumbles — all of them are in the room, none is deleted, the audit is `ok`, no `sweep` line; the pile on the floor is taken by a stranger; an empty body's line names nothing left; a body with no room — the items are gone, the Treasury holds the sum, one `sweep` line; the three callers of `crumble()` (look, harvest, the room's sweep) each leave the contents; a creature's carcass crumbles as before; `help death`'s last sentence held by its test.
- **Red before green:** the body with items, against the code as it is.
- **Mutations (DLM16–DLM19):** one item still deleted; the pile deleted with a room; the *left* clause for an empty body; the no-room body's pile not swept.
- **In-game check:** in a room made for the check, a body with an item and a pile, its clock set past expiry by `py`, looked at; then `look`, `get coins`, `get <item>`.
- **Commit:** `feat(coin): a body that crumbles leaves what it held in the room (DL1, DL8)`

---

## 8. Component C — Close-out

### Task DL-T6 — Protocol, suite and merge
- **Goal:** the slice is on `main`.
- **Approach:** the whole suite on the branch tip, counted first by the runner; the in-game protocol with two characters (a death with coin, the grace, the taking, a body past its expiry, the floor); a merge commit by PR. Whether the merge is tagged is Adam's choice at STOPP 0, as OQ-ML7 was. No database line is needed for an older database: no pile exists in one, and no stored field changes.

### Task DL-T7 — Documentation
- **Goal:** the documents say what was built.
- **Approach:** this document's text follows what was built; the System Map's `CoinPile` node leaves `NOT BUILT` and gains its seam rows (the pile's wallet, the guard, `sweep`); the Source/Sink Ledger loses the body as an item sink and names what replaces it, or that nothing yet does (OQ-DL1); Testing Reference and Evennia Reference (`at_object_delete`'s veto, `at_pre_move`, what `get` does after the move); the Combat Design §4.17 and §7; the slice map's row 10; BACKLOG, searched first for the slice's names in every *Trigger* and *Status* line; the roadmap; the lessons; `AGENTS.md` if a template changed; HANDOFF and README.

---

## 9. Open questions (each with what closes it)

- **OQ-DL1 — What ends an item that lies on a floor.** DL1 takes away the one place an unused item was destroyed. Adam: wear, and weather on what lies out. BACKLOG *Decay for an item that lies* (it was *Per-item corpse decay*). *Closes at:* the design of weather on items, or sooner if the alpha's rooms fill.
- **OQ-DL2 — What a recycled room does with what lies in it.** A pile guards itself if it is deleted, and is sent to its `home` if only its room is (P3); an item is sent home too. Neither is what a recycling should mean. *Closes at:* Stage 6's design of room recycling.

---

## 10. Consequences worth reading twice

1. **A character rises with no coin.** The temple's `work` is the road back, as for a newcomer. A body in a haven stays its owner's for as long as it lies there (HV4), so whoever starves in the Old Temple walks back to their coin.
2. **A body's end in a haven opens what it held to anyone** (DL7 (2)). Before DL it was destroyed there.
3. **The Old Temple's floor will gather what the starved leave.** Nothing takes it away until OQ-DL1 is built. The sweeper NPC decides no deletion (BACKLOG *Ambient sweeper NPC*).
4. **The guard fires when a pile is deleted, not when its container is.** A deleted body or room sends the pile to its `home` (P3). The coin is safe and counted; it is not where anyone will look. DL-T1 chooses the `home`, and OQ-DL2 is the wider question.
5. **`@economy audit` counts piles as holders.** Its number of holders is no longer the number of characters with a wallet, plus the Treasury.
6. **The Treasury sweep is rare.** In ordinary play only a body with no room causes one; otherwise it is staff deleting a pile.
7. **An overloaded looter can take the coin and not the gear** (DL6).
8. **The first cohort meets this before anything can kill them in a fight.** Death today comes from hunger and thirst; no creature attacks before DR. ST3 placed the slice so that the contract is whole before DR's creatures attack.
9. **The policy changed, and says where.** Roadmap Rev 99 carries the two sentences of (ii) that DL1 replaces; the original text stands as history. The Economic Philosophy §5, the Currency decomposition's S4-3 and the two BACKLOG entries follow it in this Rev.

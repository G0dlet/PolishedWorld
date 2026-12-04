# PolishedWorld - Economic Philosophy

> **Rev 6 · 2026-12-04** — one dated note in §5, docs only, in the first half of Stage 5 slice DL's close-out (`docs/PolishedWorld_Coin_Decomposition.md` Rev 8, DL-T7a; merged as `8a00fdd`, PR #41, tagged `alpha-20261204-2`): the warning *Not yet true* is no longer true. Nothing else changes.
> **Rev 5 · 2026-12-04** — **Principle 5's death paragraph follows Stage 5's slice DL** (`docs/PolishedWorld_Coin_Decomposition.md` Rev 1, lock DL1; roadmap Rev 99), docs only. Rev 4 said that coin in a body that crumbles unlooted is transferred to the Treasury. Adam's decision is that it is left where the body lay, with the items, for whoever comes — treasure where someone died. The principle is not changed and is not weakened: Gold still has one exit, and no cleanup path may delete it; the pile itself hands its coin to the Treasury before anything can delete it. The *Not yet true* paragraph says what is now decided and that the code is decomposed, not built. One sentence is added on goods: a body's end no longer destroys them, and what does is still to be built.

> **Rev 4 · 2026-10-17** — **Principle 5 corrected a second time, and this time by the death-consequence policy (roadmap Rev 26).** The intended-behaviour paragraph said Gold *drops to the room*; the shipped death hook and `commands/currency_commands.py` have always said *with the corpse*, and the policy chose the corpse — one container, one lock, one retrieval run. The paragraph now says so, and says who may take it (the owner first, then anyone). The ⚠️ paragraph that followed listed two things to settle when `CoinPile` lands; one of them is settled, as a rule this principle now states outright: **currency is never deleted by any cleanup path** — a `CoinPile` in a crumbling corpse or a recycled room is transferred to the Treasury with a ledger entry, so the single exit holds. The other (`copper` as both metal and coin) is still in `docs/BACKLOG.md`. No other principle changes.

> **Rev 3 · 2026-08-03** — **Stage 4's currency system shipped, and reading this document against it found two places where it overstated itself.** **Principle 4** claimed "no admin-spawned gold"; `MINT_SOURCES` has always contained `admin_correction` alongside `crypto_exchange`. The tag is legitimate — the same door used to repair the door, ledgered and audited identically, never a grant mechanism — but the flat denial was not true of the implementation, and a document that overstates its own guarantee teaches the wrong lesson to whoever proposes the third tag. Now stated honestly, with `BURN_REASONS`' matching pair. **Principle 5** described Gold dropping to the room on death in the present tense; Stage 4 **keeps the wallet through death** (**S4-3**) and the drop needs `CoinPile`, which is Stage 5. Rewritten as intent rather than behaviour, with a pointer to the two BACKLOG entries that must be settled when it lands — the corpse's atomic content delete, which would make a dropped `CoinPile` a second unlogged burn point in direct contradiction of this principle, and the `copper` name collision. **Principle 7**'s promise — item-for-item, item-for-currency, currency-for-currency, any mix — is now mechanically real (Component E), and records the one implementation detail that is visible to design: coin is not an object, so it rides the trade handler as a promise and settles inside `finish()` with the goods.

> **Rev 2 · 2026-07-19** — corrected Principle 5: Gold has exactly ONE permanent exit (exchange back to GameGold), matching Principle 4's single burn point. Removed the erroneous "unlooted corpse decay destroys Gold" claim — currency never weathers; on death it drops to the room and persists until looted or exchanged. Dropped the in-world "deflationary pressure" line that depended on that false sink.
> **Rev 1 · 2026-07-11** — first version; defines the long-term economic philosophy and the principles the economy must never compromise. Sits above the two economy design docs and gives them their *why*.
>
> **Canonical:** `docs/PolishedWorld_Economic_Philosophy.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

## Purpose

PolishedWorld is designed around one principle:

> **Players create the world's value.**

The economy does not exist to generate currency. It exists to turn player effort, knowledge and cooperation into goods and services that other players want. Currency is only there to make that exchange convenient.

This document states the principles. It does not describe implementation — that lives in the two design documents below.

## Where this fits

Read in this order. Philosophy first, then the economy, then the blockchain that plugs into it:

1. `PolishedWorld_Economic_Philosophy.md` — *why* the economy is shaped this way (this document)
2. `PolishedWorld_GameGold_Economy.md` — the economy's design: currency, sources/sinks, faucet, monitoring
3. `GameGold_Design.md` — the external cryptocurrency and bootstrap camp in detail

The order mirrors the architecture: **the economy comes first, the integration second.**

---

## Core Principles

### 1. Players produce everything

Every finished good in the world originates from player activity.

The world provides only raw natural resources — wood, ore, plants, water, animals. Everything past that point (tools, clothing, weapons, food, repairs, transport) is produced by players through gathering, refining, crafting, repairing and trading.

NPC vendors are deliberately excluded from the *production* economy. Where the starting camp offers baseline goods, it does so as a bounded fallback (~10% worse or more expensive than player-crafted), never as a competitor — see `GameGold_Design.md`.

### 2. Value is work

Value is created by useful activity, not by holding currency. The economy is meant to reward:

gathering · refining · crafting · repairing · transport · trade · specialisation.

Passive wealth earns nothing on its own. Time, skill, knowledge and cooperation are the real sources of value; currency only represents that value after the fact.

### 3. Wear is the economic engine

Items are not permanent. Every crafted object follows a lifecycle:

```
resources → craft → use → wear → repair → (eventually) destroyed
```

Wear is not a punishment; it is what keeps the economy alive. It creates continuous demand, a continuous need for crafters, and continuous consumption. Repair extends an item's life but never removes the need for new production. An economy without sinks saturates and dies — wear is the primary sink for goods.

### 4. Gold enters the world at exactly one point

In-game Gold is minted in **one place only: the GameGold exchange.** There is no monster-drop gold, no quest gold, no NPC-vendor gold.

⚠️ **One honest footnote, added when the code shipped (Stage 4).** `MINT_SOURCES` contains two tags, not one: `crypto_exchange` and `admin_correction`. The second exists to repair the *first* when a settlement goes wrong — the same door, used to fix the door. It is ledgered identically, appears in `@economy audit` identically, and is **not** a grant mechanism: no event, reward or compensation may use it. The principle stands, but the sentence "no admin-spawned gold" was never quite true of the implementation, and a document that overstates its own guarantee teaches the wrong lesson to whoever adds the third tag. `BURN_REASONS` carries the same pair for the same reason.

The temple faucet is **not** a second mint. The temple donates GameGold, stakes it, exchanges the staking rewards to Gold, and redistributes *that* Gold to new players for small tasks. Faucet Gold is therefore ordinary exchange-minted Gold that has simply changed hands — no Gold is created from nothing.

```
GameGold (blockchain)
        │  exchange 1:1  ← the ONLY mint point for Gold
        ↓
   in-game Gold
        ↓
   circulates between players
        ↓
   exchanged back to GameGold  ← the ONLY intentional burn
```

A single mint point is what makes the whole economy auditable and keeps it honest: every Gold in the world can be traced back to a real exchange.

### 5. Circulation is not a sink

Most things people call "gold sinks" — food, repairs, rent, fuel — do **not** destroy Gold. They move it. The crafter who repairs your sword receives your Gold; the temple that collects your rent pays it back out as faucet work. Every apparent sink is another player's income, and the Gold keeps circulating.

Gold leaves the game permanently in only **one** way:

- **Exchanged back to GameGold** — it returns to being crypto (intentional, reversible). This is the single true burn, matching the single mint point in Principle 4.

Gold never decays, and unlike goods, currency does **not** weather away.

**Intended behaviour on death:** Gold goes *with the body* — into the character's corpse, alongside the rest of their belongings — and waits there until it is recovered or looted: by the owner alone for a grace window, then by anyone (death-consequence policy, roadmap Rev 26). Carrying wealth therefore holds real risk (you can lose it to whoever finds your remains), there is room for "treasure hunting", and that Gold is *transferred*, never destroyed. The total Gold in existence changes only at the exchange. **When a corpse crumbles unlooted, the coin is left where the body lay,** with everything else it held, for whoever comes next (Stage 5, lock DL1) — a dangerous place keeps the purses of those it killed. **And no cleanup path may delete it:** a pile of coin hands what it holds to the Treasury before anything can delete it, with a line in the activity log — ownerless Gold that would otherwise vanish returns to the temple that funds the faucet; it never becomes a second exit. The goods a body held are left too: a body's end no longer destroys them, and until wear and weather reach what lies on the ground, nothing does.

⚠️ **Not yet true, and deliberately so.** Stage 4 ships the wallet as a single integer on the character and **keeps it through death** (decision **S4-3**). The drop needs `CoinPile` to exist, which is Stage 5. Two things had to be settled when it lands. One is settled (roadmap Rev 26, changed at Rev 99): `PlayerCorpse` deletes **all** contents at expiry, which would have made a dropped `CoinPile` a second, unlogged burn point in direct contradiction of this principle — the rule above (never delete; the Treasury before deletion) is the answer, and the code for it lands with `CoinPile` (`docs/BACKLOG.md`, *`CoinPile` vs the corpse's atomic content delete*). The other is settled too (2026-12-04, lock DL5): a pile is named `coins` and answers to no denomination, so `copper` stays the metal's name alone. Both are decomposed in `docs/PolishedWorld_Coin_Decomposition.md` and not yet built. Until they are, this paragraph describes the destination, not the road. *(Rev 6: built — Stage 5 slice DL, merged as `8a00fdd` (PR #41), tagged `alpha-20261204-2`. The intended behaviour above is how the game behaves: a death leaves the wallet in the body as a pile of coins, and a body that crumbles leaves it on the floor. This warning stands as history.)*

### 6. The cold start is solved without buying crypto

A new player begins with nothing, and the economy is player-to-player — so there must be a way in that does not require buying cryptocurrency. That is the temple faucet's entire reason to exist: a dignified entry point (small paid tasks, not begging), financed by temple staking and routed through the single exchange mint point.

It is deliberately bounded — low reward, cooldowns, and a natural progression that nudges players out of the faucet and into real production and trade. The faucet seeds the economy; it is not meant to sustain anyone.

### 7. Barter is a first-class trading system

Barter is not a fallback for players without money. It is a full trading system, as legitimate as currency, because direct exchange often reflects real economic value better than a price does.

Players must always be free to negotiate:

item-for-item · item-for-currency · currency-for-currency · any mix of items and currency.

The economy must remain fully functional even for players who never touch currency at all.

**Shipped (Stage 4 Component E).** All four shapes work at the trade table: `offer iron sword`, `offer iron sword, 5 silver`, `offer 50 copper`, and coin on both sides at once. Worth knowing *how*, because it is the one place the implementation shape is visible to design: coin is **not** an object. The wallet is a single integer, so the amount is recorded on the trade handler and settled inside `finish()` alongside the goods — a promise while the deal is open, money only when it closes. Nothing about barter privileges currency over goods, which is the point of this principle: the coin line in the offer table sits beside the items, unnumbered, belonging to whoever offered it.

### 8. Ownership is the thread that ties it together

Underneath the surface, almost every economic system is doing the same thing: moving or creating **ownership**.

Crafting creates ownership. Trade and barter transfer it. Repair preserves it. The exchange converts between in-game ownership (Gold) and external ownership (GameGold). Currency is just one instrument for transferring ownership — not the point of the economy.

*(This is a conceptual lens for reasoning about the design, not a mandate for a single unifying class. The systems are mechanically distinct and should stay that way until a real, demonstrated need argues otherwise.)*

---

## GameGold: an integration, not the economy

GameGold is an **external** cryptocurrency with its own independent blockchain. It can be exchanged 1:1 with in-game Gold, and that is the *only* relationship between them.

PolishedWorld's role is narrow and deliberate:

- It **never sells** GameGold or Gold for real money.
- It **never sets** the price — value is whatever the free market decides, including zero.
- It **never acts as a central bank** — it does not mint, burn, or defend GameGold; the blockchain mints GameGold through staking on its own.
- It only operates the Gold ⇄ GameGold exchange.

The point of GameGold is to let value created *inside* the world move to and from the outside world. It is a bridge, not a foundation.

---

## Separation of Concerns

The project is built as four independent domains, in dependency order:

```
Simulation        (time, weather, thermal, survival)
    ↓
Production         (gathering, refining, crafting, repair)
    ↓
Economy            (ownership, trade, barter, currency)
    ↓
External Integrations   (the GameGold blockchain)
```

Dependencies point **downward only**. The blockchain lives exclusively in the External Integrations layer, and no gameplay system may depend directly on blockchain functionality. Simulation does not know Production exists in order to run; Production does not need the Economy to function; the Economy does not need the blockchain to be online.

---

## Gameplay First

Gameplay always outranks external economics.

The GameGold market must never dictate crafting, survival, weather, progression or balance. Those systems are designed to be enjoyable on their own terms. If the crypto market swings, gameplay does not move with it.

> **Design Rule: PolishedWorld must remain a complete, enjoyable sandbox even if GameGold is removed entirely.**

GameGold is an integration. PolishedWorld is the game.

---

## Long-Term Goal

A living economy in which:

- players produce all goods,
- raw resources and finished items both hold value,
- wear creates continuous, honest demand,
- specialists have real professions,
- trade emerges naturally rather than being scripted,
- currency and barter coexist as equals,
- and external value can flow in and out of the world without ever becoming the foundation the game rests on.

The world should be worth living in before a single coin changes hands.

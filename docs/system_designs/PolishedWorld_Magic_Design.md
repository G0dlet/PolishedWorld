# PolishedWorld — Magic Design Notes (Common Magic first, and nobody begins with it: Magic Points that return in sleep, spells learned from other players, `cast` in the timed-action slot, and a first slice for the hearth: Ignite, Warmth and Cauterise)

> **Rev 2 · 2027-01-02** — dated notes, docs only, on `main`, with `docs/PolishedWorld_Hearth_Magic_Decomposition.md` Rev 1 (new), BACKLOG Rev 244, roadmap Rev 167, `docs/system_designs/HANDOFF.md` Rev 82 and README Rev 305: §5's first slice is decomposed. **OQ-MG6 and OQ-MG7 are closed,** and notes stand at MG6, MG10, MG14 and §5. MG14's five minutes for *Cauterise* did not reach the end of a long operation. No decision changes. Nothing is built.
> **Rev 1 · 2027-01-02** — first version, docs only, on `main`, with roadmap Rev 166, `docs/system_designs/HANDOFF.md` Rev 81, BACKLOG Rev 243, the Homunculus note Rev 4 and README Rev 304. The design session of the roadmap's Stage 7, and the twenty-seventh note of the one-system series. Written from one session in Claude Code, one STOPP per reply, each choice taken by Adam as recommended (2027-01-02). Eighteen decisions, MG1–MG18, and eight open questions, OQ-MG1–OQ-MG8. Source read at `main` `5f881c6`. Nothing is built.
> **Canonical:** `docs/system_designs/PolishedWorld_Magic_Design.md` @ G0dlet/PolishedWorld — git wins. If a project-knowledge copy's Rev is lower than the repo's, it's stale.

**Altitude:** design (a stage's first school, before its decomposition).
**Home:** `docs/roadmap.md`, *Stage 7 — Magic*, and *Next*, (c); the queue's *magic* in `docs/system_designs/HANDOFF.md`.
**When to read:** when the hearth slice is built (§5, 1; `docs/PolishedWorld_Hearth_Magic_Decomposition.md`); before any spell is added (MG17); when spell foci (MG15), a magic in the fight (§5, 4) or another school is designed; when something else wants to spend or reserve POW (MG3).
**Labels:** decisions are MG1–MG18, open questions OQ-MG1–OQ-MG8. `MG` followed by a digit, a hyphen or a family letter had no hit in `docs/`, `AGENTS.md`, `CLAUDE.md`, `world/`, `commands/`, `typeclasses/`, `tools/` or `tests/` on 2027-01-02. There is no MGP, MGQ or MGG.

---

## 1. The idea in one paragraph

Somewhere in the Old Temple lie three scrolls that nobody has read. Whoever studies one learns to light wood with no flint, to keep the cold off for a quarter of an hour, or to steady their hands before they mend a wound. It fails more often than not at first, and it empties them; the strength comes back in sleep, on something better than the bare ground. Everyone in the room sees and hears it done. After five good castings they can teach it, and from then on magic in this world is what players have given each other. It eases what the world costs, and never takes the cost away.

---

## 2. Source reading

### 2.1 The book

*Legend* is the core book, *AoL* is *Arms of Legend*; pages are the printed ones.

| Rule | Where |
|---|---|
| Whether everyone has Common Magic, or only those who have studied it, is the Games Master's choice; if it is common, an Adventurer begins with six points of spells | Legend pp. 14, 33, 226 |
| Common Magic is one skill, POW + CHA, for every spell known. A critical costs one Magic Point less, to a minimum of 1; a fumble costs the whole Magnitude and the spell fails | p. 48 |
| Magic Points start at POW, and POW is their ceiling. All return in 12 hours, or in 6 when fully resting, *such as sleeping* | p. 154 |
| At zero Magic Points: a Resilience test. Won, a level of Fatigue; lost, unconscious for 21 − CON minutes | p. 154 |
| Meditation (POW × 2), an Advanced skill, doubles the rate | p. 62 |
| A casting is always seen and heard, within 10 metres times the Magnitude | p. 156 |
| Casting takes half the Magnitude, rounded up, in Combat Actions. No hand need be free but for a Touch spell. A gagged caster fails. A distraction asks for an unopposed Persistence test | p. 157 |
| A spell costs Magic Points equal to its Magnitude | p. 157 |
| A spell is learned from someone who knows it, for money, service or a quest | p. 157 |
| Each Magnitude is learned for itself, a day and an Improvement Roll a point; the ceiling is INT / 3, rounded up | p. 158 |
| A spell with the Trigger trait waits for its event, and fades after five minutes. Two castings of one spell do not stack | p. 159 |
| *Cauterise* p. 161, *Ignite* p. 166, *Warmth* p. 170 | |
| An ordinary failure of Common Magic has no cost written. Sorcery's costs one Magic Point | pp. 48, 156–157; p. 194 |
| Divine Magic needs a cult, a rank, dedicated POW and a temple; its Magnitude is a tenth of the Pact skill | pp. 171–176 |
| Sorcery needs grimoires and two skills; Manipulation gives one point to each begun 10 % | pp. 190–194 |
| No spell asks for an ingredient: *casting spells may only cost Magic Points* | AoL p. 138 |
| A dowsing rod gives +10 % to *Detect* spells, as a focus | AoL p. 10 |
| Sleep on the open ground is not complete rest | AoL, `docs/reference/arms_of_legend.md:146` |
| A symbolic price of one Hit Point to a casting, as an option; other sources of Magic Points, and what bounds them | *Blood Magic* pp. 9–16 |

The Blood Magic PDF is readable text with `pdftotext` at the home machine; `docs/system_designs/HANDOFF.md` said that it was not. *Spirit Magic* was skimmed, not read (§6).

### 2.2 The project at `main` `5f881c6`

- **POW is a static trait** (`typeclasses/characters.py:435`), read by Perception's and Fishing's bases (`world/chargen.py:74`), by Healing's (`world/skill_base.py`) and by a Major Wound's clock (`world/wounds.py`). There are no Magic Points and no Persistence. **No rule reads CHA.**
- **Sleep** (`world/sleep.py`) goes at the book's rate for a body whose player is away and twelve times faster at the keyboard (`SLEEP_SPEED`). `slept(body)` answers how long the sleep has been, in the book's hours, and whether on bedding. **A rested body that has been awake for less than a game hour may not lie down** (`lie_down`), and the sleep of a rested body ends by itself once its time awake is slept off (`_is_over`): neither asks for Magic Points, so a caster who is empty and not tired could not sleep them back (MG5).
- **Knowledge** travels by `teach`, a scroll and a book, and by taking a thing apart. All of it looks a name up in the crafting registry, and five completed crafts give the right to pass it on (`world/knowledge.py`, `_can_transmit`). Healing's skill hangs on a recipe for that reason (Combat Design HL3).
- **The timed-action slot** (`world/timed_actions.py`) holds one action, is broken by a step, by being set upon and by a wound, and pays nothing before its end.
- **Cold** is a count of steps, at most five for a bare and soaked body in winter; each makes hunger and tiredness come 8 % faster, and a fire takes three (`world/thermal.py`, `world/survival_buffs.py`, `typeclasses/fire.py`). The survival tick runs every ten real minutes.
- **A fire** takes two lengths of wood, which are spent, and a flint, which is not; rain and snow stop it in the open (`commands/fire_commands.py:29`).
- **A treatment** takes one to three real minutes and makes its test at the end (`commands/healing_commands.py:102`).
- **The haven and player against player** have one guard, `haven.attack_refusal`, and player against player is closed (`world/haven.py:50`, `:98`).

### 2.3 Evennia 6.1.0

No contrib fits whole. `turnbattle/tb_magic.py` keeps points in `db.mp` and casts inside its own turn handler, and its `rest` fills everything at once. The crafting contrib's example makes spells recipes (`example_recipes.py:341`, `_MagicRecipe`), with spellbook and wand as tools (MG8 says why not).

### 2.4 Prior art

Three searches, of which the results were read and not the pages. **MUDs** teach spells by trainers the game owns; none was found where players are the only source. **RuneQuest 6** has the same school as *folk magic*, weaker than the others and everyone's. **Wurm Online** pays for spells with *favor*, which goods sacrificed at an altar give back: a sink for what players make, and, by a player's guide, a reason to keep extra characters as batteries for one's priest. The lesson slot is Wurm's: points that can be bought or lent make magic a question of how many accounts one has (MG7).

---

## 3. Decisions

Each was put to Adam at a STOPP on 2027-01-02 and taken as recommended.

### The school and the slice

**MG1 — Common Magic first, and nobody begins with it.** Its one skill and simple cost are the smallest way in, and its spells are the *small, practical rites* of `docs/PolishedWorld_Tone_Guide.md`. Magic is learned in play, by characters that exist already too. *Rejected:* the book's six points at creation (magic is everyone's on day one, and nobody needs a teacher); Divine first (gods, cults and ranks that do not exist); Sorcery first (its strength is manipulation, many rules before anything is felt).

**MG2 — The first slice is for the hearth: *Ignite*, *Warmth* and *Cauterise*.** Three forms the rest use again: an effect at once, one that lasts, and a help to the next test. None is aimed at anyone else, so resistance and player against player wait. *Rejected for this slice:* *Heal*, *Endurance* and *Repair* (MG17); *Light*, which waits for darkness; everything for the fight (§5, 4).

### Magic Points

**MG3 — The ceiling is POW, read from POW each time and never stored.** What lowers POW lowers the ceiling by itself, a homunculus's bond first (Homunculus JP-L1).

**MG4 — They return at the book's rate, and twelve times faster in sleep at the keyboard,** as tiredness does. From empty to full, whatever the POW, in real time:

| | On bedding | On bare ground |
|---|---|---|
| Asleep at the keyboard | 7.5 min | 15 min |
| Away | 1.5 h | 3 h |
| Awake in the game | 3 h | 3 h |

Bare ground gives the book's slow rate, since it is not complete rest (AoL), and the bedroll gets a second use. The points are stored with a time and reckoned when asked for; nothing ticks. *Rejected:* twelve times awake too, as healing has it (full in a quarter of an hour for nothing); a slower rate away (time away is sleep, Sleep NID1); a ticker; Meditation now.

**MG5 — Spent points are a reason to sleep.** A rested body may lie down when its points are not full, and sleeps until they are. Without this the rested and empty would gain by logging out, and whoever plays is not to be worse off than whoever does not. The price is hunger, thirst, a worn bedroll and lying helpless.

**MG6 — The last point costs, as in the book,** with its minutes counted in game time: at CON 12, a little over two real minutes and not nine, since a long forced wait falls only on whoever is playing. The player is warned before the last point goes. *(Rev 2: it is the unconsciousness of a wound that lays the body out, with no location and lines of its own; a won Resilience test costs a level of tiredness, as on p. 154. The warning is a refusal that names the word to add. Hearth MHD3, MHD11.)*

**MG7 — Points come from the caster's own body and nothing else.** No draught, crystal or offering, and no giving them away. A death changes them neither way, so that dying refills nobody. They are shown only to one who knows a spell. *Rejected:* blood as fuel, which is a school of its own; anything bought or lent, which makes other characters into batteries (§2.4).

### Learning

**MG8 — Spells travel by `teach`, scroll and book, as a kind of knowledge of their own.** The player learns no new command, and scrolls and books of magic become goods. **Five successful castings give the right to pass one on.** Combat Design HL3 rejected a second kind of knowledge because it would have been for one skill; here it is for a family. *Rejected:* spells as recipes in the crafting registry — no change to `teach`, but magic would turn up in `craft`, in `recipes` and in the crafts' titles.

**MG9 — The first spell brings the skill,** `common_magic` on POW + CHA (p. 48), made when it is first needed as Healing's is, and it grows by use. CHA has its first reader.

**MG10 — Magnitude follows the skill:** a point for each whole 20 %, at least 1 and at most INT / 3 rounded up. One may always cast weaker. *(Rev 2: and does, when no number is given: Magnitude 1. *Ignite* has one strength alone, since the book does not make it Progressive, p. 166. Hearth MHD10.)*

| Common Magic | under 40 % | 40 % | 60 % | 80 % | 100 % |
|---|---|---|---|---|---|
| Highest Magnitude | 1 | 2 | 3 | 4 | 5 |

A departure from p. 158: there are no Improvement Rolls to pay with, and the book's other schools do let strength follow skill (pp. 176, 191). *Rejected:* each Magnitude learned for itself — nobody in the world could teach the second until staff had placed it.

**MG11 — Three scrolls in the Old Temple, one to each spell,** placed once by the seed as the twenty-two there are. The first reader is the first teacher. If the knowledge leaves with a player, staff place another (`reseed_scroll`). One player can take all three, as with recipes; that is left as it is. *Rejected:* a priest or an inscription that teaches everyone (nobody would need another player); a profession at creation (MG1).

### Casting

**MG12 — `cast <spell> [magnitude]` takes the timed-action slot:** five seconds for Magnitude 1–2, ten for 3–4, fifteen for 5 — a round for each of the book's Combat Actions. Hands may be full. A step, or being set upon, breaks it and costs no points. The book's own pace and its Persistence test come with the fight. *Rejected:* an instant effect, which leaves nothing to interrupt.

**MG13 — The test is Common Magic, worse for the tired and the overloaded** (`physical_modifier`).

| Outcome | Costs |
|---|---|
| Critical | the Magnitude less 1, at least 1 |
| Success | the Magnitude |
| Failure | 1 point |
| Fumble | the Magnitude, and nothing happens |

The book is silent on a plain failure; one point is Sorcery's rule (p. 194), and without it one tries for nothing until it works.

**MG14 — What the three do.**
- ***Ignite*** builds or relights a fire as `build fire` does, with no flint. The wood is needed and spent, and rain and snow stop it as they do today. A failure leaves the wood.
- ***Warmth*** takes one step of cold from its caster for each point of Magnitude, for fifteen real minutes. The book's five would fall between two survival ticks as often as not. *Rejected:* all cold gone, the book's wording — clothes and fire would be needless to a caster.
- ***Cauterise*** waits for its caster's next First Aid or Healing test, for five real minutes at most, and gives it +10 % a point. Real minutes, since a treatment takes up to three. *(Rev 2: that is `treat`. `operate` takes two and a half, five or seven and a half, and its test comes last, so the spell would have gone out under the longer ones. The five minutes now run to when the work begins, and the bonus then holds until its test. Hearth MHD16.)*

**MG15 — No ingredients are asked for.** Adam's question at the session: the book asks for none, alchemy is the craft that uses them, and *Ignite* and *Cauterise* already go with goods that are spent. **Spell foci come as a slice of their own:** a made thing that helps one spell by +10 %, as the dowsing rod does, and wears (§5, 2; OQ-MG3). *Rejected:* herbs or tallow to each casting — magic would be one more recipe.

**MG16 — The room sees and hears every casting** (p. 156): what happens, never what the caster knows or has left. All three are allowed in a haven. *Rejected:* a whispered magic that nobody notices.

### What all magic keeps to

**MG17 — Three rules for every spell after these.**
1. **Nothing out of nothing.** No spell makes a thing without a source. Light burns something (Light LG1), and so does a fire (Forest YG6).
2. **Magic eases a cost and never removes it.** *Endurance* gives a whole level of tiredness for one point, and the gauge has five: a night's points at POW 12 would be twelve levels, and sleep would mean nothing. *Heal* does the same to wounds and *Repair* to wear. Each needs a price of its own before it is built (OQ-MG5).
3. **A spell on someone else goes through the guard an attack does,** `haven.attack_refusal`: the haven first, then player against player.

**MG18 — One line in the activity log for each casting:** the spell, the outcome and the cost. It is what answers OQ-MG1.

---

## 4. Source and sink, and what might be misused

| What | Source | Sink |
|---|---|---|
| Magic Points | time, fastest in sleep | every casting, a failed one too |
| Knowledge of a spell | three scrolls, then players | none, as for recipes |
| *Ignite* | — | the wood |
| *Cauterise* | — | the treatment's dressing |
| *Warmth* | — | no goods: points and time |

- **Casting for practice:** each costs at least a point, only a success teaches, and a skill improves at most once in thirty seconds (`improvement_cooldown`). The points are the brake.
- **Ten at once:** the points are taken by one writer and reckoned when read. Two who light one fire: the second is told that it burns, and pays nothing. A fault after the points are taken gives them back.
- **Comfort's three questions (EP2).** The danger: being empty, and asleep to mend it. The refuge: a bed, and the fire that *Ignite* lit. The threshold: a casting that everyone sees.

---

## 5. The order of slices

1. **The hearth:** Magic Points, `cast`, learning and the three spells (MG2–MG14, MG16, MG18). *(Rev 2, 2027-01-02: decomposed, `docs/PolishedWorld_Hearth_Magic_Decomposition.md`, MHD1–MHD19 and MH-T1–MH-T13; until then this said that its decomposition was next. MG15, the foci, is outside it.)*
2. **Foci** (MG15): goods for the crafts to sell, and small.
3. **More everyday spells,** each when something in the game can read it: *Light* with darkness, *Becalm* for sleep, *Mason's Boon* and *Armoursmith's Boon* for crafts. The price of *Heal*, *Endurance* and *Repair* is taken here.
4. **The fight:** Persistence, resistance, casting as a Combat Action, and the spells on a weapon or a missile (BACKLOG *Magic on a projectile*).
5. **The other schools,** each with a note of its own: Divine with the queue's *temples & faith*, Spirit with *haunted places & sacred sites\**, then Sorcery with its enchantments, and Blood Magic.

*Rejected:* the fight as the second slice — the largest, and the one that needs most that is new.

---

## 6. Open questions

- **OQ-MG1 — Is a beginner too weak?** At 24 % about one casting in four succeeds: some three to a full POW of 12. First Aid begins as low, and a failure there costs a dressing. *Trigger:* the hearth slice's playing at home, then the alpha's log (MG18).
- **OQ-MG2 — A ceiling on how many spells one may know.** Common Magic has none; Sorcery has INT (p. 191). Without one the long-lived know everything and need nobody. *Trigger:* the slice that takes the number of spells past a handful (§5, 3).
- **OQ-MG3 — What a focus is, and how it wears.** One to each spell or to each kind, held or worn, worn by the casting or by the success. *Trigger:* slice 2.
- **OQ-MG4 — The public word *low-fantasy*.** The game's listing uses it of the world before magic (Tone Guide §1). *Trigger:* the hearth slice's close-out.
- **OQ-MG5 — The price of *Heal*, *Endurance* and *Repair*** (MG17). *Trigger:* slice 3.
- **OQ-MG6 — `rest` at the keyboard.** *Found while writing, and not put at a STOPP.* The book's fast rate is for the *fully resting*. Sitting down is light activity in `world/sleep.py`, whose `REST` row gives no whole rest. *Leaning: a rest returns points as being awake does, and only sleep is faster.* *Trigger:* the hearth slice's STOPP 0. **Closed (Rev 2, 2027-01-02, Adam): as it leaned.** A rest gives points as being awake does, and only sleep is faster.
- **OQ-MG7 — Which state holds a body that has emptied itself** (MG6). *Found while writing.* A wound's unconsciousness names a location and counts real minutes (`wounds.knock_out`); a collapse ends when tiredness leaves 0. Neither fits as it is. *Trigger:* the same. **Closed (Rev 2, 2027-01-02, Adam): the wound's unconsciousness.** It was ruled out here too strictly: the minutes are converted at the call, and nothing in `world/wounds.py` requires a location. Lines of its own are what it lacks (Hearth MHD3).
- **OQ-MG8 — *Warmth* and the reserve.** Cold costs hunger and tiredness today and harms nobody. If Temperature Design's reserve is built (KP3, KP4), a step of cold is worth more than it was when MG14 was taken. *Trigger:* Adam's decision on the reserve.

---

## 7. Not read, not tried

- Nothing was built or tried in the game. The rates of MG4 are worked out from `TIME_FACTOR` 4 and `SLEEP_SPEED` 12. All numbers here are guesses until the alpha's data.
- *Spirit Magic* and the rest of *Blood Magic* were not read through, nor were Divine Magic's and Sorcery's spells. *Speedart*, which BACKLOG named as unread, was (Legend p. 169): parrying or evading the missile is 5 % harder a point, and its damage 1 higher a point.
- The pages behind §2.4's searches were not opened.

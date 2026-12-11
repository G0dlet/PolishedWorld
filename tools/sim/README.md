# tools/sim — models and probes of the fight

Scripts that were run to put a figure beside a design decision. They are a
record and a workbench, not part of the game: nothing in `world/`,
`typeclasses/`, `commands/`, `server/` or `web/` imports them, the suite's
discovery (`test*.py`) never finds them, and no census reads this folder.

| File | What it is | Run | Decided with it |
| --- | --- | --- | --- |
| `wolf_sim.py` | A rough model of one character against one or two wolves, on the project's own dice (`world/skillcheck.py`, `world/body.py`). **Not the game's code.** | `python3 -I tools/sim/wolf_sim.py .` | Combat Design DR12 (2026-12-05, read at `6abe9ec`) |
| `party.py` | Parties of two to four on the same model; reads `wolf_sim.py` beside it. | `python3 -I tools/sim/party.py .` | Combat Design DR12 |
| `probe_dr1.py` | The game's own `melee.exchange`, `_defence`, pool, hold and `_may_attack`, driven by a loop that mirrors `_beat`; the wolf as an attacker is patched in. | `PROBE_N=150 evennia test --settings settings.py tools.sim.probe_dr1.TestRows.test_22_shield_guarded` | Dangerous Rooms Decomposition DRD4, §4 (2026-12-05, read at `0cd13d6`) |
| `archer_sim.py` | An archer and a wolf a number of steps away; a shield-bearer who holds the wolf and an archer beside it; the same pair with the archer aiming; the bullets a fight takes; and an archer alone with a shield in her other hand. Reads `wolf_sim.py` beside it. **Not the game's code,** and nothing of PJ was built when it ran. | `python3 -I tools/sim/archer_sim.py . [alone\|party\|aim\|spent\|shield]` | Combat Design PJ3, PJ4, PJ8, PJ9 (2026-12-08, read at `d61717c`); `shield`: Projectiles Decomposition PJD11, §4 (2026-12-09, read at `6cccdcf`) |
| `probe_pj_stack.py` | The game's own `get`, `put` and `inventory`, and Evennia's `drop` and `give`, with twenty identical sling bullets: which of them count. The loop that spawns and the prints are the probe's. | `evennia test --settings settings.py tools.sim.probe_pj_stack` | Projectiles Decomposition PJD10, §4 (2026-12-09, read at `6cccdcf`); run again at PJ-T5 and PJ-T6, where its answers change |
| `probe_pj_edge.py` | The game's own exits and every hook they run, `shoot`, the beat, the distance, the warning, `creature_turn.left`, `_pursue` and the walk home, the wolf's prototype; every delayed call the game sets runs from a queue, in the order of its time, on a clock the probe moves. The area, the player's reaction and her body are the probe's; `load` is typed, the game's own since PJ-T19, and each row counts its refusals. | `PROBE_N=200 evennia test --settings settings.py tools.sim.probe_pj_edge.TestRunningInside` (and `TestStepInLooseStepOut`, `TestTheHold`) | Projectiles Decomposition PJ-T18, OQ-PJ4 (2026-12-10, read at `070bbcc`); PJ-T19 (2026-12-11) |
| `probe_pj_shield.py` | A slinger alone a step from the wolf, with no shield and with a target shield in her other hand, on *guarded* and *aggressive*: `archer_sim.py`'s `shield` row asked of the game. `probe_pj_edge.py`'s area, queue and clock; the fight run to its first end on the game's own code, fumbles, p. 141, wear and wounds included. The body is the model's archer's and the probe's. | `PROBE_N=1000 evennia test --settings settings.py tools.sim.probe_pj_shield.TestGuarded` (and `TestAggressive`) | Projectiles Decomposition PJD11, PJ-T24, OQ-PJ6 (2026-12-11, read at `97b7412`) |

## Reading a figure from here

- **A model is not the game.** `wolf_sim.py` said a wolf that Evades never
  bites; `probe_dr1.py`, on the game's own code, found that it bites in nearly
  every fight. Where the two disagree the probe is right, and where there is no
  probe the model's figure is a guess with a method.
- **A model's first answer is traced blow by blow before it is reported.**
  `wolf_sim.py`'s first run had a shield do worse than no shield: a blow that
  had been put off was not moved to the end of the hold.
- **A figure belongs to the commit it was read at.** `probe_dr1.py` patches
  private names of `world/melee.py` and leans on `tests/test_melee_exchange.py`;
  it is expected to break as the fight changes, and is mended only when
  someone wants its figures again. `wolf_sim.py` and `party.py` need only the
  two dice modules.
- **Each docstring says what is modelled and what is left out.** None of them
  has Hero Points; the models have no fumble tables, wear or spear; the
  probe has no leap, prone state or pursuit; `archer_sim.py` has no pursuit,
  no term of core p. 141 and one archer; `probe_pj_stack.py` has no fight at
  all; `probe_pj_edge.py` has one player, no aim and no term of p. 141;
  `probe_pj_shield.py` has one player, no aim and no armour, and reads a
  fight only to its first end.

## Adding one

A new script says, in its docstring: what question it answers, which commit
it was read at, what is the game's own code and what is the script's, what is
left out, and the line that runs it. A row is added to the table above. A
probe that needs the test database is run by its dotted label, as
`probe_dr1.py` is, and is never named `test*.py`.

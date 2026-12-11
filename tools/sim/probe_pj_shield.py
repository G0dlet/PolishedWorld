"""
OQ-PJ6 probe (Projectiles Decomposition PJD11, PJ-T24): a slinger alone
against the wolf, with no shield and with a target shield in her other
hand, on both tactics, on the game's own code at 97b7412.

The question is the model's `shield` row (`archer_sim.py`, Projectiles
Decomposition section 4), asked of the game: how often the wolf goes down,
how many shots she looses, and on *guarded* how many after the wolf is on
her -- what `help shooting` says (PJD14 (2)).

**The game's own code:** everything `probe_pj_edge.py`'s `_Edge` runs --
the exits' `at_traverse` and their hooks, `load` and `shoot` typed, the
warning, `melee.begin`, the beat, the exchange, the leap, the step, the
hold, the pool and `_may_attack` under each setting, `from_hands`, the
shield's parry, the fumble tables, p. 141's rows, the wear of the sling and
the shield, the wounds and what they take from a hand -- and the wolf's
prototype. Every delayed call runs from `_Edge`'s queue on its clock. No
call of the game's is mirrored or turned off.

**The probe's:** the area (`_Edge`'s); the body, as the model's archer has
it -- 11 in every characteristic, Evade 22, no armour, no Hero Points; the
sling in the right hand at 22, 50 or 75, and a new `target_shield` in the
left with *Mace and Shield* at 22, 50 or 75, so that the best style that
names a shield (`_best_shield_style`) parries at that value -- at 22 it is
*Knife*, first in `STYLES` and at the same value; the setting written to
`db.tactics`; `load` typed at Edge of the Woods, a walk `west` into Game
Trail, where the wolf stands with an empty slot and warns, and `shoot wolf`
typed `REACT` seconds later (the model's 2.0); a new sling and shield, 30
bullets, a body whole, her skills as they stood at the start and no lifetime
XP (a skill improves on use, and one fight's gain would follow her into the
next), and a wolf new from its prototype each fight; the rooms swept of what
a fight left on their floors; a fight read until the wolf is down, she is
down, her fight has ended, or `LIMIT` seconds. A death is `_Edge`'s mark.

**A body with three Combat Actions** (`TestThreeGuarded`,
`TestThreeAggressive`): the same, with DEX 15 and INT 11, the sling and the
shield at 50 -- on *guarded* `_may_attack` asks for two left, and a parry
leaves two of three.

**Outcomes:** *wolf* -- the wolf dead or helpless; *her* -- she is dead or
helpless; *sling lost* -- her fight ended with the wolf standing because
she has nothing to shoot with, read by why: *arm* (the hand no longer holds
it) or *broke* (it is held and unusable); *ended* -- her fight ended for
any other reason; *wolf gone* -- the wolf is out of the room; *limit*.
*After it* counts the shots loosed after the wolf's first leap or bite on
her, and the fights with at least one.

**Left out:** the aim, armour, Hero Points, a second body, a wolf that is
hurt or lame at the start, what she would do once her sling is lost (she
stands, her shield parrying), the room's lines to others.

Not a test: the suite's discovery (test*.py) never finds it. Run by label,
one class a process (1 000 fights a cell: an hour or more for each of the
first two, some fifteen minutes for each of the last two):

    PROBE_N=1000 evennia test --settings settings.py tools.sim.probe_pj_shield.TestGuarded
    PROBE_N=1000 evennia test --settings settings.py tools.sim.probe_pj_shield.TestAggressive
    PROBE_N=1000 evennia test --settings settings.py tools.sim.probe_pj_shield.TestThreeGuarded
    PROBE_N=1000 evennia test --settings settings.py tools.sim.probe_pj_shield.TestThreeAggressive

PROBE_TRACE=1 prints the first fight of each row line by line, with the
seconds, before its figures (README: a first answer is traced).
"""
import os
from collections import Counter

from evennia.prototypes.spawner import spawn

from tools.sim.probe_pj_edge import TRACE, _Edge
from world import gear, melee, skill_base

N = int(os.environ.get("PROBE_N", "1000"))
REACT = 2.0             # seconds from her arrival to `shoot wolf` (archer_sim.REACT)
LIMIT = 300.0           # archer_sim.alone's limit
BULLETS = 30
EVADE = 22              # wolf_sim.Player: stat * 2
SHIELD_STYLE = "style_mace_shield"
SLINGS = (22, 50, 75)
SHIELDS = (None, 22, 50, 75)


class _Shield(_Edge):
    """A fight to its end: the sling, perhaps a shield, one setting."""

    TACTICS = None
    STATS = {}          # characteristics other than 11
    POOL = 2
    SHIELDS = SHIELDS

    def setUp(self):
        super().setUp()
        self.shield = None
        me = self.char1
        for key, value in self.STATS.items():
            getattr(me.stats, key).base = value
        self.skills = {key: me.skills.get(key).current for key in me.skills.all()}

    def unlearn(self):
        """Her skills as they stood at the start, and no lifetime XP: a skill
        improves on use (`improve_skill_on_use`), and what one fight taught
        her would follow her into the next."""
        me = self.char1
        for key in list(me.skills.all()):
            if key in self.skills:
                me.skills.get(key).current = self.skills[key]
            else:
                me.skills.remove(key)
        me.attributes.remove("skill_xp")

    def sweep(self):
        """What earlier fights left on the floors, and the old shield."""
        keep = (self.char1, self.wolf)
        for room in (self.den, self.hollow, self.trail, self.edge):
            for obj in list(room.contents):
                if obj in keep or obj.destination is not None:
                    continue
                obj.delete()
        if self.shield is not None and self.shield.pk:
            self.shield.delete()
        self.shield = None

    def trial(self, sling, parry, trace=False):
        """One fight; returns (outcome, shots, shots after the wolf came, seconds)."""
        self.sweep()
        me, wolf = self.fresh(trace)
        self.unlearn()
        self.skill(me, "evade", EVADE)
        self.skill(me, melee.shooting_with(me).style, sling)
        if parry is not None:
            obj = spawn("target_shield")[0]
            obj.location = me
            taken, why = gear.hold(me, obj, "left")
            self.assertTrue(taken, why)                                   # premise
            self.shield = obj
            self.skill(me, SHIELD_STYLE, parry)
            self.assertEqual(melee.fighting_with(me).main, obj)           # premise: the shield parries
            best = melee._best_shield_style(me)
            self.assertEqual(skill_base.value_of(me, best), parry)        # premise: parries at `parry`
        self.assertEqual(melee.pool_size(me), self.POOL)                  # premise: no second hand
        me.db.tactics = self.TACTICS
        short = BULLETS - len(self.carried())
        if short > 0:
            self.bullets(me, short)
        self.load()
        if trace:
            fw = melee.fighting_with(me)
            self.log.append(f"   --  {self.TACTICS}, sling {sling}, shield {parry}: fights with "
                            f"{fw.style} {fw.main}, pool {melee.pool_size(me)}, loaded {melee.loaded(me)}")
        self.walk(self.back, "in")
        t_in = self.now
        self.sleep(REACT)
        self.shoot()
        start = self.now

        def wolf_down():
            return not wolf.pk or wolf.is_helpless()

        def her_down():
            return bool(me.ndb.probe_dead) or me.is_helpless()

        def done():
            return (wolf_down() or her_down() or melee.intent_of(me) is None
                    or wolf.location != self.trail)

        self.until(done, limit=LIMIT)
        shots = self.loosed(t_in)
        came = self.on_me(t_in)
        after = [s for s in shots if came and s[0] >= came[0][0]]
        if wolf_down():
            out = "wolf"
        elif her_down():
            out = "her"
        elif wolf.location != self.trail:
            out = "wolf gone"
        elif melee.intent_of(me) is None:
            if melee.shooting_with(me) is None:
                held = gear.held(me)
                out = ("sling lost, broke" if self.sling.pk and self.sling in held.values()
                       else "sling lost, arm")
            elif not self.carried():
                out = "ended, no bullets"
            else:
                out = "ended"
        else:
            out = "limit"
        return out, len(shots), len(after), self.now - start

    def row(self, sling, parry):
        if TRACE:
            self.trial(sling, parry, trace=True)
            self.first(f"{self.TACTICS}, sling {sling}, shield {parry}")
        rows = [self.trial(sling, parry) for _ in range(N)]
        outs = Counter(r[0] for r in rows)
        after = [r[2] for r in rows]
        label = "no shield" if parry is None else f"shield {parry}"
        print(f"\n{self.TACTICS:<10} pool {self.POOL}  sling {sling}  {label:<9}  wolf down {100 * outs['wolf'] / N:5.1f}"
              f"  shots {sum(r[1] for r in rows) / N:4.2f}  after it {sum(after) / N:4.2f}"
              f" ({100 * sum(1 for a in after if a) / N:.0f}% with one)"
              f"  seconds {sum(r[3] for r in rows) / N:5.1f}  |  {self.spread(outs, N)}")

    def run_sling(self, sling):
        for parry in self.SHIELDS:
            self.row(sling, parry)


class TestGuarded(_Shield):
    TACTICS = melee.GUARDED

    def test_a_sling_22(self):
        self.run_sling(22)

    def test_b_sling_50(self):
        self.run_sling(50)

    def test_c_sling_75(self):
        self.run_sling(75)


class TestAggressive(_Shield):
    TACTICS = melee.AGGRESSIVE

    def test_a_sling_22(self):
        self.run_sling(22)

    def test_b_sling_50(self):
        self.run_sling(50)

    def test_c_sling_75(self):
        self.run_sling(75)


class _ThreeActions(_Shield):
    """DEX 15 and INT 11: three Combat Actions (`body.combat_actions`), as
    a character often has -- the work database's `Tester2` among them."""

    STATS = {"dex": 15, "int": 11}
    POOL = 3
    SHIELDS = (None, 50)


class TestThreeGuarded(_ThreeActions):
    TACTICS = melee.GUARDED

    def test_sling_50(self):
        self.run_sling(50)


class TestThreeAggressive(_ThreeActions):
    TACTICS = melee.AGGRESSIVE

    def test_sling_50(self):
        self.run_sling(50)

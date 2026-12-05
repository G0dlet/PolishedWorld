"""
OQ-DR1 probe (Dangerous Rooms Decomposition DRD4, section 4). The game's own melee code at 0cd13d6 -- exchange,
_defence, the pool, the hold, _may_attack, the wounds' doors -- driven by a
loop that mirrors `_beat` on a clock the probe moves. What is NOT the game's:
the wolf as an attacker (its skill 60, 1D8, size M and Strike Rank +12 are
patched in, a creature having no weapon rows yet), the loop itself, and the
four defence variants. No leap, no prone, no pursuit; Hero Points set to 0.

Not a test: the suite's discovery (test*.py) never finds it. Run by label,
one row set at a time (a whole run is slow):

    PROBE_N=150 evennia test --settings settings.py tools.sim.probe_dr1.TestRows.test_22_shield_guarded
    PROBE_N=100 evennia test --settings settings.py tools.sim.probe_dr1.TestParty.test_3_at_22

PROBE_V picks the wolf's variants by letter (A, G, B, C); default all four
for TestRows and A, B, C for TestParty (a guarded wolf's fights run long).
"""
import os
from random import randint, random
from unittest import mock

from evennia.prototypes.spawner import spawn

from world import melee, gear, wounds, skillcheck
from tests.test_melee_exchange import _Exchange

N = int(os.environ.get("PROBE_N", "100"))
LIMIT = 300.0
REACTION = 5.0


class Probe(_Exchange):
    def setUp(self):
        super().setUp()
        self.wolf = None
        self.biting = False
        self.variant = "A"
        p = self.char1
        for key in ("str", "con", "siz", "int", "pow", "dex", "cha"):
            getattr(p.stats, key).base = 11
        real_fw, real_sv, real_dt, real_size, real_def, real_ow = (
            melee.fighting_with, melee._skill_value, melee._damage_text,
            melee._size, melee._defence, melee.opening_wait)

        def fw(body):
            if body is self.wolf:
                return melee.FightingWith(None, None, None, ())
            return real_fw(body)

        def sv(body, style):
            return 60 if body is self.wolf else real_sv(body, style)

        def dt(weapon):
            return "1D8" if (self.biting and weapon is None) else real_dt(weapon)

        def size(item):
            if self.biting and item is None:
                return melee.SIZES.index("M")
            return real_size(item)

        def defence(defender, weapon):
            if defender is self.wolf and not defender.is_helpless():
                if self.variant == "B":
                    return melee.NONE, None, None
                if self.variant == "C" and melee.actions_left(defender) < 2:
                    return melee.NONE, None, None
            return real_def(defender, weapon)

        def ow(body):
            if body is self.wolf:
                ini = randint(1, 10) + 12
                return max(melee.OPENING_FLOOR,
                           melee.ROUND_SECONDS * (melee.INITIATIVE_TOP - ini) / melee.INITIATIVE_TOP)
            return real_ow(body)

        def died(char, *a, **k):
            char.ndb.probe_dead = True

        for target, new in (("world.melee.fighting_with", fw), ("world.melee._skill_value", sv),
                            ("world.melee._damage_text", dt), ("world.melee._size", size),
                            ("world.melee._defence", defence), ("world.melee.opening_wait", ow)):
            pt = mock.patch(target, side_effect=new)
            pt.start(); self.addCleanup(pt.stop)
        for target in ("world.creature_wounds.delay",):
            pt = mock.patch(target); pt.start(); self.addCleanup(pt.stop)
        pt = mock.patch("typeclasses.characters.Character.at_character_death", died)
        pt.start(); self.addCleanup(pt.stop)
        self.items = []

    def fresh(self, style, shield, armed=True):
        p = self.char1
        for name in ("body_damage", "wound_states", "wound_unconscious", "wound_clocks",
                     "wound_tended", "fought_at", "hero_glancing_off", "tactics"):
            p.attributes.remove(name)
        p.db.hero_points = 0
        for name in ("melee_pool", "melee_hold_until", "melee_surprised_until", "probe_dead"):
            p.nattributes.remove(name)
        p.location = self.room1
        p.traits.fatigue.current = 100
        for obj in self.items:
            if obj.pk:
                obj.delete()
        self.items = []
        p.db.hands = {}
        if armed:
            self.items.append(self.hold(p, "club", value=style))
            if shield:
                self.items.append(self.hold(p, "target_shield", hand="left", value=style))
            st = melee.fighting_with(p).style
            self.skill(p, st, style)
        self.skill(p, "unarmed", style)
        self.skill(p, "evade", 22)
        if self.wolf is not None and self.wolf.pk:
            self.wolf.delete()
        w = spawn("rabbit")[0]
        w.key = "wolf"; w.location = self.room1
        w.evade, w.combat_actions, w.con, w.siz, w.natural_ap = 55, 2, 14, 10, 2
        self.wolf = w
        return p, w

    def step(self, body, target):
        """`_beat`, without the slot, the guard and the lines. Returns next time or None."""
        if body.is_helpless():
            return None
        if body is self.char1 and wounds.out_of_the_fight(body):
            return None
        until = getattr(body.ndb, "melee_hold_until", None)
        if until is not None and until > self.now:
            return until
        if melee._may_attack(body):
            self.biting = body is self.wolf
            try:
                r = melee.exchange(body, target)
            finally:
                self.biting = False
            if r is not None:
                if body is self.wolf:
                    self.bites += 1
                    self.hits += 1 if r.through > 0 else 0
                    if self.first_bite is None:
                        self.first_bite = self.now - self.t0
                else:
                    self.blows += 1
        return self.now + melee.beat_seconds(body)

    def fight(self, style, shield, wolf_tactics, variant, player_tactics, armed=True):
        self.variant = variant
        p, w = self.fresh(style, shield, armed)
        melee.set_tactics(p, player_tactics)
        if wolf_tactics == melee.AGGRESSIVE:
            w.attributes.add("tactics", melee.AGGRESSIVE)
        self.t0 = self.now = self.now + 10_000.0
        self.bites = self.hits = self.blows = 0
        self.first_bite = None
        nxt = {p: self.now + melee.opening_wait(p), w: self.now + REACTION + melee.opening_wait(w)}
        other = {p: w, w: p}
        while True:
            live = [(t, random(), b) for b, t in nxt.items() if t is not None]
            if not live:
                return "none"
            t, _, body = min(live, key=lambda x: (x[0], x[1]))
            if t - self.t0 > LIMIT:
                return "none"
            self.now = t
            nxt[body] = self.step(body, other[body])
            if not w.pk:
                return "wolf dies"
            if p.ndb.probe_dead or p.is_helpless():
                return "player falls"
            if wounds.out_of_the_fight(p):
                nxt[p] = None            # defends, cannot attack (ML14)
            if w.pk and w.is_helpless() and nxt[p] is None:
                return "none"

    def run_row(self, label, **kw):
        tally = {"wolf dies": 0, "player falls": 0, "none": 0}
        bites = hits = blows = 0; secs = 0.0; firsts = []; never = 0
        for _ in range(N):
            out = self.fight(**kw)
            tally[out] += 1
            bites += self.bites; hits += self.hits; blows += self.blows
            secs += self.now - self.t0
            if self.first_bite is None:
                never += 1
            else:
                firsts.append(self.first_bite)
        mean_first = sum(firsts) / len(firsts) if firsts else float("nan")
        print(f"{label:<44} wolf dies {100*tally['wolf dies']/N:5.1f}  player falls {100*tally['player falls']/N:5.1f}"
              f"  none {100*tally['none']/N:5.1f} | bites/fight {bites/N:5.1f} (through {hits/N:4.1f})"
              f"  blows {blows/N:5.1f}  first bite {mean_first:5.1f}s  never bit {100*never/N:4.0f}%  len {secs/N:5.1f}s",
              flush=True)


VARIANTS = (("A aggr, evades", melee.AGGRESSIVE, "A"), ("G guarded, evades", melee.GUARDED, "A"),
            ("B aggr, no defence", melee.AGGRESSIVE, "B"), ("C aggr, evades at 2 CA", melee.AGGRESSIVE, "C"))


def _make(style, shield, ptac, armed=True):
    def test(self):
        print(f"\n--- player style {style}, shield {shield}, armed {armed}, {ptac}; N={N}", flush=True)
        for label, wtac, variant in VARIANTS:
            if label[0] not in os.environ.get("PROBE_V", "AGBC"):
                continue
            self.run_row(label, style=style, shield=shield, wolf_tactics=wtac,
                         variant=variant, player_tactics=ptac, armed=armed)
    return test


class TestRows(Probe):
    test_22_shield_guarded = _make(22, True, melee.GUARDED)
    test_22_shield_aggr = _make(22, True, melee.AGGRESSIVE)
    test_50_shield_guarded = _make(50, True, melee.GUARDED)
    test_50_shield_aggr = _make(50, True, melee.AGGRESSIVE)
    test_22_club_guarded = _make(22, False, melee.GUARDED)
    test_22_unarmed_guarded = _make(22, False, melee.GUARDED, armed=False)


class TestParty(Probe):
    """k players on one wolf; the wolf keeps its target until it falls (DR4, DR5)."""

    def party_fight(self, k, style, variant, wolf_tactics):
        from evennia.utils.create import create_object
        self.variant = variant
        if not hasattr(self, "team"):
            self.team = [self.char1, self.char2]
            for i in range(2):
                c = create_object("typeclasses.characters.Character", key=f"p{i}", location=self.room1)
                c.db.respawn_location = self.room2
                self.team.append(c)
            for c in self.team:
                for key in ("str", "con", "siz", "int", "pow", "dex", "cha"):
                    getattr(c.stats, key).base = 11
            self.kit = {}
        team = self.team[:k]
        if self.wolf is not None and self.wolf.pk:
            self.wolf.delete()
        for p in team:
            for name in ("body_damage", "wound_states", "wound_unconscious", "wound_clocks",
                         "wound_tended", "fought_at", "hero_glancing_off", "tactics"):
                p.attributes.remove(name)
            p.db.hero_points = 0
            for name in ("melee_pool", "melee_hold_until", "melee_surprised_until", "probe_dead"):
                p.nattributes.remove(name)
            p.location = self.room1
            p.traits.fatigue.current = 100
            for obj in self.kit.get(p, ()):
                if obj.pk:
                    obj.delete()
            p.db.hands = {}
            self.kit[p] = [self.hold(p, "club", value=style),
                           self.hold(p, "target_shield", hand="left", value=style)]
            self.skill(p, melee.fighting_with(p).style, style)
            self.skill(p, "evade", 22)
        w = spawn("rabbit")[0]
        w.key = "wolf"; w.location = self.room1
        w.evade, w.combat_actions, w.con, w.siz, w.natural_ap = 55, 2, 14, 10, 2
        if wolf_tactics == melee.AGGRESSIVE:
            w.attributes.add("tactics", melee.AGGRESSIVE)
        self.wolf = w
        self.t0 = self.now = self.now + 10_000.0
        self.bites = self.hits = self.blows = 0
        self.first_bite = None
        nxt = {p: self.now + melee.opening_wait(p) for p in team}
        nxt[w] = self.now + REACTION + melee.opening_wait(w)
        target = team[0]

        def down(p):
            return bool(p.ndb.probe_dead) or p.is_helpless()

        while True:
            live = [(t, random(), b) for b, t in nxt.items() if t is not None]
            if not live:
                return "none", sum(down(p) for p in team)
            t, _, body = min(live, key=lambda x: (x[0], x[1]))
            if t - self.t0 > LIMIT:
                return "none", sum(down(p) for p in team)
            self.now = t
            if body is w:
                if down(target):
                    standing = [p for p in team if not down(p)]
                    if not standing:
                        return "all fall", k
                    target = standing[0]
                nxt[w] = self.step(w, target)
            else:
                if down(body):
                    nxt[body] = None
                else:
                    nxt[body] = self.step(body, w)
            if not w.pk:
                return "wolf dies", sum(down(p) for p in team)
            if all(down(p) for p in team):
                return "all fall", k
            for p in team:
                if not down(p) and wounds.out_of_the_fight(p):
                    nxt[p] = None

    def step(self, body, target):
        if body is not self.wolf:
            if body.is_helpless() or wounds.out_of_the_fight(body):
                return None
            until = getattr(body.ndb, "melee_hold_until", None)
            if until is not None and until > self.now:
                return until
            if melee._may_attack(body):
                if melee.exchange(body, target) is not None:
                    self.blows += 1
            return self.now + melee.beat_seconds(body)
        return super().step(body, target)

    def rows(self, k, style):
        print(f"\n--- {k} players, style {style}, club + shield, guarded; N={N}", flush=True)
        for label, wtac, variant in VARIANTS:
            if label[0] not in os.environ.get("PROBE_V", "ABC"):
                continue
            tally = {"wolf dies": 0, "all fall": 0, "none": 0}
            bites = hits = downs = never = 0; secs = 0.0
            for _ in range(N):
                out, d = self.party_fight(k, style, variant, wtac)
                tally[out] += 1; bites += self.bites; hits += self.hits; downs += d
                secs += self.now - self.t0
                never += self.first_bite is None
            print(f"{label:<26} wolf dies {100*tally['wolf dies']/N:5.1f}  all fall {100*tally['all fall']/N:5.1f}"
                  f"  none {100*tally['none']/N:4.1f} | bites/fight {bites/N:5.1f} (through {hits/N:4.1f})"
                  f"  down/fight {downs/N:4.2f}  never bit {100*never/N:4.0f}%  len {secs/N:5.1f}s", flush=True)

    def test_3_at_22(self):
        self.rows(3, 22)

    def test_2_at_22(self):
        self.rows(2, 22)

    def test_4_at_22(self):
        self.rows(4, 22)

    def test_2_at_50(self):
        self.rows(2, 50)

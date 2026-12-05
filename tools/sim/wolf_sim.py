"""
A rough model of DR's first fight, on the project's own dice
(world/skillcheck.py, world/body.py at 6abe9ec). NOT the game's code: the
creature's turn is not built. What is modelled: beats and pools (CT2, CT4),
guarded tactics (ML12), parry by size, Evade as an opposed test and its
price, the opening by Initiative (ML3), DR6's reaction time, DR10's lying
state, DR11's leap, the Serious and Major Wound rules for a character, a
creature's General Hit Points, its Critical Wound table and its test at 0.
Left out: fumble tables (a fumble is a failure), manoeuvres other than
Maximise Damage on a critical and Bypass Parry, weapon wear, fatigue,
Hero Points (Glancing Blow), healing.
"""
import sys
from random import randint, choice, random

sys.path.insert(0, sys.argv[1])
from world import skillcheck as sc  # noqa: E402
from world import body  # noqa: E402

ROUND = 5.0
ORDER = {"fumble": 0, "failure": 1, "success": 2, "critical": 3}
SIZES = "SMLHE"
LOCS = (["right_leg"] * 3 + ["left_leg"] * 3 + ["abdomen"] * 3 + ["chest"] * 3
        + ["left_arm"] * 3 + ["right_arm"] * 3 + ["head"] * 2)
VITAL = ("head", "chest", "abdomen")


def d(n):
    return randint(1, n)


class Body:
    def __init__(self, ca, sr):
        self.ca, self.sr = ca, sr
        self.left, self.stamp = ca, 0.0
        self.hold = 0.0
        self.prone_until = 0.0
        self.next = None
        self.out = False     # defeated: senseless, dying, out of the fight

    def size(self):
        return self.ca + self.extra()

    def extra(self):
        return 0

    def beat(self):
        return ROUND / self.size()

    def actions(self, now):
        n = self.size()
        if self.left >= n:
            return n
        return min(n, self.left + int((now - self.stamp) / self.beat()))

    def spend(self, now, count=1):
        have = self.actions(now)
        if have >= self.size():
            self.stamp = now
        else:
            self.stamp += (have - self.left) * self.beat()
        self.left = max(0, have - count)

    def prone(self, now):
        return now < self.prone_until

    def fall(self, now, beats):
        self.spend(now, 1)
        self.prone_until = max(self.prone_until, now + beats * self.beat())

    def opening(self, now):
        ini = d(10) + self.sr
        return now + max(0.5, ROUND * (30 - ini) / 30)


class Player(Body):
    def __init__(self, style, shield, stat=11, ap=0):
        super().__init__(body.combat_actions(stat, stat), body.strike_rank(stat, stat))
        self.style = style
        self.evade = stat * 2
        self.resilience = stat * 2
        self.hp = dict(body.hit_points_max(stat, stat))
        self.max = dict(self.hp)
        self.shield = shield
        self.club = True
        self.bad_legs = 0
        self.wounded = False
        self.ap = ap

    def extra(self):
        return 1 if (self.shield and self.club) else 0

    def mod(self):
        return -20 * self.bad_legs


class Wolf(Body):
    def __init__(self, tactics="guarded"):
        super().__init__(2, 12)
        self.bite, self.evade, self.athletics = 60, 55, 80
        self.hp, self.rating, self.ap, self.resilience = 12, 6, 2, 52
        self.tactics = tactics
        self.leapt = False
        self.defends = True
        self.lame = False


def wolf_table(w, dmg, crit, now):
    row = d(20) - w.ap + (dmg if crit else 0)
    row = max(1, min(20, row))
    stun = row in (8, 9, 10, 11, 12, 13, 14, 17, 18, 19)
    dazed = row in (1, 2, 3, 4, 5, 6, 7, 15, 16)
    if dazed:
        w.hold = max(w.hold, now + d(3) * w.beat())
    if stun:
        w.spend(now, d(3))
    if row in (5, 6, 12, 13, 16):
        w.fall(now, 1)
    if row in (15, 16):
        w.lame = True
    if row in (7, 14) and not sc.skill_check(w.resilience)["success"]:
        w.out = True
    if row in (17, 18, 19) and not sc.skill_check(w.resilience)["success"]:
        w.out = True
    if row == 20:
        w.out = True


def hurt_wolf(w, dmg, crit, now):
    dmg -= w.ap
    if dmg <= 0:
        return
    w.hp -= dmg
    if w.hp <= -w.rating:
        w.out = True
        return
    if dmg > w.rating:
        wolf_table(w, dmg, crit, now)
    if w.hp <= 0 and not sc.skill_check(w.resilience)["success"]:
        w.out = True


def hurt_player(p, dmg, made, now):
    loc = choice(LOCS)
    dmg -= p.ap
    if dmg <= 0:
        return
    p.hp[loc] -= dmg
    p.wounded = True
    hp, top = p.hp[loc], p.max[loc]
    if hp > 0:
        return
    resisted = sc.opposed_against(made, p.resilience, p.mod())["resisted"]
    if hp <= -top:                       # Major Wound: out of the fight (ML14)
        p.out = True
        return
    p.hold = max(p.hold, now + d(3) * p.beat())   # Serious: no attack 1D3
    if resisted:
        return
    if loc in VITAL:
        p.out = True                      # senseless beside the wolf (DR5)
    elif loc.endswith("leg"):
        p.bad_legs += 1
        p.fall(now, 1)
    elif loc == "right_arm":
        p.club = False
    else:
        p.shield = False


def player_strikes(p, w, now):
    p.spend(now)
    skill = p.style if p.club else 22
    dice = 6 if p.club else 3
    amod = p.mod() + (-20 if p.prone(now) else 0) + (20 if w.prone(now) else 0)
    if w.prone(now) or w.actions(now) < 1 or not w.defends:
        a = sc.skill_check(skill, amod)
        if not a["success"]:
            return
        crit = a["result"] == "critical"
    else:
        w.spend(now)
        w.hold = max(w.hold, now + w.beat())          # Evade's price
        res = sc.opposed_check(skill, w.evade, attacker_mod=amod)
        if res["winner"] != "attacker":
            return
        crit = res["attacker"]["result"] == "critical"
    hurt_wolf(w, dice if crit else d(dice), crit, now)


def wolf_bites(w, p, now):
    w.spend(now)
    amod = (-20 if w.prone(now) else 0) + (20 if p.prone(now) else 0)
    a = sc.skill_check(w.bite, amod)
    item = "L" if p.shield else ("M" if p.club else None)
    stops = 0.0
    dlevel = "failure"
    if p.actions(now) >= 1:
        dmod = p.mod() + (-20 if p.prone(now) else 0)
        if item:
            p.spend(now)
            dlevel = sc.skill_check(p.style, dmod)["result"]
            if ORDER[dlevel] >= 2:
                stops = 1.0               # M or L against the bite's M: all
        elif not p.prone(now):
            p.spend(now)
            p.hold = max(p.hold, now + p.beat())
            if a["success"]:
                r = sc.opposed_against(a, p.evade, dmod)
                if r["resisted"]:
                    return
            else:
                return
    if not a["success"]:
        return
    crit = a["result"] == "critical"
    if stops and ORDER[a["result"]] > ORDER[dlevel]:
        stops = 0.0                       # Bypass Parry, a level won
    dmg = 8 if crit else d(8)
    dmg = int(dmg * (1 - stops))
    if dmg > 0:
        hurt_player(p, dmg, a, now)


def wolf_leaps(w, p, now):
    w.spend(now)
    w.leapt = True
    a = sc.skill_check(w.athletics)
    if not a["success"]:
        return
    if p.actions(now) >= 1 and not p.prone(now):
        p.spend(now)
        skill = p.style if p.shield else p.evade
        if not p.shield:
            p.hold = max(p.hold, now + p.beat())
        if sc.opposed_against(a, skill, p.mod())["resisted"]:
            return
    p.fall(now, d(3) + 1)


def may(b, now, aggressive):
    need = 1 if aggressive else min(2, b.size())
    return b.actions(now) >= need and now >= b.hold


def fight(style, shield, wolves, tactics, leap=True, flee_at=None, limit=300.0, ap=0, defends=True):
    p = Player(style, shield, ap=ap)
    pack = [Wolf(tactics) for _ in range(wolves)]
    for w in pack:
        w.defends = defends
    # DR6: the wolf begins one round after the player comes in; the player
    # goes for the first wolf as soon as it is warned.
    p.next = p.opening(0.0)
    for w in pack:
        w.next = w.opening(ROUND)
    now = 0.0
    while now < limit:
        actors = [(p.next, 0, p)] + [(w.next, i + 1, w) for i, w in enumerate(pack) if not w.out]
        now, _, who = min(actors, key=lambda t: (round(t[0], 6), random()))
        live = [w for w in pack if not w.out]
        if not live:
            return "wolf", now, p
        if who is p:
            if flee_at is not None and p.wounded and not p.prone(now):
                # SR3: one free bite from every wolf with a Combat Action.
                for w in live:
                    if w.actions(now) >= 1 and now >= w.hold:
                        wolf_bites(w, p, now)
                        if p.out:
                            return "player", now, p
                return "fled", now, p
            if now < p.hold:
                p.next = p.hold
                continue
            if may(p, now, False):
                player_strikes(p, live[0], now)
            p.next = now + p.beat()
        else:
            w = who
            if now < w.hold:
                w.next = w.hold
                continue
            if may(w, now, w.tactics == "aggressive"):
                if leap and not w.leapt and not w.lame and not p.prone(now):
                    wolf_leaps(w, p, now)
                else:
                    wolf_bites(w, p, now)
            w.next = now + w.beat()
        if p.out:
            return "player", now, p
        if all(w.out for w in pack):
            return "wolf", now, p
    return "none", now, p


def run(label, n=20000, **kw):
    tally = {"wolf": 0, "player": 0, "fled": 0, "none": 0}
    secs = 0.0
    scarred = 0
    for _ in range(n):
        out, t, p = fight(**kw)
        tally[out] += 1
        secs += t
        if out in ("wolf", "fled") and p.wounded:
            scarred += 1
    print(f"{label:<46} player wins {100*tally['wolf']/n:5.1f}  falls {100*tally['player']/n:5.1f}"
          f"  flees {100*tally['fled']/n:5.1f}  none {100*tally['none']/n:4.1f}"
          f"  hurt-but-alive {100*scarred/n:5.1f}  mean {secs/n:5.1f}s")


if __name__ == "__main__":
    t = "aggressive"
    for defends in (True, False):
        for ap in (0, 2):
            print("--- wolf evades:", defends, "| player's armour", ap)
            run("new (22), club, 1 wolf", n=8000, style=22, shield=False, wolves=1, tactics=t, ap=ap, defends=defends)
            run("new (22), club + shield, 1 wolf", n=8000, style=22, shield=True, wolves=1, tactics=t, ap=ap, defends=defends)
            run("new (22), club + shield, 1 wolf, flees hurt", n=8000, style=22, shield=True, wolves=1, tactics=t, ap=ap, defends=defends, flee_at=1)
            run("trained (50), club + shield, 1 wolf", n=8000, style=50, shield=True, wolves=1, tactics=t, ap=ap, defends=defends)
            run("trained (50), club + shield, 2 wolves", n=8000, style=50, shield=True, wolves=2, tactics=t, ap=ap, defends=defends)
            run("skilled (75), club + shield, 2 wolves", n=8000, style=75, shield=True, wolves=2, tactics=t, ap=ap, defends=defends)
    print("--- wolf does not evade, no leap, armour 0")
    run("new (22), club + shield, 1 wolf", n=8000, style=22, shield=True, wolves=1, tactics=t, leap=False, defends=False)
    run("trained (50), club + shield, 2 wolves", n=8000, style=50, shield=True, wolves=2, tactics=t, leap=False, defends=False)

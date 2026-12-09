"""
PJ's questions, on wolf_sim.py's model (same folder) and the project's own
dice (world/skillcheck.py, world/body.py), read at d61717c. NOT the game's
code: nothing of PJ is built, and every rule below is a lock of Combat
Design 4.19 as the session proposed it, modelled before it was taken.

What it answers
    alone   how many shots an archer looses before a wolf is on her, by
            the number of steps between them, and how the fight ends (PJ3)
    party   a shield-bearer who holds the wolf and an archer the wolf never
            reaches (PJ2 (5)): how often the wolf goes down, with a sling
            (1D8) or a bow (1D6) (PJ3, PJ8)
    aim     the same pair, the archer aiming 0 to 3 beats before every
            shot at the book's bonus (core p. 140) (PJ4)
    spent   the same pair: bullets loosed in a fight, and its length (PJ9)
    shield  an archer alone with a shield in her other hand, on both
            tactics, against the same archer with none (Projectiles
            Decomposition PJD11; added 2026-12-09, read at 6cccdcf)

What is modelled
    a shot is a beat to load and a beat to loose, each a Combat Action; the
    opening is the Initiative (ML3); the wolf warns for a round (DR6), then
    closes one step for each Combat Action, then leaps and bites; the wolf
    Evades a shot, and Evade's price puts off its next attack, not its
    closing; an archer has nothing to parry with and Evades. In `shield`
    she parries the bite with the shield at her best style that names one,
    the shield giving no Combat Action (the sling's style has no second
    hand), and on *guarded* acts only with two Combat Actions left.

What is left out
    ammunition, the terms of core p. 141, a range term, manoeuvres beyond
    wolf_sim.py's, fumbles, wear, Hero Points, pursuit, a second archer,
    firing into a crowd; in `shield`, the shield's wear and its fumbles.

    python3 -I tools/sim/archer_sim.py <path to the repository> [alone|party|aim|spent|shield]
"""
import math
import os
import sys
from random import random

HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "wolf_sim.py")).read().split("if __name__")[0])

SLING, BOW = 8, 6          # the sides of the damage die (core p. 109)
REACT = 2.0                # seconds before the player's one command is in


def shoot(p, w, now, dice):
    """One shot at the wolf: an Evade if it has a Combat Action, else none."""
    p.spend(now)
    amod = p.mod() + (-20 if p.prone(now) else 0) + (-20 if w.prone(now) else 0)
    if w.prone(now) or w.actions(now) < 1 or not w.defends:
        a = sc.skill_check(p.style, amod)
        if not a["success"]:
            return
        crit = a["result"] == "critical"
    else:
        w.spend(now)
        w.ehold = max(w.ehold, now + w.beat())      # Evade's price
        res = sc.opposed_check(p.style, w.evade, attacker_mod=amod)
        if res["winner"] != "attacker":
            return
        crit = res["attacker"]["result"] == "critical"
    hurt_wolf(w, dice if crit else d(dice), crit, now)


def archer(style, stat=11, ap=0):
    a = Player(style, False, stat=stat, ap=ap)
    a.club = False          # nothing to parry with: wolf_bites reads an Evade
    a.loaded, a.aimed = True, 0
    return a


def wolf():
    w = Wolf("aggressive")
    w.ehold = 0.0
    return w


def alone(style, steps, loaded=True, dice=SLING, react=REACT, limit=300.0):
    """An archer and a wolf `steps` away. Returns (outcome, shots before close)."""
    p, w = archer(style), wolf()
    p.loaded = loaded
    p.next, w.next = p.opening(react), w.opening(ROUND)
    dist, shots, before, now = steps, 0, None, 0.0
    while now < limit:
        now, who = min([(p.next, p), (w.next, w)], key=lambda t: (round(t[0], 6), random()))
        if who is p:
            if now < p.hold:
                p.next = p.hold
                continue
            if p.actions(now) >= 1 and not p.prone(now):
                if p.loaded:
                    shoot(p, w, now, dice)
                    p.loaded, shots = False, shots + 1
                else:
                    p.spend(now)
                    p.loaded = True
            p.next = now + p.beat()
        else:
            if now < w.hold:
                w.next = w.hold
                continue
            if dist > 0:
                if w.actions(now) >= 1 and not w.prone(now) and not w.lame:
                    w.spend(now)
                    dist -= 1
                    if dist == 0:
                        before = shots
                w.next = now + w.beat()
            else:
                if now < w.ehold:
                    w.next = w.ehold
                    continue
                if w.actions(now) >= 1:
                    if not w.leapt and not w.lame and not p.prone(now):
                        wolf_leaps(w, p, now)
                    else:
                        wolf_bites(w, p, now)
                w.next = now + w.beat()
        if w.out:
            return "wolf", shots if before is None else before
        if p.out:
            return "player", shots if before is None else before
    return "none", shots if before is None else before


def pair(tank, style, dice=SLING, aim=0, ap=0, limit=600.0):
    """
    A shield-bearer in close combat and an archer at a step's distance; the
    wolf stays on the shield-bearer. Returns (wolf down, shots, seconds).
    """
    p, a, w = Player(tank, True, ap=ap), archer(style), wolf()
    bonus = math.ceil(style / 10)       # the critical range (core p. 140)
    p.next, a.next, w.next = p.opening(0.0), a.opening(REACT), w.opening(ROUND)
    now, shots = 0.0, 0
    while now < limit:
        now, who = min([(p.next, p), (w.next, w), (a.next, a)],
                       key=lambda t: (round(t[0], 6), random()))
        if who is p:
            if now < p.hold:
                p.next = p.hold
                continue
            if may(p, now, False):
                player_strikes(p, w, now)
            p.next = now + p.beat()
        elif who is a:
            if not a.loaded:
                a.spend(now)
                a.loaded = True
            elif a.aimed < aim:
                a.spend(now)
                a.aimed += 1
            else:
                a.style = style + bonus * a.aimed
                shoot(a, w, now, dice)
                a.loaded, a.aimed, shots = False, 0, shots + 1
            a.next = now + a.beat()
        else:
            hold = max(w.hold, w.ehold)
            if now < hold:
                w.next = hold
                continue
            if w.actions(now) >= 1:
                if not w.leapt and not w.lame and not p.prone(now):
                    wolf_leaps(w, p, now)
                else:
                    wolf_bites(w, p, now)
            w.next = now + w.beat()
        if w.out:
            return True, shots, now
        if p.out:
            return False, shots, now
    return False, shots, now


def alone_shield(sling, parry, steps, keep=1, loaded=True, dice=SLING, react=REACT, limit=300.0):
    """
    `alone`, with a shield in the archer's other hand (Projectiles
    Decomposition, section 4): she parries the bite with it at `parry`, her
    best style that names a shield, and shoots at `sling`. No Combat Action
    for the shield: the sling's style has no second hand (ML11).
    """
    p, w = Player(parry, True), wolf()
    p.club = False
    p.loaded = loaded
    p.next, w.next = p.opening(react), w.opening(ROUND)
    dist, shots, now = steps, 0, 0.0
    while now < limit:
        now, who = min([(p.next, p), (w.next, w)], key=lambda t: (round(t[0], 6), random()))
        if who is p:
            if now < p.hold:
                p.next = p.hold
                continue
            if p.actions(now) >= 1 + keep and not p.prone(now):   # guarded keeps one to parry
                if p.loaded:
                    p.style = sling
                    shoot(p, w, now, dice)
                    p.style = parry
                    p.loaded, shots = False, shots + 1
                else:
                    p.spend(now)
                    p.loaded = True
            p.next = now + p.beat()
        else:
            if now < w.hold:
                w.next = w.hold
                continue
            if dist > 0:
                if w.actions(now) >= 1 and not w.prone(now) and not w.lame:
                    w.spend(now)
                    dist -= 1
                w.next = now + w.beat()
            else:
                if now < w.ehold:
                    w.next = w.ehold
                    continue
                if w.actions(now) >= 1:
                    if not w.leapt and not w.lame and not p.prone(now):
                        wolf_leaps(w, p, now)
                    else:
                        wolf_bites(w, p, now)
                w.next = now + w.beat()
        if w.out:
            return "wolf", shots
        if p.out:
            return "player", shots
    return "none", shots


def run_shield(n=8000):
    for sling in (22, 50, 75):
        bare = [alone(sling, 1) for _ in range(n)]
        cells = [f"no shield: wolf down {100 * sum(r[0] == 'wolf' for r in bare) / n:4.1f}"]
        for keep, word in ((1, "guarded"), (0, "aggressive")):
            for parry in (22, 50, 75):
                rows = [alone_shield(sling, parry, 1, keep) for _ in range(n)]
                cells.append(f"{word}, shield at {parry}: {100 * sum(r[0] == 'wolf' for r in rows) / n:4.1f}"
                             f" shots {sum(r[1] for r in rows) / n:3.1f}")
        print(f"sling {sling}, one step:  " + "  ".join(cells))


def run_alone(n=8000):
    for steps in (1, 2, 3):
        for style in (22, 50, 75):
            for loaded in (True, False):
                rows = [alone(style, steps, loaded) for _ in range(n)]
                before = sum(r[1] for r in rows) / n
                down = 100 * sum(r[0] == "wolf" for r in rows) / n
                falls = 100 * sum(r[0] == "player" for r in rows) / n
                print(f"sling, {steps} step(s), style {style}, {'loaded' if loaded else 'unloaded':<8}"
                      f"  shots before close {before:4.2f}  wolf down {down:4.1f}  archer falls {falls:5.1f}")


def run_party(n=8000):
    for ap in (0, 2):
        print("--- the shield-bearer's armour", ap)
        for tank in (22, 50):
            alone_ = 100 * sum(_shield_alone(tank, ap) for _ in range(n)) / n
            cells = [f"alone {alone_:4.1f}"]
            for style in (22, 50, 75):
                cells.append(f"sling {style} {100 * sum(pair(tank, style, ap=ap)[0] for _ in range(n)) / n:4.1f}")
            cells.append(f"bow 50 {100 * sum(pair(tank, 50, dice=BOW, ap=ap)[0] for _ in range(n)) / n:4.1f}")
            print(f"shield {tank}:  " + "  ".join(cells))


def _shield_alone(tank, ap):
    return fight(tank, True, 1, "aggressive", ap=ap)[0] == "wolf"


def run_aim(n=12000):
    for tank in (22, 50):
        for style in (22, 50, 75):
            cells = [f"aim {aim}: {100 * sum(pair(tank, style, aim=aim)[0] for _ in range(n)) / n:4.1f}"
                     for aim in (0, 1, 2, 3)]
            print(f"shield {tank} + sling {style}:  " + "  ".join(cells))


def run_spent(n=10000):
    for tank, style, ap in ((22, 50, 0), (50, 50, 0), (50, 50, 2), (50, 75, 2)):
        won = [r for r in (pair(tank, style, ap=ap) for _ in range(n)) if r[0]]
        shots = sorted(r[1] for r in won)
        print(f"shield {tank} + sling {style}, armour {ap}: won {100 * len(won) / n:4.1f}"
              f"  shots mean {sum(shots) / len(shots):3.1f}  median {shots[len(shots) // 2]}"
              f"  90th {shots[int(len(shots) * .9)]}  seconds {sum(r[2] for r in won) / len(won):4.1f}")


if __name__ == "__main__":
    runs = {"alone": run_alone, "party": run_party, "aim": run_aim, "spent": run_spent,
            "shield": run_shield}
    for name in (sys.argv[2:] or list(runs)):
        print(f"=== {name}")
        runs[name]()

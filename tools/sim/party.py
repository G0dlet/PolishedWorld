"""
Parties against one or two wolves, on wolf_sim.py's model (same folder).
NOT the game's code; see README.md here.

    python3 -I tools/sim/party.py <path to the repository>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'wolf_sim.py')).read().split('if __name__')[0]
exec(src)

def party(n_players, style, ap, wolves=1, defends=True, limit=300.0):
    ps = [Player(style, True, ap=ap) for _ in range(n_players)]
    pack = [Wolf("aggressive") for _ in range(wolves)]
    for w in pack:
        w.defends = defends
        w.next = w.opening(ROUND)
        w.target = None
    for p in ps:
        p.next = p.opening(0.0)
    now = 0.0
    while now < limit:
        up = [p for p in ps if not p.out]
        live = [w for w in pack if not w.out]
        if not live:
            return "wolf", len(ps) - len(up)
        if not up:
            return "party", len(ps)
        actors = [(p.next, p) for p in up] + [(w.next, w) for w in live]
        now, who = min(actors, key=lambda t: (round(t[0], 6), random()))
        if isinstance(who, Player):
            p = who
            if now < p.hold:
                p.next = p.hold; continue
            if may(p, now, False):
                player_strikes(p, live[0], now)
            p.next = now + p.beat()
        else:
            w = who
            if now < w.hold:
                w.next = w.hold; continue
            if w.target is None or w.target.out:      # DR5: a standing prey first
                w.target = up[0]; w.leapt = False
            if may(w, now, True):
                t = w.target
                if not w.leapt and not w.lame and not t.prone(now):
                    wolf_leaps(w, t, now)
                else:
                    wolf_bites(w, t, now)
            w.next = now + w.beat()
    return "none", 0

def run(label, n=5000, **kw):
    win = lost = 0; down = {}
    for _ in range(n):
        out, d_ = party(**kw)
        if out == "wolf":
            win += 1; down[d_] = down.get(d_, 0) + 1
        elif out == "party":
            lost += 1
    dist = "  ".join(f"{k} down {100*v/n:4.1f}" for k, v in sorted(down.items()))
    print(f"{label:<44} wolf dies {100*win/n:5.1f} ({dist})  all fall {100*lost/n:5.1f}")

for style, ap in ((22, 0), (22, 2), (50, 2)):
    for k in (2, 3, 4):
        run(f"{k} players, style {style}, shield, armour {ap}, 1 wolf", n_players=k, style=style, ap=ap)
run("3 players, style 50, shield, armour 2, 2 wolves", n_players=3, style=50, ap=2, wolves=2)
run("4 players, style 50, shield, armour 2, 2 wolves", n_players=4, style=50, ap=2, wolves=2)

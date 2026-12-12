"""
OQ-PJ4 probe (Projectiles Decomposition PJD12, PJ-T18; Combat Design PJ6):
the edge of a wolf's range, on the game's own code at 070bbcc.

Three questions, each with its figures:

1. A body steps in loaded, looses and steps out, a second and a third time
   (`TestStepInLooseStepOut`): does it gain anything after the first?
2. A body runs from room to room inside the range with a loaded sling
   (`TestRunningInside`): does a pursuer's arrival *close* leave it a shot?
3. A wolf put off by Evade's price, and a body that walks out
   (`TestTheHold`): what does the wolf owe it?

**The game's own code:** the exits' `at_traverse` with every hook it runs
(`Character.at_pre_move` and the free exchange, `Room.at_object_leave` and
`creature_turn.left`, `Room.at_object_receive` and the look); `CmdShoot`;
`melee.begin`, the beat, the exchange, the leap, the step and the hold;
`world/distance.py`; the warning, the pursuit (`_pursue`) and the walk home;
the wolf's prototype. Every delayed call the game sets -- `delay` in
`world.melee`, `world.timed_actions`, `world.creature_turn`,
`world.creature_wounds` and `world.wounds` -- goes into a queue that the
probe empties in the order of its times, on a clock the probe moves
(`melee._now` and `creature_wounds._now` read it). No call of the game's
is mirrored.

**The probe's:** the area -- The Den (home, flagged, *close* as PJ6 (5) has
it), The Hollow and Game Trail (the range, *open*) and Edge of the Woods
(outside), the work database's names; the player, who acts `R` seconds after
what she would see (0.5, 1 and 2) and waits `GAP` seconds at the edge; her
body (11 in every characteristic, the sling's style at 70 as
`tests.test_melee_shot` has it, Evade 30, no Hero Points, ten bullets and a
new sling each trial, a shot wearing the sling); `load` typed before each
step in -- PJ-T19's command since PJ-T19, the mark written by hand before
it -- and each row counts the times it refused, a fight being on her (PJ-T19's
STOPP 0, val 1), and Q2 (d) runs without it; the exit taken by `at_traverse`
directly, past the exit command's lock and signal; the counting, by
wrappers round `melee.exchange`, `melee.leap` and `distance.nearer` that
call the real ones. A death is the death hook patched to a mark.

**Left out:** a second player, Hero Points, the aim (PJ-T20) and p. 141's
terms (PJ-T21); a wolf that lies or is
lame at the start; the room's lines to others.

Not a test: the suite's discovery (test*.py) never finds it. Run by label,
one question at a time (a whole run takes some minutes):

    PROBE_N=200 evennia test --settings settings.py tools.sim.probe_pj_edge.TestStepInLooseStepOut
    PROBE_N=200 evennia test --settings settings.py tools.sim.probe_pj_edge.TestRunningInside
    PROBE_N=200 evennia test --settings settings.py tools.sim.probe_pj_edge.TestTheHold

PROBE_TRACE=1 prints the first trial of each row line by line, with the
seconds, before its figures (README: a first answer is traced).
"""
import heapq
import os
from collections import Counter
from itertools import count
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from commands.melee_commands import CmdLoad, CmdShoot
from tests.test_melee_leave import _accounts
from tests.test_melee_shot import _Shot
from world import creature_turn, creature_wounds, distance, melee, timed_actions

N = int(os.environ.get("PROBE_N", "200"))
TRACE = os.environ.get("PROBE_TRACE") == "1"
REACTIONS = (0.5, 1.0, 2.0)
GAP = 10.0
LIMIT = 20.0            # the longest the player waits for anything
BULLETS = 10
RANGE = ("alpha.range.den", "creature_range")
SPAWN_FLAG = ("creature_spawn", "room_flag")
DELAYED = ("world.melee.delay", "world.timed_actions.delay", "world.creature_turn.delay",
           "world.creature_wounds.delay", "world.wounds.delay")
WOUND_ATTRIBUTES = ("body_damage", "wound_states", "wound_unconscious", "wound_clocks",
                    "wound_tended", "fought_at", "hero_glancing_off", "tactics")
START = 100_000.0


class _Edge(_Shot):
    """The area, the queue, the clock and the counting."""

    BULLETS = BULLETS

    def setUp(self):
        super().setUp()
        self.now = START
        self.queue, self.seq = [], count()
        self.acts, self.log, self.phase = [], [], ""
        self.load_refused = Counter()
        real_exchange, real_leap, real_nearer = melee.exchange, melee.leap, distance.nearer

        def exchange(attacker, target, *args, **kwargs):
            result = real_exchange(attacker, target, *args, **kwargs)
            if result is not None:
                self.acts.append((self.now, self.phase, attacker, "shot" if kwargs.get("how") == melee.HOW_SHOT
                                  else "blow", bool(result.hit)))
            return result

        def leap(attacker, target, *args, **kwargs):
            record = real_leap(attacker, target, *args, **kwargs)
            if record is not None:
                self.acts.append((self.now, self.phase, attacker, "leap", True))
            return record

        def nearer(a, b, *args, **kwargs):
            self.acts.append((self.now, self.phase, a, "step", False))
            return real_nearer(a, b, *args, **kwargs)

        def died(char, *args, **kwargs):
            char.ndb.probe_dead = True

        patches = [mock.patch(target, side_effect=self.later) for target in DELAYED]
        patches += [mock.patch("world.creature_wounds._now", side_effect=lambda: self.now),
                    mock.patch("world.melee.exchange", side_effect=exchange),
                    mock.patch("world.melee.leap", side_effect=leap),
                    mock.patch("world.distance.nearer", side_effect=nearer),
                    mock.patch("typeclasses.characters.Character.at_character_death", died),
                    _accounts(self.char1)]
        for patcher in patches:
            patcher.start()
            self.addCleanup(patcher.stop)

        def room(key):
            obj = create_object(type(self.room1), key=key)
            self.addCleanup(lambda: obj.pk and obj.delete())
            return obj

        def exit_(key, here, there):
            obj = create_object(type(self.exit), key=key, location=here, destination=there)
            self.addCleanup(lambda: obj.pk and obj.delete())
            return obj

        self.den, self.hollow, self.trail, self.edge = (
            room(key) for key in ("The Den", "The Hollow", "Game Trail", "Edge of the Woods"))
        self.den.tags.add(*SPAWN_FLAG)
        for obj in (self.den, self.hollow, self.trail):
            obj.tags.add(*RANGE)
        self.den.db.start_distance = distance.CLOSE
        exit_("south", self.den, self.hollow)
        exit_("north", self.hollow, self.den)
        self.to_trail = exit_("east", self.hollow, self.trail)
        self.to_hollow = exit_("west", self.trail, self.hollow)
        self.out = exit_("east", self.trail, self.edge)
        self.back = exit_("west", self.edge, self.trail)
        me = self.char1
        for key in ("str", "con", "siz", "int", "pow", "dex", "cha"):
            getattr(me.stats, key).base = 11
        self.skill(me, "evade", 30)
        me.msg = self.heard
        self.wolf = None

    # -- the clock -----------------------------------------------------

    def later(self, seconds, callback, *args, **kwargs):
        """Every `delay` the game sets: into the queue, at its time."""
        heapq.heappush(self.queue, (self.now + max(0.0, seconds), next(self.seq), callback, args))
        return None

    def sleep(self, seconds):
        """Every call due before `now + seconds`, in the order of its time."""
        self.until(lambda: False, seconds)

    def until(self, done, limit=LIMIT):
        """The calls one at a time until `done()`; False at `limit` seconds."""
        deadline = self.now + limit
        if done():
            return True
        while self.queue and self.queue[0][0] <= deadline:
            when, _, callback, args = heapq.heappop(self.queue)
            self.now = max(self.now, when)
            callback(*args)
            if done():
                return True
        self.now = deadline
        return False

    def heard(self, text="", *args, **kwargs):
        if self.tracing:
            text = text[0] if isinstance(text, tuple) else str(text)
            if not text.startswith("|c") and not text.startswith("|wExits"):
                self.log.append(f"{self.now - self.t0:7.2f}  {text}")

    # -- a trial ---------------------------------------------------------

    def fresh(self, trace=False):
        """A new wolf, the player whole at the edge, the queue empty."""
        me = self.char1
        if self.wolf is not None and self.wolf.pk:
            self.wolf.delete()
        self.queue = []
        self.acts, self.log, self.phase, self.tracing = [], [], "", trace
        self.now += 1_000.0
        self.t0 = self.now
        for obj in (self.den, self.hollow, self.trail, self.edge):
            obj.nattributes.clear()
        me.nattributes.clear()
        for name in WOUND_ATTRIBUTES:
            me.attributes.remove(name)
        me.db.hero_points = 0
        me.traits.fatigue.current = 100
        if self.sling.pk:
            self.sling.delete()
        me.db.hands = {}
        self.sling = self.launcher(me)          # a shot wears the sling (PJ-T10)
        short = BULLETS - len(self.carried())
        if short > 0:
            self.bullets(me, short)
        me.location = self.edge
        wolf = spawn("wolf")[0]
        wolf.home = self.den
        wolf.location = self.trail
        self.wolf = wolf
        return me, wolf

    def down(self):
        me = self.char1
        return bool(me.ndb.probe_dead) or me.is_helpless() or melee.lies(me)

    def walk(self, exit_, phase):
        """The player walks through `exit_`; True when she is beyond it."""
        if exit_.location != self.char1.location:       # at_traverse does not ask
            raise AssertionError(f"{exit_.key} is not in {self.char1.location}")
        self.phase = phase
        exit_.at_traverse(self.char1, exit_.destination)
        self.phase = ""
        return self.char1.location == exit_.destination

    def shoot(self):
        """`shoot wolf`, typed; True when the command began a fight."""
        me = self.char1
        cmd = CmdShoot()
        cmd.caller = me
        cmd.args = " wolf"
        cmd.func()
        return melee.intent_of(me) is not None

    def load(self):
        """`load`, typed (PJ-T19); a refusal counted by its line."""
        me = self.char1
        cmd = CmdLoad()
        cmd.caller = me
        cmd.args = ""
        with mock.patch.object(me, "msg", side_effect=me.msg) as msg:   # the trace still hears it
            cmd.func()
        line = msg.call_args.args[0] if msg.call_args and msg.call_args.args else None
        if line != melee.LOADS:
            self.load_refused[line] += 1

    def refused(self):
        """The row's refusals of `load`, said and emptied."""
        said = ", ".join(f"{line!r} {k}" for line, k in self.load_refused.items()) or "none"
        self.load_refused = Counter()
        return f" | load refused: {said}"

    def loosed(self, since):
        return [a for a in self.acts if a[0] >= since and a[2] is self.char1 and a[3] == "shot"]

    def on_me(self, since, phase=None):
        """The wolf's bites and leaps on the player since `since`."""
        return [a for a in self.acts if a[0] >= since and a[2] is self.wolf
                and a[3] in ("blow", "leap") and (phase is None or a[1] == phase)]

    def wolf_where(self):
        """Where the wolf stands; away from home, why it has not gone."""
        wolf = self.wolf
        if wolf is None or not wolf.pk:
            return "dead"
        where = {self.den: "den", self.hollow: "hollow", self.trail: "trail",
                 self.edge: "edge"}.get(wolf.location, "?")
        if where == "den":
            return where
        why = ("lying" if melee.lies(wolf) else "lame" if creature_wounds.is_lame(wolf)
               else "helpless" if wolf.is_helpless()
               else "up again" if getattr(wolf.ndb, melee._PRONE, None) is not None else "")
        return f"{where}, {why}" if why else where

    def first(self, label):
        if self.log:
            print(f"\n  trace, {label}:")
            for line in self.log:
                print("   ", line)

    @staticmethod
    def spread(counter, total):
        return "  ".join(f"{k}:{100 * v / total:.0f}%" for k, v in sorted(counter.items()))


class TestStepInLooseStepOut(_Edge):
    """Question 1: in, loose, out -- a first, a second and a third time."""

    def luring(self, reaction, walking_home, scout):
        me, wolf = self.fresh(trace=self.trace_next)
        if walking_home:
            creature_turn.arrived(wolf)         # what play leaves on the trail
        rounds = []
        if scout:
            self.walk(self.back, "in")
            self.sleep(reaction)
            self.walk(self.out, "out")
            self.sleep(GAP)
        for _ in range(3):
            row = {"wolf": False, "shot": False, "bit": 0, "free": 0, "down": False}
            self.load()
            since = self.now
            if not self.walk(self.back, "in"):
                break
            self.sleep(reaction)
            row["wolf"] = wolf.pk and wolf.location == me.location
            if row["wolf"] and self.shoot():
                self.until(lambda: self.loosed(since) or self.down() or not wolf.pk)
                row["shot"] = bool(self.loosed(since))
                if not self.down():
                    self.sleep(reaction)
            if self.down():
                row["down"] = True
                row["bit"] = len(self.on_me(since))
                rounds.append(row)
                break
            gone = self.walk(self.out, "out")
            row["bit"] = len(self.on_me(since))
            row["free"] = len(self.on_me(since, "out"))
            if not gone:
                row["down"] = True
                rounds.append(row)
                break
            self.sleep(1.0)
            row["after"] = self.wolf_where()
            rounds.append(row)
            if not wolf.pk:
                break
            self.sleep(GAP - 1.0)
        return rounds

    def row(self, label, walking_home, scout):
        for reaction in REACTIONS:
            shots, firsts, downs, bites = Counter(), Counter(), 0, 0
            per_round = [Counter() for _ in range(3)]
            after = [Counter() for _ in range(3)]
            self.trace_next = TRACE
            for _ in range(N):
                rounds = self.luring(reaction, walking_home, scout)
                if self.trace_next:
                    self.first(f"{label}, R {reaction}")
                    self.trace_next = False
                shots[sum(r["shot"] for r in rounds)] += 1
                downs += any(r["down"] for r in rounds)
                bites += sum(r["bit"] for r in rounds)
                for i, r in enumerate(rounds):
                    per_round[i]["wolf there"] += bool(r["wolf"])
                    per_round[i]["shot"] += r["shot"]
                    after[i][r.get("after", "down")] += 1
            print(f"{label:<34} R {reaction:3.1f} | shots per luring {self.spread(shots, N)}"
                  f" | went down {100 * downs / N:4.0f}%  bites/luring {bites / N:4.2f}"
                  f"{self.refused()}", flush=True)
            for i in range(3):
                print(f"{'':<34}   round {i + 1}: wolf there {100 * per_round[i]['wolf there'] / N:4.0f}%"
                      f"  shot {100 * per_round[i]['shot'] / N:4.0f}%  wolf 1 s after: {self.spread(after[i], N)}",
                      flush=True)

    def test_a_the_slot_empty(self):
        print(f"\n--- Q1, the wolf on the trail with an empty slot (it warns); N={N}")
        self.row("a: empty slot", walking_home=False, scout=False)

    def test_b_the_walk_home(self):
        print(f"\n--- Q1, the wolf on the trail holding its walk home (HOME_WAIT); N={N}")
        self.row("b: walk home in the slot", walking_home=True, scout=False)

    def test_c_a_step_in_first(self):
        print(f"\n--- Q1, an empty slot, and a step in and out without a shot first; N={N}")
        self.row("c: a step in first", walking_home=False, scout=True)


class TestRunningInside(_Edge):
    """Question 2: a body with a loaded sling, from room to room inside the range."""

    def opened(self, reaction):
        """In from the edge, a shot, and west into The Hollow: the wolf's fight names her."""
        me, wolf = self.fresh(trace=self.trace_next)
        self.load()
        since = self.now
        self.walk(self.back, "in")
        self.sleep(reaction)
        if not self.shoot():
            return None
        self.until(lambda: self.loosed(since) or self.down() or not wolf.pk)
        if self.down() or not wolf.pk or not self.loosed(since):
            return None
        self.sleep(reaction)
        if not self.walk(self.to_hollow, "walk") or self.down():
            return None
        return me, wolf

    def run_on(self, reaction):
        """(a) She walks on each time, `reaction` after she arrives, six walks."""
        start = self.opened(reaction)
        if start is None:
            return None
        me, wolf = start
        since, ways = self.now, (self.to_trail, self.to_hollow)
        walks = 0
        for i in range(6):
            self.sleep(reaction)
            if self.down() or not self.walk(ways[i % 2], "walk"):
                break
            walks += 1
        self.sleep(reaction)
        return {"walks": walks, "free": len(self.on_me(since, "walk")),
                "bit": len(self.on_me(since)), "down": self.down(), "shots": 0}

    def stand(self, reaction):
        """(b) She waits for the wolf, sees it, and shoots: who acts first?"""
        start = self.opened(reaction)
        if start is None:
            return None
        me, wolf = start
        since = self.now
        arrived = self.until(lambda: wolf.location == me.location, LIMIT)
        if not arrived:
            return {"first": "no wolf"}
        came = self.now
        self.load()
        self.sleep(reaction)
        if not self.down():
            self.shoot()
        self.until(lambda: self.loosed(came) or self.on_me(came) or self.down())
        mine, its = self.loosed(came), self.on_me(came)
        if mine and (not its or mine[0][0] <= its[0][0]):
            return {"first": "her shot", "gap": mine[0][0] - came}
        if its:
            return {"first": f"its {its[0][3]}", "gap": its[0][0] - came}
        return {"first": "nothing"}

    def step_back_today(self, reaction):
        """(d) As (c), with no `load` outside a fight: the game before PJ-T19."""
        return self.step_back(reaction, loads=False)

    def step_back(self, reaction, loads=True):
        """(c) Back into the trail, `reaction` after she reaches The Hollow, a shot, west again; three times."""
        start = self.opened(reaction)
        if start is None:
            return None
        me, wolf = start
        since, shots, cycles = self.now, 0, 0
        for _ in range(3):
            self.sleep(reaction)
            if self.down() or not self.walk(self.to_trail, "walk"):
                break
            cycles += 1
            if loads:
                self.load()
            seen = self.until(lambda: wolf.location == me.location, reaction)
            if not seen or self.down():
                continue
            mark = self.now
            if self.shoot():
                self.until(lambda: self.loosed(mark) or self.down() or not wolf.pk)
                shots += bool(self.loosed(mark))
            if self.down() or not wolf.pk:
                break
            self.sleep(reaction)
            if not self.walk(self.to_hollow, "walk"):
                break
        return {"walks": cycles, "free": len(self.on_me(since, "walk")),
                "bit": len(self.on_me(since)), "down": self.down(), "shots": shots}

    def run_rows(self, label, play):
        for reaction in REACTIONS:
            self.trace_next = TRACE
            rows = []
            for _ in range(N):
                rows.append(play(reaction))
                if self.trace_next:
                    self.first(f"{label}, R {reaction}")
                    self.trace_next = False
            kept = [r for r in rows if r is not None]
            n = len(kept) or 1
            if play == self.stand:
                firsts = Counter(r["first"] for r in kept)
                gaps = [r["gap"] for r in kept if "gap" in r and r["first"] == "her shot"]
                its = [r["gap"] for r in kept if "gap" in r and r["first"].startswith("its")]
                print(f"{label:<26} R {reaction:3.1f} | kept {len(kept)}/{N} | first: {self.spread(firsts, n)}"
                      f" | her shot at {sum(gaps) / len(gaps) if gaps else float('nan'):4.1f}s,"
                      f" its act at {sum(its) / len(its) if its else float('nan'):4.1f}s after it came"
                      f"{self.refused()}", flush=True)
            else:
                print(f"{label:<26} R {reaction:3.1f} | kept {len(kept)}/{N} | walks {sum(r['walks'] for r in kept) / n:4.1f}"
                      f"  shots {sum(r['shots'] for r in kept) / n:4.2f}  bites on her {sum(r['bit'] for r in kept) / n:4.2f}"
                      f" (free on a walk {sum(r['free'] for r in kept) / n:4.2f})"
                      f"  went down {100 * sum(r['down'] for r in kept) / n:4.0f}%"
                      f"{self.refused()}", flush=True)

    def test_a_run_on(self):
        print(f"\n--- Q2 (a), she walks on at each arrival, six walks; N={N}")
        self.run_rows("a: walks on", self.run_on)

    def test_b_stand_and_shoot(self):
        print(f"\n--- Q2 (b), she stops, sees the wolf come, and shoots; N={N}")
        self.run_rows("b: stands and shoots", self.stand)

    def test_c_step_back(self):
        print(f"\n--- Q2 (c), she steps back into the room she came from, three times; N={N}")
        self.run_rows("c: steps back", self.step_back)

    def test_d_step_back_today(self):
        print(f"\n--- Q2 (d), as (c) with no load outside a fight (before PJ-T19); N={N}")
        self.run_rows("d: steps back, no load", self.step_back_today)


class TestTheHold(_Edge):
    """Question 3: the wolf Evades her shot, is put off, and she walks out."""

    def held(self, reaction, inside):
        me, wolf = self.fresh(trace=self.trace_next)
        me.location = self.trail
        distance.set_close(me, wolf)
        self.load()
        creature_turn._engage(wolf, me)
        since = self.now
        self.shoot()
        self.until(lambda: self.loosed(since) or self.down() or not wolf.pk)
        if self.down() or not wolf.pk or not self.loosed(since):
            return {"kept": "down or no shot first"}
        until = getattr(wolf.ndb, melee._HOLD, None)
        if until is None or until <= self.now:
            return {"kept": "no hold"}
        self.sleep(reaction)
        held_out = until > self.now
        if not held_out:
            return {"kept": "hold over before she went"}
        exit_ = self.to_hollow if inside else self.out
        gone = self.walk(exit_, "walk")
        row = {"kept": "yes", "free": len(self.on_me(since, "walk")), "gone": gone}
        if not gone:
            return row
        came = self.now
        self.sleep(1.0)
        row["after"] = self.wolf_where()
        if inside:
            self.load()
            if not self.until(lambda: wolf.location == me.location):
                row["first"] = "no wolf"
                return row
            seen = self.now
            row["wolf came"] = seen - came
            self.sleep(reaction)
            if not self.down():
                self.shoot()
            self.until(lambda: self.on_me(seen) or self.loosed(seen) or self.down())
            mine, its = self.loosed(seen), self.on_me(seen)
            row["first"] = ("her shot" if mine and (not its or mine[0][0] <= its[0][0])
                            else f"its {its[0][3]}" if its else "nothing")
            row["wolf act"] = its[0][0] - seen if its else None
        else:
            self.sleep(GAP)
            row["later"] = self.wolf_where()
        return row

    def rows(self, label, inside):
        for reaction in REACTIONS:
            self.trace_next = TRACE
            out = []
            for _ in range(N):
                out.append(self.held(reaction, inside))
                if self.trace_next:
                    self.first(f"{label}, R {reaction}")
                    self.trace_next = False
            why = Counter(r["kept"] for r in out)
            kept = [r for r in out if r["kept"] == "yes"]
            n = len(kept) or 1
            line = (f"{label:<20} R {reaction:3.1f} | kept {len(kept)}/{N} ({self.spread(why, N)})"
                    f" | free bites on the walk {sum(r['free'] for r in kept) / n:4.2f}"
                    f"  wolf 1 s after: {self.spread(Counter(r.get('after', 'not gone') for r in kept), n)}")
            if inside:
                came = [r["wolf came"] for r in kept if r.get("wolf came") is not None]
                acts = [r["wolf act"] for r in kept if r.get("wolf act") is not None]
                line += (f" | it came {sum(came) / len(came) if came else float('nan'):4.1f}s after her,"
                         f" its first bite or leap {sum(acts) / len(acts) if acts else float('nan'):4.1f}s after that;"
                         f" first: {self.spread(Counter(r.get('first', '-') for r in kept), n)}")
            else:
                line += f" | {GAP:.0f} s later: {self.spread(Counter(r.get('later', '-') for r in kept), n)}"
            print(line + self.refused(), flush=True)

    def test_a_inside(self):
        print(f"\n--- Q3 (a), the wolf held by Evade's price, she walks west inside the range; N={N}")
        self.rows("a: walks inside", inside=True)

    def test_b_outside(self):
        print(f"\n--- Q3 (b), the wolf held by Evade's price, she walks east out of the range; N={N}")
        self.rows("b: walks out", inside=False)

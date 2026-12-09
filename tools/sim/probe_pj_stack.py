"""
PJ7 probe (Projectiles Decomposition, section 4): what the game's own `get`,
`drop`, `give`, `put`, `get ... from` and `inventory` do with twenty
identical sling bullets. Read at 6cccdcf, Evennia 6.1.0.

The game's: commands.inventory_commands.CmdGet, CmdPut, CmdInventory; the
`sling_bullet` and `sack` prototypes; the characters' search. Evennia's:
CmdDrop and CmdGive, which the character cmdset does not replace. The
probe's: the loop that spawns the bullets and the prints.

Not a test: the suite's discovery (test*.py) never finds it. Run by label:

    evennia test --settings settings.py tools.sim.probe_pj_stack
"""
from evennia.commands.default.general import CmdDrop, CmdGive
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.inventory_commands import CmdGet, CmdInventory, CmdPut

N = 20


class Probe(EvenniaCommandTest):
    def _bullets(self, where, n=N):
        made = spawn(*(["sling_bullet"] * n))
        for obj in made:
            obj.location = where
        return made

    def _count(self, where):
        return sum(1 for o in where.contents if o.key == "sling bullet")

    def _say(self, label, out):
        print(f"\n--- {label}\n{out}")

    def test_stack(self):
        c, room = self.char1, self.room1
        self._bullets(room)
        self._say("get bullet (20 on the floor)", self.call(CmdGet(), "bullet", caller=c))
        print("carried:", self._count(c), "floor:", self._count(room))
        self._say("get 5 bullet", self.call(CmdGet(), "5 bullet", caller=c))
        print("carried:", self._count(c), "floor:", self._count(room))
        self._say("get 5 bullets", self.call(CmdGet(), "5 bullets", caller=c))
        print("carried:", self._count(c), "floor:", self._count(room))
        for o in list(room.contents):
            if o.key == "sling bullet":
                o.location = c
        self._say("inventory (20 carried)", self.call(CmdInventory(), "", caller=c))
        self._say("drop bullet", self.call(CmdDrop(), "bullet", caller=c))
        print("carried:", self._count(c), "floor:", self._count(room))
        self._say("drop 5 bullets", self.call(CmdDrop(), "5 bullets", caller=c))
        print("carried:", self._count(c), "floor:", self._count(room))
        self._say("give 5 bullets to Char2", self.call(CmdGive(), "5 bullets to Char2", caller=c))
        print("carried:", self._count(c), "char2:", self._count(self.char2))
        sack = spawn("sack")[0]
        sack.location = c
        self._say("put bullet in sack", self.call(CmdPut(), "bullet in sack", caller=c))
        self._say("put 5 bullets in sack", self.call(CmdPut(), "5 bullets in sack", caller=c))
        print("carried:", self._count(c), "sack:", self._count(sack))
        for o in list(c.contents):
            if o.key == "sling bullet":
                o.location = sack
        self._say("get bullet from sack", self.call(CmdGet(), "bullet from sack", caller=c))
        self._say("get 5 bullets from sack", self.call(CmdGet(), "5 bullets from sack", caller=c))
        print("carried:", self._count(c), "sack:", self._count(sack))

    def test_variants(self):
        from evennia.commands.default.general import CmdGet as EngineGet
        c, room = self.char1, self.room1
        self._bullets(c)
        for line in ("5 bullet", "5 sling bullet", "5 sling bullets", "1-bullet"):
            before = self._count(c)
            out = self.call(CmdDrop(), line, caller=c).split("\n")[0]
            print(f"drop {line!r}: {out!r} dropped {before - self._count(c)}")
        before = self._count(c)
        out = self.call(CmdGive(), "5 sling bullets to Char2", caller=c).split("\n")[0]
        print(f"give '5 sling bullets to Char2': {out!r} gave {before - self._count(c)}")
        for line in ("5 sling bullets", "5 bullet", "1-bullet"):
            before = self._count(c)
            out = self.call(EngineGet(), line, caller=c).split("\n")[0]
            print(f"ENGINE get {line!r}: {out!r} got {self._count(c) - before}")
        for line in ("1-bullet", "sling bullet"):
            before = self._count(c)
            out = self.call(CmdGet(), line, caller=c).split("\n")[0]
            print(f"game get {line!r}: {out!r} got {self._count(c) - before}")
        found = c.search("bullet", location=c, stacked=5, quiet=True)
        print("search(stacked=5, quiet):", len(found) if isinstance(found, list) else found)

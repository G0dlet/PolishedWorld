"""
The fight never asks for the class (Close Combat Decomposition ML-T9;
MLD8: the fourth guard beside ML6's three), and it runs in one thread
(ML-T13a; ML6's census (1)), and `web/` does not import it (ML-T14a; ML6's
census (2)), and it names no body by its key (ML-T15; TR3, TR4), and the
slot asks the body as the fight does (Dangerous Rooms DR-T1; DR2, DRD5).

A body answers for itself (`Character` and `Creature` carry the same
readers, tests/test_melee_body.py), so the fight's modules have no reason
to ask which kind of body they hold. This census reads their source and
finds any such question.

WHAT IT READS
-------------
`world/melee.py` and `commands/melee_commands.py`, by name: a missing
file is an ERROR, so a rename cannot leave the census reading nothing.
In their syntax trees it flags `isinstance`, `inherits_from` and
`is_typeclass` as a name (`isinstance(x, C)`), as an attribute
(`utils.inherits_from(...)`, `x.is_typeclass(...)`) and as an import
(`from evennia.utils.utils import inherits_from`). The tree holds no
comments, and a docstring is a string, so prose that names the three --
`world/melee.py`'s own -- is never flagged.

In the same two files and the same way, `thread_breaks` flags ML6's census
(1): `yield` and `yield from`, which would cut the exchange in two calls,
and `repeat` and `TICKER_HANDLER`, as a name, an attribute or an import --
EvAdventure's road, which CT7 turned down.

`fight_imports` reads every `.py` under `web/` for an import of
`world.melee` -- `import world.melee`, `from world.melee import ...` and
`from world import melee` -- since the webclient's code runs in the Portal
and the Server alike, and the fight is the Server's (ML6 (2)). A `web/` with
no Python at all is a failure, so a move cannot leave the census reading
nothing.

`key_reads` flags TR4's census in the same two files: every read of
`.key`, `.name` or `db_key`, wherever it stands -- in an f-string, a
`format`, a `%`, or as the mapping's key, which TR3 forbids as well
(EvAdventure's `combat_base.py:334`). Wider than *no f-string or `format`
takes `.key` or `.name`* by saying so at ML-T15's STOPP 0: the two modules
read neither, and a line names a body through `$You()` and
`names.InSentence`.

`account_reads` holds DR2 in `world/timed_actions.py` and the fight's two
files: every read of `.has_account`, which the body answers through
`may_hold_slot()` instead. In `world/timed_actions.py` the three class
questions are flagged as well, by `class_questions`. Prose that names
`has_account` -- the slot's docstring does -- is a string, never flagged.

WHAT IT DOES NOT READ
---------------------
- `type(x) is ...`, `x.__class__` and `hasattr(target, "natural_ap")` --
  the last is MLD8's own rejected path. The lock names three; a fourth is
  added by saying so.
- Any other module. The fight's commands are in the one module.
- `await` and `async def`: ML6 names three, and a fourth is added by saying
  so; the project has no asynchronous code.
- `delay`: ML-T14's beat schedules with it between exchanges. Inside one,
  `exchange` being one function is what holds ML6 (1).
- Guard (3) of ML6, every beat reads everything again: behaviour, held by
  tests/test_melee_beat.py.
- `get_display_name`, `name_in_sentence` and `sdesc`: other names, each
  the reader's own. And any other module: `Creature.at_death`'s f-string
  takes `name_in_sentence`, and `hunt`'s lines are HQ2's.

    evennia test --settings settings.py tests.test_melee_census
"""

import ast
import pathlib
from unittest import TestCase

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIGHT = ("world/melee.py", "commands/melee_commands.py")
CLASS_QUESTIONS = frozenset({"isinstance", "inherits_from", "is_typeclass"})
THREAD_NAMES = frozenset({"repeat", "TICKER_HANDLER"})


def class_questions(source):
    """Every place `source` names one of CLASS_QUESTIONS, as 'line: text'."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Name) and node.id in CLASS_QUESTIONS:
            found.append(f"{node.lineno}: {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in CLASS_QUESTIONS:
            found.append(f"{node.lineno}: {ast.unparse(node)}")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name.rsplit(".", 1)[-1] in CLASS_QUESTIONS:
                    found.append(f"{node.lineno}: import {alias.name}")
    return sorted(found)


class TestNoClassAsked(TestCase):
    def test_the_fight_asks_for_no_class(self):
        self.assertEqual(
            {rel: class_questions((ROOT / rel).read_text(encoding="utf-8"))
             for rel in FIGHT},
            {rel: [] for rel in FIGHT},
        )

    def test_a_planted_line_is_found(self):
        planted = {
            "if isinstance(target, Creature):\n    pass\n": ["1: isinstance"],
            "ok = utils.inherits_from(target, CHAR)\n": ["1: utils.inherits_from"],
            "from evennia.utils.utils import is_typeclass\n": ["1: import is_typeclass"],
        }
        for source, expected in planted.items():
            with self.subTest(source=source):
                self.assertEqual(class_questions(source), expected)


def thread_breaks(source):
    """Every place `source` yields or names one of THREAD_NAMES, as 'line: text'."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Yield, ast.YieldFrom)):
            found.append(f"{node.lineno}: {type(node).__name__.lower()}")
        elif isinstance(node, ast.Name) and node.id in THREAD_NAMES:
            found.append(f"{node.lineno}: {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in THREAD_NAMES:
            found.append(f"{node.lineno}: {ast.unparse(node)}")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name.rsplit(".", 1)[-1] in THREAD_NAMES:
                    found.append(f"{node.lineno}: import {alias.name}")
    return sorted(found)


class TestOneThread(TestCase):
    def test_the_fight_neither_yields_nor_repeats(self):
        self.assertEqual(
            {rel: thread_breaks((ROOT / rel).read_text(encoding="utf-8"))
             for rel in FIGHT},
            {rel: [] for rel in FIGHT},
            "ML6 (1): the exchange is one synchronous call, and no timer runs "
            "the fight (CT7)",
        )

    def test_a_planted_line_is_found(self):
        planted = {
            "def beat():\n    yield 1\n": ["2: yield"],
            "def beat():\n    yield from steps\n": ["2: yieldfrom"],
            "utils.repeat(5, beat)\n": ["1: utils.repeat"],
            "from evennia import TICKER_HANDLER\n": ["1: import TICKER_HANDLER"],
        }
        for source, expected in planted.items():
            with self.subTest(source=source):
                self.assertEqual(thread_breaks(source), expected)


WEB = ROOT / "web"
FIGHT_MODULE = "world.melee"


def fight_imports(source):
    """Every import in `source` that reaches `world.melee`, as 'line: text'."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == FIGHT_MODULE or alias.name.startswith(FIGHT_MODULE + "."):
                    found.append(f"{node.lineno}: import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module == FIGHT_MODULE or node.module.startswith(FIGHT_MODULE + "."):
                found.append(f"{node.lineno}: from {node.module}")
            elif node.module == "world":
                for alias in node.names:
                    if alias.name == "melee":
                        found.append(f"{node.lineno}: from world import melee")
    return sorted(found)


class TestTheWebDoesNotImport(TestCase):
    def test_the_web_imports_no_fight(self):
        found = {}
        for path in sorted(WEB.rglob("*.py")):
            hits = fight_imports(path.read_text(encoding="utf-8"))
            if hits:
                found[str(path.relative_to(ROOT))] = hits
        self.assertTrue(any(WEB.rglob("*.py")), "web/ holds no Python: the census reads nothing")
        self.assertEqual(found, {}, "ML6 (2): the webclient does not import the fight")

    def test_a_planted_line_is_found(self):
        planted = {
            "import world.melee\n": ["1: import world.melee"],
            "from world.melee import begin\n": ["1: from world.melee"],
            "from world import gear, melee\n": ["1: from world import melee"],
            "from world import gear\n": [],
        }
        for source, expected in planted.items():
            with self.subTest(source=source):
                self.assertEqual(fight_imports(source), expected)


KEY_NAMES = frozenset({"key", "name", "db_key"})


def key_reads(source):
    """Every read of an attribute in KEY_NAMES in `source`, as 'line: text'."""
    return sorted(
        f"{node.lineno}: {ast.unparse(node)}"
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Attribute) and node.attr in KEY_NAMES
    )


class TestNoBodyByKey(TestCase):
    def test_the_fight_reads_no_key_or_name(self):
        self.assertEqual(
            {rel: key_reads((ROOT / rel).read_text(encoding="utf-8")) for rel in FIGHT},
            {rel: [] for rel in FIGHT},
            "TR3: a line names a body through `$You()` and `names.InSentence`, "
            "never by its key, in the text or as the mapping's key",
        )

    def test_a_planted_line_is_found(self):
        planted = {
            'line = f"You strike {target.key}."\n': ["1: target.key"],
            'line = HURT.format(name=defender.name)\n': ["1: defender.name"],
            "mapping = {attacker.key: attacker}\n": ["1: attacker.key"],
            'line = "%s falls" % body.db_key\n': ["1: body.db_key"],
            "text = target.get_display_name(caller)\n": [],
        }
        for source, expected in planted.items():
            with self.subTest(source=source):
                self.assertEqual(key_reads(source), expected)


SLOT = "world/timed_actions.py"
ACCOUNT_NAMES = frozenset({"has_account"})


def account_reads(source):
    """Every read of `.has_account` in `source`, as 'line: text'."""
    return sorted(
        f"{node.lineno}: {ast.unparse(node)}"
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Attribute) and node.attr in ACCOUNT_NAMES
    )


class TestTheSlotAsksTheBody(TestCase):
    def test_the_slot_asks_for_no_class(self):
        self.assertEqual(
            class_questions((ROOT / SLOT).read_text(encoding="utf-8")), [],
            "DR2: the slot asks the body, never its class",
        )

    def test_neither_the_slot_nor_the_fight_reads_has_account(self):
        self.assertEqual(
            {rel: account_reads((ROOT / rel).read_text(encoding="utf-8"))
             for rel in (SLOT,) + FIGHT},
            {rel: [] for rel in (SLOT,) + FIGHT},
            "DR2: who may hold the slot is the body's answer, `may_hold_slot()`",
        )

    def test_a_planted_line_is_found(self):
        planted = {
            "if not char.has_account:\n    pass\n": ["1: char.has_account"],
            "ok = bool(obj.has_account)\n": ["1: obj.has_account"],
            'doc = "every entry point checks has_account"\n': [],
            "if not char.may_hold_slot():\n    pass\n": [],
        }
        for source, expected in planted.items():
            with self.subTest(source=source):
                self.assertEqual(account_reads(source), expected)

"""
The fight never asks for the class (Close Combat Decomposition ML-T9;
MLD8: the fourth guard beside ML6's three), and it runs in one thread
(ML-T13a; ML6's census (1)).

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
- ML6's census (2), `web/` does not import the module: ML-T14's. Its guard
  (3), every beat reads everything again, is behaviour, held by the beat's
  tests.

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

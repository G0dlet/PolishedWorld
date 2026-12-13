"""
The seam checker finds what the System Map's table names (Combat Close-out
Decomposition CO-T1; COD6 (3), OQ-CO3).

`tools/check_seams.py` reports and never gates, so its one way to fail is
to find too little and say nothing -- the fault it was built to remove
(BACKLOG *Runnable seam checker for the System Map*). These tests feed it
short sources and a few table rows and say what it must find, and what it
must not count.

They import nothing of the game, Evennia or Django, and are plain
`unittest.TestCase`s: the suite runs them with everything else, and they
also run in a shell without the game's environment,

    python3 -m unittest tests.test_check_seams

from the repository root.
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tools import check_seams

ROOT = Path(__file__).resolve().parent.parent

WOUNDS = '''\
def damage(char, amount):
    """Hurt `char`."""
    return _write(char, amount)


def damage_of(char):
    return 0


def health_shown(char):
    return 100


def _write(char, amount):
    return amount
'''

HEADER = (
    "## Load-bearing seams\n\n"
    "| Seam | Symbol | Defined in | Consumers (grep target) | Contract |\n"
    "|---|---|---|---|---|\n"
)


def table(*rows):
    """A map holding the seam table with `rows` (each a full `| ... |` line)."""
    return "# Map\n\n" + HEADER + "\n".join(rows) + "\n\n---\n"


def search(token, texts, defined_in=("world/wounds.py",)):
    """The symbol `token` resolves to, and its hits in `texts`."""
    parsed, _failures = check_seams.prepare(texts)
    index = check_seams.Index(parsed, texts)
    symbol = check_seams.resolve(token, defined_in, index.top_level)
    return symbol, check_seams.find(symbol, index)


def where(hits):
    return {(h.path, h.line, h.kind) for h in hits}


def report(map_text, texts):
    rows = check_seams.read_rows(map_text)
    return check_seams.render(rows, texts, [], {"world": len(texts)}, "map")


class TestARow(unittest.TestCase):
    """Every backticked word in *Symbol* is a symbol (CO-T1 STOPP 0, 1)."""

    def test_a_row_with_two_symbols(self):
        (row,) = check_seams.read_rows(table(
            "| Recipe registry | `_RECIPE_CLASSES` / `_load_recipes()` "
            "| `evennia.contrib…crafting.crafting` | `world/knowledge.py` | exact |"))
        self.assertEqual(row.symbols, ("_RECIPE_CLASSES", "_load_recipes()"))
        self.assertEqual(row.defined_in, ("evennia.contrib…crafting.crafting",))
        self.assertEqual((row.number, row.seam), (1, "Recipe registry"))

    def test_the_consumers_column_is_not_the_symbol(self):
        (row,) = check_seams.read_rows(table(
            "| Gate | `_can_transmit(char, name)` | `world/knowledge.py` "
            "| `commands/crafting_commands.py` (`CmdCraft`) | no roll |"))
        self.assertEqual(row.symbols, ("_can_transmit(char, name)",))

    def test_a_row_with_no_symbol_is_kept(self):
        rows = check_seams.read_rows(table(
            "| First | `alpha` | `world/a.py` | x | y |",
            "| Second | nothing named | `world/b.py` | x | y |",
            "| Third | `gamma` | `world/c.py` | x | y |"))
        self.assertEqual([(r.number, r.symbols) for r in rows],
                         [(1, ("alpha",)), (2, ()), (3, ("gamma",))])

    def test_the_columns_are_found_by_their_headers(self):
        text = ("## Load-bearing seams\n\n"
                "| Symbol | Seam | Contract | Defined in |\n|---|---|---|---|\n"
                "| `alpha` | First | `not_a_symbol` | `world/a.py` |\n")
        (row,) = check_seams.read_rows(text)
        self.assertEqual((row.seam, row.symbols, row.defined_in),
                         ("First", ("alpha",), ("world/a.py",)))

    def test_a_bar_inside_backticks_is_not_a_cell_boundary(self):
        (row,) = check_seams.read_rows(table(
            "| Pipe | `a | b` and `alpha` | `world/a.py` | x | y |"))
        self.assertEqual(row.symbols, ("a | b", "alpha"))
        self.assertEqual(row.defined_in, ("world/a.py",))

    def test_no_seam_table_is_a_map_that_cannot_be_read(self):
        with self.assertRaises(check_seams.MapError):
            check_seams.read_rows("# Map\n\nNo table here.\n")

    def test_the_real_map_gives_every_row_a_symbol(self):
        text = (ROOT / check_seams.MAP).read_text(encoding="utf-8")
        rows = check_seams.read_rows(text)
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(row.problem, "", row.seam)
            self.assertTrue(row.symbols, f"row {row.number} ({row.seam}) has no symbol")
            for token in row.symbols:
                self.assertIsNotNone(check_seams.resolve(token, row.defined_in, {}),
                                     f"row {row.number}: {token!r} is not a name")


class TestTheFinder(unittest.TestCase):
    """What counts as a use, and what does not (CO-T1 STOPP 0, 2)."""

    def test_a_call_through_the_module(self):
        _symbol, hits = search("wounds.damage", {
            "world/wounds.py": WOUNDS,
            "world/survival_ticker.py": "from world import wounds\n\n\ndef tick(c):\n"
                                        "    wounds.damage(c, 1)\n",
        })
        self.assertEqual(where(hits), {("world/survival_ticker.py", 5, "use")})

    def test_a_call_through_an_alias_of_the_import(self):
        _symbol, hits = search("wounds.damage", {
            "world/wounds.py": WOUNDS,
            "world/a.py": "import world.wounds as w\nw.damage(c, 1)\n",
            "world/b.py": "from world.wounds import damage as hurt\nhurt(c, 1)\n",
            "world/c.py": "import world.wounds\nworld.wounds.damage(c, 1)\n",
            "world/d.py": "from .wounds import damage\ndamage(c, 1)\n",
        })
        self.assertEqual(where(hits), {
            ("world/a.py", 2, "use"),
            ("world/b.py", 1, "import"), ("world/b.py", 2, "use"),
            ("world/c.py", 2, "use"),
            ("world/d.py", 1, "import"), ("world/d.py", 2, "use"),
        })

    def test_a_read_inside_its_own_module(self):
        symbol, hits = search("_write", {"world/wounds.py": WOUNDS})
        self.assertEqual(symbol.modules, ("world.wounds",))
        self.assertEqual(where(hits), {("world/wounds.py", 3, "use")})

    def test_a_name_a_function_binds_itself_is_not_the_symbol(self):
        _symbol, hits = search("distance.strike", {
            "world/distance.py": "def strike(body, room):\n    _write(room, strike=body.id)\n\n\n"
                                 "def _write(room, strike=None):\n"
                                 "    if strike is not None:\n        room.ndb.x = strike\n\n\n"
                                 "def again(body, room):\n    strike(body, room)\n",
            "world/melee.py": "def f(strike):\n    return strike\n",
        }, defined_in=("world/distance.py",))
        self.assertEqual(where(hits), {("world/distance.py", 11, "use")})

    def test_another_modules_name_is_not_the_symbol(self):
        _symbol, hits = search("distance.start", {
            "world/distance.py": "def start(room):\n    return None\n",
            "world/melee.py": "from world import distance, timed_actions\n"
                              "timed_actions.start(c)\ndistance.start(room)\n",
        }, defined_in=("world/distance.py",))
        self.assertEqual(where(hits), {("world/melee.py", 3, "use")})

    def test_a_name_that_is_a_prefix_of_another(self):
        _symbol, hits = search("wounds.damage", {
            "world/wounds.py": WOUNDS,
            "world/a.py": "from world import wounds\nwounds.damage_of(c)\n"
                          "getattr(wounds, 'damage_of')\n",
        })
        self.assertEqual(hits, [])
        _symbol, hits = search("CurrencyHandler.add", {
            "world/currency.py": "class CurrencyHandler:\n    def add(self, n, source):\n"
                                 "        return n\n",
            "world/a.py": "c.currency.add_all(1)\n",
        }, defined_in=("world/currency.py",))
        self.assertEqual(hits, [])

    def test_a_comment_and_a_docstring_are_not_counted(self):
        source = ('from world import wounds\n\n\ndef f(c):\n'
                  '    """Calls wounds.damage(c, 1); see Character.get_search_result."""\n'
                  '    # wounds.damage(c, 1) and c.get_search_result()\n'
                  '    return None\n')
        _symbol, hits = search("wounds.damage", {"world/wounds.py": WOUNDS, "world/a.py": source})
        self.assertEqual(hits, [])
        _symbol, hits = search("Character.get_search_result", {"world/a.py": source},
                               defined_in=("typeclasses/characters.py",))
        self.assertEqual(hits, [])

    def test_a_subclass(self):
        _symbol, hits = search("MongooseCraftRecipe", {
            "world/crafting_base.py": "class MongooseCraftRecipe:\n    pass\n",
            "world/recipes.py": "from world.crafting_base import MongooseCraftRecipe\n\n\n"
                                "class Bread(MongooseCraftRecipe):\n    pass\n",
            "world/ale.py": "from world import crafting_base\n\n\n"
                            "class Ale(crafting_base.MongooseCraftRecipe):\n    pass\n",
        }, defined_in=("world/crafting_base.py",))
        self.assertEqual(where(hits), {
            ("world/recipes.py", 1, "import"), ("world/recipes.py", 4, "subclass"),
            ("world/ale.py", 4, "subclass"),
        })

    def test_a_subclass_of_a_name_from_outside(self):
        symbol, hits = search("CraftRecipe", {
            "world/a.py": "from evennia.contrib.game_systems import crafting\n\n\n"
                          "class Mine(crafting.CraftRecipe):\n    pass\n",
        }, defined_in=("evennia.contrib…crafting.crafting",))
        self.assertEqual(symbol.modules, ())
        self.assertEqual(where(hits), {("world/a.py", 4, "subclass")})

    STRINGS = ('def f(crafter):\n'
               '    improve = getattr(crafter, "attempt_skill_improvement", None)\n'
               '    if hasattr(crafter, "attempt_skill_improvement"):\n'
               '        setattr(crafter, "attempt_skill_improvement", None)\n')

    def _strings(self):
        return search("attempt_skill_improvement", {"world/crafting_base.py": self.STRINGS},
                      defined_in=("typeclasses/characters.py",))[1]

    def test_the_name_as_a_string_in_getattr(self):
        self.assertIn(("world/crafting_base.py", 2, "getattr"), where(self._strings()))

    def test_the_name_as_a_string_in_hasattr(self):
        self.assertIn(("world/crafting_base.py", 3, "hasattr"), where(self._strings()))

    def test_the_name_as_a_string_in_setattr(self):
        self.assertIn(("world/crafting_base.py", 4, "setattr"), where(self._strings()))

    def test_a_method_is_matched_by_name_with_its_receiver(self):
        symbol, hits = search("CurrencyHandler.add(amount, source)", {
            "world/currency.py": "class CurrencyHandler:\n    def add(self, amount, source):\n"
                                 "        return amount\n",
            "commands/currency_commands.py": "def mint(treasury, tags):\n"
                                             "    treasury.currency.add(5, source='mint')\n"
                                             "    tags.add('x')\n",
        }, defined_in=("world/currency.py",))
        self.assertEqual((symbol.name, symbol.modules), ("add", ()))
        self.assertEqual({(h.path, h.line, h.receiver) for h in hits}, {
            ("commands/currency_commands.py", 2, "treasury.currency"),
            ("commands/currency_commands.py", 3, "tags"),
        })

    def test_a_bare_name_not_at_the_top_of_its_module_is_matched_by_name(self):
        symbol, _hits = search("apply_health_damage", {
            "typeclasses/characters.py": "class Character:\n"
                                         "    def apply_health_damage(self, n):\n        pass\n",
        }, defined_in=("typeclasses/characters.py",))
        self.assertEqual(symbol.modules, ())

    def test_a_bare_name_at_the_top_of_its_module_is_followed_through_it(self):
        symbol, _hits = search("health_shown", {"world/wounds.py": WOUNDS})
        self.assertEqual(symbol.modules, ("world.wounds",))


class TestTheReport(unittest.TestCase):
    """What the report says, and that it never stops early."""

    ROW = "| Damage | `wounds.damage` | `world/wounds.py` | x | y |"

    def test_a_file_that_does_not_parse_is_reported_and_passed_over(self):
        text = report(table(self.ROW), {
            "world/a_broken.py": "def (:\n",
            "world/b_uses.py": "from world import wounds\nwounds.damage(c, 1)\n",
            "world/wounds.py": WOUNDS,
        })
        self.assertIn("NOT PARSED world/a_broken.py", text)
        self.assertIn("world/b_uses.py:2", text)

    def test_a_symbol_with_no_use_is_said_loudly(self):
        text = report(table(self.ROW, "| Lonely | `nothing_calls_me` | `world/a.py` | x | y |"),
                      {"world/wounds.py": WOUNDS, "world/a.py": "def nothing_calls_me():\n    pass\n"})
        self.assertIn("NO USE FOUND: row 2 `nothing_calls_me`", text)

    def test_a_row_with_no_symbol_is_said_loudly(self):
        text = report(table("| Empty | prose only | `world/a.py` | x | y |"), {})
        self.assertIn("NO SYMBOL", text)

    def test_a_definition_outside_python_is_not_walked_and_says_why(self):
        text = report(table(
            "| Panel | `char_snapshot` | `world/client_state.py`, `web/static/pw_char.js` | x | y |",
            "| Registry | `_RECIPE_CLASSES` | `evennia.contrib…crafting.crafting` | x | y |"), {})
        self.assertIn("web/static/pw_char.js: not walked", text)
        self.assertIn("evennia.contrib…crafting.crafting: not walked", text)

    def test_every_package_is_walked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in ("world/a.py", "commands/b.py", "typeclasses/c.py",
                        "server/conf/d.py", "web/e.py", "tests/f.py", "tools/g.py"):
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text("x = 1\n", encoding="utf-8")
            texts, failures, _counts = check_seams.walk(root)
        self.assertEqual(sorted(texts), ["commands/b.py", "server/conf/d.py",
                                         "typeclasses/c.py", "web/e.py", "world/a.py"])
        self.assertEqual(failures, [])

    def _main(self, root, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = check_seams.main(["--root", str(root), *args])
        return status, out.getvalue(), err.getvalue()

    def test_status_is_zero_whatever_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "map.md").write_text(table(self.ROW), encoding="utf-8")
            status, out, _err = self._main(root, "--map", "map.md")
        self.assertEqual(status, 0)
        self.assertIn("NO USE FOUND", out)

    def test_status_is_one_when_the_map_cannot_be_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "map.md").write_text("# Map\n", encoding="utf-8")
            self.assertEqual(self._main(root, "--map", "map.md")[0], 1)
            self.assertEqual(self._main(root, "--map", "missing.md")[0], 1)


if __name__ == "__main__":
    unittest.main()

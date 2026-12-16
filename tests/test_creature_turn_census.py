"""
tests/test_creature_turn_census.py

A creature's turn asks for no class, runs in one thread and names no body by
its key (Dangerous Rooms Decomposition DR-T13; DRD3, DRD5): the census of
tests/test_fight_census.py, read on `world/creature_turn.py`. And DR3's list
of the ways into a room is whole (DR-T15; DRD6): every place that moves
something with no hook is in a table, a body or an item, and every place
that moves a body calls the look.

WHAT IT READS
-------------
`world/creature_turn.py`, by name: a missing file is an ERROR, so a rename
cannot leave the census reading nothing. Its syntax tree is read by the
fight census's own three readers, imported and not copied, so the two
censuses flag the same things:

- `class_questions` -- `isinstance`, `inherits_from` and `is_typeclass`
  (DRD5: the module asks the body, as the fight does, MLD8);
- `thread_breaks` -- `yield`, `yield from`, `repeat` and `TICKER_HANDLER`
  (DR3: no ticker runs; a creature acts by a delayed call);
- `key_reads` -- every read of `.key`, `.name` or `db_key` (TR3, TR4: a
  line names a body through `$You()` and `names.InSentence`; the flight's
  line names its exit through the mapping).

Each has a planted line here, so a reader that stopped finding would fail
in this module and not only in the fight's.

DRD6's table reads the source of `world/`, `typeclasses/`, `commands/` and
`server/` by their syntax trees, so a comment or a docstring that names the
form is not a site:

- `hookless_moves` -- every `.location = ` (an assignment to the attribute)
  and every call with `move_hooks=False`, as `(function, moved)`: the
  enclosing class and function, and what is moved, `ast.unparse`d;
- `SITES` -- each answered *a body* or *an item*. A site the table lacks,
  or one it holds and the source no longer has, fails; a planted line
  proves the reader finds both forms and passes over a comment.
- `calls_the_look` -- a body's site is in a function that calls
  `look_about_soon` (DR3: the hook does not run, so the place calls it).

Barter's and crafting's assignments are Evennia's (`evennia/contrib`), not
in these folders; the items they move are none of the table's.

WHAT IT DOES NOT READ
---------------------
- `delay`: the flight and the walk are set through `timed_actions.start`,
  the look by `delay(0, ...)` itself (DR-T15); neither is a ticker.
- `create_object` and `spawn` with a location: Evennia's `at_first_save`
  calls `at_object_receive` and `at_post_move` for them
  (`objects/objects.py:1975`), so they are hooked.

    evennia test --settings settings.py tests.test_creature_turn_census
"""

import ast
from unittest import TestCase

from tests.test_fight_census import ROOT, class_questions, key_reads, thread_breaks

TURN = "world/creature_turn.py"

# DRD6: the folders read, and the two answers.
FOLDERS = ("world", "typeclasses", "commands", "server")
BODY = "moves a body, and calls the look"
ITEM = "moves an item"

# Read at `0fdf8e4` (DR-T15): the four bodies of DRD6 -- at `0cd13d6` the
# spawn script, the hunt's flight, a death's relocation and a new
# character's arrival -- and the two items. The hunt's flight left the
# table at HR-T2 (HRD7): it walks through the exit with its hooks.
SITES = {
    ("typeclasses/scripts.py", "CreatureSpawnScript._spawn_one", "spawned[0]"): BODY,
    ("typeclasses/characters.py", "Character.at_character_death", "self"): BODY,
    ("world/arrival.py", "arrive", "character"): BODY,
    # The dead body's carried things into its corpse.
    ("typeclasses/characters.py", "Character.at_character_death", "obj"): ITEM,
    # A thing handed over, or set down when the hands are full.
    ("typeclasses/characters.py", "Character.receive_or_set_down", "obj"): ITEM,
}

LOOK = "look_about_soon"


def hookless_moves(source):
    """
    Every `.location = ` and every call with `move_hooks=False` in `source`,
    as a set of `(function, moved)`: the enclosing classes and functions
    joined by dots, and what is moved.
    """
    found = set()

    def visit(node, scope):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            scope = scope + (node.name,)
        where = ".".join(scope)
        if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Attribute) and target.attr == "location":
                    found.add((where, ast.unparse(target.value)))
        if isinstance(node, ast.Call):
            for keyword in node.keywords:
                if keyword.arg == "move_hooks" and isinstance(keyword.value, ast.Constant) \
                        and keyword.value.value is False:
                    func = node.func
                    moved = ast.unparse(func.value) if isinstance(func, ast.Attribute) \
                        else ast.unparse(func)
                    found.add((where, moved))
        for child in ast.iter_child_nodes(node):
            visit(child, scope)

    visit(ast.parse(source), ())
    return found


def calls_the_look(source, function):
    """Whether `function` (dotted, as `hookless_moves` names it) calls the look."""
    def find(node, path):
        if not path:
            return node
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) \
                    and child.name == path[0]:
                return find(child, path[1:])
        return None

    node = find(ast.parse(source), function.split("."))
    return node is not None and any(
        isinstance(call, ast.Call) and (
            (isinstance(call.func, ast.Attribute) and call.func.attr == LOOK)
            or (isinstance(call.func, ast.Name) and call.func.id == LOOK))
        for call in ast.walk(node))


def _sites():
    """Every hookless move in the four folders, as `(file, function, moved)`."""
    found = set()
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).rglob("*.py")):
            rel = path.relative_to(ROOT).as_posix()
            for where, moved in hookless_moves(path.read_text(encoding="utf-8")):
                found.add((rel, where, moved))
    return found


def _source():
    return (ROOT / TURN).read_text(encoding="utf-8")


class TestTheTurnAsksTheBody(TestCase):
    def test_the_turn_asks_for_no_class(self):
        self.assertEqual(class_questions(_source()), [])

    def test_the_turn_neither_yields_nor_repeats(self):
        self.assertEqual(thread_breaks(_source()), [])

    def test_the_turn_reads_no_key_or_name(self):
        self.assertEqual(key_reads(_source()), [])

    def test_a_planted_line_is_found_by_each_reader(self):
        planted = (
            (class_questions, "if isinstance(creature, Creature):\n    pass\n",
             ["1: isinstance"]),
            (thread_breaks, "def flee(creature):\n    yield 1\n", ["2: yield"]),
            (thread_breaks, "from evennia import TICKER_HANDLER\n",
             ["1: import TICKER_HANDLER"]),
            (key_reads, 'line = f"{creature.key} bolts."\n', ["1: creature.key"]),
        )
        for reader, source, expected in planted:
            with self.subTest(reader=reader.__name__, source=source):
                self.assertEqual(reader(source), expected)


class TestTheWaysIntoARoom(TestCase):
    """DRD6: the table of the moves that run no hook, a body or an item."""

    def test_every_hookless_move_is_in_the_table(self):
        self.assertEqual(sorted(_sites()), sorted(SITES))

    def test_every_body_moved_calls_the_look(self):
        for (rel, function, moved), answer in sorted(SITES.items()):
            if answer != BODY:
                continue
            with self.subTest(site=(rel, function, moved)):
                source = (ROOT / rel).read_text(encoding="utf-8")
                self.assertTrue(calls_the_look(source, function))

    def test_a_planted_line_is_found(self):
        planted = (
            ("def place(thing, room):\n    thing.location = room\n",
             {("place", "thing")}),
            ("class A:\n    def go(self, room):\n"
             "        self.body.move_to(room, quiet=True, move_hooks=False)\n",
             {("A.go", "self.body")}),
            ("def quiet(thing, room):\n    # thing.location = room\n"
             "    \"\"\"thing.move_to(room, move_hooks=False)\"\"\"\n",
             set()),
            ("def kept(thing, room):\n    thing.move_to(room, move_hooks=True)\n",
             set()),
        )
        for source, expected in planted:
            with self.subTest(source=source):
                self.assertEqual(hookless_moves(source), expected)

    def test_a_planted_body_without_the_look_is_found(self):
        source = ("def place(thing, room):\n    thing.location = room\n"
                  "def walk(thing, room):\n    thing.location = room\n"
                  "    creature_turn.look_about_soon(room)\n")
        self.assertFalse(calls_the_look(source, "place"))
        self.assertTrue(calls_the_look(source, "walk"))

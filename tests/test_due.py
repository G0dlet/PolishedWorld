"""
What a task's files make due is found, and an empty answer says how much
was read (BACKLOG *Three searches at a task's STOPP 0, in one tool*).

`tools/due.py` reports and never gates, so its one way to fail is to find
too little and say nothing: whoever runs it at STOPP 0 believes the list.
These tests feed it made-up entries, specs and map lines. Each class names
the mistake it presses on:

    TestAFilesName       a file is missed because the document writes only
                         its last part, or found inside another file's name.
    TestATrigger         a trigger is read past its end or not at all: a
                         file named in *Origin* is due, a narrowed trigger
                         inside an annotation is not.
    TestAClosedEntry     a DONE entry is listed, or one that is DONE in part
                         is passed over.
    TestADefinedName     a trigger that names a symbol is missed, or a plain
                         word such as `read` drowns the list.
    TestTheMutants       an `old` that no longer matches, matches twice or
                         aims at a file that is gone is passed over.
    TestTheMap           a cited line is missed because the map writes the
                         number alone, or a Rev note's old number is listed.
    TestTheReport        a search that read nothing looks like one that
                         found nothing.
    TestTheRepositorysOwn
                         the BACKLOG, the map or a spec takes a form the
                         tool does not read.

They import nothing of the game, Evennia or Django, and are plain
`unittest.TestCase`s: the suite runs them with everything else, and they
also run in a shell without the game's environment,

    python3 -m unittest tests.test_due

from the repository root.
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tools import due


def entry(title, trigger="- **Trigger:** none.", status="OPEN", what="A thing."):
    return (f"### {title}\n- **What:** {what}\n{trigger}\n"
            f"- **Origin:** somewhere.\n- **Status:** {status}\n\n")


def found(text, *files, symbols=None):
    """The titles due by a file's name, and by a name defined in one."""
    by_file, by_name = due.due_entries(due.read_entries(text), files, symbols or {})
    return [e.title for e, _ in by_file], [e.title for e, _ in by_name]


class Repo(unittest.TestCase):
    """A repository of a few files in a temporary directory."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.write("docs/BACKLOG.md", entry("One", "- **Trigger:** `world/a.py` changes."))
        self.write("docs/PolishedWorld_System_Map.md", "# Map\n")
        self.write("world/a.py", "ONE_MARK = 1\nTWO_MARK = 2\n")
        (self.root / "tools/mutants").mkdir(parents=True)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def spec(self, name, *mutants):
        self.write(f"tools/mutants/{name}", 'modules = ["tests.test_a"]\n' + "".join(
            f'[[mutant]]\nid = "{i}"\nfile = "{f}"\nold = "{o}"\nnew = "x"\n'
            for i, f, o in mutants))

    def report(self, *files):
        return due.report(self.root, files)


class TestAFilesName(unittest.TestCase):

    def finds(self, path, text):
        return bool(due.named(path).search(text))

    def test_the_whole_path_and_its_tails(self):
        for text in ("`server/conf/settings.py` changes", "`conf/settings.py`", "settings.py."):
            with self.subTest(text=text):
                self.assertTrue(self.finds("server/conf/settings.py", text))

    def test_not_inside_another_files_name(self):
        for text in ("`old_recipes.py`", "`other/recipes.py`", "`recipes.pyc`", "`recipesXpy`"):
            with self.subTest(text=text):
                self.assertFalse(self.finds("world/recipes.py", text))

    def test_a_path_is_written_from_the_root(self):
        here = Path(__file__).resolve()
        self.assertEqual(due.normal("./world//a.py", here.parent.parent), "world/a.py")
        self.assertEqual(due.normal(str(here), here.parent.parent), "tests/test_due.py")


class TestATrigger(unittest.TestCase):

    def test_a_trigger_that_names_the_file(self):
        text = entry("Hit", "- **Trigger:** the next task that\n  touches `world/a.py`.")
        self.assertEqual(found(text, "world/a.py"), (["Hit"], []))

    def test_the_other_fields_are_not_the_trigger(self):
        text = (entry("Before", what="`world/a.py` is long.")
                + "### After\n- **Trigger:** none.\n- **Origin:** `world/a.py`.\n"
                  "- **Status:** OPEN\n")
        self.assertEqual(found(text, "world/a.py"), ([], []))

    def test_a_trigger_narrowed_inside_an_annotation(self):
        text = entry("Narrowed", "- **Trigger:** either module.\n"
                                 "- **Annotation (2026-12-10):** fired for one. "
                                 "**Trigger, narrowed:** `world/a.py`.")
        self.assertEqual(found(text, "world/a.py"), (["Narrowed"], []))

    def test_the_next_entry_and_the_next_section_are_not_this_one(self):
        text = ("### First\n- **Status:** OPEN\n- **Trigger:** none\n\n## Section\n`world/a.py`\n\n"
                + entry("Second", "- **Trigger:** `world/a.py`."))
        self.assertEqual(found(text, "world/a.py"), (["Second"], []))

    def test_the_entrys_line_is_its_headings(self):
        entries = due.read_entries("# Top\n\n" + entry("First") + entry("Second"))
        self.assertEqual([(e.line, e.title) for e in entries], [(3, "First"), (9, "Second")])


class TestAClosedEntry(unittest.TestCase):

    TRIGGER = "- **Trigger:** `world/a.py`."

    def titles(self, status):
        return found(entry("It", self.TRIGGER, status), "world/a.py")[0]

    def test_done_is_left_out(self):
        for status in ("DONE", "DONE (`abc1234`)", "**DONE** (2026-12-20)"):
            with self.subTest(status=status):
                self.assertEqual(self.titles(status), [])

    def test_every_other_status_is_searched(self):
        for status in ("OPEN", "BLOCKED on Stage 6", "SCHEDULED — not DONE until C.1 ships it."):
            with self.subTest(status=status):
                self.assertEqual(self.titles(status), ["It"])

    def test_done_in_part_is_searched(self):
        self.assertEqual(self.titles("DONE for a wound; fatigue's half BLOCKED"), ["It"])

    def test_the_last_status_is_the_entrys(self):
        text = entry("It", self.TRIGGER, "OPEN\n- **Status:** DONE")
        self.assertEqual(found(text, "world/a.py")[0], [])


class TestADefinedName(unittest.TestCase):

    SOURCE = ("STYLES = 1\nleft, RIGHT_HAND = 1, 2\nlimit_of: int = 3\n"
              "class Cup:\n    max_sips = 5\n    def __init__(self):\n        inner_name = 1\n"
              "    def held_kind(self):\n        pass\n"
              "def read():\n    pass\nasync def _late():\n    pass\n")

    def test_what_a_source_defines(self):
        self.assertEqual(due.defined(self.SOURCE),
                         {"STYLES", "RIGHT_HAND", "limit_of", "Cup", "max_sips",
                          "held_kind", "_late"})

    def test_a_trigger_that_names_one(self):
        text = entry("Named", "- **Trigger:** the next change to `Cup.held_kind()`.")
        self.assertEqual(found(text, "world/a.py", symbols={"held_kind": ["world/a.py"]}),
                         ([], ["Named"]))

    def test_only_between_backticks_and_only_whole(self):
        text = (entry("Prose", "- **Trigger:** the held_kind of a cup.")
                + entry("Longer", "- **Trigger:** `held_kinds` changes."))
        self.assertEqual(found(text, "world/a.py", symbols={"held_kind": ["world/a.py"]}),
                         ([], []))

    def test_an_entry_is_listed_once(self):
        text = entry("Both", "- **Trigger:** `held_kind` in `world/a.py`.")
        self.assertEqual(found(text, "world/a.py", symbols={"held_kind": ["world/a.py"]}),
                         (["Both"], []))


class TestTheMutants(Repo):

    def test_only_those_that_do_not_match_once(self):
        self.write("world/b.py", "other = 1\n")
        self.spec("t1.toml", ("M1", "world/a.py", "ONE_MARK"), ("M2", "world/a.py", "gone"),
                  ("M3", "world/a.py", "_MARK"), ("M4", "world/b.py", "gone"))
        text = self.report("world/a.py")
        self.assertIn("1 specs; 3 mutant(s) aim here, 1 match once, 2 do not.", text)
        self.assertIn("t1.toml  M2  world/a.py: matches 0 times", text)
        self.assertIn("t1.toml  M3  world/a.py: matches 2 times", text)
        self.assertNotIn("M1", text)
        self.assertNotIn("M4", text)

    def test_a_file_that_is_gone(self):
        self.spec("t1.toml", ("M1", "world/old.py", "x"), ("M2", "world/old.py", "y"))
        self.assertIn("world/old.py is not there: 2 mutant(s), in t1.toml",
                      self.report("world/old.py"))

    def test_a_spec_that_cannot_be_read_is_said_and_the_rest_is_read(self):
        self.write("tools/mutants/broken.toml", "id = \n")
        self.write("tools/mutants/short.toml", '[[mutant]]\nid = "M0"\n')
        self.spec("t1.toml", ("M1", "world/a.py", "gone"))
        text = self.report("world/a.py")
        self.assertIn("!! SPEC NOT READ tools/mutants/broken.toml", text)
        self.assertIn("!! SPEC NOT READ tools/mutants/short.toml", text)
        self.assertIn("M1", text)


class TestTheMap(Repo):

    def cited(self, text, *files):
        return due.citations(text, files or ("world/a.py",))

    def test_a_file_with_its_line(self):
        self.assertEqual(self.cited("x\n| `world/a.py:12` | `a.py:3` |\n"),
                         [(2, "world/a.py", 12), (2, "world/a.py", 3)])

    def test_a_number_alone_is_of_the_file_named_last(self):
        self.assertEqual(self.cited("`world/a.py` (`f` `:5`, `g` `:7`), `world/b.py` (`:9`)"),
                         [(1, "world/a.py", 5), (1, "world/a.py", 7)])

    def test_a_number_alone_after_the_files_module(self):
        self.assertEqual(self.cited("`world/b.py` and `a.f_of` (`:5`)"), [(1, "world/a.py", 5)])

    def test_a_number_alone_does_not_reach_the_next_line(self):
        self.assertEqual(self.cited("`world/a.py`\n`:5`"), [])

    def test_a_rev_note_is_left_out(self):
        self.assertEqual(self.cited("> **Rev 2** `world/a.py:12`\n"), [])

    def test_the_line_that_stands_there_now(self):
        self.write("docs/PolishedWorld_System_Map.md", "`world/a.py:2`, `world/a.py:9`\n")
        text = self.report("world/a.py")
        self.assertIn("2 citation(s)", text)
        self.assertIn("world/a.py:2  now: TWO_MARK = 2", text)
        self.assertIn("world/a.py:9  now: !! past the file's end (2 lines)", text)


class TestTheReport(Repo):

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = due.main(["--root", str(self.root), *argv])
        return status, out.getvalue(), err.getvalue()

    def test_what_was_read_is_said_when_nothing_is_found(self):
        self.write("world/b.py", "")
        text = self.report("world/b.py")
        self.assertIn("1 entries, 1 not DONE (0 of them with no Trigger to read)", text)
        self.assertIn("A Trigger names a file: 0", text)
        self.assertIn("0 specs; 0 mutant(s) aim here", text)

    def test_a_defined_name_is_found_through_the_files_source(self):
        self.write("docs/BACKLOG.md", entry("Mark", "- **Trigger:** `ONE_MARK` moves."))
        text = self.report("world/a.py")
        self.assertIn("docs/BACKLOG.md:1  Mark", text)
        self.assertIn("names ONE_MARK (world/a.py)", text)

    def test_a_path_that_is_not_there_is_said_and_searched(self):
        self.write("docs/BACKLOG.md", entry("Old", "- **Trigger:** `world/old.py`."))
        text = self.report("world/old.py")
        self.assertIn("!! NOT IN THE REPOSITORY: world/old.py", text)
        self.assertIn("A Trigger names a file: 1", text)

    def test_a_source_that_does_not_parse_is_said(self):
        self.write("world/a.py", "def broken(:\n")
        text = self.report("world/a.py")
        self.assertIn("!! NOT READ WHOLE: world/a.py: SyntaxError", text)
        self.assertIn("A Trigger names a file: 1", text)

    def test_status_0_whatever_it_finds(self):
        status, out, _err = self.run_main("world/a.py", "world/old.py")
        self.assertEqual(status, 0)
        self.assertIn("This report gates nothing", out)

    def test_status_1_when_a_source_cannot_be_read(self):
        for name in ("docs/BACKLOG.md", "docs/PolishedWorld_System_Map.md"):
            with self.subTest(name=name):
                path = self.root / name
                kept = path.read_text(encoding="utf-8")
                path.unlink()
                status, out, err = self.run_main("world/a.py")
                self.assertEqual((status, out), (1, ""))
                self.assertIn(name, err)
                self.write(name, kept)
        self.write("docs/BACKLOG.md", "# No entries\n")
        self.assertEqual(self.run_main("world/a.py")[0], 1)
        self.write("docs/BACKLOG.md", entry("One"))
        (self.root / "tools/mutants").rmdir()
        self.assertEqual(self.run_main("world/a.py")[0], 1)


class TestTheRepositorysOwn(unittest.TestCase):
    """The three sources as they stand can be read: their form has not moved."""

    def test_this_repository(self):
        text = due.report(due.ROOT, ["world/recipes.py"])
        for loud in ("!! NOT IN", "!! NOT READ", "!! SPEC"):
            self.assertNotIn(loud, text)
        entries = due.read_entries(due.read(due.ROOT, due.BACKLOG))
        self.assertEqual([e.title for e in entries if not e.status], [])


if __name__ == "__main__":
    unittest.main()

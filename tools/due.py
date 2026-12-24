#!/usr/bin/env python3
"""
What a task's files make due: three searches at its STOPP 0, in one tool
(BACKLOG *Three searches at a task's STOPP 0, in one tool*).

    python3 tools/due.py world/recipes.py world/prototypes.py   # from the repository root

Given the files a task will change, it prints

1. the BACKLOG entries not DONE whose *Trigger* names one of them, and
   under a heading of their own those whose *Trigger* names something
   defined in one of them (lesson 709);
2. the mutants in `tools/mutants/` that aim at one of them and whose `old`
   does not match exactly once (lesson 657);
3. the places outside its Rev notes where the System Map cites one of them
   by line number, each with the line that stands there now (lesson 856).

Run it at STOPP 0 to see what is due, and again before the commit to see
what the change has moved. It reports and never gates: status 0 whatever it
finds, and 1 only when a source cannot be read -- no BACKLOG, no map, no
folder of specs, or no entry in the BACKLOG. Each part says how much it
read, so that an empty list is a search that found nothing and not a search
that did not run.

It is a development tool outside the game: the standard library alone,
importing nothing of the game, Evennia or Django. Its tests are
`tests/test_due.py`.

HOW A FILE IS NAMED
-------------------
By its path or any tail of it: `world/recipes.py` is found as
`world/recipes.py` and as `recipes.py`, never inside `old_recipes.py` or
`other/recipes.py`. A bare name that two files share, one of them
Evennia's (`objects.py`), is printed for both: the reader decides. A path
that is not in the repository is said loudly and searched all the same,
since a file renamed away is still named by its old path.

HOW A TRIGGER IS READ
---------------------
Every bold label that begins with *Trigger* opens one, wherever it stands
(`**Trigger:**`, `**Trigger, narrowed:**` inside an annotation), and the
next bullet with a bold label ends it. An entry is closed when its *Status*
begins with DONE and names no other status: *DONE for a wound; fatigue's
half BLOCKED* is still searched.

A NAME DEFINED IN A FILE
------------------------
A class, a function, or a name assigned at the top of a Python file or of a
class in it, looked for between backticks in a *Trigger*. Only a name with
an underscore in it or a capital first is looked for: at the food's 55
files every name gave eighteen entries, most of them for words such as
`read`, `stage` and `place`, and these gave seven.

WHAT IT DOES NOT SEE
--------------------
- A trigger that says in words what it waits for (*the next slice's
  STOPP 0*), names a folder (`typeclasses/`), a pattern
  (`tests/test_fight_*.py`) or a module with dots (`world.fight`).
- A name in one lower-case word (`treat`), and any name in a file that is
  not Python.
- Whether a mutant is still killed: that is `tools/mutate.py`'s.
- A file the map names without a line number, and what a cited line is
  meant to show: the line is printed, and the reader decides.
"""

import argparse
import ast
import posixpath
import re
import sys
import textwrap
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKLOG = "docs/BACKLOG.md"
MAP = "docs/PolishedWorld_System_Map.md"
MUTANTS = "tools/mutants"
WIDTH = 100
TRIGGER_SHOWN = 280      # characters of a trigger printed under its entry

ENTRY = re.compile(r"^### (.+)$", re.MULTILINE)
SECTION = re.compile(r"^#{1,2} ", re.MULTILINE)
TRIGGER = re.compile(r"\*\*Trigger[^*]*\*\*")
LABEL = re.compile(r"^- \*\*", re.MULTILINE)
STATUS = re.compile(r"^- \*\*Status[^*]*\*\*:?", re.MULTILINE)
OTHER_STATUS = re.compile(r"\b(?:OPEN|BLOCKED|SCHEDULED)\b")
# A file's name, with the line number it is cited at if there is one; a module
# and a name in it (`wounds.damage`); or a line number alone, `:269`, which is
# of the file or the module named last before it.
SUFFIX = r"(?:py|mjs|js|css|html|json|toml|md|map)\b"
CITATION = re.compile(
    rf"(?P<file>[\w./-]*\w\.{SUFFIX})(?::(?P<line>\d+))?"
    rf"|`(?P<module>\w+)\.(?!{SUFFIX})\w|`:(?P<bare>\d+)")


class SourceError(Exception):
    """One of the three sources cannot be read."""


@dataclass(frozen=True)
class Entry:
    line: int            # its heading's line in the BACKLOG
    title: str
    status: str          # the first line of its last Status, as written
    triggers: tuple      # each trigger's text, on one line

    @property
    def closed(self):
        return (self.status.lstrip("* ").startswith("DONE")
                and not OTHER_STATUS.search(self.status))


# -- the files ---------------------------------------------------------------

def normal(name, root):
    """A path as the documents write it: from the root, with `/`."""
    path = Path(name)
    if path.is_absolute():
        try:
            path = path.resolve().relative_to(Path(root).resolve())
        except ValueError:
            pass
    return posixpath.normpath(path.as_posix())


def named(path):
    """A pattern that finds `path`, or any tail of it, as a name of its own."""
    parts = path.split("/")
    tails = ["/".join(parts[i:]) for i in range(len(parts))]
    return re.compile(r"(?<![\w./-])(?:" + "|".join(map(re.escape, tails)) + r")(?![\w-])")


def read(root, name):
    try:
        return (Path(root) / name).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise SourceError(f"{name}: {exc}") from exc


# -- 1. the BACKLOG ----------------------------------------------------------

def read_entries(text):
    """The BACKLOG's entries. Raises SourceError when it holds none."""
    entries = []
    headings = list(ENTRY.finditer(text))
    for heading, following in zip(headings, headings[1:] + [None]):
        body = text[heading.end():following.start() if following else len(text)]
        section = SECTION.search(body)
        if section:
            body = body[:section.start()]
        triggers = []
        for label in TRIGGER.finditer(body):
            rest = body[label.end():]
            end = LABEL.search(rest)
            triggers.append(" ".join(rest[:end.start() if end else len(rest)].split()))
        statuses = list(STATUS.finditer(body))
        status = body[statuses[-1].end():].strip().split("\n")[0] if statuses else ""
        entries.append(Entry(text.count("\n", 0, heading.start()) + 1,
                             heading.group(1).strip(), status, tuple(triggers)))
    if not entries:
        raise SourceError(f"{BACKLOG}: no entry ('### ...') in it")
    return entries


def defined(source):
    """The names a Python source defines at its top or in a class, by the rule above."""
    names = set()

    def walk(body):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
                if isinstance(node, ast.ClassDef):
                    walk(node.body)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    names.update(n.id for n in ast.walk(target) if isinstance(n, ast.Name))
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                names.add(node.target.id)

    walk(ast.parse(source).body)
    return {name for name in names
            if ("_" in name or name[0].isupper()) and not name.startswith("__")}


def due_entries(entries, files, symbols):
    """
    The entries not DONE that the files make due.

    Args:
        entries (list): Entry.
        files (list): paths from the root.
        symbols (dict): name -> the files that define it.

    Returns:
        tuple: (by file, by name), each a list of (Entry, what was named).
            An entry a file's name finds is not in the second list.
    """
    patterns = {path: named(path) for path in files}
    by_file, by_name = [], []
    for entry in entries:
        if entry.closed:
            continue
        text = "\n".join(entry.triggers)
        paths = [path for path, pattern in patterns.items() if pattern.search(text)]
        if paths:
            by_file.append((entry, paths))
            continue
        words = set(re.findall(r"\w+", " ".join(re.findall(r"`([^`]+)`", text))))
        found = [f"{name} ({', '.join(symbols[name])})" for name in sorted(words & set(symbols))]
        if found:
            by_name.append((entry, found))
    return by_file, by_name


# -- 2. the mutants ----------------------------------------------------------

def read_mutants(root, files):
    """
    The mutants that aim at one of the files.

    Returns:
        tuple: (aimed, unread, specs): aimed as (spec, id, file, count),
            where count is None for a file that is not there; unread as
            (spec, why); specs the number of specs in the folder.
    """
    folder = Path(root) / MUTANTS
    if not folder.is_dir():
        raise SourceError(f"{MUTANTS}: no such folder")
    texts = {}
    for path in files:
        try:
            texts[path] = (Path(root) / path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            texts[path] = None
    aimed, unread = [], []
    specs = sorted(folder.glob("*.toml"))
    for spec in specs:
        try:
            with open(spec, "rb") as handle:
                mutants = tomllib.load(handle).get("mutant", [])
            rows = [(m["id"], posixpath.normpath(m["file"]), m["old"]) for m in mutants]
        except (OSError, tomllib.TOMLDecodeError, UnicodeDecodeError, KeyError) as exc:
            unread.append((spec.name, f"{type(exc).__name__}: {exc}"))
            continue
        for ident, path, old in rows:
            if path in texts:
                text = texts[path]
                aimed.append((spec.name, ident, path, None if text is None else text.count(old)))
    return aimed, unread, len(specs)


# -- 3. the System Map -------------------------------------------------------

def citations(text, files):
    """
    Where the map cites one of the files by line number, its Rev notes
    (`> ...`) left out: they are the record of their day.

    A line number alone is given to the file named last before it on the
    line, or to the file whose module is (`wounds.locations_of` (`:269`)). A
    module that is none of the files changes nothing, so such a number can be
    given to the wrong file: it is seen in the report, where a number passed
    over would not be.

    Returns:
        list: (the map's line, the file, the line cited).
    """
    patterns = {path: named(path) for path in files}
    modules = {}
    for path in files:
        if path.endswith(".py"):
            modules.setdefault(posixpath.basename(path)[:-3], []).append(path)
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(">"):
            continue
        last = []
        for hit in CITATION.finditer(line):
            if hit["file"]:
                last = [p for p, pattern in patterns.items() if pattern.fullmatch(hit["file"])]
            elif hit["module"]:
                last = modules.get(hit["module"], last)
            cited = hit["line"] or hit["bare"]
            if cited:
                found += [(number, path, int(cited)) for path in last]
    return found


# -- the report --------------------------------------------------------------

def _entry_lines(found):
    out = []
    for entry, names in found:
        out.append(f"    {BACKLOG}:{entry.line}  {entry.title}")
        out.append(f"        names {', '.join(names)}")
        text = " / ".join(entry.triggers)
        if len(text) > TRIGGER_SHOWN:
            text = text[:TRIGGER_SHOWN].rstrip() + "…"
        out += textwrap.wrap(f"Trigger: {text}", width=WIDTH, initial_indent=" " * 8,
                             subsequent_indent=" " * 12, break_on_hyphens=False)
    return out


def report(root, names):
    """The whole report, as text. Raises SourceError."""
    root = Path(root)
    files = list(dict.fromkeys(normal(name, root) for name in names))
    entries = read_entries(read(root, BACKLOG))
    map_text = read(root, MAP)
    aimed, unread, specs = read_mutants(root, files)

    out = [f"Due for {len(files)} file(s): {', '.join(files)}"]
    symbols, sources = {}, {}
    for path in files:
        if not (root / path).is_file():
            out.append(f"!! NOT IN THE REPOSITORY: {path} -- its name is searched all the same")
            continue
        try:
            source = (root / path).read_text(encoding="utf-8")
            sources[path] = source.splitlines()
            if path.endswith(".py"):
                for name in defined(source):
                    symbols.setdefault(name, []).append(path)
        except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as exc:
            out.append(f"!! NOT READ WHOLE: {path}: {type(exc).__name__}: {exc}"
                       " -- the names it defines are not searched")

    by_file, by_name = due_entries(entries, files, symbols)
    still = [entry for entry in entries if not entry.closed]
    silent = sum(1 for entry in still if not entry.triggers)
    out += ["", f"1. BACKLOG: {len(entries)} entries, {len(still)} not DONE"
                f" ({silent} of them with no Trigger to read); {len(symbols)} names looked for."]
    out.append(f"  A Trigger names a file: {len(by_file)}")
    out += _entry_lines(by_file)
    out.append(f"  A Trigger names something defined in one: {len(by_name)}")
    out += _entry_lines(by_name)

    off = [row for row in aimed if row[3] != 1]
    out += ["", f"2. Mutants: {specs} specs; {len(aimed)} mutant(s) aim here,"
                f" {len(aimed) - len(off)} match once, {len(off)} do not."]
    for spec, ident, path, count in off:
        if count is not None:
            out.append(f"    {MUTANTS}/{spec}  {ident}  {path}: matches {count} times")
    for path in files:
        gone = [spec for spec, _ident, where, count in off if where == path and count is None]
        if gone:
            out += textwrap.wrap(
                f"{path} is not there: {len(gone)} mutant(s), in "
                + ", ".join(dict.fromkeys(gone)), width=WIDTH, initial_indent=" " * 4,
                subsequent_indent=" " * 8, break_on_hyphens=False)
    for spec, why in unread:
        out.append(f"  !! SPEC NOT READ {MUTANTS}/{spec}: {why}")

    cited = citations(map_text, files)
    out += ["", f"3. System Map: {len(cited)} citation(s) by line number."]
    for number, path, line in cited:
        source = sources.get(path)
        if source is None:
            now = "!! the file is not there"
        elif not 0 < line <= len(source):
            now = f"!! past the file's end ({len(source)} lines)"
        else:
            now = source[line - 1].strip() or "(an empty line)"
            now = now if len(now) <= 70 else now[:69] + "…"
        out.append(f"    {MAP}:{number}  {path}:{line}  now: {now}")
    out += ["", "This report gates nothing: read each line it gives."]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Print the BACKLOG entries, mutants and System Map lines a task's files reach.")
    parser.add_argument("files", nargs="+", metavar="file",
                        help="a file the task will change, from the repository root")
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="the repository root (default: this file's parent's parent)")
    args = parser.parse_args(argv)
    try:
        text = report(args.root, args.files)
    except SourceError as exc:
        print(f"due: a source cannot be read: {exc}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

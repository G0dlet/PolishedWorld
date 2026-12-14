#!/usr/bin/env python3
"""
The System Map's seam table, read against the code (Combat Close-out
Decomposition COD6 (1); CO-T1).

    python3 tools/check_seams.py                  # from the repository root
    python3 tools/check_seams.py --map docs/PolishedWorld_System_Map.md --root .

For every symbol in `docs/PolishedWorld_System_Map.md`'s *Load-bearing
seams* table it prints where the code uses it, with file and line. The
*Consumers* column is read against that report by eye (BACKLOG *Runnable
seam checker for the System Map*): the tool reports and never gates. It
ends with status 0 whatever it finds, and with 1 only when the map itself
cannot be read -- no file, or no seam table in it.

It is a development tool outside the game: the standard library alone,
importing nothing of the game, Evennia or Django, so it runs in any shell
with Python 3.10. Nothing in `world/`, `commands/`, `typeclasses/`,
`server/` or `web/` imports it. Its tests are `tests/test_check_seams.py`,
which import nothing of the game either (OQ-CO3).

HOW A ROW IS READ (CO-T1 STOPP 0, 1)
------------------------------------
Every backticked word in the *Symbol* cell is a symbol of its own, and its
arguments are dropped: `_can_transmit(char, name)` is `_can_transmit`. The
*Defined in* cell is read the same way: a word ending in `.py` is a file to
look in, anything else -- `evennia.contrib…crafting.crafting`, a `.js` --
is printed as not walked, with the reason. A row with no symbol is printed
loudly and passed over. The columns are found by their headers, never by
their place, and a `|` inside backticks does not end a cell.

HOW A SYMBOL IS MATCHED (CO-T1 STOPP 0, 2)
------------------------------------------
By the kind of its home:

- A **module's** symbol -- one whose prefix names a *Defined in* file
  (`wounds.damage`), or a bare name defined at the top of one
  (`health_shown`) -- is followed through the imports: `import
  world.wounds`, `import world.wounds as w`, `from world import wounds`,
  `from world.wounds import damage as hurt`, the relative forms, and a bare
  read inside the module itself. So `distance.start` and
  `timed_actions.start` are told apart.
- **Any other** symbol -- a method (`CurrencyHandler.add`,
  `Character.get_search_result`, the body's readers), an instance's
  attribute (`character.currency`), a name whose home is outside the
  repository -- is matched by its bare name, since a syntax tree cannot
  tell which class an object has. Each attribute read is printed with its
  receiver and grouped by the receiver's text, so `treasury.currency`
  stands as a group of its own among every `.add`.

For both, a class whose base is the symbol is a `subclass`, and the name as
a string constant in `getattr(...)`, `hasattr(...)` or `setattr(...)` is a
hit marked with the function. A comment is never in the tree, and a
docstring is a string outside those three calls, so neither is counted.

WHAT IT DOES NOT SEE
--------------------
- A name built at run time (`getattr(obj, prefix + "_at")`), or a string
  held in a variable and passed to `getattr` later.
- A string anywhere else -- a key in a dict, an Attribute's name passed to
  `attributes.add`. `start_distance` and the snapshot's keys are such
  names: the report says what it finds and the map's reader decides.
- Which class a receiver is: a method's report is every read of its name.
- A read through a name shadowing an import at the module's top. A name a
  function binds itself -- a parameter, an assignment, a loop's target -- is
  that function's, never the symbol, as Python reads it: `world/distance.py`'s
  `_write(room, put=None, strike=None)` reads its own `strike`.
- Python outside `world/`, `commands/`, `typeclasses/`, `server/` and
  `web/` -- `tests/`, `tools/`, Evennia -- and every file that is not Python.
"""

import argparse
import ast
import re
import sys
import textwrap
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = Path("docs") / "PolishedWorld_System_Map.md"
WALKED = ("world", "commands", "typeclasses", "server", "web")
SECTION = "## Load-bearing seams"
COLUMNS = ("Seam", "Symbol", "Defined in")
STRING_CALLS = ("getattr", "hasattr", "setattr")
NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*")
WIDTH = 100


class MapError(Exception):
    """The map cannot be read: no file, or no seam table in it."""


@dataclass(frozen=True)
class Row:
    number: int          # counted from 1, in the table's order
    seam: str
    symbols: tuple       # the Symbol cell's backticked words, as written
    defined_in: tuple    # the Defined in cell's backticked words
    problem: str = ""    # why the row could not be read whole


@dataclass(frozen=True)
class Symbol:
    token: str           # as the map writes it
    name: str            # its last dotted part, the arguments dropped
    modules: tuple       # dotted modules it is followed through; () -> by name


@dataclass(frozen=True, order=True)
class Hit:
    path: str
    line: int
    kind: str            # use, import, subclass, attribute, name, getattr, hasattr, setattr
    receiver: str = ""   # an attribute's object, or a string call's first argument


# -- the table ---------------------------------------------------------------

def split_cells(line):
    """A table line's cells; a `|` inside backticks or after `\\` is text."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith("\\|"):
        text = text[:-1]
    cells, current, in_code, previous = [], [], False, ""
    for char in text:
        if char == "`":
            in_code = not in_code
        if char == "|" and not in_code and previous != "\\":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
        previous = char
    cells.append("".join(current).strip())
    return cells


def backticked(cell):
    return tuple(re.findall(r"`([^`]+)`", cell))


def read_rows(text):
    """The seam table's rows. Raises MapError when there is no table to read."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == SECTION), None)
    if start is None:
        raise MapError(f"no '{SECTION}' heading")
    header = None
    for i in range(start + 1, len(lines)):
        stripped = lines[i].strip()
        if stripped.startswith("## "):
            break
        if stripped.startswith("|"):
            header = i
            break
    if header is None:
        raise MapError(f"no table under '{SECTION}'")
    names = split_cells(lines[header])
    missing = [name for name in COLUMNS if name not in names]
    if missing:
        raise MapError(f"the seam table has no column {', '.join(missing)}")
    column = {name: names.index(name) for name in COLUMNS}
    rows = []
    for line in lines[header + 1:]:
        stripped = line.strip()
        if not stripped.startswith("|"):
            break
        if set(stripped) <= set("|-: "):
            continue
        number = len(rows) + 1
        cells = split_cells(stripped)
        if len(cells) != len(names):
            rows.append(Row(number, cells[0], (), (),
                            f"{len(cells)} cells where the header has {len(names)}"))
            continue
        rows.append(Row(number, cells[column["Seam"]],
                        backticked(cells[column["Symbol"]]),
                        backticked(cells[column["Defined in"]])))
    return rows


# -- the sources -------------------------------------------------------------

def walk(root):
    """({path: text}, [(path, why)], {package: files}) for the walked packages."""
    texts, failures, counts = {}, [], {}
    for top in WALKED:
        base = Path(root) / top
        files = sorted(p for p in base.rglob("*.py") if "__pycache__" not in p.parts) \
            if base.is_dir() else []
        counts[top] = len(files)
        for path in files:
            rel = path.relative_to(root).as_posix()
            try:
                texts[rel] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                failures.append((rel, _why(exc)))
    return texts, failures, counts


def prepare(texts):
    """({path: tree}, [(path, why)]): every file that parses, and every one that does not."""
    parsed, failures = {}, []
    for path in sorted(texts):
        try:
            parsed[path] = ast.parse(texts[path], filename=path)
        except (SyntaxError, ValueError) as exc:
            failures.append((path, _why(exc)))
    return parsed, failures


def _why(exc):
    return f"{type(exc).__name__}: {exc}"


def module_of(path):
    """'world/wounds.py' -> 'world.wounds'; 'world/x/__init__.py' -> 'world.x'."""
    parts = list(Path(path).with_suffix("").parts)
    if parts and parts[-1] == "__init__":
        parts.pop()
    return ".".join(parts)


def package_of(path):
    """The package a relative import in `path` starts from."""
    return ".".join(Path(path).parts[:-1])


def absolute(node, package):
    """An ImportFrom's module, its dots resolved against `package`."""
    if not node.level:
        return node.module or ""
    base = package.split(".") if package else []
    if node.level > 1:
        base = base[:len(base) - (node.level - 1)]
    return ".".join(base + ([node.module] if node.module else []))


def top_level(tree):
    """The names a module defines at its top: defs, classes, assignments."""
    names = set()

    def stored(target):
        if isinstance(target, ast.Name):
            return {target.id}
        if isinstance(target, (ast.Tuple, ast.List)):
            return set().union(*(stored(t) for t in target.elts)) if target.elts else set()
        return set()

    def visit(body):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    names.update(stored(target))
            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
                names.update(stored(node.target))
            elif isinstance(node, ast.If):
                visit(node.body)
                visit(node.orelse)
            elif isinstance(node, ast.Try):
                visit(node.body)
                for handler in node.handlers:
                    visit(handler.body)
                visit(node.orelse)
                visit(node.finalbody)

    visit(tree.body)
    return names


class Bindings:
    """What a file's imports bind: names to modules, and names to (module, name)."""

    def __init__(self, tree, path):
        self.modules = {}
        self.names = {}
        package = package_of(path)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.asname:
                        self.modules[alias.asname] = alias.name
                    else:
                        head = alias.name.split(".")[0]
                        self.modules[head] = head
            elif isinstance(node, ast.ImportFrom):
                base = absolute(node, package)
                for alias in node.names:
                    local = alias.asname or alias.name
                    self.modules[local] = f"{base}.{alias.name}" if base else alias.name
                    self.names[local] = (base, alias.name)

    def dotted(self, node):
        """The module an expression names through the imports, or None."""
        if isinstance(node, ast.Name):
            return self.modules.get(node.id)
        if isinstance(node, ast.Attribute):
            inner = self.dotted(node.value)
            return f"{inner}.{node.attr}" if inner else None
        return None


def local_reads(tree):
    """ids of the Name reads of a name their own function binds (Python's scope)."""
    found = set()
    for function in ast.walk(tree):
        if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            continue
        args = function.args
        bound = {a.arg for a in args.posonlyargs + args.args + args.kwonlyargs}
        bound |= {a.arg for a in (args.vararg, args.kwarg) if a is not None}
        body = function.body if isinstance(function.body, list) else [function.body]
        nodes = [node for part in body for node in ast.walk(part)]
        bound |= {node.id for node in nodes
                  if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load)}
        for node in nodes:
            if isinstance(node, (ast.Global, ast.Nonlocal)):
                bound -= set(node.names)
        found |= {id(node) for node in nodes
                  if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
                  and node.id in bound}
    return found


class Index:
    """Every parsed file's attributes, names, imports, bases and string calls, by name."""

    def __init__(self, parsed, texts):
        self.lines = {path: texts[path].splitlines() for path in parsed}
        self.top_level = {path: top_level(tree) for path, tree in parsed.items()}
        self.bindings = {path: Bindings(tree, path) for path, tree in parsed.items()}
        self.module = {path: module_of(path) for path in parsed}
        self.attrs = defaultdict(list)
        self.names = defaultdict(list)
        self.imports = defaultdict(list)
        self.strings = defaultdict(list)
        self.bases = set()
        self.local = set()
        for path, tree in parsed.items():
            package = package_of(path)
            self.local.update((path, i) for i in local_reads(tree))
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute):
                    self.attrs[node.attr].append((path, node))
                elif isinstance(node, ast.Name):
                    self.names[node.id].append((path, node))
                elif isinstance(node, ast.ImportFrom):
                    base = absolute(node, package)
                    for alias in node.names:
                        line = getattr(alias, "lineno", None) or node.lineno
                        self.imports[alias.name].append((path, line, base, alias.asname))
                elif isinstance(node, ast.ClassDef):
                    self.bases.update((path, id(base)) for base in node.bases)
                elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                      and node.func.id in STRING_CALLS and len(node.args) >= 2
                      and isinstance(node.args[1], ast.Constant)
                      and isinstance(node.args[1].value, str)):
                    self.strings[node.args[1].value].append((path, node))


def resolve(token, defined_in, top_levels):
    """The Symbol a map token names, or None when it is not a name at all."""
    head = token.split("(", 1)[0].strip()
    if not NAME.fullmatch(head):
        return None
    parts = head.split(".")
    name = parts[-1]
    files = [t for t in defined_in if t.endswith(".py") and " " not in t]
    if len(parts) > 1:
        prefix = ".".join(parts[:-1])
        modules = tuple(module_of(f) for f in files
                        if module_of(f) == prefix or module_of(f).endswith("." + prefix))
    else:
        modules = tuple(module_of(f) for f in files if name in top_levels.get(f, ()))
    return Symbol(token, name, modules)


def _text(node, limit=60):
    try:
        text = ast.unparse(node)
    except Exception:  # an odd node is shown as '?', never ends the run
        text = "?"
    return text if len(text) <= limit else text[:limit - 1] + "…"


def find(symbol, index):
    """Every Hit of `symbol` in the index, sorted by file and line."""
    hits = set()
    name, modules = symbol.name, set(symbol.modules)

    def as_base(path, node, kind):
        return "subclass" if (path, id(node)) in index.bases else kind

    for path, node in index.attrs.get(name, ()):
        if modules:
            if index.bindings[path].dotted(node.value) in modules:
                hits.add(Hit(path, node.lineno, as_base(path, node, "use")))
        else:
            kind = as_base(path, node, "attribute")
            hits.add(Hit(path, node.lineno, kind,
                         _text(node.value) if kind == "attribute" else ""))
    for path, line, base, asname in index.imports.get(name, ()):
        if modules and base not in modules:
            continue
        hits.add(Hit(path, line, "import"))
        local = asname or name
        for where, node in index.names.get(local, ()):
            if (where == path and isinstance(node.ctx, ast.Load)
                    and (where, id(node)) not in index.local):
                hits.add(Hit(where, node.lineno,
                             as_base(where, node, "use" if modules else "name")))
    for path, node in index.names.get(name, ()):
        if not isinstance(node.ctx, ast.Load) or (path, id(node)) in index.local:
            continue
        if not modules:
            hits.add(Hit(path, node.lineno, as_base(path, node, "name")))
        elif index.module[path] in modules and name not in index.bindings[path].names:
            hits.add(Hit(path, node.lineno, as_base(path, node, "use")))
    for path, node in index.strings.get(name, ()):
        hits.add(Hit(path, node.lineno, node.func.id, _text(node.args[0])))
    return sorted(hits)


# -- the report --------------------------------------------------------------

def _not_walked(token):
    if "/" in token:
        return "not Python"
    return "not a file of the repository"


def _source(index, hit):
    lines = index.lines.get(hit.path, ())
    text = lines[hit.line - 1].strip() if 0 < hit.line <= len(lines) else ""
    return text if len(text) <= 80 else text[:79] + "…"


def _hit_lines(symbol, hits, index):
    out = []
    for hit in hits:
        if hit.kind == "attribute":
            continue
        on = f" on {hit.receiver}" if hit.receiver else ""
        out.append(f"    {hit.path}:{hit.line}  {hit.kind}{on}  {_source(index, hit)}")
    groups = defaultdict(list)
    for hit in hits:
        if hit.kind == "attribute":
            groups[hit.receiver].append(hit)
    for receiver in sorted(groups, key=lambda r: (-len(groups[r]), r)):
        found = groups[receiver]
        places = ", ".join(f"{h.path}:{h.line}" for h in found)
        out.extend(textwrap.wrap(f".{symbol.name} on {receiver} ({len(found)}): {places}",
                                 width=WIDTH, initial_indent="    ",
                                 subsequent_indent="        ", break_on_hyphens=False))
    return out


def render(rows, texts, failures, counts, label):
    """The whole report, as text."""
    parsed, unparsed = prepare(texts)
    failures = list(failures) + unparsed
    index = Index(parsed, texts)
    out = [f"Seam table of {label}: {len(rows)} rows.",
           "Walked: " + ", ".join(f"{top}/ {n}" for top, n in counts.items())
           + f"; {len(parsed)} files parsed."]
    for path, why in failures:
        out.append(f"!! NOT PARSED {path}: {why} -- passed over")
    lonely, searched = [], 0
    for row in rows:
        out += ["", f"Row {row.number} -- {row.seam}"]
        if row.problem:
            out.append(f"  !! UNREADABLE ROW: {row.problem}")
        for token in row.defined_in:
            if not (token.endswith(".py") and " " not in token):
                out.append(f"  defined in {token}: not walked -- {_not_walked(token)}")
            elif token not in parsed and token not in texts:
                out.append(f"  !! defined in {token}: no such file among the walked packages")
        if not row.symbols:
            out.append("  !! NO SYMBOL in the Symbol column -- nothing searched")
            lonely.append(f"row {row.number} (no symbol)")
        for token in row.symbols:
            symbol = resolve(token, row.defined_in, index.top_level)
            if symbol is None:
                out.append(f"  !! `{token}` is not a name -- not searched")
                lonely.append(f"row {row.number} `{token}` (not a name)")
                continue
            searched += 1
            hits = find(symbol, index)
            how = "through " + ", ".join(symbol.modules) if symbol.modules else "by name"
            out.append(f"  `{token}` [{how}]: {len(hits)} hit(s)")
            if not hits:
                out.append(f"    !! NO USE FOUND: row {row.number} `{token}`")
                lonely.append(f"row {row.number} `{token}`")
                continue
            out += _hit_lines(symbol, hits, index)
    out += ["", f"Summary: {len(rows)} rows, {searched} symbols searched, "
                f"{len(failures)} files not parsed."]
    if lonely:
        out.append(f"!! {len(lonely)} with no use found or nothing to search:")
        out += [f"   {item}" for item in lonely]
    out.append("This report gates nothing (COD6): read it against the Consumers column.")
    return "\n".join(out)


def check(root, map_path):
    """The report for the map at `map_path` under `root`; MapError if it cannot be read."""
    root = Path(root)
    path = root / map_path
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise MapError(f"{map_path}: {_why(exc)}") from exc
    rows = read_rows(text)
    texts, failures, counts = walk(root)
    return render(rows, texts, failures, counts, Path(map_path).as_posix())


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Print where the code uses each symbol of the System Map's seam table.")
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="the repository root (default: this file's parent's parent)")
    parser.add_argument("--map", type=Path, default=MAP,
                        help=f"the map, relative to the root (default: {MAP.as_posix()})")
    args = parser.parse_args(argv)
    try:
        report = check(args.root, args.map)
    except MapError as exc:
        print(f"check_seams: the map cannot be read: {exc}", file=sys.stderr)
        return 1
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())

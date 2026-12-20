#!/usr/bin/env python3
"""
The atlas's importer: a Full export from Azgaar's Fantasy Map Generator
written as the frozen extraction the large surfaces are generated from
(Large Surfaces Decomposition LSD1, LS-T1; Atlas Design §16 step 2,
QP1-QP3, QP10, QP12).

    python3 -I tools/atlas_import.py path/to/Full.json world/atlas/knagoz.map
    python3 -I tools/atlas_import.py path/to/Full.json world/atlas/knagoz.map --out other.json

It reads one *Export -> JSON -> Full* file and the generator's `.map` it
was exported from, and writes `world/atlas/knagoz.json` (or `--out`):

- **cells**: one row to a land cell, in `CELL_COLUMNS` order -- its id,
  point, neighbours and area; its biome as the project's key, by BF2's
  table (`BIOME_KEYS`); its raw height (BF4); its river and flux; `coast`,
  1 when a neighbour is a cell of the sea; its haven; temperature and
  precipitation from its grid cell; and the ids of the routes that cross
  it.
- **water**: the id and point of every water cell, the lakes' too. A
  room's cell is the nearest cell point (Atlas QQ5), so the generator needs
  the points a land cell must lose to.
- **lakes**: each lake with the ids of its water cells. The export gives a
  lake's size as a count; the list is what tells a lake's cell from the
  sea's (LSD5, LSD8).
- **rivers, routes, burgs and markers**, as named lore, each a few fields.
- **provenance**: the generator's description and version, the seed, the
  map's name, id, size and export time, its distance and height settings,
  and the sha256 of the export and of the `.map`. The map's id is written
  down and keyed on by nothing (QP3).

Nothing QP10 strikes is copied: the importer names what it keeps, and
everything else in the export is left behind. A land biome with no row in
the table stops the import (QP12). The file is JSON with sorted keys and
compact separators, ending in a newline, so the same export gives the same
bytes.

`read()` gives the extraction back and refuses a file whose form is not
this one; the generator and the tests read it so.

It is a development tool outside the game: the standard library alone,
importing nothing of the game, Evennia or Django, and nothing of
`tools/atlas_probe.py` either -- under `python3 -I` one tool cannot import
another, so the few constants the two share are copied, and
`tests/test_atlas_extraction.py` holds the copies equal. Run it with
``python3 -I``: an export is somebody else's file.

Status 0 when the file is written; 1 when the export cannot be read, a
biome has no row, or the result is not in the extraction's form.

WHAT IT TAKES FROM THE GENERATOR (read at v1.162.0, commit 65c74ff)
-------------------------------------------------------------------
Read in `tools/atlas_probe.py`'s docstring and in Knagoz's export of
2026-12-18: `SEA_LEVEL` is 20, land is a height at or above it; a packed
cell's `biome` is an index into `pack.biomes`, whose rows carry a `name`;
a packed cell's `f` is an index into `pack.features`, whose rows carry a
`type` of `ocean`, `lake` or `island`; a cell's `routes` maps a
neighbour's id to a route's id; a route's points are `[x, y, cell]`;
`pack.burgs` begins with a 0 in place of a burg, and `pack.markers` begins
with a marker whose id is 0.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "world" / "atlas" / "knagoz.json"

# Copied from tools/atlas_probe.py; tests/test_atlas_extraction.py holds them equal.
SEA_LEVEL = 20
QP10_CELL_FIELDS = ("pop", "development", "prosperity", "province", "good", "market")
QP10_PACK_KEYS = ("goods", "markets", "deals", "provinces")
FULL_EXPORT_KEYS = ("info", "settings", "pack", "grid")

# Biome Fragments Design BF2: the generator's twelve land biomes to the
# project's keys (`world.room_fragments.BIOME_KEYS`). Marine is the sea and
# has no row: no land cell may read it.
BIOME_KEYS = {
    "Temperate deciduous forest": "forest",
    "Temperate rainforest": "forest",
    "Tropical seasonal forest": "jungle",
    "Tropical rainforest": "jungle",
    "Taiga": "taiga",
    "Grassland": "grassland",
    "Savanna": "savanna",
    "Wetland": "wetland",
    "Tundra": "tundra",
    "Glacier": "ice",
    "Hot desert": "desert",
    "Cold desert": "barrens",
}

CELL_COLUMNS = ["i", "p", "c", "area", "biome", "h", "r", "fl", "coast", "haven",
                "temp", "prec", "routes"]
WATER_COLUMNS = ["i", "p"]
PROVENANCE_KEYS = ("generator", "version", "seed", "mapId", "exportedAt", "mapName",
                   "width", "height", "settings", "export_sha256", "map_sha256")
SETTINGS_KEYS = ("distanceUnit", "distanceScale", "areaUnit", "heightUnit", "heightExponent")
TOP_KEYS = ("burgs", "cell_columns", "cells", "lakes", "markers", "provenance", "rivers",
            "routes", "water", "water_columns")
LORE_KEYS = {
    "rivers": ("i", "name", "type", "cells"),
    "lakes": ("i", "name", "group", "cells"),
    "routes": ("i", "group", "name", "cells"),
    "burgs": ("i", "name", "cell"),
    "markers": ("i", "type", "name", "cell"),
}


class NotAFullExport(Exception):
    """The file is not JSON, or not the shape of a Full export."""


class UnknownBiome(NotAFullExport):
    """A land cell's biome has no row in BIOME_KEYS."""


class BadExtraction(Exception):
    """A file that is not in the extraction's form."""


def is_land(cell: dict) -> bool:
    return cell["h"] >= SEA_LEVEL


def _rows(pack: dict, key: str) -> list[dict]:
    """A pack table's rows. A placeholder (the 0 before the burgs) is not a row."""
    return [row for row in pack.get(key) or [] if isinstance(row, dict)]


def build(data: dict, export_sha256: str, map_sha256: str) -> dict:
    """The extraction of one Full export, as a dict."""
    if not isinstance(data, dict) or any(k not in data for k in FULL_EXPORT_KEYS):
        raise NotAFullExport(f"a Full export needs the keys {', '.join(FULL_EXPORT_KEYS)}")
    info, settings, pack, grid = (data[k] for k in FULL_EXPORT_KEYS)
    try:
        cells, grid_cells = pack["cells"], grid["cells"]
        biome_names = [row["name"] for row in pack["biomes"]]
        features = pack["features"]
    except (KeyError, TypeError) as err:
        raise NotAFullExport(f"the export lacks {err}") from err

    def feature_type(cell: dict) -> str | None:
        f = cell.get("f")
        row = features[f] if isinstance(f, int) and 0 <= f < len(features) else None
        return row.get("type") if isinstance(row, dict) else None

    water = [c for c in cells if not is_land(c)]
    lake_of = {c["i"]: c["f"] for c in water if feature_type(c) == "lake"}
    sea = {c["i"] for c in water if c["i"] not in lake_of}

    rows = []
    for c in cells:
        if not is_land(c):
            continue
        b = c["biome"]
        name = biome_names[b] if isinstance(b, int) and 0 <= b < len(biome_names) else repr(b)
        if name not in BIOME_KEYS:
            raise UnknownBiome(f"cell {c['i']}: the biome {name!r} has no row in BIOME_KEYS")
        g = grid_cells[c["g"]]
        rows.append([
            c["i"], c["p"], c["c"], c["area"], BIOME_KEYS[name], c["h"], c["r"], c["fl"],
            1 if any(n in sea for n in c["c"]) else 0, c["haven"],
            g["temp"], g["prec"], sorted(set((c.get("routes") or {}).values())),
        ])

    def lore(key: str, source: list[dict]) -> list[dict]:
        return [{k: row.get(k) for k in LORE_KEYS[key]} for row in source]

    lakes = [
        {"i": f["i"], "name": f.get("name"), "group": f.get("group"),
         "cells": sorted(i for i, owner in lake_of.items() if owner == f["i"])}
        for f in features if isinstance(f, dict) and f.get("type") == "lake"
    ]
    routes = [
        {"i": r.get("i"), "group": r.get("group"), "name": r.get("name"),
         "cells": [p[2] for p in r.get("points") or [] if len(p) > 2]}
        for r in _rows(pack, "routes")
    ]
    return {
        "provenance": {
            "generator": info.get("description"),
            **{k: info.get(k) for k in ("version", "seed", "mapId", "exportedAt", "mapName",
                                         "width", "height")},
            "settings": {k: settings.get(k) for k in SETTINGS_KEYS},
            "export_sha256": export_sha256,
            "map_sha256": map_sha256,
        },
        "cell_columns": list(CELL_COLUMNS),
        "cells": rows,
        "water_columns": list(WATER_COLUMNS),
        "water": [[c["i"], c["p"]] for c in water],
        "rivers": lore("rivers", _rows(pack, "rivers")),
        "lakes": lakes,
        "routes": routes,
        "burgs": lore("burgs", _rows(pack, "burgs")),
        "markers": lore("markers", _rows(pack, "markers")),
    }


def dumps(extraction: dict) -> bytes:
    """The one form: sorted keys, compact separators, UTF-8, a closing newline."""
    text = json.dumps(extraction, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return text.encode("utf-8") + b"\n"


def check(extraction: dict) -> None:
    """Raise BadExtraction unless the dict is in the extraction's form."""
    if not isinstance(extraction, dict) or sorted(extraction) != sorted(TOP_KEYS):
        keys = sorted(extraction) if isinstance(extraction, dict) else type(extraction).__name__
        raise BadExtraction(f"the top-level keys are {keys}, not {sorted(TOP_KEYS)}")
    if extraction["cell_columns"] != CELL_COLUMNS:
        raise BadExtraction(f"cell_columns is {extraction['cell_columns']}, not {CELL_COLUMNS}")
    if extraction["water_columns"] != WATER_COLUMNS:
        raise BadExtraction(f"water_columns is {extraction['water_columns']}, not {WATER_COLUMNS}")
    for key, width in (("cells", len(CELL_COLUMNS)), ("water", len(WATER_COLUMNS))):
        for row in extraction[key]:
            if not isinstance(row, list) or len(row) != width:
                raise BadExtraction(f"a row of {key} is not {width} values: {str(row)[:80]}")
    biome = CELL_COLUMNS.index("biome")
    keys = set(BIOME_KEYS.values())
    for row in extraction["cells"]:
        if row[biome] not in keys:
            raise BadExtraction(f"cell {row[0]}: {row[biome]!r} is not a biome key")
    provenance = extraction["provenance"]
    if not isinstance(provenance, dict) or sorted(provenance) != sorted(PROVENANCE_KEYS):
        raise BadExtraction(f"the provenance's keys are not {sorted(PROVENANCE_KEYS)}")
    for key, fields in LORE_KEYS.items():
        for row in extraction[key]:
            if not isinstance(row, dict) or sorted(row) != sorted(fields):
                raise BadExtraction(f"a row of {key} does not have the fields {sorted(fields)}")


def read(path: Path) -> dict:
    """The extraction in a file, checked for its form."""
    try:
        extraction = json.loads(Path(path).read_bytes())
    except (OSError, ValueError) as err:
        raise BadExtraction(f"cannot read {path} as JSON: {err}") from err
    check(extraction)
    return extraction


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("export", type=Path, help="a Full JSON export from the generator")
    parser.add_argument("map", type=Path, help="the generator's .map the export was made from")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help=f"where to write the extraction (default {DEFAULT_OUT})")
    args = parser.parse_args(argv)
    try:
        raw = args.export.read_bytes()
        map_raw = args.map.read_bytes()
    except OSError as err:
        print(f"atlas_import: {err}", file=sys.stderr)
        return 1
    try:
        data = json.loads(raw)
        extraction = build(data, hashlib.sha256(raw).hexdigest(),
                           hashlib.sha256(map_raw).hexdigest())
        check(extraction)
    except ValueError as err:
        print(f"atlas_import: {args.export} is not JSON: {err}", file=sys.stderr)
        return 1
    except (NotAFullExport, BadExtraction) as err:
        print(f"atlas_import: {err}", file=sys.stderr)
        return 1
    except (KeyError, IndexError, TypeError) as err:
        print(f"atlas_import: {args.export} is not a Full export as read: {err!r}", file=sys.stderr)
        return 1
    out = dumps(extraction)
    args.out.write_bytes(out)
    print(f"atlas_import: {len(extraction['cells']):,} land cells and {len(extraction['water']):,} "
          f"water cells, {len(out):,} bytes, to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

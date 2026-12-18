#!/usr/bin/env python3
"""
A Full export from Azgaar's Fantasy Map Generator, read and measured (the
Atlas Design's §16 step 1, the spike; World Grid Design OQ-XG2).

    python3 -I tools/atlas_probe.py path/to/Full.json
    python3 -I tools/atlas_probe.py path/to/Full.json --json
    python3 -I tools/atlas_probe.py path/to/Full.json --write-extraction out.json

It reads one Full JSON export -- the file the generator's *Export -> JSON ->
Full* saves -- and prints what the atlas spike asks of it:

1. **Provenance**: the generator's version, the seed, the map's id and
   export time, the file's size and sha256 (Atlas QP3).
2. **Fields**: whether every field Atlas QP2 reads is present on the
   packed cells and the grid cells, which fields there QP2 does not name,
   and which of them QP10 strikes.
3. **Units and scale**: the settings' units, kilometres to a map pixel,
   the map's extent, and the land cells' areas in km² (Atlas QP6).
4. **Containment** (Atlas QQ5): points are laid inside every packed cell's
   exported polygon, near its edges too, and each is looked up the way the
   generator looks a point up -- the nearest packed cell point, its
   `Pack.findCell` -- to see whether that lookup lands in the polygon the
   point was laid in. Mismatches are counted by kind of cell (land, coast,
   shore water, lake, ocean) with how close to an edge they lay.
5. **The slim extraction** (Atlas QP2): built in memory for the land cells
   and the named lore beside them, its size raw and gzipped, and how long
   Python takes to parse it and the export.

It decides nothing. How many rooms a cell holds is Atlas QQ2 and is read
off Adam's own world; ``--room-m`` only prints what a room size would give
on the map read. The extraction it builds is a measurement, not the
importer's (Atlas §16 step 2, QQ6): its field list follows QP2 as written
and its height is the generator's raw value, since the bands are not
fixed.

It is a development tool outside the game: the standard library alone,
importing nothing of the game, Evennia or Django, so it runs in any shell
with Python 3.10 (see `tools/README.md`). Run it with ``python3 -I``: an
export is somebody else's file, and the flag keeps the current directory
off the import path. Its tests are `tests/test_atlas_probe.py`.

Status 0 when the report is printed, whatever it found; 1 when the file
cannot be read as a Full export.

WHAT IT TAKES FROM THE GENERATOR (read at v1.162.0, commit 65c74ff)
-------------------------------------------------------------------
- ``KM_IN_DISTANCE_UNIT`` is `src/model/units.ts:163-170`. A unit not in
  it is the generator's *custom* unit and has no kilometres: the probe
  says so and prints map units.
- A distance is pixels times ``settings.distanceScale``; an area is the
  cell's ``area`` times the scale squared (`units.ts:183-185`, `:258-260`).
- ``SEA_LEVEL`` is 20 (`src/utils/height-utils.ts:2`); land is a height at
  or above it. Temperature on a grid cell is in °C whatever the export's
  ``temperatureScale`` shows (`units.ts:16-19`), and precipitation is the
  value times 100 mm (`units.ts:63-65`).
- The distance unit's default comes from the browser's language:
  ``en-US`` and ``en-GB`` give miles and feet, ``en-US`` also °F, every
  other language km, m and °C (`src/model/options/options-model.ts:52-53`,
  `:83-86`). The scale itself is rolled from the seed (`:337-339`). The
  same seed therefore gives "2 mi" a pixel in one browser and "2 km" in
  another -- which is why the probe reads unit and scale together.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import random
import statistics
import sys
import time
from pathlib import Path

KM_IN_DISTANCE_UNIT = {
    "km": 1.0,
    "mi": 1.609344,
    "lg": 4.828032,
    "vr": 1.0668,
    "nmi": 1.852,
    "nlg": 5.556,
}
SEA_LEVEL = 20

# What Atlas QP2 reads from a packed cell, and what the probe needs besides
# to check containment (`v`) and to tell a lake (`f`) from the sea.
QP2_CELL_FIELDS = ("i", "p", "c", "area", "biome", "h", "r", "fl", "t", "haven", "g")
PROBE_CELL_FIELDS = ("v", "f")
OPTIONAL_CELL_FIELDS = ("routes",)  # present only on cells a route crosses
QP2_GRID_FIELDS = ("temp", "prec")
# QP10's strikes as they appear in the export.
QP10_CELL_FIELDS = ("pop", "development", "prosperity", "province", "good", "market")
QP10_PACK_KEYS = ("goods", "markets", "deals", "provinces")
FULL_EXPORT_KEYS = ("info", "settings", "pack", "grid")

SAMPLE_SEED = 20261218


class NotAFullExport(Exception):
    """The file is not JSON, or not the shape of a Full export."""


def load(path: Path, repeats: int = 3) -> tuple[dict, dict]:
    """The export, and facts about the file: size, sha256, parse seconds."""
    try:
        raw = path.read_bytes()
    except OSError as err:
        raise NotAFullExport(f"cannot read {path}: {err}") from err
    timings = []
    data = None
    for _ in range(max(1, repeats)):
        start = time.perf_counter()
        try:
            data = json.loads(raw)
        except ValueError as err:
            raise NotAFullExport(f"{path} is not JSON: {err}") from err
        timings.append(time.perf_counter() - start)
    if not isinstance(data, dict) or any(k not in data for k in FULL_EXPORT_KEYS):
        raise NotAFullExport(
            f"{path} is not a Full export: it needs the keys {', '.join(FULL_EXPORT_KEYS)}"
        )
    pack, grid = data["pack"], data["grid"]
    if not isinstance(pack, dict) or not isinstance(pack.get("cells"), list):
        raise NotAFullExport(f"{path}: pack.cells is not a list of cells")
    if not isinstance(grid, dict) or not isinstance(grid.get("cells"), list):
        raise NotAFullExport(f"{path}: grid.cells is not a list of cells")
    facts = {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "parse_seconds": statistics.median(timings),
    }
    return data, facts


def provenance(data: dict) -> dict:
    info = data["info"]
    return {k: info.get(k) for k in ("version", "seed", "mapId", "exportedAt", "mapName", "width", "height")}


def units(data: dict) -> dict:
    """The settings' units, and kilometres to a pixel where the unit has any."""
    s = data["settings"]
    unit = s.get("distanceUnit")
    scale = s.get("distanceScale")
    km_per_unit = KM_IN_DISTANCE_UNIT.get(unit)
    km_per_px = km_per_unit * scale if (km_per_unit and isinstance(scale, (int, float))) else None
    info = data["info"]
    width, height = info.get("width"), info.get("height")
    extent = None
    if km_per_px and isinstance(width, (int, float)) and isinstance(height, (int, float)):
        extent = (width * km_per_px, height * km_per_px)
    return {
        "distanceUnit": unit,
        "distanceScale": scale,
        "areaUnit": s.get("areaUnit"),
        "heightUnit": s.get("heightUnit"),
        "heightExponent": s.get("heightExponent"),
        "temperatureScale": s.get("temperatureScale"),
        "km_per_unit": km_per_unit,
        "km_per_px": km_per_px,
        "extent_km": extent,
    }


def fields(data: dict) -> dict:
    cells = data["pack"]["cells"]
    grid_cells = data["grid"]["cells"]
    seen = set()
    for cell in cells:
        seen.update(cell)
    grid_seen = set()
    for cell in grid_cells:
        grid_seen.update(cell)
    wanted = QP2_CELL_FIELDS + PROBE_CELL_FIELDS
    # A field is present only when every cell carries it (`routes` aside).
    missing = [f for f in wanted if not all(f in c for c in cells)]
    grid_missing = [f for f in QP2_GRID_FIELDS if not all(f in c for c in grid_cells)]
    named = set(wanted) | set(OPTIONAL_CELL_FIELDS)
    return {
        "cell_fields": sorted(seen),
        "missing": missing,
        "grid_missing": grid_missing,
        "not_in_qp2": sorted(seen - named),
        "qp10_cell_fields_present": [f for f in QP10_CELL_FIELDS if f in seen],
        "qp10_pack_keys_present": [k for k in QP10_PACK_KEYS if k in data["pack"]],
        "pack_keys": sorted(data["pack"]),
    }


def is_land(cell: dict) -> bool:
    return cell.get("h", 0) >= SEA_LEVEL


def land_areas_km2(data: dict, u: dict) -> list[float] | None:
    """Every land cell's area in km², or None where the unit has no km."""
    if not u["km_per_px"]:
        return None
    factor = u["km_per_px"] ** 2
    return [c["area"] * factor for c in data["pack"]["cells"] if is_land(c)]


def area_summary(areas: list[float]) -> dict:
    ordered = sorted(areas)
    pct = lambda q: ordered[min(len(ordered) - 1, int(q * len(ordered)))]
    return {
        "cells": len(ordered),
        "min": ordered[0],
        "p10": pct(0.10),
        "median": statistics.median(ordered),
        "mean": statistics.fmean(ordered),
        "p90": pct(0.90),
        "max": ordered[-1],
        "total": math.fsum(ordered),
    }


# --- containment (Atlas QQ5) ---------------------------------------------------


class NearestPoint:
    """The nearest of a set of points, found through a bucket grid."""

    def __init__(self, points: list[tuple[float, float]]):
        self.points = points
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        self.x0, self.y0 = min(xs), min(ys)
        span = max(max(xs) - self.x0, max(ys) - self.y0, 1e-9)
        self.size = max(span / max(1.0, math.sqrt(len(points))), 1e-9)
        self.buckets: dict[tuple[int, int], list[int]] = {}
        for i, (x, y) in enumerate(points):
            self.buckets.setdefault(self._key(x, y), []).append(i)

    def _key(self, x: float, y: float) -> tuple[int, int]:
        return (int((x - self.x0) // self.size), int((y - self.y0) // self.size))

    def find(self, x: float, y: float) -> tuple[int, float]:
        """(index, squared distance) of the nearest point."""
        kx, ky = self._key(x, y)
        best, best_d = -1, math.inf
        ring = 0
        while True:
            for bx in range(kx - ring, kx + ring + 1):
                for by in range(ky - ring, ky + ring + 1):
                    if ring and max(abs(bx - kx), abs(by - ky)) != ring:
                        continue
                    for i in self.buckets.get((bx, by), ()):
                        px, py = self.points[i]
                        d = (px - x) ** 2 + (py - y) ** 2
                        if d < best_d:
                            best, best_d = i, d
            # every bucket outside this ring lies at least `ring * size` away
            if best >= 0 and (ring * self.size) ** 2 >= best_d:
                return best, best_d
            ring += 1


def cell_kind(cell: dict, features: list) -> str:
    """land, coast (land by the sea or a lake), shore (water by land), lake, ocean."""
    if is_land(cell):
        return "coast" if cell.get("t") == 1 else "land"
    if cell.get("t") == -1:
        return "shore"
    feature = features[cell["f"]] if 0 <= cell.get("f", -1) < len(features) else None
    if isinstance(feature, dict) and feature.get("type") == "lake":
        return "lake"
    return "ocean"


def _edge_distance(x: float, y: float, poly: list[tuple[float, float]]) -> float:
    best = math.inf
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        dx, dy = bx - ax, by - ay
        length = dx * dx + dy * dy
        t = 0.0 if length == 0 else max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / length))
        best = min(best, math.hypot(x - (ax + t * dx), y - (ay + t * dy)))
    return best


EDGE_PULL_PX = 1e-3  # how far inside an edge the edge points lie: ~2 m at 2 km a pixel


def _samples(poly: list[tuple[float, float]], per_cell: int, rng: random.Random):
    """Points inside a convex polygon: half spread over it, half EDGE_PULL_PX inside an edge."""
    cx = statistics.fmean(p[0] for p in poly)
    cy = statistics.fmean(p[1] for p in poly)
    edges = list(zip(poly, poly[1:] + poly[:1]))
    for n in range(per_cell):
        (ax, ay), (bx, by) = edges[n % len(edges)]
        if n % 2:
            # by the edge: a point on it, moved EDGE_PULL_PX toward the middle
            t = rng.random()
            ex, ey = ax + t * (bx - ax), ay + t * (by - ay)
            span = math.hypot(cx - ex, cy - ey) or 1.0
            pull = min(EDGE_PULL_PX, span / 2) / span
            yield ex + pull * (cx - ex), ey + pull * (cy - ey)
        else:
            u, v = rng.random(), rng.random()
            if u + v > 1:
                u, v = 1 - u, 1 - v
            yield cx + u * (ax - cx) + v * (bx - cx), cy + u * (ay - cy) + v * (by - cy)


def _inside(x: float, y: float, poly: list[tuple[float, float]]) -> bool:
    """Whether a point lies in a convex polygon, its edges included."""
    sign = 0.0
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        cross = (bx - ax) * (y - ay) - (by - ay) * (x - ax)
        if cross:
            if not sign:
                sign = cross
            elif (cross > 0) != (sign > 0):
                return False
    return True


def coverage(data: dict, points: int = 20000, seed: int = SAMPLE_SEED) -> dict:
    """Points spread over the whole map, each looked up by the nearest cell point.

    A point inside the polygon of the cell it found is covered. A point
    outside it is either inside a neighbour's polygon -- a real mismatch --
    or inside no packed polygon at all: the generator keeps no cell for deep
    ocean (`src/model/graph/pack-generator.ts:35`), and the lookup then
    answers the nearest cell, which the report says the kind of.
    """
    pack = data["pack"]
    cells, vertices, features = pack["cells"], pack.get("vertices") or [], pack.get("features") or []
    width, height = data["info"].get("width"), data["info"].get("height")
    if not (isinstance(width, (int, float)) and isinstance(height, (int, float))):
        return {"points": 0}
    nearest = NearestPoint([tuple(c["p"]) for c in cells])
    rng = random.Random(seed)

    def poly(i: int) -> list[tuple[float, float]]:
        return [tuple(vertices[v]["p"]) for v in cells[i]["v"]]

    covered = mismatched = 0
    uncovered_kinds: dict[str, int] = {}
    for _ in range(points):
        x, y = rng.uniform(0, width), rng.uniform(0, height)
        found, _ = nearest.find(x, y)
        try:
            if _inside(x, y, poly(found)):
                covered += 1
                continue
            if any(_inside(x, y, poly(j)) for j in cells[found]["c"]):
                mismatched += 1
                continue
        except (IndexError, KeyError, TypeError):
            pass
        kind = cell_kind(cells[found], features)
        uncovered_kinds[kind] = uncovered_kinds.get(kind, 0) + 1
    return {"points": points, "covered": covered, "mismatched": mismatched,
            "uncovered_nearest_kinds": uncovered_kinds}


def containment(data: dict, per_cell: int = 12, seed: int = SAMPLE_SEED) -> dict:
    """Atlas QQ5: does the nearest cell point land in the polygon a point lies in?"""
    pack = data["pack"]
    cells = pack["cells"]
    vertices = pack.get("vertices") or []
    features = pack.get("features") or []
    points = [tuple(c["p"]) for c in cells]
    nearest = NearestPoint(points)
    rng = random.Random(seed)
    by_kind: dict[str, dict] = {}
    skipped = 0
    for index, cell in enumerate(cells):
        try:
            poly = [tuple(vertices[v]["p"]) for v in cell["v"]]
        except (IndexError, KeyError, TypeError):
            skipped += 1
            continue
        if len(poly) < 3:
            skipped += 1
            continue
        kind = by_kind.setdefault(
            cell_kind(cell, features),
            {"cells": 0, "samples": 0, "mismatches": 0, "cells_with_mismatch": 0, "max_edge_px": 0.0},
        )
        kind["cells"] += 1
        hit = False
        for x, y in _samples(poly, per_cell, rng):
            kind["samples"] += 1
            found, found_d = nearest.find(x, y)
            if found == index:
                continue
            own = (points[index][0] - x) ** 2 + (points[index][1] - y) ** 2
            if math.isclose(own, found_d, rel_tol=0, abs_tol=1e-9):
                continue  # equidistant: a point on the bisector, either answer is the cell
            kind["mismatches"] += 1
            hit = True
            kind["max_edge_px"] = max(kind["max_edge_px"], _edge_distance(x, y, poly))
        if hit:
            kind["cells_with_mismatch"] += 1
    return {"per_cell": per_cell, "seed": seed, "skipped_cells": skipped, "by_kind": by_kind}


# --- the slim extraction (Atlas QP2) ------------------------------------------


def extraction(data: dict) -> dict:
    """QP2's slim extraction, as written, for measuring -- not the importer's."""
    pack, grid_cells = data["pack"], data["grid"]["cells"]
    cells = []
    for c in pack["cells"]:
        if not is_land(c):
            continue
        g = grid_cells[c["g"]] if 0 <= c.get("g", -1) < len(grid_cells) else {}
        routes = sorted(set((c.get("routes") or {}).values()))
        cells.append([
            c["i"], c["p"], c["c"], c["area"], c["biome"], c["h"],
            c["r"], c["fl"], 1 if c.get("t") == 1 else 0, c["haven"],
            g.get("temp"), g.get("prec"), routes,
        ])

    def named(rows, keep):
        return [{k: r.get(k) for k in keep} for r in rows if isinstance(r, dict) and r.get("i")]

    lakes = [f for f in pack.get("features") or [] if isinstance(f, dict) and f.get("type") == "lake"]
    routes = []
    for r in pack.get("routes") or []:
        if isinstance(r, dict) and "points" in r:
            routes.append({"i": r.get("i"), "group": r.get("group"), "name": r.get("name"),
                           "cells": [p[2] for p in r["points"] if len(p) > 2]})
    return {
        "provenance": {**provenance(data), "settings": {k: data["settings"].get(k) for k in
                       ("distanceUnit", "distanceScale", "areaUnit", "heightUnit", "heightExponent")}},
        "cell_columns": ["i", "p", "c", "area", "biome", "h", "r", "fl", "coast", "haven",
                         "temp", "prec", "routes"],
        "cells": cells,
        "rivers": named(pack.get("rivers") or [], ("i", "name", "type", "cells")),
        "lakes": named(lakes, ("i", "name", "cells", "group")),
        "routes": routes,
        "burgs": named(pack.get("burgs") or [], ("i", "name", "cell")),
        "markers": named(pack.get("markers") or [], ("i", "type", "name", "cell")),
    }


def extraction_size(extract: dict, repeats: int = 3) -> dict:
    raw = json.dumps(extract, separators=(",", ":")).encode()
    timings = []
    for _ in range(repeats):
        start = time.perf_counter()
        json.loads(raw)
        timings.append(time.perf_counter() - start)
    return {
        "bytes": len(raw),
        "gzip_bytes": len(gzip.compress(raw, mtime=0)),
        "parse_seconds": statistics.median(timings),
        "land_cells": len(extract["cells"]),
        "rivers": len(extract["rivers"]),
        "lakes": len(extract["lakes"]),
        "routes": len(extract["routes"]),
        "burgs": len(extract["burgs"]),
        "markers": len(extract["markers"]),
    }


# --- the report ----------------------------------------------------------------


def probe(path: Path, per_cell: int = 12) -> tuple[dict, dict]:
    data, facts = load(path)
    u = units(data)
    areas = land_areas_km2(data, u)
    extract = extraction(data)
    report = {
        "file": {"path": str(path), **facts},
        "provenance": provenance(data),
        "counts": {"pack_cells": len(data["pack"]["cells"]), "grid_cells": len(data["grid"]["cells"]),
                   "land_cells": sum(1 for c in data["pack"]["cells"] if is_land(c))},
        "fields": fields(data),
        "units": u,
        "land_area_km2": area_summary(areas) if areas else None,
        "containment": containment(data, per_cell),
        "coverage": coverage(data),
        "extraction": extraction_size(extract),
    }
    return report, extract


def _fmt(n: float) -> str:
    return f"{n:,.1f}" if abs(n) < 1000 else f"{n:,.0f}"


def render(report: dict, room_m: list[float]) -> str:
    out = []
    f, p, u = report["file"], report["provenance"], report["units"]
    out.append(f"export   {f['path']}  {f['bytes']:,} bytes  sha256 {f['sha256'][:16]}")
    out.append(f"         parsed by json.loads in {f['parse_seconds']*1000:.0f} ms (median of 3)")
    out.append(f"map      {p['mapName']!r}  generator {p['version']}  seed {p['seed']}  "
               f"mapId {p['mapId']}  {p['width']}x{p['height']} px  exported {p['exportedAt']}")
    c = report["counts"]
    out.append(f"cells    {c['pack_cells']:,} packed, {c['land_cells']:,} of them land; {c['grid_cells']:,} grid")
    fl = report["fields"]
    out.append("fields   QP2's packed-cell and grid fields: " +
               ("all present" if not fl["missing"] and not fl["grid_missing"]
                else f"MISSING {fl['missing'] + fl['grid_missing']}"))
    out.append(f"         on the cells but not in QP2: {', '.join(fl['not_in_qp2']) or 'none'}")
    out.append(f"         QP10 strikes, present: cells {fl['qp10_cell_fields_present']}, "
               f"pack {fl['qp10_pack_keys_present']}")
    out.append(f"units    distance {u['distanceScale']} {u['distanceUnit']} a pixel, area "
               f"{u['areaUnit']}, height {u['heightUnit']} (exponent {u['heightExponent']}), "
               f"temperature shown in {u['temperatureScale']} (stored in °C)")
    if u["km_per_px"]:
        w, h = u["extent_km"]
        out.append(f"scale    {u['km_per_px']:.4g} km a pixel; the map is {_fmt(w)} × {_fmt(h)} km")
    else:
        out.append(f"scale    {u['distanceUnit']!r} is a custom unit with no kilometres: areas stay in map units")
    a = report["land_area_km2"]
    if a:
        out.append(f"land     cell area km²: min {_fmt(a['min'])}, p10 {_fmt(a['p10'])}, median "
                   f"{_fmt(a['median'])}, mean {_fmt(a['mean'])}, p90 {_fmt(a['p90'])}, max {_fmt(a['max'])}; "
                   f"all land {_fmt(a['total'])} km²")
        out.append(f"         a median cell is about {_fmt(math.sqrt(a['median']))} km across")
        for metres in room_m:
            per_side = math.sqrt(a["median"]) * 1000 / metres
            out.append(f"         at {metres:g} m a room the median cell is about "
                       f"{per_side:,.0f} × {per_side:,.0f} = {per_side**2:,.0f} rooms")
    k = report["containment"]
    out.append(f"QQ5      {k['per_cell']} points laid in every cell's polygon, half of them "
               f"{EDGE_PULL_PX:g} px inside an edge; looked up as the generator does (nearest cell point)")
    for kind in ("land", "coast", "shore", "lake", "ocean"):
        r = k["by_kind"].get(kind)
        if not r:
            continue
        line = (f"         {kind:<6} {r['cells']:>6,} cells {r['samples']:>8,} points  "
                f"{r['mismatches']:,} mismatched")
        if r["mismatches"]:
            line += f" in {r['cells_with_mismatch']:,} cells, all within {r['max_edge_px']:.3g} px of an edge"
        out.append(line)
    if k["skipped_cells"]:
        out.append(f"         {k['skipped_cells']} cells had no usable polygon and were skipped")
    cv = report["coverage"]
    if cv.get("points"):
        uncovered = sum(cv["uncovered_nearest_kinds"].values())
        out.append(f"         {cv['points']:,} points over the whole map: {cv['covered']:,} in the polygon of the cell "
                   f"found, {cv['mismatched']:,} in a neighbour's, {uncovered:,} in no packed polygon "
                   f"(nearest cell: {cv['uncovered_nearest_kinds'] or 'none'})")
    e = report["extraction"]
    out.append(f"extract  {e['land_cells']:,} land cells, {e['rivers']} rivers, {e['lakes']} lakes, "
               f"{e['routes']} routes, {e['burgs']} burgs, {e['markers']} markers")
    out.append(f"         {e['bytes']:,} bytes ({e['gzip_bytes']:,} gzipped), parsed in "
               f"{e['parse_seconds']*1000:.0f} ms; {e['bytes']/f['bytes']:.1%} of the export")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("export", type=Path, help="a Full JSON export from the generator")
    parser.add_argument("--json", action="store_true", help="print the report as JSON")
    parser.add_argument("--samples", type=int, default=12, help="points laid in each cell (default 12)")
    parser.add_argument("--room-m", type=float, action="append", default=[],
                        help="print what a room of this many metres would give (repeatable)")
    parser.add_argument("--write-extraction", type=Path, help="also write the slim extraction here")
    args = parser.parse_args(argv)
    try:
        report, extract = probe(args.export, max(1, args.samples))
    except NotAFullExport as err:
        print(f"atlas_probe: {err}", file=sys.stderr)
        return 1
    if args.write_extraction:
        args.write_extraction.write_text(json.dumps(extract, separators=(",", ":")))
    print(json.dumps(report, indent=2) if args.json else render(report, args.room_m))
    return 0


if __name__ == "__main__":
    sys.exit(main())

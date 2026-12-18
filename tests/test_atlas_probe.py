"""
The atlas probe reads a Full export the way the atlas spike needs it read
(Atlas Design §16 step 1, QQ5; World Grid Design OQ-XG2).

`tools/atlas_probe.py` decides nothing, so its ways to fail are to report
a lookup as sound when it is not, to get a unit wrong by a factor, or to
let a struck field into the extraction it measures. These tests build a
tiny export by hand -- a 3 × 3 lattice of square cells with each cell's
point at its centre, which is exactly a Voronoi diagram -- and say what
the probe must find in it, and what it must find once the lattice is
spoiled.

They import nothing of the game, Evennia or Django, and are plain
`unittest.TestCase`s: the suite runs them with everything else, and they
also run in a shell without the game's environment,

    python3 -m unittest tests.test_atlas_probe

from the repository root.
"""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools import atlas_probe

SIDE = 3  # cells to a side
STEP = 2.0  # pixels to a cell


def lattice(unit="km", scale=2):
    """A Full export of a 3 × 3 lattice: the middle cell land, the rest sea.

    Cell i sits at row i // 3, column i % 3, its point at the square's
    centre. The middle cell (4) is coastal land; the others are shore water
    beside it (t = -1). Each packed cell names grid cell i + 100, so the
    extraction has to follow `g` to find temperature and precipitation.
    """
    vertices = []
    vid = {}
    for vy in range(SIDE + 1):
        for vx in range(SIDE + 1):
            vid[(vx, vy)] = len(vertices)
            vertices.append({"i": len(vertices), "p": [vx * STEP, vy * STEP]})
    cells = []
    for i in range(SIDE * SIDE):
        row, col = divmod(i, SIDE)
        corners = [(col, row), (col + 1, row), (col + 1, row + 1), (col, row + 1)]
        neighbours = [
            r * SIDE + c
            for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
            if 0 <= r < SIDE and 0 <= c < SIDE
        ]
        land = i == 4
        cells.append({
            "i": i, "v": [vid[c] for c in corners], "c": neighbours,
            "p": [col * STEP + STEP / 2, row * STEP + STEP / 2], "g": i + 100,
            "h": 40 if land else 10, "area": STEP * STEP, "f": 1 if land else 2,
            "t": 1 if land else -1, "haven": 0, "harbor": 0, "fl": 5, "r": 0,
            "conf": 0, "biome": 6 if land else 0, "s": 0, "pop": 7, "culture": 0,
            "burg": 0, "state": 0, "religion": 0, "province": 0, "good": 3,
            "market": 2, "development": 1, "prosperity": 1,
        })
    grid_cells = [{"i": j, "h": 0, "temp": 0, "prec": 0} for j in range(200)]
    grid_cells[104] = {"i": 104, "h": 40, "temp": 12, "prec": 9}
    return {
        "info": {"version": "1.162.0", "seed": "1", "mapId": 7, "exportedAt": "x",
                 "mapName": "Lattice", "width": SIDE * STEP, "height": SIDE * STEP},
        "settings": {"distanceUnit": unit, "distanceScale": scale, "areaUnit": "square",
                     "heightUnit": "m", "heightExponent": 2, "temperatureScale": "°C"},
        "pack": {"cells": cells, "vertices": vertices,
                 "features": [0, {"i": 1, "type": "island"}, {"i": 2, "type": "ocean"}],
                 "rivers": [], "routes": [], "burgs": [0], "markers": [],
                 "goods": [], "markets": [], "deals": []},
        "grid": {"cells": grid_cells},
    }


def mismatches(report):
    return sum(k["mismatches"] for k in report["by_kind"].values())


class TestContainment(unittest.TestCase):
    """QQ5: the nearest cell point against the polygon a point lies in."""

    def test_a_true_voronoi_lattice_has_no_mismatch(self):
        data = lattice()
        self.assertEqual(mismatches(atlas_probe.containment(data, per_cell=40)), 0)
        cover = atlas_probe.coverage(data, points=2000)
        self.assertEqual(cover["covered"], 2000)
        self.assertEqual(cover["mismatched"], 0)

    def test_a_point_moved_off_its_polygon_is_caught(self):
        # Cell 3's point is moved right, toward cell 4: the left part of cell
        # 4's square is then nearer to cell 3's point. The check must say so,
        # under the kind of the cell whose polygon the points were laid in.
        data = lattice()
        data["pack"]["cells"][3]["p"] = [2.6, 3.0]
        report = atlas_probe.containment(data, per_cell=40)
        self.assertGreater(report["by_kind"]["coast"]["mismatches"], 0)
        self.assertEqual(report["by_kind"]["coast"]["cells_with_mismatch"], 1)
        self.assertGreater(atlas_probe.coverage(data, points=2000)["mismatched"], 0)

    def test_a_map_area_with_no_cell_is_uncovered_not_mismatched(self):
        # The generator keeps no cell for deep ocean, so part of the map lies
        # in no packed polygon. Points there are reported as uncovered, with
        # the kind of the cell the lookup answered -- not as mismatches.
        data = lattice()
        cells = data["pack"]["cells"]
        del cells[8]
        for cell in cells:
            cell["c"] = [n for n in cell["c"] if n != 8]
        cover = atlas_probe.coverage(data, points=3000)
        self.assertEqual(cover["mismatched"], 0)
        self.assertEqual(set(cover["uncovered_nearest_kinds"]), {"shore"})
        self.assertAlmostEqual(sum(cover["uncovered_nearest_kinds"].values()) / 3000, 1 / 9, delta=0.03)

    def test_the_lookup_finds_the_nearest_point_across_buckets(self):
        points = [(0.0, 0.0), (10.0, 10.0), (9.9, 0.1)]
        finder = atlas_probe.NearestPoint(points)
        self.assertEqual(finder.find(9.0, 0.0)[0], 2)
        self.assertEqual(finder.find(9.0, 9.0)[0], 1)
        self.assertEqual(finder.find(-5.0, -5.0)[0], 0)


class TestUnits(unittest.TestCase):
    """Unit and scale are read together; a custom unit has no kilometres."""

    def test_miles_are_turned_into_kilometres(self):
        u = atlas_probe.units(lattice(unit="mi", scale=2))
        self.assertAlmostEqual(u["km_per_px"], 2 * 1.609344)
        self.assertAlmostEqual(u["extent_km"][0], 6 * 2 * 1.609344)

    def test_a_cell_area_is_the_scale_squared(self):
        # area 4 px² at 2 km a pixel is 16 km², not 8
        areas = atlas_probe.land_areas_km2(lattice(), atlas_probe.units(lattice()))
        self.assertEqual(areas, [16.0])

    def test_a_custom_unit_gives_no_kilometres(self):
        data = lattice(unit="days' ride")
        u = atlas_probe.units(data)
        self.assertIsNone(u["km_per_px"])
        self.assertIsNone(atlas_probe.land_areas_km2(data, u))


class TestFieldsAndExtraction(unittest.TestCase):
    """QP2's fields are checked on every cell; QP10's never reach the extraction."""

    def test_a_field_missing_from_one_cell_is_reported(self):
        data = lattice()
        del data["pack"]["cells"][5]["fl"]
        self.assertEqual(atlas_probe.fields(data)["missing"], ["fl"])

    def test_the_struck_fields_are_found_in_the_export(self):
        f = atlas_probe.fields(lattice())
        self.assertIn("good", f["qp10_cell_fields_present"])
        self.assertIn("deals", f["qp10_pack_keys_present"])

    def test_the_extraction_keeps_land_and_reads_the_grid_cell(self):
        extract = atlas_probe.extraction(lattice())
        self.assertEqual(len(extract["cells"]), 1)
        row = dict(zip(extract["cell_columns"], extract["cells"][0]))
        self.assertEqual(row["i"], 4)
        self.assertEqual((row["temp"], row["prec"]), (12, 9))
        self.assertEqual(row["coast"], 1)

    def test_no_struck_field_reaches_the_extraction(self):
        extract = atlas_probe.extraction(lattice())
        text = json.dumps(extract)
        for name in atlas_probe.QP10_CELL_FIELDS + atlas_probe.QP10_PACK_KEYS:
            self.assertNotIn(name, extract["cell_columns"])
            self.assertNotIn(f'"{name}"', text)


class TestTheCommand(unittest.TestCase):
    """The command's statuses: 0 with a report, 1 for a file that is not an export."""

    def run_main(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "export.json"
            path.write_text(data if isinstance(data, str) else json.dumps(data))
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                status = atlas_probe.main([str(path), "--samples", "4"])
        return status, out.getvalue(), err.getvalue()

    def test_a_full_export_gives_a_report(self):
        status, out, _ = self.run_main(lattice())
        self.assertEqual(status, 0)
        self.assertIn("2 km a pixel", out)
        self.assertIn("0 mismatched", out)

    def test_json_that_is_not_a_full_export(self):
        data = lattice()
        del data["grid"]
        status, out, err = self.run_main(data)
        self.assertEqual((status, out), (1, ""))
        self.assertIn("not a Full export", err)

    def test_a_file_that_is_not_json(self):
        status, _, err = self.run_main("<svg/>")
        self.assertEqual(status, 1)
        self.assertIn("not JSON", err)


if __name__ == "__main__":
    unittest.main()

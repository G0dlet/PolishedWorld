"""
The frozen extraction and the importer that writes it (Large Surfaces
Decomposition LS-T1, LSD1; Atlas Design QP1-QP3, QP10, QP12).

`world/atlas/knagoz.json` is what the generator of the large surfaces
reads, and nothing else. These tests hold its form on the committed file,
and the importer's rules on a small export made up here: a 3 x 3 lattice
with sea, a lake and land, so that a cell beside the lake alone, a cell
beside the sea, a river that runs off the packed cells, a marker whose id
is 0 and every field QP10 strikes are each there to be read.

The importer's ways to fail are to let a struck field through, to leave
the water cells out (a coast cell then swells into the sea, LSD1), to read
a lake's shore as the sea's (LSD5), to give a biome with no row a key
anyway (QP12), and to write the same export as other bytes.

They import nothing of Evennia or Django, and are plain
`unittest.TestCase`s: the suite runs them with everything else, and they
also run in a shell without the game's environment,

    python3 -m unittest tests.test_atlas_extraction

from the repository root.
"""

import copy
import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path

from tools import atlas_import, atlas_probe
from world.room_fragments import BIOME_KEYS

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "world" / "atlas"
EXTRACTION = ATLAS / "knagoz.json"
MAP = ATLAS / "knagoz.map"

STRUCK = set(atlas_probe.QP10_CELL_FIELDS) | set(atlas_probe.QP10_PACK_KEYS)

# The lattice, cell i at row i // 3, column i % 3:
#
#     0 sea    1 sea    2 lake
#     3 land   4 land   5 land
#     6 sea    7 land   8 land
#
# Land 3, 4 and 7 touch the sea; 5 touches the lake and no sea; 8 touches
# no water at all.
SEA, LAKE = (0, 1, 6), (2,)
BIOMES = ["Marine", "Temperate deciduous forest", "Taiga", "Glacier"]
LAND_BIOME = {3: 1, 4: 1, 5: 2, 7: 3, 8: 1}


def made_up_export():
    """A Full export of the lattice above, struck fields and all."""
    cells = []
    for i in range(9):
        row, col = divmod(i, 3)
        neighbours = [
            r * 3 + c
            for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
            if 0 <= r < 3 and 0 <= c < 3
        ]
        land = i in LAND_BIOME
        cells.append({
            "i": i, "v": [], "c": neighbours, "p": [col * 2.0 + 1.0, row * 2.0 + 1.0],
            "g": i + 100, "h": 30 + i if land else 5, "area": 4,
            "f": 3 if land else (2 if i in LAKE else 1), "t": 1 if land else -1,
            "haven": 0, "harbor": 0, "fl": 10 + i, "r": 0, "conf": 0,
            "biome": LAND_BIOME.get(i, 0), "s": 0, "culture": 0, "burg": 0,
            "state": 0, "religion": 0,
            "pop": 7, "development": 1, "prosperity": 1, "province": 2, "good": 3, "market": 4,
        })
    cells[5]["r"] = 1
    cells[3]["routes"] = {"4": 0}
    cells[4]["routes"] = {"3": 0, "7": 0}
    cells[7]["routes"] = {"4": 0}
    grid_cells = [{"i": j, "h": 0, "temp": 0, "prec": 0} for j in range(110)]
    for i in range(9):
        grid_cells[i + 100] = {"i": i + 100, "h": 0, "temp": 10 + i, "prec": 20 + i}
    return {
        "info": {"version": "1.162.0", "description": "the generator", "seed": "42",
                 "mapId": 7, "exportedAt": "2026-12-18T00:00:00.000Z", "mapName": "Lattice",
                 "width": 6, "height": 6},
        "settings": {"distanceUnit": "km", "distanceScale": 1, "areaUnit": "square",
                     "heightUnit": "m", "heightExponent": 2, "temperatureScale": "°C"},
        "pack": {
            "cells": cells,
            "vertices": [],
            "biomes": [{"i": n, "name": name, "cost": 10} for n, name in enumerate(BIOMES)],
            "features": [0, {"i": 1, "type": "ocean", "name": "Windy"},
                         {"i": 2, "type": "lake", "name": "Mere", "group": "freshwater", "cells": 1},
                         {"i": 3, "type": "island", "land": True}],
            # The river ends at -1, as nine references in Knagoz's rivers do.
            "rivers": [{"i": 1, "name": "Brook", "type": "River", "cells": [5, 4, -1],
                        "discharge": 9}],
            "routes": [{"i": 0, "group": "roads", "name": "Old road", "feature": 3,
                        "points": [[1.0, 3.0, 3], [3.0, 3.0, 4], [3.0, 5.0, 7]]}],
            "burgs": [0, {"i": 1, "name": "Ham", "cell": 4, "population": 2.5}],
            "markers": [{"i": 0, "type": "ruins", "name": "Stones", "cell": 7},
                        {"i": 1, "type": "caves", "name": "Hollow", "cell": 8}],
            "goods": [1], "markets": [2], "deals": [3], "provinces": [4],
        },
        "grid": {"cells": grid_cells},
    }


def build(data=None):
    return atlas_import.build(data or made_up_export(), export_sha256="e" * 64, map_sha256="m" * 64)


def rows_by_id(extraction):
    columns = extraction["cell_columns"]
    return {row[0]: dict(zip(columns, row)) for row in extraction["cells"]}


def all_keys(value):
    """Every dict key anywhere in a JSON value."""
    if isinstance(value, dict):
        for key, inner in value.items():
            yield key
            yield from all_keys(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from all_keys(inner)


class TestTheTable(unittest.TestCase):
    """QP12, BF2: one row for each land biome, and only the project's keys:
    every one but `shore`, which a room has and no cell (Coast Design SH1)."""

    def test_twelve_rows_to_the_ten_keys(self):
        self.assertEqual(len(atlas_import.BIOME_KEYS), 12)
        self.assertEqual(set(atlas_import.BIOME_KEYS.values()), set(BIOME_KEYS) - {"shore"})

    def test_a_biome_with_no_row_fails(self):
        data = made_up_export()
        data["pack"]["biomes"][2]["name"] = "Mushroom forest"
        with self.assertRaises(atlas_import.UnknownBiome) as caught:
            build(data)
        self.assertIn("Mushroom forest", str(caught.exception))


class TestTheImporter(unittest.TestCase):
    """The rules, on the made-up export."""

    def test_land_cells_carry_qp2s_columns(self):
        rows = rows_by_id(build())
        self.assertEqual(sorted(rows), [3, 4, 5, 7, 8])
        self.assertEqual(rows[5], {
            "i": 5, "p": [5.0, 3.0], "c": [2, 8, 4], "area": 4, "biome": "taiga",
            "h": 35, "r": 1, "fl": 15, "coast": 0, "haven": 0, "temp": 15, "prec": 25,
            "routes": [],
        })
        self.assertEqual(rows[4]["routes"], [0])
        self.assertEqual(rows[7]["biome"], "ice")

    def test_the_water_cells_are_kept_with_id_and_point(self):
        extraction = build()
        self.assertEqual(extraction["water_columns"], ["i", "p"])
        self.assertEqual(extraction["water"],
                         [[0, [1.0, 1.0]], [1, [3.0, 1.0]], [2, [5.0, 1.0]], [6, [1.0, 5.0]]])

    def test_coast_is_a_step_into_the_sea_and_not_a_lake(self):
        rows = rows_by_id(build())
        self.assertEqual({i: rows[i]["coast"] for i in rows}, {3: 1, 4: 1, 5: 0, 7: 1, 8: 0})

    def test_a_lake_names_its_cells(self):
        self.assertEqual(build()["lakes"],
                         [{"i": 2, "name": "Mere", "group": "freshwater", "cells": [2]}])

    def test_the_lore_is_kept_and_marker_zero_with_it(self):
        extraction = build()
        self.assertEqual(extraction["markers"],
                         [{"i": 0, "type": "ruins", "name": "Stones", "cell": 7},
                          {"i": 1, "type": "caves", "name": "Hollow", "cell": 8}])
        self.assertEqual(extraction["burgs"], [{"i": 1, "name": "Ham", "cell": 4}])
        self.assertEqual(extraction["routes"],
                         [{"i": 0, "group": "roads", "name": "Old road", "cells": [3, 4, 7]}])

    def test_a_river_reference_off_the_cells_is_kept_as_written(self):
        self.assertEqual(build()["rivers"],
                         [{"i": 1, "name": "Brook", "type": "River", "cells": [5, 4, -1]}])

    def test_no_struck_field_is_written(self):
        extraction = build()
        self.assertFalse(STRUCK & set(all_keys(extraction)))
        self.assertFalse(STRUCK & set(extraction["cell_columns"]))
        # The made-up cells carry `pop` 7 and `market` 4; no row is longer
        # than its columns, so neither value can sit in one unnamed.
        width = len(extraction["cell_columns"])
        self.assertTrue(all(len(row) == width for row in extraction["cells"]))

    def test_the_provenance(self):
        provenance = build()["provenance"]
        self.assertEqual(provenance["seed"], "42")
        self.assertEqual(provenance["version"], "1.162.0")
        self.assertEqual(provenance["export_sha256"], "e" * 64)
        self.assertEqual(provenance["map_sha256"], "m" * 64)
        self.assertEqual(provenance["mapId"], 7)
        self.assertEqual(provenance["settings"]["distanceUnit"], "km")

    def test_the_same_export_gives_the_same_bytes(self):
        first = atlas_import.dumps(build())
        reordered = made_up_export()
        reordered["info"] = dict(reversed(list(reordered["info"].items())))
        self.assertEqual(atlas_import.dumps(build(reordered)), first)
        self.assertTrue(first.endswith(b"\n"))
        self.assertNotIn(b": ", first)
        self.assertNotIn(b", ", first)

    def test_main_writes_what_read_accepts(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            export, map_file, out = tmp / "Full.json", tmp / "x.map", tmp / "out.json"
            raw = json.dumps(made_up_export()).encode()
            export.write_bytes(raw)
            map_file.write_bytes(b"a map")
            self.assertEqual(atlas_import.main([str(export), str(map_file), "--out", str(out)]), 0)
            extraction = atlas_import.read(out)
            self.assertEqual(extraction["provenance"]["export_sha256"],
                             hashlib.sha256(raw).hexdigest())
            self.assertEqual(extraction["provenance"]["map_sha256"],
                             hashlib.sha256(b"a map").hexdigest())

    def test_read_refuses_a_file_out_of_form(self):
        good = build()
        spoiled = []
        extra = copy.deepcopy(good)
        extra["provinces"] = []
        spoiled.append(extra)
        columns = copy.deepcopy(good)
        columns["cell_columns"].append("pop")
        spoiled.append(columns)
        short = copy.deepcopy(good)
        short["cells"][0].pop()
        spoiled.append(short)
        water = copy.deepcopy(good)
        water["water"][0].append(1)
        spoiled.append(water)
        with tempfile.TemporaryDirectory() as tmp:
            for n, data in enumerate(spoiled):
                path = Path(tmp) / f"{n}.json"
                path.write_bytes(atlas_import.dumps(data))
                with self.subTest(n=n), self.assertRaises(atlas_import.BadExtraction):
                    atlas_import.read(path)

    def test_its_constants_are_the_probes(self):
        # The two tools cannot import each other under `python3 -I`, so each
        # keeps its own copy; this keeps the copies equal.
        self.assertEqual(atlas_import.SEA_LEVEL, atlas_probe.SEA_LEVEL)
        self.assertEqual(atlas_import.QP10_CELL_FIELDS, atlas_probe.QP10_CELL_FIELDS)
        self.assertEqual(atlas_import.QP10_PACK_KEYS, atlas_probe.QP10_PACK_KEYS)
        self.assertEqual(atlas_import.FULL_EXPORT_KEYS, atlas_probe.FULL_EXPORT_KEYS)


class TestTheCommittedFile(unittest.TestCase):
    """`world/atlas/knagoz.json`, as the generator will read it."""

    @classmethod
    def setUpClass(cls):
        cls.raw = EXTRACTION.read_bytes()
        cls.extraction = atlas_import.read(EXTRACTION)

    def test_it_is_written_in_the_one_form(self):
        self.assertEqual(atlas_import.dumps(self.extraction), self.raw)

    def test_its_cells(self):
        self.assertEqual(len(self.extraction["cells"]), 5975)
        self.assertEqual(len(self.extraction["water"]), 2107)
        ids = [row[0] for row in self.extraction["cells"]] + [w[0] for w in self.extraction["water"]]
        self.assertEqual(sorted(ids), list(range(8082)))

    def test_every_land_biome_is_a_key(self):
        biome = self.extraction["cell_columns"].index("biome")
        self.assertLessEqual({row[biome] for row in self.extraction["cells"]}, set(BIOME_KEYS))

    def test_the_lakes_are_water_cells(self):
        water = {w[0] for w in self.extraction["water"]}
        cells = [i for lake in self.extraction["lakes"] for i in lake["cells"]]
        self.assertEqual(len(self.extraction["lakes"]), 5)
        self.assertEqual(len(cells), 62)
        self.assertLessEqual(set(cells), water)

    def test_no_struck_field(self):
        self.assertFalse(STRUCK & set(all_keys(self.extraction)))
        self.assertFalse(STRUCK & set(self.extraction["cell_columns"]))

    def test_its_provenance(self):
        provenance = self.extraction["provenance"]
        self.assertEqual(provenance["seed"], "39274634")
        self.assertEqual(provenance["version"], "1.162.0")
        self.assertEqual(provenance["map_sha256"], hashlib.sha256(MAP.read_bytes()).hexdigest())
        readme = (ATLAS / "README.md").read_text()
        self.assertIn(provenance["export_sha256"], readme)
        self.assertRegex(provenance["export_sha256"], re.compile(r"^[0-9a-f]{64}$"))


if __name__ == "__main__":
    unittest.main()

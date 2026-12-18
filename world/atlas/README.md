# world/atlas — the atlas's source

The world atlas (`docs/system_designs/PolishedWorld_Atlas_Design.md`) is cut from one map
drawn in Azgaar's Fantasy Map Generator (`azgaar.github.io/Fantasy-Map-Generator`, MIT,
copyright Max Haniyeu). This directory holds the map's editable source and the frozen
extraction made from it (Atlas §16 step 2; Large Surfaces Decomposition LSD1). Nothing in the
game reads either: the extraction is read by the tools that generate the large surfaces' maps.

| | |
|---|---|
| File | `knagoz.map` — the generator's own save, opened only in the generator |
| Size and sha256 | 4,378,730 bytes, `ae71c1529ccea02c5474fea0f79d83ee4b0489c9197ede5bea1b5329babc2754` |
| Generator | 1.162.0 (commit `65c74ff`) |
| Map | Knagoz — seed `39274634`, template Old World, 10K points, 1920 × 1080 px |
| Units | km, m and °C; 1 km a pixel (Atlas QQ2a) |
| Chosen | 2026-12-18, by Adam (Atlas §16 step 0) |
| Extraction | `knagoz.json` — written by `python3 -I tools/atlas_import.py <Full.json> world/atlas/knagoz.map` from the Full export below; 744,730 bytes, sha256 `707f0d7cb036cf8f663921c49132b295e90c34811a82c134461c2a823d5b8227`; 5,975 land cells, 2,107 water cells, 5 lakes |

**The Full export** is not kept here. To make it again, open `knagoz.map` in the generator
(*Load*), then *Export → JSON → Full*. The export Adam made from this file on 2026-12-18
(`Knagoz Full 2026-12-18-11-23.json`, 12,131,262 bytes, sha256
`229567246fcbb052d2928bb48018850b4b9285bd3a16d5bcd078eea81cc36d73`) held 8,082 packed cells,
5,975 of them land. A new export hashes otherwise, because it carries its export time and a fresh
map id (Atlas QP3). Its `pack` and `grid` did not change between the two exports Adam made
that day. `python3 -I tools/atlas_probe.py <Full.json>` reads an export.

**The extraction** holds a row of Atlas QP2's fields for each land cell, its biome as the
project's key (Biome Fragments Design BF2), the id and point of every water cell, each lake's
cells, the rivers, routes, burgs and markers, and its provenance: the seed, the generator's
version, and the sha256 of the export and of `knagoz.map`. Nothing QP10 strikes is in it.
It is written again from a new export, never edited by hand. Adam's two exports of
2026-12-18, imported both, differed in the provenance alone: `exportedAt`, `mapId`,
`export_sha256`, and the units' settings, which were changed between them (Atlas QP3).
`tests/test_atlas_extraction.py` holds its form.

**Line ends.** The file mixes CRLF and LF. `.gitattributes` marks `world/atlas/*.map binary`,
so git keeps it to the byte. To check it, run `sha256sum world/atlas/knagoz.map`.

**Opening it.** The generator's wiki warns that a map saved by one version may need that
version to open it. If a later release refuses the file, use 1.162.0.

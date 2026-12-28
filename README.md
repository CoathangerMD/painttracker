# Paint Tracker (ROM/MINI)

A tracker for BattleTech tabletop miniatures, styled as a ComStar ROM dossier. It covers:

- logging minis by faction and unit
- moving each mini through six paint stages, from in the box to table ready
- photos for each mini
- a searchable index of 8,979 units from MegaMek, with variants, BV and PV
- force lists with Classic BV and Alpha Strike PV totals, regular lists and Flechs Sheets links

## Running it

It is one page, `index.html`, plus `units.json`. Serve the folder from any web host, such as GitHub Pages, or run `python3 -m http.server` locally and open it. Opening the file directly from disk will not load the unit index, because browsers block `fetch` on `file://`.

Outside claude.ai, records and photos are kept in the browser's own storage (IndexedDB). Use the Archive tab to save a copy.

## Unit data

`units.json` is built from [MegaMek Data](https://github.com/MegaMek/mm-data). BV and PV were worked out with MegaMek's own calculator:

1. Compile `tools/CalcBV.java` against the MegaMek source and run it over `data/mekfiles` to make `points.tsv`.
2. Run `python3 tools/build_units.py <mekfiles> points.tsv units.json`.

## Licence

The unit data and anything derived from it (`units.json`) is from MegaMek Data © the MegaMek Team, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). That makes this repository non-commercial and share-alike. BattleTech is a trademark of The Topps Company, Inc. This is an unofficial fan project.

# Travel Map Maker
 
A single-file web app for creating an image of your world travels: click the
countries (and individual US states) you've visited, then download the result
as a 1920×1080 PNG.

## Use it

Open **`index.html`** in any browser — double-clicking the file works; no
server, build, or internet connection needed. Everything (D3, TopoJSON, and
the map data) is inlined into the one file.

- **Click** a country or US state on the map to mark it visited; click again to unmark.
- **Flat map / Globe** toggle (top-left of the map): globe mode is a rotatable orthographic Earth — drag or two-finger scroll to spin it and select places in 3D.
- **Two-finger trackpad scroll pans** the flat map (or spins the globe); **pinch, Ctrl/Cmd+scroll, or a mouse wheel zooms**; dragging pans/spins too. Use zoom or the searchable list to reach small countries.
- The **Countries / US States** tabs and search box let you toggle places by name.
- Set a **map title** and pick **visited / land / ocean colors** in the sidebar.
- **Download PNG** exports a clean 1920×1080 image with your title and stats — the flat map or the globe at its current rotation, matching the active mode.
- Selections are saved in the browser (`localStorage`), so your map survives reloads.

Notes: the USA is colored state-by-state (select states in the US States tab);
Puerto Rico and other territories appear in the Countries list. Visiting at
least one US state counts the USA in the country total. The stats bar and
export subtitle also show how many of the 7 continents you've visited
(continent assignments come from Natural Earth; a US state counts as North
America).

## Rebuild

`index.html` is generated. To change the app, edit `build/template.html`, then:

```sh
cd build && python3 build.py
```

## Data & libraries (vendored in `build/`)

- [world-atlas](https://github.com/topojson/world-atlas) `countries-50m.json` (Natural Earth 1:50m)
- US states GeoJSON (US Census 20m, via PublicaMundi) — rewound at load time to d3's spherical winding convention
- [D3 v7](https://d3js.org/) and [topojson-client v3](https://github.com/topojson/topojson-client)

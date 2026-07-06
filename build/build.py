#!/usr/bin/env python3
"""Inline the JS libraries and map data into template.html, producing ../index.html.

Run from this directory: python3 build.py
"""
import csv
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

tpl = open("template.html", encoding="utf-8").read()

d3 = open("d3.min.js", encoding="utf-8").read()
topo = open("topojson-client.min.js", encoding="utf-8").read()
# json round-trip validates and minifies
world_data = json.load(open("countries-50m.json"))
world = json.dumps(world_data, separators=(",", ":"))
states = json.dumps(json.load(open("us-states.json")), separators=(",", ":"))

# Country -> continent mapping from the Natural Earth metadata TSV (world-atlas@1),
# keyed the same way the app keys countries: "c" + (feature id, or name if no id).
rows = list(csv.DictReader(open("50m.tsv", encoding="utf-8"), delimiter="\t"))
by_id = {r["iso_n3"]: r["continent"] for r in rows if r["iso_n3"] not in ("", "-99")}
by_name = {r["name"]: r["continent"] for r in rows}
continent_map = {}
for g in world_data["objects"]["countries"]["geometries"]:
    gid, name = g.get("id"), g["properties"]["name"]
    cont = by_id.get(gid) or by_name.get(name)
    assert cont, f"no continent for {gid} {name}"
    if cont != "Seven seas (open ocean)":  # Fr. S. Antarctic Lands — not one of the 7
        continent_map["c" + (gid if gid is not None else name)] = cont
continents = json.dumps(continent_map, separators=(",", ":"))

for name, content in [("d3", d3), ("topojson", topo), ("world", world), ("states", states), ("continents", continents)]:
    assert "</script" not in content.lower(), f"{name} would break the inline <script> tag"

out = (
    tpl.replace("__D3__", d3, 1)
    .replace("__TOPOJSON__", topo, 1)
    .replace("__WORLD__", world, 1)
    .replace("__STATES__", states, 1)
    .replace("__CONTINENTS__", continents, 1)
)

with open("../index.html", "w", encoding="utf-8") as f:
    f.write(out)
print(f"wrote ../index.html ({len(out):,} bytes)")

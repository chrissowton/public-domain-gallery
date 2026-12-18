#!/usr/bin/env python3
"""Checks the sample school gallery (app/school.json).

The school pictures are a closed set: they must never appear in the general
library, tags or notes, and every picture needs its image and thumbnail.
"""
import json, os, sys

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app")
load = lambda n: json.load(open(os.path.join(APP, n), encoding="utf-8"))
errs = []

sch = load("school.json")
pics = sch["paintings"]
ids = [p["id"] for p in pics]
if len(ids) != len(set(ids)):
    errs.append("duplicate school ids")

lib_ids = {p["id"] for p in load("library.json")["paintings"]}
for i in ids:
    if i in lib_ids:
        errs.append(f"{i} collides with a library id")
    if not i.startswith("SCH-"):
        errs.append(f"{i} lacks the SCH- prefix")

for name in ("library.json", "tags.json", "notes.json", "galleries.json"):
    if "SCH-" in open(os.path.join(APP, name), encoding="utf-8").read():
        errs.append(f"school ids leaked into {name}")

for p in pics:
    for key in ("t", "a", "md", "img", "th", "h", "w"):
        if not p.get(key):
            errs.append(f"{p['id']}: missing {key}")
    for key in ("img", "th"):
        if p.get(key) and not os.path.exists(os.path.join(APP, p[key])):
            errs.append(f"{p['id']}: missing file {p[key]}")

used = [pid for r in sch["gallery"]["rooms"] for pid in r.get("items", [])]
for pid in used:
    if pid not in ids:
        errs.append(f"gallery uses unknown id {pid}")
if len(sch["gallery"]["rooms"]) != 4:
    errs.append("expected 4 rooms")

if errs:
    print("\n".join(errs)); sys.exit(1)
print(f"school gallery OK: {len(pics)} pictures, {len(sch['gallery']['rooms'])} rooms")

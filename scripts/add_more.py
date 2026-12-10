"""Add the paintings in data/more_selected.json to app/library.json (run after images are downloaded)."""
import json, os, sys
from PIL import Image
period = sys.argv[1] if len(sys.argv) > 1 else "Impressionist era and after"
lib = json.load(open("app/library.json"))
have = {p["id"] for p in lib["paintings"]}
cand = {r["id"]: r for r in json.load(open("data/more_candidates.json"))}
only = set(sys.argv[2:])
n = 0
for s in json.load(open("data/more_selected.json")):
    i = s["id"]
    if i in have or i not in cand or (only and i not in only): continue
    p = f"library/img/{i}.jpg"
    if not os.path.exists(p): print("missing", i); continue
    r = cand[i]; w, h = Image.open(p).size
    o = {"id": i, "t": r["title"], "a": r["artist"], "ab": r.get("artistBorn"), "ad": r.get("artistDied"), "d": r.get("date"),
         "c": r.get("collection"), "l": r.get("location"), "mv": r.get("movement"), "g": r.get("genre"), "md": r.get("medium"),
         "dp": r.get("depicts"), "h": round(r["heightCm"], 1) if r.get("heightCm") else None,
         "w": round(r["widthCm"], 1) if r.get("widthCm") else None, "wk": r.get("enwiki"), "p": period, "ar": round(w / h, 4), "f": r["image"]}
    lib["paintings"].append({k: v for k, v in o.items() if v not in (None, [], "")}); n += 1
import base64
pk = {}
if os.path.exists("app/tp/more.json"): pk = json.load(open("app/tp/more.json"))
for p in lib["paintings"]:
    t = f"library/thumb/{p['id']}.jpg"
    if p["id"] in {s["id"] for s in json.load(open("data/more_selected.json"))} and os.path.exists(t):
        pk[p["id"]] = base64.b64encode(open(t, "rb").read()).decode()
json.dump(pk, open("app/tp/more.json", "w"), separators=(",", ":"))
if "tp/more.json" not in lib["packs"]: lib["packs"].append("tp/more.json")
json.dump(lib, open("app/library.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("added", n, "total", len(lib["paintings"]))

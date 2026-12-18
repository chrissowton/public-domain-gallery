"""Write app/fame.json: a popularity score for each work, used to put the best-known works first on Browse artworks.

The score is the length of the work's own Wikipedia article text (data/wiki/<id>.txt, in hundreds of characters), which
tracks how famous a work is (The Starry Night and the Mona Lisa have the longest articles). Works with no article are
left out and rank after those that have one. Run from the repo root: python3 scripts/make_fame.py
"""
import json, os

lib = json.load(open("app/library.json", encoding="utf-8"))["paintings"]
out = {}
for r in lib:
    f = f"data/wiki/{r['id']}.txt"
    if r.get("wk") and os.path.exists(f):
        n = os.path.getsize(f) // 100
        if n > 0:
            out[r["id"]] = n
json.dump(out, open("app/fame.json", "w", encoding="utf-8"), separators=(",", ":"), sort_keys=True)
print(len(out), "works scored")

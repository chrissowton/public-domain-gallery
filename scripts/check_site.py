"""Check a built site (_site/, from scripts/build_pages.py): every painting in _site/library.json must have its
full image (img/<id>.jpg) and its grid thumbnail (img/th/<id>.webp), no base64 packs may remain,
and no thumbnail may be orphaned. Exit 1 on any problem. Run after `python scripts/build_pages.py`."""
import json, os, sys
site = sys.argv[1] if len(sys.argv) > 1 else "_site"
lib = json.load(open(f"{site}/library.json", encoding="utf-8"))
errs = []
ids = [p["id"] for p in lib["paintings"]]
if len(set(ids)) != len(ids): errs.append("duplicate ids in library.json")
if lib.get("packs"): errs.append(f"library.json still lists packs {lib['packs']}")
if os.path.isdir(f"{site}/tp"): errs.append("base64 pack folder tp/ is still in the site")
for i in ids:
    for f, lo in ((f"{site}/img/{i}.jpg", 2000), (f"{site}/img/th/{i}.webp", 300)):
        if not os.path.exists(f) or os.path.getsize(f) < lo:
            if f.endswith(".jpg") and i.startswith("S"): continue  # 3D sculptures have no flat image
            errs.append(f"{i}: missing or tiny {f}")
th = {x[:-5] for x in os.listdir(f"{site}/img/th")}
errs += [f"orphan thumbnail {x}.webp" for x in sorted(th - set(ids))]
print(f"site check: {len(ids)} paintings, {len(th)} thumbnails, {len(errs)} problems")
for e in errs[:40]: print(" -", e)
sys.exit(1 if errs else 0)

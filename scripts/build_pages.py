"""Assemble the GitHub Pages site in _site/ from app/ and library/img/.
Images are served as plain files, so the packed-image field "ip" is removed."""
import json, os, shutil
from PIL import Image
shutil.rmtree("_site", ignore_errors=True)
shutil.copytree("app", "_site")
lib = json.load(open("_site/library.json"))
os.makedirs("_site/img", exist_ok=True)
missing = []
for r in lib["paintings"]:
    r.pop("ip", None)
    src = f"library/img/{r['id']}.jpg"
    if os.path.exists(src): shutil.copyfile(src, f"_site/img/{r['id']}.jpg")
    else: missing.append(r["id"])
# Grid thumbnails are plain lazy-loaded files (img/th/<id>.webp, made from library/thumb/<id>.jpg), not base64 packs.
shutil.rmtree("_site/tp", ignore_errors=True)
lib["packs"] = []
os.makedirs("_site/img/th", exist_ok=True)
nothumb = []
for r in lib["paintings"]:
    src = f"library/thumb/{r['id']}.jpg"
    if not os.path.exists(src): nothumb.append(r["id"]); continue
    im = Image.open(src).convert("RGB"); im.thumbnail((300, 300), Image.LANCZOS)
    im.save(f"_site/img/th/{r['id']}.webp", "WEBP", quality=66, method=4)
if nothumb: raise SystemExit(f"paintings without library/thumb/<id>.jpg: {nothumb}")
json.dump(lib, open("_site/library.json", "w"), ensure_ascii=False, separators=(",", ":"))
if os.path.isdir("library/sculpt"): shutil.copytree("library/sculpt", "_site/sculpt")
if os.path.isdir("library/cut"): shutil.copytree("library/cut", "_site/cut")
open("_site/.nojekyll", "w").close()
print("paintings", len(lib["paintings"]), "missing images", missing, "thumbs", len(lib["paintings"]))

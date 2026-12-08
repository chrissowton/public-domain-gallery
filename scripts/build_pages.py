"""Assemble the GitHub Pages site in _site/ from app/ and library/img/.
Images are served as plain files, so the packed-image field "ip" is removed."""
import json, os, shutil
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
json.dump(lib, open("_site/library.json", "w"), ensure_ascii=False, separators=(",", ":"))
if os.path.isdir("library/sculpt"): shutil.copytree("library/sculpt", "_site/sculpt")
open("_site/.nojekyll", "w").close()
print("paintings", len(lib["paintings"]), "missing images", missing)

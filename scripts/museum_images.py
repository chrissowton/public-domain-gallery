"""Download images for data/museum_selected.json (run by the library workflow; museum CDNs are not reachable from thread containers).
Writes library/img/<id>.jpg (long side up to 1800 px) and library/thumb/<id>.jpg (360 px). Skips existing files."""
import json, os, sys, time, io, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
sel = json.load(open("data/museum_selected.json"))
if sys.argv[1:]: sel = [s for s in sel if s["id"] in sys.argv[1:]]  # optional: only these ids
os.makedirs("library/img", exist_ok=True); os.makedirs("library/thumb", exist_ok=True)
def fetch(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r: return r.read()
        except Exception as e:
            print("retry", i, url[:100], e, file=sys.stderr); time.sleep(3 * (i + 1))
failed = []
for s in sel:
    if os.path.exists(f"library/img/{s['id']}.jpg"): continue
    raw = fetch(s["url"])
    if not raw and "_print." in s["url"]: raw = fetch(s["url"].replace("_print.", "_web."))
    try: im = Image.open(io.BytesIO(raw)).convert("RGB")
    except Exception as e: print("bad", s["id"], e, file=sys.stderr); failed.append(s["id"]); continue
    b = im.copy(); b.thumbnail((1800, 1800), Image.LANCZOS); b.save(f"library/img/{s['id']}.jpg", quality=82, optimize=True, progressive=True)
    t = im.copy(); t.thumbnail((360, 360), Image.LANCZOS); t.save(f"library/thumb/{s['id']}.jpg", quality=74, optimize=True)
    time.sleep(0.2)
if not sys.argv[1:]: json.dump(failed, open("data/museum_failed.json", "w")); print("failed", failed, file=sys.stderr)

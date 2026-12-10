"""Download high-resolution images for the paintings listed in data/selected.json.

For each painting writes:
  library/img/<id>.jpg   long side up to 1800 px
  library/thumb/<id>.jpg long side 360 px
Skips paintings whose image already exists.
"""
import json, os, sys, time, urllib.parse, urllib.request, io
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
BIG, SMALL = 1800, 360

sel = json.load(open(os.environ.get("SEL", "data/selected.json")))
os.makedirs("library/img", exist_ok=True)
os.makedirs("library/thumb", exist_ok=True)


def fetch(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:
            print("retry", i, url[:100], e, file=sys.stderr)
            time.sleep(4 * (i + 1))
    return None


todo = [s for s in sel if not os.path.exists(f"library/img/{s['id']}.jpg")]
print("to download", len(todo), file=sys.stderr)
urls = {}
for i in range(0, len(todo), 40):
    batch = todo[i:i + 40]
    titles = "|".join("File:" + s["image"] for s in batch)
    u = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
         "&iiprop=url|size&iiurlwidth=1920&titles=" + urllib.parse.quote(titles))
    data = json.loads(fetch(u) or b"{}")
    norm = {n["to"]: n["from"] for n in data.get("query", {}).get("normalized", [])}
    for p in data.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        name = norm.get(p.get("title"), p.get("title", ""))[5:]
        urls[name] = ii.get("thumburl") or ii.get("url")
        if ii.get("url") and ii.get("size", 0) < 60_000_000:
            urls["orig:" + name] = ii["url"]
    time.sleep(0.5)

failed = []
for n, s in enumerate(todo):
    url = urls.get(s["image"]) or urls.get(s["image"].replace("_", " "))
    raw = fetch(url, tries=2) if url else None
    if not raw:
        o = urls.get("orig:" + s["image"]) or urls.get("orig:" + s["image"].replace("_", " "))
        raw = fetch(o) if o else None
    if not raw:
        failed.append(s["id"]); continue
    try:
        im = Image.open(io.BytesIO(raw)).convert("RGB")
    except Exception as e:
        print("bad image", s["id"], e, file=sys.stderr); failed.append(s["id"]); continue
    big = im.copy(); big.thumbnail((BIG, BIG), Image.LANCZOS)
    big.save(f"library/img/{s['id']}.jpg", quality=82, optimize=True, progressive=True)
    sm = im.copy(); sm.thumbnail((SMALL, SMALL), Image.LANCZOS)
    sm.save(f"library/thumb/{s['id']}.jpg", quality=74, optimize=True)
    if n % 25 == 0:
        print(n, "/", len(todo), file=sys.stderr)
    time.sleep(0.3)

json.dump(failed, open(os.environ.get("SEL", "data/selected.json").replace(".json", "_failed.json") if os.environ.get("SEL") else "data/failed.json", "w"))
print("failed", len(failed), failed, file=sys.stderr)

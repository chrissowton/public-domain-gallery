"""Find public-domain botanical prints on Wikimedia Commons.

Reads data/botanical.request: {"queries": [[label, search text], ...], "cats": [[label, category], ...]}
Writes data/botanical_candidates.json: one record per file with size and metadata,
plus library/bthumb/<n>.jpg small previews so candidates can be reviewed.
"""
import json, os, re, sys, time, urllib.parse, urllib.request, io
from PIL import Image

UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
API = "https://commons.wikimedia.org/w/api.php?"


def get(params, tries=5):
    url = API + urllib.parse.urlencode(params)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", i, e, file=sys.stderr); time.sleep(5 * (i + 1))
    return {}


def fetch(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:
            print("retry", i, e, file=sys.stderr); time.sleep(4 * (i + 1))
    return None


def strip(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h or "")).strip()


req = json.load(open("data/botanical.request"))
IIP = {"prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": "300",
       "iiextmetadatafilter": "ObjectName|Artist|DateTimeOriginal|ImageDescription|LicenseShortName|Credit"}
out, seen = [], set()


def add(pages, label):
    for p in (pages or {}).values():
        t = p.get("title", "")
        if t in seen or not p.get("imageinfo"): continue
        ii = p["imageinfo"][0]
        if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff"): continue
        if ii.get("width", 0) < 1200 or ii.get("height", 0) < 1200: continue
        em = ii.get("extmetadata", {})
        g = lambda k: strip(em.get(k, {}).get("value"))
        seen.add(t)
        out.append({"n": len(out), "set": label, "file": t[5:], "w": ii["width"], "h": ii["height"],
                    "thumb": ii.get("thumburl"), "name": g("ObjectName"), "artist": g("Artist")[:120],
                    "date": g("DateTimeOriginal")[:60], "desc": g("ImageDescription")[:300],
                    "lic": g("LicenseShortName"), "credit": g("Credit")[:150]})


for label, q in req.get("queries", []):
    d = get({"action": "query", "format": "json", "generator": "search", "gsrnamespace": "6",
             "gsrsearch": q, "gsrlimit": str(req.get("per", 40)), **IIP})
    add(d.get("query", {}).get("pages"), label); time.sleep(1)
for label, c in req.get("cats", []):
    d = get({"action": "query", "format": "json", "generator": "categorymembers", "gcmtype": "file",
             "gcmtitle": "Category:" + c, "gcmlimit": str(req.get("per", 40)), **IIP})
    add(d.get("query", {}).get("pages"), label); time.sleep(1)

os.makedirs("library/bthumb", exist_ok=True)
for r in out:
    raw = fetch(r["thumb"]) if r.get("thumb") else None
    if raw:
        try:
            im = Image.open(io.BytesIO(raw)).convert("RGB"); im.thumbnail((300, 300))
            im.save(f"library/bthumb/{r['n']}.jpg", quality=80)
        except Exception as e:
            print("thumb fail", r["n"], e, file=sys.stderr)
    time.sleep(0.3)
json.dump(out, open("data/botanical_candidates.json", "w"), ensure_ascii=False, indent=0)
print("candidates", len(out), file=sys.stderr)

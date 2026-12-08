"""List 3D scans (STL) of sculptures on Wikimedia Commons, with licence, size and a rendered preview.
Reads data/sculpt.request {"queries":[...]} ; writes data/sculpt_candidates.json and library/sthumb/<n>.png"""
import json, os, re, sys, time, urllib.parse, urllib.request
UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
API = "https://commons.wikimedia.org/w/api.php?"
def get(p):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(p), headers={"User-Agent": UA}), timeout=120) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(5 * (i + 1))
    return {}
def fetch(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=120) as r: return r.read()
    except Exception as e: print("fail", u[:80], e, file=sys.stderr)
strip = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h or "")).strip()
req = json.load(open("data/sculpt.request")); out = []; seen = set()
for q in req["queries"]:
    d = get({"action": "query", "format": "json", "generator": "search", "gsrnamespace": "6", "gsrlimit": "25",
             "gsrsearch": "filemime:application/sla " + q, "prop": "imageinfo", "iiprop": "url|size|extmetadata",
             "iiurlwidth": "320", "iiextmetadatafilter": "ObjectName|Artist|LicenseShortName|ImageDescription|Credit"})
    for p in (d.get("query", {}).get("pages") or {}).values():
        t = p["title"]
        if t in seen or not p.get("imageinfo"): continue
        seen.add(t); ii = p["imageinfo"][0]; em = ii.get("extmetadata", {})
        g = lambda k: strip(em.get(k, {}).get("value"))[:200]
        out.append({"n": len(out), "q": q, "file": t[5:], "bytes": ii.get("size"), "url": ii.get("url"), "thumb": ii.get("thumburl"),
                    "name": g("ObjectName"), "artist": g("Artist"), "lic": g("LicenseShortName"), "desc": g("ImageDescription"), "credit": g("Credit")})
    time.sleep(1)
os.makedirs("library/sthumb", exist_ok=True)
for r in out:
    b = fetch(r["thumb"]) if r.get("thumb") else None
    if b: open(f"library/sthumb/{r['n']}.png", "wb").write(b)
    time.sleep(.3)
json.dump(out, open("data/sculpt_candidates.json", "w"), ensure_ascii=False, indent=0)
print("found", len(out), file=sys.stderr)

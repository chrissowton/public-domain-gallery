"""Run on a computer that can reach Wikimedia Commons (thread containers are blocked by its robot policy).
python3 scripts/prep2027_fetch.py [tiers, default AVB]
For each work in data/prep2027/worklist.json: reads the Commons file page data (licence, categories, description, size),
writes data/prep2027/commons_check.json, and downloads library/img/<id>.jpg (long side up to 1800) and library/thumb/<id>.jpg (360)
ONLY when the licence is public domain or CC0 (never CC BY-SA or other share-alike photographer licences)."""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
tiers = sys.argv[1] if len(sys.argv) > 1 else "AVB"
work = [w for w in json.load(open("data/prep2027/worklist.json")) if w["tier"] in tiers]
def get(url, tries=5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r: return r.read()
        except Exception as e:
            print("retry", i, url[:90], e, file=sys.stderr); time.sleep(5 * (i + 1))
chk = json.load(open("data/prep2027/commons_check.json")) if os.path.exists("data/prep2027/commons_check.json") else {}
os.makedirs("library/img", exist_ok=True); os.makedirs("library/thumb", exist_ok=True)
for w in work:
    t = "File:" + w["file"]
    u = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo|categories|revisions&rvprop=content&rvslots=main"
         "&iiprop=extmetadata|size|url&iiurlwidth=1920&cllimit=max&titles=" + urllib.parse.quote(t))
    d = json.loads(get(u) or b"{}")
    p = next(iter(d.get("query", {}).get("pages", {}).values()), {})
    ii = (p.get("imageinfo") or [{}])[0]; em = ii.get("extmetadata", {})
    cats = [c["title"][9:] for c in p.get("categories", [])]
    lic = (em.get("LicenseShortName") or {}).get("value", "")
    ok = bool(re.match(r"(public domain|cc0|pd)", lic, re.I)) and not any(re.search(r"CC-BY|Creative Commons Attribution", c) for c in cats)
    wt = ((p.get("revisions") or [{}])[0].get("slots", {}).get("main", {}).get("*", ""))
    tmpl = sorted(set(re.findall(r"\{\{\s*(PD[^|}]*|Licensed-PD-Art[^|}]*|Cc-zero|CC-BY[^|}]*|Cc-by[^|}]*)", wt, re.I)))
    chk[w["id"]] = dict(file=w["file"], license=lic, templates=tmpl, cats=[c for c in cats if re.search(r"PD|Public|CC|licen", c, re.I)][:10],
        width=ii.get("width"), height=ii.get("height"), description=re.sub(r"<[^>]+>", "", (em.get("ImageDescription") or {}).get("value", ""))[:400],
        date=(em.get("DateTimeOriginal") or {}).get("value", "")[:80], credit=re.sub(r"<[^>]+>", "", (em.get("Credit") or {}).get("value", ""))[:200],
        artist=re.sub(r"<[^>]+>", "", (em.get("Artist") or {}).get("value", ""))[:200], free=ok)
    print(w["id"], w["artist"], w["year"], lic, ii.get("width"), ii.get("height"), "FREE" if ok else "SKIP")
    dest = f"library/img/{w['id']}.jpg"
    if ok and not os.path.exists(dest):
        raw = get(ii.get("thumburl") or ii.get("url"))
        if raw:
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            b = im.copy(); b.thumbnail((1800, 1800), Image.LANCZOS); b.save(dest, quality=82, optimize=True, progressive=True)
            s = im.copy(); s.thumbnail((360, 360), Image.LANCZOS); s.save(f"library/thumb/{w['id']}.jpg", quality=74, optimize=True)
    time.sleep(3)
json.dump(chk, open("data/prep2027/commons_check.json", "w"), ensure_ascii=False, indent=1)

"""python3 scripts/sculpture/sel.py <cma accession ids...>
Sculpture lane: fetch Cleveland Museum of Art open-access records (CC0) for the given artwork ids, write the catalogue
record to data/museum/CMA<id>.json (same fields as scripts/museum/rec.py reads) and download library/img + library/thumb.
Does not touch data/museum_selected.json (shared with other lanes)."""
import io, json, os, sys, time, urllib.request
from PIL import Image
UA = {"User-Agent": "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"}
def get(u, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: return r.read()
        except Exception as e:
            print("retry", u[:90], e, file=sys.stderr); time.sleep(3 * (i + 1))
os.makedirs("data/museum", exist_ok=True); os.makedirs("library/img", exist_ok=True); os.makedirs("library/thumb", exist_ok=True)
for n in sys.argv[1:]:
    raw = get(f"https://openaccess-api.clevelandart.org/api/artworks/{n}")
    if not raw: print("fail", n); continue
    x = json.loads(raw)["data"]
    im = x["images"].get("print") or x["images"].get("web")
    cid = f"CMA{x['id']}"
    rec = {"id": cid, "src": "cma", "museum": "Cleveland Museum of Art", "acc": x["accession_number"], "url": x["url"], "title": x["title"],
           "date": x["creation_date"], "y0": x["creation_date_earliest"], "y1": x["creation_date_latest"], "culture": x["culture"],
           "tech": x["technique"], "dept": x["department"], "tomb": x.get("tombstone"), "dim": x.get("measurements"), "dims": x.get("dimensions"),
           "desc": x["description"] or "", "prov": [p["description"] if isinstance(p, dict) else p for p in (x.get("provenance") or [])],
           "ins": [i["inscription"] if isinstance(i, dict) else i for i in (x.get("inscriptions") or [])],
           "exh": [e["description"] if isinstance(e, dict) else e for e in ((x.get("exhibitions") or {}).get("current", []) + (x.get("exhibitions") or {}).get("legacy", []))] if isinstance(x.get("exhibitions"), dict) else [],
           "dyk": x.get("did_you_know") or "", "credit": x["creditline"], "creators": x["creators"], "img": im["url"], "find": x.get("find_spot") or ""}
    json.dump(rec, open(f"data/museum/{cid}.json", "w"), ensure_ascii=False, indent=1)
    if os.path.exists(f"library/img/{cid}.jpg"): continue
    b = get(im["url"])
    if not b: print("noimg", n); continue
    p = Image.open(io.BytesIO(b)).convert("RGB")
    a = p.copy(); a.thumbnail((1800, 1800), Image.LANCZOS); a.save(f"library/img/{cid}.jpg", quality=82, optimize=True, progressive=True)
    t = p.copy(); t.thumbnail((360, 360), Image.LANCZOS); t.save(f"library/thumb/{cid}.jpg", quality=74, optimize=True)
    print("ok", cid, rec["title"][:50], p.size)

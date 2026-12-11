"""Collect candidate public-domain paintings from Wikidata, with full details.

Writes data/candidates.json: one record per painting.
Only paintings whose creator died before 1926 are kept, so they are
public domain almost everywhere (life + 100 years).
"""
import json, time, urllib.parse, urllib.request, os, sys

UA = "public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)"
MIN_SITELINKS = int(os.environ.get("MIN_SITELINKS", "12"))
DEATH_MIN = int(os.environ.get("DEATH_MIN", "0"))
DEATH_MAX = int(os.environ.get("DEATH_MAX", "1926"))      # exclusive
MADE_BEFORE = int(os.environ.get("MADE_BEFORE", "9999"))  # inception year, exclusive
OUT = os.environ.get("OUT", "data/candidates.json")


def get(url, data=None, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", i, e, file=sys.stderr)
            time.sleep(5 * (i + 1))
    raise RuntimeError("failed " + url[:120])


NAMES = [n.strip() for n in os.environ.get("CREATOR_NAMES", "").split(";") if n.strip()]
VALUES = ("VALUES ?cname { %s } ?creator rdfs:label ?cname." % " ".join('"%s"@en' % n for n in NAMES)) if NAMES else ""
CLASSES = [c.strip() for c in os.environ.get("ITEM_CLASSES", "").split(",") if c.strip()]
if not CLASSES and os.environ.get("OUT", "").endswith("more_candidates.json") and os.path.exists("data/more.request"):
    # optional extra line in data/more.request: "classes:Q3305213,Q11060274"
    for ln in open("data/more.request", encoding="utf-8"):
        if ln.startswith("classes:"):
            CLASSES = [c.strip() for c in ln[8:].split(",") if c.strip()]
if CLASSES == ["any"]:
    CLS = "?item wdt:P31 ?anycls;"
elif CLASSES:
    CLS = "VALUES ?cls { %s } ?item wdt:P31 ?cls;" % " ".join("wd:" + c for c in CLASSES)
else:
    CLS = "?item wdt:P31 wd:Q3305213;"
BODY = """
  %s wdt:P18 ?image; wdt:P170 ?creator; wikibase:sitelinks ?sl.
  FILTER(?sl >= %d)
  ?creator wdt:P570 ?death. FILTER(YEAR(?death) >= %d && YEAR(?death) < %d)
  OPTIONAL { ?item wdt:P571 ?made. }
  FILTER(!BOUND(?made) || YEAR(?made) < %d)
""" % (CLS, MIN_SITELINKS, DEATH_MIN, DEATH_MAX, MADE_BEFORE)
SPARQL = "SELECT ?item ?sl ?image ?creator WHERE {\n" + VALUES + BODY + "}"

rows = get("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(SPARQL))["results"]["bindings"]
items = {}
for r in rows:
    q = r["item"]["value"].rsplit("/", 1)[1]
    if q not in items:
        items[q] = {"id": q, "sitelinks": int(r["sl"]["value"]),
                    "image": urllib.parse.unquote(r["image"]["value"].rsplit("/", 1)[1])}
print("candidates", len(items), file=sys.stderr)


def entities(ids, props="claims|labels|descriptions|sitelinks"):
    out = {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        u = ("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&languages=en"
             "&sitefilter=enwiki&props=" + props + "&ids=" + "|".join(ids[i:i + 50]))
        out.update(get(u).get("entities", {}))
        time.sleep(0.2)
    return out


def ids_of(ent, p):
    res = []
    for c in ent.get("claims", {}).get(p, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(v, dict) and "id" in v:
            res.append(v["id"])
    return res


def first_time(ent, p):
    for c in ent.get("claims", {}).get(p, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(v, dict) and "time" in v:
            t, prec = v["time"], v.get("precision", 9)
            y = t[1:5].lstrip("0") if t[0] == "+" else "-" + t[1:5].lstrip("0")
            circa = any(q == "Q5727902" for q in [
                qq.get("datavalue", {}).get("value", {}).get("id")
                for qq in c.get("qualifiers", {}).get("P1480", [])])
            return ("c." if (circa or prec <= 7) else "") + y
    return None


def quantity(ent, p):
    for c in ent.get("claims", {}).get(p, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(v, dict) and "amount" in v:
            unit = v.get("unit", "").rsplit("/", 1)[-1]
            amt = float(v["amount"])
            if unit == "Q174728":   # centimetre
                return amt
            if unit == "Q11573":    # metre
                return amt * 100
            if unit == "Q218593":   # inch
                return amt * 2.54
            if unit == "Q174789":   # millimetre
                return amt / 10
    return None


ents = entities(items.keys())
refs = set()
for q, e in ents.items():
    for p in ("P170", "P195", "P276", "P135", "P136", "P186", "P180"):
        refs.update(ids_of(e, p))
labels = entities(refs, props="labels|descriptions|claims")

out = []
for q, it in items.items():
    e = ents.get(q)
    if not e:
        continue
    lab = lambda x: labels.get(x, {}).get("labels", {}).get("en", {}).get("value")
    creators = ids_of(e, "P170")
    cr = labels.get(creators[0], {}) if creators else {}
    title = e.get("labels", {}).get("en", {}).get("value")
    if not title:
        continue
    rec = dict(it)
    rec.update({
        "title": title,
        "description": e.get("descriptions", {}).get("en", {}).get("value"),
        "artist": lab(creators[0]) if creators else None,
        "artistId": creators[0] if creators else None,
        "artistBorn": first_time(cr, "P569"),
        "artistDied": first_time(cr, "P570"),
        "date": first_time(e, "P571"),
        "collection": [lab(x) for x in ids_of(e, "P195") if lab(x)][:2],
        "location": [lab(x) for x in ids_of(e, "P276") if lab(x)][:1],
        "movement": [lab(x) for x in ids_of(e, "P135") if lab(x)][:3],
        "genre": [lab(x) for x in ids_of(e, "P136") if lab(x)][:3],
        "medium": [lab(x) for x in ids_of(e, "P186") if lab(x)][:4],
        "depicts": [lab(x) for x in ids_of(e, "P180") if lab(x)][:12],
        "heightCm": quantity(e, "P2048"),
        "widthCm": quantity(e, "P2049"),
        "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title"),
    })
    out.append(rec)

out.sort(key=lambda r: -r["sitelinks"])
os.makedirs("data", exist_ok=True)
json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=0)
print("wrote", len(out), file=sys.stderr)

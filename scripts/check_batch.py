"""Pre-PR quality gate for new paintings. Run: python3 scripts/check_batch.py [base-ref]

Compares app/library.json with the base ref (default origin/release) and checks only the paintings added since,
on top of validate_library.py (which must also say 0 problems). Exit 1 on any ERROR; WARN lines need a human look.
Every lesson from a review pass should become a check here, so the same mistake is caught automatically next time.

ERROR: date after 1930 (1931 from 1 Jan 2027); artist death year missing (passes only when the work has a `pd` public-domain basis and is dated 1900 or earlier, as anonymous and museum open-access works are) or 1956 or later (1957 from 1 Jan 2027); notes with source names (Wikipedia, AIC), first person, or process wording; fewer than 2 or more than 3 hotspots (maps: 0 to 3);
       hotspot centre outside the image or radius not between 0.02 and 0.2 (r is a fraction of the SHORTER side; a circle running past an edge is a WARN); image shorter than 800 px on its long side.
WARN:  same title and artist as an existing work; note outside 50..128 words; hotspot text under 10 words; two circles overlapping; wide white or black margins
       (photo of a display, bad crop); a hotspot title that says where it is ("on the left").
Faces cannot be checked automatically: always view scripts/batch/ov.py overlays (4 works per image) before the PR.
"""
import datetime, json, os, re, subprocess, sys
from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Life+70 (artist died before DEATH_BEFORE) and the US 95-year rule (made up to MADE_MAX) each open on 1 January.
Y2027 = datetime.date.today() >= datetime.date(2027, 1, 1)
DEATH_BEFORE, MADE_MAX = (1957, 1931) if Y2027 else (1956, 1930)
base = sys.argv[1] if len(sys.argv) > 1 else "origin/release"
cur = json.load(open(os.path.join(root, "app/library.json"), encoding="utf-8"))["paintings"]
old = json.loads(subprocess.check_output(["git", "-C", root, "show", f"{base}:app/library.json"]))["paintings"]
notes = json.load(open(os.path.join(root, "app/notes.json"), encoding="utf-8"))
oldids = {p["id"] for p in old}
oldkeys = {((p.get("t") or "").lower(), (p.get("a") or "").lower()) for p in old}
new = [p for p in cur if p["id"] not in oldids]
errs, warns = [], []

def year(s):
    m = re.findall(r"\d{3,4}", str(s or ""))  # three digits too, for first-millennium dates such as "c. 700"
    return int(m[0]) if m else None

BAD = re.compile(r"wikipedia|pubhist|wikidata|\bAIC\b|\bI (was|am|have|think|see|saw|will|can|would)\b|\bwe\b|\blet's|catalogue says|according to the (museum|article)", re.I)
WHERE = re.compile(r"\b(on the (left|right)|at the (left|right|top|bottom)|in the (top|bottom|upper|lower))\b", re.I)
for p in new:
    i = p["id"]; tag = f"{i} ({p.get('t')})"
    y = year(p.get("d"))
    if y and y > MADE_MAX: errs.append(f"{tag}: date {p.get('d')} is after {MADE_MAX}")
    ad = year(p.get("ad"))
    if (ad is None and not (p.get("pd") and y and y <= 1900)) or (ad is not None and ad >= DEATH_BEFORE): errs.append(f"{tag}: artist death year {ad} does not show public domain")
    if ((p.get("t") or "").lower(), (p.get("a") or "").lower()) in oldkeys: warns.append(f"{tag}: same title and artist as a work already in the library (check it is a different version, not a duplicate)")
    n = notes.get(i) or {}
    about = n.get("about") or ""
    w = len(about.split())
    if not 50 <= w <= 128: warns.append(f"{tag}: note is {w} words")
    if BAD.search(about): errs.append(f"{tag}: note mentions a source or uses first person: {BAD.search(about).group(0)}")
    sp = n.get("spots") or []
    is_map = any(str(m).lower().startswith("map") for m in (p.get("md") or []))  # maps: 0 to 3 hotspots, never padded
    lo, hi = (0, 3) if (is_map or (not sp and w <= 85)) else (2, 3)  # info-box works (thin sources, Chris 27 Dec 2026): no hotspots, short note
    if not lo <= len(sp) <= hi: errs.append(f"{tag}: {len(sp)} hotspots (use {lo} to {hi}, only ones that add information)")
    for k, s in enumerate(sp):
        x, yy, r = s.get("x"), s.get("y"), s.get("r")
        if not all(isinstance(v, (int, float)) for v in (x, yy, r)) or not (0 <= x <= 1 and 0 <= yy <= 1) or not (0.02 <= r <= 0.2):
            errs.append(f"{tag}: hotspot {k} outside the image or odd radius {x},{yy},{r}")
            continue
        try:
            _w, _h = Image.open(os.path.join(root, "library/img", f"{i}.jpg")).size
            _r = r * min(_w, _h)  # the site hit radius is r times the SHORTER side
            if x * _w - _r < -1 or x * _w + _r > _w + 1 or yy * _h - _r < -1 or yy * _h + _r > _h + 1:
                warns.append(f"{tag}: hotspot {k} circle runs past the image edge (r is a fraction of the shorter side); move it inward or shrink it")
        except Exception:
            pass
        txt = s.get("d") or ""
        if len(txt.split()) < 10: warns.append(f"{tag}: hotspot {k} text is {len(txt.split())} words")
        if WHERE.search(s.get("t") or ""): warns.append(f"{tag}: hotspot {k} title says where it is")
        if BAD.search(txt): errs.append(f"{tag}: hotspot {k} text mentions a source or first person")
        if re.match(r"^(the )?(signature|monogram|sky|background|foreground|ground|clouds?|frame|border|title|date|wall|floor|horizon|water|trees?|landscape)( and [a-z ]+)?$", (s.get("t") or "").strip(), re.I): warns.append(f"{tag}: hotspot {k} is generic ({s.get('t')}); drop it unless the text says something not visible")
        for j in range(k):
            o = sp[j]
            if isinstance(o.get("x"), (int, float)) and ((o["x"] - x) ** 2 + (o["y"] - yy) ** 2) ** 0.5 < 0.6 * (o["r"] + r) * 0.8: warns.append(f"{tag}: hotspots {j} and {k} overlap")
    try:
        im = Image.open(os.path.join(root, "library/img", f"{i}.jpg")).convert("L")
        if max(im.size) < 800: errs.append(f"{tag}: image only {im.size}")
        sm = im.resize((100, 100)); px = sm.load()
        for name, cells in (("top", [(a, 1) for a in range(100)]), ("bottom", [(a, 98) for a in range(100)]), ("left", [(1, a) for a in range(100)]), ("right", [(98, a) for a in range(100)])):
            wh = sum(1 for c in cells if px[c] > 245) / 100; bl = sum(1 for c in cells if px[c] < 8) / 100
            if wh > 0.7 or bl > 0.9: warns.append(f"{tag}: {name} edge is {'white' if wh > 0.7 else 'black'}, check for a bad crop or a photo of a display")
        # a picture frame or card mount: the outer band differs strongly from the picture within the outer 15% on four sides
        fr = 0
        for prof in ([sum(px[a, d] for a in range(10, 90)) / 80 for d in range(20)], [sum(px[a, 99 - d] for a in range(10, 90)) / 80 for d in range(20)],
                     [sum(px[d, a] for a in range(10, 90)) / 80 for d in range(20)], [sum(px[99 - d, a] for a in range(10, 90)) / 80 for d in range(20)]):
            ob = sum(prof[:3]) / 3
            if max(abs(sum(prof[d:d + 3]) / 3 - ob) for d in range(4, 16)) > 45: fr += 1
        if fr >= 4: warns.append(f"{tag}: outer band looks like a frame or mount; view it and crop to the picture unless the frame or mount is part of the object")
    except Exception as e:
        errs.append(f"{tag}: image unreadable {e}")
print(f"checked {len(new)} new paintings against {base}")
for w in warns: print("WARN ", w)
for e in errs: print("ERROR", e)
print(f"{len(errs)} errors, {len(warns)} warnings")
sys.exit(1 if errs else 0)

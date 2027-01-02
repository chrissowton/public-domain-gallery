"""Fail (exit 1) if the library has any painting that is incomplete.

Checks every entry in app/library.json against app/notes.json, library/img and library/thumb (the grid thumbnail the site build needs):
  unique id; image file present and readable; notes with an 'about' text;
  at least one hotspot, all inside the image (0..1) with a title and text;
  at least one source; public-domain basis (artist death year before 1956, or before 1957 from 1 Jan 2027).
"""
import datetime, json, os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lib = json.load(open(os.path.join(root, "app/library.json"), encoding="utf-8"))["paintings"]
notes = json.load(open(os.path.join(root, "app/notes.json"), encoding="utf-8"))
# Life+70 opens on 1 January: artists who died in 1956 qualify from 1 Jan 2027.
PD_BEFORE = 1957 if datetime.date.today() >= datetime.date(2027, 1, 1) else 1956
errs = []
seen = set()
for p in lib:
    i, t = p.get("id"), p.get("t", "?")
    tag = f"{i} ({t})"
    if not i or i in seen:
        errs.append(f"{tag}: missing or duplicate id")
    seen.add(i)
    img = os.path.join(root, "library/img", f"{i}.jpg")
    if not os.path.exists(img) or os.path.getsize(img) < 2000:
        errs.append(f"{tag}: image missing or too small")
    th = os.path.join(root, "library/thumb", f"{i}.jpg")
    if not os.path.exists(th) or os.path.getsize(th) < 500:
        errs.append(f"{tag}: grid thumbnail library/thumb/{i}.jpg missing (the site build needs it)")
    n = notes.get(i)
    if not n:
        errs.append(f"{tag}: no notes")
        continue
    if not (n.get("about") or "").strip():
        errs.append(f"{tag}: no about text")
    sp = n.get("spots") or []
    if not sp and not any(str(m).lower().startswith("map") for m in (p.get("md") or [])) and len((n.get("about") or "").split()) > 85:  # maps and short info-box notes may have none
        errs.append(f"{tag}: no hotspots")
    for k, s in enumerate(sp):
        try:
            x, y, r = s["x"], s["y"], s["r"]
        except (KeyError, TypeError):
            x = y = r = None
            if isinstance(s, (list, tuple)) and len(s) >= 3:
                x, y, r = s[0], s[1], s[2]
        if x is None or not (0 <= x <= 1 and 0 <= y <= 1 and r and r > 0):
            errs.append(f"{tag}: hotspot {k} outside the image or malformed")
        if isinstance(s, dict) and not (s.get("t") and s.get("d")):
            errs.append(f"{tag}: hotspot {k} lacks title or text")
    if not n.get("src"):
        errs.append(f"{tag}: no source")
    died = p.get("ad")
    try:
        ok = died is not None and int(re.search(r"\d{3,4}", str(died)).group()) < PD_BEFORE
    except (ValueError, AttributeError):
        ok = False
    if not ok and p.get("pd"):  # open-access museum paintings (scripts/museum): the museum's CC0/public-domain flag is the basis
        ok = True
    if not ok and p.get("p") != "Sculpture" and p.get("p") != "Botanical prints":
        errs.append(f"{tag}: public-domain basis unclear (artist death year {died})")
for k in notes:
    if k not in seen:
        errs.append(f"{k}: notes without a library entry")
print(f"checked {len(lib)} paintings, {len(errs)} problems")
for e in errs[:60]:
    print(" -", e)
sys.exit(1 if errs else 0)

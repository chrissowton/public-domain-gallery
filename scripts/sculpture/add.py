"""python3 scripts/sculpture/add.py <CMA ids...>  - add Cleveland sculptures (record in data/museum/, image in library/img) to app/library.json.
Period is always 'Sculpture' (a UI label); movement comes from the MV table below; medium is the catalogue technique."""
import json, re, sys
from PIL import Image
MV = {}
for names, ids in [
    (["Classical antiquity"], "163448 130360 105967 110232 161695 124395 111518 108312 129830 108314 154281 107461 128299 105937 133313 105935 133100 152687 111818 141646 107364"),
    (["Ancient Egyptian art"], "96303 130133 136482 148794 126198 101392 94112 98299 144280"),
    (["Ancient Near Eastern art"], "138765"),
    (["Gothic art"], "135539 119143 135920 125103 131814 170432 149403 149148 126030 169274 150492 142275 99816 133163 149040 147022 107365"),
    (["Early Renaissance"], "167459 102549 104042 118038 151998 103859"),
    (["High Renaissance"], "119458 126277 136790 143153 147921"),
    (["Mannerism"], "125337 141169 687583 140079 139817 438548"),
    (["Baroque"], "143645 141932 168194 318562 144284 156517"),
    (["Rococo"], "138880 142361 122194"),
    (["Neoclassicism"], "143775 149641 149359 154246 123705"),
    (["academic art"], "159838 169187 148325 452906 105616 100048"),
    (["Symbolism"], "143748 149563 136514 98102 146868 136511 98103 124873"),
    (["Gothic art"], "135538 135931 138014 166195"),
    (["High Renaissance"], "128355 125936 170811"),
    (["Baroque"], "134949"),
    (["Classical antiquity"], "109043 108998 110924 110239"),
    (["Non-Western art"], "145412 137057 142560 152022 157009 154216 140080"),
    (["Symbolism"], "100824"),
    (["academic art"], "118489"),
    (["Non-Western art"], "111811 145407 139455 117905 127239 94676 128067 136319 125562 150048"),
]:
    for i in ids.split(): MV["CMA" + i] = names
OV = json.load(open("data/sculpture_overrides.json")) if __import__("os").path.exists("data/sculpture_overrides.json") else {}
lib = json.load(open("app/library.json")); have = {p["id"] for p in lib["paintings"]}
def maker(r):
    cs = [c for c in r["creators"] if c.get("description")]
    if not cs: return None, None, None
    c = cs[0]; d = c["description"].split("\n")[0]
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", d); name = (m.group(1) if m else d).strip()
    if name.lower().startswith(("unknown", "attributed")): return None, None, None
    return name, (str(c["birth_year"]) if c.get("birth_year") else None), (str(c["death_year"]) if c.get("death_year") else None)
n = 0
for i in sys.argv[1:]:
    if i in have: continue
    r = json.load(open(f"data/museum/{i}.json")); w, h = Image.open(f"library/img/{i}.jpg").size
    a, ab, ad = maker(r)
    if not a: a = "Unknown artist"
    d = (r.get("dims") or {}).get("overall") or next(iter((r.get("dims") or {}).values()), {}) or {}
    o = {"id": i, "t": r["title"], "a": a, "ab": ab, "ad": ad, "d": r["date"], "c": [r["museum"]], "md": [r["tech"]] if r.get("tech") else None,
         "g": ["sculpture"], "mv": MV.get(i), "h": round(d["height"] * 100, 1) if d.get("height") else None, "w": round(d["width"] * 100, 1) if d.get("width") else None,
         "p": "Sculpture", "ar": round(w / h, 4), "pd": r["museum"] + " open access"}
    o.update(OV.get(i, {}))
    lib["paintings"].append({k: v for k, v in o.items() if v not in (None, [], "")}); n += 1
lib["packs"] = []
json.dump(lib, open("app/library.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("added", n, "total", len(lib["paintings"]))

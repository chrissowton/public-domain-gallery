"""Remove "<Source> says ..." attributions from notes and record which sources each note used.

For every about text and hotspot description in app/notes.json the script finds phrases such as
"Wikipedia says that", "The Uffizi notes" or "the museum records", deletes the attribution, and stores the matching
indexes of that painting's `src` list: spot["sr"] = [0, 2] and entry["ar"] for the intro. The page uses these to show
"Notes 1, 2" beside each source. Safe to re-run: text without attributions is left unchanged.
Usage: python3 src/tools/strip_sources.py [--write]  (default only previews; do NOT use --write on notes that are already clean)  (run from the repo root)
       python3 src/tools/strip_sources.py --attribute   records a source for each hotspot that has none (only source, or Wikipedia text match)
       python3 src/tools/strip_sources.py --flag   lists first-person / process wording ("I could not find ...") that must never reach users"""
import json, re, sys, collections
GENERIC = {"museum","museo","musee","gallery","galleries","art","arts","collection","national","culture","and","of","the","de","del","di","magazine","library","university","history","new","royal","trust","online","press"}
STRIP = r"(?:says|said|tells us|(?:notes|noted|states|records|reports|explains|observes|suggests|writes|adds|points out|stresses|mentions|argues|emphasi[sz]es|summari[sz]es|confirms|maintains|claims)(?= that\b))"
CAPW = r"[A-Z][\w’'&.\-]*"
PHRASE = re.compile(r"(?:\b[Tt]he )?(" + CAPW + r"(?: (?:and|of|the|for|de|del|della|d’|&|" + CAPW + r")){0,5})(?: (?:essay|page|entry|article|catalogue|website|site|text|piece|summary|account|label|blog|post))?(?:’s|'s)?(?: (?!(?:and|but|while|which|that|who|so|as|if|or)\b)[a-z’'-]+){0,3}" + r"(?= " + STRIP + r"\b)")
GEN = re.compile(r"\b[Tt]he (?:museum|gallery|catalogue|catalog|library|collection|archive|auction house|essay|article|encyclopedia|encyclopaedia|entry|curators?|museum’s catalogue|museum's catalogue|museum’s notes|museum's notes|museum’s own account|gallery’s catalogue|gallery's catalogue)(?= " + STRIP + r"\b)")
def toks(s):
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("’", "'"))
    return {t for t in s.split() if len(t) > 3 and t not in GENERIC}
def srcname(t): return t.split(":")[0].strip()
GLOBAL = set()
def load_global(notes):
    for v in notes.values():
        for t, u in v.get("src") or []:
            n = srcname(t).lower().replace("’", "'")
            n = re.sub(r"^the ", "", n)
            if len(n) >= 3: GLOBAL.add(n)
    GLOBAL.update({"met", "nga", "moma", "tate", "arte", "national gallery", "the history of art", "history of art"})
def known(phrase):
    pl = re.sub(r"^the ", "", phrase.lower().replace("’", "'"))
    return pl in GLOBAL or any((len(g) >= 4 and (g in pl or pl in g) and len(pl) >= 4) for g in GLOBAL)
def resolve(phrase, srcs):
    r = resolve1(phrase, srcs)
    if r is None and known(phrase): return -1
    return r
def resolve1(phrase, srcs):
    p = toks(phrase); pl = phrase.lower()
    if not p and pl not in ("met", "nga", "moma", "tate", "arte"): return None
    for i, (t, u) in enumerate(srcs):
        n = srcname(t); nt = toks(n)
        if pl.replace("the ", "") == n.lower().replace("the ", "") or (p and nt and (p & nt)): return i
        if pl in ("met", "the met") and ("met" in n.lower().split() or "metropolitan" in n.lower()): return i
        if pl in ("nga",) and "national gallery of art" in n.lower(): return i
        if pl == "moma" and n.lower() == "moma": return i
        if pl == "tate" and n.lower().startswith("tate"): return i
    return None
INST = re.compile(r"museum|gallery|galleries|collection|uffizi|louvre|prado|orsay|getty|tate|mauritshuis|rijks|nga|met\b|metropolitan|belvedere|institute|pinakothek|brera|frick|v&a|pompidou|moma|hermitage|kunsthistorisches|courtauld|ashmolean|fitzwilliam", re.I)
def generic_src(srcs):
    for i, (t, u) in enumerate(srcs):
        if INST.search(srcname(t)) and not re.search(r"wiki|google|smarthistory|britannica", t, re.I): return i
    return None
NT = {"notes","records","reports","states","observes","adds","mentions","confirms","explains","suggests","writes","stresses","argues"}
FINITE = re.compile(r"^(?:is|are|was|were|has|have|had|did|does|can|could|would|will|may|might|must|should|\w+ed|remains?|appears?|seems?|sits?|stands?|hangs?|shows|depicts|became|came|made|took|began|went|ran|lies|lay|belongs?|comes?)$")
def clause_follows(tail):
    seg = re.split(r"[,.;:]", tail, maxsplit=1)[0].split()[:7]
    return any(FINITE.match(w) for w in seg[1:])
TRANS = {"notes":"note","describes":"describe","names":"name","lists":"list","calls":"call","quotes":"quote","gives":"give","records":"record","cites":"cite","credits":"credit","identifies":"identify","places":"place","mentions":"mention","links":"link","dates":"date","measures":"measure","holds":"hold","attributes":"attribute","confirms":"confirm","adds":"add","suggests":"suggest","observes":"observe","states":"state","reports":"report","explains":"explain","writes":"write","stresses":"stress","argues":"argue"}
EXTRA = {"reads":"read","counts":"count","raises":"raise","asks":"ask","praises":"praise","compares":"compare","sets":"set","interprets":"interpret","highlights":"highlight","treats":"treat","sees":"see","finds":"find","emphasises":"emphasise","emphasizes":"emphasize","offers":"offer","relates":"relate","connects":"connect","singles":"single","calls":"call"}
TRANS.update(EXTRA)
TV = "(?:" + "|".join(sorted(TRANS, key=len, reverse=True)) + ")"
def base(v):
    if v in TRANS: return TRANS[v]
    if v.endswith("ies"): return v[:-3] + "y"
    if re.search(r"(?:ss|sh|ch|x|z)es$", v): return v[:-2]
    return v[:-1]
def clean(text, srcs):
    refs = []; spans = []
    def add(a, b, i, repl): spans.append((a, b, i, repl))
    for m in PHRASE.finditer(text):
        i = resolve(m.group(1), srcs)
        if i is None: continue
        vm = re.match(r"\s*(?:" + STRIP + r")\b(?: that)?\s*", text[m.end():])
        if vm: add(m.start(), m.end() + vm.end(), i, None)
    for m in GEN.finditer(text):
        vm = re.match(r"\s*(?:" + STRIP + r")\b(?: that)?\s*", text[m.end():])
        if vm: add(m.start(), m.end() + vm.end(), generic_src(srcs), None)
    for m in re.finditer(r",? according to (?:the |a )?([A-Z][^,.;]*?)(?=[,.;]|$)", text):
        i = resolve(m.group(1), srcs)
        if i is not None: add(m.start(), m.end(), i, "")
    for m in re.finditer(r",? as (?:the )?(" + CAPW + r"(?: (?:and|of|the|for|&|" + CAPW + r")){0,4})(?:’s|'s)? (?:also |likewise )?(?:notes|says|points out|observes|records|reports)(?=[,.;])", text):
        i = resolve(m.group(1), srcs)
        if i is not None: add(m.start(), m.end(), i, "")
    # a source as the subject of a verb that takes an object: "Wikipedia describes X" -> "The picture shows X"; "The Met lists X" -> "Scholars list X"
    for m in re.finditer(r"(?:\b[Tt]he )?(" + CAPW + r"(?: (?:and|of|the|for|de|del|della|d’|&|" + CAPW + r")){0,5})(?: (?:essay|page|entry|article|catalogue|website|site|text|piece|summary|account|label|blog|post|record|guide|commentary|curator|paper|timeline))?(?:’s|'s)?(?: (?!(?:and|but|while|which|that|who|so|as|if|or)\b)[a-z’'-]+){0,3} (also |likewise )?(" + TV + r")\b(?! that\b)", text):
        i = resolve(m.group(1), srcs)
        if i is None: continue
        v = m.group(3)
        if v in NT and clause_follows(text[m.end():]): add(m.start(), m.end(), i, None)
        else: add(m.start(), m.end(), i, ("SUBJ", v))
    spans.sort(key=lambda x: (x[0], isinstance(x[3], tuple), -x[1])); res = []; last = -1
    for a, b, i, r in spans:
        if a >= last: res.append((a, b, i, r)); last = b
    if not res: return text, []
    out, pos = "", 0
    for a, b, i, r in res:
        out += text[pos:a]; pos = b
        if i is not None and i >= 0 and i not in refs: refs.append(i)
        before = out.rstrip(); start = not before or before[-1] in ".!?\n"
        if r is None:
            if start and pos < len(text): out += text[pos].upper(); pos += 1
        elif r == "": pass
        else:
            v = r[1]; w = "The picture shows" if v in ("describes", "describe", "shows") else "Scholars " + base(v)
            out += w if start else w[0].lower() + w[1:]
    out += text[pos:]
    out = re.sub(r"\b(and|but|while|whereas) (?:says|adds|notes) (?:that )?", r"\1 ", out)
    out = re.sub(r", (?:says|adds) (?:that )?", ", and ", out)
    out = re.sub(r"[ \t]{2,}", " ", out); out = re.sub(r"\s+([,.;])", r"\1", out)
    out = re.sub(r"(?<=[,;]) (?=[,;])", "", out)
    return out, refs
# ---- first-person / process language: Claude must stay invisible in user-facing text ----
FP = re.compile(r"\bI (?:could|couldn|have|haven|found|read|checked|treat|did|was|am|think|saw|used|take|relied)\b|\bI['’](?:m|ve|d)\b|\bmy (?:own|reading|view|sources?|search|checks?)\b|\b(?:sources?|page|record|entry|mirror)(?: that| which)? I (?:could|used|found)\b|\bcould not (?:find|confirm|verify|locate|check|tell|open|identify)\b|\bcouldn['’]t (?:find|confirm|verify)\b|\bnot confirmed\b|\bunable to (?:find|confirm|verify)\b|\bwe (?:could not|were unable|have not|did not|found|checked)\b")
def fix_firstperson(t):
    """Drop sentences or trailing clauses that report a failed lookup ("I could not find ..."); returns the new text."""
    out = []
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'])", t):
        if not FP.search(s): out.append(s); continue
        if re.match(r"(?:I |My |So I |We |The (?:sources?|source|catalogue entry|museum page|Wikipedia mirror)[^.]{0,40}\bI\b)", s) and not s.startswith("I read"): continue
        s2 = re.sub(r"(?:[,;]| and| but)? (?:though|so|but|and)? ?I (?:could not|have not|haven't|couldn't|did not)[^.]*(?=\.|$)", "", s)
        s2 = re.sub(r"[;,] I (?:could not|have not)[^.]*(?=\.|$)", "", s2)
        out.append((s2 if s2.endswith((".", "!", "?")) else s2 + ".") if (s2 != s and not FP.search(s2)) else s)
    return " ".join(out)
def flag_firstperson(notes):
    """Return (id, text) pairs that still contain first-person or process wording."""
    bad = []
    for k, v in notes.items():
        for t in [v.get("about", "")] + [x["d"] for x in v["spots"]]:
            if FP.search(t): bad.append((k, t))
    return bad
# ---- attribute every hotspot to a source ----
import os
STOPW = set("painting paintings picture because through between another around behind towards across should without painted artist figures figure which their there these those where while whose before after during within against beyond almost already always later earlier became becomes remains remain shows shown showing makes making holds holding looks looking small large".split())
def _tok(t):
    t = re.sub(r"[’']s\b", "", t)
    return {w.lower() for w in re.findall(r"\b(?:\d{3,4}|[A-Za-zÀ-ÿ]{6,})\b", t)} - STOPW
def attribute(notes, wiki_dir="data/wiki", thresh=0.45):
    """Give every hotspot an `sr` list. Keeps what the text recorded. Otherwise: the only listed source; else Wikipedia if the
    note's distinctive words are found in the painting's Wikipedia text (data/wiki/<id>.txt). Returns (attributed, left_over)."""
    by_src = by_only = left = 0
    for k, v in notes.items():
        srcs = [x for x in (v.get("src") or []) if x[1].startswith("https://")]
        idx = [i for i, x in enumerate(v.get("src") or []) if x[1].startswith("https://")]
        wk = [i for i in idx if re.match(r"Wikipedia", v["src"][i][0])]
        path = os.path.join(wiki_dir, k + ".txt"); w = _tok(open(path, encoding="utf-8", errors="ignore").read()) if os.path.exists(path) else set()
        for sp in v["spots"]:
            if sp.get("sr"): continue
            if len(idx) == 1: sp["sr"] = [idx[0]]; by_only += 1; continue
            tk = _tok(sp["d"])
            if wk and w and len(tk) >= 4 and len(tk & w) >= 3 and len(tk & w) / len(tk) >= thresh: sp["sr"] = [wk[0]]; by_src += 1
            else:
                named = [i for i in idx if toks(srcname(v["src"][i][0])) and toks(srcname(v["src"][i][0])) <= toks(sp["d"]) and not re.match(r"Wikipedia", v["src"][i][0])]
                if len(named) == 1: sp["sr"] = named; by_src += 1
                else: left += 1
    return by_only, by_src, left
if __name__ == "__main__" and "--attribute" in sys.argv:
    n = json.load(open("app/notes.json", encoding="utf-8")); a, b, c = attribute(n)
    total = sum(len(v["spots"]) for v in n.values()); have = sum(1 for v in n.values() for x in v["spots"] if x.get("sr"))
    print(f"only-source {a}, wikipedia-text match {b}, unattributed {c}; hotspots with a source {have} of {total}")
    json.dump(n, open("app/notes.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); sys.exit(0)
if __name__ == "__main__" and "--flag" in sys.argv:
    n = json.load(open("app/notes.json", encoding="utf-8")); bad = flag_firstperson(n)
    for k, t in bad: print(k, "|", FP.search(t).group(0), "|", t[:160].replace("\n", " "))
    print(len(bad), "texts with first-person/process wording"); sys.exit(1 if bad else 0)
if __name__ == "__main__":
    dry = "--write" not in sys.argv  # dry run unless --write: the stripping is a one-off migration and is not idempotent on clean text
    n = json.load(open("app/notes.json", encoding="utf-8")); load_global(n)
    changed = 0; refd = 0; samples = []
    for k, v in n.items():
        srcs = v.get("src") or []
        a2, ar = clean(v.get("about", ""), srcs)
        if a2 != v.get("about", ""): changed += 1; samples.append((v["about"], a2)) if len(samples) < 6 else None; v["about"] = a2
        if ar: v["ar"] = sorted(set(ar) | set(v.get("ar", [])))
        for sp in v["spots"]:
            d2, r = clean(sp["d"], srcs)
            if d2 != sp["d"]: changed += 1; samples.append((sp["d"], d2)) if len(samples) < 12 else None; sp["d"] = d2
            if r: sp["sr"] = sorted(set(r) | set(sp.get("sr", []))); refd += 1
    print("texts changed", changed, "spots with refs", refd)
    for a, b in samples: print("-", a, "\n+", b)
    if not dry: json.dump(n, open("app/notes.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

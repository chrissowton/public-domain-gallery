"""Build data/getty_candidates.json from the J. Paul Getty Museum open data (CC0, data.getty.edu/museum/collection).

Usage: python3 scripts/museum/getty_prepare.py [cache_dir] [out]
Lists every object classified as Paintings (SPARQL), caches each Linked Art record and each maker's person record under cache_dir,
then writes records in the same shape as scripts/museum/nga_prepare.py (id GTY<Getty DOR id>, src 'getty'), so rec.py and add.py work.
Keeps only: not deaccessioned, open-access image present, rights 'No Copyright' (CC0), one maker who died before 1956 (or a named
anonymous master), no workshop/follower/copy wording, made before 1931, and an Object Description of at least 250 characters.
Images: https://media.getty.edu/iiif/image/<id>/full/!1800,1800/0/default.jpg (reachable from thread containers)."""
import json, os, re, sys, time, urllib.parse, urllib.request, concurrent.futures as cf
CACHE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/getty'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'data/getty_candidates.json'
os.makedirs(CACHE + '/obj', exist_ok=True); os.makedirs(CACHE + '/per', exist_ok=True)
Q = """PREFIX crm: <http://www.cidoc-crm.org/cidoc-crm/>
PREFIX aat: <http://vocab.getty.edu/aat/>
SELECT DISTINCT ?o WHERE { ?o crm:P2_has_type aat:300033618 . }"""
def get(url, path):
    if os.path.exists(path): return
    for t in range(4):
        try:
            open(path, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'Accept': 'application/ld+json'}), timeout=60).read()); return
        except Exception: time.sleep(2 * (t + 1))
    print('fail', url, file=sys.stderr)
def ids():
    r = urllib.request.urlopen(urllib.request.Request('https://data.getty.edu/museum/collection/sparql?' + urllib.parse.urlencode({'query': Q}), headers={'Accept': 'application/sparql-results+json'}), timeout=120)
    return [b['o']['value'].rsplit('/', 1)[1] for b in json.load(r)['results']['bindings']]
SKIP = re.compile(r'\b(attributed|workshop|studio|follower|circle|school|manner|style|copy|after|imitator|probably|possibly|formerly|assistant|associate|pupil|and|\?|previous attribution)\b', re.I)
def year(ts):
    s = json.dumps(ts or {}); m = re.search(r'"(?:begin_of_the_begin|end_of_the_end)": "(-?\d{4})', s)
    return int(m.group(1)) if m else None
def dedupe(t):
    seen = set(); out = []
    for x in re.split(r'(?<=[.!?])["\u201d]? +', t):
        k = re.sub(r'[^a-z0-9]', '', x.lower())
        if k and k not in seen: seen.add(k); out.append(x)
    return ' '.join(out)
def clean(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|&nbsp;', ' ', t or '')).strip()
def main():
    oi = ids()
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda i: get('https://data.getty.edu/museum/collection/object/' + i, f'{CACHE}/obj/{i}.json'), oi))
    P = set()
    for i in oi:
        try: d = json.load(open(f'{CACHE}/obj/{i}.json'))
        except Exception: continue
        for p in (d.get('produced_by') or {}).get('carried_out_by', []): P.add(p['id'])
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda u: get(u, f'{CACHE}/per/' + u.rsplit('/', 1)[1] + '.json'), P))
    out = []; why = {}
    def no(k): why[k] = why.get(k, 0) + 1
    for i in oi:
        try: d = json.load(open(f'{CACHE}/obj/{i}.json'))
        except Exception: no('unreadable'); continue
        if any(c.get('_label') == 'Deaccessioned' for c in d['classified_as']): no('deaccessioned'); continue
        rb = {}
        for x in d.get('referred_to_by', []): rb.setdefault(x['_label'], []).append(x.get('content', ''))
        if (rb.get('Creative Commons License') or [''])[0] != 'No Copyright' or rb.get('Copyright Statement'): no('not CC0 / copyright statement'); continue
        reps = d.get('representation') or []
        if not reps: no('no image'); continue
        desc = dedupe(clean(' '.join(rb.get('Object Description', []))))
        if len(desc) < 250: no('thin description'); continue
        pb = d.get('produced_by') or {}; ca = pb.get('carried_out_by', [])
        if len(ca) != 1: no('multiple/no maker'); continue
        pf = f"{CACHE}/per/{ca[0]['id'].rsplit('/', 1)[1]}.json"
        if not os.path.exists(pf): no('no person'); continue
        p = json.load(open(pf)); by = year(p.get('born', {}).get('timespan')); dy = year(p.get('died', {}).get('timespan'))
        pd_ = clean(' '.join(c.get('content', '') for c in pb.get('referred_to_by', []) if 'Description' in c.get('_label', '')))
        roles = ' '.join(clean(c.get('content', '')) for c in json.dumps(pb) and [] )
        txt = json.dumps(pb)
        if SKIP.search(re.sub(r'"[^"]*(?:id|_label)": "[^"]*"', '', '')) : pass
        prod_txt = ' '.join(clean(c.get('content', '')) for c in pb.get('referred_to_by', []))
        if SKIP.search(prod_txt) or SKIP.search(p.get('_label', '')): no('attributed/workshop/copy'); continue
        if dy is None or dy > 1955: no('artist died after 1955 / unknown'); continue
        ts = pb.get('timespan'); y0 = None; y1 = None
        if ts:
            s = json.dumps(ts); a = re.search(r'"begin_of_the_begin": "(-?\d{4})', s); b = re.search(r'"end_of_the_end": "(-?\d{4})', s)
            y0 = int(a.group(1)) if a else None; y1 = int(b.group(1)) if b else y0
        dd = ''
        for n in (ts or {}).get('identified_by', []):
            if n.get('content'): dd = n['content']
        if not y0 or y0 > 1930: no('date'); continue
        acc = next((x['content'] for x in d['identified_by'] if x.get('_label') == 'Accession Number'), '')
        title = next((x['content'] for x in d['identified_by'] if x.get('_label', '').startswith(('Primary Title', 'Alternate Title')) and any('object-title-primary' in c.get('id', '') for c in x.get('classified_as', []))), d['_label'])
        dor = next((x['content'] for x in d['identified_by'] if x.get('_label') == 'Getty DOR ID'), None)
        if not dor: no('no dor id'); continue
        mat = rb.get('Materials Description', [''])[0]
        dim = (rb.get('Dimensions Statement') or [''])[0]
        hw = [x for x in d.get('dimension', [])]
        h = w = None
        for x in hw:
            if x.get('_label') == 'Height' and not h: h = x.get('value')
            if x.get('_label') == 'Width' and not w: w = x.get('value')
        nat = next((c['_label'].replace(' (Nationality)', '') for c in p.get('classified_as', []) if 'Nationality' in c.get('_label', '')), '')
        imgid = re.search(r'/image/([0-9a-f-]{36})/', reps[0]['id']); 
        if not imgid: no('no iiif id'); continue
        prov = []
        out.append(dict(id='GTY' + dor, src='getty', museum='J. Paul Getty Museum', acc=acc, url='https://www.getty.edu/art/collection/object/' + i,
            title=title, date=dd, y0=y0, y1=y1 or y0, culture=[nat or (rb.get('Culture Statement') or [''])[0]], tech=mat, cls='Painting', dept='', tomb='', dim=dim,
            dims={'unframed': {'height': (h or 0) / 100, 'width': (w or 0) / 100}} if h and w else {}, desc=desc, prov=prov, ins=[], exh=[], dyk='',
            credit=(rb.get('Source Credit Line') or rb.get('Standard Credit Line') or [''])[0] if True else '',
            creators=[{'description': '%s (%s–%s)' % (p.get('_label', ''), by or '', dy or ''), 'role': 'painter', 'attr': prod_txt, 'birth_year': by, 'death_year': dy}],
            img='https://media.getty.edu/iiif/image/' + imgid.group(1) + '/full/!1800,1800/0/default.jpg', iw=0, ih=0, wd='', series=None, mat=[]))
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'candidates;', why)
main()

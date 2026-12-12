"""Build data/rijks_candidates.json from the Rijksmuseum Linked Art APIs (no key needed).

Usage: python3 scripts/museum/prepare_rijks.py [cache_dir] [out]
Enumerates every object of type painting with an image (search API), resolves each record (id.rijksmuseum.nl),
and keeps those whose image carries the Public Domain Mark and whose English catalogue text is long enough.
Records are written in the same shape as scripts/museum/prepare.py (id RM<number>, src 'rijks'), so sel_rijks.py,
rec.py and add.py work unchanged. Raw JSON is cached in cache_dir (default /tmp/rijks) so reruns are cheap.
"""
import json, os, re, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
CACHE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rijks'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'data/rijks_candidates.json'
UA = 'public-domain-gallery/1.0 (https://github.com/chrissowton/public-domain-gallery)'
EN, NL = '300388277', '300388256'
os.makedirs(CACHE, exist_ok=True)

def get(url, accept='application/ld+json', tries=5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept}), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            if i == tries - 1: print('fail', url, e, file=sys.stderr); return None
            time.sleep(2 * (i + 1))

def cached(key, url):
    p = os.path.join(CACHE, key + '.json')
    if os.path.exists(p): return json.load(open(p))
    d = get(url)
    if d is not None: json.dump(d, open(p, 'w'), ensure_ascii=False)
    return d

def search(params):
    ids, url = [], 'https://data.rijksmuseum.nl/search/collection?' + urllib.parse.urlencode(params)
    while url:
        d = get(url)
        if not d: break
        ids += [x['id'].rsplit('/', 1)[1] for x in d['orderedItems']]
        url = (d.get('next') or {}).get('id')
    return ids

def clean(t):
    t = re.sub(r'\{[^{}]*\}', '', t)                     # footnote references
    t = re.sub(r'</p>|<br ?/?>', ' ', t); t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\(\s*[\u2018\'"][^()]{40,}?\)', '()', t)   # quoted sale-catalogue entries in the original language
    t = t.replace('&amp;', '&')
    return re.sub(r'\s+', ' ', t).strip()

def lid(x): return [(l.get('id') or '').rsplit('/', 1)[-1] for l in x.get('language', [])]
def cls(x): return {(c.get('id') or '').rsplit('/', 1)[-1] for c in x.get('classified_as', [])}
def texts(d, cl, lang=EN):
    return [s['content'] for s in d.get('referred_to_by', []) if cl in cls(s) and lang in lid(s) and s.get('content')]
def notation(x, lang='en'):
    ns = x.get('notation', [])
    if isinstance(ns, (str, dict)): ns = [ns]
    for n in ns:
        if isinstance(n, str): return n
        if n.get('@language') == lang: return n['@value']

def person(pid):
    p = cached('p' + pid, 'https://id.rijksmuseum.nl/' + pid)
    if not p: return {}
    yr = lambda k: ((p.get(k) or {}).get('timespan') or {}).get('begin_of_the_begin', '')[:4].lstrip('0')
    nm = next((n['content'] for n in p.get('identified_by', []) if n.get('type') == 'Name' and EN in lid(n) and '300404670' in cls(n)), None)
    return {'birth': yr('born'), 'death': yr('died'), 'name': nm}

def record(oid):
    d = cached('o' + oid, 'https://id.rijksmuseum.nl/' + oid)
    if not d: return None
    img = web = None; pdm = False; museum_text = []
    for s in d.get('subject_of', []):
        for dc in s.get('digitally_carried_by', []):
            for ap in dc.get('access_point', []):
                u = ap['id']
                if 'iiif.micr.io' in u: img = u.split('/full/')[0]; pdm = any('publicdomain/mark' in (r.get('content') or '') for r in dc.get('referred_to_by', []))
                elif 'rijksmuseum.nl' in u and dc.get('format') == 'text/html': web = u
        if '300417268' in cls(s) and EN in lid(s):
            museum_text += [p['content'] for p in s.get('part', []) if p.get('content')]
    if not (img and pdm and web): return None
    acc = next((i['content'] for i in d['identified_by'] if i.get('content') and any('22015218' in (c.get('id') or '') for c in i.get('classified_as', []))), oid)
    names = [i for i in d['identified_by'] if i.get('type') == 'Name' and EN in lid(i)]
    title = next((n['content'] for n in names if '300417207' in cls(n)), None) or (names[0]['content'] if names else acc)
    one = lambda x: (x[0] if x else {}) if isinstance(x, list) else (x or {})
    pb = one(d.get('produced_by'))
    ts = one(pb.get('timespan'))
    date = next((n['content'] for n in ts.get('identified_by', []) if EN in lid(n)), '')
    date = re.sub(r'^(\d{4})-\d\d-\d\d$', r'\1', date.split(' - ')[0]) if re.match(r'^\d{4}-\d\d-\d\d$', date.split(' - ')[0]) and ' - ' not in date else date.replace(' - ', '\u2013')
    y0 = int(ts['begin_of_the_begin'][:4]) if ts.get('begin_of_the_begin') else None
    y1 = int(ts['end_of_the_end'][:4]) if ts.get('end_of_the_end') else y0
    creators = []
    for part in (pb.get('part') or [pb]):
        refs = [c['id'] for c in part.get('carried_out_by', [])]
        for ab in part.get('assigned_by', []):
            if ab.get('assigned_property') == 'carried_out_by': refs += [a['id'] for a in ab.get('assigned', []) if isinstance(a, dict) and 'id' in a]
        attr = next(iter(texts(part, '300435416')), '')
        for ref in refs:
            rid = ref.rsplit('/', 1)[1]; pp = person(rid)
            if not pp.get('name'): continue
            creators.append({'description': pp['name'] + (' (%s\u2013%s)' % (pp.get('birth', ''), pp.get('death', '')) if pp.get('birth') or pp.get('death') else ''),
                             'role': attr.split(':')[0], 'attr': attr, 'birth_year': pp.get('birth'), 'death_year': pp.get('death'), 'rid': rid})
    h = w = None
    dtxt = (texts(d, '300435430') or [''])[0]
    m = re.search(r'height ([\d.]+) cm x width ([\d.]+) cm', dtxt)
    if m and not dtxt.startswith(('frame', 'outer')): h, w = float(m.group(1)) / 100, float(m.group(2)) / 100
    desc = ' '.join(texts(d, '300435452') + museum_text)
    return dict(id='RM' + oid, src='rijks', museum='Rijksmuseum', acc=acc, url=web.replace('/nl/collectie/', '/en/collection/'),
        title=title, date=date, y0=y0, y1=y1, culture=['Dutch'], tech=(texts(d, '300435429') or [''])[0], dept='', tomb='',
        dim=(texts(d, '300435430') or [''])[0], dims={'unframed': {'height': h, 'width': w}} if h and w else {}, desc=desc,
        prov=[clean(t) for t in texts(d, '300444174')], ins=texts(d, '300435414'), exh=[], dyk='', credit=(texts(d, '300026687') or [''])[0], creators=creators,
        img=img + '/full/!1800,1800/0/default.jpg', series=None,
        mat=[notation(m) for m in d.get('made_of', []) if notation(m)], nl=' '.join(texts(d, '300435452', NL) + [p['content'] for s in d.get('subject_of', []) if '300417268' in cls(s) and NL in lid(s) for p in s.get('part', []) if p.get('content')]))

if __name__ == '__main__':
    ids = search({'type': 'painting', 'imageAvailable': 'true'})
    print(len(ids), 'painting ids', file=sys.stderr)
    with ThreadPoolExecutor(8) as ex: recs = list(ex.map(record, ids))
    out = [r for r in recs if r and len(r['desc']) >= 300]   # same 300-character minimum as prepare.py
    for r in out: r.pop('nl', None)
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'candidates (public domain mark, image, 300+ characters of English text)')

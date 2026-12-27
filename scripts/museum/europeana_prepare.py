"""Build a candidates file from one Europeana data provider (public-domain mark or CC0 items only).

Usage: EUROPEANA_KEY=<personal key> python3 scripts/museum/europeana_prepare.py "<DATA_PROVIDER name>" <out.json> [id_prefix] [max_year]
Never commit the key. Same record shape as nga_prepare.py / getty_prepare.py (src 'europeana'), so rec.py, add.py and a *_sel.py list/get script work.
Keeps items with an image, rights = Public Domain Mark or CC0, an English or any description of at least 250 characters, one named maker,
and a work date up to max_year (default 1880: artists active then died before 1956; later works need the maker's death year checked by hand).
Images are edmIsShownBy (downloaded by getty_sel.py-style get; the original file, resized to 1800 px)."""
import json, os, re, sys, time, urllib.parse, urllib.request, concurrent.futures as cf
KEY = os.environ['EUROPEANA_KEY']
PROV, OUT = sys.argv[1], sys.argv[2]
PRE = sys.argv[3] if len(sys.argv) > 3 else 'EU'
MAXY = int(sys.argv[4]) if len(sys.argv) > 4 else 1880
EXTRA = os.environ.get('EU_WHAT')          # optional extra filter, e.g. 'oil painting' (adds qf=what:"...")
MINDESC = int(os.environ.get('EU_MINDESC', '250'))  # 0 keeps items without a description (info-box works: short note, no hotspots)
OK = ('http://creativecommons.org/publicdomain/mark/1.0/', 'http://creativecommons.org/publicdomain/zero/1.0/')
def api(url):
    for t in range(4):
        try: return json.load(urllib.request.urlopen(url, timeout=90))
        except Exception as e: time.sleep(2 * (t + 1))
def lang(d, pref=('en', 'en-GB', 'en-US', 'def')):
    d = d or {}
    for p in pref:
        if d.get(p): return d[p]
    for v in d.values():
        if v: return v
    return []
def clean(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or '')).strip()
DBG = []
def main():
    items = []; cur = '*'
    while cur:
        q = urllib.parse.urlencode([('wskey', KEY), ('query', '*'), ('qf', 'TYPE:IMAGE'), ('qf', 'DATA_PROVIDER:"%s"' % PROV)] + ([('qf', 'what:"%s"' % EXTRA)] if EXTRA else []) + [('rows', 100), ('profile', 'rich'), ('cursor', cur)])
        d = api('https://api.europeana.eu/record/v2/search.json?' + q); items += d.get('items', []); cur = d.get('nextCursor')
    keep = [i for i in items if any(r in OK for r in i.get('rights', [])) and i.get('edmIsShownBy')]
    keep = [i for i in keep if len(clean(' '.join(lang(i.get('dcDescriptionLangAware'))))) >= MINDESC or len(clean(' '.join(i.get('dcDescription', [])))) >= MINDESC]
    print(len(items), 'items;', len(keep), 'with image, open rights and a description')
    def rec(i): return i, api('https://api.europeana.eu/record/v2%s.json?wskey=%s' % (i['id'], KEY))
    with cf.ThreadPoolExecutor(6) as ex: recs = list(ex.map(rec, keep))
    out = []; why = {}
    def no(k): why[k] = why.get(k, 0) + 1
    for i, r in recs:
        if not r: no('record failed'); continue
        o = r['object']; p = {}
        er = ((o['aggregations'][0].get('edmRights') or {}).get('def') or [''])[0]
        if er not in OK: no('record rights ' + er.replace('http://creativecommons.org/', '')); continue
        for px_ in o['proxies']:
            if px_.get('europeanaProxy'): continue
            for k, v in px_.items():
                if isinstance(v, dict): p.setdefault(k, {}).update({a: b for a, b in v.items() if a not in p.get(k, {})})
        title = (lang(i.get('dcTitleLangAware')) or [''])[0]
        desc = clean(' '.join(lang(i.get('dcDescriptionLangAware')))) or clean(' '.join(i.get('dcDescription', [])))
        cr = i.get('dcCreator') or []
        ag = {a['about']: a for a in (o.get('agents') or [])}
        name = None; by = dy = None
        for c in cr:
            if c.startswith('http') and c in ag:
                a = ag[c]; pl = a.get('prefLabel') or {}
                name = (pl.get('en') or pl.get('def') or next(iter(pl.values()), ['']))[0]
                yb = re.search(r'\d{3,4}', ' '.join((a.get('rdaGr2DateOfBirth') or {}).get('def', []) or sum((a.get('rdaGr2DateOfBirth') or {}).values(), [])))
                yd = re.search(r'\d{3,4}', ' '.join((a.get('rdaGr2DateOfDeath') or {}).get('def', []) or sum((a.get('rdaGr2DateOfDeath') or {}).values(), [])))
                by = int(yb.group()) if yb else None; dy = int(yd.group()) if yd else None
                break
            if not c.startswith('http'): name = clean(c.replace('\xa0', ' ')); break
        if not name or re.search(r'anoni|unknown|attributed|follower|circle|workshop|school|after|copy', name, re.I): no('maker'); continue
        if dy and dy >= 1956: no('artist died 1956 or later'); continue
        dt = ' '.join(lang(p.get('dcDate')) or lang(p.get('dctermsTemporal')) or lang(p.get('dctermsCreated')) or [i.get('year', [''])[0] if i.get('year') else ''])
        ys = [int(x) for x in re.findall(r'\b(1[0-9]{3})\b', dt)]
        if not ys:
            no('date'); DBG.append(i['id'] + ' ' + dt); continue
        y0, y1 = min(ys), max(ys)
        if y1 > MAXY or (dy is None and y1 > 1880): no('date too late for an unverified maker'); continue
        med = ', '.join(lang(p.get('dctermsMedium'))); fmt = lang(p.get('dcFormat')) or lang(p.get('dctermsExtent')); ext = ' x '.join(fmt)
        h = w = None
        nums = [float(x) for x in re.findall(r'[\d.]+', ' '.join(fmt))]
        if len(nums) >= 2: h, w = nums[0], nums[1]
        shown = o['aggregations'][0]['edmIsShownBy']
        link = o['aggregations'][0].get('edmIsShownAt') or 'https://www.europeana.eu/item' + i['id']
        out.append(dict(id=PRE + i['id'].rsplit('/', 1)[1].split('_')[-1], src='europeana', museum=PROV, acc=i['id'], url='https://www.europeana.eu/item' + i['id'],
            title=title, date=(dt.replace(' - ', '-') if dt else ''), y0=y0, y1=y1, culture=[''], tech=med, cls='Painting', dept='', tomb='', dim=ext,
            dims={'unframed': {'height': (h or 0) / 100, 'width': (w or 0) / 100}} if h and w else {}, desc=desc, prov=[], ins=[], exh=[], dyk='', credit='',
            creators=[{'description': '%s (%s–%s)' % (name, by or '', dy or '') if (by or dy) else name, 'role': 'painter', 'attr': '', 'birth_year': by, 'death_year': dy}], img=shown, iw=0, ih=0, wd='', series=None, mat=[]))
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'candidates;', why); print(DBG[:6])
main()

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
def main():
    items = []; cur = '*'
    while cur:
        q = urllib.parse.urlencode([('wskey', KEY), ('query', '*'), ('qf', 'TYPE:IMAGE'), ('qf', 'DATA_PROVIDER:"%s"' % PROV), ('rows', 100), ('profile', 'rich'), ('cursor', cur)])
        d = api('https://api.europeana.eu/record/v2/search.json?' + q); items += d.get('items', []); cur = d.get('nextCursor')
    keep = [i for i in items if any(r in OK for r in i.get('rights', [])) and i.get('edmIsShownBy')]
    keep = [i for i in keep if len(clean(' '.join(lang(i.get('dcDescriptionLangAware'))))) >= 250 or len(clean(' '.join(i.get('dcDescription', [])))) >= 250]
    print(len(items), 'items;', len(keep), 'with image, open rights and a description')
    def rec(i): return i, api('https://api.europeana.eu/record/v2%s.json?wskey=%s' % (i['id'], KEY))
    with cf.ThreadPoolExecutor(6) as ex: recs = list(ex.map(rec, keep))
    out = []; why = {}
    def no(k): why[k] = why.get(k, 0) + 1
    for i, r in recs:
        if not r: no('record failed'); continue
        o = r['object']; px = [p for p in o['proxies'] if not p.get('europeanaProxy')]
        p = px[-1] if px else o['proxies'][0]
        title = (lang(i.get('dcTitleLangAware')) or [''])[0]
        desc = clean(' '.join(lang(i.get('dcDescriptionLangAware')))) or clean(' '.join(i.get('dcDescription', [])))
        cr = i.get('dcCreator') or []
        if len(cr) < 1 or re.search(r'anoni|unknown|attributed|follower|circle|workshop|school|after|copy', ' '.join(cr), re.I): no('maker'); continue
        name = clean(cr[0].replace('\xa0', ' '))
        dt = ' '.join(lang(p.get('dcDate')))
        ys = [int(x) for x in re.findall(r'\b(1[0-9]{3})\b', dt)]
        if not ys: no('date'); continue
        y0, y1 = min(ys), max(ys)
        if y1 > MAXY: no('date after %d' % MAXY); continue
        med = ', '.join(lang(p.get('dctermsMedium'))); fmt = lang(p.get('dcFormat')); ext = ' x '.join(fmt)
        h = w = None
        nums = [float(re.search(r'[\d.]+', f).group()) for f in fmt if re.search(r'[\d.]+\s*cm', f)]
        if len(nums) >= 2: w, h = nums[0], nums[1]
        shown = o['aggregations'][0]['edmIsShownBy']
        link = o['aggregations'][0].get('edmIsShownAt') or 'https://www.europeana.eu/item' + i['id']
        out.append(dict(id=PRE + i['id'].rsplit('/', 1)[1].split('_')[-1], src='europeana', museum=PROV, acc=i['id'], url='https://www.europeana.eu/item' + i['id'],
            title=title, date=(dt.replace(' - ', '-') if dt else ''), y0=y0, y1=y1, culture=[''], tech=med, cls='Painting', dept='', tomb='', dim=ext,
            dims={'unframed': {'height': (h or 0) / 100, 'width': (w or 0) / 100}} if h and w else {}, desc=desc, prov=[], ins=[], exh=[], dyk='', credit='',
            creators=[{'description': name, 'role': 'painter', 'attr': '', 'birth_year': None, 'death_year': None}], img=shown, iw=0, ih=0, wd='', series=None, mat=[]))
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'candidates;', why)
main()

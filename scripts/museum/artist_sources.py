"""Candidates for one artist from three open-access museum sources reachable from thread containers.
  python3 scripts/museum/artist_sources.py build <name> <regex> <out.json>   (NGA open data CSVs in /tmp/nga, Cleveland API, Minneapolis search)
  python3 scripts/museum/artist_sources.py get <cands.json> <ids...>          (writes data/museum/<id>.json, library/img and thumb; MIA at 800 px)
Records have the shape nga_prepare.py makes, so rec.py and add.py work. Only open-access/public-domain, image-bearing works dated 1930 or earlier."""
import json, os, re, sys, io, time, urllib.parse, urllib.request
UA = {'User-Agent': 'public-domain-gallery/1.0'}
def jget(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
def first_year(s):
    m = re.findall(r'\d{4}', s or ''); return (int(m[0]), int(m[-1])) if m else (None, None)
def cma(name):
    out = []
    for a in jget('https://openaccess-api.clevelandart.org/api/artworks/?limit=200&has_image=1&artists=' + urllib.parse.quote(name))['data']:
        if a.get('share_license_status') != 'CC0' or not (a.get('images') or {}).get('print'): continue
        if not any(name.lower() in (c.get('description') or '').lower() for c in a['creators']): continue
        y0, y1 = a.get('creation_date_earliest'), a.get('creation_date_latest')
        if not y0 or y1 > 1930: continue
        c = a['creators'][0]
        out.append(dict(id='CMA%s' % a['id'], src='cma', museum='Cleveland Museum of Art', acc=a['accession_number'], url=a['url'], title=a['title'], date=a['creation_date'], y0=y0, y1=y1,
            culture=a.get('culture') or [], tech=a.get('technique') or '', cls=a.get('type'), dept=a.get('department') or '', tomb=a.get('tombstone') or '', dim=a.get('measurements') or '',
            dims=a.get('dimensions') or {}, desc=(a.get('description') or '').strip(), prov=[p['description'] for p in a.get('provenance') or []], ins=[i['inscription'] for i in a.get('inscriptions') or []],
            exh=[re.sub('<[^>]+>', '', e['description']) for e in (a.get('exhibitions') or {}).get('current', [])[:6]], bib=[a['catalogue_raisonne']] if a.get('catalogue_raisonne') else [], dyk=a.get('did_you_know') or '',
            credit=a.get('creditline') or '', creators=[dict(description=c['description'], role=c['role'], birth_year=c.get('birth_year'), death_year=c.get('death_year'))],
            img=a['images']['print']['url'], state=a.get('state_of_the_work') or ''))
    return out
def mia(name):
    out = []
    for h in jget('https://search.artsmia.org/%s?size=200' % urllib.parse.quote(name))['hits']['hits']:
        s = h['_source']
        if not (s.get('artist') or '').startswith(name) or s.get('rights_type') != 'Public Domain' or s.get('image') != 'valid': continue
        y0, y1 = first_year(s.get('dated'))
        if not y0 or y1 > 1930 or 'edition' in (s.get('dated') or '') and y1 > 1930: continue
        out.append(dict(id='MIA%s' % s['id'], src='mia', museum='Minneapolis Institute of Art', acc=s.get('accession_number') or '', url='https://collections.artsmia.org/art/%s' % s['id'], title=s['title'],
            date=s.get('dated') or '', y0=y0, y1=y1, culture=[s.get('nationality') or ''], tech=s.get('medium') or '', cls=s.get('classification'), dept=s.get('department') or '', tomb='',
            dim=re.sub(r'\s+', ' ', (s.get('dimension') or '').split('\n')[0]), dims={}, desc=re.sub(r'\s+', ' ', s.get('text') or '').strip(), prov=[s['provenance']] if s.get('provenance') else [],
            ins=[x for x in (s.get('signed'), s.get('inscription')) if x], exh=[], bib=[s['Catalog_Raisonne']] if s.get('Catalog_Raisonne') else [], dyk='', credit=re.sub(r'\s+', ' ', s.get('creditline') or ''),
            creators=[dict(description='%s (%s)' % (name, s.get('life_date') or ''), role='artist')], img='https://iiif.dx.artsmia.org/%s.jpg/full/!1800,1800/0/default.jpg' % s['id'],
            img_small='https://1.api.artsmia.org/800/%s.jpg' % s['id']))
    return out
def nga(pat):
    import subprocess
    subprocess.run([sys.executable, 'scripts/museum/nga_artist.py', pat, '/tmp/nga_a.json'], check=True)
    return json.load(open('/tmp/nga_a.json'))
if sys.argv[1] == 'build':
    name, pat, out = sys.argv[2:5]
    C = nga(pat) + cma(name) + mia(name)
    json.dump(C, open(out, 'w'), ensure_ascii=False, separators=(',', ':')); print(len(C), 'candidates', {k: sum(c['src'] == k for c in C) for k in ('nga', 'cma', 'mia')})
else:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    by = {c['id']: c for c in json.load(open(sys.argv[2]))}; os.makedirs('data/museum', exist_ok=True); os.makedirs('library/img', exist_ok=True); os.makedirs('library/thumb', exist_ok=True)
    for i in sys.argv[3:]:
        c = by.get(i)
        if not c: print('unknown', i); continue
        json.dump({k: v for k, v in c.items() if k not in ('iw', 'ih', 'wd', 'img_small')}, open(f'data/museum/{i}.json', 'w'), ensure_ascii=False, indent=1)
        if os.path.exists(f'library/img/{i}.jpg'): continue
        raw = None
        for u in [c['img'], c.get('img_small')]:
            if not u: continue
            for t in range(2):
                try: raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read(); break
                except Exception as e: time.sleep(2)
            if raw: break
        if not raw: print('FAILED', i); continue
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        b = im.copy(); b.thumbnail((1800, 1800), Image.LANCZOS); b.save(f'library/img/{i}.jpg', quality=82, optimize=True, progressive=True)
        t = im.copy(); t.thumbnail((360, 360), Image.LANCZOS); t.save(f'library/thumb/{i}.jpg', quality=74, optimize=True)
        print(i, im.size)

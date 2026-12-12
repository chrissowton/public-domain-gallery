"""python3 scripts/museum/nga_artist.py <constituent-name regex> <out.json> [cache_dir]
Candidates of any classification (prints, drawings, ...) by one artist from the NGA open data (CC0), open-access primary image only,
dated 1930 or earlier. Same record shape as nga_prepare.py, so nga_sel.py (NGA_C=<out.json>), rec.py and add.py work."""
import csv, json, os, re, sys, urllib.request
csv.field_size_limit(10**9)
PAT, OUT = sys.argv[1], sys.argv[2]; CACHE = sys.argv[3] if len(sys.argv) > 3 else '/tmp/nga'
B = 'https://raw.githubusercontent.com/NationalGalleryOfArt/opendata/main/data/'
os.makedirs(CACHE, exist_ok=True)
def rows(n):
    p = f'{CACHE}/{n}.csv'
    if not os.path.exists(p): urllib.request.urlretrieve(B + n + '.csv', p)
    return csv.DictReader(open(p, encoding='utf-8'))
cons = {r['constituentid']: r for r in rows('constituents') if re.search(PAT, r['preferreddisplayname'], re.I)}
art = {}
for r in rows('objects_constituents'):
    if r['constituentid'] in cons and r['roletype'] == 'artist': art.setdefault(r['objectid'], []).append(r)
img = {}
for r in rows('published_images'):
    if r['viewtype'] == 'primary' and r['openaccess'] == '1' and r['depictstmsobjectid'] in art: img.setdefault(r['depictstmsobjectid'], r)
txt = {}
for r in rows('objects_text_entries'):
    if r['objectid'] in art: txt.setdefault(r['objectid'], {}).setdefault(r['texttype'], []).append(re.sub(r'\s+', ' ', r['text']).strip())
out = []
for o in rows('objects'):
    i = o['objectid']
    if i not in art or i not in img: continue
    y0 = int(o['beginyear']) if o['beginyear'].lstrip('-').isdigit() else None
    y1 = int(o['endyear']) if o['endyear'].lstrip('-').isdigit() else y0
    if not y0 or (y1 or y0) > 1930: continue
    c = cons[art[i][0]['constituentid']]; im = img[i]; slug = re.sub(r'[^a-z0-9]+', '-', o['title'].lower()).strip('-')
    t = txt.get(i, {})
    out.append(dict(id='NGA' + i, src='nga', museum='National Gallery of Art', acc=o['accessionnum'], url=f'https://www.nga.gov/artworks/{i}-{slug}',
        title=o['title'], date=o['displaydate'], y0=y0, y1=y1, culture=[c.get('nationality') or ''], tech=o['medium'], cls=o['classification'], dept='', tomb='',
        dim=o['dimensions'].split('\n')[0], dims={}, desc=im['assistivetext'].strip(), prov=[o['provenancetext']] if o['provenancetext'] else [],
        ins=[o['inscription']] if o['inscription'] else [], exh=t.get('exhibition_history', [])[:6], bib=t.get('bibliography', [])[:4], dyk='', credit=o['creditline'],
        creators=[{'description': '%s (%s–%s)' % (c.get('forwarddisplayname', ''), c.get('beginyear') or '', c.get('endyear') or ''), 'role': 'artist',
                   'attr': o['attribution'], 'birth_year': c.get('beginyear') or None, 'death_year': c.get('endyear') or None}],
        img=im['iiifurl'] + '/full/!1800,1800/0/default.jpg', iw=int(im['width'] or 0), ih=int(im['height'] or 0), wd=o['wikidataid'], series=o['series'] or None, mat=[]))
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'candidates')

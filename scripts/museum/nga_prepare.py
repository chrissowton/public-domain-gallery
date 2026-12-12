"""Build data/nga_candidates.json from the National Gallery of Art open data (CC0, github.com/NationalGalleryOfArt/opendata).

Usage: python3 scripts/museum/nga_prepare.py [cache_dir] [out]
Joins objects.csv (paintings), objects_constituents/constituents (artist), objects_text_entries (exhibitions) and
published_images.csv (primary open-access image + its 'assistivetext', the NGA "visual description" that says where each
figure and object sits). Records have the same shape as scripts/museum/prepare_rijks.py (id NGA<objectid>, src 'nga'),
so nga_sel.py, rec.py and add.py work. The IIIF image API (api.nga.gov) is reachable from thread containers.
"""
import csv, json, os, re, sys, urllib.request
csv.field_size_limit(10**9)
CACHE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nga'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'data/nga_candidates.json'
B = 'https://raw.githubusercontent.com/NationalGalleryOfArt/opendata/main/data/'
os.makedirs(CACHE, exist_ok=True)
def rows(name):
    p = f'{CACHE}/{name}.csv'
    if not os.path.exists(p): urllib.request.urlretrieve(B + name + '.csv', p)
    return csv.DictReader(open(p, encoding='utf-8'))
SKIP = re.compile(r'\b(attributed|workshop|studio|follower|circle|school|manner|style|copy|after|imitator|probably|possibly|formerly|assistant|associate|pupil|here|and|\?)\b', re.I)

def clean_prov(t):
    t = t.split('\n\n[1]')[0]                      # drop footnote block
    t = re.sub(r'\[\d+\]', '', t)                   # footnote markers
    return re.sub(r'\s+', ' ', t).strip()

def dims(s):
    ls = s.split('\n')
    ls = [l for l in ls if l.startswith(('overall', 'painted', 'support', 'unframed'))]
    for line in ls:
        m = re.search(r'([\d.]+)\s*[x×]\s*([\d.]+)(?:\s*[x×]\s*[\d.]+)?\s*cm', line)
        if m and not line.startswith(('frame', 'overall frame')): return line.strip(), float(m.group(1)) / 100, float(m.group(2)) / 100
    return s.split('\n')[0], None, None

def main():
    cons = {r['constituentid']: r for r in rows('constituents')}
    art = {}
    for r in rows('objects_constituents'):
        if r['roletype'] == 'artist': art.setdefault(r['objectid'], []).append(r)
    img = {}
    for r in rows('published_images'):
        if r['viewtype'] == 'primary' and r['openaccess'] == '1' and r['depictstmsobjectid']: img.setdefault(r['depictstmsobjectid'], r)
    exh = {}
    for r in rows('objects_text_entries'):
        if r['texttype'] == 'exhibition_history': exh.setdefault(r['objectid'], []).append(r['text'])
    out = []; why = {}
    def no(k): why[k] = why.get(k, 0) + 1
    for o in rows('objects'):
        if o['classification'] != 'Painting': continue
        i = o['objectid']; im = img.get(i)
        if not im: no('no open image'); continue
        desc = im['assistivetext'].strip()
        if len(desc) < 120: no('thin description'); continue
        if SKIP.search(o['attribution']): no('attributed/workshop/copy'); continue
        ars = sorted(art.get(i, []), key=lambda r: int(r['displayorder'] or 0))
        if len(ars) != 1: no('multiple/no artist'); continue
        c = cons.get(ars[0]['constituentid'], {})
        dy = int(c['endyear']) if (c.get('endyear') or '').isdigit() else None
        if dy and dy > 1955: no('artist died after 1955'); continue
        if not dy and c.get('preferreddisplayname', '').lower() != 'anonymous' and not (c.get('displaydate') or '').startswith('active'): no('unknown death'); continue
        y0 = int(o['beginyear']) if o['beginyear'].lstrip('-').isdigit() else None
        y1 = int(o['endyear']) if o['endyear'].lstrip('-').isdigit() else y0
        if not y0 or y0 > 1930: no('date'); continue
        d, h, w = dims(o['dimensions'])
        slug = re.sub(r'[^a-z0-9]+', '-', o['title'].lower()).strip('-')
        out.append(dict(id='NGA' + i, src='nga', museum='National Gallery of Art', acc=o['accessionnum'], url=f'https://www.nga.gov/artworks/{i}-{slug}',
            title=o['title'], date=o['displaydate'], y0=y0, y1=y1, culture=[c.get('nationality') or ''], tech=o['medium'], dept='', tomb='', dim=d,
            dims={'unframed': {'height': h, 'width': w}} if h and w else {}, desc=desc, prov=[clean_prov(o['provenancetext'])] if o['provenancetext'] else [],
            ins=[o['inscription']] if o['inscription'] else [], exh=[re.sub(r'\s+', ' ', t) for t in exh.get(i, [])[:6]], dyk='', credit=o['creditline'],
            creators=[{'description': '%s (%s–%s)' % (c.get('forwarddisplayname', ''), c.get('beginyear') or '', c.get('endyear') or ''), 'role': 'painter',
                       'attr': o['attribution'], 'birth_year': c.get('beginyear') or None, 'death_year': c.get('endyear') or None}],
            img=im['iiifurl'] + '/full/!1800,1800/0/default.jpg', iw=int(im['width'] or 0), ih=int(im['height'] or 0), wd=o['wikidataid'], series=None, mat=[]))
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'candidates;', why)
main()

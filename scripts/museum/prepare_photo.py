"""Build data/photo_candidates.json: early 20th-century photograph records from open-access museum datasets (Cleveland CC0, Art Institute of Chicago public domain).
Usage: python3 scripts/museum/prepare_photo.py <cma data.json> <extracted artic-api-data/json/artworks dir> [out]
Keeps records with an image, an open licence flag, enough catalogue text, a maker who died before 1956 and a date from PHOTO_Y0 to PHOTO_Y1 (default 1895-1935).
Record format matches scripts/museum/prepare.py, so sel.py/add.py work on them (use PHOTO=1 sel.py)."""
import json, re, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
tag = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()
MIN = 250
Y0, Y1 = int(os.environ.get('PHOTO_Y0', 1895)), int(os.environ.get('PHOTO_Y1', 1935))  # date window; PHOTO_Y0=1830 for the whole history of photography
def ok(y0, y1, death):
    return y0 and Y0 <= y0 and (y1 or y0) <= Y1 and death and death <= 1955
def cma(path):
    out = []
    for a in json.load(open(path)):
        if a.get('share_license_status') != 'CC0' or a.get('type') != 'Photograph': continue
        im = a.get('images') or {}
        if not (im.get('web') or {}).get('url'): continue
        cs = [c for c in a.get('creators') or [] if c.get('description')]
        if not cs or not cs[0].get('death_year'): continue
        try: death = int(cs[0]['death_year'])
        except Exception: continue
        if not ok(a.get('creation_date_earliest'), a.get('creation_date_latest'), death): continue
        desc = tag(a.get('description'))
        if len(desc) < MIN: continue
        ex = a.get('exhibitions') or {}
        out.append(dict(id='CMA%d' % a['id'], src='cma', museum='Cleveland Museum of Art', acc=a['accession_number'], url=a['url'],
            title=a['title'], date=a['creation_date'], y0=a['creation_date_earliest'], y1=a['creation_date_latest'],
            culture=a['culture'], tech=a['technique'], dept=a['department'], tomb=a['tombstone'], dim=a.get('measurements'),
            dims=a.get('dimensions'), desc=desc, prov=[tag(x.get('description') if isinstance(x, dict) else x) for x in (a.get('provenance') or [])],
            ins=[tag(x.get('inscription_translation') or x.get('inscription')) for x in a.get('inscriptions') or []],
            exh=[tag(x.get('description')) for x in (ex.get('current') or []) + (ex.get('legacy') or [])][:8],
            dyk=tag(a.get('did_you_know')), credit=a.get('creditline'),
            creators=[{k: c.get(k) for k in ('description', 'role', 'birth_year', 'death_year')} for c in a.get('creators') or []],
            img=(im.get('print') or im['web'])['url'], series=a.get('series')))
    return out
def aic(d):
    out = []
    for f in glob.glob(os.path.join(d, '*.json')):
        a = json.load(open(f))
        if not a.get('is_public_domain') or not a.get('image_id') or a.get('artwork_type_title') != 'Photograph': continue
        yrs = [int(x) for x in re.findall(r'\d{4}', a.get('artist_display') or '')]
        if len(yrs) < 2: continue
        if not ok(a.get('date_start'), a.get('date_end'), yrs[-1]): continue
        desc = tag(a.get('description') or a.get('short_description'))
        if len(desc) < MIN: continue
        out.append(dict(id='AIC%d' % a['id'], src='aic', museum='Art Institute of Chicago', acc=a.get('main_reference_number'),
            url='https://www.artic.edu/artworks/%d' % a['id'], title=a['title'], date=a.get('date_display'), y0=a.get('date_start'), y1=a.get('date_end'),
            culture=[a.get('place_of_origin')], tech=a.get('medium_display'), dept=a.get('department_title'), tomb=a.get('artist_display'),
            dim=a.get('dimensions'), desc=desc, prov=[tag(a.get('provenance_text'))] if a.get('provenance_text') else [],
            ins=[tag(a.get('inscriptions'))] if a.get('inscriptions') else [], exh=[tag(a.get('exhibition_history'))] if a.get('exhibition_history') else [],
            pub=tag(a.get('publication_history')), dyk='', credit=a.get('credit_line'), creators=[{'description': a.get('artist_display')}],
            img='https://www.artic.edu/iiif/2/%s/full/1686,/0/default.jpg' % a['image_id'], series=None))
    return out
if __name__ == '__main__':
    r = cma(sys.argv[1]) + aic(sys.argv[2])
    json.dump(r, open(sys.argv[3] if len(sys.argv) > 3 else 'data/photo_candidates.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(r), 'candidates')

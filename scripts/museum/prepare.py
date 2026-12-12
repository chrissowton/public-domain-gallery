"""Build data/museum_candidates.json: non-Western painting records from open-access museum datasets.

The museum APIs and CDNs are not reachable from thread containers, but the bulk datasets are:
  Cleveland (CC0):  https://media.githubusercontent.com/media/ClevelandMuseumArt/openaccess/master/data.json
  Art Institute of Chicago (public domain flag):  https://artic-api-data.s3.amazonaws.com/artic-api-data.tar.bz2
Usage: python3 scripts/museum/prepare.py <cma data.json> <extracted artic-api-data/json/artworks dir> [out]
Only records with an image, an open licence flag and enough catalogue text are kept. Ids are CMA<id> and AIC<id>.
"""
import json, re, sys, glob, os
NW = re.compile(r'Japan|China|Chinese|Korea|India|Iran|Persia|Mughal|Ottoman|Turk|Tibet|Nepal|Thai|Burm|Myanmar|Vietnam|Cambod|Indonesia|Java|Africa|Peru|Mexic|Bolivia|Ecuador|Egypt|Syria|Iraq|Pakistan|Bhutan|Sri Lanka|Ethiop|Nigeria|Guatemala|Colombia|Brazil|Islamic|Afghan|Azerbaijan|Uzbek|Cuzco|Rajasthan|Deccan|Qing|Ming', re.I)
tag = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()

def cma(path):
    out = []
    for a in json.load(open(path)):
        if a.get('share_license_status') != 'CC0' or a.get('type') not in ('Painting', 'Manuscript'): continue
        im = a.get('images') or {}
        if not (im.get('web') or {}).get('url'): continue
        if not any(NW.search(c) for c in a.get('culture') or []): continue
        desc = tag(a.get('description'))
        if len(desc) < 300: continue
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
        if not a.get('is_public_domain') or not a.get('image_id'): continue
        if a.get('artwork_type_title') not in ('Painting', 'Scroll', 'Screen', 'Album', 'Manuscript', 'Miniature'): continue
        if not NW.search((a.get('place_of_origin') or '') + ' ' + (a.get('artist_display') or '')): continue
        desc = tag(a.get('description') or a.get('short_description'))
        if len(desc) < 300: continue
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
    json.dump(r, open(sys.argv[3] if len(sys.argv) > 3 else 'data/museum_candidates.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(r), 'candidates')

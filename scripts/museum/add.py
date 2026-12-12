"""python3 scripts/museum/add.py <ids...>  - add museum paintings (already in data/museum_selected.json, images downloaded) to app/library.json.
Period is picked from the date. Artist and dates come from the catalogue record; unknown makers become 'Unknown <nationality> artist'."""
import json, os, re, sys
from PIL import Image
lib = json.load(open('app/library.json')); have = {p['id'] for p in lib['paintings']}
ADJ = {'China': 'Chinese', 'Japan': 'Japanese', 'Korea': 'Korean', 'India': 'Indian', 'Nepal': 'Nepalese', 'Tibet': 'Tibetan', 'Iran': 'Persian', 'Persia': 'Persian',
       'Afghanistan': 'Afghan', 'Sri Lanka': 'Sri Lankan', 'Turkey': 'Ottoman', 'Egypt': 'Egyptian', 'Ethiopia': 'Ethiopian', 'Mexico': 'Mexican', 'Peru': 'Peruvian', 'Thailand': 'Thai', 'Burma': 'Burmese', 'Vietnam': 'Vietnamese', 'Indonesia': 'Indonesian'}
def period(y):
    return ('Medieval and early Renaissance' if y < 1500 else 'Renaissance' if y < 1600 else 'Baroque and Golden Age' if y < 1700 else
            'Rococo and Enlightenment' if y < 1800 else 'Romantic era' if y < 1850 else 'Impressionist era and after' if y < 1900 else 'Modern art to 1930')
def nationality(r):
    c = ' '.join(x or '' for x in r['culture'])
    for k, v in ADJ.items():
        if k in c: return v
    if 'Mughal' in c or 'Rajasthan' in c or 'Himachal' in c: return 'Indian'
    return (r['culture'][0] or '').split(',')[0] or 'Asian'
def maker(r):
    cs = [c for c in r['creators'] if c.get('description')]
    if not cs: return 'Unknown %s artist' % nationality(r), None, None
    c = cs[0]; d = c['description'].split('\n')[0]
    m = re.match(r'^(.*?)\s*\((.*)\)\s*$', d)
    name = (m.group(1) if m else d).strip()
    yrs = re.findall(r'\d{3,4}', m.group(2)) if m else []
    if not name or name.lower().startswith(('unknown', 'attributed')): name = 'Unknown %s artist' % nationality(r)
    ab = str(c.get('birth_year')) if c.get('birth_year') else (yrs[0] if len(yrs) > 1 else None)
    ad = str(c.get('death_year')) if c.get('death_year') else (yrs[-1] if len(yrs) > 1 else None)
    return name, ab, ad
def size(r):
    d = (r.get('dims') or {})
    for k in ('unframed', 'mounted', 'image', 'overall', 'framed'):
        if isinstance(d.get(k), dict) and d[k].get('height'): return round(d[k]['height'] * 100, 1), round(d[k]['width'] * 100, 1)
    return None, None
OV = json.load(open('data/museum_overrides.json')) if os.path.exists('data/museum_overrides.json') else {}  # per-id fixes to garbled catalogue fields (t, d, a, ab, ad)
n = 0
for i in sys.argv[1:]:
    r = json.load(open(f'data/museum/{i}.json'))
    if i in have: continue
    if not os.path.exists(f'library/img/{i}.jpg'): print('missing image', i); continue
    w, h = Image.open(f'library/img/{i}.jpg').size
    a, ab, ad = maker(r)
    y = ((r['y0'] or 0) + (r['y1'] or r['y0'] or 0)) // 2 if r.get('y0') else 1800
    hh, ww = size(r)
    o = {'id': i, 't': r['title'], 'a': a, 'ab': ab, 'ad': ad, 'd': r['date'], 'c': [r['museum']], 'md': [r['tech']] if r.get('tech') else None,
         'h': hh, 'w': ww, 'p': period(y), 'ar': round(w / h, 4), 'pd': r['museum'] + ' open access'}
    if r.get('dept') == 'Photography' and r.get('tech'):  # photographs: medium reads 'Photograph: <process>', movement 'Photography'
        o['md'] = ['Photograph: ' + r['tech'][0].lower() + r['tech'][1:]]; o['mv'] = ['Photography']
    o.update(OV.get(i, {}))
    lib['paintings'].append({k: v for k, v in o.items() if v not in (None, [], '')}); n += 1
lib['packs'] = []
json.dump(lib, open('app/library.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('added', n, 'total', len(lib['paintings']))

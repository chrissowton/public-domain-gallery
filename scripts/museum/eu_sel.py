"""python3 scripts/museum/eu_sel.py list [N]      - list Europeana candidates not yet in the library (best-documented first)
python3 scripts/museum/eu_sel.py get <ids...>    - write data/museum/<id>.json and download library/img/<id>.jpg + library/thumb/<id>.jpg
(images come from edmIsShownBy; set CAND=<candidates.json>)."""
import json, os, re, sys, io, time, urllib.request
from difflib import SequenceMatcher
C = json.load(open(os.environ.get('CAND', 'data/mauritshuis_candidates.json'))); lib = json.load(open('app/library.json'))['paintings']
def norm(t): return re.sub(r'[^a-z0-9]', '', re.sub(r'^(the|a|an) ', '', t.lower()))
def last(a): return re.sub(r'[^a-z]', '', (a or '').lower().split()[-1]) if a else ''
have = {p['id'] for p in lib}
def dup(c):
    if c['id'] in have or c.get('wd') in have: return True
    ca = last(c['creators'][0]['description'].split(' (')[0]); nt = norm(c['title'])
    cf = norm(c['creators'][0]['description'].split(' (')[0].split()[0]) if c['creators'][0]['description'] else ''
    for p in lib:
        pt = norm(p['t'])
        same_artist = last(p.get('a')) == ca or (cf and norm((p.get('a') or '').split()[0] if p.get('a') else '') == cf)
        if same_artist and (SequenceMatcher(None, pt, nt).ratio() > .8 or nt in pt or pt in nt and len(nt) > 6): return True
        if len(nt) > 12 and SequenceMatcher(None, pt, nt).ratio() > .92: return True   # same title under a different artist spelling
    return False
def score(c): return len(c['desc']) + 0.5 * len(c['prov'][0] if c['prov'] else '') + (400 if c['exh'] else 0)
if sys.argv[1] == 'list':
    rest = sorted((c for c in C if not dup(c)), key=score, reverse=True)
    print(len(rest), 'not in library')
    for c in rest[:int(sys.argv[2]) if len(sys.argv) > 2 else 60]:
        print(c['id'], '|', c['creators'][0]['description'].split(' (')[0], '|', c['title'][:50], '|', c['date'], '|', len(c['desc']), '|', c['acc'])
else:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    by = {c['id']: c for c in C}; os.makedirs('data/museum', exist_ok=True); os.makedirs('library/img', exist_ok=True); os.makedirs('library/thumb', exist_ok=True)
    for i in sys.argv[2:]:
        c = by.get(i)
        if not c: print('unknown', i); continue
        json.dump({k: v for k, v in c.items() if k not in ('iw', 'ih', 'wd')}, open(f'data/museum/{i}.json', 'w'), ensure_ascii=False, indent=1)
        if os.path.exists(f'library/img/{i}.jpg'): continue
        for t in range(4):
            try:
                raw = urllib.request.urlopen(urllib.request.Request(c['img'], headers={'User-Agent': 'public-domain-gallery/1.0'}), timeout=120).read(); break
            except Exception as e: print('retry', i, e); time.sleep(3 * (t + 1))
        else: print('FAILED', i); continue
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        b = im.copy(); b.thumbnail((1800, 1800), Image.LANCZOS); b.save(f'library/img/{i}.jpg', quality=82, optimize=True, progressive=True)
        t = im.copy(); t.thumbnail((360, 360), Image.LANCZOS); t.save(f'library/thumb/{i}.jpg', quality=74, optimize=True)

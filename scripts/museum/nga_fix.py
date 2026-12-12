"""python3 scripts/museum/nga_fix.py  - tidy NGA library entries after add.py: strip bracketed title parts, drop bogus life dates of
anonymous / 'Master of' / 'School' makers, and take height/width from the candidate record (overall painted size, never a single panel)."""
import json, re
lib = json.load(open('app/library.json')); C = {c['id']: c for c in json.load(open('data/nga_candidates.json'))}
for p in lib['paintings']:
    if not p['id'].startswith('NGA'): continue
    p['t'] = re.sub(r'\s*\[[^\]]*\]', '', p['t']).strip()
    a = p['a']
    if re.search(r'\d(th|st|nd|rd) Century|^(Master|Master of)|School|Circle', a):
        if re.search(r'\d(th|st|nd|rd) Century', a): p['a'] = 'Unknown ' + re.sub(r'\s*\d+(th|st|nd|rd) Century', '', a) + ' artist'
        p.pop('ab', None); p.pop('ad', None)
    d = (C.get(p['id']) or {}).get('dims', {}).get('unframed')
    if d: p['h'], p['w'] = round(d['height'] * 100, 1), round(d['width'] * 100, 1)
    else: p.pop('h', None); p.pop('w', None)
json.dump(lib, open('app/library.json', 'w'), ensure_ascii=False, separators=(',', ':'))

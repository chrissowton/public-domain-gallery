#!/usr/bin/env python3
"""Report on the Collection filter data (app/collections.json).

Usage: python3 scripts/check_collections.py [--unknown] [--new]
Resolves every painting in app/library.json exactly as app/index.html does and prints
the counts. --unknown lists paintings that end up Unknown (candidates for byId entries);
--new lists raw collection names that have no alias and are used by only one painting
(check they are real museums, not a person's name or a former owner; if not, add them
to "skip" in app/collections.json). Never guess: leave a painting Unknown if unsure.
"""
import json, sys, collections, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = json.load(open(os.path.join(R, 'app/library.json')))['paintings']
C = json.load(open(os.path.join(R, 'app/collections.json')))
A, SKIP, PRIV, UMB, BYID = C['aliases'], set(C['skip']), set(C['private']), {C['aliases'].get(x, x) for x in C['umbrella']}, C['byId']
canon = lambda x: A.get(x, x)
known = {canon(x) for p in P for x in p.get('c', []) if x not in SKIP}

def resolve(p):
    if p['id'] in BYID: return BYID[p['id']]
    cs = [canon(x) for x in p.get('c', []) if x not in SKIP]
    l = (p.get('l') or [''])[0]
    for z in (canon(l), canon(l.split(',')[0])):
        if z not in SKIP and z in known: return z
    if not cs: return 'Private collection' if any(x in PRIV for x in p.get('c', [])) else 'Unknown'
    for c in cs:
        if c not in UMB: return c
    return cs[0]

res = {p['id']: resolve(p) for p in P}
cnt = collections.Counter(res.values())
print(f"{len(P)} paintings, {len(cnt)} collections, {cnt['Unknown']} Unknown ({100*cnt['Unknown']/len(P):.1f}%)")
for k, v in cnt.most_common(15): print(f"  {v:4d}  {k}")
if '--unknown' in sys.argv:
    for p in P:
        if res[p['id']] == 'Unknown': print('UNKNOWN', p['id'], p['t'], '|', p.get('a'), '|', p.get('c'), p.get('l'))
if '--new' in sys.argv:
    raw = collections.Counter(x for p in P for x in p.get('c', []))
    for k, v in sorted(raw.items()):
        if v == 1 and k not in A and k not in SKIP: print('single-use raw name:', k)

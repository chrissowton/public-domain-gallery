"""Print a plain-text digest of each ready-made room (metadata plus the start of each work's note), as the source for writing its information board.
Usage: python3 scripts/room_digest.py GALLERY_ID [GALLERY_ID ...]   (run from the repo root)"""
import json, re, sys
lib={p['id']:p for p in json.load(open('app/library.json'))['paintings']}
notes=json.load(open('app/notes.json'))
gal=json.load(open('app/galleries.json'))
def first(t,n):
    w=(t or '').replace('\n',' ').split()
    return ' '.join(w[:n])+('…' if len(w)>n else '')
for gi in map(int,sys.argv[1:]):
    g=gal[gi]; print(f"##### GALLERY {gi}: {g['title']}")
    for ri,r in enumerate(g['rooms']):
        print(f"\n=== ROOM {gi}.{ri}: {r['name']} ({len(r['items'])} works)")
        for i in r['items']:
            p=lib.get(i)
            if not p: print(' ?',i); continue
            bits=[p.get('d'),', '.join(p.get('md') or []),', '.join((p.get('c') or [])[:0]),', '.join(p.get('mv') or []),', '.join(p.get('g') or []),'depicts: '+', '.join((p.get('dp') or [])[:5]) if p.get('dp') else '']
            print(f" - {p['t']} | {p['a']} | "+' | '.join(b for b in bits if b))
            print('     '+first((notes.get(i) or {}).get('about'),7))

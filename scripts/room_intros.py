"""Information boards for the ready-made galleries: one short text panel by each room's door.

data/room_intros.json holds the board for each room, keyed "Gallery title|Room name", with a hash of the room's work list
(so a board is only used while the room still holds the same works). galleries.py calls apply(GAL) after it builds the galleries;
the viewer already shows a room's `intro` text as a panel at the room entrance.

  python3 scripts/room_intros.py check     # report missing, stale, wrong-length or flagged boards (run from the repo root)
  python3 scripts/room_intros.py apply     # write the boards into app/galleries.json

Boards are written from the works actually in each room (their metadata and notes), never from the room title. Anything that needs a
human look (a room name that does not fit its works) is listed in docs/room_intros_review.md, not in the visible text."""
import json, re, sys, hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'data', 'room_intros.json')
MIN_W, MAX_W = 75, 105
BANNED = re.compile(r'\b(flagged|flag|review|reviewed|unfortunately|however|appears to|may not|does not fit|mismatch|this room explores|this room brings together|title|named)\b', re.I)

def key(g, r): return f"{g['title']}|{r['name']}"
def sig(r): return hashlib.sha1(','.join(r['items']).encode()).hexdigest()[:10]

def load():
    return json.load(open(DATA, encoding='utf-8')) if os.path.exists(DATA) else {}

def apply(GAL, quiet=False):
    """Attach each room's board as r['intro'] (the field the viewer reads). Returns the rooms that were left without one."""
    B = load(); gone = []
    for g in GAL:
        for r in g['rooms']:
            b = B.get(key(g, r))
            if b and b['items'] == sig(r): r['intro'] = b['text']
            else:
                r.pop('intro', None); gone.append(key(g, r))
    if gone and not quiet: print('rooms without a current board:', *gone, sep='\n  ')
    return gone

def check():
    GAL = json.load(open(os.path.join(ROOT, 'app', 'galleries.json'), encoding='utf-8')); B = load(); bad = 0
    for g in GAL:
        for r in g['rooms']:
            k = key(g, r); b = B.get(k)
            if not b: print('MISSING', k); bad += 1; continue
            if b['items'] != sig(r): print('STALE  ', k, '(the works in this room changed; rewrite its board)'); bad += 1
            n = len(b['text'].split())
            if not MIN_W <= n <= MAX_W: print(f'LENGTH {n}', k); bad += 1
            m = BANNED.search(b['text'])
            if m: print('WORD   ', repr(m.group(0)), k); bad += 1
    extra = set(B) - {key(g, r) for g in GAL for r in g['rooms']}
    for k in sorted(extra): print('UNUSED ', k); bad += 1
    print('boards:', len(B), 'problems:', bad); return bad

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check': sys.exit(1 if check() else 0)
    if cmd == 'apply':
        p = os.path.join(ROOT, 'app', 'galleries.json'); GAL = json.load(open(p, encoding='utf-8'))
        apply(GAL); json.dump(GAL, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

"""Attach the information board text in data/room_boards.json to the rooms in app/galleries.json.

Each room board is shown on a wall of that room in the 3D visit (the room's `intro`).
A board is written for the works that hang in the room when it was written, so it is only
applied while at least 70% of the room's current works are among them; otherwise the room is
reported as stale and left without a board rather than showing text about other pictures.

    python3 scripts/room_boards.py          apply, then report stale or missing boards
    python3 scripts/room_boards.py --check  report only; exit 1 if any room lacks a current board

Run it after scripts/galleries.py (galleries.py runs it for you).

On release, scripts/room_intros.py runs first inside galleries.py and gives a room its board from
data/room_intros.json when the room holds exactly the works that board was written for. This script
then fills only the rooms that are still without a board, so an exact-match board is never replaced.
"""
import json, sys
GAL, BOARDS = 'app/galleries.json', 'data/room_boards.json'
MIN_SHARE = 0.7

def apply(write=True):
    gal = json.load(open(GAL))
    boards = json.load(open(BOARDS))
    bad = []
    for g in gal:
        for r in g['rooms']:
            k = g['title'] + '|' + r['name']
            b = boards.get(k)
            items = r['items']
            if r.get('intro') and not (b and r['intro'] == b['text']):
                continue  # already has an exact-match board from scripts/room_intros.py
            if b and items and sum(i in set(b['ids']) for i in items) / len(items) >= MIN_SHARE:
                r['intro'] = b['text']
            else:
                r.pop('intro', None)
                bad.append((k, 'no board' if not b else 'stale: works changed'))
    if write:
        json.dump(gal, open(GAL, 'w'), ensure_ascii=False, separators=(',', ':'))
    return bad

if __name__ == '__main__':
    check = '--check' in sys.argv
    bad = apply(write=not check)
    for k, why in bad:
        print('board needed:' if not check else 'missing:', k, '-', why)
    if not bad:
        print('all preset rooms have a current board')
    sys.exit(1 if check and bad else 0)

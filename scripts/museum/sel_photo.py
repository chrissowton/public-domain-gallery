"""python3 scripts/museum/sel_photo.py <ids...> - like sel.py, but reads data/photo_candidates.json (made by prepare_photo.py)."""
import json, sys, os
C = {c['id']: c for c in json.load(open('data/photo_candidates.json'))}
sel = json.load(open('data/museum_selected.json')) if os.path.exists('data/museum_selected.json') else []
have = {s['id'] for s in sel}
os.makedirs('data/museum', exist_ok=True)
for i in sys.argv[1:]:
    if i not in C: print('unknown', i); continue
    json.dump(C[i], open(f'data/museum/{i}.json', 'w'), ensure_ascii=False, indent=1)
    if i not in have: sel.append({'id': i, 'url': C[i]['img']})
json.dump(sel, open('data/museum_selected.json', 'w'), indent=1, ensure_ascii=False)

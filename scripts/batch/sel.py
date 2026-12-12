import json,sys
C={c['id']:c for c in json.load(open('data/more_candidates.json'))}
sel=json.load(open('data/more_selected.json'));have={s['id'] for s in sel}
for i in sys.argv[1:]:
    if i not in have: sel.append({"id":i,"image":C[i]['image']})
json.dump(sel,open('data/more_selected.json','w'),indent=1,ensure_ascii=False)

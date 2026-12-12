import sys,json;sys.path.insert(0,'src/tools')
from sheet import sheet
n=json.load(open('app/notes.json'))
ids=sys.argv[2:]
sheet(ids,sys.argv[1],{i:[dict(x=s['x'],y=s['y'],r=s['r'],t=s['t'],d=s['d']) for s in n[i]['spots']] for i in ids})

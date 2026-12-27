import json,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
n={}
LIBP={p['id']:p for p in json.load(open(ROOT+'/app/library.json'))['paintings']}
D={}
INFO_OK=False  # set True for thin-source info-box works: no hotspots, a short about text only
MAPS_OK=False  # set True in a maps batch (0 to 3 hotspots)
ALT={}  # id -> [[title,url],...] for paintings without a Wikipedia title (wk)
def W(i,*x):
    if i in ALT: return ALT[i]
    t=LIBP[i]['wk'];return [["Wikipedia: "+t,"https://en.wikipedia.org/wiki/"+t.replace(" ","_")]]+list(x)
def add(i,about,spots,src=None):
    if not (0<=len(spots)<=3 if (MAPS_OK or (INFO_OK and not spots)) else 2<=len(spots)<=3): raise SystemExit(f'{i}: use 2 or 3 hotspots, only ones that add information, not {len(spots)}')
    D[i]=dict(src=src or W(i),about=about.replace("\n\n","\n"),spots=spots)
def build(name):
    out=["N={}","def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)",""]
    for k,v in D.items():
        sps=[f"sp({x},{y},{r},{json.dumps(t)},{json.dumps(d)})" for x,y,r,t,d in v['spots']]
        out.append(f"N[{k!r}]=dict(src={json.dumps(v['src'])},about={json.dumps(v['about'])},spots=[\n"+",\n".join(sps)+"])\n")
    open(f'{ROOT}/src/notes/{name}.py','w').write("\n".join(out))

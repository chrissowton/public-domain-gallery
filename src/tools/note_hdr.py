import json
n={}
LIBP={p['id']:p for p in json.load(open('/home/claude/public-domain-gallery/app/library.json'))['paintings']}
D={}
def W(i,*x):
    t=LIBP[i]['wk'];return [["Wikipedia: "+t,"https://en.wikipedia.org/wiki/"+t.replace(" ","_")]]+list(x)
def add(i,about,spots,src=None):
    D[i]=dict(src=src or W(i),about=about,spots=spots)
def build(name):
    out=["N={}","def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)",""]
    for k,v in D.items():
        sps=[f"sp({x},{y},{r},{json.dumps(t)},{json.dumps(d)})" for x,y,r,t,d in v['spots']]
        out.append(f"N[{k!r}]=dict(src={json.dumps(v['src'])},about={json.dumps(v['about'])},spots=[\n"+",\n".join(sps)+"])\n")
    open(f'/home/claude/public-domain-gallery/src/notes/{name}.py','w').write("\n".join(out))

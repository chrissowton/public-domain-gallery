"""usage: python3 src/tools/patch.py <batch> <patchfile>
The patchfile defines P = {id: ...}. Per painting give either a list with one entry per existing spot, or a sparse dict {index: entry}.
Entry: None = keep; "DEL" = delete the spot; "new text" = replace the description; ("New title","new text") = replace both.
Rewrites src/notes/<batch>.py (same sp(...) format). Then run src/tools/merge.py <batch> and fix any flags. Positions (x,y,r) are never changed."""
import sys,json,importlib.util
R='/home/claude/public-domain-gallery/'
f=sys.argv[1]; exec(open(sys.argv[2]).read())   # defines P
s=importlib.util.spec_from_file_location(f,R+'src/notes/'+f+'.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for k,ents in P.items():
    v=m.N[k]
    if isinstance(ents,dict):
        ents=[ents.get(i) for i in range(len(v['spots']))]
    assert len(ents)==len(v['spots']),(k,len(ents),len(v['spots']))
    new=[]
    for sp,e in zip(v['spots'],ents):
        if e is None: new.append(sp); continue
        if e=="DEL": continue
        t,d=(e if isinstance(e,tuple) else (sp['t'],e))
        new.append(dict(x=sp['x'],y=sp['y'],r=sp['r'],t=t,d=d))
    v['spots']=new
out=["N={}","def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)",""]
for k,v in m.N.items():
    sps=[f"sp({s['x']},{s['y']},{s['r']},{json.dumps(s['t'])},{json.dumps(s['d'])})" for s in v['spots']]
    out.append(f"N[{k!r}]=dict(src={json.dumps(v['src'])},about={json.dumps(v['about'])},spots=[\n"+",\n".join(sps)+"])\n")
open(R+'src/notes/'+f+'.py','w').write("\n".join(out))

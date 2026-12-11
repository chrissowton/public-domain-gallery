"""usage: python3 src/tools/retitle.py <batch> <titlefile>
The titlefile defines T = {id: {spot_index: "New title"}}. Changes titles only; descriptions and positions stay. Rewrites src/notes/<batch>.py."""
import sys,json,importlib.util
R='/home/claude/public-domain-gallery/'
f=sys.argv[1]; exec(open(sys.argv[2]).read())  # T: id -> {idx:title}
s=importlib.util.spec_from_file_location(f,R+'src/notes/'+f+'.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for k,t in T.items():
    for i,nt in t.items(): m.N[k]['spots'][i]['t']=nt
out=["N={}","def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)",""]
for k,v in m.N.items():
    sps=[f"sp({s['x']},{s['y']},{s['r']},{json.dumps(s['t'])},{json.dumps(s['d'])})" for s in v['spots']]
    out.append(f"N[{k!r}]=dict(src={json.dumps(v['src'])},about={json.dumps(v['about'])},spots=[\n"+",\n".join(sps)+"])\n")
open(R+'src/notes/'+f+'.py','w').write("\n".join(out))

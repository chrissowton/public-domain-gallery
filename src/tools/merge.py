"""usage: python3 src/tools/merge.py b4a b4b ... [--publish-msg 'text']
Loads src/notes/<name>.py (N dict), validates, merges into app/notes.json (compact), prints flags."""
import sys,json,importlib.util,urllib.parse
import os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
def load(f):
    s=importlib.util.spec_from_file_location(f,R+'src/notes/'+f+'.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
lib={p['id']:p for p in json.load(open(R+'app/library.json'))['paintings']}
n=json.load(open(R+'app/notes.json'))
for f in sys.argv[1:]:
    for k,v in load(f).N.items():
        wk=lib[k].get('wk')
        w=len(v['about'].split());ds=[len(s['d'].split()) for s in v['spots']]
        ps=len(v['about'].split('\n'))
        if not((50<=w<=128 or (not ds and w>=40)) and ps in(1,2) and (len(ds)==0 or 2<=len(ds)<=12) and min(ds,default=99)>=10 and max(ds,default=0)<=48): print('flag',k,w,ps,ds)  # a warning: a spot under 18 words may stand if there is little to say
        e={'about':v['about'],'spots':v['spots']}
        if v.get('src'): e['src']=v['src']
        elif wk: e['src']=[['Wikipedia: '+wk,'https://en.wikipedia.org/wiki/'+urllib.parse.quote(wk.replace(' ','_'),safe="_(),'.-")]]
        n[k]=e
open(R+'app/notes.json','w').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
print(len(n))

"""Build app/presets.json: extra ready-made galleries chosen from app/tags.json. Run after adding paintings."""
import json
lib={p['id']:p for p in json.load(open('app/library.json'))['paintings']}
tags=json.load(open('app/tags.json'))
notes=json.load(open('app/notes.json'))
def pick(n,mv=None,kw=None,art=None,y0=-9999,y1=9999,anykw=False,skip=()):
    out=[]
    for i,p in lib.items():
        t=tags.get(i)
        if not t or i in skip or not p.get('md',1) and False: continue
        if mv and not set(mv)&set(t['m']): continue
        if kw and not (set(kw)&set(t['k'])): continue
        if art and art not in p['a']: continue
        if not(y0<=t['y']<=y1): continue
        out.append(((100 if p.get('wk') else 0)+(p.get('w') or 0)/100,i))
    out.sort(reverse=True)
    return [i for _,i in out[:n]]
used=set()
def room(name,c,**k):
    ids=pick(k.pop('n',8),skip=used,**k);used.update(ids);return {"name":name,"c":c,"items":ids}
def S(title,style,*rooms):
    global used
    used=set();return {"title":title,"style":style,"rooms":[room(*r[:2],**r[2]) for r in rooms]}
P=[
 S("Impressionist Summer","ng",("Gardens and flowers",3,dict(mv=["Impressionism"],kw=["garden","flowers","roses"])),("By the water",1,dict(mv=["Impressionism"],kw=["boat","Seine","beach","harbour","river"])),("Paris at leisure",0,dict(mv=["Impressionism"],kw=["café","street","umbrella","theatre","dance","dancer"]))),
 S("Faces and Portraits","frick",("Self-portraits",4,dict(kw=["self-portrait"])),("Portraits",0,dict(kw=["portrait"],y1=1700)),("Portraits from 1700",2,dict(kw=["portrait"],y0=1701))),
 S("Seas, Rivers and Skies","louvre",("The open sea",1,dict(kw=["sea","beach","harbour"])),("Rivers and bridges",3,dict(kw=["river","Seine","bridge","lake"])),("Clouds and sunsets",0,dict(kw=["clouds","sunset","night"]))),
 S("Seasons","ng",("Spring and summer",3,dict(kw=["spring","summer","orchard","wheat"])),("Autumn",0,dict(kw=["autumn"])),("Winter",1,dict(kw=["winter","snow"]))),
 S("Still Life and Interiors","frick",("Still life",0,dict(kw=["still life","vase","fruit","bottle"])),("Rooms and windows",2,dict(kw=["interior","window","mirror"]))),
 S("Myth, Faith and Allegory","louvre",("Sacred pictures",0,dict(kw=["religion"],y1=1700)),("Myth",1,dict(kw=["myth"])),("Allegory and history",4,dict(kw=["allegory","history"]))),
 S("Beyond the Mainstream","ng",("Symbolists",4,dict(mv=["Symbolism"])),("Expressionists and Fauves",1,dict(mv=["Expressionism","Fauvism"])),("Cubists and abstraction",0,dict(mv=["Cubism","Futurism","Suprematism","De Stijl","Abstract art","Neoplasticism"]))),
 S("Japan and Beyond","ng",("Japan",0,dict(kw=["Japan"])),("Orientalists and non-Western art",3,dict(mv=["Orientalism","Non-Western art"]))),
]
P=[s for s in P if sum(len(r['items']) for r in s['rooms'])>=6]
for s in P: s['rooms']=[r for r in s['rooms'] if r['items']]
json.dump(P,open('app/presets.json','w'),ensure_ascii=False,separators=(',',':'))
for s in P:print(s['title'],[(r['name'],len(r['items'])) for r in s['rooms']])

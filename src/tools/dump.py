"""usage: python3 src/tools/dump.py <batch> [wiki_chars] [id,id]
Prints, per painting in src/notes/<batch>.py: about text, each spot as [i]*Title :: description, and the first wiki_chars of data/wiki/<id>.txt (or the src titles).
A * marks a spot whose text ends with the old stock sentence \"It sits ...\" (stripped in the display). Used for reviewing/rewriting hotspots."""
import sys,re,json,importlib.util,os
R='/home/claude/public-domain-gallery/'
f=sys.argv[1]; wmax=int(sys.argv[2]) if len(sys.argv)>2 else 2500
only=sys.argv[3].split(',') if len(sys.argv)>3 else None
s=importlib.util.spec_from_file_location(f,R+'src/notes/'+f+'.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
lib={p['id']:p for p in json.load(open(R+'app/library.json'))['paintings']}
fill=re.compile(r"\s*It sits [^.]*\.\s*$")
for k,v in m.N.items():
    if only and k not in only: continue
    p=lib[k]
    print('=====',k,p.get('t'),'|',p.get('a'),'|',p.get('d'))
    print('ABOUT:',v['about'].replace('\n',' // '))
    for i,sp in enumerate(v['spots']):
        d=fill.sub('',sp['d']); mark='*' if fill.search(sp['d']) else ' '
        print(f" [{i}]{mark}{sp['t']} :: {d}")
    w=R+'data/wiki/'+k+'.txt'
    if os.path.exists(w):
        t=open(w).read(); print('WIKI:',re.sub(r'\s+',' ',t)[:wmax])
    else: print('WIKI: none; src=',[x[0] for x in v.get('src',[])])

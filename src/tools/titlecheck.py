"""usage: python3 src/tools/titlecheck.py <batch> [<batch> ...]
Heuristic: lists spots whose description shares no word stem with its title. Many hits are fine; look for titles that no longer describe the text."""
import sys,re,importlib.util
R='/home/claude/public-domain-gallery/'
for f in sys.argv[1:]:
    s=importlib.util.spec_from_file_location(f,R+'src/notes/'+f+'.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for k,v in m.N.items():
        for i,sp in enumerate(v['spots']):
            ws=[w for w in re.findall(r'[a-zA-ZÀ-ſ]{3,}',sp['t'].lower())]
            stem=lambda w:w[:4]
            d=sp['d'].lower()
            if not any(stem(w) in d for w in ws):
                print(f,k,i,'|',sp['t'],'|',sp['d'][:110])

import re,sys,json,os
def sents(i):
    p=f'/home/claude/public-domain-gallery/data/wiki/{i}.txt'
    if not os.path.exists(p): return None
    return re.split(r'(?<=[.!?])\s+',open(p).read().replace('\n',' '))
def g(i,*pats):
    S=sents(i)
    if S is None: print(f"[{i}] NO ARTICLE");return
    for pat in pats:
        hits=[s for s in S if re.search(pat,s,re.I)][:2]
        print(f"[{i}] /{pat}/ -> "+(" || ".join(h[:230] for h in hits) if hits else "NOT FOUND"))

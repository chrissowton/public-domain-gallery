import re,sys,json
KW=re.compile(r"symbol|represent|interpret|meaning|allegor|technique|glaze|underdraw|x-ray|infrared|pentiment|perspective|commission|stolen|theft|restor|influen|inspired|hidden|reflect|signature|inscri|contrast|light|shadow|chiaroscuro|revolution|controvers|scandal|critic|famous|copy|copies|legend|identity|model|posed|depict|scene|story|vanitas|iconograph|meaning",re.I)
def ext(q,limit=430):
    t=open(f'/home/claude/public-domain-gallery/data/wiki/{q}.txt').read()
    t=re.sub(r'== (References|See also|External links|Notes|Sources|Further reading|Bibliography|Citations) ==.*','',t,flags=re.S)
    parts=re.split(r'\n?== ?([^=]+?) ?==\n?',t)
    lead=parts[0];out=[' '.join(lead.split()[:150])];n=len(out[0].split())
    paras=[]
    for i in range(1,len(parts)-1,2):
        for p in re.split(r'\n+',parts[i+1]):
            p=p.strip()
            if len(p.split())<15:continue
            paras.append((len(KW.findall(p))/ (len(p.split())**.5),parts[i].strip(),p))
    paras.sort(key=lambda x:-x[0])
    for sc,h,p in paras:
        if n>=limit:break
        w=p.split();take=' '.join(w[:min(len(w),limit-n,140)])
        out.append(f'[{h}] {take}');n+=len(take.split())
    return '\n'.join(out)
for q in sys.argv[1:]:
    print('=====',q);print(ext(q))

"""Four large ready-made galleries (about 100 works, 8 rooms each).
Called from scripts/galleries.py (add(GAL, lib, tags, notes)); also runs standalone to rebuild app/galleries.json's large galleries.
Selection is rule-based from library.json / tags.json / notes.json: per-artist and per-collection caps keep each gallery varied."""
import re, json
SKIP = {  # works the quality reports (reports/*.md) flag as unresolved or unreliable
 "CMA124165","CMA124167","NGA46615","NGA1217","NGA52215","NGA22","NGA177033","Q130564700","Q1000128"}
def region(p):
    a=p['a']; md=' '.join(p.get('md') or []).lower(); cs=' '.join(p.get('c') or [])
    if 'Japan' in a or 'Utagawa' in a or 'Hokusai' in a or 'Utamaro' in a or 'Kano' in a: return 'japan'
    for k,r in (('Chinese','china'),('Indian','india'),('Nepalese','india'),('Tibetan','tibet'),('Sri Lankan','india'),('Persian','persia'),('Ottoman','persia'),('Syri','persia'),('Iraqi','persia'),('Afghan','persia'),('Korean','korea'),('Ethiopian','africa'),('Egypt','africa'),('Makurian','africa'),('North African','africa'),('Teotihuacan','americas')):
        if k in a: return r
    if re.search(r'woodblock|nishiki|hanging scroll|byobu|ink and color on silk|ink and gold',md): return 'asia'
    return 'west'
def medium(p):
    m=' '.join(p.get('md') or []).lower()
    if re.search(r'woodblock|nishiki|oban',m): return 'woodblock'
    if re.search(r'hanging scroll|on silk|ink on paper|handscroll|album leaf|ink and color',m): return 'ink'
    if re.search(r'gum tempera|opaque watercolor|gouache|ink, opaque',m): return 'miniature'
    if re.search(r'fresco|mural',m): return 'fresco'
    if re.search(r'engraving|etching|lithograph|mezzotint|aquatint',m): return 'print'
    if re.search(r'watercolou?r|pastel|chalk|drawing|crayon|graphite|pen and',m): return 'works on paper'
    if re.search(r'tempera|gold ground|gilt',m): return 'tempera'
    if re.search(r'copper',m): return 'copper'
    if re.search(r'oil.*(panel|wood|oak|poplar)|(oak|poplar|wood) panel|^panel',m): return 'oil panel'
    if re.search(r'oil|canvas',m): return 'oil canvas'
    if re.search(r'board|cardboard|millboard|paper',m): return 'oil board'
    return 'other'
def build(lib,tags,notes):
    def ok(p):
        i=p['id']
        if i in SKIP or p.get('cut') or p['p'] in('Sculpture',) or 'Photography' in tags[i]['m']: return False
        if not (0.45<=(p.get('ar') or 1)<=2.3): return False
        n=notes.get(i) or {}
        return len(n.get('spots') or [])>=4 and len((n.get('about') or '').split())>=60
    P=[p for p in lib.values() if ok(p)]
    def score(p):
        n=notes[p['id']]; s=0
        if p.get('wk'): s+=100
        if not p['a'].startswith('Unknown'): s+=20
        s+=min(len(n['spots']),7)*2
        s+=min((p.get('w') or 0)/50,10)
        if re.search(r'Attributed|After |Follower|Studio|School of|Circle of',p['a']+p['t']): s-=30
        return -s
    P.sort(key=lambda p:(score(p),p['id']))
    used=set();AC={}
    UNK=[3]
    def pick(n,pred,per_artist=2,cap_col=None,per_region=None,prefer=None,uniq_title=True):
        out=[];ac=AC;cc={};rc={};tt=set()
        pool=[p for p in P if p['id'] not in used and pred(p)]
        if prefer: pool.sort(key=lambda p:(not prefer(p),))  # stable
        for p in pool:
            if len(out)>=n: break
            a=p['a']; lim=per_artist+(UNK[0] if a.startswith('Unknown') else 0)
            if ac.get(a,0)>=lim: continue
            c=(p.get('c') or ['?'])[0]
            if cap_col and cc.get(c,0)>=cap_col: continue
            r=region(p)
            if per_region and rc.get(r,0)>=per_region: continue
            k=re.sub(r'\W+','',p['t'].lower())[:30]
            if uniq_title and k in tt: continue
            tt.add(k);ac[a]=ac.get(a,0)+1;cc[c]=cc.get(c,0)+1;rc[r]=rc.get(r,0)+1;out.append(p)
        for p in out: used.add(p['id'])
        out.sort(key=lambda p:tags[p['id']]['y'])
        return [p['id'] for p in out]
    Y=lambda p:tags[p['id']]['y']
    G=[]
    def newg(unk=3):
        used.clear();AC.clear();UNK[0]=unk
    def gal(title,cat,strap,blurb,accent,style,hang,rooms):
        R=[{"name":n,"c":c,"items":ids} for n,c,ids in rooms]
        G.append({"title":title,"cat":cat,"strap":strap,"blurb":blurb,"accent":accent,"style":style,"hang":hang,"rooms":R})
    # 1. Atlas: global chronology
    newg()
    eras=[("Gold, ink and pigment, before 1400",0,None,1399,13),("The fifteenth century",1,1400,1499,12),("The sixteenth century",2,1500,1599,12),("The seventeenth century",3,1600,1699,13),("The eighteenth century",4,1700,1799,12),("Revolutions, 1800 to 1849",1,1800,1849,13),("Modern life, 1850 to 1889",2,1850,1889,13),("Colour and form, 1890 to 1930",0,1890,1950,12)]
    rooms=[]
    for name,c,y0,y1,n in eras:
        inrange=lambda p,y0=y0,y1=y1:(y0 is None or Y(p)>=y0) and Y(p)<=y1
        non=pick(3 if y1<1850 else 2,lambda p:inrange(p) and region(p)!='west',per_artist=2)
        west=pick(n-len(non),inrange,per_artist=2,cap_col=5)
        rooms.append((name,c,sorted(non+west,key=lambda i:tags[i]['y'])))
    gal("The Atlas Collection","Grand collections","Eight centuries and four continents in 100 paintings","One room for each great change of direction, from medieval gold-ground panels, Persian and Indian miniatures and Chinese scrolls to Dutch interiors, Japanese prints, Impressionist gardens and the first abstract canvases, with no artist hung twice in a room.","#6b4a2b","louvre","centre",rooms)
    # 2. East and West
    newg(30)
    J=lambda p:region(p)=='japan'
    rooms=[("Japan: the floating world",1,pick(13,lambda p:J(p) and medium(p)=='woodblock',per_artist=2)),
     ("Japan: scrolls, screens and brush",2,pick(12,lambda p:region(p) in('japan','asia') and medium(p)!='woodblock',per_artist=2)),
     ("China: silk, ink and the literati",3,pick(12,lambda p:region(p)=='china',per_artist=2)),
     ("India: the Mughal and Deccan courts",0,pick(13,lambda p:region(p)=='india' and Y(p)>=1550 and Y(p)<1720,per_artist=2)),
     ("India: Rajput and Pahari painting",4,pick(12,lambda p:region(p)=='india',per_artist=2)),
     ("Persia and the Islamic world",1,pick(12,lambda p:region(p)=='persia',per_artist=2)),
     ("Korea, the Himalayas and Africa",2,pick(13,lambda p:region(p) in('korea','tibet','africa','americas'),per_artist=2)),
     ("The West looks East",3,pick(13,lambda p:region(p)=='west' and ('Orientalism' in tags[p['id']]['m'] or 'Japan' in tags[p['id']]['k'] or p['a'] in('James McNeill Whistler','Vincent van Gogh','Claude Monet','Mary Cassatt','Jean-Léon Gérôme','Eugène Delacroix','Jean-Étienne Liotard') or 'Orientalism' in (p.get('mv') or [])),per_artist=3))]
    gal("East and West","Periods and movements","Japan, China, India, Persia and the artists who looked East","Two thirds of this gallery is Asian and Islamic art: colour woodblock prints, ink landscapes, imperial Mughal miniatures, Rajput courts and Persian manuscripts. The last room shows how Whistler, Van Gogh, Monet and the Orientalists borrowed from them.","#a8322a","eclectic","centre",rooms)
    # 3. Materials
    newg(4)
    M=lambda *ks:(lambda p:medium(p) in ks and region(p)=='west')
    rooms=[("Gold leaf and egg tempera",0,pick(12,lambda p:medium(p)=='tempera' and Y(p)<1550,per_artist=2)),
     ("Oil on wood panel",1,pick(13,lambda p:medium(p)=='oil panel',per_artist=2,cap_col=5)),
     ("Oil on copper",2,pick(12,lambda p:medium(p)=='copper',per_artist=2)),
     ("Oil on canvas",3,pick(13,lambda p:medium(p)=='oil canvas' and Y(p)>=1600,per_artist=2,cap_col=4)),
     ("Watercolour, pastel and gouache",4,pick(12,lambda p:medium(p)=='works on paper',per_artist=2,cap_col=4)),
     ("Engraving and print",1,pick(13,lambda p:medium(p)=='print',per_artist=2)),
     ("Ink and colour on silk",2,pick(12,lambda p:medium(p)=='ink',per_artist=3)),
     ("Gum tempera, gold and colour on paper",3,None)]
    nw=pick(8,lambda p:medium(p)=='miniature' and region(p)!='west',per_artist=2)
    rooms[-1]=(rooms[-1][0],3,sorted(nw+pick(5,lambda p:medium(p)=='miniature',per_artist=2),key=lambda i:tags[i]['y']))
    gal("Paint, Ink and Gold","Themes","A gallery of materials","Rooms are arranged by what the picture is made of: egg tempera on gold, oil on oak, copper and canvas, pastel and watercolour, engraved lines, brush on silk and pigment on handmade paper, so you can see how each material shapes what an artist can do.","#8a6a2a","frick","classic",rooms)
    # 4. Themes across everything
    newg(3)
    T=lambda *ks,mv=(),g=():(lambda p:bool(set(ks)&set(tags[p['id']]['k'])) or bool(set(mv)&set(tags[p['id']]['m'])) or bool(set(g)&set(p.get('g') or [])))
    rooms=[("Faith and devotion",0,pick(13,T('religion',g=('religious art',)),per_artist=2,cap_col=4,per_region=5)),
     ("Gods, myths and allegories",1,pick(12,T('myth','allegory',g=('mythological painting','allegory')),per_artist=2,cap_col=4)),
     ("Faces and portraits",2,pick(13,T('portrait','self-portrait',g=('portrait','self-portrait')),per_artist=2,cap_col=4,per_region=6)),
     ("Love, family and home",3,pick(12,T('family','couple','interior',g=('genre art','family portrait','double portrait')),per_artist=2,cap_col=4)),
     ("Work, markets and streets",4,pick(13,T('peasant','worker','street','village','market',g=('cityscape','Veduta')),per_artist=2,cap_col=4)),
     ("Gardens, fields and forests",1,pick(12,T('garden','field','forest','tree','orchard',g=('landscape painting',)),per_artist=2,cap_col=4)),
     ("Mountains, rivers and the sea",2,pick(13,T('mountain','river','sea','boat','lake','snow',g=('marine art',)),per_artist=2,cap_col=4)),
     ("Animals, flowers and still life",3,pick(12,T('bird','horse','dog','flowers','fruit','still life',g=('still life','animal art','botanical illustration')),per_artist=2,cap_col=4))]
    gal("The Human Comedy","Themes","Faith, love, work and weather across every period","Eight everyday subjects, each seen through many centuries and cultures: a Madonna beside a Mughal prince, a Dutch kitchen beside an Edo street, a storm at sea beside a Himalayan peak. One theme to a room, no artist twice in a room.","#3f6a7a","contemporary","centre",rooms)
    return G
def add(GAL,lib,tags,notes):
    GAL.extend(build(lib,tags,notes))
if __name__=="__main__":
    import sys
    r=sys.argv[1] if len(sys.argv)>1 else '.'
    lib={p['id']:p for p in json.load(open(r+'/app/library.json'))['paintings']}
    tags=json.load(open(r+'/app/tags.json'));notes=json.load(open(r+'/app/notes.json'))
    for g in build(lib,tags,notes):
        ids=[i for x in g['rooms'] for i in x['items']]
        print(g['title'],[len(x['items']) for x in g['rooms']],len(ids),len(set(ids)))
        for x in g['rooms']:
            from collections import Counter
            print('  ',x['name'],Counter(region(lib[i]) for i in x['items']).most_common(3),sorted({lib[i]['a'] for i in x['items']})[:4])

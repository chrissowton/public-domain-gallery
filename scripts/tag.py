"""Build app/tags.json: per-painting {"y": year, "m": [movements], "k": [keywords]}.
Run after adding paintings: python3 scripts/tag.py (needs app/library.json and app/notes.json)."""
import json,re,sys,collections
sys.path.insert(0,'scripts')
import tagdata as T
L=json.load(open('app/library.json'))['paintings']
N=json.load(open('app/notes.json'))
ORDER=["Medieval and Gothic","Renaissance","Mannerism","Baroque","Ukiyo-e","Rococo","Neoclassicism","Romanticism","Pre-Raphaelite Brotherhood","Realism","Academic art","Orientalism","Barbizon School","Aesthetic Movement","Arts and Crafts Movement","Impressionism","Symbolism","Neo-Impressionism","Pointillism","Post-Impressionism","Nabis","Art Nouveau","Naïve art","Fauvism","Expressionism","Cubism","Futurism","Vorticism","Suprematism","Constructivism","Dadaism","De Stijl","Neoplasticism","Bauhaus","Art Deco","Modernism","Abstract art","Harlem Renaissance","New Objectivity","Regionalism","Surrealism","Social Realism","Abstract Expressionism","Botanical illustration","Photography","Classical antiquity","Non-Western art"]
def year(p):
    d=str(p.get('d') or '')
    if 'BC' in d:
        m=re.findall(r'\d+',d); return -int(m[0]) if m else None
    m=re.search(r'(\d{4})',d)
    if m:
        y=int(m.group(1))
        m2=re.search(r'\d{4}\s*[–-]\s*(\d{4})',d)
        if m2: y=(y+int(m2.group(1)))//2
        return y
    m=re.search(r'(\d{1,2})(?:st|nd|rd|th) century',d)
    if m: return (int(m.group(1))-1)*100+50
    # years before 1000 and uncertain last digits, e.g. "c. 715-720", "960–85", "700s", "165(1)?", "383 AH/993 CE"
    m=re.search(r'(\d{3})\s*[\(\[]',d)
    if m: return int(m.group(1))*10
    m=re.search(r'/\s*(\d{1,3})\s*CE',d)
    if m: return int(m.group(1))
    m=re.search(r'(\d{1,3})(s?)(?:\s*[–-]\s*(\d{1,3})(?!\d))?',d)
    if m:
        y=int(m.group(1))
        if m.group(2): return y+(50 if y%100==0 else 5)
        if m.group(3) and int(m.group(3))>y: y=(y+int(m.group(3)))//2
        return y
    return None
def fallback_year(p):
    try:
        b=int(re.search(r'\d{4}',p['ab']).group(0)); e=int(re.search(r'\d{4}',p['ad']).group(0)); return min(b+30,(b+e)//2+10)
    except Exception: return 1800
def movements(p,y):
    a=p['a']
    if 'Photography' in (p.get('mv') or []): return ['Photography']
    if a in T.SOLO: return T.SOLO[a](y)
    if a in T.PRIMARY: return T.PRIMARY[a]
    for g,l in T.G.items():
        if a in l: return [g]
    return []
# keyword vocabulary: name -> regex
KW={
"river":r"rivers?|riverbank","sea":r"sea|seascape|ocean|coast","beach":r"beach|shore","boat":r"boats?|skiffs?|canoes?|ships?|sail\w*|paddl\w+|rowing","harbour":r"harbou?rs?|port","bridge":r"bridges?","mountain":r"mountains?|alps|hills?","field":r"fields?|meadows?|pasture","wheat":r"wheat|haystacks?|harvest|sheaves","orchard":r"orchards?|blossom\w*","tree":r"trees?|poplars?|chestnuts?|willows?|plane trees","forest":r"forest|woods?|woodland","lake":r"lakes?|pond|lily|lilies","snow":r"snow\w*|winter|ice|frost","sunset":r"sunsets?|sunrise|dawn|dusk","sky":r"sky|skies","clouds":r"clouds?|storms?","road":r"roads?|paths?|lanes?|avenues?","village":r"village|hamlet|cottages?","garden":r"gardens?|parks?","flowers":r"flowers?|bouquets?|blooms?|irises|poppies|sunflowers?|peonies|tulips?","roses":r"roses?",
"portrait":r"portraits?|sitter","self-portrait":r"self-portrait","woman":r"women|woman|lady|girl|mother","man":r"\bmen\b|\bman\b|gentleman","family":r"family|families","couple":r"couple|lovers?","dancer":r"danc\w+|ballet","musician":r"musicians?|piano|violin|guitar|singer|concert|orchestra","worker":r"workers?|labou?rers?|laundress\w*|washerwomen|ironers?","peasant":r"peasants?|farmers?|reaper|ploughman|shepherd","children":r"children|child|boy|girl|infant",
"still life":r"still life|still-life|bowl of fruit|table laid","fruit":r"fruits?|apples?|pears?|peaches|lemons?|grapes","vase":r"vases?","bottle":r"bottles?|carafe|glasses","hat":r"\bhats?\b|bonnets?|straw hat","mirror":r"mirrors?","book":r"books?|reading|letter","dress":r"dress|gown|shawl|veil","umbrella":r"umbrellas?|parasol",
"Paris":r"paris|parisian|montmartre|boulevard","Seine":r"seine|argenteuil|chatou|bougival","Venice":r"venice|venetian","London":r"london|thames","Provence":r"provence|arles|saint-r[eé]my|aix","Normandy":r"normandy|trouville|etretat|deauville|le havre|dieppe","Holland":r"holland|dutch|netherlands|amsterdam|nuenen|hague","Italy":r"italy|italian|rome|florence|naples","Japan":r"japan\w*|kimono|hokusai",
"café":r"caf[eé]s?|bar\b|tavern|restaurant|dinner|lunch|dining","theatre":r"theat\w+|opera|stage|circus|cabaret","street":r"street|boulevard|square|pavement|rain-?soaked","interior":r"interior|room|salon|parlou?r|bedroom|studio","window":r"windows?|balcony|balcon\w+|curtain","church":r"church|chapel|cathedral|abbey|monastery","house":r"houses?|villas?|farmhouse|farm\b|barn","market":r"market|shop","railway":r"railway|train|station|locomotive",
"religion":r"religio\w+|saint|christ|madonna|virgin|crucif\w+|annunciation|altarpiece|biblical|angel","myth":r"myth\w*|venus|apollo|zeus|jupiter|diana|goddess|nymph|satyr|bacchus","history":r"historical|battle|coronation|revolution|napoleon|emperor|king|queen","allegory":r"allegor\w+|symbol\w+|vanitas|memento","music":r"music\w*|piano|violin|song|concert","dance":r"danc\w+|ball\b|waltz","leisure":r"picnic|promenade|boating|regatta|holiday|leisure|strolling|stroll","work":r"labou?r|working|workers?|harvest|ironing|laundr\w+","winter":r"winter|snow","spring":r"spring|blossom","summer":r"summer|sunlit|heat","autumn":r"autumn|fall\b|leaves","night":r"night|moonlit|moon|starry|nocturne|lamp-?lit|candle\w*",
"horse":r"horses?|riders?|jockeys?|carriage|cart","cow":r"cows?|cattle|oxen|ox\b|sheep","dog":r"dogs?|poodle|hound","bird":r"birds?|swan|duck|heron|kingfisher|parrot|crows?|owl|peacock","cat":r"cats?|kitten","fish":r"fish|crab|oyster|lobster","butterfly":r"butterfl\w+|moth|caterpillar|insect|beetle","fruit-tree":r"cherry|plum",
}
KW.pop("fruit-tree");KW.pop("sky");KW.pop("dress")
RX={k:re.compile(r"\b(?:%s)\b"%v,re.I) for k,v in KW.items()}
def text_parts(p):
    n=N.get(p['id']) or {}
    about=n.get('about','').split('\n')
    return dict(t=p['t'],dp=' '.join(p.get('dp',[])+p.get('g',[])),a1=about[0] if about else '',a2=' '.join(about[1:]),sp=' '.join(s['t']+' '+s['d'] for s in n.get('spots',[])))
def keywords(p):
    tp=text_parts(p);sc=collections.Counter()
    for k,rx in RX.items():
        s=3*len(rx.findall(tp['t']))+3*len(rx.findall(tp['dp']))+2*len(rx.findall(tp['a1']))+len(rx.findall(tp['a2']))+.5*len(rx.findall(tp['sp']))
        if s>=3: sc[k]=s
    return [k for k,_ in sc.most_common(6)]
out={};cnt=collections.Counter()
for p in L:
    y=year(p); est=False
    if y is None: y=fallback_year(p); est=True
    m=movements(p,y); k=keywords(p)
    if 'self-portrait' in k and 'portrait' not in k: k.append('portrait')
    out[p['id']]={"y":y,"m":m,"k":k}
    if est: out[p['id']]["e"]=1
    cnt.update(k)
keep={k for k,c in cnt.items() if c>=3}
for v in out.values(): v['k']=[k for k in v['k'] if k in keep]
json.dump(out,open('app/tags.json','w'),ensure_ascii=False,separators=(',',':'))
mc=collections.Counter(m for v in out.values() for m in v['m'])
print('no movement:',[i for i,v in out.items() if not v['m']][:10]);
print({m:mc[m] for m in ORDER if mc[m]})
print('unlisted movements',set(mc)-set(ORDER))
print('keywords',len(keep),dict(cnt.most_common(100)))
print('estimated years',sum(1 for v in out.values() if v.get('e')),'no kw',sum(1 for v in out.values() if not v['k']))

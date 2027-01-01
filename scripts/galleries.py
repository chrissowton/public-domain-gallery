"""Build app/galleries.json: 30 imaginary galleries chosen from tags.json (themed_galleries.py then appends four more, in forest, industrial, crypt and desert settings). Run after adding paintings."""
import json
lib={p['id']:p for p in json.load(open('app/library.json'))['paintings']}
tags=json.load(open('app/tags.json'))
NOTES=json.load(open('app/notes.json'))
import re
_RE={}
def _re(k):
    """Whole-word match (plurals allowed); proper nouns such as Paris or Japan match with their capital letter only."""
    if k not in _RE: _RE[k]=re.compile(r'\b'+re.escape(k)+r'(?:s|es)?\b',0 if k[:1].isupper() else re.I)
    return _RE[k]
# A keyword can name something else entirely (Paris the Trojan prince, a spring of water, the Horse Guards, the Garden of Gethsemane).
# When a work's title or the opening of its notes matches the pattern for a keyword, that keyword does not count for the work.
WRONG_SENSE={
 'Paris':r'\b(Helen|Hector|Priam|Menelaus|Troy|Trojan|Judgment of Paris|Aphrodite|Venus|Achilles|Hecuba)\b',
 'spring':r'\b(sacred spring|a spring|hot spring|spring water|fountain)\b',
 'horse':r'\b(Horse Guards|Trojan Horse|seahorse)\b',
 'garden':r'\b(Agony in the Garden|Gethsemane|Garden of Eden|Eden)\b',
 'Japan':r'\b(Outline Map|map of)\b',
 'bull':r'\b(Papal Bull|Bull Ring)\b',
 'cat':r'\b(catalogue|Cat Mummy)\b',
}
def _text(i):
    n=NOTES.get(i) or {}
    return (n.get('about') or '')+' '+' '.join(sp.get('t','') for sp in n.get('spots',[]))
def _rel(i,p,t,kw):
    """How well a work fits the keywords: a hit in the title counts most, then mentions in its notes, then the loose tags.
    Whole words only, and a keyword used in another sense (WRONG_SENSE) scores nothing for that work."""
    ti=p['t'] or '';tx=_text(i);head=ti+' '+tx[:400];tk=set(t['k']);r=0
    for k in kw:
        if k in WRONG_SENSE and re.search(WRONG_SENSE[k],head,re.I if k[:1].islower() else 0): continue
        rx=_re(k);r+=(4 if rx.search(ti) else 0)+min(3,len(rx.findall(tx)))+(2 if k in tk else 0)
    return r
def pick(n,skip,mv=None,kw=None,art=None,y0=-9999,y1=9999,cut=False,need=2):
    out=[]
    for i,p in lib.items():
        t=tags.get(i)
        if not t or i in skip: continue
        if cut and not p.get('cut'): continue
        if mv and not set(mv)&set(t['m']): continue
        if art and not any(a in (p['a'] or '') for a in art): continue
        if not(y0<=t['y']<=y1): continue
        rel=0
        if kw and not cut:
            rel=_rel(i,p,t,kw)
            if rel<need: continue
        elif kw and not set(kw)&set(t['k']): continue
        out.append((-min(rel,8)-(3 if p.get('wk') else 0)-min(p.get('w') or 0,300)/300,i))
    out.sort()
    ids=[i for _,i in out[:n]]
    ids.sort(key=lambda i:tags[i]['y'])
    return ids
CUTUSED=set()
def G(title,cat,strap,blurb,accent,style,hang,*rooms):
    used=set();R=[]
    for r in rooms:
        name,c=r[0],r[1];k=dict(r[2]);n=k.pop('n',8)
        ids=pick(n,used,**k);used.update(ids)
        ex=[i for i in pick(1,used|CUTUSED,cut=True,**k)];ids=ids+ex;used.update(ex)  # one photo statue as an extra, standing against a wall of the room
        CUTUSED.update(i for i in ids if lib[i].get('cut'))
        if ids:R.append({"name":name,"c":c,"items":ids})
    return {"title":title,"cat":cat,"strap":strap,"blurb":blurb,"accent":accent,"style":style,"hang":hang,"rooms":R}
L="Grand collections";A="Artist rooms";T="Themes";M="Periods and movements"
IMP=["Impressionism"]
GAL=[
G("The Meridian Gallery",L,"Seven centuries of painting, in order","A walk through European painting from the gold-ground altarpieces of the 1200s to the first abstract canvases, one room for each great change of direction.","#8a5a2b","louvre","centre",
 ("Gold and devotion",0,dict(n=8,y1=1450)),("The Renaissance",1,dict(n=10,y0=1451,y1=1560)),("Light and drama",2,dict(n=10,y0=1561,y1=1700,mv=["Baroque","Mannerism"])),("Grace and reason",3,dict(n=8,y0=1701,y1=1800,mv=["Rococo","Neoclassicism"])),("Romantics and realists",4,dict(n=10,y0=1801,y1=1869,mv=["Romanticism","Realism","Barbizon School"])),("Impressionist light",1,dict(n=10,y0=1870,y1=1889,mv=["Impressionism"])),("Colour unleashed",2,dict(n=10,y0=1890,y1=1920,mv=["Post-Impressionism","Fauvism","Expressionism","Symbolism","Art Nouveau"])),("Into the modern",0,dict(n=6,y0=1921))),
G("Halcyon House",L,"A private collection of favourites","Wood-panelled rooms, a few chosen pictures in each, and a little of everything from Renaissance portraits to Post-Impressionist landscapes.","#6b4a3a","frick","classic",
 ("The Drawing Room",2,dict(n=8,kw=["portrait"],y1=1800)),("The Library",0,dict(n=8,kw=["interior","window","book"])),("The Garden Room",3,dict(n=8,kw=["garden","flowers","roses"])),("The Long Gallery",1,dict(n=8,kw=["river","sea","harbour","bridge"]))),
G("The Northgate Collection",L,"Masterpieces from the Renaissance to Cézanne","Grand rooms for the painters everyone has heard of, arranged so you can follow how one generation answered the last.","#2f4a6b","ng","centre",
 ("Early masters",0,dict(n=10,y1=1600,art=["Leonardo","Raphael","Titian","Botticelli","Michelangelo","Dürer","Bosch","Bruegel","Giorgione","van Eyck"])),("The Dutch and Spanish",1,dict(n=10,art=["Rembrandt","Vermeer","Velázquez","Hals","Rubens","Caravaggio","El Greco","Van Dyck"])),("Revolutions",2,dict(n=10,art=["Goya","Delacroix","Courbet","Turner","Friedrich","David","Ingres"])),("Light and colour",3,dict(n=10,art=["Monet","Renoir","Degas","Cézanne","Manet","Van Gogh","Gauguin"]))),
G("The Fairweather Museum of Modern Art",L,"Colour, form and the end of realism","Fauves, Cubists, Futurists and the first abstract painters, with the Post-Impressionists who led the way.","#c24a2a","modern","centre",
 ("Where it began",0,dict(n=8,mv=["Post-Impressionism","Neo-Impressionism"],y0=1880)),("Wild colour",1,dict(n=8,mv=["Fauvism","Expressionism"])),("Breaking the picture",2,dict(n=8,mv=["Cubism","Futurism","Vorticism"])),("Pure abstraction",0,dict(n=8,mv=["Suprematism","De Stijl","Neoplasticism","Abstract art","Constructivism"]))),
G("The Brotherhood House",M,"The Pre-Raphaelites and their circle","Jewel-bright colour, medieval and literary subjects, and painstaking detail from the artists who rebelled against the Royal Academy.","#a8324a","ng","classic",
 ("The Brotherhood",0,dict(n=8,mv=["Pre-Raphaelite Brotherhood"])),("Aesthetes and enchantresses",3,dict(n=8,mv=["Aesthetic Movement","Pre-Raphaelite Brotherhood"],y0=1850,y1=1910,kw=["woman","myth","allegory"],need=1))),
G("The Seine Pavilion",M,"Impressionism by the river","Boats, bridges, bathers and riverside lunches: the painters who left the studio to work in front of the water.","#3d7a8c","ng","centre",
 ("Boats and bridges",1,dict(n=8,mv=IMP,kw=["Seine","boat","bridge","river"])),("Gardens and flowers",3,dict(n=8,mv=IMP,kw=["garden","flowers","roses"])),("Paris at leisure",0,dict(n=8,mv=IMP,kw=["café","street","umbrella","theatre","dance","dancer"]))),
G("Atelier Vincent",A,"Van Gogh from the Netherlands to Auvers","Dark early studies, the colour he found in Paris, the light of Arles and the swirling last years, hung in the order he painted them.","#d9a21b","modern","classic",
 ("The Dutch years",0,dict(n=8,art=["Van Gogh"],y1=1885)),("Paris",1,dict(n=8,art=["Van Gogh"],y0=1886,y1=1887)),("Arles",2,dict(n=10,art=["Van Gogh"],y0=1888,y1=1888)),("Saint-Rémy and Auvers",3,dict(n=10,art=["Van Gogh"],y0=1889))),
G("The Giverny Room",A,"Monet, from Argenteuil to the water garden","Water, gardens and shifting weather: one painter returning to the same places in changing light.","#4f8a6b","ng","centre",
 ("Early Monet",0,dict(n=8,art=["Monet"],y1=1879)),("Light and weather",1,dict(n=8,art=["Monet"],y0=1880,y1=1899)),("The garden years",2,dict(n=8,art=["Monet"],y0=1900))),
G("The Renoir Pavilion",A,"Warm light and open-air parties","Dancers, gardens, flowers and portraits painted with soft, glowing colour.","#d0705a","frick","classic",
 ("People and parties",0,dict(n=8,art=["Renoir"],kw=["woman","dance","portrait","children","couple","hat"])),("Gardens and flowers",1,dict(n=8,art=["Renoir"],kw=["flowers","roses","garden","tree","river"]))),
G("The Cézanne Studio",A,"The painter who rebuilt the picture","Still lifes, Provençal landscapes and portraits by the artist both Cubists and Fauves claimed as their master.","#7a8c4a","scandinavian","centre",
 ("Still life",0,dict(n=8,art=["Cézanne"],kw=["still life","fruit","vase","bottle"])),("Provence",1,dict(n=8,art=["Cézanne"],kw=["mountain","tree","house","road","Provence","field"])),("People",2,dict(n=8,art=["Cézanne"],kw=["portrait","woman","man","self-portrait"]))),
G("The Degas Rooms",A,"Dancers, racehorses and the city","Dancers, horses and city life, caught from unexpected angles.","#9a5a8a","frick","centre",
 ("Dance",0,dict(n=8,art=["Degas"],kw=["dancer","dance"])),("The city and the stage",1,dict(n=8,art=["Degas"],kw=["horse","café","theatre","music","woman"]))),
G("The Pissarro and Sisley Gallery",A,"Villages, fields and rivers at the edge of Paris","Two quiet masters of Impressionist landscape: roads, orchards, floods and snow.","#6d8a5a","ng","classic",
 ("Camille Pissarro",0,dict(n=10,art=["Pissarro"])),("Alfred Sisley",1,dict(n=10,art=["Sisley"]))),
G("The Manet and Morisot Salon",A,"Modern life, painted fast","Two friends who showed Paris itself to Paris: cafés, balconies, gardens and family life.","#5a5a7a","frick","centre",
 ("Édouard Manet",0,dict(n=10,art=["Manet"])),("Berthe Morisot",3,dict(n=10,art=["Morisot"]))),
G("The Gauguin and Friends Room",A,"Brittany, Tahiti and the Symbolist circle","Bold flat colour, far-off places and a new idea of what painting could mean.","#c07a3a","eclectic","centre",
 ("Gauguin",0,dict(n=10,art=["Gauguin"])),("Their circle",1,dict(n=8,mv=["Nabis","Symbolism","Neo-Impressionism"],y0=1880))),
G("The Dutch Golden Age Room",M,"Interiors, portraits and wide skies","Rembrandt, Vermeer, Hals and their neighbours: quiet rooms, sharp likenesses and the Dutch landscape.","#7a5a2a","frick","centre",
 ("Portraits",0,dict(n=8,kw=["portrait"],need=0,art=["Rembrandt","Hals","Ter Borch","van der Helst","Maes","Flinck","Verspronck","Mierevelt","Bol","Dou"],y0=1580,y1=1700)),("Vermeer's world",1,dict(n=8,art=["Vermeer","Hooch","Steen","Dou","Metsu","Ter Borch","Kalf","Heda","Claesz","de Heem","Oosterwijck","Saenredam","Maes","Peeters","Brekelenkam","Coorte"],y0=1580,y1=1720)),("Dutch landscape",2,dict(n=8,art=["Ruisdael","Ruysdael","Hobbema","Cuyp","van Goyen","Potter","Avercamp","Wijnants","Both","Berchem","Velde"],y0=1580,y1=1720))),
G("The Renaissance Hall",M,"Italy and the North, 1400 to 1600","From Botticelli and Leonardo to Titian and Bruegel: faith, myth, portraits and the invention of perspective.","#a8782a","louvre","centre",
 ("Italy",0,dict(n=10,y1=1600,art=["Leonardo","Raphael","Titian","Botticelli","Michelangelo","Bellini","Mantegna","Giorgione","Piero della","Masaccio","Angelico","Correggio","Ghirlandaio","Perugino","Carpaccio","Lippi","Pontormo"])),("The northern Renaissance",1,dict(n=8,art=["van Eyck","Dürer","Bruegel","Bosch","Holbein","van der Weyden"])),("Mannerists",2,dict(n=8,mv=["Mannerism"]))),
G("The Romantic Age Gallery",M,"Storms, ruins and the sublime","Wild weather, solitary figures and passionate history painting from Goya and Turner to Friedrich and Delacroix.","#4a5a7a","louvre","classic",
 ("Nature as drama",0,dict(n=8,mv=["Romanticism"],kw=["sea","mountain","clouds","night","sunset"])),("History and passion",1,dict(n=8,mv=["Romanticism","Neoclassicism"],kw=["history","battle","allegory","revolution","Napoleon","war"]))),
G("The Symbolist Gallery",M,"Dreams, myth and the inner life","Painters of the 1880s to 1900s who left reality behind: Klimt, Munch and others.","#6a3a6a","contemporary","centre",
 ("Dream and myth",0,dict(n=8,mv=["Symbolism"],kw=["myth","allegory","woman"])),("Art Nouveau and Vienna",1,dict(n=8,mv=["Art Nouveau"])),("Expressionist cries",2,dict(n=8,mv=["Expressionism"],y1=1925))),
G("The Botanical Cabinet",T,"Flowers drawn from life","Hand-coloured plates and flower paintings by Merian, Ehret, Redouté, Thornton and others: botany as art.","#3f7a4a","frick","grid",
 ("Roses and lilies",0,dict(n=8,mv=["Botanical illustration"],kw=["roses","flowers"])),("Insects and exotics",1,dict(n=8,mv=["Botanical illustration"],kw=["butterfly","bird","fruit"])),("The herbarium",2,dict(n=8,mv=["Botanical illustration"]))),
G("The Portrait Gallery of Europe",T,"Faces from the 1400s to the 1900s","Sitters, self-portraits and imaginary faces, from Renaissance princes to Post-Impressionist friends.","#5a3a2a","louvre","centre",
 ("Self-portraits",0,dict(n=10,kw=["self-portrait"])),("Before 1700",1,dict(n=10,kw=["portrait"],y1=1700)),("1700 to 1850",2,dict(n=10,kw=["portrait"],y0=1701,y1=1850)),("After 1850",3,dict(n=10,kw=["portrait"],y0=1851))),
G("The Harbour Gallery",T,"Seas, shores and ships","Fishing boats, beaches, harbours and open water from Dutch calm to Impressionist glitter.","#2a6a8a","industrial","classic",
 ("The open sea",0,dict(n=8,kw=["sea","beach","boat"])),("Harbours and ports",1,dict(n=8,kw=["harbour","Venice","Holland"])),("Rivers and lakes",2,dict(n=8,kw=["river","lake","Seine","bridge"]))),
G("The Winter Light Gallery",T,"Snow, frost and short days","Snow, bare trees and the turn of the seasons, painted from the 1500s to the 1900s.","#7a9ab0","brutalist","centre",
 ("Snow",0,dict(n=8,kw=["snow","winter"])),("Late autumn",1,dict(n=8,kw=["autumn"])),("Spring returns",2,dict(n=8,kw=["spring","orchard","summer"]))),
G("The Still Life Gallery",T,"Fruit, flowers and the objects of daily life","Tables, bottles, bowls and bouquets: small worlds arranged to be looked at slowly.","#8a6a3a","scandinavian","classic",
 ("The table",0,dict(n=8,kw=["still life","fruit","bottle","vase"])),("Flowers",1,dict(n=8,kw=["flowers","roses","vase"])),("Rooms and windows",2,dict(n=8,kw=["interior","window","mirror"]))),
G("The Paris Nights Gallery",T,"Cafés, theatres and the electric city","After-dark Paris and its entertainments: dancers, musicians, lamplight and crowds.","#6a2a4a","ng","centre",
 ("Cafés and streets",0,dict(n=8,kw=["Paris","café","street","night"])),("On stage",1,dict(n=8,kw=["theatre","dancer","dance","musician","music"]))),
G("The Hall of Myth and Faith",T,"Gods, saints and allegories","Altarpieces, Madonnas, mythological scenes and allegories from the Middle Ages to the 1900s.","#8a2a2a","louvre","centre",
 ("Sacred pictures",0,dict(n=10,kw=["religion","Christ","Madonna","angel"],y1=1700)),("Myths and legends",1,dict(n=10,kw=["myth","Venus","Apollo","goddess","nymph"])),("Allegories",2,dict(n=8,kw=["allegory","history"]))),
G("The Country Life Gallery",T,"Fields, farms and the people who worked them","Fields, farm workers, wheat and village roads: the countryside as painters from the Dutch to the Impressionists saw it.","#8a8a3a","ng","classic",
 ("Fields and harvests",0,dict(n=8,kw=["wheat","harvest","peasant","cow","farm","hay","plough"])),("Villages and roads",1,dict(n=8,kw=["village","road","church","orchard","avenue"]))),
G("The Children's Gallery",T,"Childhood, family and play","Mothers and children, young sitters and family scenes from across five centuries.","#d08a8a","scandinavian","centre",
 ("Children",0,dict(n=10,kw=["children"])),("Family and home",1,dict(n=8,kw=["family","couple","interior"]))),
G("The Music and Dance Gallery",T,"Players, singers and dancers","Players, singers and dancers: pictures you can almost hear.","#4a3a7a","contemporary","centre",
 ("Music",0,dict(n=8,kw=["musician","music"])),("Dance",1,dict(n=8,kw=["dancer","dance"]))),
G("The Animal Gallery",T,"Horses, hounds, birds and cattle","Horses, dogs, cattle and birds, painted with affection and a sharp eye.","#6a5a3a","ng","classic",
 ("Horses",0,dict(n=8,kw=["horse"])),("Dogs and cattle",1,dict(n=8,kw=["dog","cow","cattle","hound","sheep","bull"])),("Birds and butterflies",2,dict(n=8,kw=["bird","butterfly"]))),
G("The Eastern Horizons Gallery",T,"Japan, the East and the artists who looked there","Japanese and other non-Western works beside the Western painters who borrowed from them.","#b04a3a","eclectic","centre",
 ("Japan",0,dict(n=8,kw=["Japan"])),("Orientalism and the East",1,dict(n=8,mv=["Orientalism","Non-Western art"]))),
G("The Landscape Gallery",T,"Trees, roads, mountains and big skies","Landscape from the Renaissance to Post-Impressionism: wide views, quiet lanes and changing weather.","#5a7a4a","louvre","centre",
 ("Mountains and skies",0,dict(n=8,kw=["mountain","clouds","sunset"])),("Trees and fields",1,dict(n=8,kw=["tree","wheat","forest","meadow"])),("Roads and villages",2,dict(n=8,kw=["road","path","village","avenue","lane"]))),
G("The Classical Court",T,"Sculpture from antiquity","Marbles from ancient Greece and Rome, seen in the round.","#9a9a8a","louvre","classic",
 ("Greek and Roman marbles",0,dict(n=10,mv=["Classical antiquity"]))),
]
# place the remaining photo statues in the room whose paintings are closest in date (at most two statues per room)
def _med(r):
    ys=sorted(tags[i]['y'] for i in r['items'] if i in tags and not lib[i].get('cut'))
    return ys[len(ys)//2] if ys else 1800
_rooms=[r for x in GAL for r in x['rooms']]
for r in _rooms: r['_m']=_med(r)
for i in sorted([i for i,p in lib.items() if p.get('cut') and i not in CUTUSED],key=lambda i:tags.get(i,{}).get('y',1800)):
    y=tags.get(i,{}).get('y',1800)
    c=[r for r in _rooms if sum(1 for j in r['items'] if lib[j].get('cut'))<2]
    if not c: continue
    r=min(c,key=lambda r:(sum(1 for j in r['items'] if lib[j].get('cut')),abs(r['_m']-y)))
    r['items'].append(i);CUTUSED.add(i)
for r in _rooms: r.pop('_m',None)
# four large (100-work, 8-room) galleries: scripts/galleries_large.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import galleries_large
galleries_large.add(GAL,lib,tags,json.load(open('app/notes.json')))
GAL=[g for g in GAL if sum(len(r['items']) for r in g['rooms'])>=6]
for i,g in enumerate(GAL): g['id']=i
# Floor plans. Most galleries run as one straight line of rooms; these turn instead. {gallery title: {room index: 'L' or 'R'}}:
# the room after that one opens off its left or right side wall, so the route bends (L, U, C and stepped shapes) and the plan
# has rooms going left and right. The engine and the blueprints already draw turns; check_layouts in the PR notes lists overlap checks.
LAYOUTS={
 'The Meridian Gallery':{3:'L'},                              # L shape: the old masters, then a wing for the modern rooms
 'The Northgate Collection':{1:'R'},                          # a bend to the right after the Dutch and Spanish room
 'The Seine Pavilion':{0:'L'},
 'The Dutch Golden Age Room':{0:'R',1:'L'},                   # stepped: right, then back to forward
 'The Portrait Gallery of Europe':{1:'L',2:'L'},              # U shape
 'The Landscape Gallery':{0:'L',1:'R'},
 'The Atlas Collection':{3:'L',5:'R'},                        # forward, left wing, then forward again
 'East and West':{2:'L',4:'L'},                               # U shape: Japan and China, India and Persia, back through the West
 'Paint, Ink and Gold':{1:'R',3:'L',5:'R'},                   # a stepped snake
 'The Human Comedy':{3:'R',5:'R'},                            # C shape
}
for g in GAL:
    for k,t in LAYOUTS.get(g['title'],{}).items():
        assert k<len(g['rooms'])-1,(g['title'],k)
        g['rooms'][k]['turn']=t
import room_intros
room_intros.apply(GAL)   # information boards (data/room_intros.json), shown as the panel by each room's door
json.dump(GAL,open('app/galleries.json','w'),ensure_ascii=False,separators=(',',':'))
import subprocess;subprocess.run([sys.executable,'scripts/themed_galleries.py'],check=True)  # append the themed-setting galleries (forest, industrial, crypt, desert)
import subprocess;subprocess.run([sys.executable,'scripts/room_boards.py'],check=True)  # fill rooms still without a board from data/room_boards.json
for g in GAL:print(g['id'],g['title'],[len(r['items']) for r in g['rooms']])
print(len(GAL))

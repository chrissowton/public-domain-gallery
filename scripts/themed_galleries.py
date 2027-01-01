"""Add the four themed 'stranger setting' galleries to app/galleries.json (a forest, an industrial loft, a stone crypt and a desert palace).

Each gallery is hung with works that belong in its setting (matched on title words and the loose tags in
app/tags.json). Re-runnable: galleries with these titles are replaced, all others are left alone.
scripts/galleries.py calls this at the end, before it re-attaches the room boards.

    python3 scripts/themed_galleries.py [--list]     --list prints the chosen works and changes nothing
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
lib = {p['id']: p for p in json.load(open('app/library.json'))['paintings']}
tags = json.load(open('app/tags.json'))
NOTES = json.load(open('app/notes.json'))
W = lambda pat: re.compile(r'\b(?:' + pat + r')\b', re.I)
NOT_HERE = {'portrait', 'self-portrait', 'interior', 'still life', 'myth', 'children', 'woman', 'man', 'book', 'window'}

def title(i): return (lib[i]['t'] or '')
def yr(i): return tags[i]['y']
def ok(i): return i in tags and i in lib and lib[i].get('ty') != 'Sculpture' and not lib[i].get('cut')
def quality(i): return (2 if i in NOTES else 0) + (1 if lib[i].get('wk') else 0)

def room(name, c, n, score=None, y0=-9999, y1=9999):
    """n + score: pick the best-scoring works; or pass a list of ids as n to hang exactly those."""
    if isinstance(n, list): return dict(name=name, c=c, ids=n)
    return dict(name=name, c=c, n=n, score=score, y0=y0, y1=y1)

def pick(r, used):
    if 'ids' in r: return sorted([i for i in r['ids'] if ok(i) and i not in used], key=yr)
    cand = []
    for i in tags:
        if not ok(i) or i in used or not (r['y0'] <= yr(i) <= r['y1']): continue
        s = r['score'](i)
        if s >= 3: cand.append((-s - quality(i) * .4, i))
    cand.sort()
    ids = [i for _, i in cand[:r['n']]]
    ids.sort(key=yr)
    return ids

forest_words = W(r'forest|woods?|woodland|grove|glade|pines?|birch\w*|oaks?|beech\w*|thicket|trees?')
def forest(i):
    k = set(tags[i]['k']); s = 0
    if forest_words.search(title(i)): s += 3
    if 'forest' in k: s += 2
    if 'tree' in k: s += 1
    if k & NOT_HERE: s -= 3
    return s
def forest_pine(i): return forest(i) + (2 if re.search(r'pine|birch|hemlock|snow|winter|spruce|fir\b', title(i), re.I) else 0)

steam = W(r'railway|railroad|locomotive|trains?|station|viaduct|steam\w*|smoke|factor(?:y|ies)|forge|foundry|mills?|iron\w*|industr\w*|smelt\w*|coal|chimneys?|docks?|shipyard|gasworks|furnace|bridges?|canal|quay|wharf|harbou?r|cranes?|barges?|tugs?|ironworks|ships?|steamer|port')
def steam_rail(i):
    k = set(tags[i]['k']); s = 0
    if re.search(r'railway|railroad|locomotive|trains?|station|viaduct|steam\w*|rail\b', title(i), re.I): s += 4
    if 'railway' in k: s += 3
    return s
def steam_factory(i):
    return 4 if re.search(r'factor(?:y|ies)|forge|foundry|mills?\b|smelt\w*|coal|chimneys?|ironworks|furnace|industr\w*|gasworks|smoke|workshop|blacksmith', title(i), re.I) else 0
def steam_docks(i):
    s = 0
    if re.search(r'docks?|shipyard|quay|wharf|barges?|tugs?|crane|harbou?r|bridges?|canal|steamers?|port\b', title(i), re.I): s += 4
    if 'worker' in tags[i]['k'] or re.search(r'workers?|labou?rers?|porters?|navvies', title(i), re.I): s += 3
    return s

def night(i):
    s = 0
    if re.search(r'moon\w*|night\w*|nocturne|starry|midnight|dusk|twilight', title(i), re.I): s += 4
    if 'night' in tags[i]['k']: s += 2
    return s
def candle(i):
    s = 0
    if re.search(r'candle\w*|lamp|lantern|torch|fire\w*|lit\b|vigil|taper', title(i), re.I): s += 4
    if 'night' in tags[i]['k'] and ('religion' in tags[i]['k'] or 'church' in tags[i]['k']): s += 3
    return s
def shadows(i):
    s = 0
    if re.search(r'death|skull\w*|vanitas|hell|last judgment|lamentation|entombment|crucifixion|pietà|pieta|saint jerome|penitent|magdalen\w*|tomb|grave|crypt|cloister|abbey|cathedral|monk\w*|gothic|ruins?|angel of', title(i), re.I): s += 4
    if 'church' in tags[i]['k']: s += 2
    return s

orient = W(r'egypt\w*|cairo|algiers|algeria\w*|morocc\w*|tangier|tunis\w*|sphinx|pyramids?|oasis|bedouin|arab\w*|mosque|harem|odalisque|nile|sinai|jerusalem|bazaar|orient\w*|desert|camels?|sahara|moorish|turkish|constantinople|damascus|palestine|holy land|nubian|thebes|karnak|luxor|philae|petra|baghdad|persian')
def desert_flight(i):
    return 5 if re.search(r'flight into egypt|rest on the flight|desert|holy land|sinai|jerusalem|palestine|bethlehem|nazareth|wilderness|st\.? jerome', title(i), re.I) else 0
def desert_orient(i):
    s = 0
    if re.search(r'algiers|algeria\w*|morocc\w*|tangier|tunis\w*|arab\w*|moorish|harem|odalisque|bazaar|mosque|orient\w*|cairo|bedouin|turkish|constantinople|damascus|baghdad|persian|hookah|slave market', title(i), re.I): s += 5
    return s
def desert_nile(i):
    return 5 if re.search(r'sphinx|pyramids?|nile|egypt(?!.*flight)\w*|thebes|karnak|luxor|philae|camels?|oasis|sahara|nubian|petra|papyrus|lotus', title(i), re.I) and not re.search(r'flight', title(i), re.I) else 0

def ids(s): return s.split()
THEMES = [
 dict(title='The Woodland Gallery', cat='Themes', strap='A walk in the forest, hung among the leaves', blurb='Fontainebleau oaks, Russian pines, Dutch woodland tracks and Chinese autumn groves: a gallery of paintings about trees, hung in a forest glade.', accent='#4f7a3a', style='forest', hang='centre',
      rooms=[room('Old woods', 1, 9, forest, y1=1799), room('Fontainebleau and the Barbizon painters', 0, 10, forest, 1800, 1879), room('Pines, birches and snow', 2, 10, forest_pine, 1880)],
      boards={'Old woods': 'The oldest woods in the collection: a Chinese hermit among autumn trees, Ruisdael\'s dark forest, Hobbema\'s cottage track and Gainsborough\'s Suffolk oaks.',
              'Fontainebleau and the Barbizon painters': 'In the 1830s painters left Paris for the forest of Fontainebleau and painted oaks, rocks and glades straight from nature. Rousseau, Diaz, Corot and the early photographers of the forest hang here.',
              'Pines, birches and snow': 'Late-century forests, from Shishkin\'s Russian pines to American hemlocks and Tom Thomson\'s Canadian jack pine, in sun, snow and spring.'}),
 dict(title='The Age of Steam Gallery', cat='Themes', strap='Railways, mills and docks, in a converted warehouse', blurb='Locomotives, viaducts, forges, factory chimneys and working harbours: the new industrial world as painters saw it, hung in a brick and steel warehouse.', accent='#7a6a5a', style='industrial', hang='classic',
      rooms=[room('Smoke and rails', 0, ids('Q2339059 Q1212098 Q20272169 Q6082483 Q21448784 NGA30776 Q19858556 Q6903107 YCBA358 Q650526')),
             room('Mills, forges and factories', 1, ids('Q21482460 Q19938741 Q17491997 Q12011341 NGA150903 RM20027374 YCBA61515 Q247282 RM20026255')),
             room('Docks, bridges and working people', 2, ids('Q19905366 Q19906270 NGA46658 Q16038731 NGA166433 Q18748763 NGA52947 Q278722 NGA42405'))],
      boards={'Smoke and rails': 'The railway arrives in painting: Turner\'s Great Western Railway in the rain, Manet\'s woman and child at the railings above the Gare Saint-Lazare, and Monet\'s steam-filled Gare Saint-Lazare.',
              'Mills, forges and factories': 'Factory chimneys, a village forge and a cannon foundry, painted by Pissarro, Sisley and the Dutch masters, with Krøyer\'s group portrait of Danish industrialists.',
              'Docks, bridges and working people': 'Steamboats, towboats and dockers: Pissarro\'s smoky Rouen, Monet\'s Waterloo Bridge, Turner\'s steam-boat in the snow storm and Bellows\'s men of the docks.'}),
 dict(title='The Crypt Gallery', cat='Themes', strap='Moonlight, candlelight and the shadows of faith', blurb='Night scenes, candlelit interiors and dark devotional pictures, hung in a low stone undercroft lit like a crypt.', accent='#6a5a4a', style='crypt', hang='classic',
      rooms=[room('By the light of the moon', 0, ids('NGA71369 RM200107781 Q232087 Q18686613 Q3205872 NGA214332 NGA177627 NGA1225 Q720602 NGA61389')),
             room('Candlelight and lamplight', 1, ids('NGA54386 Q743643 Q14940739 Q1897389 YCBA4986 YCBA47592 RM200107933 Q3210253 Q3210251 Q5901183')),
             room('Death, judgement and shadow', 2, ids('Q1169199 Q701035 Q644856 Q4310527 Q2715353 Q334360 Q693746 Q1659383 Q1523789 Q2665048 CMA141220'))],
      boards={'By the light of the moon': 'Moonlit rivers, bridges and harbours, from the Dutch moonlight painters of the 1600s to Friedrich, Dahl, Whistler\'s nocturne and Kuindzhi\'s glowing Dnieper.',
              'Candlelight and lamplight': 'La Tour\'s candle-lit Magdalenes and carpenter, Honthorst\'s procuress, and Wright of Derby\'s academy by lamplight: pictures where a single flame is the only light.',
              'Death, judgement and shadow': 'Last Judgments, a triumph of death and solitary monks and ruins: the darker side of Northern and Romantic painting, suited to a crypt.'}),
 dict(title='The Desert Palace Gallery', cat='Themes', strap='Sand, Sphinx and the Orient, in a sandstone courtyard', blurb='The Flight into Egypt, the Nile, the Sphinx and the markets of Algiers: paintings of the desert and the East, hung in a sandstone palace with tiled floors.', accent='#c08a3a', style='desert', hang='centre',
      rooms=[room('Into the wilderness', 0, ids('Q3709305 Q3947115 Q20098714 Q1115595 Q2381716 Q20182017 Q5665712 Q3055367')),
             room('Algiers, Cairo and the harem', 1, ids('Q1212737 Q1978815 Q2027662 Q3224275 Q28666504 Q6745929 Q21724654 Q19895041 NGA46682 NGA129288')),
             room('Sphinx, pyramids and the Nile', 3, ids('Q2909909 Q293990 Q5818528 Q20201648 CMA167530 CMA159359 CMA156525'))],
      boards={'Into the wilderness': 'Saints and travellers in the desert: the Holy Family on the Flight into Egypt, Moses on Sinai, Saint Francis alone, and Gérôme\'s view of Jerusalem.',
              'Algiers, Cairo and the harem': 'The Orientalist view of North Africa and the Near East, from Ingres\'s odalisque and Delacroix\'s Women of Algiers to Gérôme\'s slave market, Matisse\'s Moroccan coffeehouse and Sargent\'s Cairo street.',
              'Sphinx, pyramids and the Nile': 'The Sphinx in myth and in sand: Ingres and Moreau\'s Oedipus, Gérôme\'s Napoleon before the monument, Church\'s rose-red Petra and early photographs of Egypt.'}),
]

def build():
    used = set(); out = []
    for t in THEMES:
        rooms = []
        for r in t['rooms']:
            ids = pick(r, used); used.update(ids)
            if ids: rooms.append({'name': r['name'], 'c': r['c'], 'items': ids})
        g = {k: t[k] for k in ('title', 'cat', 'strap', 'blurb', 'accent', 'style', 'hang')}
        g['rooms'] = rooms; g['_boards'] = t['boards']; out.append(g)
    return out

def main():
    new = build()
    if '--list' in sys.argv:
        for g in new:
            g.pop('_boards', None); print('\n##', g['title'], g['style'])
            for r in g['rooms']:
                print(' -', r['name'], len(r['items']))
                for i in r['items']: print('     ', yr(i), lib[i]['a'][:24], '|', title(i)[:60], i)
        return
    boards = json.load(open('data/room_boards.json'))
    for g in new:
        for r in g['rooms']:
            boards[g['title'] + '|' + r['name']] = {'ids': r['items'], 'text': g['_boards'][r['name']]}
        g.pop('_boards')
    json.dump(boards, open('data/room_boards.json', 'w'), ensure_ascii=False, indent=1)
    gal = json.load(open('app/galleries.json'))
    names = {g['title'] for g in new}
    gal = [g for g in gal if g['title'] not in names] + new
    for n, g in enumerate(gal): g['id'] = n
    json.dump(gal, open('app/galleries.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('galleries:', len(gal))
    import room_boards; room_boards.apply()

if __name__ == '__main__':
    main()

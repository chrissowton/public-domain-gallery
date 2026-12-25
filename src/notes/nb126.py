# Batch 126: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17276015', '664-village-fair', 'Village Fair', 'A quack in a tall black hat calls his wares from a stand at a crowded village fair. A patient whose tooth has just been pulled stumbles away, a masked comedian and monkeys join the show, and an elegant couple looks on.\nJan Steen painted this around 1650 to 1651, after moving to The Hague and marrying the daughter of the landscape painter Jan van Goyen. The village is probably imaginary.', [
    sp(0.84, 0.52, 0.09, 'Loud music', 'The musicians play as noisily as they can, to drown out the screams of the patients. Tooth pulling in public was both a service and an entertainment.'),
    sp(0.71, 0.68, 0.08, 'Well-dressed spectators', 'The prosperous pair watching the farce mark the distance between townspeople and villagers, a contrast that Steen enjoyed drawing.'),
])
A('Q2573825', '553-peasants-dancing-at-an-inn', 'Peasants Dancing at an Inn', "Peasants dance in a ring before a tumbledown inn while a fiddler plays from the top of a barrel. Others drink, smoke and talk, one man sleeps open-mouthed and two dogs sniff at each other.\nThis is one of Jan Steen's earliest paintings, made around 1646 to 1648. It shows what he learned from the peasant painters Adriaen and Isack van Ostade and from the prints of Pieter Bruegel the Elder.", [
    sp(0.29, 0.73, 0.08, 'The fiddler', 'A barrel makes a handy stage. The musician keeps the dance going and sets the mood of the whole yard.'),
    sp(0.45, 0.78, 0.09, 'A nod to his father-in-law', 'The sketchy, airy landscape around the inn resembles the manner of Jan van Goyen, whose daughter Grietje married Steen in 1649.'),
])
A('Q28113656', '1166-still-life-with-a-bouquet-in-the-making', 'Still Life with a Bouquet in the Making', 'Anemones, tulips, narcissi and columbines stand in a half-filled arrangement, while other blooms still lie on the table waiting their turn. A caterpillar crawls across the front.\nDirck de Bray signed this in 1674. He came from a Haarlem family of artists and painted few pictures, but this one shows real skill. It is an unusual subject: a bouquet caught before it is finished.', [
    sp(0.56, 0.28, 0.08, 'One season only', 'All of these flowers bloom in spring. Many Dutch bouquets mix blooms from different months, so this one could actually have been picked and arranged.'),
    sp(0.33, 0.94, 0.06, 'Small visitor', 'Caterpillars and butterflies in flower pieces invited thoughts of change and new life, as well as showing how closely the painter could look.'),
])
A('Q17276250', '1073-flowers-in-a-wan-li-vase', 'Flowers in a Wan-Li Vase', "Irises, roses and tulips rise high from a blue and white porcelain vase on a gilded foot. Lilies of the valley, forget-me-nots, a lizard and a grasshopper lie beside it.\nBalthasar van der Ast painted this around 1623. He learned from his brother-in-law Ambrosius Bosschaert, and this bouquet still follows the teacher's style. His later arrangements became looser and more natural.", [
    sp(0.49, 0.77, 0.1, 'Porcelain from China', 'Porcelain of the Wanli reign reached the Netherlands in the cargoes of the East India Company. It was as much a luxury as the rare flowers it holds.'),
    sp(0.5, 0.12, 0.09, 'Hidden guest', 'A daddy longlegs lurks somewhere in the bouquet. Details like this rewarded collectors who studied a small panel closely.'),
])
A('Q17276242', '1060-merry-company', 'Merry Company', 'Friends in fashionable clothes and silk stockings crowd round a table to eat, drink and flirt. On the right a young woman is welcomed while the man beside her slips a hand round her waist.\nDirck Hals painted this in 1633. The younger brother of Frans Hals, he made these lively gatherings his speciality, following Esaias van de Velde and Willem Buytewech.', [
    sp(0.77, 0.45, 0.09, 'A warning glance', 'The two men exchange a knowing, playful look that tells the others to keep their hands off the newcomer.'),
    sp(0.2, 0.27, 0.08, 'Outsized collars', 'The painter exaggerated the collars, adding to the flamboyant air of the party and gently mocking its taste for show.'),
])
A('Q17276096', '820-ships-off-the-coast', 'Ships off the Coast', 'Fishing boats lie on a calm sea beneath a great bank of grey and white cloud, while people gather on the shore and travellers are brought in from a ship.\nJan van de Cappelle painted this in 1651. An Amsterdam merchant of considerable wealth, he painted mainly for pleasure and specialised in sea views with a low horizon that leaves room for the sky.', [
    sp(0.45, 0.25, 0.14, 'Clouds in command', 'The towering clouds set the mood of the picture. Their soft greys are reflected across the quiet water below.'),
    sp(0.17, 0.8, 0.09, 'A collector of Rembrandt', 'Besides painting, Van de Cappelle collected art on a grand scale, including some five hundred drawings by Rembrandt.'),
])
A('Q17276230', '1044-view-of-sailing-boats-on-a-lake', 'View of Sailing Boats on a Lake', 'Sailing boats glide across a still, broad lake, with a distant town low on the horizon. Above them clouds climb across a blue sky.\nSalomon van Ruysdael painted this around 1650 to 1651. Rivers and lakes were his favourite subject, and he often reused a tried pattern. He was the uncle of Jacob van Ruisdael, who became the more famous landscape painter.', [
    sp(0.4, 0.22, 0.14, 'Moving clouds', 'Ruysdael ran the clouds diagonally to deepen the space, and let patches of the reddish-brown ground show through, which makes them seem to drift.'),
    sp(0.7, 0.73, 0.09, 'Working waters', 'Small sailing craft carried people and goods across the inland waters of Holland, which served as the highways of the province.'),
])
A('Q17276020', '673-winter-landscape-with-farmhouse', 'Winter Landscape with Farmhouse', 'A tall old farmhouse and bare trees stand beside a frozen canal. People cross the ice, one man ties on his skates, another pushes a sledge and boys play with sticks.\nEsaias van de Velde painted this small panel in 1624. Instead of a sweeping view from above, he chose a low viewpoint, so that the viewer seems to stand on the bank among the others.', [
    sp(0.72, 0.86, 0.07, 'Skates', 'Winters in the seventeenth century were often severe, and frozen canals became roads and playgrounds for people of every class.'),
    sp(0.2, 0.88, 0.09, 'Kolf', 'The boys are playing kolf, a popular game with a club and ball that resembles ice hockey and is often linked with golf.'),
])
A('Q17276032', '690-a-hunting-party-near-the-hofvijver-in-the-hague-seen-from-the-buitenhof', 'A Hunting Party Seen from the Buitenhof', 'Riders and a coach cross a sunny square beside the Hofvijver pond in The Hague, with the brick buildings of the Binnenhof rising from the water.\nGerrit Berckheyde painted this around 1685 to 1690. The Binnenhof was then, as now, the seat of government. The picture hangs in the Prince William V Gallery because that building looks out on the very same view.', [
    sp(0.77, 0.84, 0.09, 'Six horses', 'A coach drawn by six horses implies a passenger of very high rank, possibly a stadholder of the House of Orange-Nassau.'),
    sp(0.55, 0.53, 0.1, 'The court quarters', 'The wing beside the water once housed the apartments of the stadholder, the leading figure in the Dutch Republic.'),
])
A('Q17276231', '1045-still-life-with-earthenware-jug-and-clay-pipes', 'Still Life with Earthenware Jug and Clay Pipes', 'A pale stoneware jug, a glass of dark beer, a coal pan, a dish of tobacco and long clay pipes stand on a table half covered with a green cloth.\nPieter van Anraadt signed this in 1658. His other known works are rather ordinary portraits, which makes the quality of this still life, painted while he was still a beginner, all the more surprising.', [
    sp(0.64, 0.42, 0.11, 'Soft light', 'Light falls from the left and behaves differently on stoneware, glass, metal and cloth, giving each object its own presence.'),
    sp(0.48, 0.68, 0.09, "The smoker's kit", 'Smokers lit their pipes with embers from a pan like this. Clay pipes broke easily and were made in enormous numbers in the Republic.'),
])
A('Q17276246', '1066-fruit-still-life-with-shells-and-tulip', 'Fruit Still Life with Shells and Tulip', 'A blue and white Chinese dish heaped with quinces, pomegranates, apricots and grapes sits on a red cloth, with exotic shells, a tulip and insects around it.\nBalthasar van der Ast painted this in 1620, and it is his earliest known work. He looks down on the table from a high viewpoint, so that every object can be seen clearly, as was usual early in the century.', [
    sp(0.16, 0.76, 0.09, 'Shells', 'Exotic shells brought back by trading ships were eagerly collected and could fetch high prices, much like rare tulip bulbs.'),
    sp(0.73, 0.78, 0.08, 'A single tulip', 'The tulip was still a costly novelty. Within two decades the market for its bulbs rose to a famous peak and collapsed in 1637.'),
])
A('Q17276278', '1114-arcadian-landscape-with-saints-peter-and-john-healing-the-lame-man', 'Arcadian Landscape with Saints Peter and John', 'Under tall trees in a sunlit southern valley with temples, rocks and a waterfall, two apostles stop beside a man who cannot walk.\nJan van Huysum of Amsterdam dated this 1724 and 1725. He is known mainly for sumptuous flower pieces, but he also painted ideal landscapes like this one, which has a companion picture showing a similar imagined Italy with a bust of Flora.', [
    sp(0.13, 0.8, 0.08, 'The healing', 'In the Acts of the Apostles, Peter and John meet a lame beggar on their way to the temple. Instead of giving him money, they heal him.'),
    sp(0.26, 0.47, 0.09, 'An imagined antiquity', 'The domed and columned buildings belong to an ideal classical world. They suit the taste of the time for calm, orderly visions of Italy.'),
])
A('Q17276213', '955-self-portrait', 'Self-Portrait', 'A man in a fur-trimmed cap looks sharply over his shoulder with a frown, his hair untidy and his chin unshaven, against a wall of grained wood.\nHuygh Voskuyl of Amsterdam painted himself in 1638. The frown is simply that of a painter studying his own reflection. Such informality was rare in Dutch portraits, and only a few works by Voskuyl are known.', [
    sp(0.55, 0.4, 0.11, 'Mirror gaze', 'He seems to have been interrupted at work, but the intent stare is what comes of looking back and forth between a mirror and the panel.'),
    sp(0.92, 0.94, 0.05, 'Name and age', 'Voskuyl added his signature and recorded that he was forty-six, a small record of the man behind a little known name.'),
])

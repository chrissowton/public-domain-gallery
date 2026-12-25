# Batch 133: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17276044', '718-portrait-of-catharina-dierquens-1664-1715', 'Portrait of Catharina Dierquens', 'A young woman in pearls and flowing red and ochre draperies sits in a garden at dusk, gathering flowers in her lap.\nNicolaes Maes painted this around 1682, when she was about eighteen, as the companion to a portrait of her husband to be, Cornelis ten Hove. The costume is an invented antique style, but the hair follows the latest fashion.', [
    sp(0.33, 0.59, 0.1, 'Flowers', 'The blooms suit a young woman about to marry and soften the grand pose.'),
    sp(0.52, 0.41, 0.09, 'Pearls and red', 'Warm reds were a favourite of Maes. Against them the pearls and pale skin stand out sharply.'),
])
A('Q17276049', '730-portrait-of-elisabeth-troost-1730-1790', 'Portrait of Elisabeth Troost', 'A young woman in white satin, a soft cap and a lavender cape trimmed with fur sits beside a table covered with a carpet, holding a small box.\nGeorge van der Mijn painted this around 1758, as a companion to the portrait of her husband, the Amsterdam collector Cornelis Ploos van Amstel. She was a daughter of the painter Cornelis Troost.', [
    sp(0.48, 0.67, 0.09, 'A small box', 'The little box in her hand is shown with as much care as her face, one more sign of comfort and taste.'),
    sp(0.6, 0.82, 0.12, 'Shimmering satin', 'Broad folds of white silk catch the light against the deep green curtain.'),
])
A('Q17276087', '806-portrait-of-loef-vredericx-1590-1668-as-an-ensign', 'Loef Vredericx as an Ensign', "A man in a buff coat, green sash and broad hat stands with crossed legs on a tiled floor, holding a great banner over his shoulder.\nThomas de Keyser, then Amsterdam's most celebrated portraitist, painted this in 1626. Vredericx was a silversmith who chose to be shown as standard bearer of the city's civic militia.", [
    sp(0.78, 0.12, 0.11, 'The standard', 'The flag carries the Dutch lion and the words Pro Patria, for the fatherland.'),
    sp(0.46, 0.43, 0.09, 'Militia dress', "He wears a marksman's costume with an iron collar and a rapier, proud of his civic duty."),
])
A('Q21074783', '1128-winter-landscape-at-arnhem', 'Winter Landscape at Arnhem', 'Sleighs, skaters and players spread across a frozen river below a fortified gate with pointed towers, under a wide cloudy sky.\nSalomon van Ruysdael painted this in 1653. Winter scenes were very popular, though he made few of them. This one is notable for its lively incidents, deep view and fresh colour.', [
    sp(0.82, 0.57, 0.1, 'The town gate', 'The towers anchor the composition and lead the eye along the bank into the distance.'),
    sp(0.2, 0.86, 0.11, 'Fun on the ice', 'People ride a horse-drawn sleigh, play kolf, an early kind of ice hockey, and slip and fall.'),
])
A('Q17276191', '914-portrait-of-a-man', 'Portrait of a Man', 'A bearded man in a black hat and white collar turns to look out from a round panel, lettered around the edge.\nPieter Pietersz painted this in 1597. It belongs with the portrait of a woman painted on the same oak panel, which rejoined it in 1996. Who the couple were is not known.', [
    sp(0.9, 0.55, 0.06, 'Age sixty', 'The Latin lettering gives the date and states that the sitter was sixty years old.'),
    sp(0.5, 0.45, 0.14, 'A candid face', 'Ruddy skin and watchful eyes are painted directly and without flattery.'),
])
A('Q17276275', '1109-portrait-of-a-woman', 'Portrait of a Woman', 'An older woman in a white cap and pleated ruff looks steadily out from a round panel with a dark ground.\nPieter Pietersz painted this in 1597 as the companion to a portrait of a man of the same age. The two were painted on one piece of oak and were reunited in 1996.', [
    sp(0.88, 0.32, 0.06, 'Her age', 'The Latin inscription records that she was sixty in the year the picture was made.'),
    sp(0.5, 0.77, 0.11, 'The ruff', 'Crisp pleats of white linen frame the chin and set off the warm colour of the face.'),
])
A('Q17275995', '585-portrait-of-michiel-de-ruyter-1607-1676', 'Portrait of Michiel de Ruyter', "An admiral with long hair and a moustache stands by a globe in a richly trimmed coat, a baton in his hand, with a red curtain behind him and ships at sea beyond.\nFerdinand Bol painted this in 1667. De Ruyter, commander of the Dutch fleet, ordered it to celebrate his victory over the English in the Four Days' Battle of 1666.", [
    sp(0.12, 0.7, 0.1, 'The globe', 'It speaks of a life spent at sea and of the reach of Dutch naval power.'),
    sp(0.86, 0.55, 0.1, 'The flagship', 'His own ship rides in the background, a reminder of the battle being celebrated.'),
])
A('Q28113660', '257-portrait-of-stadholder-king-william-iii-1650-1702-surrounded-by-a-garland-of-flowers', 'William III in a Garland of Flowers', 'Roses, orange lilies and blossom are looped around a carved stone frame, at the centre of which is a small portrait.\nDaniel Seghers, an Antwerp flower specialist, painted this around 1660. The likeness of William III was added after his death by an unknown painter. It was probably a gift to Constantijn Huygens.', [
    sp(0.23, 0.12, 0.09, 'Orange blossom', 'Blossom and orange lilies play on the family name of the House of Orange.'),
    sp(0.5, 0.45, 0.1, 'The stone centre', 'Seghers often set flowers around sculpted stone, contrasting living colour with cool grey.'),
])
A('Q17275805', '120-portrait-of-ernestine-yolande-1594-1663-princess-of-ligne', 'Ernestine Yolande, Princess of Ligne', 'A woman in an enormous lace ruff, ropes of pearls and a jewelled headdress looks out from a dark ground, with her name lettered above.\nJan van Ravesteyn of The Hague painted her. She was married to Count Jan of Nassau, a half-brother of Johan Maurits who openly became a Catholic, to the displeasure of his Protestant family.', [
    sp(0.63, 0.14, 0.11, 'Pearl tiara', 'A costly headdress of pearls, with orange blossom in her hair, displays rank and recalls marriage.'),
    sp(0.52, 0.87, 0.09, 'A cross', 'The jewelled cross among the pearls declares the Catholic faith of the household.'),
])
A('Q17275799', '113-portrait-of-wolfert-van-brederode-1649-1679', 'Portrait of Wolfert van Brederode', 'A long-haired boy in a Roman style cuirass and a pink cloak holds a war hammer before a rocky bank and a distant landscape.\nJan Mijtens painted this around 1663, when the sitter was about fourteen. The costume alludes to his cavalry command, and the Italian scenery sets him apart from everyday life.', [
    sp(0.1, 0.85, 0.09, 'War hammer', 'The weapon, like the classical armour, casts the boy as a young commander.'),
    sp(0.45, 0.5, 0.12, 'Borrowed antiquity', 'A sweeping cloak and scaled breastplate dress him as a hero of ancient Rome.'),
])
A('Q17276236', '1055-interior-of-the-rembrandt-room-in-the-mauritshuis-in-1884', 'The Rembrandt Room in 1884', 'A red-walled gallery hung with gold frames centres on a large dark canvas set before a green curtain, with two chairs and several easels.\nAntoon Heijligers painted this in 1884. It records how the museum once displayed its Rembrandts, many years after King Willem I had first shaped the collection.', [
    sp(0.42, 0.56, 0.12, 'The Anatomy Lesson', "Rembrandt's group of surgeons takes pride of place. The king himself had ordered that it should hang here."),
    sp(0.2, 0.86, 0.1, 'A quiet visit', 'The empty chairs invite a visitor to sit and look, in a room with no one in it.'),
])
A('Q23752750', '219-battle-scene', 'Battle Scene', 'Horsemen and foot soldiers clash in a dense tangle on a slope, beneath drifting smoke and a heavy sky.\nPhilips Wouwerman painted this around 1655 to 1660. He was the leading horse painter of his century, and this is his largest picture. Prince William V came to own nine of his works.', [
    sp(0.41, 0.67, 0.1, 'Rider in red', 'In the confusion the man in red on a white horse is the one figure that stands out.'),
    sp(0.42, 0.4, 0.14, 'Gun smoke', 'The rolling cloud hides part of the fighting and adds to the sense of chaos.'),
])
A('Q17275797', '111-flowers-in-a-metal-vase', 'Flowers in a Metal Vase', 'A lavish bouquet of poppies, tulips, roses and ears of wheat bursts from a metal vase on a stone ledge, against darkness.\nAbraham Mignon, born in Frankfurt and active in Utrecht, painted this around 1670. His flower pieces resemble those of his master Jan Davidsz de Heem, with rather stronger shapes and colours.', [
    sp(0.53, 0.09, 0.08, 'The crowning poppy', 'A blazing orange bloom at the top draws the eye up through the whole arrangement.'),
    sp(0.6, 0.89, 0.08, 'Small visitors', 'A butterfly and other creatures at the ledge reward a closer look and hint at how briefly beauty lasts.'),
])
A('Q17276208', '943-vanitas-still-life', 'Vanitas Still Life', 'A skull rests on worn books beside an overturned glass, a quill, an open watch with a blue ribbon and a lamp that has gone out.\nPieter Claesz of Haarlem painted this in 1630. Each object recalls that life is short. He was known for a narrow palette, here mostly brown and green.', [
    sp(0.71, 0.38, 0.12, 'The skull', 'The plainest reminder of death dominates the table and catches the strongest light.'),
    sp(0.37, 0.8, 0.09, 'Time passing', 'The watch marks the hours running out. Its blue ribbon is one of the few touches of bright colour.'),
])
A('Q17275980', '558-beach-view', 'Beach View', 'Fishing boats have landed below low dunes, where people gather round the catch under a great sky of grey cloud.\nSimon de Vlieger, a specialist in sea pictures, painted this in 1643. He led the eye from a dark foreground on the right towards a bright horizon on the left.', [
    sp(0.77, 0.79, 0.09, 'Watchers on the dune', 'A well dressed pair look down on the work. Buyers of the picture may have seen themselves in them.'),
    sp(0.09, 0.83, 0.09, 'The landed catch', "Part of the fish lies on the sand while boats rest at the water's edge."),
])
A('Q17276245', '1065-council-of-the-gods', 'Council of the Gods', 'Gods and goddesses sit and lounge around a table on banks of cloud, with winged children above and a hilly country far below.\nCornelis van Poelenburch painted this around 1630 on copper. After some years in Rome he was among the first Utrecht painters to make southern landscapes, and his work was prized at several courts.', [
    sp(0.54, 0.45, 0.12, 'A cheerful meeting', 'The company talks and gestures in easy groups, a far cry from a solemn assembly.'),
    sp(0.45, 0.55, 0.1, 'Figures from statues', 'The nude goddesses are modelled on ancient sculpture the painter had seen in Italy.'),
])
A('Q17275749', '45-wooded-landscape-with-hunters-and-fortune-teller', 'Wooded Landscape with Hunters and Fortune Teller', 'A sandy path runs beneath huge oaks, where a group pauses to talk and a fallen tree stretches across the shadows.\nAbraham Govaerts, an Antwerp landscape specialist and probably a pupil of Jan Brueghel the Elder, painted this in 1612. Light falling on the path and the distant view to the left give the wood its sense of depth.', [
    sp(0.7, 0.81, 0.09, 'The fortune teller', 'Travellers stop to have their future read, a small drama beneath the towering trees.'),
    sp(0.37, 0.76, 0.11, 'The fallen tree', 'Its dark silhouette stands against the lit ground and helps to create depth.'),
])

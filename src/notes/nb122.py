# Batch 122: ten paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275734', '25-equestrian-portrait-of-pieter-de-roovere-1602-1652', 'Equestrian Portrait of Pieter de Roovere', """A man sits high on a chestnut horse beside a river and points with his whip at a salmon held up to him. Behind, men haul in their catch under a dark sky with a band of golden light along the horizon.
Aelbert Cuyp painted this around 1650. The rider is Pieter de Roovere, lord of Hardinxveld, where salmon fishing was the main source of income. Cuyp worked in nearby Dordrecht. He set the viewpoint very low, so that the lord towers impressively over anyone looking at him.""", [
    sp(0.32, 0.66, 0.07, 'Salmon', 'The fish is a statement of ownership and prosperity. Salmon were once plentiful in the great Dutch rivers, and the right to catch them was a valuable privilege.'),
    sp(0.8, 0.68, 0.08, 'Golden light', 'Cuyp became known for warm evening light of a kind associated with Italy. He never travelled there, and took it from Dutch painters who had, such as Jan Both.'),
])
A('Q17275756', '54-portrait-of-paulus-potter-1625-1654', 'Portrait of Paulus Potter', """A young man with long reddish hair turns in his chair to look out, one hand resting behind him. He wears a black velvet cloak, holds a palette and brushes, and has a canvas waiting on the easel.
Bartholomeus van der Helst signed this in 1654. The sitter is Paulus Potter, famous for his painting of a young bull, who died that year aged only twenty-eight. The portrait was painted shortly afterwards as a tribute. Van der Helst was then the most sought-after portrait painter in Amsterdam.""", [
    sp(0.37, 0.22, 0.09, 'A smooth manner', 'Smooth brushwork, clear colour and even light set Van der Helst apart from Rembrandt, who worked in the same city. Many wealthy patrons preferred this polished finish.'),
    sp(0.76, 0.69, 0.08, 'The tools of the trade', 'Palette and brushes present Potter as a working painter. In his short career he made animals the main subject of his pictures, painted from close observation.'),
])
A('Q17275763', '62-chickens-and-ducks', 'Chickens and Ducks', """A dog bursts in at the edge of a pond and the birds scatter. A splendid cockerel strides away, a white duck shelters her ducklings, and a pigeon takes to the air in a flurry of wings.
Melchior d'Hondecoeter painted this around 1680. He specialised in birds and gave them the drama other painters reserved for people. The picture has a companion showing geese and ducks. Both belonged to the family of Orange-Nassau and hung in the eighteenth century in Oranienstein Castle at Diez in Germany.""", [
    sp(0.19, 0.5, 0.08, 'The intruder', 'The barking dog is the cause of all the commotion. Its arrival lets the painter show wings, feathers and postures that a peaceful poultry yard would never offer.'),
    sp(0.37, 0.78, 0.1, 'A protective mother', 'The white duck shields her young. Scenes like this invited viewers to see human behaviour in birds, such as courage, motherly care, vanity and panic.'),
])
A('Q17275787', '94-a-young-woman-composing-a-piece-of-music', 'A Young Woman Composing a Piece of Music', """A young woman in a red jacket edged with fur sits writing out a song. A man leans over her chair to read it, another woman tunes or plays a lute, and a small spaniel stretches on the floor.
Gabriel Metsu painted this around 1664, and it ranks among the highlights of his work. He had a particular gift for fabrics: satin, velvet, fur and a thick table carpet are each given their own texture and sheen.""", [
    sp(0.18, 0.45, 0.08, 'The lute', 'A lute could stand for harmony, in particular the concord of a happy marriage. Making music together was also a favourite setting for courtship in Dutch painting.'),
    sp(0.17, 0.07, 0.08, 'A stormy sea', 'The picture above the mantelpiece shows a ship in rough water. It may answer the harmony of the lute with a warning that love is changeable.'),
])
A('Q17275874', '198-beach-view', 'Beach View', """On a summer day a little company settles beside a makeshift tent on the sand. A wagon and a carriage move along the beach, boats lie in the surf, and tall clouds fill most of the picture.
Adriaen van de Velde painted this small panel in the mid 1660s. The very low horizon makes it seem as if the viewer is sitting on the beach too. He excelled at capturing atmosphere, here the soft yellow sunlight of a mild afternoon.""", [
    sp(0.68, 0.24, 0.12, 'A sky in the leading role', 'With the horizon kept so low, the clouds become a subject in their own right. Great skies were a hallmark of Dutch landscape and coast painting.'),
    sp(0.1, 0.77, 0.08, 'A family of painters', 'Van de Velde came from a family of artists. His father and his brother, both called Willem, were celebrated for drawings and paintings of ships.'),
])
A('Q11824957', '595-portrait-of-a-man-from-the-lespinette-family', 'Portrait of a Man, possibly from the Lespinette Family', """A man with a mass of dark curls gazes past the viewer, his hands joined in prayer. He wears a fur-lined doublet and a gold chain, with a band of sky and a distant town behind him.
Hans Memling painted this small panel around 1485 to 1490. The sitter is not identified, but a coat of arms on the back suggests he belonged to the Lespinette family from France. When it was sold in London in 1894 it was thought to be by the Italian painter Antonello da Messina.""", [
    sp(0.32, 0.41, 0.08, 'Nothing smoothed away', 'Memling recorded the face in fine detail, down to the scar on the nose. This close attention to a particular person was a strength of early Netherlandish portraiture.'),
    sp(0.09, 0.6, 0.07, 'A view behind', 'Memling, born in Germany and working in Bruges, was the first northern painter to set portraits against landscapes, which gave them new depth.'),
])
A('Q17276271', '1105-wooded-landscape-with-cottages', 'Wooded Landscape with Cottages', """Sunlight and shadow cross a summer landscape. A farm nestles among tall trees, a sandy track leads past a small pool into the distance, and tiny figures are scattered along the way.
Meindert Hobbema painted this around 1665. He was the only known pupil of Jacob van Ruisdael and developed a lively touch of his own, using dozens of greens and browns for the foliage alone.""", [
    sp(0.86, 0.9, 0.08, 'Leading the eye', 'A hunter with his dogs in the foreground starts a chain of small figures, including children sailing a toy boat, that draws the eye deeper into the scene.'),
    sp(0.34, 0.45, 0.12, 'Late fame', 'Hobbema took a post checking wine measures in Amsterdam in 1668 and painted far less afterwards. British collectors later made his landscapes highly prized.'),
])
A('Q17275996', '596-still-life-with-a-roemer-and-watch', 'Still Life with a Roemer and Watch', """A tall green wine glass, a silver drinking cup, a fish on a pewter plate, a half-peeled lemon, a bread roll, hazelnuts and an open watch are spread over a table partly covered with a white cloth.
Willem Claesz Heda of Haarlem painted this in 1629. He specialised in breakfast and banquet pieces. A narrow range of browns and greys ties the objects together, while each material keeps its own kind of shine and reflection.""", [
    sp(0.23, 0.36, 0.1, 'A roemer', 'The roemer was a favourite glass for white wine. The blobs of glass on its broad stem gave a greasy hand a firm grip during a meal.'),
    sp(0.13, 0.79, 0.07, 'The watch', 'An open watch in a still life could remind viewers that time runs out, or recommend moderation amid good food and drink. Watches were also costly possessions.'),
])
A('Q22140340', '195-a-fishmonger-at-the-door', 'A Fishmonger at the Door', """A fishmonger doffs his hat on the threshold of a grand house. A woman in a red jacket and satin skirt waits inside with a small girl, who reaches towards a little dog on the tiled floor.
Jacob Ochtervelt painted this in 1663. A thick layer of old brown varnish long hid its colours and details, including the depth of the floor. Cleaning in 2006 brought them back, and the date above the doorway reappeared.""", [
    sp(0.3, 0.52, 0.09, 'On the threshold', 'Ochtervelt made a speciality of street sellers and musicians at the door. The doorway marks the line between the public street and the orderly private home.'),
    sp(0.27, 0.13, 0.07, 'A lost date', 'The year 1663, above the door opening, became visible again only when the varnish was removed. For Ochtervelt it was a particularly strong year.'),
])
A('Q17275875', '200-ships-in-the-roads', 'Ships in the Roads', """Sailing vessels rest on almost still water under a broad sky with heaped white clouds. A large three-masted ship is raising sail while small boats move about among the yachts.
Willem van de Velde the Younger painted this around 1658. He followed his father into marine art and was admired for the accuracy of his rigging and his calm seas. Father and son later moved to England, where they worked for the court of Charles II.""", [
    sp(0.7, 0.66, 0.09, 'Getting under way', 'The crew of the large ship are raising a headsail, and a passenger is being rowed ashore, so there is activity even on a windless day.'),
    sp(0.82, 0.86, 0.08, 'A decorated stern', 'The richly carved stern carries the red Dutch lion and the arms of Amsterdam, marks of the pride the Republic took in its ships and sea trade.'),
])

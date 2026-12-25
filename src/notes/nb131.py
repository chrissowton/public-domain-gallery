# Batch 131: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275838', '161-the-doctor-s-examination', "The Doctor's Examination", 'A young woman weeps while a man in a fur cap holds a glass flask up to the light, an angry man glares from one side and a youngster grins out at the viewer.\nGodefridus Schalcken painted this around 1690 as the companion to a scene of a useless moral lesson. It shows what follows when the warning goes unheeded.', [
    sp(0.54, 0.41, 0.09, 'The flask', 'The quack is examining her urine and claims to see a tiny child swimming in it, as proof that she is expecting.'),
    sp(0.87, 0.33, 0.09, 'A rude joke', "The grinning onlooker makes an obscene gesture, inviting the viewer to laugh at the young woman's trouble."),
])
A('Q17275949', '429-posthumous-portrait-of-mary-i-stuart-1631-1660-with-a-servant', 'Posthumous Portrait of Mary Stuart with a Servant', 'A pale woman in white satin, a feathered turban and a brilliant feathered cloak stands while a Black servant fastens pearls at her wrist and side.\nAdriaen Hanneman painted this around 1664. Mary Stuart, an English princess and widow of the stadholder Willem II, had died at twenty-nine. She is dressed as if for a masked ball.', [
    sp(0.66, 0.62, 0.11, 'Feathers from Brazil', 'The vivid cloak is Brazilian featherwork, a rare and exotic treasure to own.'),
    sp(0.2, 0.52, 0.1, 'The servant', 'She takes no notice of the young man beside her. He is used as an exotic accessory, setting off her fair skin and rank.'),
])
A('Q17276107', '837-the-triumph-of-rome-the-youthful-emperor-constantine-honouring-rome', 'The Triumph of Rome', 'A woman personifying Rome sits enthroned among attendants and soldiers, while a young man in armour stands to the right.\nPeter Paul Rubens made this oil sketch around 1622 to 1623 for a series of tapestries on the life of Constantine, ordered by Louis XIII of France. It is the only design in the series that was never carried out.', [
    sp(0.28, 0.87, 0.09, 'The she-wolf', 'The wolf suckling twin boys recalls Romulus and Remus and marks the seated figure as Rome.'),
    sp(0.72, 0.62, 0.09, 'Young Constantine', 'The future emperor, in shining armour, comes forward to honour the city.'),
])
A('Q17275892', '225-portrait-of-william-i-1533-1584-prince-of-orange', 'Portrait of William the Silent', 'A man with a grizzled beard, a black cap, a broad white ruff and a fur collar looks out with a steady, tired expression.\nAdriaen Thomasz Key painted this around 1579, when William of Orange, leader of the Dutch revolt, was about forty-six. It is counted among the finest likenesses of the man called the Father of the Fatherland.', [
    sp(0.58, 0.35, 0.12, 'The face', 'Though the panel once suffered a major crack, the face came through unharmed.'),
    sp(0.55, 0.83, 0.12, 'Repaired clothing', 'Conservators rebuilt the damaged shoulder and dress with the help of two other portraits of William by Key.'),
])
A('Q17276276', '1110-the-adoration-of-the-shepherds', 'The Adoration of the Shepherds', 'In a ruined stable Mary lifts the cloth to show her newborn son to shepherds who kneel and lean in, while Joseph looks on.\nJan de Bray painted this in 1665. He came from a Haarlem family of painters and architects and specialised in portraits and history pictures. Warm light and muted colour make the scene feel close and tender.', [
    sp(0.49, 0.67, 0.09, 'The newborn', 'The child lies on a white cloth in a rough wooden manger, the brightest point in the picture.'),
    sp(0.79, 0.55, 0.11, 'Kneeling visitors', 'Their bowed heads and gentle gestures express wonder without any show.'),
])
A('Q17276277', '1113-arcadian-landscape-with-a-bust-of-flora', 'Arcadian Landscape with a Bust of Flora', 'Women and shepherds gather in a woodland clearing to make offerings before the bust of a goddess, with a stream, an ancient town and rocky hills beyond.\nJan van Huysum painted this in 1724 to 1725. Best known for lavish flower pieces, he never went to Italy and probably built this golden southern scene from the work of other artists.', [
    sp(0.2, 0.68, 0.09, 'Offering to Flora', 'Flora was the goddess of flowers, a fitting choice for a painter famous for them.'),
    sp(0.68, 0.51, 0.11, 'An invented south', 'The crag, the classical buildings and the warm light evoke an ideal Italy rather than any real place.'),
])
A('Q17276238', '1057-shepherd-with-flute-self-portrait', 'Shepherd with Flute', 'A man wrapped in sheepskin and crowned with ivy turns to glance over his shoulder, a flute still in his hand.\nJacob Backer painted this around 1637. It is a tronie, a study of a type rather than a portrait, though Backer may have used his own features for the shepherd.', [
    sp(0.49, 0.18, 0.12, 'Ivy wreath', 'The leaves and the fleece place the figure in the idyllic world of pastoral poetry, then much in fashion.'),
    sp(0.28, 0.78, 0.09, 'A paused tune', 'He seems to have broken off playing to look round. Backer worked quickly and left the ochre underlayer showing in places.'),
])
A('Q17276196', '920-the-caudle-makers', 'The Caudle Makers', 'An old woman in a dark hood stirs a silver bowl while an old man in a tall hat grates spice beside a small table.\nJan Steen painted this around 1665 to 1670. The title, given only in 1881, names a spiced drink served to visitors after a birth, but there is no sign of a baby here.', [
    sp(0.45, 0.66, 0.08, 'Brandy in the bowl', 'The usual makings of caudle are missing. The scene may mock a quack remedy meant to warm an old body.'),
    sp(0.71, 0.6, 0.09, 'Grating spice', 'The man bends eagerly to his task, which adds to the comedy of this elderly pair.'),
])
A('Q17276198', '921-joseph-explaining-the-dreams-of-the-baker-and-the-cupbearer', 'Joseph Explaining the Dreams of the Baker and the Cupbearer', "In a prison chamber with a tiled floor, a young man in red explains something to two companions seated at a table and on a bed.\nThis small panel of about 1500 is attributed to Jan Mostaert, the leading painter in Haarlem in the early sixteenth century. It tells the Bible story of Joseph's imprisonment in Egypt.", [
    sp(0.64, 0.17, 0.09, 'Dreams in bubbles', "Each man's dream floats above his head, rather like the thought balloon in a comic strip."),
    sp(0.28, 0.54, 0.1, 'Joseph', 'Dressed in red and counting off his points, he tells the cupbearer and the baker what their dreams foretell.'),
])
A('Q17276195', '919-fighting-peasants', 'Fighting Peasants', 'Outside a tumbledown inn a group of villagers crowd round a table with cards, grabbing and shoving at one another.\nAdriaen Brouwer painted this around 1625 to 1626. A Flemish artist who spent time in Amsterdam and Haarlem, he helped to establish pictures of peasant life, which Dutch collectors found highly entertaining.', [
    sp(0.24, 0.63, 0.09, 'The card game', 'Cards and drink are behind the quarrel, a familiar lesson about losing self-control.'),
    sp(0.55, 0.55, 0.11, 'Tempers flare', 'What began as an idle game has turned rowdy, and hands are reaching out in anger.'),
])
A('Q17276110', '841-portrait-of-floris-van-egmond-1469-1539', 'Portrait of Floris van Egmond', 'A nobleman in a wide black hat, pink brocade and a white mantle edged with dark fur stands before a blue background.\nJan Gossaert painted this in 1519, the year after Floris, Count of Buren and Leerdam, became stadholder of Holland, Zeeland and West Friesland. The painter took great care over the rich materials.', [
    sp(0.44, 0.88, 0.08, 'Golden Fleece', 'The pendant on its velvet ribbon shows membership of the Order of the Golden Fleece, a high honour.'),
    sp(0.54, 0.13, 0.12, 'The great hat', "The broad slashed cap was the height of fashion and frames the sitter's face."),
])
A('Q17275760', '57-ambulatory-of-the-nieuwe-kerk-in-delft-with-the-tomb-of-william-the-silent', 'Ambulatory of the Nieuwe Kerk in Delft', 'Tall white columns rise to high vaults, with visitors and dogs on a tiled floor and a monument glimpsed between the pillars.\nGerard Houckgeest painted this in 1651. The view is from behind the tomb of William of Orange, with the nave to one side and the curving aisle to the other, a daring diagonal composition.', [
    sp(0.47, 0.73, 0.09, 'The royal tomb', 'The monument to William the Silent made this church a place of national pride that many people came to see.'),
    sp(0.8, 0.93, 0.07, 'Tricky tiles', 'The black and white floor on the right is slightly distorted, a sign that the difficult perspective tested the painter.'),
])

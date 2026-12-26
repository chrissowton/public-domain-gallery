# Batch 198: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET442491', 'Saints Peter and Paul', 'Two apostles turn toward us out of darkness, one holding keys and the other a sword hilt.\nBartolomeo Manfredi was among the closest followers of Caravaggio in Rome. Strong light, bold drapery and searching eyes make the founders of the church seem like living men standing very close. They seem to interrupt a debate.', [
    sp(0.260, 0.363, 0.07, 'Saint Peter', 'A wrinkled brow and grey beard give him an earthy, watchful look.'),
    sp(0.717, 0.363, 0.07, 'Saint Paul', 'Wide dark eyes and a long beard mark the younger-looking companion.'),
    sp(0.479, 0.657, 0.06, 'Keys', 'The keys of heaven are the traditional sign of Peter.'),
], ['Metropolitan Museum of Art: Saints Peter and Paul', 'https://www.metmuseum.org/art/collection/search/442491'])
A('MET647338', 'Saint Francis in Ecstasy', 'Saint Francis kneels on a rock and embraces a crucifix beneath a stormy sky.\nGiovanni Benedetto Castiglione of Genoa painted with a free, fluent touch. A skull, books and wild plants surround the friar, setting his intense prayer in a lonely and rugged place. Heavy clouds part above the lonely hill.', [
    sp(0.515, 0.188, 0.07, 'Upturned face', 'His lifted eyes express rapture as light breaks behind him.'),
    sp(0.682, 0.177, 0.06, 'Crucifix', 'He clasps the wooden cross close against his cheek. It is rough.'),
    sp(0.652, 0.908, 0.05, 'Skull', 'A reminder of death rests beside an open book. Pages curl.'),
], ['Metropolitan Museum of Art: Saint Francis in Ecstasy', 'https://www.metmuseum.org/art/collection/search/647338'])
A('MET712946', 'The Calling of Saint Matthew', 'Christ faces Matthew across a table of coins in a dim room.\nBattistello Caracciolo was the first great Neapolitan follower of Caravaggio. Deep shadow, warm orange and blue cloaks and expressive hands turn the summons to a tax collector into a quiet, tense exchange. One man at the right bends over to see.', [
    sp(0.386, 0.242, 0.07, 'Christ', 'A calm, direct face looks out from the centre of the group.'),
    sp(0.234, 0.57, 0.06, 'Open hand', 'The outstretched fingers carry the invitation to follow. It points gently.'),
    sp(0.498, 0.715, 0.06, 'Coins', 'Money lies on the table where the tax collector sat.'),
], ['Metropolitan Museum of Art: The Calling of Saint Matthew', 'https://www.metmuseum.org/art/collection/search/712946'])
A('MET655744', 'William Edward Dighton (1822–1853) in Middle Eastern Dress', 'A bearded man in a white turban and crimson robe holds a drawing board.\nFrederick Goodall painted his friend Dighton, a fellow landscape artist who had travelled in Egypt. The sitter pauses in his work and looks out, the warm reds glowing against a dark background. The painted board rests easily on his knee.', [
    sp(0.451, 0.216, 0.08, 'Turban', 'Folds of white cloth frame a calm, bearded face. He looks calm.'),
    sp(0.554, 0.622, 0.06, 'Drawing hand', 'He holds a slender tool above the dark board. It is poised.'),
    sp(0.319, 0.764, 0.09, 'Crimson robe', 'Loose red folds fill the lower half of the picture.'),
], ['Metropolitan Museum of Art: William Edward Dighton (1822–1853) in Middle Eastern Dress', 'https://www.metmuseum.org/art/collection/search/655744'])
A('MET926221', 'Cedars of Lebanon', 'Ancient cedars spread their flat branches over a rocky, sunlit slope.\nAntoine-Alphonse Montfort travelled through the eastern Mediterranean as a young painter. Dated 1837, this careful view records the famous mountain trees, their dark crowns set against brown earth and blue sky. Small figures and shadows would hardly disturb this quiet place on the high mountain.', [
    sp(0.507, 0.220, 0.09, 'Cedar crown', 'Tiered branches spread wide above a thick old trunk. It is flat.'),
    sp(0.487, 0.807, 0.07, 'Dark boulder', 'A large rock anchors the foreground of the hillside. Its face is dark.'),
    sp(0.762, 0.560, 0.07, 'Stony slope', 'Pale stones are scattered across the warm, dry ground. Shrubs grow there.'),
], ['Metropolitan Museum of Art: Cedars of Lebanon', 'https://www.metmuseum.org/art/collection/search/926221'])
A('MET852668', 'Picquigny', 'A clear green river flows past the houses of a small French town.\nFrits Thaulow, a Norwegian painter, was celebrated for his skill with moving water. Painted in 1899 in Picardy, it sets rippling reflections against ochre walls, red roofs, tall trunks and a church tower. Small figures stand by the road near the water.', [
    sp(0.467, 0.508, 0.1, 'Flowing water', "Swirls of green and silver show the current's movement. Light dances."),
    sp(0.612, 0.106, 0.05, 'Church tower', 'A square tower rises above the clustered rooftops. It catches sun.'),
    sp(0.239, 0.249, 0.08, 'Riverside houses', 'Warm plaster walls and steep roofs line the far bank.'),
], ['Metropolitan Museum of Art: Picquigny', 'https://www.metmuseum.org/art/collection/search/852668'])
A('MET910384', 'A Book Peddler', 'A young street seller in a huge black hat offers printed sheets and carries a basket.\nThis unnamed painter worked in northern Italy late in the seventeenth century. The careful attention to clothes, goods and the wary face gives an ordinary trader unusual presence. A stone pillar with a posted paper stands behind.', [
    sp(0.530, 0.253, 0.07, 'Wide hat', 'The enormous brim frames a serious young face. A tall crown rises.'),
    sp(0.566, 0.654, 0.06, 'Printed sheets', 'He holds out news and pictures for passers-by to buy.'),
    sp(0.763, 0.578, 0.06, 'Basket', 'A woven basket hangs from his arm with more wares.'),
], ['Metropolitan Museum of Art: A Book Peddler', 'https://www.metmuseum.org/art/collection/search/910384'])
A('MET828497', 'An Old Man with a Dog', 'An old man with a white beard cradles a small dog against his cheek.\nGiacomo Ceruti of Milan is known for his honest, sympathetic pictures of poor people. Both man and pet look straight out, sharing a bond made vivid by the plain dark ground. The brushwork is rich and direct.', [
    sp(0.489, 0.324, 0.07, 'The man', 'Deep eyes and ruddy cheeks tell of a hard, long life.'),
    sp(0.791, 0.469, 0.07, 'The dog', 'A little pug-like face gazes out with bright eyes. Its ears droop.'),
    sp(0.854, 0.669, 0.06, 'Holding hand', 'His knotted fingers support the animal gently. The nails are clear.'),
], ['Metropolitan Museum of Art: An Old Man with a Dog', 'https://www.metmuseum.org/art/collection/search/828497'])
A('MET435604', 'A Bashi-Bazouk', 'A soldier of the Ottoman irregular forces sits on a stone block holding a pipe.\nCharles Bargue was a skilled French painter and draughtsman who made only a small number of oils. Painted in 1875, the gleaming silk, turban and bare feet emerge from a deep shadow. Scraps and a small glass lie around the block.', [
    sp(0.560, 0.288, 0.07, 'Turban', 'A wound headcloth tops the turned profile. Its folds are rich.'),
    sp(0.408, 0.611, 0.06, 'Water pipe', 'A glass vessel and long stem rest by his knee.'),
    sp(0.348, 0.783, 0.05, 'Bare foot', 'His foot extends over the edge of the stone. A shoe lies below.'),
], ['Metropolitan Museum of Art: A Bashi-Bazouk', 'https://www.metmuseum.org/art/collection/search/435604'])
A('MET435615', 'Portrait of a Man', 'A man in a red cap and pink scarf looks past us before a fine landscape.\nFra Bartolomeo trained in Florence and later became a Dominican friar. Painted shortly after 1497, this small likeness combines close observation of the face with delicate trees and distant towers. A golden hill rises behind the shoulder.', [
    sp(0.537, 0.202, 0.07, 'Red cap', 'A bright cap tops straight brown hair. It sits low on the head.'),
    sp(0.450, 0.371, 0.07, 'Face', 'Firm lips and a steady gaze give a shrewd expression.'),
    sp(0.101, 0.357, 0.06, 'Slender trees', 'Feathery foliage rises above a distant town. They rise into pale sky.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/435615'])
A('MET435671', 'The Angel Appearing to Zacharias', 'A priest in richly coloured robes turns as a tall angel appears beside the altar.\nWilliam Blake, poet and visionary artist, painted this around 1800 for his patron Thomas Butts. Candles, smoke and golden light set the scene in which the birth of John the Baptist is foretold. The mood is hushed and solemn.', [
    sp(0.356, 0.433, 0.07, 'Zacharias', 'The old priest stands in a jewelled breastplate and blue robe.'),
    sp(0.712, 0.433, 0.08, 'The angel', 'A winged figure raises a hand to deliver the message.'),
    sp(0.153, 0.606, 0.08, 'Lampstand', 'A many-branched candlestick glows at the left. Its flames rise high.'),
], ['Metropolitan Museum of Art: The Angel Appearing to Zacharias', 'https://www.metmuseum.org/art/collection/search/435671'])
A('MET435709', 'John Taylor Johnston (1820–1893)', 'An elderly man with white side whiskers sits squarely in a red armchair.\nLéon Bonnat was one of the most sought-after portraitists in Paris. Painted in 1880, this shows Johnston, a railway executive and the first president of the Metropolitan Museum, in sober dark dress. The deep brown background adds to the gravity.', [
    sp(0.500, 0.274, 0.07, 'Face', 'Bright light falls on a firm and thoughtful expression. The brow is high.'),
    sp(0.474, 0.622, 0.07, 'Clasped hands', 'His hands rest together calmly in his lap. A ring shows.'),
    sp(0.695, 0.698, 0.06, 'Red chair', 'Crimson upholstery and carved wood show at the side. It frames him.'),
], ['Metropolitan Museum of Art: John Taylor Johnston (1820–1893)', 'https://www.metmuseum.org/art/collection/search/435709'])
A('MET435756', 'A Classical Landscape', 'Figures in robes gather by steps, water and tall trees under an evening sky.\nSébastien Bourdon admired Nicolas Poussin and often built landscapes from ancient ruins and calm geometry. A rearing horse statue, tombs and palms evoke an imagined classical world. Water channels and stone terraces lead the eye into the distance.', [
    sp(0.138, 0.362, 0.08, 'Horse statue', 'A pale rearing horse stands high above the stonework. It crowns a tomb.'),
    sp(0.386, 0.683, 0.07, 'Robed figures', 'Three people in white and red pause to talk. A pool lies near.'),
    sp(0.702, 0.268, 0.1, 'Tall pines', 'Slim trunks carry heavy crowns across the sky. They shade the path.'),
], ['Metropolitan Museum of Art: A Classical Landscape', 'https://www.metmuseum.org/art/collection/search/435756'])
A('MET435772', 'Sentimental Conversation', 'A gentleman and a lady in a fur-trimmed jacket talk beside a sunlit window.\nQuirijn van Brekelenkam painted quiet Dutch interiors in the manner of Leiden. A violin, a silver jug and a large landscape painting on the wall suggest music, refinement and courtship. Leaded panes let in a soft light.', [
    sp(0.354, 0.397, 0.05, 'Gentleman', 'He leans forward with a lively and attentive look. His collar is white.'),
    sp(0.627, 0.438, 0.06, 'Lady', 'Seated in red velvet, she turns calmly toward him. Fur trims her coat.'),
    sp(0.218, 0.820, 0.06, 'Violin', 'The instrument rests against the chair on the floor. A bow lies near.'),
], ['Metropolitan Museum of Art: Sentimental Conversation', 'https://www.metmuseum.org/art/collection/search/435772'])
A('MET435776', 'Joseph Interpreting the Dreams of Pharaoh', 'A crowd gathers before the king in a great hall of fanciful Renaissance architecture.\nJörg Breu the Younger worked in Augsburg, a city open to Italian taste. Carved pilasters, a painted ceiling, hanging garlands and two dogs surround the biblical story of Joseph. The pale colours give the whole scene an airy lightness.', [
    sp(0.49, 0.637, 0.08, 'Court', 'Richly dressed officials press around the central scene. Hats crowd together.'),
    sp(0.527, 0.918, 0.05, 'Hound', 'A pale dog scratches itself on the tiled floor. A second dog trots.'),
    sp(0.49, 0.146, 0.09, 'Painted ceiling', 'Deep wooden beams and coffers recede in perspective. Garlands hang below.'),
], ['Metropolitan Museum of Art: Joseph Interpreting the Dreams of Pharaoh', 'https://www.metmuseum.org/art/collection/search/435776'])
A('MET435835', 'Portrait of a Woman', 'A young woman in a jewelled blue and ivory gown rests a hand near a small dog.\nBernardino Campi was a leading painter of Cremona and teacher of Sofonisba Anguissola. The long figure, green backdrop and fine fabrics express elegance and family standing. A red cloth covers the table beside her.', [
    sp(0.522, 0.138, 0.06, 'Face', 'A composed oval face is framed by netted auburn hair.'),
    sp(0.818, 0.502, 0.06, 'Little dog', 'A brown and white pet sits on the cushioned table.'),
    sp(0.475, 0.846, 0.08, 'Fur piece', 'She holds a soft fur on a golden chain. Its fur is striped.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/435835'])
A('MET435860', 'Portrait of a Venetian Senator', 'A bearded man in a red robe and black cap is seen behind a stone ledge.\nVincenzo Catena was a Venetian painter influenced by Giovanni Bellini and Giorgione. The broad shape, the sideways gaze and the plain grey wall give this official a grave authority. The beard is painted with great care.', [
    sp(0.624, 0.271, 0.07, 'Profile gaze', 'He looks away with a heavy-lidded, thoughtful eye. His cap is black.'),
    sp(0.233, 0.693, 0.09, 'Black stole', 'A dark band crosses the shoulder of the crimson robe.'),
    sp(0.575, 0.929, 0.06, 'Ledge', 'A painted stone parapet separates him from the viewer. It is pale grey.'),
], ['Metropolitan Museum of Art: Portrait of a Venetian Senator', 'https://www.metmuseum.org/art/collection/search/435860'])
A('MET435955', 'Portrait of a Man with Gloves', 'A young man in black, with a flat cap and goatee, holds his gloves against a green ground.\nCorneille de Lyon, born in The Hague, worked in Lyon and became painter to the French court. His small portraits are admired for their fine, smooth and truthful faces. A thin white collar edges the dark doublet.', [
    sp(0.52, 0.25, 0.07, 'Face', 'Light eyes and a neat moustache give a reserved expression.'),
    sp(0.52, 0.167, 0.07, 'Flat cap', 'A soft black cap sits at a slight tilt. Its brim is soft.'),
    sp(0.633, 0.939, 0.05, 'Gloves', 'Pale gloves are bunched in his hand at the bottom.'),
], ['Metropolitan Museum of Art: Portrait of a Man with Gloves', 'https://www.metmuseum.org/art/collection/search/435955'])
A('MET435956', 'Portrait of a Man with a Black-Plumed Hat', 'A red-bearded man in a feathered hat looks out from a green background.\nCorneille de Lyon painted many courtiers on small panels in the 1530s and later. The black plume, dark doublet and white sleeves make a crisp pattern around the closely studied face. The painted ledge closes the bottom edge.', [
    sp(0.502, 0.276, 0.07, 'Face', 'Steady eyes and arched brows engage the viewer directly. The mouth is firm.'),
    sp(0.739, 0.221, 0.06, 'Black plume', 'A curling feather hangs from the side of the hat.'),
    sp(0.502, 0.431, 0.07, 'Red beard', 'Fine strokes describe the full beard. It covers his chest widely.'),
], ['Metropolitan Museum of Art: Portrait of a Man with a Black-Plumed Hat', 'https://www.metmuseum.org/art/collection/search/435956'])
A('MET436049', 'Philip IV (1605–1665) in Parade Armor', 'The young king of Spain stands in black and gold armour before red curtains.\nGaspar de Crayer was a Flemish court painter who worked mainly in Brussels. The glittering suit, baton and plumed helmet on the table proclaim royal power and military rank. Everything about the pose is formal and proud.', [
    sp(0.542, 0.089, 0.05, 'Royal face', 'A long pale face rises above a stiff white collar.'),
    sp(0.523, 0.563, 0.09, 'Gilded armour', 'Rich golden patterns cover the dark steel. Gold scrolls cover each limb.'),
    sp(0.147, 0.344, 0.07, 'Helmet', 'A plumed helmet rests on the red table. Its crest is bright.'),
], ['Metropolitan Museum of Art: Philip IV (1605–1665) in Parade Armor', 'https://www.metmuseum.org/art/collection/search/436049'])
A('MET436224', 'Awaiting the Reply', "Men crowd a ship's cabin, watching by lamplight for a signal.\nRobert Charles Dudley recorded the voyages that laid the Atlantic telegraph cable. Here engineers and officers wait anxiously around a table of instruments, with loops of cable lying on the wooden floor. Charts and papers cover the walls of the crowded room.", [
    sp(0.427, 0.472, 0.07, 'Seated engineer', 'A bearded man leans over the instruments at the table.'),
    sp(0.732, 0.546, 0.05, 'Lamp', 'A small flame lights the faces from the right. It glows warmly.'),
    sp(0.488, 0.905, 0.08, 'Coiled cable', 'Dark loops of wire lie across the planks. Coils overlap there.'),
], ['Metropolitan Museum of Art: Awaiting the Reply', 'https://www.metmuseum.org/art/collection/search/436224'])
A('MET436861', 'A Masked Ball in Bohemia', 'Costumed revellers fill the galleries and floor of a painted theatre hall.\nAndreas Altomonte designed stage scenery and decorations for the Austrian nobility. Painted around 1748, this lively design shows masks, comic characters and grand spectators enjoying a festive evening. Columns, scrolls and painted arches divide the hall into lively compartments.', [
    sp(0.508, 0.345, 0.08, 'Balcony', 'Noble guests watch from behind a draped red rail. Some wear masks.'),
    sp(0.081, 0.851, 0.06, 'Dancing couple', 'A pair in bright costume step forward at the left.'),
    sp(0.508, 0.872, 0.08, 'Central doorway', 'A tall wooden door anchors the painted architecture. Figures sit beside it.'),
], ['Metropolitan Museum of Art: A Masked Ball in Bohemia', 'https://www.metmuseum.org/art/collection/search/436861'])
A('MET436976', 'Still Life with Poppy, Insects, and Reptiles', 'A red poppy rises from a shadowy forest floor alive with small creatures.\nOtto Marseus van Schrieck specialised in close views of plants, lizards, snakes and insects, which he studied from life. Butterflies flutter in the dark around the tall stem. Each creature is drawn with patient, careful accuracy.', [
    sp(0.616, 0.132, 0.08, 'Poppy flower', 'The ragged red bloom glows against the darkness. Its petals curl.'),
    sp(0.247, 0.264, 0.04, 'Butterfly', 'An orange butterfly hovers at the left of the stem.'),
    sp(0.179, 0.903, 0.07, 'Forest floor', 'Lizards, snails and fungi hide among the low leaves. It is very dim.'),
], ['Metropolitan Museum of Art: Still Life with Poppy, Insects, and Reptiles', 'https://www.metmuseum.org/art/collection/search/436976'])
A('MET437255', 'Portrait of a Knight of Malta', 'A man in black with a white eight-pointed cross holds a letter.\nMirabello Cavalori was a Florentine painter of the circle of the Medici court. Painted in 1566, the sitter is probably Jacopo Salviati, shown with a direct gaze and elegant hands. A red table edge supports the other hand.', [
    sp(0.499, 0.183, 0.07, 'Face', 'A short dark beard frames a confident, searching look. He turns slightly.'),
    sp(0.452, 0.577, 0.07, 'Maltese cross', 'The white cross marks membership of a religious order. It stands out sharply.'),
    sp(0.094, 0.508, 0.06, 'Letter', 'He holds a folded paper as if just opened. It bears writing.'),
], ['Metropolitan Museum of Art: Portrait of a Knight of Malta', 'https://www.metmuseum.org/art/collection/search/437255'])
A('MET437476', 'The Dance', 'Small figures dance on a sandy bank beneath crags and a rushing waterfall.\nHubert Robert painted this tall panel as part of a set of decorations in the late 1770s. Lush trees, blue sky and music making turn wild scenery into a holiday. Travellers and a few animals pause on the ledge.', [
    sp(0.418, 0.678, 0.08, 'Waterfall', 'White water tumbles between the dark rocks. Mist rises where it falls.'),
    sp(0.439, 0.897, 0.06, 'Dancers', 'Figures whirl together in the foreground. Onlookers sit nearby on the sand.'),
    sp(0.544, 0.177, 0.09, 'Trees on the cliff', 'Golden-green foliage crowns the steep rock. They lean out over the gorge.'),
], ['Metropolitan Museum of Art: The Dance', 'https://www.metmuseum.org/art/collection/search/437476'])
A('MET437477', 'The Fountain', 'A tall column with a statue stands above a basin where people gather water.\nHubert Robert drew on years in Rome to invent views of ancient monuments. A long aqueduct recedes into a warm evening sky in this decorative panel of the late 1770s. Trees with wide crowns soften the hard lines.', [
    sp(0.281, 0.282, 0.07, 'Statue', 'A figure stands on top of the slender column. It faces the sky.'),
    sp(0.34, 0.897, 0.08, 'Fountain basin', 'Women fill vessels and chat beside the water. A spout pours in.'),
    sp(0.792, 0.668, 0.08, 'Aqueduct', 'A row of tall arches runs into the distance. They fade to shade.'),
], ['Metropolitan Museum of Art: The Fountain', 'https://www.metmuseum.org/art/collection/search/437477'])
A('MET437481', 'Wandering Minstrels', 'Musicians play below an obelisk and a grand palace with statues.\nHubert Robert painted this tall scene as one of a series of decorative panels. Passers-by and listeners at the windows share the music under a broad sky of heaped clouds. Water flows into a round basin at the left.', [
    sp(0.141, 0.334, 0.07, 'Obelisk', 'A tapering stone shaft rises above the fountain. A small ball tops it.'),
    sp(0.279, 0.897, 0.06, 'Musicians', 'A small group performs in the square. Children gather round to listen.'),
    sp(0.792, 0.689, 0.08, 'Statue', 'A white marble figure stands by the palace door. It holds a pose.'),
], ['Metropolitan Museum of Art: Wandering Minstrels', 'https://www.metmuseum.org/art/collection/search/437481'])
A('MET437647', 'Spring in Brittany', 'Bare slender trees rise from a green slope dotted with yellow primroses.\nPaul Sébillot, a Breton, painted before devoting himself to collecting the folklore of his region. Painted in 1874, the cool sky and fresh grass capture the first days of the season. A narrow path winds up between mossy rocks.', [
    sp(0.245, 0.299, 0.1, 'Bare trunks', 'Thin ivy-covered trees stripe the pale blue sky. Few leaves remain.'),
    sp(0.304, 0.859, 0.09, 'Primroses', 'Small yellow flowers scatter across the dark turf. They mark spring.'),
    sp(0.874, 0.964, 0.04, 'Painted name', 'The name is painted small near the lower corner. The date follows it.'),
], ['Metropolitan Museum of Art: Spring in Brittany', 'https://www.metmuseum.org/art/collection/search/437647'])
A('MET437779', 'Peasants Dancing and Feasting', 'Villagers dance and drink outside an inn beneath a rosy evening sky.\nDavid Teniers the Younger was the most popular Flemish painter of country life. Scores of small figures, leafy trees and a distant church make a generous picture of a village holiday. Some guests sit at tables while others look on.', [
    sp(0.427, 0.819, 0.09, 'Dancers', 'Couples spin together in the open yard. A piper keeps the time.'),
    sp(0.875, 0.462, 0.07, 'Inn', 'A thatched house with a chimney stands at the right.'),
    sp(0.224, 0.554, 0.05, 'Distant church', 'A tower rises beyond the fence against the sunset. Birds fly above.'),
], ['Metropolitan Museum of Art: Peasants Dancing and Feasting', 'https://www.metmuseum.org/art/collection/search/437779'])
A('MET437897', "Abraham's Parting from the Family of Lot", 'A tall old man in a turban raises a hand as he speaks to those seated at a meal.\nJan Victors, a pupil of the school of Rembrandt, favoured Old Testament stories. Food, a white cloth and a watching dog give the farewell a homely setting. Younger women sit beside them and share the food.', [
    sp(0.722, 0.194, 0.07, 'Abraham', 'His white beard and turban mark the departing patriarch. He gestures outward.'),
    sp(0.285, 0.423, 0.06, 'Lot', 'He rests his head on his hand, listening sadly. His eyes are sad.'),
    sp(0.508, 0.777, 0.09, 'Meal', 'Bread and roast meat lie on a white cloth. A carpet lies under.'),
], ["Metropolitan Museum of Art: Abraham's Parting from the Family of Lot", 'https://www.metmuseum.org/art/collection/search/437897'])
A('MET438134', 'Saint Catherine of Alexandria in Prison', 'A richly dressed saint sits in a dark cell as a white dove brings light.\nPaolo Veronese, one of the great colourists of Venice, painted shimmering silk with unmatched ease. Her palm and the broken wheel nearby recall the story of her martyrdom. A dark barred window shows where she is held.', [
    sp(0.563, 0.122, 0.07, 'Upturned face', 'She turns toward the dove with a look of trust.'),
    sp(0.868, 0.087, 0.07, 'White dove', 'The bird glows in a burst of heavenly light. Its wings spread.'),
    sp(0.418, 0.699, 0.09, 'Silk skirt', 'Rose and gold fabric catches the light. Folds gleam across her knees.'),
], ['Metropolitan Museum of Art: Saint Catherine of Alexandria in Prison', 'https://www.metmuseum.org/art/collection/search/438134'])
A('MET438691', 'Saint George', 'A young knight in ornate armour holds a striped lance, with a dragon at his feet.\nCarlo Crivelli painted this for an altarpiece in the Marches in 1472. The embossed gold, precise armour and graceful pose show his love of decorative detail. The red and white lance divides the narrow panel.', [
    sp(0.516, 0.155, 0.07, 'Curled hair', 'Golden curls frame a youthful, thoughtful face. A halo rings the head.'),
    sp(0.481, 0.501, 0.07, 'Armour', 'Blue and silver plates are richly ornamented. A red strap crosses it.'),
    sp(0.233, 0.773, 0.06, 'Dragon', 'The defeated beast coils behind his legs. Its wings are green.'),
], ['Metropolitan Museum of Art: Saint George', 'https://www.metmuseum.org/art/collection/search/438691'])
A('MET441226', 'Lions in a Mountainous Landscape', 'Several lions rest and snarl on a rocky ledge under a dark sky.\nThéodore Géricault studied animals closely, sketching in the Paris menagerie. Free brushwork gives the tawny bodies great weight and restless energy in this wild setting. The cold light on the ground contrasts with their warm golden coats and dark manes.', [
    sp(0.397, 0.367, 0.07, 'Roaring lion', 'The central beast opens its jaws toward the left. Its mane is thick.'),
    sp(0.814, 0.563, 0.07, 'Lioness', 'One animal lies calmly, watching from the right. Its paws rest.'),
    sp(0.112, 0.649, 0.05, 'Bone', 'A pale bone lies at the edge of the group.'),
], ['Metropolitan Museum of Art: Lions in a Mountainous Landscape', 'https://www.metmuseum.org/art/collection/search/441226'])
A('MET441359', 'Seated Arab Man with Horse', 'A man in white cloak and red boots sits by a wall with his horse beside him.\nAlfred Dedreux was famous above all for painting horses with elegance. The warm sky, clear profile and decorated saddle create a calm moment of rest on a journey. The broken wall behind them is warmed by the low sun.', [
    sp(0.401, 0.305, 0.07, 'Rider', 'He turns his head to look into the distance. He sits at ease.'),
    sp(0.878, 0.638, 0.07, "Horse's head", 'The animal lowers its head beside its master. Its mane hangs.'),
    sp(0.664, 0.908, 0.06, 'Red boots', 'Bright leather adds a strong accent below. They rest on the sand.'),
], ['Metropolitan Museum of Art: Seated Arab Man with Horse', 'https://www.metmuseum.org/art/collection/search/441359'])
A('MET442356', 'Still Life with Silver and Gold Plate, Shells, and a Sword', "Gilded ewers, a great silver dish and shells are heaped on a stone ledge.\nMeiffren Conte of Marseilles specialised in displays of precious objects. A crimson velvet cloth and a sword hilt add to a show of wealth that also tests the painter's skill with reflections. Fringed edges hang over the front of the ledge.", [
    sp(0.783, 0.426, 0.09, 'Silver dish', 'A large embossed platter tilts to catch the light. Its rim is wide.'),
    sp(0.203, 0.645, 0.07, 'Shell', 'A great curled shell lies at the left. Its lip is pink.'),
    sp(0.478, 0.219, 0.07, 'Gilded ewer', 'A tall golden jug has two slender handles. A figure tops it.'),
], ['Metropolitan Museum of Art: Still Life with Silver and Gold Plate, Shells, and a Sword', 'https://www.metmuseum.org/art/collection/search/442356'])
A('MET441971', 'The Tears of Saint Peter', "An aged saint kneels with clasped hands and lifts his eyes in sorrow.\nJusepe de Ribera painted this early in his career, soon after arriving in Italy. The wide ochre cloak and strong light give physical weight to Peter's repentance. A bleak sky and dark rocks close in around the solitary figure.", [
    sp(0.401, 0.282, 0.07, 'Weeping face', 'His raised eyes and open mouth express deep regret. Tears fill his eyes.'),
    sp(0.193, 0.532, 0.06, 'Clasped hands', 'Rough fingers are locked in earnest prayer. The knuckles are red.'),
    sp(0.564, 0.563, 0.1, 'Ochre cloak', 'Heavy folds of golden brown cover the kneeling body. It falls to the ground.'),
], ['Metropolitan Museum of Art: The Tears of Saint Peter', 'https://www.metmuseum.org/art/collection/search/441971'])
A('MET441378', 'Arab Warrior', 'A bearded man in a turban stands in profile, wearing a red coat and white cloak.\nHorace Vernet made this small study early in his career, before his later journeys to North Africa. Weapons at the waist and yellow shoes are noted with quick, confident strokes. The plain grey ground sets off the figure.', [
    sp(0.519, 0.151, 0.07, 'Turban', 'A tall white headcloth crowns the clear profile. A red cap peeps out.'),
    sp(0.540, 0.480, 0.06, 'Sash and weapons', 'Hilts stick out from the wrapped waist. A curved blade hangs down.'),
    sp(0.273, 0.919, 0.05, 'Yellow shoe', 'A pointed slipper steps forward at the bottom. Its toe curls up.'),
], ['Metropolitan Museum of Art: Arab Warrior', 'https://www.metmuseum.org/art/collection/search/441378'])
A('MET438688', 'Saint Francis', 'Saint Francis turns toward a crucifix in a rocky cave at dusk.\nFederico Barocci of Urbino was admired for soft colour and tender religious feeling. The open hand shows the wound of the stigmata, while an evening sky glows outside. Green leaves hang over the mouth of the cave and frame the quiet landscape.', [
    sp(0.645, 0.292, 0.07, 'Devout face', 'His parted lips suggest that he is speaking in prayer.'),
    sp(0.605, 0.71, 0.06, 'Wounded hand', 'The mark in the palm recalls the wounds of Christ.'),
    sp(0.143, 0.188, 0.07, 'Crucifix', 'A small figure on the cross stands at the left.'),
], ['Metropolitan Museum of Art: Saint Francis', 'https://www.metmuseum.org/art/collection/search/438688'])

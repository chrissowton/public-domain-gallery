# Batch 141: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q11710021', '584-homer', 'Homer', "The blind poet Homer is seen half length, his head bowed in thought and his golden yellow robe catching the light. Rembrandt built up the paint in broad strokes, partly with a palette knife.\nPainted in 1663 for the Sicilian nobleman Antonio Ruffo, it once showed a scribe taking down the poet's verses. A fire destroyed that part, leaving only two fingers holding a pen at the lower right.", [
    sp(0.47, 0.3, 0.13, 'The blind poet', 'Deep shadow around the eyes and a soft light on the brow and beard suggest inward sight rather than outward looking.'),
    sp(0.9, 0.92, 0.05, 'A lost scribe', "The fingers and pen that survive here are all that remain of the figure who once wrote down Homer's words."),
])
A('Q17275870', '192-singing-round-the-star-on-twelfth-night', 'Singing Round the Star on Twelfth Night', 'Revellers dressed as the Three Kings stand at a doorway with a great star-shaped lantern, singing, while women and children come out to see its light.\nThe custom marked Epiphany, with groups going from house to house. Cornelis Troost, the leading Dutch painter of the eighteenth century, had worked in the theatre and often added humorous touches. He used gouache and pastel, both popular at the time.', [
    sp(0.45, 0.18, 0.09, 'The star', 'Held high on a pole, the lantern is the brightest shape in the scene and gives the song its subject.'),
    sp(0.71, 0.34, 0.1, 'A child lifted to see', "Raised up in a woman's arms, the little one in white takes in the glow of the star."),
])
A('Q17275710', '5-portrait-of-johan-maurits-1604-1679-count-of-nassau-siegen-founder-of-the-mauritshuis', 'Johan Maurits, Count of Nassau-Siegen', 'Johan Maurits stands in armour with a blue sash and a dark cloak, one hand holding a paper, projecting the authority he wished to be remembered for.\nHe built the Mauritshuis and governed Dutch Brazil for the West India Company, which recalled him over money troubles. De Baen painted him around 1668 to 1670, after he became governor of Cleves. His part in the slave trade long received little attention.', [
    sp(0.44, 0.24, 0.11, 'The commander', 'The direct, weathered face above a lace collar is framed by armour and insignia of rank.'),
    sp(0.88, 0.68, 0.09, 'Garden at Cleves', 'The background shows the garden he had laid out after moving to Cleves.'),
])
A('Q17275832', '156-fair-on-st-sebastian-s-day', "Fair on St Sebastian's Day", 'Villagers crowd a fair around a church, with stalls, dancing, drinking and courting at an upstairs window. A large pennant showing St Sebastian marks whose day is being celebrated.\nPeasant fairs were a favourite Flemish subject. Jacob Savery, who came from Courtrai and settled in Amsterdam around 1590, helped bring the theme north. This panel, from about 1598, may be partly by his studio.', [
    sp(0.42, 0.45, 0.09, 'The pennant', 'The long red flag flying beside the inn carries the image of the saint honoured by the fair.'),
    sp(0.52, 0.73, 0.11, 'Dancing villagers', 'Couples whirl and join hands in the open street, the liveliest part of a crowded scene.'),
])
A('Q125971970', '1225-portrait-of-jakob-omphalius-1500-1567-1538-39', 'Jakob Omphalius', 'A bearded man in a black cap and fur-lined coat with red sleeves holds a folded paper against a deep blue ground.\nJakob Omphalius and Elisabeth Bellinghausen ordered a pair of portraits from Bruyn, a sought-after Cologne painter, before their wedding in 1539. The two were separated in the nineteenth century. His portrait reappeared and was acquired in 2020, and the couple now hang together again.', [
    sp(0.48, 0.26, 0.13, 'The sitter', 'A steady sideways gaze and carefully painted beard give a sense of learning and self-possession.'),
    sp(0.51, 0.82, 0.11, 'Hands and paper', 'The folded note and the ring on his finger are small signs of his standing.'),
])
A('Q17276002', '607-a-fat-man', 'Lust', 'A slovenly man slouches with his hand slipped inside his half-opened jerkin and glances aside. Behind him a dune landscape and a strolling couple are barely sketched in.\nThis small panel belongs to a series of the Seven Deadly Sins, standing for lust. Adriaen Brouwer, who worked in Antwerp and for a time in Haarlem and Amsterdam, used very thin, fluent paint for his comic peasant types.', [
    sp(0.45, 0.33, 0.14, 'The sideways look', 'A rough beard and furtive glance make a vivid character study in very little space.'),
    sp(0.64, 0.86, 0.1, 'Hand in the jerkin', 'The gesture is the clue to the vice the figure represents.'),
])
A('Q17276021', '676-girl-by-a-high-chair', 'Girl by a High Chair', "A little girl of about three stands in a white dress with a flowered cap, gold chains and a basket on her arm, one hand on the tray of her high chair.\nFlinck, one of Rembrandt's best pupils, painted her in 1640. The finery shows her parents' wealth. The sugar sweets on the tray were a luxury made possible by the labour of enslaved people on Brazilian plantations.", [
    sp(0.45, 0.3, 0.13, "The child's face", 'Bright eyes and round cheeks meet the viewer from under a wreath of flowers.'),
    sp(0.31, 0.57, 0.09, 'The basket', "Carried like a grown woman's, it sits against the white skirts with a long gold chain nearby."),
])
A('Q17276026', '685-two-african-men', 'Two African Men', 'Two men stand close together, one in a white shawl, the other leaning at his shoulder. Faces and shawl are finely worked while much else is left sketchy.\nIn Dutch art of the time, Africans usually appear only as minor figures. Here Rembrandt, in 1661, made them the whole subject. They were probably free men living in Amsterdam. The palette is mostly browns and greys.', [
    sp(0.59, 0.27, 0.14, 'The man in the shawl', 'His raised head and thoughtful expression are modelled with particular care.'),
    sp(0.26, 0.44, 0.12, 'His companion', 'Leaning in from behind, the second man brings a mood of closeness and quiet.'),
])
A('Q17276074', '785-ice-scene', 'Ice Scene', 'A frozen canal in a village teems with skaters, couples hand in hand and players of kolf, an early form of ice hockey. Some have fallen through the ice and others hurry to help.\nAvercamp, who was deaf and did not speak, was the first northern Netherlandish painter to specialise in winter scenes. Painted around 1610, it reflects the harsh winters of the time.', [
    sp(0.49, 0.45, 0.11, 'The lift bridge', 'The raised bridge leads the eye on to a wide ice field and a town on the horizon.'),
    sp(0.51, 0.8, 0.13, 'Life on the ice', 'Small, sharply coloured figures turn the frozen water into a public square.'),
])
A('Q17276101', '827-portrait-of-jacob-feitama-1726-1797-and-his-wife-elisabeth-de-haan-1735-1800', 'Jacob Feitama and Elisabeth de Haan', "An elderly couple sit in an elegant salon with painted wall hangings, a flowered carpet and fine furniture. She wears a great lace cap and black satin; he sits behind a table with a book.\nHendriks painted them in 1790. A daughter, Maria, once stood at the left, but she was painted out after marrying an officer against her parents' wishes.", [
    sp(0.4, 0.4, 0.11, 'Elisabeth de Haan', 'Aged fifty-five, she is brought forward in a shimmer of lace and satin.'),
    sp(0.78, 0.38, 0.1, 'Jacob Feitama', 'Her husband, sixty-four, looks out from behind the writing table.'),
])
A('Q17276171', '890-portrait-of-a-man-with-a-red-beard', 'A Man with a Red Beard', "A man with wavy hair and a long, forked red beard looks steadily past a plain olive ground, his hands clasped before his black coat.\nHis identity is unknown. The winged serpent mark and date of 1548 point to the Cranach workshop, and the picture is thought to be by Lucas Cranach the Younger, though the family's shared style makes such attributions hard.", [
    sp(0.52, 0.4, 0.13, 'The red beard', 'Fine strands of bright hair make it the most striking feature of the portrait.'),
    sp(0.7, 0.89, 0.08, 'Clasped hands', 'Simply drawn at the lower edge, they complete the solid pyramid of the figure.'),
])
A('Q17276274', '1108-flowers-in-a-wan-li-vase-with-shells', 'Flowers in a Wan-Li Vase, with Shells', 'Tulips, an iris and other blooms rise from a blue and white Chinese vase on a stone ledge strewn with exotic shells.\nVan der Ast helped shape the flower still life. This bouquet of around 1640 to 1650 is looser than those of earlier painters and uses fewer kinds of flower, so it looks as if it might really have been arranged. Porcelain and shells were costly imports.', [
    sp(0.63, 0.15, 0.1, 'The blue iris', 'Crowning the bouquet, it shares the top of the picture with a butterfly.'),
    sp(0.22, 0.91, 0.06, 'Exotic shells', 'Collectors prized shells like these as rarities from distant seas.'),
])
A('Q17319872', '895-portrait-of-a-man', 'Portrait of a Man in a Fur Gown', "A man with slight stubble and a confident gaze wears a broad black hat and a showy gown lined with spotted fur, set against a blue sky.\nThe clothes place the portrait in the 1520s. The sitter is unknown. It was long thought to be Holbein's portrait of Emperor Maximilian, but is now given to Joos van Cleve or his studio.", [
    sp(0.53, 0.33, 0.14, 'The self-assured face', "Clear light models the strong nose and firm mouth under the hat's dark brim."),
    sp(0.28, 0.69, 0.12, 'Spotted fur', 'The lavish lining is painted spot by spot and advertises wealth.'),
])
A('Q20824418', '1151-view-of-bentheim-castle', 'View of Bentheim Castle', 'A castle crowns a wooded hill under a restless sky, with a cottage, rocks and water below.\nRuisdael visited Bentheim, just across the German border, in 1650 and returned to the subject several times. By having us look up from below he made the building far more imposing. This version dates from about 1652 to 1654.', [
    sp(0.29, 0.31, 0.13, 'The castle', 'Catching the light above the dark slope, its walls and towers dominate the whole view.'),
    sp(0.67, 0.86, 0.08, 'The foreground water', 'Shadowed water and tangled growth at the foot of the hill increase the sense of height.'),
])
A('Q28113564', '1126-still-life-with-fruit-and-wineglasses-on-a-silver-plate', 'Still Life with Fruit and Wineglasses', 'A bright orange and a half-peeled lemon rest on a silver plate beside wineglasses, their reflections gleaming out of a dark background.\nKalf specialised in sumptuous still lifes of a few luxury objects. Scholars long doubted that this one was his, until his signature was found in 1995. It was painted around 1659 to 1660.', [
    sp(0.62, 0.31, 0.11, 'The great roemer', 'The glass of wine is almost invisible against the dark but for its curving highlights.'),
    sp(0.6, 0.7, 0.1, 'Orange and lemon', 'Their vivid skins are the strongest colour, with the peel spiralling over the edge.'),
])
A('Q17330073', '1121-draughts-players', 'Draughts Players', 'Two young men in fashionable dress bend over a game of draughts in a dark room while others look on.\nSweerts, born in Brussels, painted this in Rome in 1652. Strong contrasts of light and shade and an unexplained air give the scene the mysterious mood typical of his work. The players appear to come from well-off families.', [
    sp(0.28, 0.27, 0.11, 'A look outwards', 'The youth in red turns from the game to meet our eyes.'),
    sp(0.57, 0.53, 0.1, 'The board', 'Hands and pieces gather in the light at the centre of the composition.'),
])
A('Q28113756', '1157-imaginary-wooded-landscape', 'Imaginary Wooded Landscape', "A great gnarled tree draped in moss and ivy rises over a river, while tiny figures walk, rest and go about on the water.\nVan Geel painted some thirty fantasy landscapes like this small panel of about 1636, at a time when many of his contemporaries were turning to plain views of the flat Dutch countryside. The fairy-tale tree conveys nature's grandeur.", [
    sp(0.55, 0.34, 0.18, 'The fairy-tale tree', 'Its twisted boughs and trailing growth fill the picture and dwarf everything around.'),
    sp(0.17, 0.86, 0.08, 'Life by the river', 'Small boats and figures give a sense of scale to the enormous foliage.'),
])
A('Q3633809', '1218-merry-company-on-a-terrace', 'Merry Company on a Terrace', 'Young couples in the latest fashions enjoy themselves on a grand terrace, holding hands and exchanging glances. A peacock pie sits on the table and wine cools nearby.\nBuytewech was a pioneer of the merry company, a new kind of picture in the early 1600s, and this work of 1616 to 1617 is the finest of the few he painted.', [
    sp(0.56, 0.57, 0.11, 'The laden table', 'Rich food, including the peacock pie, sets the tone of luxury and pleasure.'),
    sp(0.37, 0.91, 0.07, 'Dog in the foreground', 'A slim white dog noses about below while the company attends to one another.'),
])

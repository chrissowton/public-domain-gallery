# Batch 162: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC49702', 'Richard Bill', 'A Boston merchant in a full wig and russet coat stands by a table with pen and papers.\nJohn Smibert, born in Scotland and trained in London and Italy, settled in Boston in 1728 and was soon much in demand. The ship seen through the opening points to the trade that made Richard Bill prosperous and influential in the colony.', [
    sp(0.522, 0.219, 0.09, 'Confident face', 'A long powdered wig frames a face turned calmly towards the viewer.'),
    sp(0.848, 0.376, 0.11, 'Sailing ship', "The square-rigged vessel on the water recalls the sitter's business as a merchant."),
    sp(0.861, 0.647, 0.08, 'Folded letter', 'He holds a note loosely, as if just interrupted while reading it.'),
], ['Art Institute of Chicago: Richard Bill', 'https://www.artic.edu/artworks/49702'])
A('AIC8958', 'Arrangement in Flesh Color and Brown: Arthur Jerome Eddy', 'A tall man in a long dark coat stands against a murky wall, hat in one hand and paper in the other.\nJames McNeill Whistler called such works arrangements to stress colour and form over subject. It is still a portrait, commissioned by the Chicago lawyer Arthur Jerome Eddy, and painted in thin, subtle washes of closely related tones.', [
    sp(0.474, 0.125, 0.1, 'The face', 'The pale features are the brightest note in this hushed composition.'),
    sp(0.285, 0.574, 0.1, 'Hat in hand', 'His dark hat almost melts into the folds of the long coat.'),
    sp(0.783, 0.553, 0.07, 'Rolled paper', 'A small touch of white stands out sharply against the deep browns.'),
], ['Art Institute of Chicago: Arrangement in Flesh Color and Brown: Arthur Jerome Eddy', 'https://www.artic.edu/artworks/8958'])
A('AIC234781', 'Christ Carrying the Cross', 'Christ bends beneath the weight of the cross while Simon of Cyrene helps and a soldier watches.\nSebastiano del Piombo painted several versions of this devotional theme. The powerful diagonals of the timber, the sorrowful face and the figures pressed close to the front draw the viewer into the suffering.', [
    sp(0.349, 0.417, 0.1, 'Bowed head', 'Eyes closed and crowned with thorns, Christ sinks under the burden.'),
    sp(0.752, 0.699, 0.09, 'Gripping hands', 'His fingers clasp the rough beam and hold it to his shoulder.'),
    sp(0.268, 0.083, 0.09, 'Soldier', 'A helmeted figure looms from the shadows behind the cross.'),
], ['Art Institute of Chicago: Christ Carrying the Cross', 'https://www.artic.edu/artworks/234781'])
A('AIC100191', 'Stack of Wheat (Thaw, Sunset)', "A dark stack rises from a thawing field beneath a yellow evening sky.\nClaude Monet's stacks of wheat, fifteen to twenty feet high, stood just outside his house at Giverny. In 1890 and 1891 he worked on several canvases at once in the field and then refined their harmonies in the studio.", [
    sp(0.285, 0.584, 0.14, 'The stack', 'Russet and violet strokes build a solid shape against the fading light.'),
    sp(0.671, 0.686, 0.13, 'Melting snow', 'Dabs of pink and blue catch the sky in the wet ground.'),
    sp(0.508, 0.175, 0.11, 'Evening sky', 'Pale gold and green hang above the violet hills as the sun goes down.'),
], ['Art Institute of Chicago: Stack of Wheat (Thaw, Sunset)', 'https://www.artic.edu/artworks/100191'])
A('AIC16579', 'Vétheuil, Summer 1901', 'The church and houses of Vétheuil dissolve in rose and violet above their reflection in the Seine.\nIn the summer of 1901 Claude Monet rented a small house across the river and began fifteen views from its balcony. Each shows the same narrow stretch of bank, changed only by the light.', [
    sp(0.386, 0.232, 0.09, 'Church', 'The tall tower and stepped walls crown the village on the hillside.'),
    sp(0.407, 0.632, 0.14, 'Reflection', 'Upright strokes of orange and pink tremble in the slow water.'),
    sp(0.793, 0.379, 0.1, 'Red roofs', 'Small touches of blue and coral pick out the houses along the bank.'),
], ['Art Institute of Chicago: Vétheuil, Summer 1901', 'https://www.artic.edu/artworks/16579'])
A('AIC184372', 'Portrait of Emmanuel Rio', 'A young man sits by an open window holding a French horn, with a city and sky beyond.\nRecent research has identified him as Emmanuel Rio, a Brazilian of African descent who was brought to Vienna, enslaved, as a child around 1820 and sent to school there. Albert Schindler shows him as a gardener and horn player.', [
    sp(0.561, 0.167, 0.09, 'Thoughtful gaze', 'He turns towards the viewer with a calm, reflective expression.'),
    sp(0.483, 0.47, 0.12, 'French horn', 'The coiled brass instrument gleams as it rests across his lap.'),
    sp(0.117, 0.689, 0.11, 'Plants', 'A spiky potted aloe and leafy shrubs recall his work as a gardener.'),
], ['Art Institute of Chicago: Portrait of Emmanuel Rio', 'https://www.artic.edu/artworks/184372'])
A('AIC16333', 'The Annunciation', 'An angel kneels before Mary in a Gothic chamber, while God the Father looks down from a gold sky.\nJohann Koerbecke painted this for the wings of the great altarpiece of Marienfeld Abbey near Münster. Rich brocade, tiled floor and carved canopy show a northern delight in surfaces and detail.', [
    sp(0.675, 0.835, 0.09, 'Mary', 'In a deep blue mantle she bows her head with folded hands.'),
    sp(0.255, 0.814, 0.09, 'Angel Gabriel', 'Robed in red, the messenger holds a staff and a curling scroll.'),
    sp(0.48, 0.198, 0.09, 'God the Father', 'A small figure in red appears beneath the architecture to bless the scene.'),
], ['Art Institute of Chicago: The Annunciation', 'https://www.artic.edu/artworks/16333'])
A('AIC58702', 'The Dream of Paris', 'A knight ponders which of three goddesses is the fairest, in a detailed northern landscape.\nParis chose Venus, who holds a heart and the golden apple while her son Cupid plays at her feet. The painter dresses the Trojan prince as a knight of his own day, bringing the old legend up to date.', [
    sp(0.492, 0.626, 0.09, 'Paris', 'In striped armour, the young prince bows his head in deliberation.'),
    sp(0.869, 0.543, 0.08, 'Venus', 'The winner stands at the right, holding her prize with calm assurance.'),
    sp(0.705, 0.793, 0.07, 'Cupid', 'The little winged boy draws his bow beside his mother.'),
], ['Art Institute of Chicago: The Dream of Paris', 'https://www.artic.edu/artworks/58702'])
A('AIC70118', 'Old Man Lighting a Pipe', 'A white-bearded man bends over his long clay pipe at a rough wooden table.\nJohann Carl Loth paints sunburnt skin and worn cloth in browns that echo the tobacco. The plant, brought to Europe by the Spanish, was by the early seventeenth century a popular pastime widely thought to be healthy.', [
    sp(0.407, 0.209, 0.1, 'Weathered face', 'Deep wrinkles and a full beard are lit sharply from one side.'),
    sp(0.756, 0.449, 0.09, 'Clay pipe', 'He holds the slender white stem steady as he lights the bowl.'),
    sp(0.884, 0.386, 0.08, 'Earthenware jug', 'A simple brown vessel waits on the table within easy reach.'),
], ['Art Institute of Chicago: Old Man Lighting a Pipe', 'https://www.artic.edu/artworks/70118'])
A('AIC33249', 'The Continence of Scipio', 'A Roman general in a red cloak gestures towards a young woman who kneels before him.\nScipio, who later defeated Hannibal, was praised for refusing to keep a captive woman as a prize of war. Sebastiano Ricci stages this lesson in self-restraint with bright colour and theatrical grace. Soldiers and onlookers frame the meeting.', [
    sp(0.344, 0.240, 0.08, 'Scipio', 'Standing tall, he extends his hand in a gesture of generosity.'),
    sp(0.61, 0.681, 0.11, 'Kneeling woman', 'In white and blue, she lowers her eyes before the victor.'),
    sp(0.092, 0.249, 0.08, 'Soldiers', 'Helmeted soldiers carrying tall standards crowd together behind their commander.'),
], ['Art Institute of Chicago: The Continence of Scipio', 'https://www.artic.edu/artworks/33249'])
A('AIC17161', 'Virgil Reading the Aeneid to Augustus, Octavia and Livia', "The poet reads to the emperor's family as Octavia faints into the arms of those beside her.\nThe passage concerned her dead son Marcellus, and grief overcame her. Jean-Baptiste Wicar, a follower of Jacques-Louis David, shows the severe clarity that French painters then prized in ancient subjects. Heavy green curtains close off the room.", [
    sp(0.234, 0.443, 0.09, 'Octavia', 'Eyes closed, she slumps against her companions, overcome by the verses.'),
    sp(0.386, 0.417, 0.08, 'Augustus', 'Wrapped in red, he raises a hand to stop the reading.'),
    sp(0.712, 0.548, 0.1, 'Virgil', 'The seated poet holds his scroll and lifts his hand in surprise.'),
], ['Art Institute of Chicago: Virgil Reading the Aeneid to Augustus, Octavia and Livia', 'https://www.artic.edu/artworks/17161'])
A('AIC79037', 'View on the River Roseau, Dominica', 'People bathe, wash linen, chat and sell produce along a river below green mountains.\nAgostino Brunias, an Italian who worked in the West Indies, gathers Carib, African, European and mixed-race islanders into one peaceful view. It reflects a colony built on coffee, sugar and enslaved labour, shown in an idealised light.', [
    sp(0.386, 0.842, 0.11, 'On the bank', 'Small figures in white stand talking and trading beside the water.'),
    sp(0.763, 0.747, 0.08, 'Laundry', 'Cloths spread out to dry make bright spots of red and white.'),
    sp(0.702, 0.298, 0.08, 'Mountain peak', 'A sharp green summit rises beneath banks of rosy cloud.'),
], ['Art Institute of Chicago: View on the River Roseau, Dominica', 'https://www.artic.edu/artworks/79037'])
A('AIC90333', 'An Alcove in the Art Students’ League', 'Young men and women draw at their easels beyond a round brick arch crowded with plaster casts.\nCharles Courtney Curran studied and later taught at this New York school. Students learned to draw the human figure from casts of Greek, Roman and Renaissance sculpture, which fill the foreground here. The dim red wall frames the busy scene.', [
    sp(0.397, 0.382, 0.13, 'The class', 'Rows of students bend over their boards under the studio light.'),
    sp(0.681, 0.723, 0.1, 'Plaster busts', 'White heads wait on a shelf to be copied by beginners.'),
    sp(0.153, 0.655, 0.12, 'Reclining cast', 'A large statue of a figure at rest fills the lower left.'),
], ['Art Institute of Chicago: An Alcove in the Art Students’ League', 'https://www.artic.edu/artworks/90333'])
A('AIC131884', 'Love’s Melancholy', 'A young woman in a dark dress stands alone at evening, holding a drooping red flower.\nHer sombre clothes and wedding ring suggest mourning, and a church steeple rises behind. Constant Mayer, born in France and working in America, joined sentiment to the close natural detail admired in Pre-Raphaelite art.', [
    sp(0.486, 0.271, 0.09, 'Downcast eyes', 'Her lowered gaze and loose hair express a private sorrow.'),
    sp(0.638, 0.772, 0.08, 'Faded flower', 'A wilting red bloom hangs loosely from her clasped hands.'),
    sp(0.905, 0.793, 0.07, 'Steeple', 'The distant church spire may point towards a recent burial.'),
], ['Art Institute of Chicago: Love’s Melancholy', 'https://www.artic.edu/artworks/131884'])
A('AIC185185', 'Coming Squall (Nahant Beach with a Summer Shower)', 'Waves break on a rocky Massachusetts beach as a shower sweeps in across the sea.\nThomas Doughty, the first American painter to call himself a landscape artist, sought more than a record of a place. The low horizon and great clouded sky recall Dutch seascapes of the seventeenth century. Sea birds skim the water.', [
    sp(0.386, 0.573, 0.06, 'Sailing boat', 'A small craft runs before the weather on the dark water.'),
    sp(0.366, 0.699, 0.1, 'Breaking wave', 'The curling surf glows white as it tumbles towards the shore.'),
    sp(0.61, 0.196, 0.14, 'Rain clouds', 'Heavy banks of cloud bring a veil of rain over the horizon.'),
], ['Art Institute of Chicago: Coming Squall (Nahant Beach with a Summer Shower)', 'https://www.artic.edu/artworks/185185'])
A('AIC111295', 'Burning of the Masonic Hall, Philadelphia', "Flames pour from the tower of a Gothic hall at night while a dark crowd watches below.\nPhiladelphia's Masonic Hall, only eight years old, burned down in March 1819. A publisher commissioned Samuel Jones and John Lewis Krimmel to design a view of the disaster that could be sold as a print.", [
    sp(0.539, 0.28, 0.09, 'Burning spire', 'The tall steeple stands black against the roaring orange fire.'),
    sp(0.325, 0.163, 0.12, 'Smoke', 'Great red clouds billow across the night sky to the left.'),
    sp(0.468, 0.875, 0.12, 'Onlookers', 'A mass of tiny figures gathers in the street to watch.'),
], ['Art Institute of Chicago: Burning of the Masonic Hall, Philadelphia', 'https://www.artic.edu/artworks/111295'])
A('AIC120163', 'Capture of the Tripoli by the Enterprise', 'Two ships exchange fire on a dark, heaving sea under a break in the storm clouds.\nThomas Birch records a fight of the conflict between the United States and Tripoli, begun when President Jefferson refused to keep paying tribute to stop the seizure of American merchant ships in the Mediterranean.', [
    sp(0.712, 0.594, 0.11, 'American schooner', 'Full sails catch the light as the Enterprise presses the attack.'),
    sp(0.295, 0.553, 0.09, 'Enemy vessel', 'The Barbary ship lies half hidden in drifting gun smoke.'),
    sp(0.305, 0.304, 0.11, 'Bright cloud', 'A shaft of light opens in the storm and frames the action.'),
], ['Art Institute of Chicago: Capture of the Tripoli by the Enterprise', 'https://www.artic.edu/artworks/120163'])
A('AIC121377', 'Boats at Rest', 'Blue and green boats lie drawn up among tawny grasses beside a turquoise river.\nArthur Wesley Dow painted places around his home town of Ipswich, Massachusetts. Influenced by Japanese prints, he used a high viewpoint, bold cropping and flat areas of vivid colour. An old wooden shed closes the left side, and buildings line the far bank of the river.', [
    sp(0.6, 0.52, 0.12, 'Blue dory', 'The long hull points into the picture with its oars laid inside.'),
    sp(0.366, 0.337, 0.07, 'Green boat', "A second small craft rests at the water's edge behind."),
    sp(0.712, 0.211, 0.11, 'River', 'Still turquoise water mirrors the buildings on the far bank.'),
], ['Art Institute of Chicago: Boats at Rest', 'https://www.artic.edu/artworks/121377'])
A('AIC2158', 'Noah Smith', 'A gentleman sits in a red chair with a map spread beneath his hand and books behind him.\nRalph Earl painted wealthy landowners in Connecticut, New York and Vermont. A loyalist who spent the Revolutionary War in England, he returned with a style that fills portraits with telling possessions and patterned floors.', [
    sp(0.738, 0.188, 0.08, 'Direct look', 'His steady eyes and grey hair suggest a man of standing.'),
    sp(0.239, 0.532, 0.09, 'Map', 'The sheet under his fingers hints at interests in land.'),
    sp(0.302, 0.438, 0.05, 'Inkwell and quill', 'Writing tools on the table stand ready for his business.'),
], ['Art Institute of Chicago: Noah Smith', 'https://www.artic.edu/artworks/2158'])
A('AIC110242', 'The Temptation of Saint Jerome', 'The hermit saint kneels and beats his breast while Venus and her cupids pass by.\nJerome, who translated the Bible into Latin, wrote of being haunted by desires in the desert. Giorgio Vasari, best known for his lives of the artists, painted the struggle with polished Mannerist elegance. A wide blue landscape opens behind them.', [
    sp(0.63, 0.48, 0.09, 'Saint Jerome', 'White-bearded and lean, he turns his eyes away from temptation.'),
    sp(0.434, 0.083, 0.1, 'Flying Cupid', 'A winged child aims from above with his little bow.'),
    sp(0.882, 0.877, 0.1, 'Lion', 'The faithful lion, companion of the saint, lies quietly in the shadows.'),
], ['Art Institute of Chicago: The Temptation of Saint Jerome', 'https://www.artic.edu/artworks/110242'])
A('AIC156596', 'Fruit Piece', 'A basket of oranges, apples and bananas stands on a patterned cloth with strawberries and sugar.\nHannah Brown Skeele combines home-grown produce with imported luxuries such as pineapple and cane sugar. Carefully ordered pictures like this appealed to prosperous households wanting decoration for their dining rooms. A knife and spoon lie ready on the table.', [
    sp(0.511, 0.362, 0.12, 'Fruit basket', 'An openwork china bowl holds the brightest colours of the arrangement.'),
    sp(0.772, 0.584, 0.08, 'Sugar bowl', 'White lumps sit in a glittering silver and glass container.'),
    sp(0.280, 0.598, 0.08, 'Strawberries', 'A small dish of red berries balances the composition at left.'),
], ['Art Institute of Chicago: Fruit Piece', 'https://www.artic.edu/artworks/156596'])
A('AIC131407', 'Wine, Cheese, and Fruit', 'Bottles, glasses, cheese, grapes and biscuits crowd a white tablecloth.\nJohn F. Francis began as a travelling portrait painter and turned to still life when cheap photographic likenesses took away his trade. His generous dessert tables show a delight in sparkling glass and ripe fruit. Nuts are scattered across the front of the cloth.', [
    sp(0.336, 0.492, 0.1, 'Bottles', 'Two dark bottles rise behind the row of filled glasses.'),
    sp(0.62, 0.406, 0.09, 'Biscuit stand', 'A raised white dish carries a heap of golden crackers.'),
    sp(0.183, 0.738, 0.08, 'Cheese', 'A crumbly wedge waits on its plate beside a knife.'),
], ['Art Institute of Chicago: Wine, Cheese, and Fruit', 'https://www.artic.edu/artworks/131407'])
A('AIC120172', 'Penitent Saint Peter', 'The old apostle lifts one hand and turns his face up into a shaft of light.\nPeter repents having denied that he followed Christ. Jusepe de Ribera, born near Valencia and active in Italy, sets him against deep darkness so that the light seems to answer his remorse. His brown cloak glows warmly.', [
    sp(0.393, 0.334, 0.09, 'Upturned face', 'Wet eyes and an open mouth show a man pleading for forgiveness.'),
    sp(0.853, 0.146, 0.08, 'Raised hand', 'The open palm reaches up towards the light from heaven.'),
    sp(0.46, 0.595, 0.09, 'Hand on heart', 'His gnarled fingers press against his chest in deep sorrow.'),
], ['Art Institute of Chicago: Penitent Saint Peter', 'https://www.artic.edu/artworks/120172'])
A('AIC100061', 'Mount Athos Carved as a Monument to Alexander', 'Travellers gesture across a broad valley towards a mountain shaped like a seated figure.\nAn ancient story tells of an architect who proposed carving Mount Athos into a statue of Alexander the Great. Pierre-Henri de Valenciennes used such tales to raise landscape to the dignity of history painting. The soft evening sky adds calm.', [
    sp(0.779, 0.427, 0.08, 'Carved mountain', 'The rocky summit takes on the outline of a colossal figure.'),
    sp(0.214, 0.831, 0.11, 'Figures', 'People in classical robes stop to point and marvel at the sight.'),
    sp(0.122, 0.36, 0.11, 'Framing trees', 'Tall, dark foliage sets off the pale distance stretching beyond.'),
], ['Art Institute of Chicago: Mount Athos Carved as a Monument to Alexander', 'https://www.artic.edu/artworks/100061'])
A('AIC102777', 'Abigail Chesebrough (Mrs. Alexander Grant)', "A young woman in shimmering white satin holds an open fan beside a dark column.\nAbigail Chesebrough, twenty years old, displays her Newport family's wealth in imported fabric and accessories. That fortune came largely from her father's part in the slave trade. Joseph Blackburn was admired for painting silk. A garden and sky appear at the right.", [
    sp(0.492, 0.209, 0.08, 'Poised face', 'Her dark hair is dressed with a small jewelled ornament.'),
    sp(0.695, 0.563, 0.1, 'Open fan', 'The spread ivory leaf is a fashionable sign of refinement.'),
    sp(0.259, 0.793, 0.14, 'Satin skirt', 'Glossy folds catch the light in sweeps of silver and white.'),
], ['Art Institute of Chicago: Abigail Chesebrough (Mrs. Alexander Grant)', 'https://www.artic.edu/artworks/102777'])
A('AIC69003', 'Self-Portrait of Nicolas de Largillière', 'An elderly painter in a grey wig and velvet gown turns from his easel, chalk holder in hand.\nNicolas de Largillière was among the most admired portraitists of the age of Louis XIV and the regency after him, praised for rich textures and confident poses, both displayed here. A warm brown ground sets him off.', [
    sp(0.474, 0.292, 0.11, 'Proud face', 'He looks down at the viewer with a practised, assured expression.'),
    sp(0.921, 0.835, 0.07, 'Drawing tool', 'His fingers hold the slender holder ready to begin work.'),
    sp(0.842, 0.397, 0.11, 'Easel and canvas', 'The canvas waiting on its support behind him declares his profession.'),
], ['Art Institute of Chicago: Self-Portrait of Nicolas de Largillière', 'https://www.artic.edu/artworks/69003'])
A('AIC129756', 'Saint Anthony Abbot', "A white-bearded hermit in a brown cloak stands on a gold ground, leaning on his staff.\nSaint Anthony is regarded as the founder of Christian monasticism. Fra Angelico painted this panel for the high altar of San Marco in Florence, a work ordered by Cosimo de' Medici for the convent where the painter lived.", [
    sp(0.471, 0.25, 0.05, 'Aged face', 'A long beard and quiet eyes convey the wisdom of the hermit.'),
    sp(0.493, 0.428, 0.05, 'Folded hands', 'His fingers meet over the top of the wooden staff.'),
    sp(0.493, 0.918, 0.07, 'Blue ground', "A patch of water-like blue lies beneath the saint's feet."),
], ['Art Institute of Chicago: Saint Anthony Abbot', 'https://www.artic.edu/artworks/129756'])
A('AIC61665', 'Saint Romanus of Antioch and Saint Barulas', 'A saint in an embroidered cope holds up his severed tongue and an open book beside a young boy.\nRomanus was said to have gone on preaching after his tongue was cut out. Francisco de Zurbarán presents the martyrs directly and clearly, as Catholic reformers wished. His richly embroidered cope shows other saints.', [
    sp(0.502, 0.209, 0.09, 'Saint Romanus', 'His lifted eyes and parted lips suggest that he is still speaking.'),
    sp(0.209, 0.323, 0.06, 'The tongue', 'He displays the emblem of his suffering between his fingers.'),
    sp(0.14, 0.626, 0.09, 'Saint Barulas', 'The child martyr gazes upward with hands joined in prayer.'),
], ['Art Institute of Chicago: Saint Romanus of Antioch and Saint Barulas', 'https://www.artic.edu/artworks/61665'])
A('AIC190405', 'Saint Luke Drawing the Virgin and Christ Child', "Saint Luke sketches the Virgin and her restless child in a room with a green canopy.\nGirolamo da Carpi made this small work for the chapel of the Este family in Ferrara. Joseph watches from the doorway, and the infant's agitation may hint that he already foresees his death. An open door leads to a garden.", [
    sp(0.296, 0.584, 0.09, 'Saint Luke', 'The patron of painters bends over his drawing with close attention.'),
    sp(0.748, 0.553, 0.09, 'Mother and child', "The infant twists in Mary's arms as she holds him."),
    sp(0.678, 0.845, 0.1, 'Cradle', 'A small bed with a white cushion waits in the foreground.'),
], ['Art Institute of Chicago: Saint Luke Drawing the Virgin and Christ Child', 'https://www.artic.edu/artworks/190405'])
A('AIC182381', 'An Abundance of Fruit', 'Strawberries, grapes, peaches, figs and lemons spill across a marble slab.\nSeverin Roesen emigrated from Cologne to the United States in 1848 and settled in Pennsylvania. His lavish heaps of produce, painted leaf by leaf with minute care, celebrate the bounty of nature. A clear glass of water with a slice of lemon adds a note of coolness.', [
    sp(0.366, 0.516, 0.11, 'Strawberry dish', 'A raised white basket overflows with a heap of bright red berries.'),
    sp(0.698, 0.59, 0.07, 'Glass and lemon', 'A slice of yellow fruit floats in a clear goblet of water.'),
    sp(0.539, 0.787, 0.09, 'Grapes', 'Translucent golden bunches hang over the edge of the marble.'),
], ['Art Institute of Chicago: An Abundance of Fruit', 'https://www.artic.edu/artworks/182381'])
A('AIC80499', 'Dorothea and Francesca', 'Two girls, one tall and one small, move together in a slow dance step, holding their pale skirts.\nThey were the daughters of friends of Cecilia Beaux. The painter cared less for exact likeness than for the rhythm of their coordinated movement across the dim floor. A plain dark floor and wall keep all attention on the pair.', [
    sp(0.471, 0.157, 0.09, 'Elder sister', 'With head bent, she watches carefully so as to guide the steps.'),
    sp(0.736, 0.323, 0.07, 'Younger girl', 'The little one concentrates hard on keeping time beside her sister.'),
    sp(0.644, 0.835, 0.11, 'Dancing feet', 'Black shoes point forward from beneath the light, swinging dresses.'),
], ['Art Institute of Chicago: Dorothea and Francesca', 'https://www.artic.edu/artworks/80499'])
A('AIC59784', 'Daniel Hubbard', 'A man in a dark coat and white satin waistcoat sits at ease with a curtain and column behind.\nJohn Singleton Copley painted hundreds of portraits, mostly of Bostonians, before the Revolution. Largely self-taught, he learned much from prints and gave his sitters a vivid sense of presence. His crossed legs add to the easy air.', [
    sp(0.44, 0.23, 0.09, 'Alert expression', 'Under a neat powdered wig, he meets our eye directly.'),
    sp(0.76, 0.553, 0.06, 'Relaxed hand', 'His fingers rest lightly on the edge of the table.'),
    sp(0.4, 0.616, 0.11, 'Satin waistcoat', 'The pale fabric shines beside the deep tones of his coat.'),
], ['Art Institute of Chicago: Daniel Hubbard', 'https://www.artic.edu/artworks/59784'])
A('AIC69287', 'The Traveler', 'A woman in a long dark veil sits on a grassy bank while a groom holds her horse.\nJacques-Émile Blanche posed his favourite model, Désirée Manfred, for this large and mysterious scene. A letter and glove lie at her feet, suggesting that she has just received grave news. A broad cloudy sky rises behind her.', [
    sp(0.514, 0.243, 0.08, 'Stoic face', 'Framed by the dark veil, her still expression gives very little away.'),
    sp(0.456, 0.943, 0.06, 'The letter', 'A small white sheet of paper lies discarded on the ground.'),
    sp(0.881, 0.376, 0.1, 'Horse and groom', 'The waiting horse and groom imply a journey about to resume.'),
], ['Art Institute of Chicago: The Traveler', 'https://www.artic.edu/artworks/69287'])
A('AIC110879', 'Mrs. Charles Gifford Dyer (Mary Anthony)', 'A woman in black sits with clasped hands before a deep red wall, a pink rose lying near.\nShe and her husband, a painter, belonged to the circle of Americans living in Europe. John Singer Sargent painted this informal likeness during his first long working stay in Venice. The plain setting is brushed very freely.', [
    sp(0.588, 0.25, 0.09, 'Lively face', 'Her bright eyes and slight smile engage the viewer at once.'),
    sp(0.678, 0.664, 0.07, 'Clasped hands', 'Her fingers twine together with a hint of nervous energy.'),
    sp(0.205, 0.897, 0.06, 'Rose', 'A single pink bloom is dashed in with a few quick strokes.'),
], ['Art Institute of Chicago: Mrs. Charles Gifford Dyer (Mary Anthony)', 'https://www.artic.edu/artworks/110879'])
A('AIC11003', 'Mrs. Henry Hill (Anna Barrett)', 'A young woman with flowers in her hair touches a blue scarf draped over her shoulder.\nJohn Singleton Copley made this in pastel as the companion to a portrait of her husband, and both keep their original frames. The soft medium suits the pearls, lace and embroidered silk. A blue scarf adds a cool accent.', [
    sp(0.512, 0.355, 0.09, 'Fresh face', 'Smooth, delicate blending of the pastel gives her skin a gentle glow.'),
    sp(0.512, 0.146, 0.09, 'Floral headdress', 'Small blossoms and jewels make a crown for her swept-up hair.'),
    sp(0.82, 0.835, 0.1, 'Embroidered silk', 'Blue and green flowers are picked out across the pale bodice.'),
], ['Art Institute of Chicago: Mrs. Henry Hill (Anna Barrett)', 'https://www.artic.edu/artworks/11003'])
A('AIC31233', 'Portrait of Constance Pipelet', "A young woman in a simple white gown sits side-on against a bright blue sky.\nJean-Baptiste-François Desoria painted her shortly after the French Revolution in the Neoclassical manner of David's circle. The clear outline and calm pose recall ancient relief sculpture. A hazy landscape stretches far below the terrace on which she sits, and leaves climb beside her.", [
    sp(0.433, 0.25, 0.1, 'Curled hair', 'Short auburn curls follow the new fashion for an antique simplicity.'),
    sp(0.447, 0.559, 0.06, 'Small book', 'She holds a closed volume, a sign of her literary life.'),
    sp(0.634, 0.772, 0.14, 'White gown', 'Fine folds of white cloth fall like those on a classical statue.'),
], ['Art Institute of Chicago: Portrait of Constance Pipelet', 'https://www.artic.edu/artworks/31233'])
A('AIC59798', 'Winged Figure', 'An angel in a golden-brown robe sits among clouds, eyes closed and hand on her breast.\nAbbott Handerson Thayer painted animals before turning to portraits and then to such figures. He explained that he added wings chiefly to suggest an exalted atmosphere, lifting an ordinary model above everyday life. Loose blue and white brushwork surrounds her.', [
    sp(0.574, 0.219, 0.09, 'Closed eyes', 'Her closed eyes and bowed head convey rest and quiet inward thought.'),
    sp(0.895, 0.209, 0.1, 'White wing', 'Broad, feathered strokes of white paint rise up behind her shoulder.'),
    sp(0.574, 0.407, 0.07, 'Hand on breast', 'A gentle gesture of the hand adds to the mood of devotion.'),
], ['Art Institute of Chicago: Winged Figure', 'https://www.artic.edu/artworks/59798'])
A('AIC198905', 'Still Life with Ostrich Egg Cup and the Whitfield Heirlooms', 'Precious cups, medals, a watch and a sealed letter gather on a green cloth against darkness.\nPieter van Roestraeten trained in the Dutch Republic and made his career in London, specialising in luxury objects of rare materials. These were family treasures, recorded with exacting shine and texture. A sealed letter lies at the left.', [
    sp(0.62, 0.443, 0.09, 'Ostrich egg cup', 'The pale shell is mounted in an elaborate gilded stand.'),
    sp(0.834, 0.395, 0.08, 'Agate cup', 'A lidded vessel with silver fittings rests on a lacquer box.'),
    sp(0.681, 0.826, 0.07, 'Medal', 'A portrait medal hangs over the front edge on a ribbon.'),
], ['Art Institute of Chicago: Still Life with Ostrich Egg Cup and the Whitfield Heirlooms', 'https://www.artic.edu/artworks/198905'])
A('AIC16545', 'Brooklyn Bridge', 'The bridge spans a turquoise river beyond a crowded jumble of rooftops under a glowing sky.\nCompleted in 1883, it was one of the great icons of modern life. Henry Ward Ranger, better known for Connecticut countryside, lived mainly in New York and found inspiration in the city. Masts of ships crowd the far right.', [
    sp(0.347, 0.441, 0.08, 'Bridge tower', 'The tall stone pier with its arches dominates the skyline.'),
    sp(0.753, 0.566, 0.09, 'East River', 'Bright turquoise water dotted with small boats divides the two shores.'),
    sp(0.264, 0.842, 0.14, 'Rooftops', 'Dense brick buildings and smoking chimneys fill the whole of the foreground.'),
], ['Art Institute of Chicago: Brooklyn Bridge', 'https://www.artic.edu/artworks/16545'])
A('AIC36678', 'Girl with Cherries', 'A girl in a striped gown and frilled cap looks up from stoning cherries.\nEva Gonzalès, a pupil of Manet, dressed her model as an eighteenth-century servant rather than a modern woman. Loose brushwork and strong light bring the figure out of the dark background. Her bare forearms rest on the edge of a table.', [
    sp(0.455, 0.292, 0.1, 'Rosy cheeks', 'Wide dark eyes turn to meet the viewer in surprise.'),
    sp(0.792, 0.762, 0.08, 'Busy hands', 'She holds a small knife carefully over the fruit in her hand.'),
    sp(0.861, 0.929, 0.07, 'Cherries', 'A few glossy red fruits supply the sharpest colour in the picture.'),
], ['Art Institute of Chicago: Girl with Cherries', 'https://www.artic.edu/artworks/36678'])
A('AIC103139', 'Waterloo Bridge, Gray Weather', 'The arches of a London bridge and the chimneys beyond fade into blue-green fog.\nClaude Monet said that without its fog London would not be a beautiful city. He painted Waterloo Bridge in the mornings from a high window, returning to the same view as the atmosphere shifted. Traffic crowds the roadway above.', [
    sp(0.386, 0.632, 0.1, 'Arches', 'The dark curves of the bridge frame patches of pale water.'),
    sp(0.631, 0.258, 0.11, 'Chimneys', 'Tall factory stacks loom faintly through the thick morning haze.'),
    sp(0.325, 0.855, 0.14, 'River', 'Short strokes of green and grey shimmer on the Thames.'),
], ['Art Institute of Chicago: Waterloo Bridge, Gray Weather', 'https://www.artic.edu/artworks/103139'])
A('AIC20701', 'Waterloo Bridge, Sunlight Effect', 'Violet fog wraps a London bridge while flecks of orange light mark the traffic crossing it.\nClaude Monet observed the Thames from a high window on his visits to London and finished many of the canvases later at home. Here the sun breaking through turns the whole city into coloured air.', [
    sp(0.508, 0.505, 0.07, 'Traffic', 'Small bright dabs of orange suggest vehicles moving along the roadway.'),
    sp(0.478, 0.663, 0.1, 'Arches', 'Deep blue curves rise from the river in a steady rhythm.'),
    sp(0.478, 0.268, 0.08, 'Smoke stacks', 'Ghostly towers rise behind the bridge in the pink haze.'),
], ['Art Institute of Chicago: Waterloo Bridge, Sunlight Effect', 'https://www.artic.edu/artworks/20701'])
A('AIC57996', 'The Eruption of Vesuvius', 'Lava streams down the volcano at night as tiny figures watch, while a cool moon lights the bay.\nVesuvius erupted six times between 1707 and 1794 and became a great attraction for travellers. Pierre-Jacques Volaire made his name painting its fiery displays. The bay and distant hills stretch away calmly to the right, far from the danger of the eruption.', [
    sp(0.214, 0.331, 0.11, 'Erupting crater', 'A column of flame and smoke bursts from the summit.'),
    sp(0.234, 0.794, 0.11, 'Spectators', 'Small dark silhouettes stand watching beside the glowing river of lava.'),
    sp(0.777, 0.331, 0.08, 'Moonlight', 'A pale moon among clouds contrasts with the orange glare.'),
], ['Art Institute of Chicago: The Eruption of Vesuvius', 'https://www.artic.edu/artworks/57996'])
A('AIC204686', 'At the Circus: The Bareback Rider', 'On the skin of a tambourine, a rider balances on a galloping horse as a ringmaster looks on.\nHenri de Toulouse-Lautrec loved the Cirque Fernando and painted it often. Like others in his circle he experimented with materials beyond the easel, here using a musical instrument as his support. The red rim frames the scene.', [
    sp(0.265, 0.449, 0.09, 'Ringmaster', 'A man in blue holds his whip and keeps the act moving.'),
    sp(0.541, 0.292, 0.08, 'The rider', 'A pale figure is sketched in swift strokes above the horse.'),
    sp(0.619, 0.668, 0.11, 'Horse', 'Its curving body echoes the round shape of the ring.'),
], ['Art Institute of Chicago: At the Circus: The Bareback Rider', 'https://www.artic.edu/artworks/204686'])
A('AIC144467', 'Farm near Duivendrecht', 'A farmhouse ringed by bare trees is mirrored in still water under a rosy sky.\nPiet Mondrian is famous for his grids, but his vision grew from the flat Dutch countryside. He returned to this kind of motif even after encountering Cubism, drawing the branches into a web of lines.', [
    sp(0.468, 0.321, 0.12, 'Branches', 'A dense net of twigs makes a great fan against the clouds.'),
    sp(0.244, 0.449, 0.09, 'Farmhouse', 'The white gable and dark windows sit calmly beneath the trees.'),
    sp(0.417, 0.795, 0.11, 'Reflection', 'The house and tree trunks repeat upside down in the still canal.'),
], ['Art Institute of Chicago: Farm near Duivendrecht', 'https://www.artic.edu/artworks/144467'])
A('AIC4749', 'Mrs. George Swinton (Elizabeth Ebsworth)', "A woman in shimmering white satin stands with one hand on her hip beside a pink chair.\nElizabeth Swinton, known as Elsie, was a singer. John Singer Sargent's lavish colour and confident brushwork made him the most sought-after portraitist of fashionable society at the end of the century. The pale wall is painted very loosely.", [
    sp(0.523, 0.188, 0.08, 'Proud head', 'With her chin raised, she looks out with cool self-possession.'),
    sp(0.63, 0.689, 0.13, 'Satin gown', 'Rapid, confident strokes of white make the satin fabric flash with light.'),
    sp(0.177, 0.626, 0.11, 'Pink armchair', 'A curving gilt seat gives a warm accent to the pale scheme.'),
], ['Art Institute of Chicago: Mrs. George Swinton (Elizabeth Ebsworth)', 'https://www.artic.edu/artworks/4749'])
A('AIC74967', 'The Fates Gathering in the Stars', 'Three women stand above a dark globe, drawing in shining threads from the sky.\nThe Fates of Greek myth spin, measure and cut the thread of each life. Elihu Vedder places their spindle, distaff and shears in the foreground as a reminder of their power over life and death. Swirling drapery binds the group together.', [
    sp(0.418, 0.188, 0.1, 'Spinning Fate', 'The central figure leans out to gather the luminous strands.'),
    sp(0.865, 0.376, 0.09, 'Companion', 'Another bends low, watching the stream pass through her fingers.'),
    sp(0.663, 0.835, 0.11, 'Shears and spindle', 'Their tools, the shears and spindle, lie together on the drapery below.'),
], ['Art Institute of Chicago: The Fates Gathering in the Stars', 'https://www.artic.edu/artworks/74967'])
A('AIC62450', 'Still Life with a Basket of Fruit and Asparagus', 'A basket heaped with peaches, plums, cherries and grapes stands beside a bundle of asparagus.\nLouise Moillon painted this when she was about twenty, at a time when still life was only emerging as a subject in its own right. Her arrangement is calm, clear and closely observed. Loose leaves lie on the wooden table.', [
    sp(0.458, 0.438, 0.12, 'Fruit basket', 'Ripe peaches and plums glow brightly against the very dark background.'),
    sp(0.763, 0.776, 0.09, 'Asparagus', 'Pale stalks tied together lie across the corner of the table.'),
    sp(0.224, 0.875, 0.09, 'Pea pods', 'An opened pod and leaves rest near the front edge.'),
], ['Art Institute of Chicago: Still Life with a Basket of Fruit and Asparagus', 'https://www.artic.edu/artworks/62450'])
A('AIC20530', 'Rabbit Warren at Pontoise, Snow', 'A man walks among snowy hummocks and bare trees above the roofs of a French town.\nThe winter of 1879 was unusually severe, and Camille Pissarro, who returned to snow again and again, explored it from his home at Pontoise. Broken strokes of blue, white and green catch the cold light.', [
    sp(0.85, 0.8, 0.06, 'Walker', 'A dark figure with a stick trudges along the path.'),
    sp(0.753, 0.5, 0.09, 'Red chimneys', 'Warm touches on the roofs stand out amid the whites.'),
    sp(0.264, 0.275, 0.12, 'Bare trees', 'Thin trunks and twigs scratch upwards into the grey sky.'),
], ['Art Institute of Chicago: Rabbit Warren at Pontoise, Snow', 'https://www.artic.edu/artworks/20530'])
A('AIC44065', 'Just Dessert', 'A tankard, coconut, ginger jar, grapes and a box of figs sit on a marble tabletop.\nThis is one of only three works William Michael Harnett painted in the year before his death. He sets exotic foods beside everyday vessels and renders each surface so that it seems within reach.', [
    sp(0.437, 0.559, 0.08, 'Ginger jar', 'A turquoise pot wrapped in cord holds the centre of the group.'),
    sp(0.508, 0.717, 0.09, 'Green grapes', 'The bunch spills forward over the front of the shelf.'),
    sp(0.736, 0.583, 0.09, 'Copper pot', 'A burnished vessel reflects the light beside a leafy sprig.'),
], ['Art Institute of Chicago: Just Dessert', 'https://www.artic.edu/artworks/44065'])
A('AIC97873', 'Rip Van Winkle', 'A white-bearded man points and protests before a puzzled village crowd.\nJohn Quidor often took his subjects from Washington Irving. Here Rip, just returned from a sleep of twenty years in the Catskill Mountains, tries to make sense of a town that no longer knows him. Villagers crowd around to stare.', [
    sp(0.549, 0.491, 0.08, 'Rip', 'Ragged and bewildered, the old sleeper clutches his rusty gun.'),
    sp(0.275, 0.569, 0.08, 'Official', 'A man in a blue coat demands to know who he is.'),
    sp(0.783, 0.284, 0.11, 'Village inn', 'The tall building and flag show how the place has changed.'),
], ['Art Institute of Chicago: Rip Van Winkle', 'https://www.artic.edu/artworks/97873'])
A('AIC138', 'Flower Girl in Holland', 'A young woman in blue carries great bunches of flowers along a path beside a brick house.\nGeorge Hitchcock lived and worked for twenty years at Egmond in the Netherlands. He specialised in women in local dress set among blooms, painted with the clear light of the coastal country. Red brick and green grass frame her walk.', [
    sp(0.529, 0.346, 0.1, 'Flower seller', 'She pauses on the path in her cap and long blue dress.'),
    sp(0.494, 0.596, 0.08, 'Bouquets', 'A mass of white, yellow and pink blossoms hangs from her arm.'),
    sp(0.309, 0.288, 0.09, 'Bare trees', 'Slim bare trunks line the walk, showing that it is early spring.'),
], ['Art Institute of Chicago: Flower Girl in Holland', 'https://www.artic.edu/artworks/138'])
A('AIC100350', 'Chariot Race', 'Teams thunder round the Circus Maximus in clouds of dust before a packed stand.\nJean-Léon Gérôme said he based this panorama of ancient Rome on archaeological research. Its smooth finish and almost cinematic drama made such scenes very popular with wealthy collectors. An obelisk and distant hills rise beyond the track under a wide evening sky.', [
    sp(0.732, 0.773, 0.13, 'Racing teams', 'Horses and drivers bunch together as they sweep towards us.'),
    sp(0.224, 0.515, 0.13, 'Crowd', 'Thousands of spectators fill the tiers of seats along the side.'),
    sp(0.838, 0.515, 0.09, 'Turning posts', 'Tall gilded cones mark the end of the central barrier.'),
], ['Art Institute of Chicago: Chariot Race', 'https://www.artic.edu/artworks/100350'])
A('AIC69619', 'Major-General Henry Dearborn', 'A silver-haired officer in a dark uniform heavy with gold embroidery looks out with assurance.\nHenry Dearborn fought in the Revolution and served as secretary of war under Jefferson. Gilbert Stuart painted him, idealised and vigorous, as a commander in the War of 1812. A dark, warm background throws the head and the gold braid into relief.', [
    sp(0.502, 0.292, 0.11, 'Ruddy face', 'Fresh colour and a firm mouth convey vigour in late middle age.'),
    sp(0.846, 0.605, 0.09, 'Epaulette', 'Thick gold fringe on the shoulder marks his high rank.'),
    sp(0.497, 0.762, 0.09, 'Badge and sash', 'A ribboned order hangs beside the red band across his chest.'),
], ['Art Institute of Chicago: Major-General Henry Dearborn', 'https://www.artic.edu/artworks/69619'])
A('AIC105887', 'Portrait of a Young Woman', "A young woman in a broad hat rests her folded arms on a ledge and looks straight out.\nHer fanciful dress and easy pose suggest a character study more than a commissioned likeness. Aert de Gelder, one of Rembrandt's last pupils, kept his master's warm browns and thick paint alive.", [
    sp(0.496, 0.334, 0.09, 'Open gaze', 'Parted lips and bright eyes give a lively sense of presence.'),
    sp(0.501, 0.146, 0.11, 'Feathered hat', 'A wide brim with a plume casts a warm shade.'),
    sp(0.527, 0.866, 0.1, 'Folded arms', 'Her hand seems to venture over the sill into our space.'),
], ['Art Institute of Chicago: Portrait of a Young Woman', 'https://www.artic.edu/artworks/105887'])
A('AIC44739', 'Milton Dictating to His Daughter', 'The blind poet sits in shadow as one daughter writes down his words and another sews.\nJohn Milton composed Paradise Lost after losing his sight. Henry Fuseli, a forerunner of Romanticism, heightens the drama with a strong contrast of pale figures and deep gloom. Milton sits apart in a tall chair, hands folded, lost in the vision he is describing.', [
    sp(0.775, 0.309, 0.09, 'Milton', 'His unseeing eyes turn upward as the lines take shape.'),
    sp(0.455, 0.344, 0.1, 'Writing daughter', 'Bent over the desk, she records the poem with care.'),
    sp(0.217, 0.532, 0.09, 'Needlework', 'The seated girl draws her thread through the cloth while she listens.'),
], ['Art Institute of Chicago: Milton Dictating to His Daughter', 'https://www.artic.edu/artworks/44739'])

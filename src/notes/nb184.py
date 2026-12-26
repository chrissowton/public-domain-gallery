# Batch 184: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET436840', 'Self-Portrait with Two Pupils, Marie Gabrielle Capet and Marie Marguerite Carreaux de Rosemond', 'A painter in a shimmering blue satin gown and plumed hat sits at her easel while two young women look over her shoulder.\nLabille-Guiard was one of the few women admitted to the French Royal Academy, and she argued for others. The large canvas presents her as both a fashionable lady and a working teacher of her craft.', [
    sp(0.478, 0.398, 0.09, 'The painter', 'Holding palette and brushes, she looks out from beneath a broad hat with feathers.'),
    sp(0.655, 0.235, 0.07, 'Two pupils', 'The young women lean close together to study the work on the easel.'),
], ['Metropolitan Museum of Art: Self-Portrait with Two Pupils, Marie Gabrielle Capet and Marie Marguerite Carreaux de Rosemond', 'https://www.metmuseum.org/art/collection/search/436840'])
A('MET435882', 'Still Life with Apples and a Pot of Primroses', 'Ripe apples lie scattered over a white cloth beside a leafy potted primrose against a turquoise wall.\nCézanne returned to apples again and again. He builds each fruit with patches of warm and cool colour, and tilts the table slightly, so that solid form matters more than strict perspective. The colours feel fresh and solid.', [
    sp(0.549, 0.756, 0.08, 'Apples', 'Red, orange and green are laid side by side to round each fruit.'),
    sp(0.702, 0.179, 0.08, 'Primroses', 'Pale pink flowers crown the broad dark leaves above the pot.'),
], ['Metropolitan Museum of Art: Still Life with Apples and a Pot of Primroses', 'https://www.metmuseum.org/art/collection/search/435882'])
A('MET438590', 'Comtesse de La Tour-Maubourg', "A young woman in a ruffled cream dress stands on a terrace with her hands loosely clasped.\nChassériau, a pupil of Ingres, painted her in Rome, where her husband's family served as diplomats. The smooth pale face and long neck stand out against dark foliage and a bright southern sky. The mood is cool and poised.", [
    sp(0.472, 0.280, 0.08, 'Face', 'Sleek dark hair parted in the middle frames a calm, direct gaze.'),
    sp(0.472, 0.648, 0.08, 'Bracelet and hands', 'Her crossed hands, with a jewelled bracelet, rest before the flounced gown.'),
], ['Metropolitan Museum of Art: Comtesse de La Tour-Maubourg', 'https://www.metmuseum.org/art/collection/search/438590'])
A('MET438389', 'Madame Jacques-Louis-Étienne Reizet', 'A woman with tight dark curls, a fur-trimmed wrap and black lace looks warmly at the viewer.\nGirodet painted this late in his career. Glossy hair, fur and velvet are rendered with great polish, while the soft light on the face and throat gives the sitter a lively and friendly presence. Her ease makes the portrait feel intimate.', [
    sp(0.499, 0.292, 0.09, 'Face', 'Rosy cheeks and a slight smile give the portrait its immediate charm.'),
    sp(0.844, 0.772, 0.11, 'Fur wrap', 'Thick tawny fur slips from one shoulder over red velvet.'),
], ['Metropolitan Museum of Art: Madame Jacques-Louis-Étienne Reizet', 'https://www.metmuseum.org/art/collection/search/438389'])
A('MET438098', 'Tea', 'A young woman in a black hat with yellow ribbons pours from a silver urn beside a window over the river.\nTissot had recently settled in London. Lace, flounces and gleaming tableware are painted with sharp precision, against the slatted blinds and the masts and water outside. The quiet ritual has a poised, domestic calm.', [
    sp(0.438, 0.274, 0.07, 'Hat and face', 'She looks aside as she works, under a tall hat trimmed with ribbons.'),
    sp(0.773, 0.606, 0.08, 'Silver urn', 'The polished vessel stands among cups on the dark table.'),
], ['Metropolitan Museum of Art: Tea', 'https://www.metmuseum.org/art/collection/search/438098'])
A('MET438016', 'The Streetwalker', 'A woman with piled golden hair and a high-buttoned jacket faces the viewer in a leafy garden.\nToulouse-Lautrec painted working women of Paris without mockery or glamour. Thinned paint and long separate strokes on bare cardboard give the figure and the greenery a sketch-like freshness. Her direct presence is hard to forget.', [
    sp(0.465, 0.345, 0.09, 'Face', 'Her pale features and level look are set down with calm honesty.'),
    sp(0.221, 0.167, 0.11, 'Foliage', 'Quick strokes of green, blue and violet suggest the garden behind.'),
], ['Metropolitan Museum of Art: The Streetwalker', 'https://www.metmuseum.org/art/collection/search/438016'])
A('MET437974', 'Scene in the Jewish Quarter of Constantine', 'Two women in bright dress rock a baby in a cradle hung from the ceiling of a plain room.\nChassériau travelled to Algeria in 1846 and painted from his memories and studies of the trip. The quiet domestic task is given warmth and dignity, with light falling across the colourful costumes.', [
    sp(0.528, 0.565, 0.08, 'Hanging cradle', 'The sleeping child lies swaddled in a basket swung on cords.'),
    sp(0.278, 0.460, 0.08, 'Young woman', 'Her striped tunic and red headdress stand out against the pale wall.'),
], ['Metropolitan Museum of Art: Scene in the Jewish Quarter of Constantine', 'https://www.metmuseum.org/art/collection/search/437974'])
A('MET437942', 'The Empress Eugénie', 'A woman in an enormous yellow gown stands in profile in a sunlit park.\nWinterhalter was the favourite painter of European courts. The empress is dressed in a manner recalling the eighteenth century, reflecting her interest in Marie Antoinette, and the lush garden frames her like a stage set. The soft evening light adds elegance.', [
    sp(0.488, 0.282, 0.07, 'Profile', 'Her powdered and ribboned hair crowns a clear side view of the face.'),
    sp(0.396, 0.626, 0.14, 'Golden gown', 'Vast folds of satin with black bows spread across the path.'),
], ['Metropolitan Museum of Art: The Empress Eugénie', 'https://www.metmuseum.org/art/collection/search/437942'])
A('MET437920', 'A Vase with Flowers', 'Tulips, roses, irises and a crown imperial rise from a stoneware jug against a dark ground.\nVosmaer was one of the early Dutch painters of flower pieces. Blooms from different seasons appear together, so this is an imagined bouquet, and fallen petals and a sprig rest on the ledge below.', [
    sp(0.593, 0.204, 0.08, 'Tulips', 'Striped petals of red and cream were prized and costly in that period.'),
    sp(0.535, 0.850, 0.09, 'Jug', 'The dull glaze of the stoneware vessel catches a few highlights.'),
], ['Metropolitan Museum of Art: A Vase with Flowers', 'https://www.metmuseum.org/art/collection/search/437920'])
A('MET437915', 'Interior of the Oude Kerk, Delft', 'Tall white columns and pointed arches lead the eye through a quiet Dutch church.\nVan Vliet specialised in church interiors, choosing corner views that make the space feel deep. Painted memorial shields hang on the piers, while small visitors give a sense of the great height of the nave. Sunlight warms the pale stone.', [
    sp(0.327, 0.417, 0.07, 'Memorial shield', 'A diamond-shaped board bearing arms hangs on the nearest column.'),
    sp(0.484, 0.755, 0.05, 'Visitor', 'A cloaked figure stands small at the foot of the great pier.'),
], ['Metropolitan Museum of Art: Interior of the Oude Kerk, Delft', 'https://www.metmuseum.org/art/collection/search/437915'])
A('MET437888', 'The Start of the Race of the Riderless Horses', 'Grooms struggle to hold rearing horses before a crowded stand at the start of a race.\nVernet witnessed the Roman Carnival, at which unmounted horses raced down the Corso. The straining bodies and flying manes convey the explosive moment before the animals are released. Onlookers crowd the stand, sharing the excitement and danger of the start.', [
    sp(0.307, 0.474, 0.09, 'Rearing grey', 'The white horse rises on its hind legs at the centre of the struggle.'),
    sp(0.511, 0.115, 0.11, 'Spectators', 'Rows of onlookers lean over the red-draped stand above. They wait eagerly.'),
], ['Metropolitan Museum of Art: The Start of the Race of the Riderless Horses', 'https://www.metmuseum.org/art/collection/search/437888'])
A('MET437867', 'A Bouquet of Flowers in a Crystal Vase', 'Roses, a tulip, an iris and smaller blossoms glow against black in a clear glass vase.\nVeerendael was an Antwerp painter of flowers. He arranges colours with care and records each petal minutely, adding a butterfly and fallen rose that hint at the shortness of beauty. Each flower seems freshly cut and very near.', [
    sp(0.215, 0.715, 0.07, 'Butterfly', 'A small pale butterfly settles near the rose at the lower left.'),
    sp(0.506, 0.757, 0.08, 'Glass vase', 'The crystal, barely visible in the dark, holds the green stems.'),
], ['Metropolitan Museum of Art: A Bouquet of Flowers in a Crystal Vase', 'https://www.metmuseum.org/art/collection/search/437867'])
A('MET437825', 'Portrait of a Man', 'A bearded man with long auburn hair turns over his shoulder and grips his dark cloak.\nTitian painted this as a young master in Venice, where such half-length poses were new and daring. Soft transitions of light and a plain ground make the sitter seem alert and close. It remains a vivid likeness.', [
    sp(0.535, 0.268, 0.08, 'Over the shoulder', 'His sidelong gaze gives the sense of sudden contact with the viewer.'),
    sp(0.869, 0.835, 0.07, 'Hand', 'His fingers hold the fabric at the lower right edge of the picture.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437825'])
A('MET437822', 'Portrait of a Man', 'An older man with grey hair and a black robe sits against a dark wall, holding gloves.\nTintoretto painted many Venetian officials and citizens. Nearly all colour is withheld, so that the weathered face and the two pale hands carry the whole character of the sitter. The sober mood suits a man of public standing.', [
    sp(0.446, 0.166, 0.07, 'Face', 'Sharp features and steady eyes emerge from the surrounding darkness.'),
    sp(0.505, 0.804, 0.08, 'Hands', 'Loosely brushed fingers rest against the black cloth of the robe.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437822'])
A('MET437598', 'Portrait of a Man', 'A red-haired man in a black doublet with pale embroidered sleeves holds gloves and a sword hilt.\nSalviati worked in Florence and Rome in the elegant manner of the mid sixteenth century. Cool poise, rich cloth and a carved chair present the young man as a person of rank. The pale sleeves add a note of luxury.', [
    sp(0.494, 0.219, 0.07, 'Cool gaze', 'His steady look and trim beard convey composure and pride.'),
    sp(0.666, 0.743, 0.08, 'Sword hilt', 'The ornate metal hilt gleams near his hand at the lower right.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437598'])
A('MET437588', 'Drawing the Eel', 'Crowds gather on a frozen waterway outside an inn under a wide winter sky.\nThe title refers to a rough village game in which riders tried to seize an eel hung overhead. Salomon van Ruysdael fills the scene with tiny skaters, sleighs and onlookers among bare trees. The cold air seems crisp and clear.', [
    sp(0.742, 0.757, 0.08, 'Riders', 'Horsemen crowd before the inn as the spectators press around them.'),
    sp(0.687, 0.486, 0.06, 'Flag', 'A striped banner flies from the gable above the busy yard.'),
], ['Metropolitan Museum of Art: Drawing the Eel', 'https://www.metmuseum.org/art/collection/search/437588'])
A('MET437508', 'Self-Portrait', 'A man crowned with cypress leaves writes on a skull with a quill, resting it on a book.\nRosa was painter, poet and actor, and cultivated the image of a philosopher. The inscription and skull turn a likeness into a meditation on death and on lasting fame. The sombre colours suit the grave theme.', [
    sp(0.404, 0.355, 0.09, 'Cypress wreath', 'The dark leaves, linked with mourning, crown his long hair.'),
    sp(0.261, 0.762, 0.09, 'Skull', 'He sets his pen to it as though composing a solemn thought.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/437508'])
A('MET437437', 'Young Woman (La Servante)', 'A young woman in a dark jacket, white apron and yellow bow stands with one hand on her hip.\nRenoir took his models from everyday Paris. Loose, feathery strokes make the papered wall shimmer, while the bright face and crisp contrasts of blue and white give her a confident charm.', [
    sp(0.488, 0.187, 0.07, 'Face', 'Rosy and frank, it is the most carefully finished part of the picture.'),
    sp(0.634, 0.605, 0.06, 'Hand on hip', 'Her relaxed gesture, with a small ring, adds a touch of assurance.'),
], ['Metropolitan Museum of Art: Young Woman (La Servante)', 'https://www.metmuseum.org/art/collection/search/437437'])
A('MET437431', 'Hills around the Bay of Moulin Huet, Guernsey', 'Grassy slopes tumble toward a rocky blue bay under a sky of pale clouds.\nRenoir spent a late summer on Guernsey in 1883. Short, varied strokes of green, ochre and violet make the vegetation flicker in the sea light, with no figure to interrupt the view. The fresh colour conveys warm, breezy weather.', [
    sp(0.395, 0.442, 0.08, 'Bay', 'A wedge of deep blue water opens between the cliffs.'),
    sp(0.678, 0.743, 0.12, 'Vegetation', 'Dabs of many greens build up the wild growth on the slope.'),
], ['Metropolitan Museum of Art: Hills around the Bay of Moulin Huet, Guernsey', 'https://www.metmuseum.org/art/collection/search/437431'])
A('MET437398', 'Flora', 'A young woman in a loose white blouse and flowered hat holds out blossoms in her hand.\nRembrandt depicts her as Flora, goddess of spring, in a profile that recalls Titian. Thick paint builds up the pleated sleeves, while the warm brown ground keeps all attention on her. The mood is gentle and dreamlike.', [
    sp(0.466, 0.136, 0.08, 'Flowered hat', 'Leaves and small red blooms deck the broad dark brim.'),
    sp(0.091, 0.751, 0.07, 'Offered flowers', 'Her extended hand seems to present blossoms to someone beyond the edge.'),
], ['Metropolitan Museum of Art: Flora', 'https://www.metmuseum.org/art/collection/search/437398'])
A('MET437385', 'Man in a Turban', "An elderly man in a white turban and golden cloak stands holding a staff.\nRembrandt painted this soon after moving to Amsterdam. Such costumed figures let him display exotic fabrics and dramatic light, and the man's stern bearing suggests an eastern ruler of his imagination. The golden light gives him real presence.", [
    sp(0.474, 0.23, 0.09, 'Turban', 'Wound white cloth with a jewel crowns the lined face.'),
    sp(0.551, 0.49, 0.07, 'Medallion', 'A gold ornament glints on the chest above the cloak.'),
], ['Metropolitan Museum of Art: Man in a Turban', 'https://www.metmuseum.org/art/collection/search/437385'])
A('MET437376', 'A Cat Stealing Fish', 'A cat creeps over a ledge toward a heap of fish beside a tilted copper pan.\nRecco was the leading painter of fish still life in Naples. Wet silver and red scales shine out of deep darkness, and the watchful thief adds a spark of life and humour. The moment before the theft is full of tension.', [
    sp(0.665, 0.271, 0.07, 'Cat', 'Its bright eyes gleam as it reaches toward the catch.'),
    sp(0.383, 0.838, 0.08, 'Fish', 'Slippery bodies sprawl across the stone with glints of light.'),
], ['Metropolitan Museum of Art: A Cat Stealing Fish', 'https://www.metmuseum.org/art/collection/search/437376'])
A('MET437262', 'Henry Frederick, Prince of Wales, with Sir John Harington, in the Hunting Field', 'A boy in green sheathes a sword over a fallen stag while his companion kneels to hold its antlers.\nPeake painted the young heir to the English throne at about nine years old. The hunting ritual, horse, hound and bright costumes proclaim courage and royal training. It is a lively and ambitious double portrait.', [
    sp(0.619, 0.271, 0.06, 'The prince', 'Under a plumed hat he looks out with a serious, practised air.'),
    sp(0.906, 0.626, 0.08, 'White hound', "The patient dog rests at the right among the horse's legs."),
], ['Metropolitan Museum of Art: Henry Frederick, Prince of Wales, with Sir John Harington, in the Hunting Field', 'https://www.metmuseum.org/art/collection/search/437262'])
A('MET437227', 'The Love Letter', 'A young woman in white satin reads a letter while a maid dresses her hair.\nOchtervelt was admired for painting gleaming fabrics. A second servant waits in the shadow, a spaniel dozes on the floor and a rich carpet covers the table, hinting at comfort and romance. The quiet moment invites guesses about who wrote.', [
    sp(0.385, 0.571, 0.07, 'The letter', 'She holds the small sheet in her lap, absorbed in its words.'),
    sp(0.116, 0.918, 0.06, 'Spaniel', 'The little dog lies quietly in the lower left corner.'),
], ['Metropolitan Museum of Art: The Love Letter', 'https://www.metmuseum.org/art/collection/search/437227'])
A('MET437159', 'Young Woman Knitting', 'A woman in a straw hat sits on a garden chair, bent over her knitting in bright sunlight.\nMorisot was a central member of the Impressionist group. Rapid, open strokes let figure, chair, path and foliage melt into one another, leaving parts of the canvas barely covered. The mood is calm and absorbed.', [
    sp(0.417, 0.207, 0.08, 'Straw hat', 'A ribboned hat shades the face bent over the work.'),
    sp(0.529, 0.767, 0.09, 'Knitting', 'Dabs of pink and red suggest the yarn in her busy hands.'),
], ['Metropolitan Museum of Art: Young Woman Knitting', 'https://www.metmuseum.org/art/collection/search/437159'])
A('MET437158', 'Portrait of a Man', 'A bearded man in black holds a letter and looks up thoughtfully beside a window view of hills.\nMoretto worked in Brescia and was a fine observer of character. An hourglass and patterned cloth at the sill suggest learning and an awareness of passing time. The mood is quiet and reflective.', [
    sp(0.468, 0.162, 0.08, 'Upward gaze', 'His eyes lift as though weighing what he has just read.'),
    sp(0.136, 0.823, 0.05, 'Hourglass', 'The small glass at the lower left is a reminder of time.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437158'])
A('MET437143', 'Portrait of a Man in White', 'A slender man in a white padded doublet and hose stands before a red curtain.\nThe painter is known only by the initials on the panel, and the inscription gives the year 1574. The fashionable costume, sword and raised finger make an elegant display of status. He stands as if posing for admiration.', [
    sp(0.517, 0.227, 0.06, 'Face', 'A small beard and black plumed cap frame a confident look.'),
    sp(0.526, 0.405, 0.08, 'White doublet', 'The quilted satin with its swelling hose is the height of court fashion.'),
], ['Metropolitan Museum of Art: Portrait of a Man in White', 'https://www.metmuseum.org/art/collection/search/437143'])
A('MET437092', 'Portia', 'A woman with auburn curls in a flowing red robe stands beside a column, holding a paper.\nMillais shows the heroine of The Merchant of Venice, who disguises herself as a lawyer. The scarlet costume recalls a doctor of law, and her steady gaze suggests intelligence and resolve. The warm colour fills the picture.', [
    sp(0.51, 0.23, 0.08, 'Steady gaze', 'She looks past the viewer, composed and determined. Her lips are closed.'),
    sp(0.727, 0.897, 0.06, 'Paper', 'The rolled document in her hand points to her legal plea. She holds it firmly.'),
], ['Metropolitan Museum of Art: Portia', 'https://www.metmuseum.org/art/collection/search/437092'])
A('MET437080', 'The Mill of Montmartre', 'A dark windmill stands on a rise against a broad, stormy sky above a sunlit plain.\nMichel painted the outskirts of Paris when they were still open country. Inspired by Dutch masters, he sets the silhouette of the mill against dramatic bands of light and shadow. The mood is brooding and grand.', [
    sp(0.285, 0.427, 0.08, 'Windmill', 'Its sails make a sharp black cross against the clouds.'),
    sp(0.763, 0.685, 0.11, 'Sunlit plain', 'A band of golden fields stretches toward the far horizon.'),
], ['Metropolitan Museum of Art: The Mill of Montmartre', 'https://www.metmuseum.org/art/collection/search/437080'])
A('MET437071', 'The Visit to the Nursery', 'A visitor enters a grand room where a mother holds a newborn beside the cradle.\nMetsu shows the polite custom of calling on a new mother. The marble floor, tall chimney piece, carpet and silver convey the wealth of a prosperous Amsterdam household. The newborn is the centre of attention for everyone there.', [
    sp(0.671, 0.718, 0.07, 'Mother and baby', 'The seated woman holds the swaddled infant on her lap.'),
    sp(0.264, 0.632, 0.07, 'Visitor', 'A lady in black and white steps forward with a graceful greeting.'),
], ['Metropolitan Museum of Art: The Visit to the Nursery', 'https://www.metmuseum.org/art/collection/search/437071'])
A('MET436965', 'The Monet Family in Their Garden at Argenteuil', "Camille Monet sits on the grass with her son, while the painter Claude Monet tends flowers nearby.\nManet painted this during a summer visit, as Monet's friends worked outdoors along the Seine. A cock, hen and chick add humour, and quick strokes keep the scene fresh and sunny. The garden seems full of easy family life.", [
    sp(0.595, 0.451, 0.08, 'Camille and Jean', 'The mother in white leans back as the boy rests against her.'),
    sp(0.169, 0.346, 0.07, 'Claude Monet', 'Bending with his watering can beside him, he works among the plants.'),
], ['Metropolitan Museum of Art: The Monet Family in Their Garden at Argenteuil', 'https://www.metmuseum.org/art/collection/search/436965'])
A('MET436957', 'Madame Edouard Manet', "A woman in a grey coat and black hat is shown in profile against a loosely brushed ground.\nThe sitter is the painter's wife, born Suzanne Leenhoff, a gifted pianist. The canvas was left sketch-like, so that a few firm touches define the face while much of the dress is merely suggested.", [
    sp(0.410, 0.263, 0.09, 'Face', 'Warm flesh and red lips stand out from the cool greys.'),
    sp(0.368, 0.111, 0.09, 'Black hat', 'The dark shape with its ribbon crowns the whole composition.'),
], ['Metropolitan Museum of Art: Madame Edouard Manet', 'https://www.metmuseum.org/art/collection/search/436957'])
A('MET436889', 'Peasants Dancing', 'Villagers dance, drink and make music outside a weathered inn beneath a gnarled tree.\nLingelbach, born in Germany, settled in Amsterdam after years in Italy. The southern light and distant hills reflect those travels, while the lively crowd belongs to the tradition of peasant merrymaking. A sense of noise and good cheer fills the scene.', [
    sp(0.538, 0.677, 0.08, 'Dancers', 'Figures kick up their heels in the open space before the house.'),
    sp(0.600, 0.278, 0.12, 'Bare tree', 'Its twisting branches rise high against the pale evening sky.'),
], ['Metropolitan Museum of Art: Peasants Dancing', 'https://www.metmuseum.org/art/collection/search/436889'])
A('MET436831', 'An Extensive Wooded Landscape', 'From a high viewpoint a winding river and endless fields stretch to the horizon under great clouds.\nKoninck was celebrated for such panoramas. Bands of shadow and sunlight pattern the flat land, and tiny riders on the sandy road reveal how vast the view is. The land seems to go on for ever.', [
    sp(0.508, 0.33, 0.14, 'Towering clouds', 'Heaped clouds occupy more than half the canvas and set its mood.'),
    sp(0.814, 0.865, 0.07, 'River', 'A pale curve of water carries small boats through the plain.'),
], ['Metropolitan Museum of Art: An Extensive Wooded Landscape', 'https://www.metmuseum.org/art/collection/search/436831'])
A('MET436818', 'A Musician and His Daughter', "A man with a large lute rests one foot on a ledge while a little girl stands beside him.\nDe Keyser painted small full-length portraits for Amsterdam patrons. The instruments announce the sitter's love of music, and the child's miniature adult dress mirrors his sober elegance. The pair share a quiet, proud bond.", [
    sp(0.085, 0.519, 0.08, 'Lute', 'The great pear-shaped instrument leans against him at the left.'),
    sp(0.843, 0.436, 0.06, 'Daughter', 'She stands very upright in a wide white collar and dark gown.'),
], ['Metropolitan Museum of Art: A Musician and His Daughter', 'https://www.metmuseum.org/art/collection/search/436818'])
A('MET436805', 'Still Life with Fruit, Glassware, and a Wanli Bowl', 'A porcelain bowl of fruit, a peeled lemon and fine glasses glimmer out of deep darkness.\nKalf was the master of sumptuous Dutch still life. A Chinese bowl and costly glass show the reach of trade, while the spiral of peel displays his delight in texture and light. The glow seems to come from within.', [
    sp(0.426, 0.691, 0.07, 'Porcelain bowl', 'Blue and white ware from China holds the ripe fruit.'),
    sp(0.450, 0.828, 0.06, 'Lemon peel', 'The curling strip hangs over the edge of the table.'),
], ['Metropolitan Museum of Art: Still Life with Fruit, Glassware, and a Wanli Bowl', 'https://www.metmuseum.org/art/collection/search/436805'])
A('MET436752', 'Pomegranates and Other Fruit in a Landscape', 'Split pomegranates, grapes and gourds are heaped on rocky ground under a mountain sky.\nAbraham Brueghel, of the famous Antwerp family, made his career in Italy. The open fruit glistens with seeds, and the outdoor setting gives the abundance a theatrical, southern richness. The ripeness of everything invites the viewer to reach out and taste.', [
    sp(0.189, 0.421, 0.09, 'Pomegranates', 'The burst skins reveal clusters of red, glassy seeds. They look very ripe.'),
    sp(0.722, 0.519, 0.08, 'Grapes', 'Translucent clusters catch the light at the right. They hang in heavy bunches.'),
], ['Metropolitan Museum of Art: Pomegranates and Other Fruit in a Landscape', 'https://www.metmuseum.org/art/collection/search/436752'])
A('MET436692', 'The Sackville Children', 'Three fair-haired children in white frocks and bright breeches stand together in a park.\nHoppner was a fashionable London portraitist who followed Reynolds. Soft brushwork and a cloudy landscape frame the little group, whose clasped hands and glances suggest affection and play. It is a tender image of childhood. Painted as one group, they seem close.', [
    sp(0.341, 0.404, 0.07, 'Eldest child', 'She steadies herself against the bank and looks down shyly.'),
    sp(0.732, 0.586, 0.08, 'Embrace', 'The boy wraps his arms about the youngest, who holds still.'),
], ['Metropolitan Museum of Art: The Sackville Children', 'https://www.metmuseum.org/art/collection/search/436692'])
A('MET436671', 'Peacocks', 'A splendid peacock perches above a garden scene with a crane, a monkey, a squirrel and fruit.\nHondecoeter was the great Dutch painter of birds. Each feather and animal is observed closely, and the classical stonework suggests the grounds of a grand country estate. The display is both lively and grand.', [
    sp(0.445, 0.615, 0.11, 'Tail feathers', 'The long train sweeps downward with its shimmering eye markings.'),
    sp(0.630, 0.830, 0.06, 'Monkey', 'It crouches beside the heap of fruit at the foot of the wall.'),
], ['Metropolitan Museum of Art: Peacocks', 'https://www.metmuseum.org/art/collection/search/436671'])
A('MET436652', 'Entrance to a Village', 'A sandy road leads between tall trees toward cottages and a church spire.\nHobbema loved the wooded countryside of the eastern Netherlands. Patches of sunlight alternate with deep shade, drawing the eye step by step into the quiet village beyond. The peaceful scene invites a slow and wandering look. Nothing disturbs the calm.', [
    sp(0.275, 0.462, 0.11, 'Great tree', 'Its dense dark crown dominates the middle of the view.'),
    sp(0.813, 0.599, 0.06, 'Spire', 'A church steeple rises in the distance above the roofs.'),
], ['Metropolitan Museum of Art: Entrance to a Village', 'https://www.metmuseum.org/art/collection/search/436652'])
A('MET436647', 'The Huis ten Bosch at The Hague and Its Formal Garden', 'A brick country palace stands behind clipped hedges, paths and a tall garden obelisk.\nVan der Heyden was famed for minute views of buildings. Every window and leaf is carefully set down, with small figures strolling in the ordered grounds under a broad evening sky. The calm order of the garden is very satisfying.', [
    sp(0.622, 0.614, 0.08, 'Palace', 'The domed house, a residence of the House of Orange, anchors the view.'),
    sp(0.739, 0.542, 0.07, 'Obelisk', 'A slender green frame rises above the garden walk. It marks the axis.'),
], ['Metropolitan Museum of Art: The Huis ten Bosch at The Hague and Its Formal Garden', 'https://www.metmuseum.org/art/collection/search/436647'])
A('MET436637', 'Still Life: A Banqueting Scene', 'A table is piled with a lobster, fruit, a pewter jug and tall gilded vessels.\nDe Heem brought Dutch precision to the lavish banquet pieces favoured in Antwerp. The abundance delights the eye, while the clock at the right may hint that pleasures pass. It is a feast meant to be admired.', [
    sp(0.488, 0.597, 0.08, 'Lobster', 'Its bright red shell is the strongest colour on the table.'),
    sp(0.885, 0.222, 0.07, 'Clock', 'The dial in the upper right marks the passing hours.'),
], ['Metropolitan Museum of Art: Still Life: A Banqueting Scene', 'https://www.metmuseum.org/art/collection/search/436637'])
A('MET436624', 'Portrait of a Woman', 'A woman in black with a broad white collar sits with clasped hands holding a fan.\nHals painted the citizens of Haarlem with vigorous, visible strokes. A column and distant townscape frame the sitter, whose warm face and ruddy hands seem alive against the dark dress. The portrait feels direct and warm.', [
    sp(0.520, 0.333, 0.08, 'Face', 'A slight smile and bright eyes give her a candid presence.'),
    sp(0.239, 0.722, 0.07, 'Folded hands', 'Quick touches of paint model the fingers and gold bracelet.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436624'])
A('MET436619', 'Petrus Scriverius', 'A man with a red-gold beard and great white ruff leans through a painted oval frame, holding gloves.\nScriverius was a Haarlem scholar and historian. Hals creates the illusion of a sitter stepping out of the picture, as the hand reaches past the painted stone. The effect is lively and surprising.', [
    sp(0.447, 0.362, 0.09, 'Face', 'Keen eyes beneath heavy brows are turned toward the viewer.'),
    sp(0.563, 0.897, 0.07, 'Gloves', 'The hand and dangling gloves cross the edge of the painted opening.'),
], ['Metropolitan Museum of Art: Petrus Scriverius', 'https://www.metmuseum.org/art/collection/search/436619'])
A('MET436617', 'Portrait of a Bearded Man with a Ruff', 'A bearded man in black with a full white ruff lays his hand on his chest within a painted oval.\nThe inscription records his age. Hals combines dignified dress with quick, lively brushwork, so that the gesture and parted lips suggest a person about to speak. The effect is immediate and personal.', [
    sp(0.477, 0.261, 0.09, 'Face', 'Ruddy cheeks and a trim beard are painted with lively touches.'),
    sp(0.607, 0.649, 0.07, 'Hand on chest', 'The gesture, with a gold ring, expresses sincerity. It draws the eye.'),
], ['Metropolitan Museum of Art: Portrait of a Bearded Man with a Ruff', 'https://www.metmuseum.org/art/collection/search/436617'])
A('MET436590', 'The Empress Elizabeth of Russia on Horseback, Attended by a Page', 'A woman in a green uniform and tricorne rides a black horse, a page walking before her.\nThe picture, attributed to Grooth, shows the Russian empress as a commanding rider in military dress. The quiet port behind and rich saddle cloth add to the image of authority. The portrait is stately and theatrical.', [
    sp(0.627, 0.386, 0.07, 'Empress', 'She sits upright and holds a baton as a sign of command.'),
    sp(0.507, 0.563, 0.1, 'Black horse', 'The animal lifts a foreleg in a graceful, trained step.'),
], ['Metropolitan Museum of Art: The Empress Elizabeth of Russia on Horseback, Attended by a Page', 'https://www.metmuseum.org/art/collection/search/436590'])
A('MET436586', 'Princess Varvara Nikolaevna Gagarina', 'A young woman in white places a wreath of flowers on a small shaggy dog.\nGreuze portrayed many members of the Russian nobility who visited Paris. Soft skin, gauzy muslin and pink roses give the oval picture a gentle, sentimental charm typical of his work. The mood is tender and playful.', [
    sp(0.493, 0.306, 0.09, 'Face', 'Loose curls frame a calm face with a faint smile.'),
    sp(0.751, 0.651, 0.09, 'Little dog', 'The fluffy pet submits patiently to being crowned. Its eyes are bright.'),
], ['Metropolitan Museum of Art: Princess Varvara Nikolaevna Gagarina', 'https://www.metmuseum.org/art/collection/search/436586'])
A('MET436555', 'Sandy Road with a Farmhouse', 'Two people rest by a sandy track that runs past a cottage and a ragged old tree.\nVan Goyen helped to make the plain Dutch countryside a subject in its own right. A restrained palette of browns and greys unites dunes, thatch and cloudy sky. The view is humble, quiet and full of air.', [
    sp(0.112, 0.299, 0.11, 'Old tree', 'Its twisted trunk and broken branches fill the left side.'),
    sp(0.525, 0.836, 0.06, 'Travellers', 'Two small figures pause on the rise beside the road.'),
], ['Metropolitan Museum of Art: Sandy Road with a Farmhouse', 'https://www.metmuseum.org/art/collection/search/436555'])
A('MET436538', 'Portrait of a Man', 'A man in a black cap and grey cloak looks to one side, holding a roll of papers.\nGossart was among the first Netherlandish artists to travel to Italy. His portraits combine sculptural solidity with exact detail, seen here in the firm face, fur and ringed hand. He seems serious and self-assured.', [
    sp(0.465, 0.271, 0.09, 'Face', 'Clear light models the nose, lips and watchful eyes. The mouth is firmly set.'),
    sp(0.268, 0.887, 0.07, 'Papers', 'The rolled sheets in his hand may refer to his office.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/436538'])
A('MET436481', 'Cafe House, Cairo (Casting Bullets)', 'Men in bright robes gather in a dim coffee house, where one heats metal over a brick stove.\nGérôme travelled often in Egypt and built detailed scenes from studies and photographs. Light picks out turbans, sashes and weapons against the shadowed walls. The room feels warm, smoky and crowded with detail.', [
    sp(0.311, 0.532, 0.08, 'At the stove', 'A man in red tends the fire, ladle in hand.'),
    sp(0.784, 0.731, 0.08, 'Cage', 'A lattice crate and seated figure fill the right foreground.'),
], ['Metropolitan Museum of Art: Cafe House, Cairo (Casting Bullets)', 'https://www.metmuseum.org/art/collection/search/436481'])
A('MET436454', 'Alfred Dedreux as a Child', 'A long-haired boy in a tawny coat sits on a rock before a vast blue sky.\nThe sitter was the son of friends of Géricault, and later became a painter of horses. The low viewpoint and billowing clouds give the child an unexpected, romantic grandeur. The portrait is tender and grand at once.', [
    sp(0.643, 0.225, 0.08, "Boy's gaze", 'Large dark eyes meet the viewer with a grave expression.'),
    sp(0.222, 0.287, 0.11, 'Billowing backdrop', 'Heaped white forms rise against the deep blue behind him.'),
], ['Metropolitan Museum of Art: Alfred Dedreux as a Child', 'https://www.metmuseum.org/art/collection/search/436454'])
A('MET436441', 'Wooded Upland Landscape', 'A winding path leads travellers and cattle past a pool toward a village and distant mountains.\nGainsborough made such imaginary landscapes for his own pleasure. Feathery trees and rhythmic slopes are painted freely in soft greens and greys under a moving sky. The whole view has an easy, musical flow.', [
    sp(0.519, 0.756, 0.06, 'Travellers', 'A figure and a dog make their way along the track.'),
    sp(0.712, 0.416, 0.1, 'Feathery clump', 'A feathery clump rises above the slope at the right.'),
], ['Metropolitan Museum of Art: Wooded Upland Landscape', 'https://www.metmuseum.org/art/collection/search/436441'])
A('MET436436', 'Mrs. Ralph Izard', "A young woman in white with pearls at her throat and a rose at her breast looks out from an oval.\nAlice De Lancey of New York married Ralph Izard of South Carolina and lived for a time in London. Gainsborough's light touch gives the silk and skin a delicate shimmer. The portrait is fresh and graceful.", [
    sp(0.478, 0.386, 0.09, 'Face', 'Dark eyes and hair dressed high give her a poised look.'),
    sp(0.394, 0.771, 0.07, 'Rose', 'A single pink bloom is pinned to the front of her gown.'),
], ['Metropolitan Museum of Art: Mrs. Ralph Izard', 'https://www.metmuseum.org/art/collection/search/436436'])
A('MET436427', 'A Partridge and Small Game Birds', 'A partridge and smaller birds lie among leaves and raspberries in deep woodland shade.\nFyt was an Antwerp specialist in game pieces. Soft plumage is painted with great sensitivity, and the hunting trophy was the kind of picture that appealed to collectors with country tastes. The mood is hushed and still.', [
    sp(0.321, 0.595, 0.09, 'Partridge', 'Its spread wing and pale breast catch most of the light.'),
    sp(0.696, 0.877, 0.06, 'Raspberries', 'Small red fruits add a spot of bright colour below.'),
], ['Metropolitan Museum of Art: A Partridge and Small Game Birds', 'https://www.metmuseum.org/art/collection/search/436427'])
A('MET436258', 'Self-Portrait', 'A young man with tousled auburn hair leans on a stone ledge, his hands elegantly posed.\nVan Dyck painted himself at about twenty, already brilliant and ambitious. The black silk, soft light and refined fingers present him as a gentleman more than a craftsman. His talent and self-belief are plain to see.', [
    sp(0.450, 0.230, 0.08, 'Face', 'He looks out with a confident and slightly dreamy air.'),
    sp(0.301, 0.555, 0.07, 'Hands', 'Long pale fingers are displayed with deliberate grace. They seem almost weightless.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/436258'])
A('MET436116', 'The Turkish Patrol', 'A mounted officer and men on foot hurry down a narrow street beneath a carved balcony.\nDecamps was a pioneer of French scenes set in the eastern Mediterranean, drawn from his travels. Strong sunlight on the wall throws the running figures into vivid relief. The pace and dust of the street can almost be felt.', [
    sp(0.395, 0.418, 0.07, 'Officer', 'A turbaned rider on a white horse leads the party forward.'),
    sp(0.692, 0.176, 0.11, 'Balcony', 'Carved woodwork juts out over the sunlit street. Its shade is deep.'),
], ['Metropolitan Museum of Art: The Turkish Patrol', 'https://www.metmuseum.org/art/collection/search/436116'])
A('MET436083', 'A River Landscape with Storks', "Still water reflects a mass of trees, with storks among the reeds under an evening sky.\nDaubigny often painted from a studio boat on quiet rivers. Thick greens and browns and a pale sky capture the calm of the water's edge, an approach that the Impressionists admired. The mood is quiet and restful.", [
    sp(0.297, 0.517, 0.11, 'Leafy bank', 'A dense clump of foliage dominates the left bank. Its reflection darkens the water.'),
    sp(0.655, 0.751, 0.05, 'Stork', 'A small white bird lifts its wings over the reeds.'),
], ['Metropolitan Museum of Art: A River Landscape with Storks', 'https://www.metmuseum.org/art/collection/search/436083'])
A('MET436045', 'Johann I, the Constant, Elector of Saxony', "A heavy bearded man in a black hat and fur collar appears above a long printed text.\nCranach's workshop made many such portraits of the Saxon electors, patrons of Martin Luther. The verses pasted below praise the ruler and helped spread the image of the dynasty. The blue ground sets the figure off.", [
    sp(0.507, 0.219, 0.09, 'Face', 'Narrowed eyes and a full beard are sharply drawn against blue.'),
    sp(0.507, 0.783, 0.13, 'Printed verses', "Columns of German text recount the elector's deeds in his own voice."),
], ['Metropolitan Museum of Art: Johann I, the Constant, Elector of Saxony', 'https://www.metmuseum.org/art/collection/search/436045'])
A('MET436043', 'Friedrich III, the Wise, Elector of Saxony', 'A grey-bearded man in a black hat and fur gown is shown above a printed verse.\nFriedrich protected Martin Luther at a critical time. This portrait was made after his death, one of a great number produced by Cranach and his workshop to honour the electors. The blue ground makes the head stand out.', [
    sp(0.494, 0.23, 0.09, 'Face', 'A broad grey beard and curled moustache frame a shrewd gaze.'),
    sp(0.419, 0.783, 0.12, 'Verses', 'The pasted sheet below speaks for the prince about his rule.'),
], ['Metropolitan Museum of Art: Friedrich III, the Wise, Elector of Saxony', 'https://www.metmuseum.org/art/collection/search/436043'])

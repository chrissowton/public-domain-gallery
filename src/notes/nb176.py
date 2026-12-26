# Batch 176: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC16231', 'Processional Cross with Saint Mary Magdalene and a Blessed Hermit', 'Christ hangs on a slender cross against burnished gold, with Mary Magdalene in red and a kneeling hermit below.\nLorenzo Monaco, a monk and leading Florentine painter, made this around 1392. The shaped panel was meant to be carried in procession, and its clear colours and simple forms remain unusually well preserved.', [
    sp(0.503, 0.034, 0.05, 'Christ in Glory', 'A small medallion at the top shows Christ again, holding a palm.'),
    sp(0.687, 0.648, 0.08, 'Mary Magdalene', 'Her vivid red cloak sweeps around the foot of the cross.'),
    sp(0.512, 0.821, 0.05, 'Skull cave', 'Beneath the rocky mound a small figure peers out of the darkness.'),
], ['Art Institute of Chicago: Processional Cross with Saint Mary Magdalene and a Blessed Hermit', 'https://www.artic.edu/artworks/16231'])
A('AIC109926', 'Landscape: Window Overlooking the Woods', 'A house with a shuttered window looks out over fields, hedges and dense woods rolling to a grey sky.\nÉdouard Vuillard painted this large view in 1899. Flattened shapes and a close mosaic of greens and golds make the countryside read almost like a tapestry hung on a wall. A lone window looks on.', [
    sp(0.081, 0.508, 0.06, 'Window', 'A figure can be made out at the open shutters of the house.'),
    sp(0.376, 0.46, 0.07, 'Church spire', 'A thin white steeple pokes up from among the trees.'),
    sp(0.773, 0.429, 0.09, 'Golden foliage', 'Stippled yellows gather into rounded crowns across the middle distance.'),
], ['Art Institute of Chicago: Landscape: Window Overlooking the Woods', 'https://www.artic.edu/artworks/109926'])
A('AIC16234', 'The Crucifixion', "Christ stands out alone against gold, while mourners crowd on the left and soldiers and officials on the right.\nTaddeo di Bartolo of Siena painted this for the base of a large altarpiece, directly before the priest's eyes at Mass. Sienese artists often gave these small panels remarkable dramatic force.", [
    sp(0.498, 0.342, 0.07, 'Christ on the cross', 'His thin body is set apart against the shining gold sky.'),
    sp(0.126, 0.520, 0.09, 'Grieving women', 'The Virgin sinks among companions who bend to support her.'),
    sp(0.701, 0.608, 0.07, 'Pointing soldier', 'A man in armour and blue hose looks up toward Christ.'),
], ['Art Institute of Chicago: The Crucifixion', 'https://www.artic.edu/artworks/16234'])
A('AIC16228', 'Saint Francis before the Pope', 'Francis kneels with his brothers as the pope, in white crown and red robe, hands down a document.\nSpinello Aretino painted the moment when the new order of friars, sworn to poverty, gained official approval. The rule was confirmed in 1223, three years before the saint died. Cardinals and friars crowd around them.', [
    sp(0.622, 0.522, 0.07, 'Enthroned pope', 'Raised on steps, the pontiff leans forward to meet the petitioner.'),
    sp(0.267, 0.553, 0.07, 'Kneeling Francis', 'His golden halo and brown habit mark him at the head of the friars.'),
    sp(0.326, 0.355, 0.08, 'Cardinals', 'Red hats and robes of church officials frame the solemn exchange.'),
], ['Art Institute of Chicago: Saint Francis before the Pope', 'https://www.artic.edu/artworks/16228'])
A('AIC97681', 'The Movings', "A crowded street is jammed with carts piled high with bedding and furniture, beneath a domed church and tall houses.\nLouis-Léopold Boilly painted the Paris scramble to find cheap lodgings. A black hearse among the wagons turns moving day into a reflection on life's last move, from this world to the next.", [
    sp(0.386, 0.558, 0.09, 'Laden wagon', 'Chairs, mattresses and a passenger are stacked into a swaying heap.'),
    sp(0.092, 0.451, 0.07, 'Domed church', 'The dome glows in the hazy morning light beyond the traffic.'),
    sp(0.153, 0.903, 0.07, 'Dog cart', 'A team of dogs strains forward with a small load.'),
], ['Art Institute of Chicago: The Movings', 'https://www.artic.edu/artworks/97681'])
A('AIC59908', 'In the Café', 'A woman in a flame-red dress and hat sits alone at a white marble table amid mirrors and gas lamps.\nFernand Lungren, an American who studied briefly in Paris, painted her around 1883. Café life was giving women new freedom to sit in public, and her alert pose suggests she is watching and waiting.', [
    sp(0.333, 0.263, 0.08, 'Red bonnet', 'Her brilliant costume dominates the room and draws every eye.'),
    sp(0.488, 0.553, 0.07, 'Carafe and tray', 'Clear glass and a metal salver catch the light on the tabletop.'),
    sp(0.336, 0.085, 0.08, 'Globe lamps', 'Ornate brass fittings and glowing globes are doubled in the mirrored walls behind.'),
], ['Art Institute of Chicago: In the Café', 'https://www.artic.edu/artworks/59908'])
A('AIC93450', 'Winter Scene', 'Travellers huddle under wraps and lean into driving snow beside a bare tree, with a laden donkey behind.\nFrancisco de Goya painted this small study around 1786 for a tapestry. Cool greys and slanting strokes make the cold felt, and working people take the place of the usual cheerful seasonal pastime.', [
    sp(0.519, 0.628, 0.09, 'Huddled group', 'Wrapped in cloaks, the men press together against the wind.'),
    sp(0.711, 0.902, 0.06, 'Little dog', 'A black and white dog trots ahead with its tail tucked.'),
    sp(0.793, 0.764, 0.08, 'Slaughtered pig', 'The load slung across the donkey hints at the errand.'),
], ['Art Institute of Chicago: Winter Scene', 'https://www.artic.edu/artworks/93450'])
A('AIC16200', 'Christ and the Woman of Samaria', 'Christ and a woman with a water jar face each other across an octagonal well in a gentle open landscape.\nPerugino painted this small scene for the base of an altarpiece, one of a set showing moments when Jesus revealed his divine nature. The calm symmetry lets the conversation take centre stage.', [
    sp(0.488, 0.241, 0.07, 'Well frame', 'Red columns and a hanging bucket rise above the stone basin.'),
    sp(0.803, 0.567, 0.1, 'Samaritan woman', 'In pink and blue, she carries her jar with a graceful sway.'),
    sp(0.193, 0.55, 0.1, 'Christ', 'He gestures gently as he begins to speak of living water.'),
], ['Art Institute of Chicago: Christ and the Woman of Samaria', 'https://www.artic.edu/artworks/16200'])
A('AIC6009', 'The Beggar Boy (The Young Pilgrim)', 'A boy in a white shirt and red waistcoat holds bread, a hat and a rosary, leaning on a tall staff.\nGiovanni Battista Piazzetta of Venice was long thought to have painted a beggar. The sitter is now believed to be his eldest child, Giacomo, dressed as a pilgrim to Santiago de Compostela.', [
    sp(0.478, 0.355, 0.09, 'Frank stare', 'Strong side light picks out his solemn face against the dark.'),
    sp(0.466, 0.689, 0.07, 'Bread loaf', 'A rough round loaf is held with his wide black hat.'),
    sp(0.634, 0.918, 0.06, 'Rosary', 'Dark beads hang from his hand as a sign of devotion.'),
], ['Art Institute of Chicago: The Beggar Boy (The Young Pilgrim)', 'https://www.artic.edu/artworks/6009'])
A('AIC44742', 'Are They Thinking about the Grape?', 'A young shepherd and shepherdess lounge in a leafy glade, feeding each other grapes among their flock.\nFrançois Boucher took the idea from a pantomime of 1745 about first love. Grapes belong to Bacchus, god of pleasure, hinting that this pretty idyll is not wholly innocent. A goat and a watchful child share the scene.', [
    sp(0.526, 0.553, 0.07, 'Shared grapes', 'Their hands meet over the fruit in a playful offering.'),
    sp(0.784, 0.783, 0.08, 'Drowsy sheep', 'Woolly heads crowd together in the lower corner close beside the couple.'),
    sp(0.312, 0.286, 0.13, 'Feathery trees', 'Tall blue-green foliage forms a theatrical backdrop for the lovers.'),
], ['Art Institute of Chicago: Are They Thinking about the Grape?', 'https://www.artic.edu/artworks/44742'])
A('AIC58052', 'Christ Washing the Feet of His Disciples', "Beneath a sweeping green curtain Christ bends to wash an apostle's foot, with arches opening onto a city.\nNicolas Bertin trained in the strict French academy but admired the great Venetians. He sets this act of humility just after the Last Supper on a grand stage, with the table still visible behind.", [
    sp(0.431, 0.673, 0.07, 'Act of washing', 'Christ, in white, cradles the foot over a basin of water.'),
    sp(0.26, 0.613, 0.07, 'Saint Peter', 'The old apostle in blue and yellow draws back in astonishment.'),
    sp(0.641, 0.299, 0.1, 'Arcade', 'Pale classical arches frame a stretch of blue sky and distant buildings.'),
], ['Art Institute of Chicago: Christ Washing the Feet of His Disciples', 'https://www.artic.edu/artworks/58052'])
A('AIC110759', 'Alessandro de’ Medici', 'A young man with dark hair turns to look out, lit sharply against a dim green background.\nJacopo da Pontormo made this study of the first Duke of Florence as a model for more formal portraits. Alessandro was the son of a pope and an enslaved African woman, and was nicknamed il Moro. He wears dark armour under his cloak.', [
    sp(0.278, 0.369, 0.07, 'Direct eyes', 'His wide, watchful gaze gives the small study great immediacy.'),
    sp(0.37, 0.605, 0.06, 'Full lips', 'Soft modelling of mouth and chin was recorded from close observation.'),
    sp(0.502, 0.918, 0.07, 'Mail collar', 'Dark armour links and a red edge are sketched in quickly.'),
], ['Art Institute of Chicago: Alessandro de’ Medici', 'https://www.artic.edu/artworks/110759'])
A('AIC14556', 'Auvers, Panoramic View', 'A jumble of rooftops spills down among trees, with flat fields stretching to a low horizon.\nPaul Cezanne painted this during his first long stay at Auvers, where Camille Pissarro guided him. Blocky patches and ragged brushwork build the village, leaving parts that look unfinished. The sky fills only a narrow strip above.', [
    sp(0.132, 0.359, 0.07, 'Church tower', 'A pale tower with a red roof anchors the left side.'),
    sp(0.753, 0.718, 0.09, 'Blue roofs', 'Slate and tile shapes stack up in firm little wedges.'),
    sp(0.508, 0.192, 0.11, 'Far fields', 'Bands of green and ochre carry the eye into the distance.'),
], ['Art Institute of Chicago: Auvers, Panoramic View', 'https://www.artic.edu/artworks/14556'])
A('AIC30361', 'Entrance to the Port of Honfleur', 'A tall-masted ship and small boats ride choppy water before a harbour town under a sky full of broken cloud.\nJohan Barthold Jongkind, a Dutch painter working in France, helped open the way to Impressionism. Claude Monet said that Jongkind completed the training of his eye. Water and sky take up most of it.', [
    sp(0.366, 0.556, 0.11, 'Sailing ship', 'Its tall masts and coloured flag rise sharply against the bright sky.'),
    sp(0.203, 0.828, 0.06, 'Rowing boat', 'A small dark craft with rowers bobs on the flecked grey water.'),
    sp(0.793, 0.625, 0.1, 'Waterfront houses', 'Pale buildings line the busy quay below the slopes of a wooded hill.'),
], ['Art Institute of Chicago: Entrance to the Port of Honfleur', 'https://www.artic.edu/artworks/30361'])
A('AIC47578', 'Don José Moñino y Redondo, Conde de Floridablanca', "A diplomat in a red coat heavy with gold embroidery holds a letter beside a table of books.\nPompeo Batoni painted him in Rome around 1776, when the count had been Spain's ambassador to the pope. A trained lawyer and writer, he is shown at work, poised and confident. Rich fabric surrounds him.", [
    sp(0.512, 0.207, 0.07, 'Confident face', 'A powdered wig frames his alert and faintly smiling expression as he looks out.'),
    sp(0.49, 0.501, 0.06, 'Order badge', 'A blue ribbon and star mark royal honour on his coat.'),
    sp(0.13, 0.72, 0.09, 'Open letter', 'The unfolded sheet in his hands signals that affairs of state occupy him.'),
], ['Art Institute of Chicago: Don José Moñino y Redondo, Conde de Floridablanca', 'https://www.artic.edu/artworks/47578'])
A('AIC117477', 'The Maid', 'A woman in a white cap, red jacket and striped skirt works over a bowl at a clothed table.\nFrançois Bonvin shows her preparing an ox head for headcheese. City audiences of the 1870s liked such quiet images of traditional work, painted here with a sober care that recalls Dutch interiors.', [
    sp(0.474, 0.146, 0.07, 'White cap', 'Her bowed head is crisply outlined against the dim wall.'),
    sp(0.133, 0.428, 0.07, 'Bottle and glass', 'Dark green glass and a tumbler gleam on the tablecloth.'),
    sp(0.133, 0.824, 0.09, 'Earthenware jug', 'A large clay pitcher stands on the floor in warm light.'),
], ['Art Institute of Chicago: The Maid', 'https://www.artic.edu/artworks/117477'])
A('AIC110527', 'Landscape with Tournament and Hunters', 'A crowd gathers around jousting knights while a wide land of towns, hills and water opens behind.\nJan van Scorel was among the first northern painters to travel to Italy. This panel is poplar, a wood common there, and sets two noble pastimes, the joust and the hunt, in a sweeping world.', [
    sp(0.407, 0.811, 0.08, 'Jousting ground', 'A dense ring of spectators presses around the fence to watch the combat.'),
    sp(0.875, 0.59, 0.06, 'Hunters', 'Small running figures chase their game across the open slope at the right.'),
    sp(0.478, 0.443, 0.09, 'Domed hill town', 'Buildings and ancient forms cluster on the ground beyond the crowded festivities.'),
], ['Art Institute of Chicago: Landscape with Tournament and Hunters', 'https://www.artic.edu/artworks/110527'])
A('AIC111059', 'Flowers and Fruit in a Porcelain Bowl', 'Pears and apples fill a fluted white bowl, ringed with jasmine, marigolds and roses against black.\nJuan de Zurbarán, son of the Seville master Francisco, specialised in still life during a short career. Strong light and a smooth, sensuous touch make each petal and skin stand out. The stone ledge sets them close to us.', [
    sp(0.508, 0.512, 0.11, 'Fluted bowl', 'The ribbed white porcelain catches the light along its pale scalloped rim.'),
    sp(0.61, 0.202, 0.07, 'White lily', 'A starry white bloom opens above the heap of ripe fruit below.'),
    sp(0.214, 0.742, 0.07, 'Marigold', 'A ragged orange flower hangs below the edge of the bowl.'),
], ['Art Institute of Chicago: Flowers and Fruit in a Porcelain Bowl', 'https://www.artic.edu/artworks/111059'])
A('AIC21934', 'Kitchen Scene', "A young African woman leans over a kitchen table set with jugs, bowls, a mortar and crumpled paper.\nDiego Velázquez painted this in Seville around 1619, when he was still very young. The model may have been enslaved in his own or a friend's household, and she is given quiet, grave attention.", [
    sp(0.431, 0.149, 0.08, 'Headcloth', 'A white wrap catches the light above her lowered face.'),
    sp(0.631, 0.61, 0.07, 'Painted jug', 'The glazed and decorated pottery is rendered with a startling sense of solid weight.'),
    sp(0.092, 0.787, 0.09, 'Metal bowl', 'A tilted metal vessel gleams softly where it rests in the deep shadow.'),
], ['Art Institute of Chicago: Kitchen Scene', 'https://www.artic.edu/artworks/21934'])
A('AIC87467', 'Édouard Manet', 'A red-bearded man in a tall silk hat stands holding a walking stick against a plain warm grey wall.\nHenri Fantin-Latour painted his friend Manet in 1867. Critics thought Manet a coarse rebel, and this poised, well-dressed figure answered that view with an image of a gentleman. His gloves and coat complete the effect.', [
    sp(0.458, 0.125, 0.09, 'Top hat', 'The glossy black silk hat adds height and formality to his upright stance.'),
    sp(0.5, 0.292, 0.07, 'Red beard', 'His warm ginger whiskers glow against the sober dark tones of his clothing.'),
    sp(0.361, 0.866, 0.09, 'Walking stick', 'Held crosswise, the cane completes a figure of fashionable ease.'),
], ['Art Institute of Chicago: Édouard Manet', 'https://www.artic.edu/artworks/87467'])
A('AIC896', 'The Road to Market', 'A flock of sheep moves down a tree-lined road in yellow dust, with riders and a walker behind.\nConstant Troyon shows a family heading to market in the early morning, a woman on a donkey with her child and a dog keeping watch. Animals were his great strength. Dogs and drovers follow behind.', [
    sp(0.448, 0.459, 0.08, 'Mother and donkey', 'She rides at the centre of the flock, holding her child.'),
    sp(0.251, 0.793, 0.09, 'Backlit sheep', 'The low sun edges the woolly backs of the flock with warm gold.'),
    sp(0.501, 0.188, 0.14, 'Misty avenue', 'Hazy yellow light opens a path between two tall walls of dark trees.'),
], ['Art Institute of Chicago: The Road to Market', 'https://www.artic.edu/artworks/896'])
A('AIC81535', 'Sea View, Calm Weather', 'Dark sails and a smoking steamer move across flat bands of turquoise water under a pale sky.\nÉdouard Manet painted this in 1864, one of his first sea pictures. Bold, almost written strokes still let each type of vessel be told apart, as the paddle steamer leaves the sailing craft behind. The horizon is set high on the canvas.', [
    sp(0.692, 0.361, 0.08, 'Paddle steamer', 'A plume of smoke trails from the boat heading up channel.'),
    sp(0.478, 0.49, 0.1, 'Dark sails', 'A fishing boat stands almost black against the bright sea.'),
    sp(0.844, 0.568, 0.1, 'Near boat', 'Cut close by the edge, a large hull looms forward.'),
], ['Art Institute of Chicago: Sea View, Calm Weather', 'https://www.artic.edu/artworks/81535'])
A('AIC4783', 'Poppy Field (Giverny)', 'A field speckled pink and red stretches to a row of blue-green trees and one tall poplar.\nClaude Monet began four similar views of poppies near his home in July 1890. Soon afterwards came his wheat stacks, and these canvases show him already working on one motif across several paintings.', [
    sp(0.58, 0.407, 0.09, 'Tall poplar', 'A single slender tree rises to break the long level line of the horizon.'),
    sp(0.305, 0.815, 0.14, 'Poppies', 'Countless dabs of red and green make the meadow shimmer.'),
    sp(0.203, 0.298, 0.08, 'Cloud puffs', 'Soft rose-coloured clouds float gently in the bright violet-blue sky above the trees.'),
], ['Art Institute of Chicago: Poppy Field (Giverny)', 'https://www.artic.edu/artworks/4783'])
A('AIC497', 'A Mother Feeding her Child', 'In a plain beamed room a mother spoons food to a child on her lap, beside a wicker cradle.\nWillem van Mieris used a smooth, enamel-like finish that hides every brushstroke. Painters usually saved such care for silks, but here it dignifies baskets, pots and homely cloth. A table with food waits at the right.', [
    sp(0.373, 0.532, 0.07, 'Mother and child', 'Heads bent together, they make the quiet centre of the room.'),
    sp(0.559, 0.71, 0.08, 'Wicker cradle', 'The woven basket and its bedding are described strand by strand.'),
    sp(0.534, 0.219, 0.07, 'Bird cage', 'A small wicker cage hangs from the ceiling beam above the family group.'),
], ['Art Institute of Chicago: A Mother Feeding her Child', 'https://www.artic.edu/artworks/497'])
A('AIC65509', 'The Feast in the House of Simon', 'Apostles in streaked blues, greens and crimson crowd a round white table under tall arches.\nEl Greco designed the scene late in life and left parts of it to assistants, probably including his son. The different handling of the heads betrays several painters at work on one bold idea. Christ sits at its heart.', [
    sp(0.491, 0.438, 0.07, 'Christ', 'He sits facing forward at the far side of the table.'),
    sp(0.342, 0.73, 0.11, 'Red cloak', 'A hooded figure seen from behind blazes in the foreground.'),
    sp(0.476, 0.637, 0.08, 'Table setting', 'Small dishes and bread are scattered across the white cloth.'),
], ['Art Institute of Chicago: The Feast in the House of Simon', 'https://www.artic.edu/artworks/65509'])
A('AIC78591', 'Marie de’ Medici', "A queen in black with a vast white ruff and pearls sits holding a folded fan.\nFrans Pourbus the Younger painted Marie de' Medici, mother of Louis XIII of France, in 1616, six years after she made him her own portrait painter. Every pleat and jewel is set down with cool precision.", [
    sp(0.499, 0.23, 0.08, 'Royal face', 'Her composed gaze meets the viewer with a long practised sense of dignity.'),
    sp(0.499, 0.386, 0.07, 'Pearl necklace', 'Large pearls lie against the pale skin above the lace.'),
    sp(0.291, 0.72, 0.08, 'Folded fan', 'Both of her hands rest lightly on this small and courtly accessory.'),
], ['Art Institute of Chicago: Marie de’ Medici', 'https://www.artic.edu/artworks/78591'])
A('AIC16485', 'Rinaldo and Armida in Her Garden', 'A sorceress in white and orange gazes into a mirror while a knight lounges at her side in a sunlit garden.\nGiovanni Battista Tiepolo painted four scenes of the crusader Rinaldo and Armida. Here he has forgotten his duty, his shield laid aside, while two comrades spy from behind the wall. A pale pavilion rises behind them.', [
    sp(0.353, 0.517, 0.08, 'Armida’s mirror', 'She and Rinaldo are caught in a private spell of looking.'),
    sp(0.661, 0.366, 0.08, 'Hidden comrades', 'Two soldiers peer over the garden wall, waiting to act.'),
    sp(0.269, 0.183, 0.05, 'Cupid', 'A small winged god of love hovers in the air above the enchanted pair.'),
], ['Art Institute of Chicago: Rinaldo and Armida in Her Garden', 'https://www.artic.edu/artworks/16485'])
A('AIC16584', 'Houses of Parliament, London', 'The towers of Westminster rise as blue shadows from mist above the shimmering Thames.\nClaude Monet watched at sunset from a hospital terrace across the river, close to where J. M. W. Turner had looked. Stone, sky and water melt into one veil of violet, blue and rose. The painter returned to it often.', [
    sp(0.458, 0.326, 0.09, 'Victoria Tower', 'The square tower is the darkest shape in the haze.'),
    sp(0.814, 0.431, 0.07, 'Sunset glow', 'Pink and orange break through the mist behind the spires.'),
    sp(0.671, 0.792, 0.11, 'River reflections', 'Loose broken strokes of colour ripple across the broad surface of the misty river.'),
], ['Art Institute of Chicago: Houses of Parliament, London', 'https://www.artic.edu/artworks/16584'])
A('AIC41211', 'Portrait of Philip IV', "The Spanish king stands in plain hunting dress, a long gun in hand and a mastiff at his feet.\nThis is a period version from the workshop of Diego Velázquez, after the master's own painting. Behind him lie the mountains of Guadarrama, a favourite royal hunting ground. His dog waits beside him.", [
    sp(0.456, 0.188, 0.07, 'Royal face', 'An upturned moustache and calm eyes mark the young monarch.'),
    sp(0.175, 0.835, 0.09, 'Mastiff', 'The big brown dog sits patiently at his side, ready to retrieve the game.'),
    sp(0.491, 0.647, 0.08, 'Fowling gun', 'He holds the long hunting firearm low across his body and quite at ease.'),
], ['Art Institute of Chicago: Portrait of Philip IV', 'https://www.artic.edu/artworks/41211'])
A('AIC193926', 'View of Salève, near Geneva', 'Sheer rocky cliffs step down into a broad brown valley beneath heavy clouds.\nThéodore Rousseau painted this on a three-month stay in the mountains near Switzerland in 1834. The Paris Salon often refused his big canvases, but small panoramic sketches like this found admirers. The whole scene was brushed with great economy.', [
    sp(0.132, 0.532, 0.09, 'Limestone cliffs', 'Steep faces of pale rock rise sharply at the left side of the view.'),
    sp(0.407, 0.482, 0.08, 'Red ridge', 'A warm-toned mountain ridge closes off the middle distance beneath the clouds.'),
    sp(0.671, 0.698, 0.1, 'Valley floor', 'Quick small touches suggest woods, fields and a stream that winds through the lowland.'),
], ['Art Institute of Chicago: View of Salève, near Geneva', 'https://www.artic.edu/artworks/193926'])
A('AIC25832', 'Jean Renoir Sewing', "A child with long golden hair and a pink smock bends intently over a piece of sewing.\nPierre-Auguste Renoir often painted his son Jean, later a famous film director. He loved the boy's silken hair and would not let it be cut until Jean was seven, much to the child's embarrassment.", [
    sp(0.505, 0.177, 0.1, 'Golden hair', 'Warm strokes of orange and yellow frame the small face.'),
    sp(0.429, 0.72, 0.08, 'Sewing hands', 'Small careful fingers pinch the pale cloth with great concentration as the child works.'),
    sp(0.265, 0.323, 0.05, 'Yellow ribbon', 'A bright yellow bow in the hair stands out against the blue background.'),
], ['Art Institute of Chicago: Jean Renoir Sewing', 'https://www.artic.edu/artworks/25832'])
A('AIC21907', 'Saint Francis Kneeling in Meditation', 'A gaunt friar in a grey habit kneels in a cave, hand on chest, before a crucifix and a skull.\nEl Greco painted this subject at least a dozen times. The book speaks of study and the skull of death, inviting the viewer to meditate as the saint does. A sprig of ivy hangs above.', [
    sp(0.614, 0.271, 0.07, 'Ascetic face', 'Hollow cheeks and lowered eyes express an intense and private moment of inward prayer.'),
    sp(0.85, 0.49, 0.08, 'Skull and crucifix', 'These reminders of death and sacrifice hold the whole of his quiet attention.'),
    sp(0.497, 0.856, 0.08, 'Knotted cord', 'The rope belt of his order loops down over the habit.'),
], ['Art Institute of Chicago: Saint Francis Kneeling in Meditation', 'https://www.artic.edu/artworks/21907'])
A('AIC21668', 'Eve', 'A slender Eve stands beneath the fruit tree, lifting an apple while the serpent coils above.\nLucas Cranach the Elder, court painter in Saxony, painted this as a partner to an Adam. Her long, swaying figure follows courtly ideals of beauty rather than the classical measure used by Albrecht Dürer.', [
    sp(0.287, 0.198, 0.05, 'The apple', 'She holds the forbidden fruit up close to her shoulder, ready to taste it.'),
    sp(0.128, 0.115, 0.04, 'Serpent', "The tempter's head hangs from the branch at upper left."),
    sp(0.702, 0.689, 0.07, 'Resting stag', 'A deer with branching antlers lies peacefully behind her in the quiet garden.'),
], ['Art Institute of Chicago: Eve', 'https://www.artic.edu/artworks/21668'])
A('AIC111718', 'Adam', 'Adam stands before a dark thicket, hand to his chest, holding a leafy twig below the laden branches.\nLucas Cranach the Elder made this companion to an Eve while serving the Elector of Saxony. The tall narrow format and smooth, pale body give the first man an elegant, hesitant air.', [
    sp(0.511, 0.157, 0.06, 'Puzzled look', 'His bearded face and parted lips suggest a moment of real doubt.'),
    sp(0.574, 0.23, 0.04, 'Hand on chest', 'The gesture seems to ask whether he should join in.'),
    sp(0.437, 0.523, 0.06, 'Leafy twig', 'A slim leafy branch held in his hand serves as a discreet covering.'),
], ['Art Institute of Chicago: Adam', 'https://www.artic.edu/artworks/111718'])
A('AIC16492', 'Armida Abandoned by Rinaldo', 'A seated woman in blue and red pleads as a young knight hesitates between her and two armoured companions.\nGiovanni Battista Tiepolo shows the climax of the story of Rinaldo and Armida. Persuaded to return to duty, the hero has taken up his shield again but still looks back. A boat waits on the shore.', [
    sp(0.254, 0.563, 0.08, 'Pleading Armida', 'She reaches out in a last attempt to hold him.'),
    sp(0.62, 0.504, 0.08, 'Torn hero', 'Bareheaded, the young knight Rinaldo pauses with his cloak swirling about him.'),
    sp(0.925, 0.563, 0.07, 'Waiting boat', 'Across the water a vessel stands ready to carry him away.'),
], ['Art Institute of Chicago: Armida Abandoned by Rinaldo', 'https://www.artic.edu/artworks/16492'])
A('AIC105600', 'Sarah Dupont', 'An older woman with keen dark eyes looks out from a frilled white cap and a great bow of lace.\nThomas Gainsborough painted his elder sister, who had married a carpenter in their Suffolk home town. His family portraits are smaller and more direct than his famous society figures. Her dark dress sets off the white.', [
    sp(0.446, 0.339, 0.08, 'Keen eyes', 'A level look and firm mouth give her strong presence.'),
    sp(0.433, 0.157, 0.11, 'Lace cap', 'Quick silvery strokes build up the many frills and ribbons of her cap.'),
    sp(0.407, 0.793, 0.09, 'White bow', 'The loose ties are dashed in with a flickering brush.'),
], ['Art Institute of Chicago: Sarah Dupont', 'https://www.artic.edu/artworks/105600'])
A('AIC209969', 'Landscape with Hunters', 'Hunters and hounds race over a shadowed slope above a winding river and blue hills.\nPaul Bril, a Flemish painter who prospered in Rome, joined the dense woods of his homeland to the wide skies and rolling ground of Italian views. This late picture dates from 1619. Small dogs chase across the middle ground.', [
    sp(0.925, 0.739, 0.07, 'Running hunter', 'A man in a tan coat hurries in from the right.'),
    sp(0.549, 0.543, 0.06, 'Horseman', 'A rider on horseback gallops along the crest of the slope toward the quarry.'),
    sp(0.783, 0.226, 0.11, 'Great trees', 'A dark heavy clump of foliage on the right frames the bright open distance.'),
], ['Art Institute of Chicago: Landscape with Hunters', 'https://www.artic.edu/artworks/209969'])
A('AIC181702', 'A View of Vianen with a Herdsman and Cattle by a River', 'A herdsman, cows and sheep stand in golden haze beside a broad river, with a town on the far bank.\nAelbert Cuyp never went to Italy, yet bathed his Dutch scenery in southern light. Early works like this use a warm, narrow range of browns and golds. A sailing boat glides past.', [
    sp(0.063, 0.713, 0.08, 'Herdsman', 'A man with a staff stands silhouetted beside his animals.'),
    sp(0.203, 0.713, 0.08, 'Standing cow', 'The dark shape of the cow rises boldly against the glowing golden sky.'),
    sp(0.651, 0.699, 0.07, 'Town tower', "Vianen's tower breaks the low line of the distant shore."),
], ['Art Institute of Chicago: A View of Vianen with a Herdsman and Cattle by a River', 'https://www.artic.edu/artworks/181702'])
A('AIC59974', 'Saint Jerome in the Wilderness', 'A half-clad old scholar sits under trees, beating his breast, with books, a skull and a drowsy lion.\nThe picture comes from the workshop of Paolo Veronese in Venice, probably a joint effort by members of the family, one painting the landscape and another the saint. Open volumes lie at his feet.', [
    sp(0.651, 0.324, 0.08, 'Penitent saint', 'Jerome lifts his eyes and presses a stone toward his chest.'),
    sp(0.773, 0.892, 0.08, 'Resting lion', 'His faithful companion from legend dozes quietly at his feet beside the books.'),
    sp(0.285, 0.865, 0.08, 'Open books', 'The pages spread on the ground recall his long work translating the Bible.'),
], ['Art Institute of Chicago: Saint Jerome in the Wilderness', 'https://www.artic.edu/artworks/59974'])
A('AIC222002', 'A Woman at the Élysée Montmartre', 'A woman in sharp profile, wearing a flowered hat, teal jacket and patterned red dress, strolls past a stone urn.\nLouis Anquetin painted her in the garden of a Paris dance hall in 1888. Flat colour and firm outlines suit a mysterious figure, unescorted, which was unusual then. Other visitors drift past behind her.', [
    sp(0.477, 0.271, 0.08, 'Profile', 'Her crisp silhouette and painted red lips stand out clearly against the background.'),
    sp(0.517, 0.104, 0.11, 'Extravagant hat', 'Blossoms and straw make a showy crown, more theatre than fashion.'),
    sp(0.265, 0.835, 0.07, 'Yellow glove', 'A bright yellow gloved hand accents the busy pattern of her red skirt.'),
], ['Art Institute of Chicago: A Woman at the Élysée Montmartre', 'https://www.artic.edu/artworks/222002'])
A('AIC186425', 'Afternoon Tea', 'An old couple sit stiffly behind a round table of white china, with a tabby cat watching from the sill.\nJean-François Raffaëlli turned from costume pictures to the working people of the Paris suburbs. Chalky greys and dark outlines give this pair a plain dignity. Potted flowers stand on the window ledge behind them.', [
    sp(0.581, 0.111, 0.07, 'Watchful cat', 'The cat sits upright between them like a third host.'),
    sp(0.398, 0.678, 0.09, 'White teapot', 'The thickly painted white porcelain gleams brightly on the blue-grey table.'),
    sp(0.782, 0.224, 0.07, 'Lace bonnet', 'Her frilled cap and bow frame a lined, patient face.'),
], ['Art Institute of Chicago: Afternoon Tea', 'https://www.artic.edu/artworks/186425'])
A('AIC94241', 'The Red Room, Étretat', 'A woman dozes in an armchair while a child in pink plays on the patterned carpet of a vivid red room.\nFélix Vallotton based this on a family photograph. Bold blocks of flat colour give it the clarity of his woodcuts, and turn a quiet household moment into something tense and striking.', [
    sp(0.336, 0.305, 0.07, 'Drowsing mother', 'Her head tips gently as she rests with folded hands.'),
    sp(0.386, 0.874, 0.09, 'Child in pink', 'Bent over scraps on the floor, the little one plays alone.'),
    sp(0.885, 0.368, 0.07, 'Candlestick', 'A single white candle stands upright on top of the dark heating stove.'),
], ['Art Institute of Chicago: The Red Room, Étretat', 'https://www.artic.edu/artworks/94241'])
A('AIC16617', 'Chrysanthemums', 'A great bunch of yellow, white and blue blooms bursts from a vase on a patterned cloth.\nPierre-Auguste Renoir said that painting flowers let his mind rest, since he could try out colours without fear of spoiling a portrait. The quick, free strokes show that ease. The background is brushed in warm reds.', [
    sp(0.569, 0.196, 0.09, 'Golden blooms', 'Spiky petals flare outward in warm shades of bright yellow and orange.'),
    sp(0.468, 0.77, 0.09, 'Glass vase', 'The vessel is barely stated beneath the mass of flowers.'),
    sp(0.203, 0.905, 0.09, 'Patterned cloth', 'The blue and green motifs on the fabric echo the colours of the flowers above.'),
], ['Art Institute of Chicago: Chrysanthemums', 'https://www.artic.edu/artworks/16617'])
A('AIC80604', 'Portrait after a Costume Ball', 'A woman in a pink hat and long fur boa twists on her chair, lifting a gloved hand as she chatters.\nEdgar Degas painted Madame Dietz-Monnin as if just back from a fancy dress party. Scraped, chalky paint and daring angles make the portrait feel caught on the spot. Mirrors behind multiply the figures.', [
    sp(0.608, 0.261, 0.08, 'Animated face', 'Half-closed eyes and a broad smile suggest that she is deep in lively talk.'),
    sp(0.513, 0.543, 0.08, 'Fur boa', 'The dark trailing wrap swings diagonally down the pale dress.'),
    sp(0.799, 0.292, 0.06, 'Raised glove', 'Her lifted gloved hand adds a strong sense of movement to the pose.'),
], ['Art Institute of Chicago: Portrait after a Costume Ball', 'https://www.artic.edu/artworks/80604'])
A('AIC14586', 'The Poet’s Garden', 'Thick grass, rounded shrubs and a weeping tree crowd a park under a strange yellow-green sky.\nVincent van Gogh painted the public garden near his house in Arles in 1888. He imagined it as a place for poets, building the foliage from dense, rhythmic strokes. He made several views of this corner of Arles.', [
    sp(0.793, 0.465, 0.1, 'Weeping tree', 'Long drooping branches hang like a curtain at the right.'),
    sp(0.132, 0.568, 0.08, 'Round bush', 'A dark domed shrub at the left is knit together from curling marks.'),
    sp(0.529, 0.735, 0.13, 'Flecked lawn', 'Upright strokes and tiny pale blooms make the thick grass of the meadow bristle.'),
], ['Art Institute of Chicago: The Poet’s Garden', 'https://www.artic.edu/artworks/14586'])
A('AIC25825', 'Woman at the Piano', 'A woman in a pale, filmy gown plays at a dark upright piano lit by candles.\nPierre-Auguste Renoir painted this around 1876, when making music at home was a favourite subject. The blue-white dress flows like light against the shadowy room and black instrument. Her hands rest lightly on the keys.', [
    sp(0.416, 0.198, 0.07, 'Absorbed player', 'Her lowered face shows that she is giving complete attention to the music.'),
    sp(0.688, 0.209, 0.07, 'Sheet music', 'The open pages of the score catch the light above the piano keys.'),
    sp(0.468, 0.73, 0.13, 'Flowing gown', 'Loose ruffles of blue and white spill to the floor.'),
], ['Art Institute of Chicago: Woman at the Piano', 'https://www.artic.edu/artworks/25825'])
A('AIC8980', 'Landscape with Two Poplars', 'Fields, houses, hills and two tall trees become bold patches of red, blue, green and yellow.\nVasily Kandinsky painted this in 1912, near the point where his Bavarian views turned toward pure abstraction. Roads and roofs can still be read, but colour now leads. Black lines help to hold the bright shapes apart.', [
    sp(0.427, 0.219, 0.09, 'Twin poplars', 'Two upright forms tower over the rest of the scene.'),
    sp(0.224, 0.645, 0.11, 'Yellow road', 'A bright yellow path cuts diagonally through the patchwork of strongly coloured fields.'),
    sp(0.864, 0.232, 0.07, 'Blue house', 'A tall block with a red roof stands at the right.'),
], ['Art Institute of Chicago: Landscape with Two Poplars', 'https://www.artic.edu/artworks/8980'])
A('AIC152437', 'Fisherman’s Cottage', 'Black pine trunks stand like bars against a deep blue night, with one small white house near the water.\nHarald Sohlberg, a Norwegian painter, was drawn to the hush of northern summer nights. The lone lit gable in so much darkness gives the view a mood of solitude. Only a faint band of light marks the far horizon.', [
    sp(0.828, 0.751, 0.07, 'White cottage', 'The small pale house is the one warm sign of life.'),
    sp(0.36, 0.209, 0.15, 'Pine screen', 'Thin bare trunks and dense dark needles veil the whole of the foreground.'),
    sp(0.48, 0.647, 0.09, 'Still water', 'A calm dark band of sea stretches out to meet the far shore.'),
], ['Art Institute of Chicago: Fisherman’s Cottage', 'https://www.artic.edu/artworks/152437'])
A('AIC81557', 'Seascape', 'Foaming waves roll in beneath a sky heaped with blue and violet cloud.\nPierre-Auguste Renoir painted the sea on the Normandy coast in 1879. With no boats or people, the picture is all motion, built from swift strokes of white, green and mauve. The horizon sits low beneath the weather.', [
    sp(0.386, 0.516, 0.11, 'Breaking surf', 'Thick dabs of white paint mimic the spray and froth of a breaking wave.'),
    sp(0.712, 0.49, 0.08, 'Green swell', 'A darker ridge of green water gathers itself behind the line of foam.'),
    sp(0.447, 0.206, 0.14, 'Storm clouds', 'Soft and heavy masses of blue press down toward the line of the horizon.'),
], ['Art Institute of Chicago: Seascape', 'https://www.artic.edu/artworks/81557'])
A('AIC95654', 'Near the Lake', 'A man and a girl in a straw hat look from a vine-covered terrace over a bright curving lake.\nPierre-Auguste Renoir painted this riverside idyll around 1880. Leaves, water and figures are woven from the same flickering touches, so that people seem part of the summer itself. A railing separates them from the lake.', [
    sp(0.102, 0.389, 0.09, 'Man in a hat', 'Seen in profile at the left, he gazes out quietly toward the water.'),
    sp(0.6, 0.559, 0.09, 'Straw hat', 'The girl turns her back and rests at the railing.'),
    sp(0.671, 0.34, 0.11, 'Distant water', 'A pale bend of the lake shimmers in the distance beyond the hanging leaves.'),
], ['Art Institute of Chicago: Near the Lake', 'https://www.artic.edu/artworks/95654'])
A('AIC9148', 'Ballet Dancers', "A line of dancers in white tutus sweeps diagonally across a stage lit in pale green and grey.\nHenri de Toulouse-Lautrec painted this around 1886, looking up to Edgar Degas in choosing the ballet. A conductor's hand and baton jut in from the corner, placing us in the orchestra. The stage floor tilts steeply toward us.", [
    sp(0.346, 0.345, 0.08, 'Lead dancer', 'Arms outstretched, she balances at the front of the line.'),
    sp(0.835, 0.688, 0.07, 'Conductor’s baton', 'The dark stick and raised hands of the conductor keep time for the dancers.'),
    sp(0.674, 0.146, 0.11, 'Receding row', 'Smaller and smaller figures in white recede toward the upper corner of the stage.'),
], ['Art Institute of Chicago: Ballet Dancers', 'https://www.artic.edu/artworks/9148'])
A('AIC8987', 'Painting with Green Center', 'Sweeping lines and patches of colour whirl around a large green form.\nVasily Kandinsky painted this in 1913, when he believed colour and shape could move the soul as music does. Hints of hills, boats or figures flicker up and then dissolve. Nothing here is meant to be read literally.', [
    sp(0.447, 0.47, 0.12, 'Green centre', 'The broad green shape near the middle holds the whole restless composition together.'),
    sp(0.783, 0.721, 0.09, 'Red wedge', 'A tall pointed field of red pushes in from the right.'),
    sp(0.458, 0.874, 0.08, 'Black strokes', 'Sharp dark lines slash quickly across the lower part of the busy canvas.'),
], ['Art Institute of Chicago: Painting with Green Center', 'https://www.artic.edu/artworks/8987'])
A('AIC14650', 'Alfred Sisley', "A bearded man leans on the back of a bamboo chair, cheek resting on his hand, lost in thought.\nPierre-Auguste Renoir painted his friend and fellow Impressionist Alfred Sisley in 1876. Deep blues and greens, laid on in small strokes, suit the sitter's quiet, reflective air. His gaze drifts downward and away from us.", [
    sp(0.475, 0.271, 0.09, 'Pensive face', 'His downcast eyes drift away from the viewer, as if absorbed in private thought.'),
    sp(0.588, 0.428, 0.06, 'Propping hand', 'His head rests against his fingers in a relaxed pose.'),
    sp(0.55, 0.793, 0.1, 'Bamboo chair', 'Turned around so he can lean on it, its yellow rails bar the foreground.'),
], ['Art Institute of Chicago: Alfred Sisley', 'https://www.artic.edu/artworks/14650'])
A('AIC663', 'Alice', 'A smiling girl in a white dress steps forward from darkness, swinging a long pink ribbon.\nWilliam Merritt Chase painted his daughter Alice in 1892. The bare dark backdrop recalls the Spanish masters he admired, while her skipping pose gives the portrait fresh movement. She seems about to skip out of the frame.', [
    sp(0.54, 0.136, 0.07, 'Bright smile', 'Her tilted head and cheerful grin seem to greet whoever is looking at her.'),
    sp(0.27, 0.334, 0.08, 'Pink ribbon', 'The long pink band loops loosely between her two outstretched hands as she moves.'),
    sp(0.45, 0.584, 0.12, 'White frock', 'The pleated white fabric glows brightly against the deep brown of the bare ground.'),
], ['Art Institute of Chicago: Alice', 'https://www.artic.edu/artworks/663'])
A('AIC111656', 'Pardon in Brittany', 'A sea of white caps and candle flames fills the foreground beneath a rose evening sky.\nGaston La Touche shows a pardon, the Breton pilgrimage where villagers gather to seek forgiveness. A rider on a pale horse rises in silhouette above the soft, blurred crowd. Most faces are turned away from us.', [
    sp(0.305, 0.248, 0.09, 'Silhouetted rider', 'The dark figure on horseback towers above the heads of the gathered pilgrims.'),
    sp(0.407, 0.743, 0.11, 'White headdresses', 'The traditional Breton caps of the women merge into a rolling, pale mass.'),
    sp(0.214, 0.653, 0.06, 'Candle flames', 'Small points of golden light flicker here and there among the crowded heads.'),
], ['Art Institute of Chicago: Pardon in Brittany', 'https://www.artic.edu/artworks/111656'])
A('AIC889', 'Barks Fleeing Before the Storm', 'Small sailing boats scud across a dark green sea as towering clouds gather overhead.\nJules Dupré, linked with the Barbizon painters of landscape, turned to the Channel coast in later life. Thickly worked sky and water make the weather the true subject. The sea takes up barely a third of it.', [
    sp(0.386, 0.738, 0.08, 'Nearest boat', 'Its filled sail leans as the crew run for shelter.'),
    sp(0.641, 0.738, 0.06, 'Second sail', 'Another small craft follows further out, close to the line of the horizon.'),
    sp(0.549, 0.346, 0.16, 'Gathering clouds', 'Heaped masses of grey and white cloud roll in above the small boats.'),
], ['Art Institute of Chicago: Barks Fleeing Before the Storm', 'https://www.artic.edu/artworks/889'])

# Batch 206: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA149393', 'Plum Blossoms in Moonlight', 'Gnarled plum branches climb from the lower left across a round fan of darkened silk, their pale blossoms glowing against the dusk.\nYan Hui, who worked under the Yuan dynasty, is better known for figures. Here he lets thin new shoots shoot upward from old wood, a favourite image of endurance, since the plum flowers while winter still holds.', [
    sp(0.214, 0.829, 0.07, 'Old trunk', 'Dark, broken strokes give the oldest wood its rough and weathered look.'),
    sp(0.183, 0.7, 0.08, 'Blossoms', 'Clusters of pale flowers stand out softly against the brown evening silk.'),
    sp(0.779, 0.758, 0.05, "Painter's mark", 'Two small characters near the right edge record the hand of the artist.'),
], ['Cleveland Museum of Art: Plum Blossoms in Moonlight', 'https://clevelandart.org/art/1978.49'])
A('CMA143246', 'Preening Bird, from a Desk Album', 'A grey bird bends its head to tidy its spread tail while perched among white flower clusters.\nZhang Ruoai painted this small desk album for close viewing by one person at a time. The quiet, private moment of grooming is set across the fold, with leaves drawn one by one and much of the paper left bare.', [
    sp(0.631, 0.395, 0.08, 'Preening', 'The bird twists round and buries its red beak among its feathers.'),
    sp(0.173, 0.381, 0.09, 'White clusters', 'Tiny blooms hang in dense sprays among the crisp green leaves.'),
    sp(0.525, 0.452, 0.05, 'Folded middle', 'The crease of the album runs straight down through the open composition.'),
], ['Cleveland Museum of Art: Preening Bird, from a Desk Album', 'https://clevelandart.org/art/1967.193.h'])
A('CMA143242', 'Pinks, from a Desk Album', "Pinks in blue, crimson, peach and white open on slim stems that lean in from the right.\nZhang Ruoai painted flowers for a small album meant to rest on a scholar's desk. Each fringed petal is shaded from its centre outward, and a faint wash of blue dots around the leaves adds a cool shimmer to the warm paper.", [
    sp(0.22, 0.406, 0.06, 'Blue pink', 'A pale blue flower with a dark eye sits out on the left.'),
    sp(0.655, 0.454, 0.07, 'Crimson bloom', 'The deepest red on the page draws the eye to the right half.'),
    sp(0.742, 0.213, 0.07, 'Open flower', 'Its ragged white and rose petals spread fully toward the viewer above.'),
], ['Cleveland Museum of Art: Pinks, from a Desk Album', 'https://clevelandart.org/art/1967.193.d'])
A('CMA173676', 'A Palace', 'Tiled roofs with upturned corners crowd a walled courtyard on this small round fan.\nAn unknown artist of the Yuan dynasty followed the tradition of ruled line painting, in which beams, railings and paving are set down with great exactness. Tiny figures move through the halls and give the grand architecture its scale.', [
    sp(0.748, 0.329, 0.1, 'Great hall', 'Stacked roofs sweep upward in the tallest building of the compound.'),
    sp(0.356, 0.691, 0.09, 'Courtyard', 'A few small people cross the open ground between the long galleries.'),
    sp(0.244, 0.45, 0.08, 'Long gallery', 'Red framed bays run in a row beneath a single low roof.'),
], ['Cleveland Museum of Art: A Palace', 'https://clevelandart.org/art/1915.704'])
A('CMA148084', 'Two Men under an Umbrella', 'Two figures hurry along together beneath one black umbrella, drawn in a handful of quick strokes.\nZeng Yandong filled a miniature album with such sketches in 1822. His loose, witty brush turns bare legs, bent backs and a tilted shade into a lively scene, while the inscription on the facing page adds a voice to the picture.', [
    sp(0.539, 0.189, 0.09, 'Umbrella', 'Dark radiating strokes form the ribs of the shade held overhead.'),
    sp(0.59, 0.516, 0.09, 'Huddled pair', 'One man presses close behind the other as they step along.'),
    sp(0.112, 0.478, 0.09, 'Inscription', 'Bold lines of writing fill the left page beside the figures.'),
], ['Cleveland Museum of Art: Two Men under an Umbrella', 'https://clevelandart.org/art/1975.11.h'])
A('CMA94612', 'Ducks under Reeds', 'A pair of mandarin ducks rests on a bank beneath tall, drooping reeds.\nPainted in the Ming dynasty, the picture shows the drake and his mate with their quite different markings. These birds were long taken as a sign of faithful marriage, which made such a subject a fitting wish for a couple.', [
    sp(0.371, 0.637, 0.05, 'Drake', 'His dark glossy head and white flank mark out the male bird.'),
    sp(0.603, 0.741, 0.07, 'Mate', 'The female settles beside him in plainer streaks of brown feathers.'),
    sp(0.758, 0.282, 0.11, 'Reeds', 'Long slender leaves arch over the birds from the right side.'),
], ['Cleveland Museum of Art: Ducks under Reeds', 'https://clevelandart.org/art/1915.117'])
A('CMA108532', 'Buddha in the Preaching Attitude', 'A seated Buddha in pale robes holds both hands before the chest in a gesture of teaching.\nThis fragment of a wall painting, dating from between the Tang and Song dynasties, keeps its green haloes and broken edges. The gaps in the surface show the clay ground beneath and the long life of the image before it left the wall.', [
    sp(0.476, 0.306, 0.07, 'Face', 'Calm lowered eyes look out from within the round green haloes.'),
    sp(0.447, 0.441, 0.06, 'Teaching hands', 'The fingers meet at the chest to signal the act of preaching.'),
    sp(0.635, 0.699, 0.08, 'Robe and seat', 'Loose folds spill over the crossed legs onto a worn red base.'),
], ['Cleveland Museum of Art: Buddha in the Preaching Attitude', 'https://clevelandart.org/art/1926.238'])
A('CMA150944', 'Portrait of an Official', 'A bearded official sits squarely facing the viewer, wrapped in a wide crimson robe and a black winged cap.\nSuch formal likenesses, made in the manner of Ming portraiture, were often kept for family rites. The face is modelled with care, while the robe spreads into a broad, nearly flat shape that speaks of rank.', [
    sp(0.489, 0.151, 0.08, 'Face and cap', 'A full dark beard and keen eyes sit beneath the stiff black hat.'),
    sp(0.472, 0.396, 0.09, 'Rank badge', 'Swirling waves and colour on the chest square signal his official standing.'),
    sp(0.313, 0.897, 0.08, 'Boots', 'Two white soled boots peep out below the hem on a patterned carpet.'),
], ['Cleveland Museum of Art: Portrait of an Official', 'https://clevelandart.org/art/1982.35'])
A('CMA98870', 'Heavenly King Virudhaka', 'A blue faced guardian in ornate armour brandishes a staff amid swirling ribbons and attendant demons.\nVirudhaka guards the south as one of four heavenly kings placed at temple entrances or hung around altars. The dense colour and crowded movement of this Ming painting were meant to look fierce enough to frighten away harm.', [
    sp(0.395, 0.449, 0.07, 'Fierce face', "Staring eyes and a deep blue complexion show the king's fearsome power."),
    sp(0.699, 0.177, 0.1, 'Flying scarf', 'A long blue ribbon snaps across the sky above the guardian.'),
    sp(0.851, 0.626, 0.09, 'Attendants', 'Small demon helpers crowd close along the right hand edge of the painting.'),
], ['Cleveland Museum of Art: Heavenly King Virudhaka', 'https://clevelandart.org/art/1918.544'])
A('CMA151006', 'Bamboo and Rock', 'Stems of bamboo rise beside a tall narrow rock, brushed in shades of black ink.\nZheng Xie was one of the most admired individualists of Yangzhou, famous for bamboo, orchids and rocks. In this work of 1765 the sharp leaves and the lines of his poem share the same energy, so that writing and painting read together.', [
    sp(0.283, 0.48, 0.09, 'Rock', 'A few dry strokes raise a slender stone beside the bamboo.'),
    sp(0.66, 0.219, 0.09, 'Leaves', 'Dark pointed leaves cross one another in quick, confident touches of ink.'),
    sp(0.86, 0.699, 0.09, 'Poem', "Columns of the artist's distinctive script stand along the right side."),
], ['Cleveland Museum of Art: Bamboo and Rock', 'https://clevelandart.org/art/1982.54'])
A('CMA143248', 'Bird with Plum Blossoms', 'A bright bird with a long tail rests on a flowering branch that zigzags across two album pages.\nZhang Ruoai served at the Qing court, where refined studies of birds and blossoms were much prized. The turquoise head and golden breast stand out vividly against the plain ground and the soft pink flowers.', [
    sp(0.433, 0.255, 0.07, 'Bright bird', 'Blue, green and yellow plumage makes it the focus of the leaf.'),
    sp(0.452, 0.567, 0.05, 'Trailing tail', 'Two fine feathers hang far below the perch toward the foot.'),
    sp(0.834, 0.397, 0.09, 'Plum flowers', 'Rounded pink blossoms thicken toward the right hand end of the branch.'),
], ['Cleveland Museum of Art: Bird with Plum Blossoms', 'https://clevelandart.org/art/1967.193.j'])
A('CMA149624', 'Scholar with Staff and Brush', 'A bearded scholar pauses beneath a hanging pine, a staff in hand, beside a wall of rock.\nChen Hongshou made this leaf for a double album of paintings after earlier masters. His fine, even line and the slightly strange shapes of stone and figure give the old style a flavour that is unmistakably his own.', [
    sp(0.481, 0.461, 0.06, 'Scholar', 'His long beard and soft cap frame a thoughtful sideways glance.'),
    sp(0.746, 0.25, 0.11, 'Pine boughs', 'Fans of dark needles droop from the twisted trunk overhead.'),
    sp(0.168, 0.48, 0.09, 'Rock wall', 'Folded stone rises on the left in pale, carefully outlined layers.'),
], ['Cleveland Museum of Art: Scholar with Staff and Brush', 'https://clevelandart.org/art/1979.27.2.19'])
A('CMA142579', 'Reminiscences of the Qinhuai River', 'A huge bare ridge towers over a tiny boat drifting at its foot.\nShitao probably painted this album leaf around 1695 for a friend who had explored the Qinhuai River near Nanjing with him. The boatman gazes up in wonder, and the crowded inscription turns the view into a memory shared.', [
    sp(0.570, 0.872, 0.05, 'Boatman', 'A tiny figure stands in the skiff and looks up at the cliff.'),
    sp(0.502, 0.376, 0.11, 'Ridge', 'Rows of small trees run along the crest of the swelling mountain.'),
    sp(0.362, 0.146, 0.1, 'Inscription', "The painter's own lines fill the upper part of the leaf."),
], ['Cleveland Museum of Art: Reminiscences of the Qinhuai River', 'https://clevelandart.org/art/1966.31.8'])
A('CMA144686', 'Returning Birds and Old Cypress', 'Magpies flutter home to an old cypress on a round fan of silk darkened by age.\nThis Southern Song work sets a few small birds against broad empty space, a taste typical of the court painting of that time. One bird is still in flight while the others have settled, giving the sense of evening drawing on.', [
    sp(0.254, 0.258, 0.07, 'Flying bird', 'With wings raised it hovers as it comes in from the left.'),
    sp(0.631, 0.618, 0.07, 'Perched bird', 'Its long tail hangs down from a jutting stump near the edge.'),
    sp(0.834, 0.382, 0.09, 'Old cypress', 'Twisted wood and dense foliage climb the right side of the fan.'),
], ['Cleveland Museum of Art: Returning Birds and Old Cypress', 'https://clevelandart.org/art/1969.305'])
A('CMA149622', 'Chrysanthemum', 'A few chrysanthemum heads with many narrow petals bloom above deep green leaves.\nChen Hongshou painted this leaf for an album after ancient masters and notes a debt to Northern Song artists. The flower recalls the poet Tao Yuanming, who left official life to tend his garden, and so stands for quiet independence.', [
    sp(0.387, 0.397, 0.07, 'Upper bloom', 'Fine pale petals curl inward to form a full round head.'),
    sp(0.244, 0.689, 0.09, 'Leaves', 'Flat green leaves are edged and veined with patient, even lines.'),
    sp(0.173, 0.25, 0.07, 'Inscription', 'A single column of small writing names the model followed here.'),
], ['Cleveland Museum of Art: Chrysanthemum', 'https://clevelandart.org/art/1979.27.2.17'])
A('CMA173634', 'Dog Watching', 'A white dog sits among bamboo and willow leaves, gazing off to the left.\nOn this round fan from the Song dynasty, the pale animal is almost the only light form in a dense weave of foliage. Its upright back and turned head suggest that something out of sight has caught its full attention.', [
    sp(0.648, 0.709, 0.07, 'Dog', 'Seated on its haunches, it lifts its long muzzle and watches.'),
    sp(0.47, 0.271, 0.11, 'Willow', 'Hanging sprays of small leaves form a curtain behind the clearing.'),
    sp(0.157, 0.845, 0.07, 'Stone', 'A rounded blue rock anchors the lower left of the scene.'),
], ['Cleveland Museum of Art: Dog Watching', 'https://clevelandart.org/art/1915.700'])
A('CMA155642', 'Taima Mandala', 'Palaces, terraces and a lotus pond surround a central Buddha in a vast vision of paradise.\nThis Kamakura painting copies a woven picture of the eighth century kept at the temple of Taimadera. It shows the Pure Land of Amida, and the framing rows of small scenes guide the faithful through teachings on how to reach it.', [
    sp(0.497, 0.438, 0.05, 'Central Buddha', 'The largest seated figure presides over the whole assembly of blessed beings.'),
    sp(0.497, 0.783, 0.08, 'Lotus pond', 'Boats and bridges cross the water where souls are reborn.'),
    sp(0.075, 0.543, 0.07, 'Side scenes', 'Small square pictures run down the border like pages of a story.'),
], ['Cleveland Museum of Art: Taima Mandala', 'https://clevelandart.org/art/1990.82'])
A('CMA152455', 'Figure of a Woman', 'A woman in a pale blue kimono turns slightly as she lifts her skirts to walk.\nHakuin Ekaku was a Zen monk whose brush paintings were used to teach. Here he adopts the popular image of a fashionable beauty and fills the space above with flowing text, so that the elegant figure carries a serious lesson too.', [
    sp(0.47, 0.209, 0.07, 'Face and hair', 'A glossy coiled coiffure frames a serene face turned to the side.'),
    sp(0.448, 0.553, 0.07, 'Gathered robe', 'One hand holds up the long fabric so that red lining shows.'),
    sp(0.313, 0.146, 0.09, 'Writing', 'Lines of cursive script hang like a curtain over the top.'),
], ['Cleveland Museum of Art: Figure of a Woman', 'https://clevelandart.org/art/1985.281'])
A('CMA152457', 'Scene from a Noh Play', 'Two women carry buckets on poles over their shoulders beside a pine covered hut and breaking waves.\nThe painting evokes a Noh drama about brine gatherers on the shore. Their richly patterned robes are far grander than working dress would be, as befits the costumes of the stage. The curling surf sets the scene.', [
    sp(0.309, 0.537, 0.07, 'First bearer', 'She looks across at her companion while steadying the pole.'),
    sp(0.925, 0.689, 0.07, 'Buckets', 'Gold pails swing from cords at either end of the yoke.'),
    sp(0.221, 0.368, 0.09, 'Pine', 'Snowy green clusters spread over the roof at the left.'),
], ['Cleveland Museum of Art: Scene from a Noh Play', 'https://clevelandart.org/art/1985.283'])
A('CMA160050', 'The Poet Sosei', 'A shaven headed priest in white robes sits beneath columns of flowing calligraphy.\nShokado Shojo, a monk famous for his writing, painted this portrait of Sosei, one of the celebrated poets of early Japan. The poem above and the figure below are made to be enjoyed as one, on a warm brown ground.', [
    sp(0.533, 0.511, 0.06, 'Priest', 'His lined face tilts gently, as if searching for a word.'),
    sp(0.483, 0.762, 0.1, 'White robes', 'Broad folds spread around him in a solid, simple triangle.'),
    sp(0.439, 0.271, 0.11, 'Poem', 'Ink characters of varied size drift down the upper half.'),
], ['Cleveland Museum of Art: The Poet Sosei', 'https://clevelandart.org/art/1997.307'])
A('CMA160679', 'Monkeys in a Cherry Tree', 'Two monkeys swing and cling among the thin branches of a flowering cherry.\nMori Sosen of Osaka was renowned above all for monkeys, which he studied closely. He builds their soft fur with feathery touches that contrast with the dry, firm strokes of the trunk and with the tiny open blossoms.', [
    sp(0.503, 0.323, 0.07, 'Hanging monkey', 'It grips the arching branch above with one long arm.'),
    sp(0.895, 0.689, 0.1, 'Trunk', 'A dark leaning trunk rises from the lower right corner.'),
    sp(0.273, 0.49, 0.07, 'Blossom', 'Small pale flowers dot the bare twigs on the left.'),
], ['Cleveland Museum of Art: Monkeys in a Cherry Tree', 'https://clevelandart.org/art/1998.425.1'])
A('CMA147929', 'Crow on a Pomegranate', 'A black bird with half open wings pecks at a split pomegranate.\nThis ink painting of the Muromachi period relies on tone alone, with deep black for the plumage and pale washes for the fruit. The empty ground around them focuses attention on the single instant of feeding. A thorny twig enters from the left.', [
    sp(0.621, 0.413, 0.06, 'Head and beak', 'The bird bends forward to pick seeds from the burst skin.'),
    sp(0.615, 0.689, 0.1, 'Fruit', 'Softly washed spheres hang heavily below the busy feeding bird.'),
    sp(0.112, 0.835, 0.07, 'Seal', 'A square red seal is the only colour in the composition.'),
], ['Cleveland Museum of Art: Crow on a Pomegranate', 'https://clevelandart.org/art/1974.30'])
A('CMA152430', 'Playing the Hand Game', 'A lively party kneels on the mats of a room opening onto a garden veranda.\nHasegawa Yasumasa shows three players throwing hand signs, in a game where each gesture beats another. Such games were a fashion of the eighteenth century, and the drinking vessels and musical instrument suggest a relaxed evening of entertainment.', [
    sp(0.508, 0.64, 0.09, 'Players', 'Raised hands meet in the middle of the group as they play.'),
    sp(0.783, 0.455, 0.07, 'Musician', 'A figure in red holds an instrument behind the others.'),
    sp(0.193, 0.284, 0.08, 'Garden', 'A stone basin and autumn plants stand beyond the veranda.'),
], ['Cleveland Museum of Art: Playing the Hand Game', 'https://clevelandart.org/art/1985.258'])
A('CMA97455', 'Sleeping Poet', 'An elderly scholar dozes at a low red table, chin propped on one hand, a book open before them.\nThe artist of this Edo period work dresses the figure in Chinese style and places them by a painted screen. The nodding head makes a gentle joke of the lofty life of study.', [
    sp(0.338, 0.438, 0.07, 'Drowsy head', 'Closed eyes and a resting hand show that sleep has won.'),
    sp(0.507, 0.563, 0.07, 'Open book', 'The pages lie forgotten on the lacquered tabletop before the sleeper.'),
    sp(0.22, 0.209, 0.09, 'Screen painting', 'A mountain waterfall appears as a picture within the picture.'),
], ['Cleveland Museum of Art: Sleeping Poet', 'https://clevelandart.org/art/1917.103'])
A('CMA159738', 'Pheasant', 'A pheasant stands on a rock and calls with open beak among small blue flowers.\nOgata Korin was a leading painter and designer of the Rinpa tradition. He sets the long curve of the neck and tail against bare paper, turning a study from nature into a bold and elegant pattern.', [
    sp(0.249, 0.323, 0.07, 'Red face', 'A scarlet patch circles the eye above the calling beak.'),
    sp(0.757, 0.835, 0.09, 'Long tail', 'Barred feathers stretch far across the rock toward the right.'),
    sp(0.118, 0.835, 0.07, 'Brushed characters', 'Brushed characters and a red seal sit beside the stone.'),
], ['Cleveland Museum of Art: Pheasant', 'https://clevelandart.org/art/1997.110'])
A('CMA707619', 'Performing Beneath the Flowers', 'Under a flowering cherry, a young performer and a shaven headed companion play music together.\nTamura Suio, active around 1700, captures the pleasures of blossom viewing season, when people gathered outdoors with song and play. The large plain background lets the patterned robe and the white flowers stand out crisply.', [
    sp(0.344, 0.584, 0.07, 'Shamisen player', 'A figure in a flowered robe tunes the long necked lute.'),
    sp(0.749, 0.771, 0.08, 'Listener', 'The kneeling companion leans in with another instrument in hand.'),
    sp(0.653, 0.094, 0.09, 'Cherry blossom', 'White flower heads spread like lace across the top edge.'),
], ['Cleveland Museum of Art: Performing Beneath the Flowers', 'https://clevelandart.org/art/2026.44'])
A('CMA160051', 'The Poet Ono no Komachi', 'A woman in many layered court robes bows their head beneath columns of calligraphy.\nShokado Shojo portrays Ono no Komachi, the most famous woman among the classical poets, known for both talent and beauty. Long black hair and overlapping colours cascade across the lower sheet while the poem drifts above.', [
    sp(0.543, 0.602, 0.06, 'Lowered face', 'The poet looks down, lost in thought, framed by black hair.'),
    sp(0.38, 0.741, 0.1, 'Layered robes', 'Bands of red, green and white form a sweeping heap of silk.'),
    sp(0.527, 0.25, 0.11, 'Poem', 'Flowing script speaks of blossoms whose colour has slowly faded.'),
], ['Cleveland Museum of Art: The Poet Ono no Komachi', 'https://clevelandart.org/art/1997.308'])
A('CMA156789', 'Summer Flowers', 'Irises, pinks and tall grasses crowd the foot of a hanging scroll, leaving the upper silk open.\nKitagawa Sosetsu worked in the decorative line of painting that came to be known as Rinpa. Flat bright blooms and soft pooled colour in the leaves give a garden in high summer an airy rhythm.', [
    sp(0.22, 0.783, 0.07, 'White irises', 'Broad pale petals gleam in the lower left among darker leaves.'),
    sp(0.366, 0.271, 0.08, 'Orchid spray', 'Small red flowers rise on fine stems above the grasses.'),
    sp(0.585, 0.689, 0.09, 'Pinks', 'A dense patch of red and white heads fills the centre.'),
], ['Cleveland Museum of Art: Summer Flowers', 'https://clevelandart.org/art/1992.383'])
A('CMA148831', 'Wisdom King Daiitoku Myoo', 'A dark blue deity stands on a green ox that wades through curling waves, ringed by red flames.\nDaiitoku is one of the wisdom kings of Esoteric Buddhism, fierce protectors who guard the directions around the central Buddha. The many arms, weapons and fire show a power turned against obstacles to awakening.', [
    sp(0.569, 0.323, 0.09, 'Many heads', 'Stacked blue faces glare out in several directions at once.'),
    sp(0.404, 0.814, 0.09, 'Ox', 'The great beast carries the deity across the foaming water.'),
    sp(0.55, 0.125, 0.09, 'Flames', 'Tongues of pink and red fire stream up behind the figure.'),
], ['Cleveland Museum of Art: Wisdom King Daiitoku Myoo', 'https://clevelandart.org/art/1976.72'])
A('CMA111511', 'Seated Official', "A court official in voluminous black robes leans on a low table set with books.\nThe unknown painter reduces the body to broad angular shapes of solid ink, so that the small, carefully drawn face becomes the clear centre of attention. The tall black cap marks the sitter's standing at court.", [
    sp(0.530, 0.419, 0.06, 'Face', 'A thin moustache and thoughtful gaze rest upon a curled hand.'),
    sp(0.54, 0.699, 0.08, 'Books on the table', 'Open volumes are laid out neatly across the narrow desk.'),
    sp(0.756, 0.647, 0.09, 'Black robe', 'The wide sleeve spreads in one bold, flat mass of dark.'),
], ['Cleveland Museum of Art: Seated Official', 'https://clevelandart.org/art/1929.991'])
A('CMA145422', 'Puppies, Sparrows and Chrysanthemums', 'Sparrows flit about a bamboo frame of chrysanthemums while puppies curl up below.\nNagasawa Rosetsu painted these panels as sliding doors, and round traces of the old door pulls can still be seen. His quick, playful brush and the open space above give the little animals plenty of life. The mood is warm and gentle.', [
    sp(0.375, 0.447, 0.07, 'Sparrows', 'Small brown birds perch and tumble along the flowering support.'),
    sp(0.781, 0.866, 0.08, 'Puppies', 'Black and white bodies huddle together near the lower right.'),
    sp(0.362, 0.668, 0.09, 'Chrysanthemums', 'Pale blooms spill over the canes in thick, soft drifts.'),
], ['Cleveland Museum of Art: Puppies, Sparrows and Chrysanthemums', 'https://clevelandart.org/art/1970.71.2'])
A('CMA102386', 'The Peacock King Mahamayuri', 'A deity with several arms sits on a lotus carried by a peacock whose tail fans out like a halo.\nKujaku Myoo, the Peacock King, was called upon to ward off poison and disaster, since peacocks were said to eat venomous snakes. This Meiji period painting keeps a much older form of the image.', [
    sp(0.475, 0.355, 0.08, 'Deity', 'A crowned, gentle figure sits upright against a red halo.'),
    sp(0.475, 0.72, 0.07, 'Peacock', 'The bird faces forward with its legs planted on the base.'),
    sp(0.229, 0.23, 0.09, 'Tail feathers', 'Rows of eyed plumes spread behind the whole seated figure.'),
], ['Cleveland Museum of Art: The Peacock King Mahamayuri', 'https://clevelandart.org/art/1921.103'])
A('CMA128459', 'The Beach at Sumiyoshi', 'Three courtiers in tall black caps stroll beside pines and a red shrine roof on a ground of gold.\nTawaraya Sotatsu illustrates an episode from the Tales of Ise, a classic of poems and love stories. The writing above quotes verses on autumn geese and the spring shore, joining text and image in one single luxurious sheet.', [
    sp(0.318, 0.689, 0.1, 'Courtiers', 'Their brocade robes overlap as they walk and talk together.'),
    sp(0.232, 0.082, 0.09, 'Shrine roof', 'Crossed red beams identify the sacred place by the shore.'),
    sp(0.885, 0.271, 0.11, 'Poem', 'Slender characters run down down across the gleaming gold paper.'),
], ['Cleveland Museum of Art: The Beach at Sumiyoshi', 'https://clevelandart.org/art/1951.398'])
A('CMA707624', 'Viewing Cherry Blossoms at Gotenyama', 'Elegant figures and a child gather on a hilltop under blossoming cherry trees, with masted boats on the bay behind.\nUtagawa Toyokuni shows a favourite spring outing in Edo, the city now called Tokyo. The long view over the water sets off the fashionable kimono of the leisurely strolling party.', [
    sp(0.569, 0.586, 0.07, 'Central figure', 'A woman in a rich brown robe pauses with her pipe.'),
    sp(0.248, 0.432, 0.09, 'Boats', 'A forest of masts crowds the harbour below the hill.'),
    sp(0.671, 0.222, 0.09, 'Cherry trees', 'Clouds of pale blossom spread outward from the leaning trunks.'),
], ['Cleveland Museum of Art: Viewing Cherry Blossoms at Gotenyama', 'https://clevelandart.org/art/2026.46'])
A('CMA156133', 'Arhat with a Tiger', 'A shaven headed holy man sits with their back half turned, a tiger lying close beside them.\nArhats were disciples of the Buddha honoured for their wisdom and special powers. This painting of the fourteenth century shows the fierce beast calmed by the sage, under a canopy of leaves. The pose feels still and private.', [
    sp(0.587, 0.464, 0.07, 'Arhat', 'The bare head turns in profile within a faint round halo.'),
    sp(0.796, 0.622, 0.07, 'Tiger', 'The animal rests quietly against the seat of the holy man.'),
    sp(0.581, 0.136, 0.09, 'Foliage', 'Green leaves hang over the top of the darkened silk.'),
], ['Cleveland Museum of Art: Arhat with a Tiger', 'https://clevelandart.org/art/1991.61'])
A('CMA162531', 'Balarama and Krishna', 'Two divine brothers stand arm in arm, one pale and one blue, each a mirror of the other.\nThis watercolour comes from the Kalighat painters of Kolkata, who made quick devotional pictures for pilgrims near the temple of Kali. Broad shaded curves and bright washes give the figures a rounded, lively presence.', [
    sp(0.35, 0.23, 0.07, 'Balarama', 'The pale elder brother carries a plough like weapon at the shoulder.'),
    sp(0.65, 0.23, 0.07, 'Krishna', 'The blue skinned younger brother wears peacock feathers in his crown.'),
    sp(0.5, 0.877, 0.07, 'Lotus seat', 'A deep purple cushion supports their crossed and dancing feet.'),
], ['Cleveland Museum of Art: Balarama and Krishna', 'https://clevelandart.org/art/2003.168'])
A('CMA163103', 'Ganesh', 'The elephant headed god sits enthroned with several arms and a radiant halo, a mouse below.\nGanesh is honoured as the remover of obstacles and invoked at the start of undertakings. Kalighat artists of Kolkata painted with swift, confident strokes and washes so that pictures could be made and sold quickly.', [
    sp(0.489, 0.282, 0.08, 'Elephant head', 'The long trunk curls across the chest beneath a jewelled crown.'),
    sp(0.489, 0.616, 0.1, 'Seated body', 'The red torso and crossed legs rest on a green bordered throne.'),
    sp(0.489, 0.866, 0.07, 'Mouse', 'The small grey vehicle of the god waits beneath the seat.'),
], ['Cleveland Museum of Art: Ganesh', 'https://clevelandart.org/art/2003.98'])
A('CMA163797', 'The Royal Elephant Ramkali', "A great dark elephant trots briskly across a blue ground, guided by a driver on its neck.\nPainted at the Udaipur court of Ari Singh around 1761, this belongs to a series portraying the elephants of the royal stables by name. Swinging bells and bright cloths convey Ramkali's great speed and splendour.", [
    sp(0.381, 0.269, 0.06, 'Mahout', 'The driver sits forward with a goad raised in one hand.'),
    sp(0.676, 0.437, 0.07, 'Head and trunk', 'The eye and curling trunk are drawn with affectionate care.'),
    sp(0.417, 0.494, 0.11, 'Saddle cloths', 'Layers of yellow, green and pink drape the broad back.'),
], ['Cleveland Museum of Art: The Royal Elephant Ramkali', 'https://clevelandart.org/art/2005.202'])
A('CMA136478', "Lovers' Tryst", 'A man steps quickly through the night toward a palace where a woman waits at a window.\nThis Rajasthani painting in the Bundi manner sets the meeting under rolling storm clouds and streaks of rain. The crisp white architecture and flowering garden stand out brightly against the dark sky. The mood is eager and tense.', [
    sp(0.328, 0.407, 0.06, 'Woman at the window', 'From the upper storey she watches for the one approaching.'),
    sp(0.814, 0.772, 0.07, 'Visitor', 'Dressed in orange and pink, he hurries along the terrace.'),
    sp(0.885, 0.146, 0.11, 'Storm clouds', 'Black coiling shapes and fine rain fill the upper right.'),
], ["Cleveland Museum of Art: Lovers' Tryst", 'https://clevelandart.org/art/1960.54'])

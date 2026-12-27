# Batch 210: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET49475', 'Plum Blossoms on a Fan', 'A cloud of white plum blossom spreads across a folding fan against a soft blue ground.\nJin Lan painted this fan in 1886. The twigs fan out with the shape of the paper, so that hundreds of small flowers feel like a snowfall seen through branches. The effect is vivid and direct.', [
    sp(0.529, 0.414, 0.09, 'White flower cloud', 'Countless tiny white flowers crowd the crossing twigs in this painted scene.'),
    sp(0.163, 0.434, 0.08, 'Inscription', 'Columns of fine writing sit at the left of the fan.'),
    sp(0.407, 0.691, 0.06, 'Old branch', 'Darker stems rise from the lower left of the paper.'),
], ['Metropolitan Museum of Art: Plum Blossoms on a Fan', 'https://www.metmuseum.org/art/collection/search/49475'])
A('MET49164', 'Carnations and Amaranth', 'A pale lily like bloom and pink carnations spill across a folding fan with long leaves.\nYun Shouping was famed for flowers painted in soft colour without heavy outlines, a manner much copied in later times. The open paper gives each petal room to breathe. The picture rewards a slow look.', [
    sp(0.346, 0.317, 0.09, 'Great bloom', 'Curling pale petals stand out at the top of the fan.'),
    sp(0.702, 0.613, 0.07, 'Pink carnations', 'Small fringed flowers cluster toward the right on the painted surface.'),
    sp(0.183, 0.549, 0.08, 'Inscription', "The artist's writing and seals sit on the left within the whole picture."),
], ['Metropolitan Museum of Art: Carnations and Amaranth', 'https://www.metmuseum.org/art/collection/search/49164'])
A('MET45258', 'Bamboo in the Four Seasons', 'Tall green bamboo rises across a golden screen, with young shoots and low grasses at its foot.\nThe pair of screens is attributed to Tosa Mitsunobu, head of the court painting workshop. Gold leaf and strong verticals give a room the feeling of a quiet grove through the changing year.', [
    sp(0.822, 0.311, 0.09, 'Great stalks', 'Thick jointed canes rise at the right of the screen.'),
    sp(0.144, 0.798, 0.08, 'Young shoots', 'Pointed new shoots push up near the left edge in this painted scene.'),
    sp(0.425, 0.473, 0.09, 'Bamboo foliage', 'Dark green sprays spread across the warm gold ground on the painted surface.'),
], ['Metropolitan Museum of Art: Bamboo in the Four Seasons', 'https://www.metmuseum.org/art/collection/search/45258'])
A('MET44673', 'The Four Accomplishments', 'Twisted pines lean over rocks and water, with small figures gathered among them on a golden screen.\nKano Motonobu shows the refined pastimes of a scholar, music, the board game, calligraphy and painting. The subject was taken from China and suited the reception rooms of Japanese elites. The effect is vivid and direct.', [
    sp(0.635, 0.476, 0.1, 'Twisted pines', 'Bending trunks and dark needles frame the middle of the scene.'),
    sp(0.540, 0.680, 0.07, 'Figures', 'Small scholars sit and talk on a rocky bank within the whole picture.'),
    sp(0.173, 0.429, 0.09, 'Distant shore', 'Pale hills and water open out toward the left in this painted scene.'),
], ['Metropolitan Museum of Art: The Four Accomplishments', 'https://www.metmuseum.org/art/collection/search/44673'])
A('MET54760', 'Eels and Mushrooms', 'Two pale eels coil beside a cluster of mushrooms lying on pine needles.\nSeki Shuko painted this album leaf around 1890. The smooth curve of the fish and the soft browns of the fungi make an unusual still life, set on bare silk with a signature and seals. The picture rewards a slow look.', [
    sp(0.267, 0.325, 0.07, 'Eel heads', 'Two round eyed heads lift side by side at the left.'),
    sp(0.403, 0.655, 0.09, 'Mushrooms', 'Brown caps and stems rest on a bed of needles.'),
    sp(0.921, 0.369, 0.07, 'Brushed seals', 'Brushed characters and red seals stand at the right on the painted surface.'),
], ['Metropolitan Museum of Art: Eels and Mushrooms', 'https://www.metmuseum.org/art/collection/search/54760'])
A('MET51619', 'Chick, Cherries and Bees', 'A yellow chick perches on a branch of bright red fruit while two bees buzz above.\nThis album leaf by Yi Zhai, painted in the nineteenth century, joins careful drawing with light colour. The empty paper around the bird lets the small drama feel fresh and playful. The mood is calm and clear.', [
    sp(0.435, 0.531, 0.08, 'Chick', 'The round bird lifts its beak toward the insects within the whole picture.'),
    sp(0.246, 0.332, 0.08, 'Red fruit', 'Glossy berries hang among green leaves at the left in this painted scene.'),
    sp(0.700, 0.139, 0.07, 'Bees', 'Two small insects hover in the open space above on the painted surface.'),
], ['Metropolitan Museum of Art: Chick, Cherries and Bees', 'https://www.metmuseum.org/art/collection/search/51619'])
A('MET78227', 'Silkies', 'A flock of silky chickens with fluffy white and black plumage pecks and struts across plain silk.\nMori Sosen is remembered above all for monkeys, but here the same close observation gives soft texture to the birds. The unusual breed is shown from several sides. The effect is vivid and direct.', [
    sp(0.231, 0.485, 0.08, 'White rooster', 'A fluffy cockerel stretches its neck toward the ground within the whole picture.'),
    sp(0.702, 0.468, 0.08, 'Black bird', 'Dark plumage makes a strong contrast in the middle in this painted scene.'),
    sp(0.926, 0.733, 0.05, 'Marks in the corner', 'Characters and a seal sit in the lower right on the painted surface.'),
], ['Metropolitan Museum of Art: Silkies', 'https://www.metmuseum.org/art/collection/search/78227'])
A('MET53526', 'Portrait of the Kangxi Emperor', 'An emperor sits frontally on a throne in a blue robe embroidered with golden dragons.\nThe unidentified court artist of the eighteenth century shows the ruler in formal dress, with a red hat and a patterned carpet. Symmetry and rich colour express imperial authority. The picture rewards a slow look.', [
    sp(0.483, 0.219, 0.06, 'Face', 'A calm, bearded face looks out from beneath the red hat.'),
    sp(0.512, 0.561, 0.09, 'Dragon robe', 'Coiling golden dragons cover the deep blue silk within the whole picture.'),
    sp(0.483, 0.937, 0.09, 'Carpet', 'A lively floral weave spreads beneath the throne in this painted scene.'),
], ['Metropolitan Museum of Art: Portrait of the Kangxi Emperor', 'https://www.metmuseum.org/art/collection/search/53526'])
A('MET72573', 'Maharana Raj Singh II in Procession', 'A ruler rides on a splendidly draped elephant, escorted by courtiers, banner bearers and musicians.\nThis Mewar painting of about 1755 records the public splendour of the court. A golden canopy and the halo around the prince mark the centre of the parade. The effect is vivid and direct.', [
    sp(0.394, 0.409, 0.07, 'Ruler', 'The haloed prince sits beneath a golden canopy in this painted scene.'),
    sp(0.61, 0.522, 0.1, 'Elephant', 'The huge animal wears an orange saddle cloth and jewels.'),
    sp(0.488, 0.835, 0.12, 'Courtiers', 'A crowd of men walks beside the elephant on foot.'),
], ['Metropolitan Museum of Art: Maharana Raj Singh II in Procession', 'https://www.metmuseum.org/art/collection/search/72573'])
A('MET37876', 'Portrait of Thakur Utham Ram', 'A nobleman reclines on orange cushions smoking a hookah on a patterned rug.\nPainted at Jhilai in Rajasthan around 1760, the portrait sets the white robe and dark turban against an open blue sky. A sword lies close at hand. The picture rewards a slow look.', [
    sp(0.386, 0.324, 0.07, 'Head in profile', 'A curling moustache and jewelled turban mark the sitter on the painted surface.'),
    sp(0.783, 0.723, 0.07, 'Hookah', 'A tall vessel with a long coiling pipe stands to the right.'),
    sp(0.690, 0.810, 0.09, 'Sword', 'A sheathed blade rests across the front of the rug.'),
], ['Metropolitan Museum of Art: Portrait of Thakur Utham Ram', 'https://www.metmuseum.org/art/collection/search/37876'])
A('MET51600', 'Two Birds on a Rock with Bamboo', 'Two small birds face each other on a rocky ledge beneath spiky bamboo leaves.\nThe miniature comes from an album of paintings from Ming or Qing China. Fine brushwork picks out each feather on a warm darkened silk. The mood is calm and clear.', [
    sp(0.478, 0.557, 0.08, 'Perched bird', 'The left bird lifts its head as if calling within the whole picture.'),
    sp(0.803, 0.614, 0.08, 'Bending bird', 'Its companion lowers the beak toward the rock in this painted scene.'),
    sp(0.386, 0.229, 0.11, 'Bamboo', 'Sharp leaves fan across the upper part of the picture.'),
], ['Metropolitan Museum of Art: Two Birds on a Rock with Bamboo', 'https://www.metmuseum.org/art/collection/search/51600'])
A('MET54692', "Egrets at the Water's Edge", 'Two white egrets stand on a dark rock while silvery light falls behind them.\nWatanabe Seitei brought a new softness and observation of nature into Meiji painting. Most of the silk is left pale, so the birds seem wrapped in mist. The effect is vivid and direct.', [
    sp(0.405, 0.532, 0.09, 'Egrets', 'The two birds stand close with their long necks curved.'),
    sp(0.527, 0.741, 0.08, 'Rock', 'A wet dark stone gives them a firm place to rest.'),
    sp(0.120, 0.770, 0.05, 'Red mark and writing', 'Small characters and a red mark sit at the lower left.'),
], ["Metropolitan Museum of Art: Egrets at the Water's Edge", 'https://www.metmuseum.org/art/collection/search/54692'])
A('MET51747', 'Bulbuls on a Flowering Crab Apple', "Two birds with crests perch among blossoming branches drawn in ink on paper.\nThe unidentified painter works without colour, using fine strokes and pale washes. Collectors' seals at the corners show how much such a sheet was treasured. The picture rewards a slow look.", [
    sp(0.511, 0.534, 0.09, 'Right bird', 'It sits upright with a long tail hanging below on the painted surface.'),
    sp(0.081, 0.462, 0.07, 'Left bird', 'A second bird bends forward at the edge within the whole picture.'),
    sp(0.748, 0.504, 0.09, 'Blossom', 'Small flowers open along the thin twisting twigs in this painted scene.'),
], ['Metropolitan Museum of Art: Bulbuls on a Flowering Crab Apple', 'https://www.metmuseum.org/art/collection/search/51747'])
A('MET51407', 'Bird on a Branch', "A plump grey bird sits on a slender branch whose broad leaves are turning red and brown.\nThe small fan shaped picture from Qing China lingers over every feather and leaf, including the insect holes, to suggest the season's end. The mood is calm and clear.", [
    sp(0.386, 0.449, 0.1, 'Bird', 'Its sharp beak and bright eye point to the right.'),
    sp(0.15, 0.355, 0.09, 'Autumn leaves', 'Reddened blades with ragged holes hang at the left on the painted surface.'),
    sp(0.73, 0.803, 0.08, 'Seed pods', 'Small dark clusters droop at the lower right within the whole picture.'),
], ['Metropolitan Museum of Art: Bird on a Branch', 'https://www.metmuseum.org/art/collection/search/51407'])
A('MET54643', 'Crayfish and Shrimp', 'A large red spiny lobster lies curled on pale silk with a tiny shrimp beside it.\nWatanabe Seitei painted this album leaf around 1887. Long feelers cross the whole sheet, and the contrast of sizes adds a note of humour. The effect is vivid and direct.', [
    sp(0.338, 0.626, 0.09, 'Body', 'Armoured plates are shaded in deep reds and browns in this painted scene.'),
    sp(0.622, 0.25, 0.08, 'Feelers', 'Two long fine antennae reach to the upper right on the painted surface.'),
    sp(0.554, 0.824, 0.07, 'Shrimp', 'A small pale creature trails below the great one within the whole picture.'),
], ['Metropolitan Museum of Art: Crayfish and Shrimp', 'https://www.metmuseum.org/art/collection/search/54643'])
A('MET54710', 'Mountain Landscape by a Lake', 'A steep cliff rises above a lake, with pines, a village and blue mountains in the distance.\nKawabata Gyokusho painted this album leaf in the late 1880s, adding western shading and depth to a Japanese way of working with soft washes on silk. The picture rewards a slow look.', [
    sp(0.748, 0.409, 0.11, 'Cliff', 'A great rock face leans over the water on the right.'),
    sp(0.633, 0.799, 0.08, 'Pine cluster', 'Dark trees cluster on the ledge near the foot in this painted scene.'),
    sp(0.288, 0.409, 0.09, 'Distant peaks', 'Blue mountains fade into the misty evening air on the painted surface.'),
], ['Metropolitan Museum of Art: Mountain Landscape by a Lake', 'https://www.metmuseum.org/art/collection/search/54710'])
A('MET659913', 'Indra Worships Ganesha', 'The god Indra bows low before the elephant headed Ganesha, seated on a golden swing.\nThis page from a Gita Govinda series made in the Punjab hills around 1775 frames the scene with a canopy, trees and a red border. The mood is calm and clear.', [
    sp(0.511, 0.494, 0.07, 'Ganesha', 'The orange god sits relaxed with a curling trunk within the whole picture.'),
    sp(0.264, 0.754, 0.06, 'Indra', 'Kneeling, the king of the gods touches the ground in this painted scene.'),
    sp(0.61, 0.128, 0.1, 'Canopy', 'A patterned awning hangs from slim golden posts on the painted surface.'),
], ['Metropolitan Museum of Art: Indra Worships Ganesha', 'https://www.metmuseum.org/art/collection/search/659913'])
A('MET670903', 'Quail, Sparrows and Millet', 'Quail gather on the ground below nodding heads of millet while a sparrow flies above.\nThis early sixteenth century scroll of the Muromachi period borrows Chinese models of bird and flower painting, with careful colour on silk. The effect is vivid and direct.', [
    sp(0.320, 0.783, 0.08, 'Quail', 'Plump speckled birds forage among small leaves within the whole picture.'),
    sp(0.154, 0.146, 0.07, 'Flying sparrow', 'A bird swoops in with wings spread wide in this painted scene.'),
    sp(0.630, 0.469, 0.1, 'Millet', 'Bending stalks heavy with grain fill the middle on the painted surface.'),
], ['Metropolitan Museum of Art: Quail, Sparrows and Millet', 'https://www.metmuseum.org/art/collection/search/670903'])
A('MET37890', 'Ragini Desa Variri', 'A couple sits in a white pavilion while a woman and two musicians attend beside a lotus pool.\nThis Malwa page of about 1680 belongs to a garland of musical modes. Flat colour and the script above turn the tune into a scene. The picture rewards a slow look.', [
    sp(0.258, 0.628, 0.08, 'Couple', 'They sit together inside the white arched house within the whole picture.'),
    sp(0.797, 0.809, 0.07, 'Musicians', 'Two men in yellow play for the gathering in this painted scene.'),
    sp(0.387, 0.865, 0.1, 'Lotus pool', 'Round leaves and blooms line the bottom edge on the painted surface.'),
], ['Metropolitan Museum of Art: Ragini Desa Variri', 'https://www.metmuseum.org/art/collection/search/37890'])
A('MET51409', 'Camellia Flowers', 'A full red camellia and two buds bloom on a slender branch with glossy leaves.\nThe small fan from Ming or Qing China shows the flower with close care, its layered petals glowing against a tan silk ground. The mood is calm and clear.', [
    sp(0.57, 0.344, 0.07, 'Open bloom', 'Layers of crimson petals form a round head within the whole picture.'),
    sp(0.285, 0.668, 0.07, 'Bud', 'A tight red flower waits lower on the stem in this painted scene.'),
    sp(0.456, 0.73, 0.1, 'Glossy leaves', 'Broad green leaves are veined with fine lines on the painted surface.'),
], ['Metropolitan Museum of Art: Camellia Flowers', 'https://www.metmuseum.org/art/collection/search/51409'])
A('MET54641', 'Bird and Frog', 'A bird peers down from a bare branch at a small frog climbing the twigs below.\nKawanabe Kyosai was known for wit and daring brushwork. In this leaf of about 1887 grey washes and a few red berries set up a tense and comic moment. The effect is vivid and direct.', [
    sp(0.364, 0.282, 0.08, 'Bird', 'Head lowered, it fixes its gaze on the frog within the whole picture.'),
    sp(0.491, 0.72, 0.06, 'Frog', 'The little climber stretches among the stems in this painted scene.'),
    sp(0.897, 0.198, 0.07, 'Columns of writing', 'Columns of writing stand at the upper right on the painted surface.'),
], ['Metropolitan Museum of Art: Bird and Frog', 'https://www.metmuseum.org/art/collection/search/54641'])
A('MET64372', 'Iris Bridge, from the Tales of Ise', 'Three courtiers rest beside a zigzag bridge and a stream thick with irises.\nThe episode from the Tales of Ise is one of the most often painted in Japan, where a traveller composes a poem on the flowers while thinking of home. The picture rewards a slow look.', [
    sp(0.610, 0.269, 0.08, 'Irises', 'White and purple blooms rise from the dark water within the whole picture.'),
    sp(0.587, 0.553, 0.07, 'Seated noble', 'The leading traveller in pale blue faces the others in this painted scene.'),
    sp(0.272, 0.177, 0.09, 'Zigzag bridge', 'Narrow planks cross the stream at angles on the painted surface.'),
], ['Metropolitan Museum of Art: Iris Bridge, from the Tales of Ise', 'https://www.metmuseum.org/art/collection/search/64372'])
A('MET48882', "Buddha's Hand Citron", 'A yellow fruit that splits into many curling fingers lies on a green grey silk.\nThe citron, admired for its scent and its likeness to a hand in prayer, was a symbol of good fortune in East Asia. The mood is calm and clear.', [
    sp(0.468, 0.482, 0.11, 'Fruit fingers', 'Twisting yellow tips spread across the middle within the whole picture.'),
    sp(0.397, 0.851, 0.06, 'Stem', 'A thin brown stalk trails below the fruit in this painted scene.'),
    sp(0.790, 0.820, 0.05, 'Seal', 'A faint red stamp sits in the lower right on the painted surface.'),
], ["Metropolitan Museum of Art: Buddha's Hand Citron", 'https://www.metmuseum.org/art/collection/search/48882'])
A('MET54694', 'Roses, a Young Bird and a Butterfly', 'A fledgling stands below large white blooms while a butterfly drifts to the left.\nWatanabe Seitei painted this leaf around 1887, pairing crisp detail in the bird with soft ink leaves that melt into the silk. The effect is vivid and direct.', [
    sp(0.624, 0.48, 0.1, 'White blooms', 'Heavy heads of petals nod above the grasses within the whole picture.'),
    sp(0.610, 0.560, 0.07, 'Young bird', 'The fluffy chick turns its head upward in this painted scene.'),
    sp(0.220, 0.320, 0.05, 'Butterfly', 'A small insect flutters in the empty space on the painted surface.'),
], ['Metropolitan Museum of Art: Roses, a Young Bird and a Butterfly', 'https://www.metmuseum.org/art/collection/search/54694'])
A('MET54622', 'Rabbits', 'Two black and white rabbits clamber among rocks beneath a fruiting vine.\nKawanabe Kyosai combines a lively drawing of the animals with dense ink foliage. The lower rabbit sniffs at the ground while the upper one looks out. The picture rewards a slow look.', [
    sp(0.344, 0.772, 0.08, 'Lower rabbit', "It bends to nose something at the water's edge within the whole picture."),
    sp(0.742, 0.438, 0.09, 'Upper rabbit', 'A bright eyed face looks directly at the viewer in this painted scene.'),
    sp(0.318, 0.157, 0.11, 'Vine', 'Small leaves and berries hang over the scene on the painted surface.'),
], ['Metropolitan Museum of Art: Rabbits', 'https://www.metmuseum.org/art/collection/search/54622'])
A('MET51594', 'Portrait of a Qing Family Member', 'A person in a dark robe with a red buttoned hat sits formally on a chair above a patterned carpet.\nThe nineteenth century Chinese portrait uses strict frontality and crisp detail, so that rank can be read from the insignia and beads. The mood is calm and clear.', [
    sp(0.489, 0.229, 0.06, 'Face and hat', 'A round face is crowned by a black cap with red finial.'),
    sp(0.489, 0.478, 0.08, 'Robe badge', "A roundel with a dragon marks the sitter's standing within the whole picture."),
    sp(0.489, 0.818, 0.1, 'Carpet', 'Flowers and scrolls cover the floor in bright colour in this painted scene.'),
], ['Metropolitan Museum of Art: Portrait of a Qing Family Member', 'https://www.metmuseum.org/art/collection/search/51594'])
A('MET57185', 'Bonsai, in Lacquer', 'Potted plants stand on a gnarled wooden stand, painted with glossy lacquer on paper.\nShibata Zeshin was the great lacquer artist of the Meiji era. Here he turns a material usually used on objects into a painting with rich shine and depth. The effect is vivid and direct.', [
    sp(0.435, 0.319, 0.07, 'Red pot', 'A striped bowl holds a small rock and green growth.'),
    sp(0.573, 0.647, 0.11, 'Stand', 'Twisting dark wood supports the pots like a cliff on the painted surface.'),
    sp(0.932, 0.756, 0.06, 'Gold characters', 'Gold edged characters and a red stamp sit at the right.'),
], ['Metropolitan Museum of Art: Bonsai, in Lacquer', 'https://www.metmuseum.org/art/collection/search/57185'])
A('MET37909', 'Ramkali Ragini', 'A woman holding a fan of peacock feathers attends another seated on a throne before a white palace.\nThis Marwar page of the eighteenth century illustrates a musical mode as a moment between lovers, with dense trees and patterned roofs behind. The picture rewards a slow look.', [
    sp(0.344, 0.433, 0.09, 'Attendant and fan', 'She lifts the tall green fan toward the seated figure.'),
    sp(0.538, 0.602, 0.07, 'Seated woman', 'Under a gold halo of cushions she turns to listen.'),
    sp(0.612, 0.292, 0.11, 'Dark crowns', 'Tall dark and green crowns rise against a yellow sky.'),
], ['Metropolitan Museum of Art: Ramkali Ragini', 'https://www.metmuseum.org/art/collection/search/37909'])
A('MET65003', 'Equestrian Portrait of a Nobleman', 'A nobleman holding a long spear rides a dark horse across a flat green ground.\nThis Jodhpur portrait of about 1720 sets the rider in profile with a round black shield, using clear shapes against a pale sky. The mood is calm and clear.', [
    sp(0.596, 0.48, 0.07, 'Rider', 'A moustached man in white sits upright with the spear.'),
    sp(0.319, 0.522, 0.07, 'Horse head', 'The animal arches its neck with a red bridle within the whole picture.'),
    sp(0.637, 0.595, 0.06, 'Shield', "A round black shield hangs at the rider's side in this painted scene."),
], ['Metropolitan Museum of Art: Equestrian Portrait of a Nobleman', 'https://www.metmuseum.org/art/collection/search/65003'])
A('MET45768', 'Three Beauties', 'Three women relax together, one tuning a shamisen, one reading and one lying on her arms.\nNishikawa Sukenobu of Kyoto was admired for graceful, everyday pictures of women. Soft patterns of cloth and a tray of sweets make a private, idle afternoon. The effect is vivid and direct.', [
    sp(0.712, 0.337, 0.07, 'Shamisen', 'The neck of the instrument rises beside its player on the painted surface.'),
    sp(0.366, 0.704, 0.08, 'Resting figure', 'Head down on folded arms, she dozes within the whole picture.'),
    sp(0.224, 0.811, 0.06, 'Tray', 'A round tray holds cups and small things in this painted scene.'),
], ['Metropolitan Museum of Art: Three Beauties', 'https://www.metmuseum.org/art/collection/search/45768'])

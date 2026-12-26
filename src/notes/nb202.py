# Batch 202: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA96264', 'Portrait of Mary Sicard David', 'A young woman in a white gown sits with a red shawl draped about her.\nThomas Sully, born in England, became the favourite portrait painter of Philadelphia society. Made in 1813, this likeness pairs her smooth pale skin and neat curls with a broad windy sky. The graceful pose and warm colour show his debt to British portraiture.', [
    sp(0.511, 0.25, 0.06, 'Face', 'Large dark eyes and rosy cheeks give her a gentle, alert expression.'),
    sp(0.348, 0.918, 0.07, 'Folded hands', 'Her fingers rest lightly together in her lap among the red folds.'),
    sp(0.767, 0.501, 0.06, 'Short sleeve', 'The thin white sleeve is painted with delicate, almost transparent touches.'),
], ['Cleveland Museum of Art: Portrait of Mary Sicard David', 'https://clevelandart.org/art/1916.1979.2'])
A('CMA144496', 'Still Life with Cantaloupe', 'Ripe fruit is heaped on a fringed white cloth on a carved table.\nWilliam Mason Brown was an American painter known for minute and polished detail. In this picture of about 1880 the netted skin of the melon, the bloom on the grapes and the clear wine glass are all described so closely that they seem ready to touch.', [
    sp(0.59, 0.515, 0.08, 'Melon', 'The raised web of lines on its skin is painted with great patience.'),
    sp(0.366, 0.899, 0.07, 'Knife', 'A pearl handle and bright blade project toward the front of the cloth.'),
    sp(0.742, 0.357, 0.07, 'Wine glass', 'Small points of light define the rounded bowl and ribbed stem.'),
], ['Cleveland Museum of Art: Still Life with Cantaloupe', 'https://clevelandart.org/art/1969.20'])
A('CMA150076', 'Still Life with Dead Birds and a Basket of Oysters', 'Game birds and open oysters lie on a bare wooden floor beside a basket.\nGermain Ribot followed his father Théodule in painting sober still lifes. Strong light picks out white feathers and pearly shells from a deep brown gloom. The simple arrangement recalls the kitchen pictures of seventeenth-century Spain and France.', [
    sp(0.386, 0.613, 0.09, 'White plumage', 'The pale breast and wing feathers catch the strongest light.'),
    sp(0.539, 0.798, 0.07, 'Open oyster', 'The shell glistens near the front of the floorboards. It is half open.'),
    sp(0.671, 0.319, 0.09, 'Wicker basket', 'Its woven sides rise dimly out of the shadow behind.'),
], ['Cleveland Museum of Art: Still Life with Dead Birds and a Basket of Oysters', 'https://clevelandart.org/art/1980.281'])
A('CMA150088', 'A Night Class', 'Students crowd round a model in a dark room lit by hanging lamps.\nJehan-Georges Vibert was a French painter famous for witty and highly finished scenes. Painted about 1881, this picture shows young artists at work after sunset. The glare of the large lampshade and the bright costume stand out against the deep surrounding shadow.', [
    sp(0.717, 0.292, 0.07, 'Lamp', 'The broad white shade throws its light down upon the class.'),
    sp(0.295, 0.595, 0.07, 'Model', 'A figure in bright red stockings poses in front of the group.'),
    sp(0.787, 0.605, 0.09, 'Students', 'Rows of young faces peer up from their drawing boards.'),
], ['Cleveland Museum of Art: A Night Class', 'https://clevelandart.org/art/1980.292'])
A('CMA97156', 'Portrait of an Old Man', 'A bearded man in black holds a folded letter before a green curtain.\nThis portrait is attributed to Giulio Campi, a leading painter of Cremona in the sixteenth century. The sober dress, the gloves in one hand and the searching gaze give the sitter gravity. Light falls mainly on his head and hands.', [
    sp(0.474, 0.23, 0.07, 'Face', 'Tired eyes and a grizzled beard are observed with care.'),
    sp(0.276, 0.689, 0.05, 'Letter', 'A small folded paper in his hand hints at business or news.'),
    sp(0.337, 0.918, 0.05, 'Gloves', 'He grips a pair of pale gloves near the lower edge.'),
], ['Cleveland Museum of Art: Portrait of an Old Man', 'https://clevelandart.org/art/1916.794'])
A('CMA126243', 'A Storm Behind the Isle of Wight', 'Wrecked travellers gather on a rocky shore while lightning splits the sky.\nJulius Caesar Ibbetson was an English painter of landscapes and rural life. Made in the 1790s, this stormy scene reflects the taste of the time for nature at its most fearsome. Black clouds and crashing surf dwarf the small figures.', [
    sp(0.246, 0.550, 0.08, 'Lightning', 'A thin bright stroke flashes through the dark clouds over the sea.'),
    sp(0.783, 0.727, 0.07, 'Survivors', 'A small huddled group stands on the shore in the wind.'),
    sp(0.458, 0.819, 0.06, 'Stranded man', 'A figure sits on the rocks and points back toward the water.'),
], ['Cleveland Museum of Art: A Storm Behind the Isle of Wight', 'https://clevelandart.org/art/1948.461'])
A('CMA128365', 'A Young Woman', "A young woman looks out from a painted oval with a faint smile.\nGerrit Dou was Rembrandt's first pupil and became famous in Leiden for tiny, exquisitely finished pictures. This panel of 1640 shows his fine touch in the loose strands of fair hair, the soft fur trim and the white linen at her throat.", [
    sp(0.501, 0.386, 0.08, 'Face', 'Warm light models her round cheeks and steady eyes. She seems calm.'),
    sp(0.529, 0.198, 0.06, 'White cap', 'A small cap holds back her wispy golden hair. It is white.'),
    sp(0.251, 0.814, 0.07, 'Fur trim', 'Short strokes suggest the soft edge of her brown jacket.'),
], ['Cleveland Museum of Art: A Young Woman', 'https://clevelandart.org/art/1951.325'])
A('CMA121358', 'Deserted Wharf', 'Old buildings and a crooked wooden pier are reflected in pale green water.\nJohn Henry Twachtman settled in Connecticut and often painted the harbour at Cos Cob. Thick, broken strokes of pink, blue and green turn a neglected wharf into a shimmering pattern. The result is closer to mood than to precise record.', [
    sp(0.348, 0.177, 0.08, 'Old mill', 'A tall pinkish building stands at the edge of the harbour.'),
    sp(0.609, 0.522, 0.07, 'Pilings', 'Dark posts descend into the water and hold up the wharf.'),
    sp(0.099, 0.397, 0.05, 'Red boat', 'A small touch of red floats on the left. It is a rowing boat.'),
], ['Cleveland Museum of Art: Deserted Wharf', 'https://clevelandart.org/art/1942.122'])
A('CMA162745', 'Moses Seymour Junior', 'A young man in pale silk sits outdoors holding a book and a cane.\nRalph Earl painted this Connecticut sitter in 1789, after some years working in England. The stiff, clear drawing and crisp ruffles keep a distinctly American directness, while the wooded park and river follow the fashion of British portraits.', [
    sp(0.623, 0.24, 0.07, 'Face', 'A slight smile and long powdered hair frame the young sitter.'),
    sp(0.212, 0.73, 0.07, 'Book', 'He holds a bound volume with a finger between its pages.'),
    sp(0.849, 0.23, 0.05, 'Cane', 'A tall walking stick with a gold head marks him as a gentleman.'),
], ['Cleveland Museum of Art: Moses Seymour Junior', 'https://clevelandart.org/art/2003.285'])
A('CMA121343', 'The Lone Sentinel', 'A russet tree stands alone beneath a vast and restless sky.\nHenry Ward Ranger led a colony of landscape painters at Old Lyme in Connecticut and admired the French Barbizon school. In this canvas of 1895 thick paint and warm autumn browns give weight to the earth, while heaped clouds take up most of the view.', [
    sp(0.285, 0.604, 0.08, 'Lone oak', 'A single oak with rust-coloured leaves holds the middle ground.'),
    sp(0.447, 0.236, 0.1, 'Heaped clouds', 'Creamy masses of paint build up across the open sky.'),
    sp(0.793, 0.735, 0.07, 'Far grove', 'A second clump of autumn trees rises at the right.'),
], ['Cleveland Museum of Art: The Lone Sentinel', 'https://clevelandart.org/art/1942.121'])
A('CMA173316', 'Eddyville', 'A dark wooded hill rises above farm buildings and a still river.\nSamuel Halpert was born in the Russian Empire and studied in Paris before working in the United States. His 1917 view of a village in Pennsylvania uses firm outlines and simplified shapes, showing what he had learned from Cézanne.', [
    sp(0.407, 0.601, 0.06, 'Red roof', 'A bright roof makes a warm accent among the greens.'),
    sp(0.203, 0.822, 0.06, 'Boat', 'A small blue boat lies moored beside a wooden landing.'),
    sp(0.519, 0.731, 0.05, 'Cow', 'A brown cow grazes quietly on the bank. It lowers its head.'),
], ['Cleveland Museum of Art: Eddyville', 'https://clevelandart.org/art/1925.1408'])
A('CMA150062', 'Monsieur Martin', 'A young man with curly hair and side whiskers looks steadily from shadow.\nJean-François Millet is remembered for his peasants, but early in his career he earned a living by portraits in Normandy. Painted in 1840, this head shows a sober strength, with light falling across the face and white shirt against a deep ground.', [
    sp(0.466, 0.313, 0.08, 'Eyes', 'His clear and serious gaze meets the viewer directly. It is direct.'),
    sp(0.555, 0.699, 0.06, 'Shirt front', 'A flash of white linen brightens the dark coat. It is sharp.'),
    sp(0.113, 0.954, 0.05, 'Painted name', "Red capitals in the lower corner give the painter's name."),
], ['Cleveland Museum of Art: Monsieur Martin', 'https://clevelandart.org/art/1980.270'])
A('CMA143771', 'Mount Washington, New Hampshire', 'A quiet river bends between autumn hills toward a snow-capped peak.\nJasper Cropsey was celebrated for the brilliant colours of the American fall. Painted in 1870, this view places the highest summit of the White Mountains in the far distance. Crimson and gold foliage is mirrored in the calm water.', [
    sp(0.498, 0.408, 0.06, 'Snowy summit', 'A pale peak rises softly above the nearer hills. It gleams faintly.'),
    sp(0.193, 0.476, 0.08, 'Red foliage', 'Scarlet trees blaze along the left bank of the river.'),
    sp(0.559, 0.799, 0.08, 'Still water', 'The smooth surface reflects the banks and the pale sky.'),
], ['Cleveland Museum of Art: Mount Washington, New Hampshire', 'https://clevelandart.org/art/1968.209'])
A('CMA104793', 'Wild Coast, Newport', 'A bare rocky knoll rises from rough pasture under a clouded sky.\nHomer Dodge Martin began in the manner of the Hudson River painters and later turned to broader, more atmospheric work. In this picture of 1889 muted greens and greys describe a lonely stretch of the Rhode Island shore.', [
    sp(0.549, 0.537, 0.09, 'Rocky hill', 'A rounded outcrop forms the chief shape of the composition.'),
    sp(0.224, 0.663, 0.05, 'Dark cedars', 'Two small evergreens stand out against the pale distance. They look hardy.'),
    sp(0.407, 0.221, 0.1, 'Cloud cover', 'Soft white and grey strokes fill the wide upper sky.'),
], ['Cleveland Museum of Art: Wild Coast, Newport', 'https://clevelandart.org/art/1923.1118'])
A('CMA95195', 'Portrait of an Old Sea Captain', 'An elderly man in a broad black hat sits upright with his hands on a cane.\nSamuel Isham was an American painter who also wrote a history of painting in his country. This portrait from the early 1900s gives the old seaman a bright, weathered face and a firm gaze, set simply against a grey-green wall.', [
    sp(0.475, 0.25, 0.07, 'Weathered face', 'Ruddy skin and bright eyes speak of years in the open air.'),
    sp(0.552, 0.783, 0.06, 'Folded hands', 'His large hands rest one upon the other on the stick.'),
    sp(0.463, 0.083, 0.07, 'Black hat', 'The wide brim frames his head in a bold dark shape.'),
], ['Cleveland Museum of Art: Portrait of an Old Sea Captain', 'https://clevelandart.org/art/1915.87'])
A('CMA109244', 'In the Housatonic Valley', 'Cattle wander along a dusty road past a sawmill among misty hills.\nThis view is attributed to the young Homer Dodge Martin and dates from the late 1850s. Warm evening haze softens the ridges of western New England, while boulders, sheds and two oxen are picked out in careful detail in the foreground.', [
    sp(0.539, 0.701, 0.08, 'Mill sheds', 'Low buildings with sloping roofs sit in the hollow. Timber lies nearby.'),
    sp(0.468, 0.873, 0.06, 'Oxen', 'Two reddish animals make their way along the road. They plod slowly.'),
    sp(0.834, 0.848, 0.08, 'Boulders', 'Pale rocks are heaped at the lower right. They catch the light.'),
], ['Cleveland Museum of Art: In the Housatonic Valley', 'https://clevelandart.org/art/1927.392'])
A('CMA109249', 'Approaching Storm from the Alban Hills', 'Grey clouds roll over a wide plain seen from the hills near Rome.\nGeorge Inness, one of the leading American landscape painters, spent several years in Italy. Painted in 1871, this view catches the shifting light before rain. Tiny figures on the slope continue about their business as the weather gathers.', [
    sp(0.487, 0.851, 0.06, 'Figures', 'Small people stand and rest on the grassy hillside. They seem unhurried.'),
    sp(0.844, 0.615, 0.05, 'Bare tree', 'A thin russet tree rises against the clouds. It leans in the wind.'),
    sp(0.549, 0.231, 0.09, 'Storm clouds', 'Billowing white and slate masses build above the far mountains.'),
], ['Cleveland Museum of Art: Approaching Storm from the Alban Hills', 'https://clevelandart.org/art/1927.396'])
A('CMA148960', 'Trees and a Stream on a Hillside', 'A small cascade falls between boulders beneath a dense stand of firs.\nJasper Cropsey made this study in 1853, working directly from nature. Unlike his grand autumn views, it looks closely at a dark corner of the forest, recording the texture of rock and needle with fresh and rapid strokes.', [
    sp(0.311, 0.835, 0.06, 'Cascade', 'A thin fall of white water slips between the stones.'),
    sp(0.77, 0.793, 0.08, 'Boulders', 'Large grey rocks tumble down the right side. They look damp and mossy.'),
    sp(0.563, 0.209, 0.1, 'Firs', 'Tall pointed evergreens crowd out most of the sky. They rise steeply.'),
], ['Cleveland Museum of Art: Trees and a Stream on a Hillside', 'https://clevelandart.org/art/1977.118'])
A('CMA150014', 'Self-Portrait with Raphael de Ochoa', 'A painter with palette and brushes stands before his canvas as a friend leans close.\nJacques-Émile Blanche was a sought-after portraitist in Paris and London. In this work of 1890 he shows himself with Raphael de Ochoa looking over his shoulder. A restrained range of greys sets off the pale faces and white collars.', [
    sp(0.425, 0.188, 0.07, 'The painter', 'Blanche raises his chin and studies his own reflection. His gaze is cool.'),
    sp(0.132, 0.25, 0.06, 'His friend', 'A bearded man peers from behind with a hand on his shoulder.'),
    sp(0.352, 0.762, 0.08, 'Palette', 'Dabs of paint and a sheaf of brushes fill the foreground.'),
], ['Cleveland Museum of Art: Self-Portrait with Raphael de Ochoa', 'https://clevelandart.org/art/1980.230'])
A('CMA95276', 'The Hillsides of Méry-sur-Oise, Opposite Auvers', 'Poplars and wooded banks are mirrored in a broad and quiet river.\nCharles-François Daubigny often painted from a small studio boat, which let him work from the middle of the water. This panel of 1873 shows the Oise near Auvers, with soft evening light and ducks dotting the smooth surface.', [
    sp(0.244, 0.305, 0.07, 'Tall trees', 'Feathery dark crowns rise above the left bank. They stand very still.'),
    sp(0.722, 0.82, 0.05, 'Ducks', 'A string of small birds swims across the reflections. They paddle slowly.'),
    sp(0.376, 0.763, 0.05, 'Boat', 'A figure in a small craft rests close to the shore.'),
], ['Cleveland Museum of Art: The Hillsides of Méry-sur-Oise, Opposite Auvers', 'https://clevelandart.org/art/1916.1048'])
A('CMA140338', 'Sunset on the River Oise', 'A fading orange sky glows behind dark trees along a still river.\nCharles-François Daubigny was a forerunner of the Impressionists in his devotion to open-air painting. Made in 1866, this long panel captures the last light of day. The silhouettes of the bank repeat in the water below. The mood is hushed.', [
    sp(0.59, 0.325, 0.07, 'Poplar', 'A ragged tall tree stands out sharply against the sky.'),
    sp(0.539, 0.506, 0.07, 'Afterglow', 'Streaks of yellow and pink linger above the horizon. They soon fade.'),
    sp(0.559, 0.857, 0.05, 'Water birds', 'A few ducks leave small dark marks on the river. Night is near.'),
], ['Cleveland Museum of Art: Sunset on the River Oise', 'https://clevelandart.org/art/1964.289'])
A('CMA139814', 'The Banks of the Marne at Charenton', 'A river winds between bright banks under clouds flecked with pink.\nArmand Guillaumin was a friend of Cézanne and Pissarro and showed with the Impressionists. In this canvas of about 1895 bold strokes of orange, violet and blue build the grasses, trees and water with a vigour that points toward later colourists.', [
    sp(0.875, 0.189, 0.08, 'Tall tree', 'A swirling blue-green crown towers over the right bank. It sways above the water.'),
    sp(0.702, 0.707, 0.08, 'River', 'Short horizontal dashes make the water sparkle. It reflects the sky.'),
    sp(0.142, 0.695, 0.09, 'Grassy slope', 'Orange and pink strokes surge across the near bank. The colour is fierce.'),
], ['Cleveland Museum of Art: The Banks of the Marne at Charenton', 'https://clevelandart.org/art/1963.573'])
A('CMA109251', 'Jessica', "A thoughtful young woman in a brown dress gazes out from deep shadow.\nLouis Loeb was an American illustrator and painter who worked in New York. Painted in 1905, the picture takes the name Jessica, familiar from Shakespeare's The Merchant of Venice. Soft modelling and rich, muted colour give it a wistful air.", [
    sp(0.438, 0.261, 0.07, 'Face', 'Wide eyes and closed lips suggest a thoughtful mood. She looks reserved.'),
    sp(0.438, 0.657, 0.04, 'Brooch', 'A small warm jewel marks the neckline of the dress.'),
    sp(0.847, 0.835, 0.06, 'Flowers', 'Touches of red and white blossom appear at the lower right.'),
], ['Cleveland Museum of Art: Jessica', 'https://clevelandart.org/art/1927.398'])
A('CMA95270', 'The Windmill', 'A windmill stands black against a golden sunset over flat country.\nJules Dupré was a central figure of the Barbizon painters, who sought drama in ordinary countryside. In this canvas of the late 1850s the low horizon gives nearly the whole picture to the glowing sky, while the land sinks into dusk.', [
    sp(0.427, 0.587, 0.07, 'Mill', 'The dark sails cut a sharp shape against the light.'),
    sp(0.488, 0.931, 0.05, 'Pool', 'A small patch of water gleams in the darkened foreground.'),
    sp(0.264, 0.286, 0.1, 'Evening clouds', 'Rose and grey clouds drift across the warm sky. They glow softly.'),
], ['Cleveland Museum of Art: The Windmill', 'https://clevelandart.org/art/1916.1042'])
A('CMA173173', 'Boy Fishing', 'A young country boy stands on a bank and holds out a long pole.\nEastman Johnson was admired for scenes of everyday American life. Painted in the 1860s, this one shows a lad absorbed in his line. His pale shirt and straw hat glow against the dark woods and lily-covered water.', [
    sp(0.401, 0.271, 0.06, 'Straw hat', 'The broad brim shades his eyes as he watches the water.'),
    sp(0.376, 0.49, 0.05, 'Grip', 'Both hands hold the slender pole steady. He waits patiently.'),
    sp(0.752, 0.803, 0.07, 'Lily pads', 'Flat leaves float on the dark surface of the pool.'),
], ['Cleveland Museum of Art: Boy Fishing', 'https://clevelandart.org/art/1915.683'])
A('CMA117794', 'The Little Cavalier', 'A small child with long fair curls looks out from under a large red hat.\nGeorge de Forest Brush was an American painter who admired the old masters of Italy. Made in 1904, this portrait sets rosy cheeks and pale hair against a brown ground. The green coat and soft cap give the child a storybook dignity.', [
    sp(0.522, 0.449, 0.07, 'Solemn eyes', 'The child looks out with a wary and serious expression.'),
    sp(0.439, 0.157, 0.09, 'Red hat', 'The wide soft cap makes a bold halo of colour.'),
    sp(0.577, 0.803, 0.04, 'Button', 'A single brass button shines on the green coat. It catches light.'),
], ['Cleveland Museum of Art: The Little Cavalier', 'https://clevelandart.org/art/1938.41'])
A('CMA109974', 'His First Model, Miss Russell', 'A young woman with a lace cap and dark curls is seen in profile.\nThis picture is attributed to William Morris Hunt, who studied in France and helped bring new French ideas to Boston. Painted about 1873, it sets her warm face and white shawl against a dark ground with broad and confident handling.', [
    sp(0.397, 0.365, 0.07, 'Profile', 'Her features are drawn clearly against the shadow behind. She looks away.'),
    sp(0.446, 0.146, 0.06, 'Cap', 'A frill of white with a red ribbon crowns her hair.'),
    sp(0.446, 0.72, 0.06, 'Posy', 'A small dark bunch of flowers is tucked into her shawl.'),
], ['Cleveland Museum of Art: His First Model, Miss Russell', 'https://clevelandart.org/art/1928.581'])
A('CMA110952', 'Autumn Landscape', 'A lone figure stands in a meadow among trees turning red and gold.\nGeorge Inness sought to convey the feeling of a place more than its exact appearance. In this painting of 1888 soft edges and glowing colour merge the orchard, sky and distant water. The small person gives scale and a note of solitude.', [
    sp(0.59, 0.693, 0.05, 'Figure', 'A person pauses in the middle of the grass. The figure is tiny.'),
    sp(0.407, 0.371, 0.08, 'Red tree', 'A dense russet crown glows at the centre left. It is full of colour.'),
    sp(0.814, 0.421, 0.08, 'Bare trunk', 'A pale twisting tree rises at the right. Its leaves are thinning.'),
], ['Cleveland Museum of Art: Autumn Landscape', 'https://clevelandart.org/art/1929.464'])
A('CMA117466', 'The Oxbow Seen from Mount Holyoke', 'Picnickers rest on a height above a river that loops through fields.\nThis view is attributed to Victor de Grailly, a French painter who produced scenes of American landmarks, often based on engravings. The great bend of the Connecticut River in Massachusetts was already a famous sight, celebrated by Thomas Cole.', [
    sp(0.305, 0.808, 0.07, 'Picnic party', 'A group in their best clothes sits on the grassy ledge.'),
    sp(0.783, 0.616, 0.09, 'Oxbow', 'The river makes a broad curving loop across the valley floor.'),
    sp(0.753, 0.205, 0.09, 'Cumulus', 'Heaped clouds drift across the wide summer sky. They cast soft shadows.'),
], ['Cleveland Museum of Art: The Oxbow Seen from Mount Holyoke', 'https://clevelandart.org/art/1938.130'])
A('CMA136270', 'Forest Stream with Vista', 'Tall trees arch over a rocky stream and frame a sunlit distance.\nAsher B. Durand was a founder of the Hudson River School and urged young painters to study nature faithfully. Painted in 1872, this work leads the eye from shadowed boulders through an opening toward a pale, far-off valley.', [
    sp(0.282, 0.261, 0.07, 'Great trunk', 'A leaning tree with rough bark dominates the left side.'),
    sp(0.49, 0.783, 0.07, 'Rapids', 'White water breaks over the stones in the stream bed.'),
    sp(0.489, 0.616, 0.07, 'Distant view', 'A hazy valley appears beyond the screen of leaves. It is bright and soft.'),
], ['Cleveland Museum of Art: Forest Stream with Vista', 'https://clevelandart.org/art/1960.162'])
A('CMA130967', 'Notre Dame Seen from the Quai de la Tournelle', 'The great cathedral of Paris rises above a stone bridge on a bright day.\nJean-François Raffaëlli was a friend of Degas who painted the life of the city and its outskirts. In this picture of around 1900 sketchy lines and chalky colour capture strollers on the quay, autumn trees and a sky full of birds.', [
    sp(0.508, 0.305, 0.08, 'Cathedral', 'The towers and slender spire stand out against the blue.'),
    sp(0.328, 0.783, 0.06, 'Walker', 'A woman in a dark skirt crosses the sunny pavement.'),
    sp(0.810, 0.716, 0.05, 'Onlooker', 'A man leans at the wall and gazes toward the river.'),
], ['Cleveland Museum of Art: Notre Dame Seen from the Quai de la Tournelle', 'https://clevelandart.org/art/1953.649'])
A('CMA142285', 'Sleeping Shepherds', 'A young herder dozes under a tree while the animals rest around.\nAdriaen van de Velde was a gifted Dutch painter of cattle and pastoral scenes. Painted in 1663, this panel shows a drinking horse, sheep and a makeshift awning. Low light and a distant walker lend the scene a drowsy calm.', [
    sp(0.783, 0.654, 0.07, 'Sleeper', 'The shepherd in a blue skirt lies with head on folded arms.'),
    sp(0.163, 0.642, 0.07, 'Drinking horse', 'A brown horse lowers its head to the pool. It drinks quietly.'),
    sp(0.498, 0.728, 0.05, 'Resting sheep', 'A woolly animal lies down nearby and looks out. It seems content.'),
], ['Cleveland Museum of Art: Sleeping Shepherds', 'https://clevelandart.org/art/1966.12'])
A('CMA135141', 'A Family Meal', 'A family in sober dress gathers at a table and turns toward the viewer.\nThe Le Nain brothers worked together in Paris in the seventeenth century, and it is often hard to say which of them painted a given work. Their quiet, dignified groups stand out for plain grouping, clear faces and a restrained range of greys.', [
    sp(0.283, 0.376, 0.06, 'Head of family', 'A man in black sits sideways and raises a glass.'),
    sp(0.264, 0.819, 0.05, 'Dog', 'A white and brown dog sits patiently beside the chair.'),
    sp(0.812, 0.221, 0.06, 'Serving woman', 'She brings a dish to the table from the right.'),
], ['Cleveland Museum of Art: A Family Meal', 'https://clevelandart.org/art/1958.174'])
A('CMA173669', 'Pitcher and a Glass on a Table', 'A painted jug and a glass of amber drink stand before a golden wall.\nOtto Bacher was an American painter and etcher who studied in Munich and knew Whistler in Venice. In this panel of 1878 the blue-patterned pottery, folded cloth and candle bracket are shaped with care against the shimmering background.', [
    sp(0.614, 0.553, 0.07, 'Jug', 'Swirling blue decoration covers the rounded grey body. It has a tall neck.'),
    sp(0.324, 0.689, 0.05, 'Glass', 'Light passes through the amber liquid and bright rim. It is half full.'),
    sp(0.153, 0.209, 0.07, 'Candles', 'Pale and pink tapers stand in an ornate metal bracket.'),
], ['Cleveland Museum of Art: Pitcher and a Glass on a Table', 'https://clevelandart.org/art/1915.695'])
A('CMA117468', 'Spring on the Hillside', 'Stone walls wander across a green slope under a bright, clouded sky.\nCharles Harold Davis spent years in France before settling in Mystic, Connecticut, where the skies and hills became his favourite subjects. Made about 1920, this canvas uses light broken colour to suggest the first warmth of the season.', [
    sp(0.244, 0.840, 0.09, 'Stone wall', 'A tumbled line of rocks crosses the meadow. It divides the fields.'),
    sp(0.712, 0.48, 0.08, 'Bare trees', 'Leafless branches show that spring has only just begun. Buds are few.'),
    sp(0.488, 0.152, 0.09, 'White cloud', 'A bright billow sails above the crest of the hill.'),
], ['Cleveland Museum of Art: Spring on the Hillside', 'https://clevelandart.org/art/1938.132'])
A('CMA95258', 'The Pancakes', 'A woman pours batter into a pan while a little child waits by the fire.\nJozef Israëls led the Hague School and was loved for tender scenes of humble Dutch life. In this work of about 1875 the dim cottage interior is lit softly, and the pale caps and faces emerge from warm browns and blacks.', [
    sp(0.481, 0.48, 0.06, 'Batter', 'A thick stream pours from the bowl toward the pan.'),
    sp(0.259, 0.762, 0.07, 'Waiting child', 'The small figure sits on the floor and watches closely.'),
    sp(0.617, 0.292, 0.06, 'Mother', 'Her bent head shows quiet attention to the task. She works calmly.'),
], ['Cleveland Museum of Art: The Pancakes', 'https://clevelandart.org/art/1916.1031'])
A('CMA150338', 'Hunter and Lord at the River Isar with View of Munich', 'Two riders in green pause beside a river as a boy approaches.\nWilhelm von Kobell was a Munich painter prized for crisp, sunlit scenes of horsemen. Painted in 1823, this panel is bathed in clear light. Sharp shadows, glossy horses and a dog stand out before the low line of the city.', [
    sp(0.358, 0.605, 0.08, 'Bay horse', 'The glossy brown mount carries a rider with a gun.'),
    sp(0.755, 0.48, 0.06, 'White horse', 'A second rider sits astride a pale steed. The horse stands still.'),
    sp(0.844, 0.657, 0.06, 'Boy', 'A youth in a red waistcoat and straw hat holds a basket.'),
], ['Cleveland Museum of Art: Hunter and Lord at the River Isar with View of Munich', 'https://clevelandart.org/art/1981.11'])
A('CMA140333', 'Marguerite-Juliette Pierret', 'A fair-haired child in a blue dress turns a bright eye toward the viewer.\nEugène Delacroix painted this portrait about 1827 of the daughter of one of his oldest friends, Jean-Baptiste Pierret. Away from his grand historical canvases, he worked here with intimate freshness, leaving the dark background loosely brushed.', [
    sp(0.518, 0.438, 0.07, 'Face', 'Round red cheeks and blue eyes make a lively likeness.'),
    sp(0.494, 0.235, 0.08, 'Fair hair', 'Quick golden strokes describe the short, soft locks. It shines in the light.'),
    sp(0.431, 0.636, 0.06, 'White collar', 'A thin band of white edges the deep blue dress.'),
], ['Cleveland Museum of Art: Marguerite-Juliette Pierret', 'https://clevelandart.org/art/1964.284'])
A('CMA149292', 'Homage to a Bishop', 'Clergy and nuns gather round a seated bishop in a vaulted chapel.\nFrançois-Marius Granet spent many years in Rome and became known for dim church interiors pierced by daylight. In this picture of 1839 a single window glows at the far end, while red walls and dark habits frame the ceremony.', [
    sp(0.557, 0.605, 0.05, 'Window', 'Daylight pours in from the far end of the chapel.'),
    sp(0.22, 0.908, 0.07, 'Bishop', 'A figure in white and a tall mitre receives those kneeling.'),
    sp(0.499, 0.303, 0.07, 'Hanging picture', 'A large framed image is suspended high above the gathering.'),
], ['Cleveland Museum of Art: Homage to a Bishop', 'https://clevelandart.org/art/1978.127'])
A('CMA150743', 'St. Malo', 'Women and children in pale dresses crowd a beach beside a turquoise sea.\nMaurice Prendergast was one of the first American painters to absorb the new art of Paris. Painted about 1907 on the coast of Brittany, this panel is built from separate dabs of colour that turn figures, sails and clouds into a lively mosaic.', [
    sp(0.193, 0.722, 0.07, "Bathers' dresses", 'White frocks and hats make bright spots on the sand.'),
    sp(0.342, 0.609, 0.05, 'Sailing ship', 'A small pale vessel rides on the blue-green water. Others sail beyond.'),
    sp(0.468, 0.16, 0.09, 'Patchwork sky', 'Loose oblong strokes of paint float overhead. The colour sparkles.'),
], ['Cleveland Museum of Art: St. Malo', 'https://clevelandart.org/art/1982.162'])
A('CMA150968', 'Fir Trees and Storm Clouds', 'Dark firs stand below a towering mass of cloud in the mountains.\nAlbert Bierstadt is famous for vast panoramas of the American West. This study of about 1870, painted on paper, was a quick record of weather and terrain. Such sketches gave him material to use later in large studio canvases.', [
    sp(0.447, 0.222, 0.1, 'Thunderhead', 'A huge grey and white cloud billows upward. Rain seems close.'),
    sp(0.224, 0.75, 0.08, 'Fir trees', 'Slender dark evergreens stand along the ridge. They look nearly black.'),
    sp(0.193, 0.653, 0.05, 'Rocky peak', 'A blue summit rises at the left beyond the slope.'),
], ['Cleveland Museum of Art: Fir Trees and Storm Clouds', 'https://clevelandart.org/art/1982.37'])
A('CMA109238', 'Durham, Connecticut', 'Sheep scatter across a broad meadow before a row of autumn trees.\nGeorge Inness painted this Connecticut scene in 1858, early in his career. The wide format and cloudy sky give a sense of space, while a resting figure in red and the warm foliage show his feeling for a settled, pastoral countryside.', [
    sp(0.224, 0.87, 0.05, 'Resting figure', 'Someone in a red waistcoat lounges on the grass. The person rests.'),
    sp(0.386, 0.728, 0.07, 'Flock', 'Small white sheep dot the sunlit field. They graze peacefully.'),
    sp(0.62, 0.497, 0.08, 'Autumn grove', 'Russet and green crowns mass in the middle distance. Their colour is rich.'),
], ['Cleveland Museum of Art: Durham, Connecticut', 'https://clevelandart.org/art/1927.387'])
A('CMA108157', 'Head of a Boy', "A young face glows softly out of a warm brown darkness.\nGeorge Fuller farmed in Massachusetts for years before winning success late in life. His portraits and figures are veiled in a hazy light, painted before 1885 in this case. The boy's dark cap and jacket almost dissolve into the background.", [
    sp(0.479, 0.417, 0.08, 'Face', 'Gentle light touches the nose, lips and cheek. The rest stays dim.'),
    sp(0.454, 0.271, 0.07, 'Dark cap', 'The round cap merges with the surrounding shadow. Its edge is soft.'),
    sp(0.403, 0.741, 0.07, 'Shirt', 'A rough, muted garment is suggested with dragged paint. Detail is minimal.'),
], ['Cleveland Museum of Art: Head of a Boy', 'https://clevelandart.org/art/1925.78'])
A('CMA95268', 'Carthage', 'A blazing sun sets over a harbour lined with ancient palaces.\nThis view is attributed to William Linton, a British painter of classical landscapes. Made about 1830, it follows the example of Turner in imagining the great city of Carthage, with golden haze, temple columns and small groups by the water.', [
    sp(0.437, 0.283, 0.07, 'Sun', 'A pale disc burns through the haze above the harbour.'),
    sp(0.875, 0.36, 0.07, 'Temple columns', 'Ruined grandeur towers over the right bank. Columns still stand.'),
    sp(0.6, 0.848, 0.07, 'Figures', 'A cluster of people in white and red stands on the shore.'),
], ['Cleveland Museum of Art: Carthage', 'https://clevelandart.org/art/1916.1040'])
A('CMA140343', 'The Pyrenees, the Peak of the Midi de Bigorre', 'Snowy mountains run along the horizon above a dark rolling heath.\nNarcisse Diaz de la Peña is best known for forest scenes painted near Barbizon. This panel of 1871 to 1872 turns to the far south of France. Rich browns in the foreground contrast with the cool blue and white of the range.', [
    sp(0.447, 0.335, 0.05, 'Summit', 'The pointed Pic du Midi rises above the other ridges.'),
    sp(0.173, 0.361, 0.09, 'Snowfields', 'Thick white strokes mark the snow along the slopes. They gleam in the sun.'),
    sp(0.305, 0.839, 0.07, 'Marshy pool', 'A glint of water lies in the middle of the heath.'),
], ['Cleveland Museum of Art: The Pyrenees, the Peak of the Midi de Bigorre', 'https://clevelandart.org/art/1964.293'])
A('CMA98904', 'Portrait of the Artist’s Mother, Lydia Wardwell Smith', 'An elderly woman in a lace cap and black dress sits in profile.\nAllen Smith Junior was a portrait painter who settled in Cleveland. He shows his mother with plain honesty, probably around the middle of the nineteenth century. The sharp profile and white ribbons stand out clearly against a brown ground.', [
    sp(0.555, 0.397, 0.07, 'Profile', 'Her firm mouth and steady eye suggest strength of character.'),
    sp(0.361, 0.344, 0.08, 'Lace cap', 'Fine ruffles encircle her smooth grey hair. It is finely painted.'),
    sp(0.632, 0.605, 0.05, 'Ribbon bow', 'A crisp white bow is tied beneath her chin. It is very neat.'),
], ['Cleveland Museum of Art: Portrait of the Artist’s Mother, Lydia Wardwell Smith', 'https://clevelandart.org/art/1918.569'])
A('CMA106641', 'Italian Night, Capri', 'White houses and garden walls glow under a starry blue sky.\nWilliam Joseph Eastman was a painter active in Cleveland who travelled in Europe. In this work of 1924 he reduces the island buildings to bold pale blocks, outlines the twisting tree and limits his colours mostly to blue, grey and white.', [
    sp(0.778, 0.501, 0.06, 'Arched door', 'A rounded gateway opens in the sunless white wall. It is in shadow.'),
    sp(0.188, 0.23, 0.09, 'Dark tree', 'Ragged foliage rises against the night sky. Its shape is jagged.'),
    sp(0.552, 0.188, 0.08, 'White house', 'Stacked cube forms climb toward the top of the picture.'),
], ['Cleveland Museum of Art: Italian Night, Capri', 'https://clevelandart.org/art/1924.682'])

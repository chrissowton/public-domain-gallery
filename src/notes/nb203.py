# Batch 203: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA149562', 'Roses in a Vase', 'White, cream and crimson roses crowd a glass vase on a dark table.\nHenri Fantin-Latour was celebrated, especially by British collectors, for his quiet flower pieces. Painted in 1878, this one sets soft petals against a warm brown wall. Two blooms lie loose on the tabletop, as if they had just been set down before being placed with the rest.', [
    sp(0.587, 0.417, 0.09, 'White blooms', 'Thick touches of pale paint build up the layered petals of each rose.'),
    sp(0.75, 0.835, 0.08, 'Loose roses', 'A deep red and a pink flower rest together on the polished table.'),
    sp(0.467, 0.73, 0.07, 'Glass vase', 'The stems show dimly through the water and the reflective clear glass.'),
], ['Cleveland Museum of Art: Roses in a Vase', 'https://clevelandart.org/art/1979.137'])
A('CMA150015', 'Wild Boars in the Snow', 'Three wild boars pick their way through a snowbound forest at dusk.\nRosa Bonheur was among the most successful animal painters of the nineteenth century and studied her subjects closely in the woods near Fontainebleau. In this picture of the 1870s the rough dark coats contrast with the pale ground and the glow behind the bare trunks.', [
    sp(0.631, 0.754, 0.08, 'Leading boar', 'The nearest animal lowers its snout and trots toward the right side.'),
    sp(0.386, 0.635, 0.08, 'Companions', 'Two more boars follow close behind among the slender tree trunks.'),
    sp(0.478, 0.296, 0.1, 'Evening glow', 'A warm light filters between the bare branches deep in the forest.'),
], ['Cleveland Museum of Art: Wild Boars in the Snow', 'https://clevelandart.org/art/1980.231'])
A('CMA117805', 'Sweeping Snow', 'A woman with a broom clears snow from the steep steps of a town house.\nChilde Hassam was a leading American Impressionist who loved city streets in all weathers. Painted in the 1890s, this small work turns an everyday chore into a study of white upon white, set off by reddish brick steps and a dark doorway.', [
    sp(0.336, 0.24, 0.06, 'Blue scarf', 'A kerchief covers her head against the cold winter air.'),
    sp(0.228, 0.699, 0.05, 'Broom', 'The long handle slants down toward the snowy step below her.'),
    sp(0.483, 0.877, 0.1, 'Snowy steps', 'Broad curved strokes show the drifted treads in the foreground.'),
], ['Cleveland Museum of Art: Sweeping Snow', 'https://clevelandart.org/art/1938.42'])
A('CMA97134', 'In the Sand-pit', 'A white-faced horse stands harnessed to a cart below a sunlit sandy bank.\nHenry Keller was born at sea to German parents and became an influential teacher and painter in Cleveland. In this study of 1901 quick strokes of pink and ochre render the heat of the pit, while a worker is almost lost in the deep shadow.', [
    sp(0.692, 0.271, 0.08, 'Horse', 'Its pale head bows patiently in the strong sunlight. It waits.'),
    sp(0.191, 0.543, 0.07, 'Worker', 'A dark figure bends beside the cart in the shade.'),
    sp(0.525, 0.803, 0.07, 'Cast shadow', 'A violet-brown shape on the ground anchors the animal. It grounds it.'),
], ['Cleveland Museum of Art: In the Sand-pit', 'https://clevelandart.org/art/1916.773'])
A('CMA93009', 'The Studio Table', 'Jugs, apples and pots of flowers stand on a table before a snowy window.\nWilliam Joseph Eastman painted in Cleveland during the early twentieth century. This work of 1926 flattens the view into firm shapes and clear colours. The bright blooms and patterned cloth indoors contrast with the chilly roofs and bare tree outside.', [
    sp(0.643, 0.334, 0.07, 'Yellow flowers', 'A cluster of pale blossoms lights the windowsill. They glow.'),
    sp(0.62, 0.678, 0.08, 'Brown jug', 'The round earthenware pot holds the centre of the arrangement.'),
    sp(0.395, 0.292, 0.09, 'Winter view', 'Buildings, poles and branches appear beyond the glass. It is chilly.'),
], ['Cleveland Museum of Art: The Studio Table', 'https://clevelandart.org/art/1927.1323'])
A('CMA150056', 'Portrait of a Woman', 'A dark-haired woman in black looks calmly out from a deep green ground.\nJean-Jacques Henner was a French painter from Alsace, known for soft shadow and pale flesh. Made in the later 1870s, this portrait is sober and direct. Gentle modelling brings her face and throat forward while the dress nearly merges with the background.', [
    sp(0.502, 0.334, 0.07, 'Face', 'Level brows and a steady gaze give her quiet self-possession.'),
    sp(0.552, 0.584, 0.06, 'Black trimming', 'A ruffled edge runs along the neckline of the gown.'),
    sp(0.088, 0.866, 0.05, 'Painted name', "The artist's name appears in capitals near the left edge."),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1980.267'])
A('CMA150508', 'The River', 'A tall clump of poplars rises beside a sparkling river under a flecked sky.\nMaxime Maufra was a French painter associated with Brittany and with the circle of Gauguin. In this canvas of 1902 he applies colour in short lively touches, so that leaves, clouds and reflections all seem to quiver in the breeze.', [
    sp(0.407, 0.294, 0.1, 'Poplars', 'A dense green mass towers over the low bank. It sways.'),
    sp(0.163, 0.65, 0.06, 'Cottages', 'Red and pale roofs nestle at the foot of the trees.'),
    sp(0.447, 0.896, 0.09, 'Reflections', 'Broken strokes of green and violet ripple across the water.'),
], ['Cleveland Museum of Art: The River', 'https://clevelandart.org/art/1981.64'])
A('CMA95064', 'Self-Portrait', 'A man with flowing hair and a moustache glances sharply over his shoulder.\nGeorge P. A. Healy was one of the most sought-after American portraitists, working in Paris, Chicago and elsewhere. He painted himself in 1852, turning from the dark ground with an alert look that suggests confidence in his craft.', [
    sp(0.561, 0.334, 0.07, 'Sidelong glance', 'His eyes meet the viewer with a keen and searching look.'),
    sp(0.561, 0.459, 0.05, 'Moustache', 'A reddish moustache droops over the corners of the mouth.'),
    sp(0.321, 0.553, 0.06, 'Dark cravat', 'A black neck cloth and white collar frame his chin.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/1915.601'])
A('CMA173666', 'View of the Village of Eemnes', 'Villagers stroll along a sandy road past brick houses and a church tower.\nJordanus Hoorn painted this view of a village near Utrecht in 1778. It continues the Dutch love of exact townscapes, with each leaf and roof tile set down with care beneath a sky of piled white clouds.', [
    sp(0.936, 0.432, 0.07, 'Church tower', 'A tall red-brick tower closes the view at the right.'),
    sp(0.6, 0.892, 0.06, 'Townsfolk', 'A small group in dark clothes pauses beside the road.'),
    sp(0.203, 0.905, 0.05, 'Walker', 'A man with a stick stands alone on the left.'),
], ['Cleveland Museum of Art: View of the Village of Eemnes', 'https://clevelandart.org/art/1915.717'])
A('CMA96335', 'Dr. John W. Francis', 'An elderly man with a cloud of white hair sits in three-quarter view.\nDaniel Huntington was a prominent painter in New York and twice led the National Academy of Design. In 1857 he portrayed Francis, a well-known physician and man of letters. Light gathers on the ruddy face, white hair and high collar.', [
    sp(0.476, 0.282, 0.07, 'Face', 'A firm mouth and thoughtful eyes suggest a keen mind.'),
    sp(0.351, 0.188, 0.07, 'White hair', 'Loose wisps form a bright halo round his head. It glows.'),
    sp(0.501, 0.501, 0.06, 'Neck cloth', 'A crisp white stock stands out against the black coat.'),
], ['Cleveland Museum of Art: Dr. John W. Francis', 'https://clevelandart.org/art/1916.2063'])
A('CMA120877', 'Senator Thomas Hart Benton', 'A man in black with a loosely tied white scarf rests an arm on his chair.\nMatthew Harris Jouett was the leading portrait painter of Kentucky in the early nineteenth century and had studied briefly with Gilbert Stuart. His sitter Benton served Missouri in the United States Senate for three decades and was a forceful speaker.', [
    sp(0.488, 0.334, 0.07, 'Face', 'A direct and weighty gaze suits a public man. He looks firm.'),
    sp(0.36, 0.647, 0.07, 'White scarf', 'The knotted silk makes the brightest note in the picture.'),
    sp(0.167, 0.877, 0.06, 'Hand', 'His hand hangs relaxed at the end of the chair arm.'),
], ['Cleveland Museum of Art: Senator Thomas Hart Benton', 'https://clevelandart.org/art/1941.597'])
A('CMA151796', 'Pointe de Cabellou, Brittany', 'A pale sandy shore stretches to a dark belt of pines under a blue sky.\nWilliam Picknell was an American who spent years painting at Pont-Aven. This work of 1881 is famous in manner for its thick, bright paint. Strong sunlight bleaches the beach, while seaweed and trees make sharp dark accents.', [
    sp(0.407, 0.597, 0.08, 'Pine belt', 'A flat dark band of trees marks the headland. It is very dark.'),
    sp(0.651, 0.283, 0.09, 'Clouds over the sea', 'Small solid puffs of white drift across the blue. They float lazily.'),
    sp(0.61, 0.754, 0.08, 'Seaweed rocks', 'Dark weed clings to the shore at the right. It lies in clumps.'),
], ['Cleveland Museum of Art: Pointe de Cabellou, Brittany', 'https://clevelandart.org/art/1984.13'])
A('CMA168448', 'Albert Wolff in His Study', 'A man in red boots lounges beside a crowded desk in a richly furnished room.\nJules Bastien-Lepage painted this portrait of the Paris art critic Albert Wolff in 1881. Papers, a folded newspaper, prints and small sculptures surround the writer, who turns from his work with a cigarette and an appraising look.', [
    sp(0.583, 0.280, 0.06, 'The critic', 'He fixes the viewer with a sharp and weary look.'),
    sp(0.198, 0.803, 0.06, 'Red boots', 'His bright footwear stands out against the patterned rug. They draw the eye.'),
    sp(0.086, 0.543, 0.07, 'Newspaper', "The folded pages of a daily lie at the desk's edge."),
], ['Cleveland Museum of Art: Albert Wolff in His Study', 'https://clevelandart.org/art/2010.22'])
A('CMA103837', 'Disturbed', 'A white goose stretches its neck and calls from the shallows.\nHenry Keller was a Cleveland painter and teacher with a gift for drawing animals. Painted in 1908, this picture catches a moment of alarm, with a second bird among the reeds. Broken strokes of blue and violet make the water shimmer.', [
    sp(0.62, 0.125, 0.06, 'Open bill', 'The goose cries out with its head raised high. It is orange.'),
    sp(0.126, 0.334, 0.08, 'Second bird', 'Another goose ducks its head in the shadow of the reeds.'),
    sp(0.736, 0.772, 0.1, 'Rippled water', 'Dabs of light and colour dance across the surface. It sparkles.'),
], ['Cleveland Museum of Art: Disturbed', 'https://clevelandart.org/art/1921.925'])
A('CMA147446', 'Blacksmiths', 'Two men shoe a white horse outside a weathered stone forge.\nÉmile Jacque was the son of the Barbizon painter Charles Jacque and, like him, painted rural life and animals. Smoke rises from the hot iron at the hoof, while a dark horse waits beside its companion and a spare wheel leans on the wall.', [
    sp(0.488, 0.686, 0.07, 'Farrier', 'A man bends to fit a shoe to the raised hoof.'),
    sp(0.844, 0.637, 0.07, 'Cart wheel', 'A large wooden wheel rests against the wall. It is unused.'),
    sp(0.660, 0.574, 0.08, 'White horse', 'The animal stands patiently while the work goes on. Its coat gleams.'),
], ['Cleveland Museum of Art: Blacksmiths', 'https://clevelandart.org/art/1973.184'])
A('CMA173242', 'A Philosopher', 'An old gentleman in a pink coat smiles over a small book in his library.\nWalter Gay was an American painter living in Paris, first known for figures in eighteenth-century costume and later for interiors. In this work of 1882 the powdered wig, pale stockings and carved panelling evoke an earlier age of leisure.', [
    sp(0.560, 0.385, 0.05, 'Smiling reader', 'He chuckles to himself over something on the page. He seems amused.'),
    sp(0.222, 0.72, 0.07, 'Crossed legs', 'White stockings and buckled shoes catch the light. He sits at ease.'),
    sp(0.563, 0.918, 0.06, 'Fallen books', 'Volumes lie forgotten on the floor beside him. They lie open.'),
], ['Cleveland Museum of Art: A Philosopher', 'https://clevelandart.org/art/1915.686'])
A('CMA108009', 'The Burgomaster', 'A weathered old man in a cap sits with a stick beside a white jug.\nAnto Carte was a Belgian painter who favoured clear outlines and solemn country people. Painted in 1924, this work gives its sitter the stillness of an early Flemish portrait. A figure of the Virgin under glass glows on the shelf behind.', [
    sp(0.696, 0.24, 0.07, 'Lined face', 'Deep creases and pale eyes record a long life. He sits very still.'),
    sp(0.512, 0.835, 0.08, 'White jug', 'The smooth vessel makes a bold shape in the foreground.'),
    sp(0.263, 0.198, 0.08, 'Virgin under glass', 'A small robed figure stands among paper flowers. It is carefully drawn.'),
], ['Cleveland Museum of Art: The Burgomaster', 'https://clevelandart.org/art/1925.631'])
A('CMA125246', 'Portrait of a Man', 'A young man with tousled hair stands with one hand on a table.\nSamuel Lovett Waldo was a busy New York portraitist who often worked with his partner William Jewett. This portrait of 1832 presents a confident sitter in a black coat and white waistcoat, with rosy cheeks and a lively, direct gaze.', [
    sp(0.521, 0.344, 0.07, 'Face', 'Bright cheeks and dark eyes give him a vigorous air.'),
    sp(0.521, 0.637, 0.06, 'Waistcoat', 'A row of small buttons runs down the white front.'),
    sp(0.753, 0.908, 0.05, 'Resting hand', 'His fingers touch the table beside some papers. He appears relaxed.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1947.206'])
A('CMA104168', 'The Rainbow, Achères-la-Forêt', 'A faint rainbow arches over a country road after rain.\nJean-Charles Cazin was a French painter prized for tender, muted landscapes. Painted in 1883 near the forest of Fontainebleau, this view shows stone cottages, a field of grain and piles of rubble under a sky still heavy with cloud. The colours are hushed.', [
    sp(0.488, 0.353, 0.07, 'Rainbow', 'A pale band of colour curves down behind the trees.'),
    sp(0.793, 0.529, 0.08, 'Cottages', 'Weathered stone houses line the right side of the road.'),
    sp(0.285, 0.832, 0.07, 'Stones', 'A heap of blocks and a shovel suggest work in progress.'),
], ['Cleveland Museum of Art: The Rainbow, Achères-la-Forêt', 'https://clevelandart.org/art/1922.328'])
A('CMA140331', 'Valley of the Sédelle at Pont Charraud, White Frost', 'Frost lies over a winding valley in shades of pink, blue and violet.\nArmand Guillaumin painted the Creuse region of central France again and again in his later years. In this canvas from the early 1900s two small walkers follow a path while the winter sun turns bare trees and hills into bright colour.', [
    sp(0.59, 0.672, 0.05, 'Walkers', 'Two dark figures make their way along the path. They are very small.'),
    sp(0.559, 0.299, 0.09, 'Bare trees', 'Rose and purple branches rise against the pale sky. Frost clings to them.'),
    sp(0.203, 0.448, 0.09, 'Misty slope', 'Cool blue strokes fill the depth of the valley. It recedes far away.'),
], ['Cleveland Museum of Art: Valley of the Sédelle at Pont Charraud, White Frost', 'https://clevelandart.org/art/1964.282'])
A('CMA150012', 'Studies of Ram Heads', 'Ten lively studies of horned heads are scattered across a plain grey ground.\nThis sheet of studies was painted in France during the eighteenth century by an artist whose name is uncertain. Each head is turned a different way, some with mouths open as if bleating, to serve as a store of models for later pictures.', [
    sp(0.153, 0.194, 0.07, 'Curling horn', 'Ridged horns spiral tightly beside the ear. It is boldly drawn.'),
    sp(0.386, 0.625, 0.08, 'Central head', 'A ram gazes down with half-closed eyes. Its horns curve widely.'),
    sp(0.651, 0.789, 0.07, 'Bleating', 'An open mouth shows one animal calling out. Its teeth just show.'),
], ['Cleveland Museum of Art: Studies of Ram Heads', 'https://clevelandart.org/art/1980.229'])
A('CMA150073', 'Self-Portrait with a Maulstick', 'A young painter with curly hair turns a fierce look from an oval shadow.\nHenri Regnault was one of the most promising French artists of his generation and won the Prix de Rome before dying in the war of 1870. Here, about 1863, he holds the padded stick that painters use to steady the hand.', [
    sp(0.452, 0.334, 0.07, 'Intense gaze', 'His eyes stare out with youthful seriousness. He seems proud and alert.'),
    sp(0.715, 0.626, 0.04, 'Maulstick', 'The round knob of the stick rises beside his hand.'),
    sp(0.351, 0.146, 0.08, 'Curls', 'Thick brown waves crown his forehead. They are loosely painted and thick.'),
], ['Cleveland Museum of Art: Self-Portrait with a Maulstick', 'https://clevelandart.org/art/1980.279'])
A('CMA173633', 'June Day', 'Sunlight filters through tall trees onto a still woodland stream.\nWilliam Trost Richards was an American painter admired for faithful detail and later for seascapes. In this picture of 1870 golden summer light softens the distance, while ferns, leaves and rocks in the foreground are described one by one. The mood is peaceful.', [
    sp(0.303, 0.835, 0.08, 'Still pool', 'The water mirrors the dark trunks and bright sky. It is very calm.'),
    sp(0.655, 0.271, 0.1, 'Sunlit leaves', 'Fine touches of gold pick out the foliage. They glow in the light.'),
    sp(0.328, 0.689, 0.06, 'Distant bridge', 'A low span is half hidden among the trees. It is easy to miss.'),
], ['Cleveland Museum of Art: June Day', 'https://clevelandart.org/art/1915.691'])
A('CMA148202', 'The White Mists of Keel', 'Clouds of white mist pour over a sharp headland above dark rocks.\nGrace Kelly was a Cleveland painter and critic. This work of 1929 shows the coast at Keel on Achill Island in Ireland. She simplifies cliffs, mist and shrubs into strong rolling shapes, limiting her colour mostly to greys and soft greens.', [
    sp(0.244, 0.255, 0.09, 'Headland', 'A grey wedge of cliff rises above the vapour. It looks massive.'),
    sp(0.529, 0.357, 0.08, 'Mist', 'Pale streams of cloud tumble down toward the sea. It hides the slopes.'),
    sp(0.386, 0.662, 0.09, 'Dark rocks', 'Blocky crags stand firm in the middle of the view.'),
], ['Cleveland Museum of Art: The White Mists of Keel', 'https://clevelandart.org/art/1929.1975'])
A('CMA173035', 'Imaginary View of Arnhem', 'A stone bridge spans a canal beneath a golden evening sky and church towers.\nGeorge Andries Roth was a Dutch painter of landscapes and town views. Made in the late 1830s, this scene borrows the name of Arnhem but freely composes its buildings, following the tradition of earlier Dutch masters.', [
    sp(0.533, 0.553, 0.07, 'Church tower', 'A tall spire rises beyond the gabled roofs. It dominates the skyline.'),
    sp(0.451, 0.762, 0.08, 'Bridge', 'A single broad arch carries the road across the water.'),
    sp(0.451, 0.887, 0.06, 'Dogs', 'Two dogs meet on the cobbles in the foreground. They seem to play.'),
], ['Cleveland Museum of Art: Imaginary View of Arnhem', 'https://clevelandart.org/art/1938.2958'])
A('CMA125090', 'Portrait of Mr. C.', 'A man with a drooping moustache bends over small work in his hands.\nMax Bohm was born in Cleveland and spent much of his career in Europe, painting fishermen and family subjects. In this portrait of the early 1890s the sitter does not pose but concentrates, his face and shirt emerging from deep shadow.', [
    sp(0.597, 0.271, 0.07, 'Bent head', 'His lowered eyes show complete absorption in the task. He does not look up.'),
    sp(0.543, 0.72, 0.06, 'Busy hands', 'Both hands meet around the object he is working. They move with care.'),
    sp(0.271, 0.522, 0.09, 'Loose shirt', 'Broad grey strokes describe the soft folds of cloth. It hangs open.'),
], ['Cleveland Museum of Art: Portrait of Mr. C.', 'https://clevelandart.org/art/1946.70'])
A('CMA136275', 'The Road to the Sea', 'Riders on donkeys pass along a shore beneath a stormy sunset sky.\nHenry Keller often travelled abroad and brought strong southern colour back to Cleveland. In this work of 1923 the procession moves past a fountain and a gnarled tree, while a seated woman waits beside a heap of fruit.', [
    sp(0.293, 0.367, 0.07, 'Riders', 'Figures sway along on their small patient mounts. They travel in line.'),
    sp(0.304, 0.778, 0.07, 'Fruit', 'Bright baskets and jars sit on the ground. They add bright colour.'),
    sp(0.692, 0.468, 0.05, 'Fountain', 'A stone basin stands against the distant blue water. It stands dry and tall.'),
], ['Cleveland Museum of Art: The Road to the Sea', 'https://clevelandart.org/art/1960.165'])
A('CMA157433', 'Minnie Willard', "A little girl in a peach dress stands stiffly with her hands clasped.\nArchibald Willard, an Ohio painter, is best known for The Spirit of '76. This portrait of the 1860s shows Minnie Willard before an invented landscape with a column and a lake. Crisp black trimming zigzags round the hem.", [
    sp(0.535, 0.131, 0.06, 'Solemn face', 'Her serious eyes look straight out from smooth parted hair.'),
    sp(0.554, 0.511, 0.05, 'Clasped hands', 'Small fingers are laced together at her waist. She waits patiently.'),
    sp(0.231, 0.95, 0.05, 'Apples', 'Two pieces of fruit lie on the ground by her boots.'),
], ['Cleveland Museum of Art: Minnie Willard', 'https://clevelandart.org/art/1994.285'])
A('CMA159231', 'Mrs. Pearson', 'A woman in a huge yellow bonnet and matching scarf smiles faintly.\nPieter Christoffel Wonder was a Dutch painter who worked for some years in England. In this small portrait of about 1837 he relishes the ribbons, lace frills and tight brown curls. The sitter is possibly Sarah Thompson Pearson.', [
    sp(0.488, 0.397, 0.07, 'Face', 'A calm smile and pink cheeks give her a kindly look.'),
    sp(0.731, 0.188, 0.08, 'Yellow ribbons', 'Glossy bows fan out on either side of her head.'),
    sp(0.447, 0.73, 0.05, 'Scarf', 'A long band of yellow silk hangs over the dark dress.'),
], ['Cleveland Museum of Art: Mrs. Pearson', 'https://clevelandart.org/art/1995.47'])
A('CMA159232', 'Charles Thompson', 'A grey-haired gentleman sits with one hand on an open book.\nPieter Christoffel Wonder painted this carefully finished portrait about 1818. The sitter turns toward the viewer from his table with a mild, shrewd look. Shelves of books, a yellow waistcoat and a black hat complete a picture of settled comfort.', [
    sp(0.504, 0.292, 0.07, 'Face', 'Bright eyes and a ruddy complexion suggest good humour. He looks friendly.'),
    sp(0.18, 0.783, 0.07, 'Open book', 'His fingers hold the page where he stopped reading. It lies flat.'),
    sp(0.504, 0.48, 0.05, 'Yellow waistcoat', 'A warm patch of colour shows beneath the dark coat.'),
], ['Cleveland Museum of Art: Charles Thompson', 'https://clevelandart.org/art/1995.48'])
A('CMA101471', 'Early Spring, California', 'Slender eucalyptus trees rise above green hills with snowy peaks beyond.\nEdward Butler was a Chicago businessman who took up painting seriously and often worked in California. This canvas of 1918 uses clear bright colour to show the brief season when winter rain has turned the slopes green. The air looks crisp.', [
    sp(0.742, 0.364, 0.08, 'Eucalyptus', 'Tall pale trunks carry tufts of foliage into the sky.'),
    sp(0.254, 0.351, 0.07, 'Snowy peak', 'A white summit stands above violet ridges. Snow still lingers.'),
    sp(0.285, 0.857, 0.1, 'Green slopes', 'Fresh grass rolls down toward the valley floor. They look fresh and soft.'),
], ['Cleveland Museum of Art: Early Spring, California', 'https://clevelandart.org/art/1920.262'])
A('CMA159503', 'Shepherdess with Sheep', 'A woman knits as her sheep graze at the edge of a wood.\nCharles Jacque was a member of the Barbizon group and was especially admired for painting sheep. In this work of about 1876 the thick wool of the nearest ewe is built up with heavy paint, while the shepherdess stands quietly behind.', [
    sp(0.386, 0.342, 0.06, 'Shepherdess', 'She keeps her hands busy with needles while watching. She looks content.'),
    sp(0.61, 0.64, 0.09, 'Woolly ewe', 'The large animal lowers its head toward another. Its fleece is shaggy.'),
    sp(0.285, 0.61, 0.05, 'Lamb', 'A pale young sheep stands near its keeper. It grazes too.'),
], ['Cleveland Museum of Art: Shepherdess with Sheep', 'https://clevelandart.org/art/1996.273'])
A('CMA168471', 'View of the Port of Saint-Valéry-sur-Somme', 'Sailing ships are moored along a quiet river under a sky full of clouds.\nEugène Boudin was a pioneer of painting outdoors and an early teacher of Monet. Painted in 1891, this view of a small port in northern France gives much of its space to the changing sky, rendered in fresh grey and blue.', [
    sp(0.854, 0.542, 0.07, 'Masts', 'Tall rigging rises from the vessels at the quay. Flags fly there.'),
    sp(0.549, 0.214, 0.1, 'Changeable sky', 'Loose white masses sail across the upper half. They seem to drift past.'),
    sp(0.285, 0.898, 0.07, 'Water birds', 'A scatter of small dark marks dots the near shallows.'),
], ['Cleveland Museum of Art: View of the Port of Saint-Valéry-sur-Somme', 'https://clevelandart.org/art/2010.23'])
A('CMA106958', 'An October Day', 'Deep blue waves roll toward the viewer under a pale, hazy sky.\nFrank Rehn was an American painter known for pictures of the open sea. In this undated work from before 1915 there is no ship or shore, only the heave of the water, with crests breaking white in thick strokes of paint.', [
    sp(0.224, 0.55, 0.08, 'Breaking crest', 'A curl of white foam tops one of the swells.'),
    sp(0.549, 0.791, 0.09, 'Deep troughs', 'Dark blue hollows give the waves their weight. They shift and roll.'),
    sp(0.427, 0.138, 0.09, 'Hazy light', 'A soft glow spreads through the thin clouds above. It softens the horizon.'),
], ['Cleveland Museum of Art: An October Day', 'https://clevelandart.org/art/1924.963'])
A('CMA103625', 'Diving Cormorant', 'A black cormorant arrows through the water of a glass tank.\nOtto Bacher was an American painter and etcher who had a lively interest in design. In this unusual work of 1900 the tank is seen straight on, so that one bird swims below the surface while another sits above, and windows are reflected in the glass.', [
    sp(0.458, 0.431, 0.08, 'Diver', 'The stretched neck and beak point the way forward. It swims fast.'),
    sp(0.132, 0.185, 0.07, 'Perched bird', 'A second cormorant watches from above the waterline. It rests in the air.'),
    sp(0.508, 0.862, 0.09, 'Gravel', 'A bed of small pale stones lines the bottom. It glints faintly.'),
], ['Cleveland Museum of Art: Diving Cormorant', 'https://clevelandart.org/art/1921.571'])
A('CMA108445', 'Still Life', 'A yellow bowl, a brown jug and red apples rest on a white cloth.\nAdam Lehr was a Cleveland painter with a taste for simple, solid arrangements. Painted in 1923, this still life balances round forms against a softly patterned green wall. Light from the left models each vessel and fruit with calm clarity.', [
    sp(0.285, 0.598, 0.09, 'Yellow bowl', 'The wide glazed vessel anchors the left of the group.'),
    sp(0.661, 0.646, 0.08, 'Apples', 'Several are piled on a plate while one sits apart.'),
    sp(0.62, 0.293, 0.07, 'Brown jug', 'A tall shiny pitcher rises behind the fruit. It catches gleams of light.'),
], ['Cleveland Museum of Art: Still Life', 'https://clevelandart.org/art/1926.165'])
A('CMA136692', 'Natural Bridge, Sorrento', 'A rocky arch spans a green inlet on the coast near Naples.\nWilliam Stanley Haseltine was an American who spent much of his life in Italy and became known for exact studies of coastal rock. In this work of 1856 warm volcanic stone stands against a still grey sea and hazy mountains.', [
    sp(0.498, 0.721, 0.08, 'Arch', 'Water glints through the narrow opening in the cliff. It is narrow.'),
    sp(0.386, 0.338, 0.05, 'Distant ship', 'A small vessel rests on the calm sea. It has tall masts.'),
    sp(0.773, 0.206, 0.09, 'Far mountains', 'Blue slopes fade into the haze along the bay. They are faint.'),
], ['Cleveland Museum of Art: Natural Bridge, Sorrento', 'https://clevelandart.org/art/1961.228'])
A('CMA157242', 'Mary Ward Betts', 'A young woman in white leans beside a great stone urn.\nHenry Inman was one of the most admired portrait painters in New York in the 1830s. His sitter wears her hair in looped braids and ringlets, with a teal wrap slipping from her arm. A cloudy sky and foliage make an elegant setting.', [
    sp(0.524, 0.306, 0.07, 'Face', 'A gentle smile and smooth skin are delicately modelled. She looks composed.'),
    sp(0.433, 0.835, 0.05, 'Cameo bracelet', 'A gold band with a carved stone circles her wrist.'),
    sp(0.092, 0.209, 0.07, 'Stone urn', 'The carved vessel rises at her side. It is richly carved.'),
], ['Cleveland Museum of Art: Mary Ward Betts', 'https://clevelandart.org/art/1994.116.2'])
A('CMA169765', 'Madame Nicolas Louis Faret', 'A young woman in a green dress with a white ruff looks brightly forward.\nMartin Drölling was a French painter of intimate genre scenes and portraits. Made in 1812, this likeness records the fashions of the Napoleonic years, with a high waist, puffed sleeves and hair dressed in small curls over the forehead.', [
    sp(0.474, 0.334, 0.07, 'Face', 'Clear eyes and rosy cheeks give her a fresh expression. They stand crisp.'),
    sp(0.639, 0.526, 0.08, 'Ruff', 'Layers of sheer white frills circle her shoulders. They stand crisp and very white.'),
    sp(0.474, 0.157, 0.07, 'Curls', 'Glossy ringlets are piled and arranged with care. They frame her face.'),
], ['Cleveland Museum of Art: Madame Nicolas Louis Faret', 'https://clevelandart.org/art/2011.71.2'])
A('CMA170735', 'Portrait of a Lady', 'A woman in a striped gown sits within a painted oval, meeting our eyes.\nJohann Heinrich Neumann was a German portrait painter active through much of the nineteenth century. This work of 1874 records dark ribbons, a lace collar, a long chain and a coral bracelet with patient clarity. Nothing distracts from her.', [
    sp(0.492, 0.303, 0.07, 'Face', 'Her calm and serious look holds the viewer. She sits very upright.'),
    sp(0.181, 0.814, 0.05, 'Bracelet', 'Red beads encircle the wrist at the lower left. It adds warm colour.'),
    sp(0.467, 0.803, 0.05, 'Watch chain', 'A long gold chain loops down the bodice. It glints softly.'),
], ['Cleveland Museum of Art: Portrait of a Lady', 'https://clevelandart.org/art/2013.256'])
A('CMA170740', 'Judge in Red Robe', 'A man in scarlet robes sits back in a carved chair in a shadowy room.\nAdolphe Steinheil was a French painter of small and highly finished figure subjects. In this work of about 1890 a shaft of light falls on the floor and catches the rich red cloth, while books and a patterned table cover sit nearby.', [
    sp(0.419, 0.282, 0.06, 'Face', 'He tilts his head back with a weary, distant look.'),
    sp(0.359, 0.689, 0.09, 'Scarlet robe', 'Deep folds of red dominate the dim interior. They fill the chair.'),
    sp(0.314, 0.95, 0.06, 'Patch of sunlight', 'A bright square of light lies on the floor. It breaks the gloom.'),
], ['Cleveland Museum of Art: Judge in Red Robe', 'https://clevelandart.org/art/2013.260'])
A('CMA104197', 'Murol in the Snow', 'Snow covers the roofs of a village below a ruined castle.\nVictor Charreton was a French painter from the Auvergne who became known for winter scenes. In this view of about 1920 violet, rose and cream enliven the whiteness, and bare young trees make thin dark strokes across the slope.', [
    sp(0.214, 0.085, 0.08, 'Castle ruin', 'A broken stronghold crowns the hill above. It overlooks everything.'),
    sp(0.854, 0.318, 0.09, 'Snowy roof', 'A tall house with green shutters stands at the right.'),
    sp(0.203, 0.611, 0.09, 'Village houses', 'Steep white roofs step down the lane. They huddle closely together.'),
], ['Cleveland Museum of Art: Murol in the Snow', 'https://clevelandart.org/art/1922.358'])
A('CMA157241', 'Frederic Betts', 'A man in a black coat sits with a book closed around his finger.\nHenry Inman painted this portrait in the 1830s as a companion to one of Mary Ward Betts. The sitter settles easily into a red upholstered chair, with a stone pillar and cloudy sky behind him, looking pleasant and assured.', [
    sp(0.475, 0.261, 0.07, 'Face', 'A slight smile and ruddy cheeks give him an amiable air.'),
    sp(0.62, 0.929, 0.07, 'Book', 'His finger marks a place between the pages. He has paused reading.'),
    sp(0.132, 0.897, 0.06, 'Red chair', 'A scarlet arm rest glows at the lower left. It is richly coloured.'),
], ['Cleveland Museum of Art: Frederic Betts', 'https://clevelandart.org/art/1994.116.1'])
A('CMA169764', 'Nicolas Louis Faret', 'A young man with dark tousled hair turns to look straight out.\nMartin Drölling painted this portrait in 1812 as a companion to the likeness of his wife. Curls, long side whiskers, a high white collar and a knotted cravat follow the fashion of the day, set against a plain brown wall.', [
    sp(0.47, 0.344, 0.07, 'Face', 'A ruddy complexion and lively eyes make him seem present.'),
    sp(0.527, 0.553, 0.07, 'Cravat', 'The elaborate white knot is painted with crisp edges. It is very neat.'),
    sp(0.883, 0.799, 0.06, 'Name and date', 'Small script records the painter and the year. It is written in red.'),
], ['Cleveland Museum of Art: Nicolas Louis Faret', 'https://clevelandart.org/art/2011.71.1'])

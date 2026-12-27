# Batch 216: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET49074', 'Plum Blossoms', 'Angular plum branches covered with small open flowers cross a pale sheet beside lines of calligraphy.\nXiang Shengmo painted this leaf in 1639. Using only ink, he outlines each blossom and lets wet grey washes build the rough old wood, so that new life and great age sit side by side on one branch.', [
    sp(0.604, 0.547, 0.08, 'Open flowers', 'Five petalled flowers are drawn with fine circling lines in this painted scene.'),
    sp(0.795, 0.689, 0.09, 'Old branch', 'A thick grey limb bends across the lower part on the painted surface.'),
    sp(0.172, 0.198, 0.09, 'Poem', 'Flowing characters and red seals fill the upper left within the whole picture.'),
], ['Metropolitan Museum of Art: Plum Blossoms', 'https://www.metmuseum.org/art/collection/search/49074'])
A('MET51750', 'Tartar Officer with Blonde Lady', 'A man in a long robe leans close to a fair-haired woman while two slender dogs play at their feet.\nThis Chinese painting of the nineteenth century is unsigned. Soft rose, green and red set the couple against plain silk, and a potted tree on a tall stand and a garden stool suggest the setting with great economy.', [
    sp(0.476, 0.219, 0.07, 'Couple', 'Their heads tilt together as she points to something in this painted scene.'),
    sp(0.167, 0.856, 0.07, 'Dogs', 'Two thin hounds tumble together on the bare ground on the painted surface.'),
    sp(0.856, 0.125, 0.08, 'Potted tree', 'A small flowering tree grows from a pale raised pot.'),
], ['Metropolitan Museum of Art: Tartar Officer with Blonde Lady', 'https://www.metmuseum.org/art/collection/search/51750'])
A('MET40094', 'Nomads Hunting with Falcons', 'A band of riders pauses on a wide empty plain while one horseman gallops far off beyond them.\nThis round fan painting is attributed to Chen Juzhong, who worked in China in the early thirteenth century. Tiny figures, keenly observed, are scattered across darkened silk to give a strong sense of open northern country.', [
    sp(0.203, 0.709, 0.09, 'Riders', 'A close group on horseback waits at the left within the whole picture.'),
    sp(0.651, 0.383, 0.06, 'Galloping rider', 'A lone horseman races across the distant ground in this painted scene.'),
    sp(0.712, 0.72, 0.07, 'Companions', 'Two more mounted hunters turn their horses at the right.'),
], ['Metropolitan Museum of Art: Nomads Hunting with Falcons', 'https://www.metmuseum.org/art/collection/search/40094'])
A('MET36168', 'Bamboo and Tree on a Rocky Height', 'Feathery bamboo and a leaning pale pink tree crown a steep ridge of layered rock.\nDu Xiang, active in China in the later nineteenth century, painted this leaf after the manner of earlier masters. Rippling contour lines and clusters of dark dots give the hill a lively, almost flowing shape.', [
    sp(0.268, 0.441, 0.08, 'Bamboo', 'Sharp dark leaves fan out from slender stems on the painted surface.'),
    sp(0.617, 0.543, 0.09, 'Ridge', 'Heaped ink dots mark the summit of the rocky slope.'),
    sp(0.728, 0.157, 0.07, 'Pink tree', 'A twisting trunk in soft rose climbs to the top.'),
], ['Metropolitan Museum of Art: Bamboo and Tree on a Rocky Height', 'https://www.metmuseum.org/art/collection/search/36168'])
A('MET51405', 'Parrot on a Blossoming Branch', 'A bright green parrot with a red breast perches on a branch of white and violet blossom.\nThis Chinese fan painting is unsigned. Each feather is laid in with patient care, and the rich colour of the bird stands out against warm brown silk, while the thin flowering twigs reach gently toward both sides.', [
    sp(0.498, 0.25, 0.07, 'Head', 'A dark cap and curved beak crown the alert bird.'),
    sp(0.539, 0.501, 0.09, 'Green plumage', 'Fine scalloped strokes describe the wing and back within the whole picture.'),
    sp(0.376, 0.719, 0.09, 'Open flowers', 'Clusters of pale flowers open along the lower branch in this painted scene.'),
], ['Metropolitan Museum of Art: Parrot on a Blossoming Branch', 'https://www.metmuseum.org/art/collection/search/51405'])
A('MET57222', 'Crow on a Tree', 'A crow sits high on a twisted old trunk painted in glossy shades of brown.\nShibata Zeshin was trained in both painting and lacquer, and this album leaf shows the second skill. Thick lacquer dragged across paper catches every turn of the bark, and a gold border frames the simple, powerful shape.', [
    sp(0.469, 0.133, 0.07, 'Crow', 'The bird perches with its head tucked at the top.'),
    sp(0.709, 0.479, 0.09, 'Trunk', 'Streaked brown lacquer models the gnarled wood on the painted surface.'),
    sp(0.350, 0.853, 0.08, 'Twigs', 'Small leafy sprays spread from the base of the tree.'),
], ['Metropolitan Museum of Art: Crow on a Tree', 'https://www.metmuseum.org/art/collection/search/57222'])
A('MET51838', 'A Pair of Water Birds', 'Two plump water birds rest on a mossy bank among red flowers and tall plumed grasses.\nThis leaf comes from a nineteenth century Chinese album of birds. Painted in crisp, jewel-like colour of the kind made for buyers from abroad, it records feathers, petals and seed heads with cheerful exactness.', [
    sp(0.543, 0.569, 0.08, 'Upright bird', 'One bird lifts its head and looks to the left.'),
    sp(0.741, 0.377, 0.08, 'Red flowers', 'A clump of red blooms rises behind the pair within the whole picture.'),
    sp(0.125, 0.236, 0.08, 'Grasses', 'Feathery purple heads arch over the water at left in this painted scene.'),
], ['Metropolitan Museum of Art: A Pair of Water Birds', 'https://www.metmuseum.org/art/collection/search/51838'])
A('MET44569', 'Clouds and Spring Trees at Dusk', 'Pine and leafy trees stand beside a path while soft mountains fade into bands of evening mist.\nGu Yun painted this leaf in 1888. Short, broken touches of ink build foliage and rock, and pale washes leave broad passages of paper to glow like cloud, giving the scene a calm twilight air.', [
    sp(0.732, 0.611, 0.09, 'Spring trees', 'Tall trunks with brushed needles gather on the right bank.'),
    sp(0.325, 0.37, 0.1, 'Mist', 'Unpainted paper drifts like cloud between the slopes on the painted surface.'),
    sp(0.6, 0.142, 0.07, 'Inscription', 'The title and dedication are written in neat columns within the whole picture.'),
], ['Metropolitan Museum of Art: Clouds and Spring Trees at Dusk', 'https://www.metmuseum.org/art/collection/search/44569'])
A('MET51411', 'Finch among Red Berries', 'A round little bird hides among broad green leaves and small red fruit on a fan of golden brown silk.\nThe Chinese painter is unidentified. Leaves turn this way and that, showing light and dark sides, and the bright berries lead the eye around the circle to the quiet bird at the heart of the cluster.', [
    sp(0.305, 0.484, 0.07, 'Bird', 'Its thick pale beak peeps out between the leaves in this painted scene.'),
    sp(0.453, 0.741, 0.08, 'Red fruit', 'Glossy berries hang in pairs from slender stalks on the painted surface.'),
    sp(0.4, 0.198, 0.09, 'Green foliage', 'Deep green leaves with fine veins spread across the top.'),
], ['Metropolitan Museum of Art: Finch among Red Berries', 'https://www.metmuseum.org/art/collection/search/51411'])
A('MET54611', 'Flock of Crows at Dawn', 'Dozens of crows gather in the bare crown of a great tree as a red sun rises behind the pines.\nKawanabe Kyosai painted this album leaf around 1887. Each tiny bird is a quick dab of ink, while the lace of twigs is drawn with astonishing patience, so that the whole tree seems to stir with waking life.', [
    sp(0.425, 0.180, 0.08, 'Crows', 'Black birds settle thickly among the upper branches within the whole picture.'),
    sp(0.307, 0.747, 0.06, 'Rising sun', 'A soft red disc glows low behind the trees in this painted scene.'),
    sp(0.614, 0.811, 0.09, 'Trunk', 'The knotted pale trunk rises through the centre on the painted surface.'),
], ['Metropolitan Museum of Art: Flock of Crows at Dawn', 'https://www.metmuseum.org/art/collection/search/54611'])
A('MET51540', 'Portrait of Emperor Wen of Sui', 'A bearded ruler sits cross-legged on a low carried platform with two court ladies standing behind.\nThis Chinese painting by an unidentified artist shows the founder of the Sui dynasty, who reigned in the late sixth century. Calm outlines and muted colour follow an old tradition of imagining the great rulers of the past.', [
    sp(0.448, 0.255, 0.07, 'Emperor', 'He gazes sideways with a long beard and tall headdress.'),
    sp(0.627, 0.318, 0.08, 'Attendants', 'Two women follow with quiet, attentive faces within the whole picture.'),
    sp(0.235, 0.713, 0.09, 'Platform', 'A red frame with curved openings supports the seated figure.'),
], ['Metropolitan Museum of Art: Portrait of Emperor Wen of Sui', 'https://www.metmuseum.org/art/collection/search/51540'])
A('MET54733', 'A Swallow in the Rain', 'A swallow darts downward through slanting rain beside a hanging spray of maple leaves.\nOkada Baison painted this album leaf around 1891. Broad diagonal washes on silk make the downpour almost audible, and the sharp dark wings and touch of red at the throat bring the bird forward out of the grey.', [
    sp(0.735, 0.394, 0.09, 'Swallow', 'Its forked tail and long wings cut through the air.'),
    sp(0.211, 0.501, 0.09, 'Maple leaves', 'Dusky red leaves droop wetly from the left in this painted scene.'),
    sp(0.805, 0.159, 0.08, 'Rain', 'Pale slanting streaks sweep across the upper silk on the painted surface.'),
], ['Metropolitan Museum of Art: A Swallow in the Rain', 'https://www.metmuseum.org/art/collection/search/54733'])
A('MET36109', 'Votive Painting of a Chinese Lion', 'A green and orange lion strides beneath a blossoming peony branch on a painted wooden board.\nThis Japanese votive picture is dated 1649. Such boards were hung as offerings, and the bold outlines, bright paint and lines of writing were meant to be seen at once and to carry a wish.', [
    sp(0.376, 0.555, 0.08, "Lion's head", 'Staring eyes and bared teeth give a fierce but lively face.'),
    sp(0.702, 0.362, 0.09, 'Flaming tail', 'The orange tail curls upward like a fire within the whole picture.'),
    sp(0.254, 0.181, 0.08, 'Peony', 'A large orange flower hangs from the bough above in this painted scene.'),
], ['Metropolitan Museum of Art: Votive Painting of a Chinese Lion', 'https://www.metmuseum.org/art/collection/search/36109'])
A('MET36101', 'Winter Landscape with Herd Boys', 'Buffalo and their herders rest on a snowy slope below bare trees, a distant house and pale blue peaks.\nYang Jin painted this hanging scroll in 1726. Very fine lines and cool washes convey crisp winter air, and a winding path leads the eye from the animals in the foreground up to the far mountains.', [
    sp(0.465, 0.803, 0.07, 'Herder', 'A small figure sits among the resting buffalo on the painted surface.'),
    sp(0.628, 0.459, 0.07, 'House', 'Roofs nestle among leafless trees across the water within the whole picture.'),
    sp(0.326, 0.23, 0.07, 'Snow peaks', 'Faint blue summits rise above the mist in this painted scene.'),
], ['Metropolitan Museum of Art: Winter Landscape with Herd Boys', 'https://www.metmuseum.org/art/collection/search/36101'])
A('MET54677', 'Lake and Mountains', 'Rounded peaks float above mist while a dark pine covered headland reaches into still water.\nHashimoto Gaho painted this album leaf between about 1885 and 1889. Smooth gradations of grey ink melt the far hills into the silk, and a few crisp accents mark the boats and trees near at hand.', [
    sp(0.335, 0.330, 0.1, 'Far peaks', 'Soft domed mountains fade upward into haze on the painted surface.'),
    sp(0.701, 0.715, 0.09, 'Headland', 'Dark pines crowd a rocky point in the water within the whole picture.'),
    sp(0.263, 0.843, 0.07, 'Boats', 'Tiny craft lie moored near the left shore in this painted scene.'),
], ['Metropolitan Museum of Art: Lake and Mountains', 'https://www.metmuseum.org/art/collection/search/54677'])
A('MET54743', 'Three Fish in Flowing Water', 'Three slender striped fish swim upstream through softly rippling water on pale silk.\nSeki Shuko painted this album leaf around 1890. Silvery greys model the rounded bodies, and long wavering strokes suggest the current, so that the slanting fish appear to move with an easy, effortless rhythm. It is a picture to linger over.', [
    sp(0.329, 0.693, 0.09, 'Lowest fish', 'The largest fish noses down toward the left corner on the painted surface.'),
    sp(0.350, 0.308, 0.08, 'Small fish', 'A young companion leads at the top within the whole picture.'),
    sp(0.839, 0.886, 0.06, 'Seals', "Red seals sit beneath the painter's signature in this painted scene."),
], ['Metropolitan Museum of Art: Three Fish in Flowing Water', 'https://www.metmuseum.org/art/collection/search/54743'])
A('MET75166', 'Egret on a Tree Stump', 'A small white egret huddles on a dark forked stump set within a pale fan on flecked gold.\nShibata Zeshin painted this album leaf in the late nineteenth century. The single white shape against near black wood shows how much he could say with very little, leaving the rest of the fan in silence.', [
    sp(0.318, 0.435, 0.06, 'Egret', 'The white bird draws its neck close into its body.'),
    sp(0.266, 0.630, 0.08, 'Stump', 'A broken trunk in deep ink forks beneath it on the painted surface.'),
    sp(0.721, 0.474, 0.09, 'Empty fan', 'Most of the paper is left bare around the bird.'),
], ['Metropolitan Museum of Art: Egret on a Tree Stump', 'https://www.metmuseum.org/art/collection/search/75166'])
A('MET53013', 'Scenes from The Tale of the Heike', 'Golden clouds part to show rivers, bridges, palace roofs and small processions across a folding screen.\nThis Japanese screen of the early seventeenth century illustrates two episodes from The Tale of the Heike, the story of Lady Kogo and an imperial visit to Ohara. The viewer peers down through the clouds like a passing bird.', [
    sp(0.437, 0.502, 0.07, 'Procession', 'Small figures gather near the middle of the landscape within the whole picture.'),
    sp(0.244, 0.436, 0.08, 'Bridge', 'A long span crosses the deep blue water in this painted scene.'),
    sp(0.834, 0.567, 0.07, 'Dwellings', 'Rooftops and fences appear between the gilded clouds on the painted surface.'),
], ['Metropolitan Museum of Art: Scenes from The Tale of the Heike', 'https://www.metmuseum.org/art/collection/search/53013'])
A('MET51389', 'Myna Bird on a Loquat Branch', "A glossy black myna leans from a branch heavy with broad leaves and pale golden loquats.\nThis Chinese fan painting is unsigned. The bird's scaled plumage, the veins of each leaf and the clustered fruit are all observed closely, with the dark body forming a strong centre against brown silk.", [
    sp(0.478, 0.304, 0.07, 'Head', 'A tufted crest and pale bill mark the watchful bird.'),
    sp(0.732, 0.664, 0.09, 'Loquats', 'Round fruit cluster thickly at the lower right within the whole picture.'),
    sp(0.498, 0.642, 0.08, 'Green foliage', 'Long serrated leaves fan out below the perch in this painted scene.'),
], ['Metropolitan Museum of Art: Myna Bird on a Loquat Branch', 'https://www.metmuseum.org/art/collection/search/51389'])
A('MET75160', 'Grasses and Wooden Clappers', 'Long grass blades bend beneath a set of wooden clappers strung across the top of a pale fan.\nShibata Zeshin painted this album leaf in the late nineteenth century. Such clappers were hung in fields to scare away birds, and here they become an elegant pattern above the delicate leaves and tiny flowers.', [
    sp(0.467, 0.242, 0.08, 'Clappers', 'Slim wooden slats hang together and would rattle in wind.'),
    sp(0.254, 0.557, 0.08, 'Grasses', 'Narrow leaves arch and cross in green and brown on the painted surface.'),
    sp(0.286, 0.753, 0.05, 'Seal', 'A small red seal sits among the stems within the whole picture.'),
], ['Metropolitan Museum of Art: Grasses and Wooden Clappers', 'https://www.metmuseum.org/art/collection/search/75160'])
A('MET45231', 'Rose Mallow and Sparrows', 'Pink rose mallows bloom among broad green leaves as two small birds flutter down from above.\nKatsukawa Shunsho, best known for prints of actors, painted this in eighteenth century Japan. The tall narrow format lets the flowers climb from the bottom while the birds are given open space to fly.', [
    sp(0.448, 0.553, 0.07, 'Open flower', 'A large pink bloom turns its face to the viewer.'),
    sp(0.647, 0.355, 0.06, 'Sparrows', 'The pair twist in flight toward the blossoms in this painted scene.'),
    sp(0.473, 0.772, 0.08, 'Green foliage', 'Deep green lobed leaves spread across the lower part on the painted surface.'),
], ['Metropolitan Museum of Art: Rose Mallow and Sparrows', 'https://www.metmuseum.org/art/collection/search/45231'])
A('MET51739', 'Birds on a Fruit Branch', 'Two small birds with rosy breasts lean together to peck at fruit among ivy-like leaves.\nThis Chinese album leaf is unsigned. Though the silk has browned and the colours have softened, the close pairing of the heads and the delicate claws still make a tender, attentive picture of shared life.', [
    sp(0.466, 0.449, 0.08, 'Left bird', 'It dips its head toward the cluster between them within the whole picture.'),
    sp(0.635, 0.553, 0.08, 'Right bird', 'Its round pink breast faces the viewer in this painted scene.'),
    sp(0.762, 0.094, 0.07, 'Seal', "A large red collector's seal marks the upper corner on the painted surface."),
], ['Metropolitan Museum of Art: Birds on a Fruit Branch', 'https://www.metmuseum.org/art/collection/search/51739'])
A('MET51660', 'Hollyhocks and Cats', 'Two fluffy cats rest beneath tall flowering hollyhocks while butterflies drift overhead.\nThis Chinese fan painting is unsigned. Soft brushed fur contrasts with the clear outlines of leaves and petals, and the upward climb of the plant balances the two animals gathered quietly on the ground below. The longer one looks, the more appears.', [
    sp(0.235, 0.72, 0.08, 'Seated cat', 'A spotted cat sits and gazes out at us within the whole picture.'),
    sp(0.665, 0.835, 0.06, 'Second cat', 'A smaller white companion crouches to the right in this painted scene.'),
    sp(0.352, 0.261, 0.07, 'Butterfly', 'One butterfly hovers beside the flowering stems on the painted surface.'),
], ['Metropolitan Museum of Art: Hollyhocks and Cats', 'https://www.metmuseum.org/art/collection/search/51660'])
A('MET62002', 'Guan Yu', 'The red-faced hero Guan Yu stands among billowing pink and green clouds with two companions.\nThis Chinese painting dates to about 1700. Guan Yu, a general of the third century, came to be honoured as a god of loyalty. His long beard, great halberd and green robe make him instantly recognisable.', [
    sp(0.571, 0.49, 0.07, 'Guan Yu', 'He strokes his long beard with calm authority within the whole picture.'),
    sp(0.442, 0.23, 0.08, 'Halberd', 'The broad curved blade rises above the group in this painted scene.'),
    sp(0.276, 0.605, 0.08, 'Companions', 'Attendants in armour and red stand close at his side.'),
], ['Metropolitan Museum of Art: Guan Yu', 'https://www.metmuseum.org/art/collection/search/62002'])
A('MET54711', 'River Scene with Rocky Hills', 'A boatman poles past wooded rocks on a broad river that fades toward misty hills.\nKawabata Gyokusho painted this album leaf around 1890. He joins traditional brushwork with a clear sense of depth, using pale blues and greens so that the water recedes convincingly under an evening sky. It is a picture to linger over.', [
    sp(0.295, 0.847, 0.07, 'Boat', 'A man stands in the narrow craft near the rocks.'),
    sp(0.430, 0.511, 0.09, 'Rock island', 'A steep outcrop with pines rises from the water on the painted surface.'),
    sp(0.891, 0.569, 0.09, 'Pines', 'Twisted trees cling to the cliff at the right within the whole picture.'),
], ['Metropolitan Museum of Art: River Scene with Rocky Hills', 'https://www.metmuseum.org/art/collection/search/54711'])
A('MET48925', 'Hollyhocks', 'Tall stems of white hollyhocks rise in ranks against a golden two panel screen.\nThis Japanese screen of the seventeenth century has no recorded painter. Flat dark leaves and raised white blooms make a rich repeating pattern, while a broad dark area at the lower right suggests a fence or bank.', [
    sp(0.224, 0.291, 0.09, 'White blooms', 'Ruffled flowers open up the length of the stems in this painted scene.'),
    sp(0.753, 0.755, 0.1, 'Dark panel', 'A broad shadowed block interrupts the lower growth on the painted surface.'),
    sp(0.895, 0.174, 0.07, 'Gold ground', 'Squares of gold leaf shimmer behind the plants within the whole picture.'),
], ['Metropolitan Museum of Art: Hollyhocks', 'https://www.metmuseum.org/art/collection/search/48925'])
A('MET54703', 'Eagle in a Tree', "A large bird of prey grips a sloping pine bough and turns its hooked beak to look back.\nWatanabe Seitei painted this album leaf around 1887. Wet ink spreads through the trunk and needles, while the bird's talons and eye are drawn sharply, keeping the watchful creature at the centre of attention.", [
    sp(0.344, 0.244, 0.06, 'Head', 'The hooked beak and keen eye turn to the side.'),
    sp(0.331, 0.629, 0.07, 'Talons', 'Strong claws clasp the rough bark in this painted scene.'),
    sp(0.814, 0.651, 0.08, 'Pine needles', 'Dark clumps of needles hang from the branch on the painted surface.'),
], ['Metropolitan Museum of Art: Eagle in a Tree', 'https://www.metmuseum.org/art/collection/search/54703'])
A('MET36184', 'Insects and Flowers', 'Bees hum about slender twigs dotted with pale winter blossoms.\nJu Lian painted this leaf in 1865. He was known for letting water and powdered colour pool on the surface, giving petals a soft bloom, and for the exact, lively way he drew small insects in flight. It is a picture to linger over.', [
    sp(0.61, 0.141, 0.07, 'Bee', 'A single insect hovers on outstretched wings within the whole picture.'),
    sp(0.508, 0.783, 0.09, 'Open flowers', 'Cream coloured flowers cluster where the bees gather in this painted scene.'),
    sp(0.803, 0.749, 0.06, 'Leaf', 'One broad grey green leaf tips the right hand twig.'),
], ['Metropolitan Museum of Art: Insects and Flowers', 'https://www.metmuseum.org/art/collection/search/36184'])
A('MET904736', 'A Scholar beneath a Grape Vine', 'A man in a white robe leans against a rock under a trailing vine, lost in thought.\nHu Zhang painted this album leaf in 1873. Quick expressive lines describe the figure and the old wood, while a blue glazed basin of lotus and bunches of fruit bring fresh summer colour to the scene.', [
    sp(0.343, 0.566, 0.07, 'Scholar', 'He rests his chin on his hand and looks upward.'),
    sp(0.866, 0.443, 0.09, 'Lotus basin', 'A large pot holds round leaves and blue flowers on the painted surface.'),
    sp(0.178, 0.196, 0.09, 'Vine', 'Clusters of fruit hang from the branch overhead within the whole picture.'),
], ['Metropolitan Museum of Art: A Scholar beneath a Grape Vine', 'https://www.metmuseum.org/art/collection/search/904736'])
A('MET54618', 'Crow on a Bamboo Branch', 'A black crow stands in profile on a slanting bamboo stem, its eye bright and alert.\nKawanabe Kyosai won great praise for paintings of crows. In this leaf of about 1887, dense wet ink builds the body in a few decisive strokes, and lighter washes make the bamboo behind it recede.', [
    sp(0.329, 0.169, 0.07, 'Eye', 'A pale ringed eye gleams in the dark head in this painted scene.'),
    sp(0.387, 0.682, 0.07, 'Claws', 'Its feet clutch the smooth sloping cane on the painted surface.'),
    sp(0.803, 0.137, 0.09, 'Bamboo leaves', 'Pointed leaves hang in dark sprays at the right within the whole picture.'),
], ['Metropolitan Museum of Art: Crow on a Bamboo Branch', 'https://www.metmuseum.org/art/collection/search/54618'])
A('MET37992', 'Abhisarika Nayika', 'A woman wrapped in a golden shawl walks alone across a green field beneath gathering clouds.\nPainted at Kangra in the Punjab Hills around 1790 to 1800, this page shows a heroine who sets out to meet her beloved. Her bowed head and the wide empty landscape express both longing and resolve.', [
    sp(0.431, 0.397, 0.07, 'Heroine', 'Her lowered face is framed by the golden veil in this painted scene.'),
    sp(0.495, 0.241, 0.09, 'Storm sky', 'Grey clouds and striped horizon light warn of rain on the painted surface.'),
    sp(0.301, 0.605, 0.06, 'Hand', 'She holds her arm low as she picks her way.'),
], ['Metropolitan Museum of Art: Abhisarika Nayika', 'https://www.metmuseum.org/art/collection/search/37992'])

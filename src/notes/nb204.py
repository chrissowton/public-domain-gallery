# Batch 204: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA152548', 'Insects and Bamboo', 'A bush cricket and a dragonfly share a few stems of bamboo on a square album leaf.\nPainted on silk in the Song dynasty by an unrecorded hand, it shows a tiny slice of the lake country south of the Yangzi River. The cricket feeds on leaves while the dragonfly hunts small insects, and the pairing suggests late summer turning to autumn.', [
    sp(0.788, 0.279, 0.09, 'The dragonfly', 'Dark patches on the outstretched wings mark it as a male widow skimmer.'),
    sp(0.217, 0.727, 0.14, 'Broad leaves', 'Muted green washes and fine outlines shape each pointed leaf of bamboo.'),
    sp(0.439, 0.402, 0.08, 'Bare stem', 'A thin jointed stalk rises alone against the open weave of the silk.'),
], ['Cleveland Museum of Art: Insects and Bamboo', 'https://clevelandart.org/art/1985.364'])
A('CMA150499', 'Dwelling in the Longmian Mountains', 'Scholars rest on rocks beside a long waterfall, deep among crowded trees.\nThis follower’s leaf looks back to Li Gonglin, a Northern Song official who built a retreat in the Longmian, or Sleeping Dragon, Mountains near his home. His pictures showed its sites as places for friends, reading and quiet thought, an image later artists returned to many times.', [
    sp(0.254, 0.361, 0.1, 'Waterfall', 'A broad pale ribbon of water drops diagonally through the dark hillside.'),
    sp(0.498, 0.705, 0.08, 'Gathered friends', 'Small seated figures talk together on a flat shelf of rock below the falls.'),
    sp(0.854, 0.77, 0.1, 'Boulders', 'Rounded stones carefully outlined in fine line fill the bed of the stream.'),
], ['Cleveland Museum of Art: Dwelling in the Longmian Mountains', 'https://clevelandart.org/art/1981.57.2'])
A('CMA149620', 'Travelers in an Autumn Landscape', 'A towering, curling cliff leans over a stream, a bridge and a tangle of red and gold trees.\nChen Hongshou painted this leaf for an album that revisits the manners of old masters. His late style is deliberately antique and a little strange: rocks swell like clouds and every leaf is drawn one by one, so that a whole mountain seems to fit in a miniature garden.', [
    sp(0.491, 0.202, 0.13, 'Swelling cliff', 'The rock rolls and folds like a cloud, far from any ordinary mountain.'),
    sp(0.768, 0.619, 0.13, 'Autumn branches', 'Bare limbs and tiny coloured leaves weave a lacy screen across the foot of the cliff.'),
    sp(0.213, 0.766, 0.07, 'Footbridge', 'A small railed bridge carries the path across the rushing water.'),
], ['Cleveland Museum of Art: Travelers in an Autumn Landscape', 'https://clevelandart.org/art/1979.27.2.15'])
A('CMA132921', 'Landscape after Wu Zhen', 'A walker with a staff crosses a little bridge toward thatched houses among tall pines.\nZha Shibiao painted this album leaf in 1684 in homage to Wu Zhen, a master of the fourteenth century known for rich, wet ink. Heavy dots and dark strokes give the grove its density, while blank paper serves as path, water and light.', [
    sp(0.750, 0.778, 0.07, 'Traveller', 'A tiny figure with a long staff makes their way home over the stream.'),
    sp(0.175, 0.610, 0.08, 'Thatched house', 'A simple open dwelling waits half hidden behind the slender trunks.'),
    sp(0.740, 0.169, 0.08, 'Inscription', 'The artist names the older master he is following and records the date.'),
], ['Cleveland Museum of Art: Landscape after Wu Zhen', 'https://clevelandart.org/art/1955.37.10'])
A('CMA160127', 'Watching the Deer by a Pine Shaded Stream', 'A scholar sits by a balustrade beneath a crooked pine and gazes across misty water.\nMa Yuan served the Southern Song court and was famous for compositions that gather the weight into one corner and leave the rest to haze. Here the figure, the attendant and the angular branches crowd the lower right, and a deer waits far off at the lower left.', [
    sp(0.605, 0.813, 0.08, 'Seated scholar', 'A robed figure in white rests quietly and looks out over the stream.'),
    sp(0.744, 0.400, 0.13, 'Pine branches', "Sharp, bending boughs reach into the empty sky with Ma Yuan's angular brushwork."),
    sp(0.094, 0.768, 0.07, 'The deer', "Near the water's edge the animal stands as the object of the scholar's attention."),
], ['Cleveland Museum of Art: Watching the Deer by a Pine Shaded Stream', 'https://clevelandart.org/art/1997.88'])
A('CMA137204', 'Snowy Peaks after an Old Master', 'Needle-like white peaks rise over a valley of snow-laden pines and a lone cottage.\nMei Qing painted this leaf in 1690 as part of an album in the styles of earlier artists. His beloved subject was Mount Huang, which he visited only in spring and summer, so the wintry view is a feat of imagination built from pale washes and crisp dots.', [
    sp(0.341, 0.415, 0.11, 'White pinnacles', 'Unpainted paper reads as snow on the steep, jagged mountain tops.'),
    sp(0.414, 0.836, 0.07, 'Cottage', 'A small house with someone inside offers the only warmth in the frozen valley.'),
    sp(0.822, 0.236, 0.08, 'Poem', 'Columns of bold calligraphy fill the sky and balance the cliff opposite.'),
], ['Cleveland Museum of Art: Snowy Peaks after an Old Master', 'https://clevelandart.org/art/1962.157.10'])
A('CMA173574', 'Winter Scene', 'Leafless trees stand by a fenced gate as a snowy slope curves away into a dim sky.\nThis small fan-shaped painting on silk dates from the Song dynasty, when artists often made such intimate views to be held in the hand. The silk has darkened with age, which only deepens the hush of the winter evening.', [
    sp(0.408, 0.634, 0.12, 'Bare trees', 'Twisting trunks and spiky twigs are drawn firmly against the snow.'),
    sp(0.214, 0.830, 0.08, 'Brushwood gate', 'A rough fence and gate hint at a dwelling just out of sight.'),
    sp(0.796, 0.395, 0.11, 'Snowy bank', 'A rounded hill, edged with small dark shrubs, sweeps across the right side.'),
], ['Cleveland Museum of Art: Winter Scene', 'https://clevelandart.org/art/1915.699'])
A('CMA136758', 'Birds and Ducks on a Snowy Islet', 'Birds huddle in a bare tree while another swoops across the grey winter air above the water.\nPainted in the mid-thirteenth century on a round fan of silk, the picture shows the Southern Song taste for quiet, closely observed nature. Most of the surface is left to mist and still water, which makes every small wing stand out.', [
    sp(0.690, 0.228, 0.06, 'Bird in flight', 'A single bird tilts its wings as it comes toward the branches.'),
    sp(0.190, 0.468, 0.1, 'Perching birds', 'Small dark shapes settle together among the twigs for warmth.'),
    sp(0.762, 0.594, 0.1, 'Misty water', 'Faint washes and distant bare trees suggest a wide, cold lake.'),
], ['Cleveland Museum of Art: Birds and Ducks on a Snowy Islet', 'https://clevelandart.org/art/1961.260'])
A('CMA132922', 'Snowy Landscape', 'A figure in a long white robe pauses among gnarled, leafless trees under a heavy sky.\nZha Shibiao, a painter of the Anhui school who worked in Yangzhou, made this leaf in 1684 for an album in various styles. Grey washes darken the air so that the untouched paper turns into snow on the ground and the cliff.', [
    sp(0.732, 0.768, 0.07, 'Lone figure', 'The small standing person looks up as if listening to the silence.'),
    sp(0.248, 0.616, 0.12, 'Gnarled trees', 'Knotted trunks and broken branches are built from dry, textured strokes.'),
    sp(0.886, 0.257, 0.1, 'Overhanging cliff', 'A great rock bulges in from the right, speckled with dark moss dots.'),
], ['Cleveland Museum of Art: Snowy Landscape', 'https://clevelandart.org/art/1955.37.11'])
A('CMA142577', 'Reminiscences of the Qinhuai River', 'A golden-walled hall floats above a belt of mist, beyond a forest of tall firs.\nShitao, born into the fallen Ming imperial family, spent years as a monk and later lived in Nanjing, where the Qinhuai River flows. This leaf, painted from memory, joins wet ink, warm colour and a winding path into a view that feels half real and half dreamed.', [
    sp(0.193, 0.418, 0.08, 'Hall in the mist', 'An ornate building with a dark tiled roof seems to hover on the clouds.'),
    sp(0.401, 0.745, 0.12, 'Fir forest', 'Dozens of upright trunks, touched with orange, march across the lower half.'),
    sp(0.415, 0.920, 0.08, 'Winding path', 'A pale track leads the eye from the bottom edge into the trees.'),
], ['Cleveland Museum of Art: Reminiscences of the Qinhuai River', 'https://clevelandart.org/art/1966.31.6'])
A('CMA151025', 'Scholar under a Pine Tree', 'A scholar in pale robes sits at the root of a spreading pine while a young attendant climbs up from below.\nHua Yan, one of the independent painters associated with Yangzhou, made this leaf in 1745 for an album illustrating old poems. His light, nervous line and soft colour leave plenty of open paper around the pair.', [
    sp(0.407, 0.705, 0.07, 'The scholar', 'Seated on the rocks, the figure looks calmly out into empty space.'),
    sp(0.214, 0.825, 0.05, 'Young attendant', 'Only the head and shoulders show above the edge of the crag.'),
    sp(0.549, 0.359, 0.14, 'Spreading pine', 'Fans of fine needles stretch sideways and shelter the seated figure.'),
], ['Cleveland Museum of Art: Scholar under a Pine Tree', 'https://clevelandart.org/art/1982.68.1'])
A('CMA161019', 'Wild Geese and Reeds', 'Three wild geese feed, paddle and dive in toward a bed of wind-bent reeds.\nBian Shoumin made wild geese his special subject. In Chinese poetry the migrating birds of autumn and winter called up thoughts of parting and longing, and here the leaning stalks and quick wet strokes carry that seasonal mood with great economy.', [
    sp(0.722, 0.134, 0.08, 'Arriving goose', 'With wings spread wide, one bird glides down to join its companions.'),
    sp(0.529, 0.73, 0.09, 'Feeding geese', 'A second pair of birds floats low on the lightly washed water.'),
    sp(0.264, 0.298, 0.11, 'Windblown reeds', 'Feathery heads all lean the same way, showing the direction of the breeze.'),
], ['Cleveland Museum of Art: Wild Geese and Reeds', 'https://clevelandart.org/art/1999.260.f'])
A('CMA160726', 'Guiyun Shrine', "Clouds pour through a valley of pine-covered hills around a cluster of temple roofs.\nSong Xu painted this leaf in about 1588 for an album of places around Lake Tai. The sites carry short notes like those in a local gazetteer, so the album could serve as a souvenir, a guide or a way of travelling from an armchair. The shrine's name means returning clouds.", [
    sp(0.529, 0.45, 0.13, 'Returning clouds', 'Winding bands of white mist explain why the place received its name.'),
    sp(0.641, 0.888, 0.09, 'Temple buildings', 'Modest halls nestle among tall pines at the foot of the slope.'),
    sp(0.122, 0.099, 0.07, 'Written note', 'The title and a short description of the site stand in the upper corner.'),
], ['Cleveland Museum of Art: Guiyun Shrine', 'https://clevelandart.org/art/1998.78.11'])
A('CMA157563', 'Seated Amitabha', 'Amitabha, the Buddha of infinite light, sits in meditation on a lotus above an elaborate throne.\nThe hanging scroll dates from the late Ming dynasty and was once thought to be Korean. The Buddha wears no jewels, a sign of enlightenment and freedom from worldly concerns, in deliberate contrast with the richly coloured pedestal and canopy around him.', [
    sp(0.497, 0.23, 0.06, 'Serene face', 'Lowered eyes and a small mouth convey deep and steady concentration.'),
    sp(0.497, 0.48, 0.07, 'Meditating hands', 'The palms rest upward in the lap over the crossed legs.'),
    sp(0.497, 0.803, 0.08, 'Lion pedestal', "A lion's head in the centre guards the base, a motif that travelled from Central Asia."),
], ['Cleveland Museum of Art: Seated Amitabha', 'https://clevelandart.org/art/1994.94'])
A('CMA94606', 'Portrait of Han Yige', "An official in a green robe and black winged cap faces the viewer from a high-backed chair.\nThe inscription beside him gives his name, Han Yige, and his high post in the censorate. Formal frontal likenesses of this kind from the Ming dynasty were made to honour a man's rank and to be venerated by his descendants.", [
    sp(0.486, 0.198, 0.07, 'Cap and face', 'The stiff black headgear of office frames a carefully modelled, bearded face.'),
    sp(0.505, 0.386, 0.06, 'Rank badge', "The embroidered square on the chest announces the sitter's grade in government service."),
    sp(0.883, 0.167, 0.07, 'Inscription', "A column of characters records the official's title and name."),
], ['Cleveland Museum of Art: Portrait of Han Yige', 'https://clevelandart.org/art/1915.111'])
A('CMA160738', 'Yutai Peak', 'A cluster of old pines crowns a rocky height that looks out over a broad plain of water.\nSong Xu painted this view of Jade Terrace Peak in about 1588 for an album of sites near Lake Tai. He knew the region from travelling through it by boat, and the written note praises the sweeping prospect over land, rivers and city walls.', [
    sp(0.386, 0.335, 0.13, 'Summit pines', 'Tall trunks with flat crowns mark the top of the peak.'),
    sp(0.244, 0.76, 0.06, 'Climber', 'A tiny figure follows the steep path up toward the lookout.'),
    sp(0.814, 0.425, 0.09, 'Distant boats', 'Small sails dot the pale water as it fades toward the horizon.'),
], ['Cleveland Museum of Art: Yutai Peak', 'https://clevelandart.org/art/1998.78.6'])
A('CMA149412', 'Bamboo, Rock, and Tall Tree', 'Slender trees, clumps of bamboo and a weathered rock stand on a bare bank.\nNi Zan was one of the great scholar painters of the Yuan dynasty, admired for spare compositions in dry, pale ink. The crowded writing above, added by the artist and later admirers, is part of the work and shows how such paintings gathered responses over time.', [
    sp(0.394, 0.48, 0.11, 'Tall trees', 'Thin trunks with scattered leaves rise with a restrained, almost brittle touch.'),
    sp(0.617, 0.689, 0.09, 'Garden rock', 'A few dry strokes are enough to give the stone its bulk.'),
    sp(0.429, 0.177, 0.11, 'Inscriptions', 'Poems and red seals by several hands fill the upper part of the scroll.'),
], ['Cleveland Museum of Art: Bamboo, Rock, and Tall Tree', 'https://clevelandart.org/art/1978.65'])
A('CMA161020', 'Geese among Autumn Reeds', 'Geese paddle across open water beside a sweep of reeds that bends in from the corner.\nBian Shoumin was known for scenes of wild geese, water and reeds, birds whose seasonal journeys stood for separation and homesickness. Here almost the whole sheet is left bare, so that a few dark touches become an entire lake.', [
    sp(0.434, 0.403, 0.08, 'Paddling pair', 'One goose swims steadily while its companion tips down to feed.'),
    sp(0.711, 0.333, 0.07, 'Third goose', 'A paler bird follows a little way behind, head held up.'),
    sp(0.254, 0.261, 0.11, 'Reed bank', 'Quick slanting strokes in warm brown sketch the dry autumn stalks.'),
], ['Cleveland Museum of Art: Geese among Autumn Reeds', 'https://clevelandart.org/art/1999.260.g'])
A('CMA144998', 'Summer in the Water Country', 'Flat islands of reeds, trees and huts spread across a marsh as far as the eye can see.\nGong Xian lived in Nanjing after the fall of the Ming and developed a dense manner of layered ink. In this leaf of the 1670s, patient repeated strokes build the lush growth of summer in the river lowlands, with no one in sight.', [
    sp(0.420, 0.302, 0.1, 'Far grove', 'A stand of trees rises from the reed beds in the middle distance.'),
    sp(0.228, 0.699, 0.12, 'Dark foliage', 'Rich black ink gathers the nearest trees into a heavy mass.'),
    sp(0.910, 0.849, 0.06, 'Plank bridge', 'A small wooden span at the right hints at unseen villagers.'),
], ['Cleveland Museum of Art: Summer in the Water Country', 'https://clevelandart.org/art/1970.19'])
A('CMA152450', 'Stand-in Fugen', 'A figure in elegant robes rides a white elephant out of a soft mist.\nKitao Masayoshi playfully puts a woman dressed as a man in the place of Fugen, the bodhisattva who rides an elephant. Petals dropping from the lotus she holds speak of impermanence, and the image recalls the courtesan of Eguchi, who revealed herself to a poet monk as Fugen.', [
    sp(0.479, 0.323, 0.07, 'The rider', "With hair tied up and a dark jacket, the rider takes on a man's appearance."),
    sp(0.625, 0.397, 0.05, 'Lotus flower', 'The blue bloom in her hand is beginning to shed its petals.'),
    sp(0.417, 0.605, 0.1, 'White elephant', 'The mild animal is drawn in fine pale lines that melt into the haze.'),
], ['Cleveland Museum of Art: Stand-in Fugen', 'https://clevelandart.org/art/1985.277'])
A('CMA79576', 'Chinese Scholar in an Autumn Landscape', "A scholar on a donkey and a servant with a bundle stop on a lakeshore beneath two bare willows.\nJosui Soen was a pupil of the great ink painter Sesshu and worked in the late fifteenth century. Looking to Chinese models, he set the travellers against a wide hazy distance where geese fly, their calls seeming to catch the pair's attention in late autumn.", [
    sp(0.569, 0.648, 0.09, 'Rider and servant', 'The two travellers move along the shore, one mounted and one on foot.'),
    sp(0.112, 0.106, 0.07, 'Flying geese', 'A slanting line of birds marks the season high in the pale sky.'),
    sp(0.773, 0.392, 0.12, 'Willows', 'Stripped, trailing branches frame the pair of travellers on the right.'),
], ['Cleveland Museum of Art: Chinese Scholar in an Autumn Landscape', 'https://clevelandart.org/art/2015.467'])
A('CMA154217', 'Owl', 'A round, sleepy owl sits on a thorny branch beneath columns of bold writing.\nTsuda Bensaku worked in Japan in the early seventeenth century. Countless fine strokes build the soft plumage and ringed face of the bird, while the dry, spiky branch and the brisk calligraphy give the small scene its wit and energy.', [
    sp(0.613, 0.563, 0.09, "Owl's face", "Concentric rings of tiny strokes circle the bird's half-closed eyes."),
    sp(0.516, 0.814, 0.11, 'Thorny branch', 'Sharp twigs jut from the limb that carries the bird.'),
    sp(0.258, 0.209, 0.11, 'Calligraphy', 'Lines of vigorous characters share the sheet with the picture.'),
], ['Cleveland Museum of Art: Owl', 'https://clevelandart.org/art/1988.35'])
A('CMA444765', 'Flowers and Trees of the Four Seasons', 'Flowers, broad leaves and young trees grow along a bank beneath drifting clouds of gold.\nThis six-panel screen is one of a pair by Watanabe Shiko, a Kyoto painter keenly interested in the accurate study of plants. He combined that close observation with firm ink outlines and the glow of gold and silver, a mixture that influenced many of his contemporaries.', [
    sp(0.407, 0.505, 0.08, 'Broad leaves', 'Large green blades sweep upward and anchor the centre of the screen.'),
    sp(0.834, 0.593, 0.08, 'Blossoming bank', 'Small red and white flowers crowd together at the foot of the tree.'),
    sp(0.203, 0.264, 0.09, 'Golden clouds', 'Bands of gold and silver drift across the empty upper panels.'),
], ['Cleveland Museum of Art: Flowers and Trees of the Four Seasons', 'https://clevelandart.org/art/2021.132.1'])
A('CMA152438', 'Pheasant and Grasses', 'A pheasant dips its head to feed among bush clover and arching autumn grasses.\nThe work is attributed to Ogata Korin, a leading figure of the decorative Rimpa school and a sharp observer of nature. It sets the speckled bird and the small pink blossoms low on the paper and lets a single slanting stake and fine blades carry the eye upward.', [
    sp(0.45, 0.835, 0.08, 'Feeding bird', 'The red face of the pheasant glows against its mottled feathers.'),
    sp(0.38, 0.48, 0.1, 'Bush clover', 'Sprays of little pink flowers are a classic sign of autumn.'),
    sp(0.622, 0.313, 0.08, 'Slanting stake', 'A dark bamboo pole cuts diagonally across the loose grasses.'),
], ['Cleveland Museum of Art: Pheasant and Grasses', 'https://clevelandart.org/art/1985.266'])
A('CMA152444', 'A Beauty', 'A woman with her hair held by long pale pins turns in three-quarter view and touches her collar.\nGion Seitoku worked in Kyoto and specialised in women of its licensed quarters, modelling their faces with unusual care. The greenish lower lip shows a fashion of the time, an iridescent gloss made from safflower.', [
    sp(0.427, 0.49, 0.09, 'The face', 'Delicate shading gives the features more volume than in most prints of the age.'),
    sp(0.4, 0.25, 0.1, 'Hairpins', 'Broad ornamental pins and a comb cross the glossy black coiffure.'),
    sp(0.52, 0.803, 0.08, 'Raised hand', 'Slender fingers draw at the patterned blue collar of her dark robe.'),
], ['Cleveland Museum of Art: A Beauty', 'https://clevelandart.org/art/1985.271'])
A('CMA152253', 'Dragon', 'A dragon twists through dark, churning clouds across six panels.\nThe screen, one of a pair, is attributed to Soga Nichokuan, a painter thought to come from the port of Sakai. Its partner shows a tiger by a waterfall, for dragon and tiger stood for the balancing forces of yin and yang that hold the world in order.', [
    sp(0.824, 0.418, 0.07, "Dragon's head", 'Whiskers, horns and glaring eyes emerge from the murk at the right.'),
    sp(0.549, 0.33, 0.08, 'Coiling body', 'Scaled loops appear and vanish as the creature winds through vapour.'),
    sp(0.183, 0.484, 0.07, 'Trailing tail', 'The end of the tail curls far off at the left side.'),
], ['Cleveland Museum of Art: Dragon', 'https://clevelandart.org/art/1985.134.1'])
A('CMA140159', 'Chrysanthemums', 'White, red and blue-green chrysanthemums rise in a tall spray against a softly banded grey ground.\nKitagawa Sosetsu worked in the mid-seventeenth century in the decorative tradition of the Sotatsu studio. He pools ink and colour while still wet so that the leaves blur and bloom, then sets crisp white petals on top.', [
    sp(0.472, 0.23, 0.1, 'White blooms', 'Raised white pigment makes each petal stand out brightly from the grey.'),
    sp(0.402, 0.532, 0.08, 'Red flowers', 'A cluster of rust-red heads warms the middle of the composition.'),
    sp(0.425, 0.772, 0.11, 'Pooled leaves', 'Ink and colour mingle wetly to suggest dense and shadowed foliage.'),
], ['Cleveland Museum of Art: Chrysanthemums', 'https://clevelandart.org/art/1964.159'])
A('CMA156125', 'Needlefish', 'A long, slender fish curves across an otherwise empty sheet.\nNakajima Raisho, a Kyoto painter of the Maruyama school, painted it in 1870, when he was well into his seventies. The school prized drawing from life, and the fine gradations of pink and tan, the glassy eye and the thin fins show how closely he looked.', [
    sp(0.193, 0.327, 0.08, 'Long snout', 'The narrow jaws stretch out like a needle toward the left.'),
    sp(0.814, 0.475, 0.09, 'Curving body', 'Soft shading rounds the body as it bends back on itself.'),
    sp(0.915, 0.787, 0.06, 'Dated inscription', 'The elderly artist noted his age beside the red stamp.'),
], ['Cleveland Museum of Art: Needlefish', 'https://clevelandart.org/art/1991.56'])
A('CMA152184', 'Water-Moon Kannon', 'Kannon, the bodhisattva of compassion, stands gazing down at the moon reflected in water.\nThe ink painting is attributed to the Zen monk Gakuo Zokyu, active around 1500. The huge pale disc behind the figure, the reflection below and the bamboo around join to suggest how fleeting appearances are. Kannon carries a water vase and willow, tokens of healing and purification.', [
    sp(0.502, 0.334, 0.06, 'Gentle face', 'A white hood frames the calm features and lowered gaze.'),
    sp(0.698, 0.209, 0.1, 'Great halo', 'The broad circle reads as both a full moon and a radiance.'),
    sp(0.851, 0.918, 0.05, 'Reflected moon', "A small bright disc floats in the water at the figure's feet."),
], ['Cleveland Museum of Art: Water-Moon Kannon', 'https://clevelandart.org/art/1985.110'])
A('CMA152411', 'Courtesan', 'A fashionable woman strides along, her layered robes swinging in bold curves.\nMatsuno Chikanobu painted in Edo between about 1716 and 1735 in a manner close to that of the Kaigetsudo studio, which made single standing beauties popular. Large roundels of irises and bush clover decorate the outer robe, and fine pigments suggest a well-off buyer.', [
    sp(0.619, 0.25, 0.06, 'Hair and face', 'A looped hairstyle tops a calm, pale face turned over the shoulder.'),
    sp(0.333, 0.501, 0.08, 'Roundel patterns', 'Circles filled with plants are scattered boldly across the outer garment.'),
    sp(0.5, 0.814, 0.1, 'Sweeping hem', 'Thick black lines carry the movement down into the flaring skirts.'),
], ['Cleveland Museum of Art: Courtesan', 'https://clevelandart.org/art/1985.249'])
A('CMA153344', 'Shennong', 'A wild-haired sage chews thoughtfully on a stalk, eyes wide.\nThis is Shennong, the legendary ruler of China said to have taught people to farm and to have tested plants for their use as medicine. The Japanese painter Shoryo, working around 1500, contrasts finely drawn hair and features with a few sweeping black strokes for the robe.', [
    sp(0.527, 0.522, 0.07, 'Staring eyes', 'Raised brows and round eyes show the sage absorbed in the taste.'),
    sp(0.441, 0.689, 0.07, 'Plant stalk', 'Held to the mouth, the stem recalls his trials of healing herbs.'),
    sp(0.882, 0.835, 0.09, 'Robe strokes', 'A handful of bold, wet lines describe the whole garment.'),
], ['Cleveland Museum of Art: Shennong', 'https://clevelandart.org/art/1986.48'])
A('CMA160208', 'The Assembly of Tejaprabha Buddha', "Tejaprabha, the Buddha of Radiant Light, presides over a crowded and brilliant assembly.\nThis Korean scroll of 1878 was commissioned by women of the royal court to pray for their families. The deity's rays were believed to dispel calamity, a hope with particular force in years when Korea had recently been attacked by foreign fleets.", [
    sp(0.500, 0.270, 0.08, 'The Buddha', 'Larger than all others, the central figure sits before a golden halo.'),
    sp(0.496, 0.815, 0.07, 'White ox cart', "The ox below the throne is linked to the deity's celestial carriage."),
    sp(0.264, 0.665, 0.1, 'Attendants', 'Star deities and bodhisattvas in red and green press close on either side.'),
], ['Cleveland Museum of Art: The Assembly of Tejaprabha Buddha', 'https://clevelandart.org/art/1998.120'])
A('CMA136418', 'Gunakali Ragini', 'A princess and two companions sit beneath the arches of a brightly coloured palace.\nRagamala paintings give each musical mode a scene and a mood. Gunakali is shown as a woman quietly longing: she has waited up all night for her beloved, sharing betel leaf with her friends to keep her breath fresh until dawn.', [
    sp(0.452, 0.689, 0.07, 'The princess', 'Seated in the central niche, she turns toward one of her companions.'),
    sp(0.494, 0.282, 0.09, 'Palace pavilion', 'Domes, awnings and painted windows rise in crisp layers above.'),
    sp(0.551, 0.929, 0.06, 'Steps and vessel', 'Coloured stairs and a golden pot complete the orderly lower edge.'),
], ['Cleveland Museum of Art: Gunakali Ragini', 'https://clevelandart.org/art/1960.283'])
A('CMA314365', 'The Heroine Who Waits for Her Lover', 'A woman sits alone on a bed of leaves in a rolling green landscape as a rainbow arches overhead.\nShe is the utka nayika of Indian poetry, anxious because her lover is late. The painter from the Himalayan foothills underlines her solitude by showing animals, birds and even trees in pairs all around her.', [
    sp(0.453, 0.522, 0.09, 'Waiting heroine', 'In orange and rose, she draws her veil and looks aside, listening.'),
    sp(0.499, 0.386, 0.05, 'Deer', 'An animal rests just above her on the crest of the hill.'),
    sp(0.589, 0.094, 0.1, 'Rainbow', 'A faint curve crosses the dark cloudy sky after rain.'),
], ['Cleveland Museum of Art: The Heroine Who Waits for Her Lover', 'https://clevelandart.org/art/2018.114'])
A('CMA151021', 'Krishna Receives a Flower Garland', 'A vast white and red palace rises above a river, where the blue god Krishna arrives on horseback.\nThe painter Sitaram worked in Kishangarh in Rajasthan, a court famed for refined and dreamlike pictures of Krishna and Radha. Tiny figures, rows of trees and ruled architecture create a stage of great depth under a darkening sky.', [
    sp(0.769, 0.799, 0.07, 'Krishna', 'The haloed rider on a white horse pauses before the landing.'),
    sp(0.508, 0.71, 0.06, 'Garland', 'From the balcony a woman and her attendants look down with the flowers.'),
    sp(0.535, 0.24, 0.13, 'Terraced palace', 'White pavilions and dense gardens are stacked one above another.'),
], ['Cleveland Museum of Art: Krishna Receives a Flower Garland', 'https://clevelandart.org/art/1982.65'])
A('CMA98203', 'Shakyamuni Buddha with Life Scenes', 'The Buddha sits at the centre of a crowded Tibetan painting, surrounded by episodes from his life.\nSuch cloth paintings, called thangkas, served as aids to teaching and devotion. Around the year 1700 the artist arranged the small scenes among hills, clouds and palaces so that a viewer could follow the story from birth to final release.', [
    sp(0.497, 0.461, 0.08, 'Central Buddha', 'He reaches down to touch the earth, the sign of his awakening.'),
    sp(0.215, 0.554, 0.05, 'Disciple', 'One of two standing followers attends at the side of the throne.'),
    sp(0.4, 0.835, 0.1, 'Story scenes', 'Palaces and small figures below narrate events from the life.'),
], ['Cleveland Museum of Art: Shakyamuni Buddha with Life Scenes', 'https://clevelandart.org/art/1917.889'])
A('CMA314454', 'Maharana Jawan Singh Holding a Falcon', 'The ruler of Mewar stands among flowers and dense trees, meeting the eye of a hunting falcon.\nJawan Singh reigned from 1828 to 1838, and the painting, probably by the court artist Ghasi, presents him with a halo and rich jewels against a flat blue sky. Real pearls are sewn onto the page, and the bird wears gold ornaments of its own.', [
    sp(0.48, 0.355, 0.06, "Ruler's profile", 'The bearded face is framed by a jewelled turban and halo.'),
    sp(0.648, 0.397, 0.05, 'Falcon', "Perched on the gloved hand, the bird returns its owner's gaze."),
    sp(0.347, 0.751, 0.08, 'Poppies', "Many-coloured flowers spring up around the Maharana's richly slippered feet."),
], ['Cleveland Museum of Art: Maharana Jawan Singh Holding a Falcon', 'https://clevelandart.org/art/2018.149'])
A('CMA314367', 'A Heroine Waiting for Her Lover', 'A woman in red sits on a round bed of leaves in the dark of the forest.\nThe page illustrates the Rasikapriya, a Hindi poem that classes heroines by their state in love. She has prepared the meeting place and now waits. Her fair figure lights up the night, and the pair of deer make her being alone all the plainer.', [
    sp(0.449, 0.574, 0.09, 'The heroine', 'She raises a hand to her veil as she turns to watch and listen.'),
    sp(0.768, 0.772, 0.05, 'Deer', 'One of two animals pauses by the edge of the pond.'),
    sp(0.435, 0.856, 0.1, 'Lotus pond', 'Silvery water with pink blooms runs along the bottom of the page.'),
], ['Cleveland Museum of Art: A Heroine Waiting for Her Lover', 'https://clevelandart.org/art/2018.116'])
A('CMA314239', 'Princess Smoking a Hookah', 'A young woman of the court reclines against a bolster beneath an arch and draws on a hookah.\nPainted in the hill kingdoms of northern India in about 1760, the work may have been meant as a gift to a ruler. Pale yellow, orange and patterned grey set off her long black hair, and pieces of beetle wing glitter as emeralds in her jewellery.', [
    sp(0.473, 0.449, 0.07, 'Profile', 'Her face is drawn in pure profile, with jewels at brow and ear.'),
    sp(0.84, 0.803, 0.07, 'Hookah', 'The slim pipe winds from the gold and porcelain vessel to her lips.'),
    sp(0.604, 0.146, 0.1, 'Rolled blind', 'A bright orange awning is tied up above the arched window.'),
], ['Cleveland Museum of Art: Princess Smoking a Hookah', 'https://clevelandart.org/art/2018.106'])

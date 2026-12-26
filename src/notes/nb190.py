# Batch 190: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET437040', 'Changing Pasture', 'A figure in a dark cloak leads two cows along a muddy track across flat wet meadows.\nMauve was a leading painter of the Hague School, which favoured the Dutch countryside in grey weather. Soft, broad strokes and a heavy overcast sky convey the damp air and the slow rhythm of farm work.', [
    sp(0.405, 0.487, 0.09, 'Herder', 'The hooded figure walks between the animals, bent against the weather.'),
    sp(0.629, 0.520, 0.09, 'Black and white cow', 'The broad animal stands out clearly against the pale horizon.'),
], ['Metropolitan Museum of Art: Changing Pasture', 'https://www.metmuseum.org/art/collection/search/437040'])
A('MET437042', 'The Return to the Fold', 'A shepherd and dog drive a flock of sheep along deep ruts toward distant trees.\nMauve, a cousin by marriage of Vincent van Gogh, gave the young artist early lessons. Muted browns and silvery greys unite the ploughed earth, the woolly backs of the flock and the wide cloudy sky.', [
    sp(0.336, 0.395, 0.08, 'Shepherd and dog', 'The tall figure follows the flock with the dog at his side.'),
    sp(0.582, 0.535, 0.1, 'Flock', 'The sheep crowd together, moving away into the field. It moves slowly.'),
], ['Metropolitan Museum of Art: The Return to the Fold', 'https://www.metmuseum.org/art/collection/search/437042'])
A('MET437043', 'A Shepherdess and Her Flock', 'A young shepherdess carries a lamb as her flock streams along a sandy track across the heath.\nMauve painted sheep many times, and collectors prized these quiet scenes. A pale evening sky, a single bare tree and a watchful dog give the composition space and gentle melancholy. The mood is hushed and still.', [
    sp(0.515, 0.463, 0.07, 'Lamb in arms', 'She holds the youngest animal that cannot keep pace with the others.'),
    sp(0.773, 0.662, 0.06, 'Sheepdog', 'The dark dog trots beside the flock to keep it together.'),
], ['Metropolitan Museum of Art: A Shepherdess and Her Flock', 'https://www.metmuseum.org/art/collection/search/437043'])
A('MET437049', 'The Card Players', 'Four men in seventeenth-century dress gather round a bench, intent on a game of cards.\nMeissonier was famous for small, minutely finished historical scenes. Every boot, hat and floorboard is described with care, and the light falling from the left draws attention to faces and hands. The room is quiet with concentration.', [
    sp(0.358, 0.278, 0.08, 'Onlooker', 'A standing man smokes a long pipe as he follows the game.'),
    sp(0.761, 0.433, 0.08, 'Players', 'Two seated men bend their heads over the cards they hold.'),
], ['Metropolitan Museum of Art: The Card Players', 'https://www.metmuseum.org/art/collection/search/437049'])
A('MET437050', 'Soldier Playing the Theorbo', 'A cheerful soldier in high boots props one foot on a stool and plays a long-necked lute.\nThe theorbo had extra bass strings carried on an extended neck. Meissonier, who loved costume of past centuries, renders the leather, linen and polished wood with remarkable precision. The mood is merry and light-hearted.', [
    sp(0.47, 0.23, 0.08, 'Singing face', 'He tilts his head back under a broad hat as he sings.'),
    sp(0.594, 0.282, 0.1, 'Theorbo', 'The long instrument stretches diagonally across the picture. Its strings gleam.'),
], ['Metropolitan Museum of Art: Soldier Playing the Theorbo', 'https://www.metmuseum.org/art/collection/search/437050'])
A('MET437148', 'Flowers in a Blue Vase', 'A mass of white, yellow and red flowers rises from a blue vase against a dark ground.\nMonticelli, who worked in Marseille, built his pictures from thick, jewel-like dabs of paint. His rich textures impressed Vincent van Gogh, who admired him greatly and painted flowers in a related manner. The effect is rich.', [
    sp(0.589, 0.249, 0.12, 'Blossoms', 'Heavy strokes make each flower stand up from the surface.'),
    sp(0.530, 0.689, 0.09, 'Blue vase', 'Flecks of turquoise and gold suggest a glazed, patterned vessel.'),
], ['Metropolitan Museum of Art: Flowers in a Blue Vase', 'https://www.metmuseum.org/art/collection/search/437148'])
A('MET437218', 'The Card Party', 'Two women and two men gather at a table covered with a carpet, playing at cards.\nNetscher trained with Gerard ter Borch and became known for elegant interiors. The gleaming satin skirts, a little dog on a stool and the warm curtain show a world of comfort and polite leisure.', [
    sp(0.301, 0.459, 0.09, 'Standing woman', 'Her golden gown catches the light as she turns to the table.'),
    sp(0.500, 0.722, 0.05, 'Little dog', 'A small spaniel sits up on a cushioned stool. It watches calmly.'),
], ['Metropolitan Museum of Art: The Card Party', 'https://www.metmuseum.org/art/collection/search/437218'])
A('MET437259', 'Troops at Rest', 'Soldiers, women and pack animals pause at a camp below a ruined tower.\nPater was a pupil of Watteau and painted many such scenes of army life. Instead of fighting, he shows cooking, gossip and weary rest, all set down with light, feathery touches under a bright sky. The mood is relaxed.', [
    sp(0.722, 0.686, 0.1, 'Resting group', 'Men and women sit and lie on the ground in easy talk.'),
    sp(0.559, 0.318, 0.09, 'Tower', 'An old turret rises from the haze behind the camp.'),
], ['Metropolitan Museum of Art: Troops at Rest', 'https://www.metmuseum.org/art/collection/search/437259'])
A('MET437354', 'The Drummond Children', 'Three children pause with a pony under dark trees, lit by a glowing sky.\nRaeburn was the leading portrait painter in Edinburgh. One boy sits astride, another holds the animal, and a girl in white stands apart, so that the formal portrait reads as a lively outdoor adventure. The light is dramatic.', [
    sp(0.297, 0.332, 0.09, 'Young rider', 'He sits on the pony wearing a tall feathered hat.'),
    sp(0.810, 0.628, 0.09, 'Girl in white', 'Her pale dress shines against the shadows of the wood.'),
], ['Metropolitan Museum of Art: The Drummond Children', 'https://www.metmuseum.org/art/collection/search/437354'])
A('MET437452', 'Lady Smith (Charlotte Delaval) and Her Children', 'A mother in a huge plumed hat gathers her three young children close around her.\nReynolds was skilled at making family portraits feel spontaneous. The clasping arms, turning heads and soft fabrics link the figures into one warm group against a dark tree and a cloudy sky. The affection feels real.', [
    sp(0.38, 0.344, 0.09, 'Mother', 'She looks aside from beneath a towering hat of ribbons and feathers.'),
    sp(0.786, 0.501, 0.09, 'Child in white', 'A dark-haired child looks out brightly from the edge of the group.'),
], ['Metropolitan Museum of Art: Lady Smith (Charlotte Delaval) and Her Children', 'https://www.metmuseum.org/art/collection/search/437452'])
A('MET437468', 'The Portico of a Country Mansion', 'A grand ruined portico and staircase open onto a garden where a tall fountain plays.\nHubert Robert spent years in Italy and became famous for imaginary views with classical architecture. Small lively figures on the steps and a slender tree add movement and give scale to the stonework. The effect is grand.', [
    sp(0.311, 0.397, 0.1, 'Columns', 'Tall classical pillars carry a broken entablature overgrown with plants.'),
    sp(0.64, 0.772, 0.08, 'Fountain', 'A high jet of water rises white against the trees.'),
], ['Metropolitan Museum of Art: The Portico of a Country Mansion', 'https://www.metmuseum.org/art/collection/search/437468'])
A('MET437471', 'Aqueduct in Ruins', 'A long line of broken arches crosses the countryside behind a fountain where sheep come to drink.\nRobert delighted in the meeting of ancient remains and everyday life. A statue of an armed goddess stands above the basin, while a shepherd watches from a grassy mound. The mood is calm and timeless.', [
    sp(0.122, 0.497, 0.08, 'Shepherd', 'Wrapped in a cloak, he stands with his dog on the rise.'),
    sp(0.790, 0.296, 0.08, 'Statue', 'The helmeted figure lifts an arm above the old fountain.'),
], ['Metropolitan Museum of Art: Aqueduct in Ruins', 'https://www.metmuseum.org/art/collection/search/437471'])
A('MET437513', 'Still Life with Ham', 'A cut ham, a dark bottle and a silver cup stand on a white tablecloth with a folded newspaper.\nPhilippe Rousseau was a successful French painter of still life in the tradition of Chardin. A letter and a sprig of bay suggest a meal about to begin, observed with quiet pleasure.', [
    sp(0.476, 0.547, 0.09, 'Ham', 'Pink slices show where the joint has already been carved.'),
    sp(0.732, 0.483, 0.08, 'Bottle', 'The dark glass rises as the tallest shape on the table.'),
], ['Metropolitan Museum of Art: Still Life with Ham', 'https://www.metmuseum.org/art/collection/search/437513'])
A('MET437754', 'After the Ball', 'A young woman in white comforts her companion, who bows over her hand in distress.\nAlfred Stevens, a Belgian working in Paris, specialised in scenes of fashionable women. Lamplight, lace and a richly patterned shawl surround a private moment whose cause is left for the viewer to imagine. The mood is tender.', [
    sp(0.481, 0.292, 0.07, 'Comforting friend', 'She looks down with concern as she stands over the other.'),
    sp(0.845, 0.303, 0.06, 'Lamp', 'The glowing oil lamp marks the late hour of the night.'),
], ['Metropolitan Museum of Art: After the Ball', 'https://www.metmuseum.org/art/collection/search/437754'])
A('MET437755', 'In the Studio', "Three women meet in an artist's studio hung with pictures, a mirror and Japanese objects.\nOne sits as a model on a red sofa, one visits in dark street dress and one leans on the easel. Stevens offers a rare view of women at the centre of the world of painting.", [
    sp(0.766, 0.159, 0.09, 'Painter at the easel', 'She leans beside her canvas, watching the others. She waits.'),
    sp(0.386, 0.142, 0.08, 'Convex mirror', 'The round glass reflects the room from the crowded wall.'),
], ['Metropolitan Museum of Art: In the Studio', 'https://www.metmuseum.org/art/collection/search/437755'])
A('MET437756', 'The Japanese Robe', 'A woman in a blue kimono stands before a mirror, holding a small embroidered bag.\nJapanese goods were the height of fashion in Paris after trade with Japan expanded. Stevens sets the patterned silk against deep red, and the reflection lets the viewer glimpse her thoughtful face. The effect is calm and rich.', [
    sp(0.477, 0.287, 0.07, 'Reflection', 'The mirror returns her face and shoulders from the other side.'),
    sp(0.336, 0.544, 0.11, 'Kimono', 'Small flowers are scattered across the turquoise silk. It falls softly.'),
], ['Metropolitan Museum of Art: The Japanese Robe', 'https://www.metmuseum.org/art/collection/search/437756'])
A('MET437834', 'Mademoiselle Nys', 'A woman in a yellow hat is sketched in swift lines on bare brown support.\nToulouse-Lautrec painted performers and friends from the Paris night. Here the face alone is finished, while hat, collar and dress are drawn with a few rapid strokes, and the inscription dedicates the work. The effect is fresh.', [
    sp(0.477, 0.397, 0.09, 'Face', 'Pale paint and red lips bring the features forward. She looks aside.'),
    sp(0.826, 0.083, 0.09, 'Inscription', 'The painted dedication, signature and date fill the upper corner.'),
], ['Metropolitan Museum of Art: Mademoiselle Nys', 'https://www.metmuseum.org/art/collection/search/437834'])
A('MET437836', 'Albert (René) Grenier (1858–1925)', "A young man with a small beard, white shirt and dark waistcoat gazes to one side.\nGrenier was a painter and friend who studied alongside Toulouse-Lautrec. The face is closely modelled, while the warm background and sleeves are brushed in freely, showing the artist's early command of likeness. The effect is direct.", [
    sp(0.392, 0.291, 0.09, 'Pale eyes', 'His cool, direct gaze gives the portrait its intensity. He seems thoughtful.'),
    sp(0.364, 0.698, 0.1, 'Waistcoat', 'A dark solid shape sets off the white sleeves and collar.'),
], ['Metropolitan Museum of Art: Albert (René) Grenier (1858–1925)', 'https://www.metmuseum.org/art/collection/search/437836'])
A('MET437935', 'An Old Bridge at Hendon, Middlesex', 'A stone bridge with a wooden rail spans a quiet stream under a sky of bright clouds.\nWatts painted the rural scenery near London with careful detail, in a manner close to Constable. Cattle wade below, travellers cross above, and leaning fences lead the eye through the foreground. The day looks calm.', [
    sp(0.254, 0.608, 0.08, 'Arch', 'The old stone arch is mirrored in the still water.'),
    sp(0.315, 0.523, 0.05, 'Traveller', 'A small figure in red points the way on the bridge.'),
], ['Metropolitan Museum of Art: An Old Bridge at Hendon, Middlesex', 'https://www.metmuseum.org/art/collection/search/437935'])
A('MET437964', 'Frieda Schiff (1876–1958), Later Mrs. Felix M. Warburg', 'A young woman in a pale pink gown with vast puffed sleeves tilts her head toward the viewer.\nZorn, a Swedish painter much in demand in America, was admired for dazzling speed and ease. Broad sweeping strokes turn the silk into a play of light, while the face stays clear and composed.', [
    sp(0.589, 0.23, 0.08, 'Face', 'Dark hair and a steady look give her a confident presence.'),
    sp(0.375, 0.397, 0.11, 'Puffed sleeve', 'Rapid strokes of pink and white build the airy fabric.'),
], ['Metropolitan Museum of Art: Frieda Schiff (1876–1958), Later Mrs. Felix M. Warburg', 'https://www.metmuseum.org/art/collection/search/437964'])
A('MET437965', 'Edward R. Bacon (1846–1915)', 'A man with a moustache, dressed in a dark coat, stands with one hand on his hip.\nBacon was an American lawyer and art collector. Zorn lets the black suit merge into the shadowy ground, so that light falls almost entirely on the face, collar and hand. The pose is relaxed and assured.', [
    sp(0.553, 0.258, 0.07, 'Face', 'Strong light picks out the forehead and heavy moustache. The gaze is calm.'),
    sp(0.783, 0.775, 0.07, 'Hand', 'The pale hand makes a second point of brightness. It rests lightly.'),
], ['Metropolitan Museum of Art: Edward R. Bacon (1846–1915)', 'https://www.metmuseum.org/art/collection/search/437965'])
A('MET437988', 'Princess Pauline Metternich (1836–1921) on the Beach', 'A woman in a flowing white dress with a red underskirt walks along the shore.\nThe princess was a celebrated leader of fashion at the court of Napoleon III. Boudin, known for breezy beach scenes, captures her with a few crisp strokes against a plain blue sea and sky. The wind is brisk.', [
    sp(0.497, 0.25, 0.07, 'Profile', 'Her dark hat and hair stand out clearly against the pale sky.'),
    sp(0.497, 0.835, 0.09, 'Red underskirt', 'A flash of scarlet shows as she steps along the sand.'),
], ['Metropolitan Museum of Art: Princess Pauline Metternich (1836–1921) on the Beach', 'https://www.metmuseum.org/art/collection/search/437988'])
A('MET438030', 'Valley of the River Loire', 'A broad plain with winding water and dark clumps of trees stretches under a vast cloudy sky.\nDupré was one of the Barbizon painters who renewed French landscape. The high viewpoint and very low horizon give most of the picture to the clouds, conveying openness and fresh, shifting weather. The mood is calm.', [
    sp(0.507, 0.218, 0.14, 'Clouds over the plain', 'Banks of white cloud drift across the blue expanse. Light shifts below.'),
    sp(0.656, 0.752, 0.07, 'Wooded island', 'A dense group of trees rises beside the pale river.'),
], ['Metropolitan Museum of Art: Valley of the River Loire', 'https://www.metmuseum.org/art/collection/search/438030'])
A('MET438031', 'Summer Flowers', 'A generous bouquet of roses, phlox and red blooms fills a bowl on a dark table.\nFantin-Latour painted such arrangements in the country during the summer months. A warm plain wall sets off each petal, and a few fallen flowers break the order of the composition. The effect is rich, natural and unforced.', [
    sp(0.498, 0.41, 0.13, 'Bouquet', 'Cream, yellow and crimson blooms crowd together in loose profusion.'),
    sp(0.732, 0.87, 0.05, 'Fallen blooms', 'A rose and buds lie on the edge of the table.'),
], ['Metropolitan Museum of Art: Summer Flowers', 'https://www.metmuseum.org/art/collection/search/438031'])
A('MET438099', "The Public Viewing David's Coronation at the Louvre", 'A crowd of men, women and children presses before a huge painting of the coronation of Napoleon.\nBoilly was a sharp observer of Parisian life. Some visitors consult leaflets, others point or look around, so that the audience becomes as lively a subject as the famous picture above it. The mood is excited.', [
    sp(0.386, 0.327, 0.11, 'The great canvas', "David's vast ceremonial scene hangs above the heads of the crowd."),
    sp(0.346, 0.736, 0.09, 'Visitors', 'A woman in a white gown stands at the front of the throng.'),
], ["Metropolitan Museum of Art: The Public Viewing David's Coronation at the Louvre", 'https://www.metmuseum.org/art/collection/search/438099'])
A('MET438374', 'A Beach with Fishing Boats', 'Fishing folk and carts scatter across a sandy shore beneath rolling brown clouds.\nVan Goyen was a master of the so-called tonal style, using a few earthy colours to unite land, sea and air. Tiny figures and distant masts convey the busy life of the Dutch coast. The air feels damp and windy.', [
    sp(0.712, 0.623, 0.08, 'Horse cart', 'A loaded wagon makes its way down from the dunes.'),
    sp(0.427, 0.592, 0.06, 'Sail', 'A tall sail marks where a boat has come ashore.'),
], ['Metropolitan Museum of Art: A Beach with Fishing Boats', 'https://www.metmuseum.org/art/collection/search/438374'])
A('MET438640', 'Mountainous Landscape at Vicovaro', 'Green and tawny hills roll beneath a bright sky with heaped white clouds, above the towers of a small town.\nSimon Denis, a painter from Antwerp, worked in Italy and made fresh oil sketches out of doors. His studies of light and weather were unusually direct for their time. The air is clear.', [
    sp(0.753, 0.242, 0.11, 'Summit cloud', 'A brilliant mass of cloud builds up over the summits.'),
    sp(0.732, 0.922, 0.06, 'Town towers', 'Dark roofs and towers sit low in the foreground. They seem small.'),
], ['Metropolitan Museum of Art: Mountainous Landscape at Vicovaro', 'https://www.metmuseum.org/art/collection/search/438640'])
A('MET438641', 'Mountainous Landscape at Tivoli', 'A wooded hillside and rocky ridge rise behind a flat green field under a pale pink sky.\nDenis painted this study on paper near Tivoli, a town outside Rome that drew many artists. Simple bands of colour and soft evening light give the sketch a remarkably modern clarity. The mood is calm.', [
    sp(0.539, 0.429, 0.1, 'Ridge', 'The blue-green mountain forms a long profile against the sky.'),
    sp(0.183, 0.768, 0.09, 'Dark grove', 'A dark grove marks the foot of the slope. It adds depth.'),
], ['Metropolitan Museum of Art: Mountainous Landscape at Tivoli', 'https://www.metmuseum.org/art/collection/search/438641'])
A('MET438642', 'Cloud Study (Early Evening)', 'Towering clouds tinged with cream, grey and pink fill the sky above a thin strip of land.\nDenis was among the early artists to paint the sky for its own sake. Such rapid studies helped painters understand changing forms and light before they composed larger landscapes in the studio. The mood is calm.', [
    sp(0.397, 0.552, 0.14, 'Lit cloud', 'The sunlit heap of cloud glows at the centre of the sheet.'),
    sp(0.508, 0.925, 0.07, 'Strip of land', 'A narrow line of dark land gives the sky its immense scale.'),
], ['Metropolitan Museum of Art: Cloud Study (Early Evening)', 'https://www.metmuseum.org/art/collection/search/438642'])
A('MET438950', 'A Storm off the Normandy Coast', 'Waves crash against dark rocks while a red sun burns through black storm clouds.\nIsabey was a Romantic painter of the sea who often worked in Normandy. Thick, whirling strokes merge water, spray and sky, evoking the violence of nature more than any particular place. The effect is dramatic and almost abstract.', [
    sp(0.732, 0.555, 0.06, 'Low sun', 'A fiery glow sinks toward the horizon beneath the clouds.'),
    sp(0.244, 0.833, 0.11, 'Breaking waves', 'White foam is flung against the rocks in the foreground.'),
], ['Metropolitan Museum of Art: A Storm off the Normandy Coast', 'https://www.metmuseum.org/art/collection/search/438950'])
A('MET439122', 'Gothic Windows in the Ruins of the Monastery at Oybin', 'A tall pointed window in a ruined stone wall frames blue sky and young fir trees.\nCarus was a physician and scientist as well as a painter, and a close associate of Caspar David Friedrich in Dresden. The ruin invites quiet thought about time, faith and nature. The stillness is profound and calm.', [
    sp(0.504, 0.329, 0.1, 'Tracery', 'Carved stonework still traces the head of the empty window.'),
    sp(0.722, 0.853, 0.07, 'Fir tree', 'A young evergreen grows where the monastery once stood. Nature has returned.'),
], ['Metropolitan Museum of Art: Gothic Windows in the Ruins of the Monastery at Oybin', 'https://www.metmuseum.org/art/collection/search/439122'])
A('MET440726', "The Artist's Sitting Room in Ritterstrasse", 'Daylight filters through patterned red curtains into a quiet room with a desk and dark furniture.\nMenzel painted this private study of his Berlin home. Its free handling and close attention to light were far ahead of the taste of the time, when he was known for historical scenes. The room feels hushed.', [
    sp(0.455, 0.334, 0.11, 'Curtains', 'The drawn fabric glows where the sun strikes it from behind.'),
    sp(0.24, 0.689, 0.09, 'Desk', 'A small writing table stands near the window on the polished floor.'),
], ["Metropolitan Museum of Art: The Artist's Sitting Room in Ritterstrasse", 'https://www.metmuseum.org/art/collection/search/440726'])
A('MET440729', 'Spring Morning', 'A woman in a striped dress shades her eyes beneath a yellow parasol in a lush garden.\nTissot, a French painter who moved to London, loved fashionable costume. Reeds and broad leaves crowd the foreground pond, setting the elegant figure within a tangle of fresh spring growth. The scene feels cool and bright.', [
    sp(0.417, 0.136, 0.08, 'Parasol', 'The pale yellow sunshade forms a halo around her hat.'),
    sp(0.625, 0.438, 0.1, 'Broad leaves', "Large plants at the water's edge partly screen her from view."),
], ['Metropolitan Museum of Art: Spring Morning', 'https://www.metmuseum.org/art/collection/search/440729'])
A('MET441115', 'Self-Portrait', 'A man in a loose grey coat turns in his chair and looks intently at the viewer.\nMengs was among the most admired painters in Europe and a champion of the new classical taste. He presents himself simply, at work, with smooth modelling and a searching, serious expression. The effect is calm and frank.', [
    sp(0.558, 0.271, 0.09, 'Face', 'His direct gaze suggests an artist studying himself in a mirror.'),
    sp(0.788, 0.929, 0.07, 'Hand', 'His hand holds the tools of his craft at the lower edge.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/441115'])
A('MET441350', 'An Egyptian in a Doorway', 'A man in white linen leans in a doorway between two sturdy red painted columns.\nAlma-Tadema drew on careful study of ancient objects to imagine daily life in the distant past. Bright decoration, stone steps and a glimpse of garden make the scene feel solid and real. The mood is quiet and watchful.', [
    sp(0.535, 0.328, 0.07, 'Face', 'Dark hair frames a level gaze from the shade of the door.'),
    sp(0.282, 0.448, 0.06, 'Painted column', 'A band of hieroglyphs runs down the red shaft. It catches light.'),
], ['Metropolitan Museum of Art: An Egyptian in a Doorway', 'https://www.metmuseum.org/art/collection/search/441350'])
A('MET629928', 'Potted Pansies', 'Yellow and deep purple pansies spill from clay pots against a plain brown ground.\nFantin-Latour gave even the humblest garden flowers close attention. Thick touches of paint describe velvety petals and small leaves, and the modest scale invites the viewer to look closely. The effect is intimate, fresh and unpretentious, like a glance at a windowsill.', [
    sp(0.365, 0.613, 0.08, 'Yellow pansy', 'A broad bloom with a dark centre faces the viewer.'),
    sp(0.540, 0.284, 0.08, 'Purple blooms', 'Dark velvety flowers rise above the rest of the plant.'),
], ['Metropolitan Museum of Art: Potted Pansies', 'https://www.metmuseum.org/art/collection/search/629928'])
A('MET782306', 'A Deerhound', 'A lean tawny hound stands among rocks and grasses with distant blue hills behind.\nLandseer was the most popular animal painter in Victorian Britain and loved the Scottish Highlands. The dog is fully worked, while the landscape is left as a rapid, lively sketch. The dog seems alert and ready to move.', [
    sp(0.246, 0.260, 0.08, 'Head', 'The long narrow muzzle and collar are drawn with great care.'),
    sp(0.534, 0.418, 0.11, 'Lean body', 'Muscles and ribs show the build of a swift runner.'),
], ['Metropolitan Museum of Art: A Deerhound', 'https://www.metmuseum.org/art/collection/search/782306'])
A('MET788905', 'Schloss Milkel in Moonlight', 'A country house rises behind a lacework of bare branches under a moonlit, cloudy sky.\nCarus painted many night scenes, following the Romantic taste for moonlight and solitude. One warm lit window contrasts with the cool blue air and suggests someone still awake inside. The silence of the garden is almost audible.', [
    sp(0.455, 0.280, 0.05, 'Moon', 'A small bright disc breaks through the drifting clouds. It lights the sky.'),
    sp(0.720, 0.493, 0.05, 'Lit window', 'An orange glow shows the only sign of life in the house.'),
], ['Metropolitan Museum of Art: Schloss Milkel in Moonlight', 'https://www.metmuseum.org/art/collection/search/788905'])

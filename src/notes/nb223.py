# Batch 223: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA161673', 'Autumn Evening with Full Moon on Musashino Plain', 'A large moon sinks into tall autumn grasses and flowers beneath a sky of gold.\nThis Japanese folding screen of the early 1600s evokes the Musashino plain, long celebrated in poetry. The moon sits low among the plants, so that the viewer seems to stand in the field itself.', [
    sp(0.417, 0.664, 0.08, 'Moon', 'A great pale disc is half hidden among the grasses near the centre.'),
    sp(0.285, 0.561, 0.07, 'Autumn flowers', 'Small white blooms sparkle against the darker stems and leaves of the meadow.'),
    sp(0.488, 0.208, 0.11, 'Gold sky', 'Broad gold leaf across the upper panels stands for the glowing evening air.'),
], ['Cleveland Museum of Art: Autumn Evening with Full Moon on Musashino Plain', 'https://clevelandart.org/art/2000.4.2'])
A('CMA152292', 'Entertainment Scene', 'Elegantly dressed men and women sit, lounge and stroll as music is played.\nMiyagawa Chōshun, an ukiyo-e artist who worked chiefly in painting, made this in the early eighteenth century. The richly patterned robes are picked out in fresh colour against a plain ground.', [
    sp(0.183, 0.477, 0.08, 'Musician', 'A man in green holds a stringed instrument among seated companions.'),
    sp(0.447, 0.393, 0.08, 'Lounging group', 'Figures lean together at their ease in the middle of the scene.'),
    sp(0.783, 0.505, 0.08, 'Standing women', 'Women in trailing patterned robes make a graceful procession at the right.'),
], ['Cleveland Museum of Art: Entertainment Scene', 'https://clevelandart.org/art/1985.17'])
A('CMA152442', 'Evening Shower', "A lone traveller bends under a tilted umbrella as wind and rain sweep across the land.\nKano Tan'yū, the leading painter of the Kano school in the seventeenth century, conveys the storm with a few swift washes and lines of ink, leaving most of the surface soft grey.", [
    sp(0.488, 0.653, 0.09, 'Traveller', 'The figure hunches forward, clutching an umbrella against the gusts.'),
    sp(0.153, 0.118, 0.1, 'Overhanging cliff', 'A dark, dripping mass of ink hangs into the upper corner.'),
    sp(0.325, 0.876, 0.09, 'Windblown ground', 'Quick strokes show grasses and water lashed by the sudden downpour.'),
], ['Cleveland Museum of Art: Evening Shower', 'https://clevelandart.org/art/1985.27'])
A('CMA151337', 'Fish and Rock; Fish and Seaweed', 'Two tall scrolls show small fish swimming, one pair beside a misty rock and another among water plants.\nThe painter signed or sealed as Rinkyo and worked around the late sixteenth century. With only ink and bare paper, the water is felt although it is never drawn.', [
    sp(0.164, 0.626, 0.08, 'Misty rock', 'Wet washes build a craggy form that fades softly into the paper.'),
    sp(0.387, 0.835, 0.07, 'Swimming fish', 'Slender fish turn through the empty space of the left scroll.'),
    sp(0.751, 0.459, 0.08, 'Long reed', 'A single fine stem arches high over the fish on the right.'),
], ['Cleveland Museum of Art: Fish and Rock; Fish and Seaweed', 'https://clevelandart.org/art/1983.186'])
A('CMA136312', 'Arrival of the "Southern Barbarians"', 'A crowded screen of gold shows European traders and priests arriving in a Japanese port town.\nPainted around 1600, it belongs to a popular type called nanban screens. Foreign costumes, a ship, cargo and busy streets record the curiosity stirred by these visitors from the south.', [
    sp(0.122, 0.851, 0.09, 'Ship', 'A vessel and boats on dark waves bring goods ashore at the lower left.'),
    sp(0.814, 0.403, 0.09, 'Buildings', 'Open rooms and tiled roofs reveal people watching from inside.'),
    sp(0.214, 0.672, 0.09, 'Procession', 'Visitors in wide trousers and hats throng the street with their attendants.'),
], ['Cleveland Museum of Art: Arrival of the "Southern Barbarians"', 'https://clevelandart.org/art/1960.193.1'])
A('CMA86112', 'Landscape (one of a pair)', 'Boats lie by a snowy shore under a gnarled pine, with rows of tree topped hills beyond.\nUnkoku Tōyo belonged to a school that claimed descent from the style of Sesshū. Firm outlines and pale blue water give this seventeenth century view a clear, cool structure.', [
    sp(0.561, 0.653, 0.06, 'Sailing boat', 'A mast and sail stand out against the open water.'),
    sp(0.888, 0.631, 0.06, 'Pine', 'The twisting trunk climbs from the rocks and spreads flat needles.'),
    sp(0.670, 0.298, 0.08, 'Hills', 'Rounded slopes recede in soft washes, dotted with tiny trees.'),
], ['Cleveland Museum of Art: Landscape (one of a pair)', 'https://clevelandart.org/art/2015.469.1'])
A('CMA95337', 'Chinese Sages in a Garden', 'Scholars gather in a garden of great pines, bamboo and streams to read, talk and write.\nThis Japanese painting, dated 1888, looks back to the ideal of the Chinese literary gathering. Bright touches of red and blue pick out the many small figures within the greenery.', [
    sp(0.694, 0.334, 0.09, 'Great pine', 'Layered blue green boughs rise above the party the scholarly party below.'),
    sp(0.286, 0.668, 0.09, 'Company', 'A cluster of robed figures bends over a table of papers.'),
    sp(0.755, 0.104, 0.08, 'Distant mountain', 'A rounded peak fades into the mist at the top of the sheet.'),
], ['Cleveland Museum of Art: Chinese Sages in a Garden', 'https://clevelandart.org/art/1916.1103'])
A('CMA164636', 'Winter Scene with Plum Trees and Pheasants', "An ancient plum tree heaves across a screen, its branches laden with snow.\nKano Naonobu, younger brother of Kano Tan'yū, painted it in the earlier seventeenth century. Birds shelter near white camellias while the long branches reach into a great expanse of muted gold.", [
    sp(0.386, 0.341, 0.09, 'Old trunk', 'The thick, contorted trunk surges diagonally through the composition of the screen.'),
    sp(0.224, 0.5, 0.06, 'Birds', 'Shy dark birds huddle close beside the snowy wood for shelter.'),
    sp(0.132, 0.795, 0.09, 'Snow', 'Heaped white masses weigh down the lower left corner of the screen.'),
], ['Cleveland Museum of Art: Winter Scene with Plum Trees and Pheasants', 'https://clevelandart.org/art/2006.142.2'])
A('CMA155852', 'Monkeys', 'One monkey swings down a long arm from a cliff toward another sitting below.\nThe painting, signed Gyokutei, dates from around 1800. Soft brushwork makes the fur seem thick and warm, in contrast with the sharp accents used for the rocks.', [
    sp(0.682, 0.334, 0.08, 'Upper monkey', 'The animal clings above and peers down toward its companion.'),
    sp(0.512, 0.553, 0.06, 'Reaching arm', 'A very long arm stretches down and joins the two halves.'),
    sp(0.341, 0.814, 0.08, 'Seated monkey', 'The second monkey crouches and looks up from its ledge.'),
], ['Cleveland Museum of Art: Monkeys', 'https://clevelandart.org/art/1991.156'])
A('CMA153736', 'Winter and Summer Flowers', 'Pine boughs, old trunks and white blossoms drift over a warm golden ground.\nKaihō Yūshō, a major master of the Momoyama age, painted this screen around 1600. Much of the surface is left open, so that each brushed branch seems to float in mist.', [
    sp(0.692, 0.396, 0.07, 'White blossoms', 'Clear white flowers with green leaves give the only strong colour.'),
    sp(0.214, 0.418, 0.08, 'Pine needles', 'Soft dark sprays of needles fade in and out of the haze.'),
    sp(0.407, 0.242, 0.08, 'Twisted branch', 'A pale, coiling limb is drawn with fast, dry strokes.'),
], ['Cleveland Museum of Art: Winter and Summer Flowers', 'https://clevelandart.org/art/1987.40.1'])
A('CMA79580', 'Chinese Pavilions in a Landscape', 'Pavilions, pines and cliffs look out over a broad river dotted with boats.\nUnkoku Tōeki worked in the tradition of Sesshū in the seventeenth century. This screen arranges an imagined Chinese landscape with firm ink lines and wide, restful spaces.', [
    sp(0.895, 0.785, 0.07, 'Riverside house', 'Tiled roofs nestle among bare trees at the right of the composition.'),
    sp(0.814, 0.284, 0.08, 'Cliff retreat', 'A building perches high on an overhanging mountain above the river.'),
    sp(0.142, 0.873, 0.08, 'Boats', 'Masts and hulls mark the moorings along the lower shore.'),
], ['Cleveland Museum of Art: Chinese Pavilions in a Landscape', 'https://clevelandart.org/art/2015.471'])
A('CMA147410', 'Summer Night; Winter Day', 'A moon glows above a hazy shore on one screen, and snowy hills lie silent on the other.\nMaruyama Ōkyo dated these screens 1784. Founder of a school prized for close observation, he here uses delicate washes to capture light, weather and season.', [
    sp(0.291, 0.191, 0.05, 'Summer moon', 'A small white disc shines through bands of dark cloud.'),
    sp(0.712, 0.307, 0.08, 'Island trees', 'A dim grove emerges from the mist across the water.'),
    sp(0.407, 0.834, 0.11, 'Snowy hill', 'Unpainted and lightly shaded silk forms a great slope of snow.'),
], ['Cleveland Museum of Art: Summer Night; Winter Day', 'https://clevelandart.org/art/1973.156'])
A('CMA125886', 'Birds and Flowers', 'Peafowl stand on a rock beneath a pine, surrounded by peonies, irises and small birds.\nThe screen is attributed to Kano Mitsunobu, who headed the Kano school around 1600. Bright mineral colours on gold make a festive image of plenty and good fortune.', [
    sp(0.417, 0.596, 0.08, 'Peacock', 'A long tailed bird turns its crested head at the centre.'),
    sp(0.051, 0.511, 0.07, 'White peonies', 'Large blossoms open against the rocks at the left of the screen.'),
    sp(0.203, 0.149, 0.08, 'Pine boughs', 'Dark clusters of needles spread across the top of the screen.'),
], ['Cleveland Museum of Art: Birds and Flowers', 'https://clevelandart.org/art/1948.128.2'])
A('CMA151973', 'Susuki Grass', 'Slender blades of pampas grass arch in rhythmic sweeps across six panels.\nMade around 1525, this Japanese screen turns a single autumn plant into the whole subject. The repeated curves over pale paper feel like wind moving through a field.', [
    sp(0.195, 0.493, 0.09, 'Arching blades', 'Long green strokes bend together in the same direction across the panels.'),
    sp(0.508, 0.766, 0.1, 'Rhythm', 'Crossing leaves build a lively pattern over the folds of the screen.'),
    sp(0.038, 0.424, 0.05, 'Border', 'A checked blue fabric frames the painted panels like a textile mount.'),
], ['Cleveland Museum of Art: Susuki Grass', 'https://clevelandart.org/art/1984.43.2'])
A('CMA152252', 'Dragon and Tiger', 'A dragon coils through storm clouds on one screen while a tiger crouches by waves and bamboo on the other.\nThe pair is attributed to Soga Nichokuan. Dragon and tiger are an old East Asian pairing that joins the powers of sky and earth, wind and water.', [
    sp(0.732, 0.219, 0.09, 'Dragon head', 'Horns, whiskers and claws burst out of the dark cloud.'),
    sp(0.671, 0.768, 0.09, 'Tiger', 'The striped animal lowers its head and stares with wide eyes.'),
    sp(0.153, 0.68, 0.09, 'Great wave', 'A smooth curling crest rises at the far left of the lower screen.'),
], ['Cleveland Museum of Art: Dragon and Tiger', 'https://clevelandart.org/art/1985.134'])
A('CMA143752', 'Flowers and Grasses', 'Chrysanthemums, bush clover and other autumn plants spread along a screen in loose drifts.\nKitagawa Sōsetsu, active in the middle of the seventeenth century, followed the decorative manner of the Sōtatsu circle, mixing fine colour with plenty of open paper.', [
    sp(0.58, 0.781, 0.08, 'Red blooms', 'Small bursts of red enliven the thickest group of plants.'),
    sp(0.102, 0.575, 0.09, 'Left thicket', 'White and pale flowers crowd around a simple support of bamboo stakes.'),
    sp(0.814, 0.349, 0.09, 'Leafy shrub', 'Fine sprays of leaves lean in from the right of the screen.'),
], ['Cleveland Museum of Art: Flowers and Grasses', 'https://clevelandart.org/art/1968.193.1'])
A('CMA145425', 'Plum Blossoms', "Slim upright shoots and knotted old branches of plum are brushed in ink, dotted with small blossoms.\nThis Japanese scroll of the fourteenth century reflects the taste of Zen monasteries, where the plum, blooming at winter's end, stood for endurance and purity.", [
    sp(0.409, 0.191, 0.06, 'Upper sprigs', 'Tiny flowers and buds cluster along the thin upward stems.'),
    sp(0.219, 0.900, 0.06, 'Old wood', 'The dark, gnarled base contrasts with the straight young growth.'),
    sp(0.597, 0.540, 0.06, 'Straight shoots', 'Long fine lines shoot up through the open ground of the scroll.'),
], ['Cleveland Museum of Art: Plum Blossoms', 'https://clevelandart.org/art/1970.75'])
A('CMA152855', 'Mountains and Ravine', 'Ridge after jagged ridge fills the view, separated by drifting mist.\nSuzuki Fuyō, a painter of the literati movement, dated this landscape 1805. The restless rock forms, built with repeated strokes, give the range an almost wave like motion.', [
    sp(0.445, 0.748, 0.1, 'Jagged ridges', 'Craggy crests march diagonally across the foreground toward the upper right.'),
    sp(0.276, 0.430, 0.08, 'Mist', 'Soft bands of cloud separate the near slopes from the far.'),
    sp(0.149, 0.239, 0.08, 'Far peaks', 'Faint blue grey shapes close the distance at the upper left.'),
], ['Cleveland Museum of Art: Mountains and Ravine', 'https://clevelandart.org/art/1985.91'])
A('CMA153357', 'Landscape', 'Tall bare trees stand on a spit of land before a calm lake and low hills.\nZhai Dakun painted this album leaf in 1775 and added lines of poetry above. His dry, light brush and open water follow the refined manner of scholar painting.', [
    sp(0.352, 0.762, 0.09, 'Trees', 'A grove of thin trunks forms the main accent of the leaf.'),
    sp(0.176, 0.125, 0.08, 'Inscription', 'Columns of writing and a red seal balance the hills opposite.'),
    sp(0.813, 0.334, 0.09, 'Far hills', 'Pale peaks float beyond the wide, empty water of the lake.'),
], ['Cleveland Museum of Art: Landscape', 'https://clevelandart.org/art/1986.49.9'])
A('CMA150494', 'Bamboo Landscape', 'A stand of bamboo rises beside rocks on silk darkened by age.\nThe Chinese painting dates from the Southern Song period. Bamboo, which bends without breaking, was long admired as an emblem of a person of integrity.', [
    sp(0.511, 0.621, 0.09, 'Bamboo', 'Feathery leaves crowd the slender upright canes and sway above the rocks.'),
    sp(0.396, 0.893, 0.08, 'Rocks', 'A rounded boulder anchors the plants at the base of the grove.'),
    sp(0.511, 0.197, 0.1, 'Open space', 'The wide, dim upper area leaves the grove quiet and alone.'),
], ['Cleveland Museum of Art: Bamboo Landscape', 'https://clevelandart.org/art/1981.54'])
A('CMA173742', 'Lake Scene', 'Red pillared pavilions and blue green cliffs surround a quiet lake inside a circle of silk.\nThis Chinese painting of the Ming period uses the old blue and green landscape style, whose jewel colours often suggest an idealised or fairy realm.', [
    sp(0.803, 0.227, 0.09, 'Blue cliffs', 'Tall mineral coloured peaks tower at the right of the roundel.'),
    sp(0.337, 0.581, 0.09, 'Pavilions', 'Terraced halls sit among dotted foliage above the shore of the water.'),
    sp(0.412, 0.302, 0.09, 'Lake', 'A broad sheet of still water opens toward distant hills.'),
], ['Cleveland Museum of Art: Lake Scene', 'https://clevelandart.org/art/1915.708'])
A('CMA94611', 'Flowers and Rocks', 'Hibiscus and pomegranate blossoms climb a tall scroll beside a blue green garden rock.\nThe Chinese painter is not recorded; the work dates from the Ming period. Careful outlines and layered colour give each petal and leaf a crisp clarity.', [
    sp(0.466, 0.266, 0.07, 'Red blossoms', 'Bright red flowers scatter along the upper branches near the top.'),
    sp(0.258, 0.458, 0.06, 'White blooms', 'Full pale flowers form the heart of the composition of the tall composition.'),
    sp(0.638, 0.586, 0.06, 'Garden rock', 'A craggy blue stone supports the stems from the right.'),
], ['Cleveland Museum of Art: Flowers and Rocks', 'https://clevelandart.org/art/1915.116'])
A('CMA152557', 'Two Horses', 'A grey horse and a chestnut stand close together against a plain silk ground.\nThe painting is attributed to Yu Yuan, a Chinese artist active in the eighteenth century. Fine shading rounds the bodies, and an inscription fills the upper corner.', [
    sp(0.414, 0.511, 0.08, 'Grey horse', 'The pale horse turns its head back over its own flank.'),
    sp(0.828, 0.449, 0.08, 'Chestnut', 'The red brown horse raises its head, showing a flowing light mane.'),
    sp(0.543, 0.157, 0.08, 'Inscription', 'Columns of writing and red seals sit above the animals.'),
], ['Cleveland Museum of Art: Two Horses', 'https://clevelandart.org/art/1985.372'])
A('CMA150497', 'Dwelling in the Longmian Mountains', 'Scholars sit and stroll among folded rocks, a waterfall and groves in a mountain retreat.\nThe work carries the name of Li Gonglin, the Song dynasty artist who pictured his own country estate. Its fine line drawing turns the landscape into a sequence of places to visit.', [
    sp(0.264, 0.169, 0.08, 'Waterfall', 'A netted column of water drops down the cliff beside the rocks.'),
    sp(0.376, 0.338, 0.07, 'Scholar', 'A small seated figure rests in a hollow of the rocks.'),
    sp(0.854, 0.8, 0.09, 'Grove', 'Rows of trees encircle a thatched building at the lower right.'),
], ['Cleveland Museum of Art: Dwelling in the Longmian Mountains', 'https://clevelandart.org/art/1981.57'])
A('CMA139831', 'Travelers in Autumn Mountains', "Rounded mountains, a thread of waterfall and slender trees rise in this intimate album leaf.\nSheng Mou painted it in the first half of the fourteenth century. Many red collectors' seals around and on the picture show how highly later owners valued it.", [
    sp(0.196, 0.651, 0.06, 'Waterfall', 'A narrow white fall drops through a cleft at the left.'),
    sp(0.419, 0.200, 0.08, 'Main peak', 'The highest summit swells above layers of wooded ridges below it.'),
    sp(0.295, 0.877, 0.08, 'Trees', 'Tall thin trunks with varied foliage line the foreground of the small leaf.'),
], ['Cleveland Museum of Art: Travelers in Autumn Mountains', 'https://clevelandart.org/art/1963.589'])
A('CMA159730', 'Shade of Pines in a Cloudy Valley', 'A towering peak rises above winding water and dense stands of pine.\nWang Jian, one of the orthodox masters of the early Qing, painted it in 1660. Built from countless dry strokes and dots, the mountain seems to spiral upward.', [
    sp(0.567, 0.214, 0.08, 'Summit', 'The great rounded crag dominates the upper half of the scroll.'),
    sp(0.365, 0.763, 0.07, 'Stream', 'A pale ribbon of water zigzags between rocks and trees.'),
    sp(0.189, 0.073, 0.05, 'Inscription', "The painter's writing and seal sit in the open sky."),
], ['Cleveland Museum of Art: Shade of Pines in a Cloudy Valley', 'https://clevelandart.org/art/1997.105'])
A('CMA173750', 'Landscape', 'Sheer cliffs loom above a walled house shaded by a leaning pine.\nThis Chinese hanging scroll was painted during the Qing dynasty by an unrecorded artist. Tiny travellers approach below, dwarfed by the upright masses of rock.', [
    sp(0.593, 0.209, 0.09, 'Cliffs', 'Columns of stone rise out of the mist toward the top.'),
    sp(0.698, 0.668, 0.08, 'House', 'Dark roofs and a gateway gather in the middle ground.'),
    sp(0.279, 0.563, 0.08, 'Pine', 'A crooked pine stretches across toward the buildings near the roofs.'),
], ['Cleveland Museum of Art: Landscape', 'https://clevelandart.org/art/1915.709'])
A('CMA94599', 'Landscape', 'Coiling peaks climb one above another over groves and waterside houses.\nWang Hui was among the most admired painters of Qing China, skilled at recasting the styles of earlier masters. Rich texture strokes knit the whole height of the scroll together.', [
    sp(0.328, 0.24, 0.08, 'Peaks', 'Twisting summits surge upward like rising clouds above the valley.'),
    sp(0.573, 0.459, 0.09, 'Grove', 'Varied trees crowd the middle of the composition of the tall scroll.'),
    sp(0.799, 0.083, 0.05, 'Inscription', 'Lines of calligraphy occupy the sky at upper right of the page.'),
], ['Cleveland Museum of Art: Landscape', 'https://clevelandart.org/art/1915.105'])
A('CMA314457', 'Maharaja Balwant Singh of Ratlam in Procession', 'A ruler on a prancing dark horse rides amid a tight company of mounted nobles.\nKushala painted this Rajasthani work in 1825. The flat green ground and red border set off the bright turbans, trappings and lively legs of the horses.', [
    sp(0.539, 0.451, 0.07, 'Maharaja', 'The ruler sits high on a rearing horse near the centre.'),
    sp(0.203, 0.688, 0.09, 'Riders', 'Courtiers press close together on horses of many colours around their lord.'),
    sp(0.468, 0.085, 0.08, 'Inscription', 'Lines of writing along the top identify the subject of the page.'),
], ['Cleveland Museum of Art: Maharaja Balwant Singh of Ratlam in Procession', 'https://clevelandart.org/art/2018.152'])
A('CMA314497', 'Maharaja Anup Singh of Bikaner Receives a Visitor', 'A seated ruler talks with a standing visitor on a palace terrace under scrolling clouds.\nRuknuddin, the leading painter of the Bikaner court, made this around 1690. Delicate drawing with only touches of colour gives the meeting an airy refinement.', [
    sp(0.559, 0.626, 0.08, 'Seated ruler', 'He leans against a bolster and gestures as he speaks.'),
    sp(0.252, 0.605, 0.08, 'Visitor', 'The standing figure faces him in a long, pale robe.'),
    sp(0.699, 0.23, 0.08, 'Pavilion', 'A domed and columned structure rises behind them on the terrace.'),
], ['Cleveland Museum of Art: Maharaja Anup Singh of Bikaner Receives a Visitor', 'https://clevelandart.org/art/2018.191'])
A('CMA314113', 'King Muchukunda Enters the Realm of Mount Gandhamadana', 'A white bearded king climbs a rocky mountain as the blue skinned god Krishna walks away.\nThe painting is attributed to Fattu, of a famous family of Pahari artists. It illustrates the story of an ancient king who withdraws to the mountains to practise devotion.', [
    sp(0.549, 0.622, 0.07, 'The king', 'Crowned and dressed in orange, he makes his way up the slope.'),
    sp(0.824, 0.649, 0.07, 'Krishna', 'The crowned blue god moves off in flowing garments toward the right.'),
    sp(0.203, 0.351, 0.11, 'Mountain', 'Layered grey rocks tipped with green and red tower upward.'),
], ['Cleveland Museum of Art: King Muchukunda Enters the Realm of Mount Gandhamadana', 'https://clevelandart.org/art/2018.83'])
A('CMA155382', 'Dipak Raga', 'A prince holding a sword kneels on a rug while an attendant waves a fan of feathers over him.\nThis page from a Ragamala, a series picturing musical modes as scenes, was painted in the hills of northern India around 1690, with a blazing yellow ground.', [
    sp(0.544, 0.522, 0.08, 'Prince', 'Richly dressed in red, he sits upright against great cushions.'),
    sp(0.209, 0.417, 0.08, 'Attendant', 'The standing figure holds arrows and a whisk beside the rug.'),
    sp(0.711, 0.167, 0.08, 'Tree', 'A stylised clump of leaves bends over the scene from the right edge.'),
], ['Cleveland Museum of Art: Dipak Raga', 'https://clevelandart.org/art/1990.13'])
A('CMA148853', 'Landscape of the Four Seasons', 'A pair of screens unrolls mountains, inlets, bridges and pavilions through the changing year.\nIt is linked to Yi Sumun, a painter born in Korea who is said to have worked in Japan in the fifteenth century. Ink washes hold the many parts in one calm sweep.', [
    sp(0.508, 0.205, 0.07, 'Mountains', 'Craggy slopes rise at the centre of the upper screen.'),
    sp(0.814, 0.154, 0.07, 'Open water', 'Broad still water separates the headlands on both sides of the screen.'),
    sp(0.447, 0.821, 0.07, 'Pavilions', 'Small roofs among trees mark places for quiet retreat of the water.'),
], ['Cleveland Museum of Art: Landscape of the Four Seasons', 'https://clevelandart.org/art/1976.92'])
A('CMA172785', 'Landscape', 'A river winds past bridges, cottages and busy small figures toward wooded hills.\nPainted in Japan in the nineteenth century, it follows the literati taste for Chinese scenery, with a poem brushed in the sky.', [
    sp(0.583, 0.866, 0.07, 'Boat', 'A boatman sits in a small craft on the water at the bottom.'),
    sp(0.271, 0.125, 0.08, 'Poem', 'Flowing columns of verse fill the upper left above the distant hills.'),
    sp(0.458, 0.647, 0.07, 'Cottage', 'A thatched house with open sides shelters people by the bank.'),
], ['Cleveland Museum of Art: Landscape', 'https://clevelandart.org/art/1915.217'])
A('CMA159835', 'Gathering among the Members of Office Censor-General', 'A small ink landscape with a gathering under tall pines sits above long columns of writing.\nThis Korean work of the eighteenth century commemorates a meeting of officials. Such records were made so that each participant could keep a memory of the occasion.', [
    sp(0.569, 0.173, 0.08, 'Pine', 'A tall dark tree rises from the rocky shore near the roofs.'),
    sp(0.458, 0.288, 0.08, 'Gathering', 'Tiny seated figures meet on the bank by the water.'),
    sp(0.305, 0.663, 0.11, 'Calligraphy', 'Cursive columns fill the larger part of the sheet below the painted view.'),
], ['Cleveland Museum of Art: Gathering among the Members of Office Censor-General', 'https://clevelandart.org/art/1997.147'])
A('CMA156160', 'Birds and Flowers', 'Ten narrow panels show birds among rocks and flowering plants, drawn in warm brown.\nThis Korean screen of the late nineteenth century uses a restrained, nearly single colour scheme, with each panel a separate scene in a matching frame of green silk.', [
    sp(0.057, 0.439, 0.05, 'First panel', 'Stems and a bird rise from a rocky base at the left end.'),
    sp(0.458, 0.439, 0.05, 'Middle panels', 'Leaves and branches repeat a lively upward rhythm across the screen.'),
    sp(0.94, 0.439, 0.05, 'Last panel', 'The series ends with a flowering branch at the right end.'),
], ['Cleveland Museum of Art: Birds and Flowers', 'https://clevelandart.org/art/1991.80'])
A('CMA399966', 'Peonies', 'Eight panels bloom with peonies in red, pink, yellow and white among deep green leaves.\nThis Korean screen dates from the early twentieth century. Peonies stood for wealth and honour, and such screens often brightened weddings and other celebrations.', [
    sp(0.060, 0.319, 0.05, 'Blossoms', 'Layered petals are painted as neat, bright rosettes among the leaves.'),
    sp(0.550, 0.234, 0.05, 'Repetition', 'Similar stems and flowers repeat from panel to panel in a steady rhythm.'),
    sp(0.534, 0.849, 0.06, 'Silk mount', 'Plain tan fabric below sets off the painted strips of flowers.'),
], ['Cleveland Museum of Art: Peonies', 'https://clevelandart.org/art/2022.59'])
A('CMA399967', 'Peonies and Rocks', 'Tall peony plants rise from blue, green and brown rocks across six panels.\nMade in Korea in the early twentieth century, the screen joins the peony, a sign of prosperity, with rocks that suggest long life. Flat strong colour gives it a festive air.', [
    sp(0.259, 0.500, 0.07, 'Ornamental rock', 'A pierced, vividly coloured stone anchors the plant growing above it.'),
    sp(0.747, 0.136, 0.05, 'Red bloom', 'A large red flower crowns one of the right hand panels.'),
    sp(0.508, 0.857, 0.07, 'Blue silk', 'A deep blue mount frames the lower part of the screen.'),
], ['Cleveland Museum of Art: Peonies and Rocks', 'https://clevelandart.org/art/2022.60'])
A('CMA160858', 'Portraits of Cho Hyun-myeong and Cho Jae-ho', 'Two Korean officials in black winged hats and pale pink robes are shown side by side.\nThese bust portraits, made in the early nineteenth century, record members of the Cho family. Fine shading models each face with striking individuality while the robes stay simple.', [
    sp(0.214, 0.43, 0.07, 'First sitter', 'A broad face with a white beard and steady, heavy gaze.'),
    sp(0.732, 0.477, 0.07, 'Second sitter', 'A leaner face with a long dark beard and calm eyes.'),
    sp(0.224, 0.191, 0.08, "Official's hat", 'The tall black hat with side flaps shows high rank.'),
], ['Cleveland Museum of Art: Portraits of Cho Hyun-myeong and Cho Jae-ho', 'https://clevelandart.org/art/1999.15'])

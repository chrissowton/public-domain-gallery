# Batch 205: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA137120', 'Lonely Retreat Overlooking a Misty Valley', 'A small pavilion on stilts hangs over a deep valley among twisted pines and steep rocks.\nSheng Maoye painted in Suzhou in the late Ming period and was fond of moist, hazy atmosphere. In this scroll of 1630 the dark foreground crags carry the eye up to peaks that fade into mist, so that the single figure indoors seems far from the world.', [
    sp(0.44, 0.741, 0.09, 'Stilted pavilion', 'A scholar sits inside, sheltered on slender posts above the drop.'),
    sp(0.52, 0.501, 0.09, 'Twisted pine', 'A gnarled trunk climbs behind the hut and leans across the gap.'),
    sp(0.6, 0.146, 0.12, 'Fading peaks', 'Pale washes let the distant summits dissolve into the air.'),
], ['Cleveland Museum of Art: Lonely Retreat Overlooking a Misty Valley', 'https://clevelandart.org/art/1961.88'])
A('CMA143245', 'Climbing Blue Flowers', 'A twining vine loaded with vivid blue blossoms spreads across the two facing pages of a small album.\nZhang Ruoai was a scholar official who served the Qianlong court in the eighteenth century. He sets the flowers and round leaves against plain paper with careful outlines and layered colour, much like a study from life.', [
    sp(0.458, 0.396, 0.07, 'Blue blooms', 'Deep, saturated petals cluster near the middle of the page.'),
    sp(0.532, 0.829, 0.08, 'Twisting stem', 'The woody vine coils as it rises from the lower edge.'),
    sp(0.915, 0.821, 0.06, 'Trailing tip', 'A last tendril and leaf reach far out to the right.'),
], ['Cleveland Museum of Art: Climbing Blue Flowers', 'https://clevelandart.org/art/1967.193.g'])
A('CMA151026', 'A Scholar Preparing to Write', 'Under a thatched roof a scholar leans over a long table while a young attendant grinds ink.\nHua Yan, one of the independent painters linked with Yangzhou, made this leaf in 1745 for an album illustrating old poems. A few pale tints and a quick, light line are enough to suggest the quiet moment before the brush touches paper.', [
    sp(0.702, 0.578, 0.07, 'Scholar', 'In a pink robe, the writer smooths the sheet and gathers their thoughts.'),
    sp(0.488, 0.687, 0.05, 'Attendant', 'The small helper bends to the task of preparing ink.'),
    sp(0.59, 0.301, 0.14, 'Thatched roof', 'Straw strokes and a leaning tree frame the open hut.'),
], ['Cleveland Museum of Art: A Scholar Preparing to Write', 'https://clevelandart.org/art/1982.68.10'])
A('CMA160730', 'Lushan Hui', 'A broad waterway flows past a wooded cliff, a row of houses and a high arched bridge.\nSong Xu painted this leaf in about 1588 for an album of famous scenic places around the city of Wuxing. He was not a native and must have visited to carry out the commission, and he recorded the site with the clarity of a guide.', [
    sp(0.622, 0.432, 0.07, 'Arched bridge', 'A lone walker crosses the high curve of stone above the water.'),
    sp(0.58, 0.718, 0.07, 'Covered boat', 'A boatman poles a small craft down the middle of the channel.'),
    sp(0.132, 0.243, 0.11, 'Wooded cliff', 'Dotted strokes and tall firs crown the bluff on the left.'),
], ['Cleveland Museum of Art: Lushan Hui', 'https://clevelandart.org/art/1998.78.15'])
A('CMA149610', 'Autumn Landscape after the Ancient Masters', 'Bare trees scattered with red leaves rise beside a waterfall and a small footbridge.\nChen Hongshou made this leaf for a double album that reworks the manners of earlier painters. His late style is refined and slightly odd, with knotted rocks and foliage picked out leaf by leaf, so that the landscape has the air of a miniature garden.', [
    sp(0.429, 0.502, 0.14, 'Red leaved trees', 'Fine branches carry flecks of colour that mark the season.'),
    sp(0.915, 0.413, 0.08, 'Waterfall', 'A white cascade steps down between the dark rocks dark, rounded.'),
    sp(0.890, 0.836, 0.07, 'Footbridge', 'Small figures cross the planks at the lower right of the leaf.'),
], ['Cleveland Museum of Art: Autumn Landscape after the Ancient Masters', 'https://clevelandart.org/art/1979.27.1.4'])
A('CMA94609', 'Autumn Mountains at Dusk', 'A tall, narrow scroll climbs from a riverbank of pines to a towering bulbous peak.\nThis Qing dynasty painting by an unrecorded hand is done largely in pale, dry ink. The restraint of the brushwork and the generous blank paper give the mountain a silvery, evening quality, with the title written beside the summit.', [
    sp(0.504, 0.438, 0.1, 'Great peak', 'The rounded mass of rock swells above the rest of the scene.'),
    sp(0.58, 0.814, 0.09, 'Pine grove', 'Slender upright trees gather near the water at the foot.'),
    sp(0.151, 0.146, 0.05, 'Written heading', 'Small characters beside the summit name the subject and season.'),
], ['Cleveland Museum of Art: Autumn Mountains at Dusk', 'https://clevelandart.org/art/1915.114'])
A('CMA137205', 'Mountain Pavilion after an Old Master', 'A long roofed gallery runs along a garden fence beneath dark, shaggy trees and sharp peaks.\nMei Qing painted this album leaf in 1690, borrowing the idea from an earlier master and making it his own. Wet black dots and twisting strokes give the foliage great energy, while a poem fills the open sky at the left.', [
    sp(0.362, 0.729, 0.08, 'Covered gallery', 'A person rests inside the open building and looks out.'),
    sp(0.697, 0.444, 0.12, 'Dark foliage', 'Massed dots of rich ink make the grove feel dense and damp.'),
    sp(0.101, 0.157, 0.07, 'Poem', "The artist's calligraphy and seals balance the weight of the rocks."),
], ['Cleveland Museum of Art: Mountain Pavilion after an Old Master', 'https://clevelandart.org/art/1962.157.2'])
A('CMA132920', 'Landscape after Ni Zan', 'A simple hut stands among thin, bare trees and a willow at the edge of a quiet lake.\nZha Shibiao painted this leaf in 1684 in the manner of Ni Zan, a fourteenth century master of spare river scenes. Dry, light strokes and wide stretches of untouched paper create a mood of clear autumn air and solitude.', [
    sp(0.539, 0.592, 0.08, 'Empty hut', "The open pavilion is a favourite sign of the older painter's calm."),
    sp(0.641, 0.32, 0.08, 'Willow', 'Long hanging strands soften the line of stiff trunks beside it.'),
    sp(0.834, 0.224, 0.08, 'Inscription', 'A note names the master whose manner is being followed.'),
], ['Cleveland Museum of Art: Landscape after Ni Zan', 'https://clevelandart.org/art/1955.37.1'])
A('CMA148347', 'Boating among Flowering Branches', 'A covered boat glides out from a great drift of flowering shrubs, with three people aboard.\nWang Gai, a painter of Nanjing remembered for his part in a famous painting manual, made this leaf in 1677. Countless soft dabs of green and orange dissolve the banks into a haze, leaving the little boat crisp and clear.', [
    sp(0.437, 0.675, 0.1, 'The boat', 'One passenger poles while the others settle beneath the matting roof.'),
    sp(0.511, 0.347, 0.14, 'Haze of leaves', 'Layered dabs of ink and colour fade into the pale paper.'),
    sp(0.203, 0.863, 0.1, 'Near bank', 'A darker mass of foliage frames the craft from below.'),
], ['Cleveland Museum of Art: Boating among Flowering Branches', 'https://clevelandart.org/art/1975.64.6'])
A('CMA148343', 'Riverside Houses', "A cluster of houses sits at the water's edge, sheltered by feathery trees and rounded rocks.\nWang Gai painted this album leaf in 1677. His fine hatching and gentle washes follow the lessons later gathered in the Mustard Seed Garden manual, which taught generations how to build trees, rocks and buildings stroke by stroke.", [
    sp(0.458, 0.749, 0.09, 'Waterside houses', 'Open halls with tiled roofs look directly onto the river.'),
    sp(0.285, 0.749, 0.06, 'Small boat', 'A figure brings a skiff in toward the landing from the water.'),
    sp(0.671, 0.358, 0.12, 'Tall trees', 'Slender trunks and hazy crowns rise above the roofs beside them.'),
], ['Cleveland Museum of Art: Riverside Houses', 'https://clevelandart.org/art/1975.64.2'])
A('CMA142575', 'Reminiscences of the Qinhuai River, Cliff', 'A tawny cliff rears up from a winding stream while tiny sails move on the water beyond.\nShitao painted this leaf from memories of the Qinhuai River near Nanjing. The daring viewpoint, looking down on the rock from above, and the warm ochre against cool ink show why he is admired as one of the most original painters of his time.', [
    sp(0.236, 0.543, 0.15, 'Ochre cliff', 'Broad warm washes and dark streaks model the great bluff.'),
    sp(0.682, 0.128, 0.08, 'Sails', 'Small boats at the top show how high the viewer stands.'),
    sp(0.852, 0.553, 0.08, 'Lone pine', 'A slender tree leans out on the right bank of the stream.'),
], ['Cleveland Museum of Art: Reminiscences of the Qinhuai River, Cliff', 'https://clevelandart.org/art/1966.31.4'])
A('CMA160140', "A Scholar's Retreat amid Autumn Trees", 'A modest study sits among tall trees in the foreground, with a calm river and hills beyond.\nWang Fu painted this scroll in about 1403 as a farewell present for a departing friend, and companions added poems wishing that friend well. The spare composition, with water left as blank paper, carries a feeling of parting.', [
    sp(0.292, 0.803, 0.08, 'Riverside study', 'The small roofed dwelling waits empty among the trees by the water.'),
    sp(0.539, 0.365, 0.09, 'Distant hill', 'A soft mountain rises across the wide stretch of river.'),
    sp(0.539, 0.136, 0.09, 'Farewell poems', 'Verses by several friends crowd the upper part of the scroll.'),
], ["Cleveland Museum of Art: A Scholar's Retreat amid Autumn Trees", 'https://clevelandart.org/art/1997.98'])
A('CMA151034', 'A Man Reclining and Enjoying the View', 'A man stretches out on a snowy white ledge beneath an overhanging tree and gazes into empty space.\nHua Yan painted this leaf in 1745 for an album illustrating old poems. The relaxed pose, the single trailing branch and the large blank field suggest drifting leaves, passing clouds and time with nothing to do.', [
    sp(0.386, 0.599, 0.07, 'Reclining man', 'Propped on one elbow in a blue robe, he looks perfectly at ease.'),
    sp(0.488, 0.22, 0.11, 'Overhanging branch', 'A crooked limb arches out from the cliff above beside him.'),
    sp(0.234, 0.33, 0.08, 'Verse', 'Lines of the poem run down beside the rock in small script.'),
], ['Cleveland Museum of Art: A Man Reclining and Enjoying the View', 'https://clevelandart.org/art/1982.68.7'])
A('CMA148342', 'Boat under a Bridge in Winter', 'A boatman passes beneath a slender arched bridge surrounded by leafless trees.\nWang Gai made this leaf in 1677 for an album of landscapes. Fine, tangled twigs and smoky washes fill the sheet with the damp chill of late winter, while the pale path of the stream draws the eye to the single figure.', [
    sp(0.636, 0.678, 0.07, 'Boatman', 'The figure is framed neatly by the curve of the bridge.'),
    sp(0.730, 0.632, 0.12, 'Arched bridge', 'Thin timber supports carry the narrow span from bank to bank.'),
    sp(0.298, 0.377, 0.14, 'Bare trees', 'A web of delicate branches crowds the left side of the sheet.'),
], ['Cleveland Museum of Art: Boat under a Bridge in Winter', 'https://clevelandart.org/art/1975.64.1'])
A('CMA160732', 'Bilang Lake', 'A many storied pagoda stands on a rocky islet in a wide, still lake dotted with sails.\nSong Xu painted this view of Bilang Lake near Wuxing in about 1588. Albums like this served as keepsakes and travel guides, and the written note describes the site for those who might only journey there in their minds.', [
    sp(0.712, 0.712, 0.09, 'Pagoda', 'The tall tiered tower is the landmark that identifies the lake.'),
    sp(0.61, 0.156, 0.12, 'Far shore', 'Walls and buildings spread along the hills across the water.'),
    sp(0.831, 0.109, 0.06, 'Note', 'The name of the lake and a short description head the leaf.'),
], ['Cleveland Museum of Art: Bilang Lake', 'https://clevelandart.org/art/1998.78.17'])
A('CMA160729', 'Baoyang Lake', "Flat fields and waterways stretch from a tree lined shore to a range of rounded hills.\nSong Xu painted this leaf in about 1588 as one of a set picturing the scenery around Wuxing. The high viewpoint lays out farms, causeways and fishing boats with a surveyor's care in soft blue green and tan.", [
    sp(0.386, 0.523, 0.1, 'Village among pines', 'Red walled buildings nestle in a dense belt of trees.'),
    sp(0.742, 0.838, 0.09, 'Willow island', 'Trailing trees shade a few cottages surrounded by water.'),
    sp(0.427, 0.207, 0.14, 'Hills', 'Dotted ridges roll across the upper half of the view of the leaf.'),
], ['Cleveland Museum of Art: Baoyang Lake', 'https://clevelandart.org/art/1998.78.14'])
A('CMA160734', 'Mount Fenghuang', 'Temple roofs hide in a fold of pine covered slopes above a river crossed by a long bridge.\nSong Xu painted Phoenix Mountain in about 1588 for his album of places near Lake Tai. The inscription explains how the height got its name, and the steep ridges, warm washes and tiny trunks make a map that is also a picture.', [
    sp(0.356, 0.512, 0.09, 'Temple', 'Reddish halls sit sheltered in the heart of the mountain.'),
    sp(0.671, 0.779, 0.08, 'Bridge', 'A small walker makes the crossing over the calm river.'),
    sp(0.895, 0.1, 0.08, 'Place name', 'Characters name the mountain and tell something of its story.'),
], ['Cleveland Museum of Art: Mount Fenghuang', 'https://clevelandart.org/art/1998.78.2'])
A('CMA153349', 'Frosted Branches and Dwarf Bamboo', 'A crooked, moss speckled tree leans beside a rounded rock and sprays of low bamboo.\nZhai Dakun painted this in 1775 and wrote that it follows the style of Su Shi, the Song dynasty poet and painter. Old trees, rocks and bamboo were favourite scholarly subjects, standing for endurance through cold seasons.', [
    sp(0.543, 0.48, 0.11, 'Old tree', 'Forked branches bristle with dark clusters like antlers drawn like antlers.'),
    sp(0.501, 0.835, 0.09, 'Rock', 'A smooth boulder is shaped with soft, pale shading and grey wash.'),
    sp(0.181, 0.188, 0.09, 'Inscription', 'The artist names the season, the model and himself in upright script.'),
], ['Cleveland Museum of Art: Frosted Branches and Dwarf Bamboo', 'https://clevelandart.org/art/1986.49.12'])
A('CMA137209', 'Pine Cliff after an Old Master', 'A great crooked pine reaches from a cliff over a little boat and open water.\nMei Qing painted this leaf in 1690 for an album in the styles of past painters. With only a few dry lines and dots he sets a huge tree against almost bare paper, and adds a poem about autumn wind and thoughts of retirement.', [
    sp(0.518, 0.337, 0.13, 'Reaching pine', 'The branches stretch far to the left in jagged bursts.'),
    sp(0.746, 0.754, 0.07, 'Waterside', 'A low platform and boat sit quietly beneath the cliff.'),
    sp(0.102, 0.498, 0.09, 'Poem', 'Bold columns of characters fill the left edge of the leaf.'),
], ['Cleveland Museum of Art: Pine Cliff after an Old Master', 'https://clevelandart.org/art/1962.157.6'])
A('CMA140154', 'Birds on a Tree above a Cataract', 'Two white headed birds perch close together on an old tree above rushing water.\nThe leaf is given to Li Di, a court painter of the twelfth century noted for birds and animals. Dense needles and rough bark darken the silk, so the pale pair stand out at once, calm above the foaming stream below.', [
    sp(0.809, 0.237, 0.05, 'Pair of birds', 'Snug side by side, they face out from a slender bough.'),
    sp(0.457, 0.350, 0.11, 'Old pine', 'Heavy clusters of needles spread from the writhing trunk of the old tree.'),
    sp(0.856, 0.861, 0.08, 'Cataract', 'Fine wave lines show water tumbling past the rocks far below.'),
], ['Cleveland Museum of Art: Birds on a Tree above a Cataract', 'https://clevelandart.org/art/1964.155'])
A('CMA148237', 'Red Cliffs and the Apricot Village', 'Flat topped red cliffs rise over a river that runs beside green wooded slopes.\nFan Qi, a Nanjing painter, made this leaf in the early 1650s, perhaps with a famous line by the poet Du Mu in mind, in which a herdboy points to a distant village where wine is sold. The soft mineral colours give the view a gentle glow.', [
    sp(0.877, 0.175, 0.11, 'Red cliffs', 'Layered rock in rosy tones looms over the water and green river.'),
    sp(0.507, 0.925, 0.07, 'Long bridge', 'A low railed crossing spans the stream in the foreground.'),
    sp(0.819, 0.524, 0.1, 'Green grove', 'Blue green foliage clusters thickly on the right bank of the narrow river.'),
], ['Cleveland Museum of Art: Red Cliffs and the Apricot Village', 'https://clevelandart.org/art/1975.22.2'])
A('CMA149394', 'Hotei', 'A smiling, round bellied monk steps along beneath a pine, his great bag trailing from his shoulder.\nThis is Hotei, a wandering Chinese monk who became a popular figure of good fortune in Japan. The ink painting is by Kichizan Mincho, a monk painter of the great Tofukuji temple in Kyoto, who worked around 1400.', [
    sp(0.566, 0.517, 0.06, 'Laughing face', 'The shaved head tilts with a broad and easy smile.'),
    sp(0.479, 0.605, 0.07, 'Belly', 'His loose robe falls open around the famous paunch of this cheerful wanderer.'),
    sp(0.504, 0.146, 0.1, 'Pine branch', 'A few sharp strokes hang a bough high above him.'),
], ['Cleveland Museum of Art: Hotei', 'https://clevelandart.org/art/1978.5'])
A('CMA150676', 'Cucumber and Eggplants', 'A knobbly cucumber and two glossy eggplants lie on an otherwise empty sheet.\nYamada Doan, a warrior who painted in the sixteenth century, shows the humble vegetables in rich washes of ink alone. Still life was rare in East Asian painting, but Zen communities liked such plain subjects, whose simplicity hides real skill.', [
    sp(0.651, 0.603, 0.08, 'Cucumber', 'Spots of darker ink give the curved skin its bumps.'),
    sp(0.295, 0.742, 0.06, 'Eggplants', 'The small dark fruit keeps its spiky cap and stem.'),
    sp(0.834, 0.649, 0.08, 'Leaves and tendril', 'A curling shoot trails off toward the right edge of the sheet.'),
], ['Cleveland Museum of Art: Cucumber and Eggplants', 'https://clevelandart.org/art/1982.11'])
A('CMA172605', 'Deer under a Peach Tree', 'A spotted deer lifts its head toward the ripe peaches hanging above.\nToda Tadanaka painted this scroll in 1801 as part of a set of symbols of long life. Deer and peaches both carry wishes for many years, and the smooth colour and careful detail on silk make the good omen feel solid and bright.', [
    sp(0.41, 0.657, 0.08, 'The deer', 'Ears raised and neck stretched, it gazes upward with great interest.'),
    sp(0.282, 0.125, 0.1, 'Peaches', 'Rosy fruit and long leaves fill the top of the scroll.'),
    sp(0.256, 0.438, 0.07, 'Gnarled trunk', 'The old tree climbs the left edge in twisting bark.'),
], ['Cleveland Museum of Art: Deer under a Peach Tree', 'https://clevelandart.org/art/2015.86.1'])
A('CMA159740', 'Playing the Flute in Moonlight', 'A lone figure in a boat plays the flute below a leaning pine while a full moon hangs in the mist.\nThe ink scroll dates from the Muromachi period, when Japanese painters admired Chinese visions of the scholar at leisure on the water. The empty centre lets one imagine the sound carrying far across the river.', [
    sp(0.438, 0.866, 0.07, 'Flute player', 'Seated in the low boat, the musician is tucked under the bank.'),
    sp(0.386, 0.407, 0.04, 'Moon', 'A small pale disc glows through the evening haze over the water.'),
    sp(0.567, 0.313, 0.11, 'Leaning pine', 'The crooked tree rises from the crags and frames the sky.'),
], ['Cleveland Museum of Art: Playing the Flute in Moonlight', 'https://clevelandart.org/art/1997.112'])
A('CMA79575', 'Coastal Landscape in Splashed Ink', 'Peaks, pavilions and a boat emerge from loose pools and dashes of ink.\nKeison, active around 1500, works here in the haboku or broken ink manner, in which wet washes suggest forms before a few crisp strokes add roofs and figures. Much is left unsaid, and mist does the work of distance.', [
    sp(0.522, 0.198, 0.1, 'Far summit', 'A tall pale mountain looms out of the blank paper.'),
    sp(0.321, 0.668, 0.06, 'Pavilion', 'A few sharp lines are enough to make a roof and posts.'),
    sp(0.107, 0.699, 0.05, 'Boat', 'A single stroke of a craft floats at the left.'),
], ['Cleveland Museum of Art: Coastal Landscape in Splashed Ink', 'https://clevelandart.org/art/2015.466'])
A('CMA155064', 'Hotei with Daoist Immortals', 'A laughing Hotei stands between two Daoist immortals on three matching scrolls.\nKyuseki Tomonobu painted the rare set around 1700. By placing the plump Zen monk of good fortune in the centre with Daoist figures at each side, the artist suggests that the two creeds can sit happily together. The set is painted in ink on silk.', [
    sp(0.498, 0.464, 0.08, 'Hotei', 'The central monk grins broadly, with a child at his side.'),
    sp(0.163, 0.518, 0.08, 'Left immortal', 'A ragged sage holds up a gourd from which something rises.'),
    sp(0.834, 0.845, 0.07, 'Great fish', 'The right hand figure rides a carp through the waves.'),
], ['Cleveland Museum of Art: Hotei with Daoist Immortals', 'https://clevelandart.org/art/1989.8'])
A('CMA149943', 'Portrait of Ozora Buzaemon', "A towering man stands full length in a dark coat, holding a sword hilt and a folding fan.\nOzora Buzaemon, over seven feet tall, became a sensation when he arrived in Edo in 1827. Watanabe Kazan met him at a scholar's home and used an optical device like a camera obscura to trace a true likeness for this study.", [
    sp(0.476, 0.115, 0.06, 'Face', 'Careful shading gives the features an unusually lifelike volume for such a study.'),
    sp(0.61, 0.47, 0.07, 'Fan and hands', 'Large hands hold a fan with a flash of red.'),
    sp(0.667, 0.845, 0.07, 'Sandals and notes', 'Broad straw sandals stand beside inscriptions about the meeting in the studio.'),
], ['Cleveland Museum of Art: Portrait of Ozora Buzaemon', 'https://clevelandart.org/art/1980.177'])
A('CMA82501', 'Ebisu', 'A jolly god sits on a rock, cradling a red sea bream and waving a leafy branch.\nEbisu, one of the Seven Gods of Good Fortune, is the patron of fishermen and traders. In this nineteenth century painting by an unrecorded hand he appears as a Shinto priest blessing his catch with a camellia sprig.', [
    sp(0.646, 0.410, 0.06, 'Ebisu', "The smiling face sits under a black courtier's cap with a tied chin strap."),
    sp(0.705, 0.157, 0.09, 'Sacred branch', 'He raises the sprig of camellia high above his head.'),
    sp(0.361, 0.918, 0.09, 'Waves', 'Thick curls of blue grey stand for the sea below.'),
], ['Cleveland Museum of Art: Ebisu', 'https://clevelandart.org/art/2016.307'])
A('CMA79582', 'Puppies', 'Two puppies, one black and white and one rusty red, huddle together against a plain ground.\nThe eighteenth century Japanese painter is unrecorded. Soft blurred fur, round heads and wide eyes give the little animals great charm, and the decorative mounting frames them like a treasured keepsake. Both sit close for warmth.', [
    sp(0.61, 0.346, 0.09, 'Sitting puppy', 'It turns its head with a shy and curious look.'),
    sp(0.366, 0.616, 0.09, 'Curled puppy', 'The russet pup presses its chin low to the ground.'),
    sp(0.702, 0.67, 0.07, 'Forepaws', 'Planted paws and a curving tail anchor the pair of the pair.'),
], ['Cleveland Museum of Art: Puppies', 'https://clevelandart.org/art/2015.473'])
A('CMA152441', 'The Four Accomplishments', 'Fashionably dressed figures play music, study, paint and pass the time around a house under pines.\nThe scroll is attributed to Iwasa Matabei and dates from about 1620 to 1650. It playfully updates a Chinese theme of the four scholarly arts, turning solemn learning into a carefree scene of Japanese leisure.', [
    sp(0.558, 0.48, 0.07, 'Koto player', 'On the veranda a woman bends over the long stringed instrument.'),
    sp(0.489, 0.588, 0.07, 'Board game', 'A pair sit together over the game of go beside the steps.'),
    sp(0.372, 0.814, 0.08, 'Young painter', 'Stretched on the ground, a boy brushes a picture of flowers.'),
], ['Cleveland Museum of Art: The Four Accomplishments', 'https://clevelandart.org/art/1985.269'])
A('CMA152434', 'Pleasure Boat on the Sumida River', 'A roofed boat full of passengers drifts along the river under blossoming branches.\nTeisai Hokuba painted such outings in the early nineteenth century, when boats carried visitors up the Sumida toward the pleasure quarter. Attendants serve refreshments while the far shore and smaller craft melt into the distance. Cherry blooms frame the scene.', [
    sp(0.364, 0.560, 0.07, 'Woman in blue', 'Standing at the end of the boat, she leans against the roof.'),
    sp(0.519, 0.731, 0.09, 'Passengers', 'The company sits close beneath the slatted awning of the little boat.'),
    sp(0.834, 0.309, 0.1, 'Blossoms', 'A flowering tree on the bank marks the spring season.'),
], ['Cleveland Museum of Art: Pleasure Boat on the Sumida River', 'https://clevelandart.org/art/1985.262'])
A('CMA149078', 'Wild Geese among Reeds', "Three geese stand alert at the water's edge among bending reeds.\nThe painter Chokichi worked in Japan in the early sixteenth century. Broad soft washes for the shore and water contrast with the closely patterned feathers, and the birds raise their heads together as if they have heard something. The ink is used with great economy.", [
    sp(0.479, 0.560, 0.08, 'Raised heads', 'Two necks stretch upward in the same watchful pose as one bird.'),
    sp(0.675, 0.762, 0.07, 'Resting goose', 'The third bird keeps lower, its wings neatly folded beside its body.'),
    sp(0.861, 0.461, 0.09, 'Reeds', 'Quick strokes of dry grass sway behind the group of alert birds.'),
], ['Cleveland Museum of Art: Wild Geese among Reeds', 'https://clevelandart.org/art/1977.202'])
A('CMA159732', 'Geese', 'Two geese stand on a rocky bank beneath slim leaves of bamboo, one calling upward.\nThe Japanese artist, working some time in the Edo period, deliberately follows the manner of the ink painter Soami of around 1500. Strong black accents and soft grey washes give the birds weight and texture.', [
    sp(0.321, 0.461, 0.05, 'Calling goose', 'Its open bill and lifted head point to the upper left.'),
    sp(0.516, 0.626, 0.08, 'Patterned body', 'Dark and light bars describe the folded wing of the nearer goose.'),
    sp(0.469, 0.209, 0.08, 'Bamboo leaves', 'Sharp dark blades lean in from above over the two birds.'),
], ['Cleveland Museum of Art: Geese', 'https://clevelandart.org/art/1997.107'])
A('CMA314441', 'A Woman Awaiting Her Lover, Gunakali Ragini', 'On a palace terrace a woman in a skirt of peacock feathers gathers leaves beside her companion.\nThis page of 1605 from Chawand in Mewar gives a musical mode the form of a scene. The blue skinned heroine has made garlands and lit lamps in the hope of bringing back a lover who is late, while peacocks call overhead.', [
    sp(0.634, 0.517, 0.07, 'The heroine', 'She reaches into the tree, holding her basket of flowers.'),
    sp(0.342, 0.209, 0.1, 'Peacocks', 'The splendid birds perch on the roof against a dark sky.'),
    sp(0.365, 0.689, 0.1, 'Waiting bed', 'An open chamber with cushions is made ready inside the palace wall.'),
], ['Cleveland Museum of Art: A Woman Awaiting Her Lover, Gunakali Ragini', 'https://clevelandart.org/art/2018.136'])
A('CMA148313', 'Gaudi Ragini', 'A woman holding two flower garlands walks through a lush grove crowded with birds and monkeys.\nRagamala paintings turn musical modes into images, and Gaudi is often shown as a young woman alone in a garden. This page from Rajasthan, made around 1780 to 1800, fills every space with patterned leaves, peacocks and ducks.', [
    sp(0.411, 0.48, 0.08, 'The wanderer', 'With a garland in each hand, she steps between the trees.'),
    sp(0.214, 0.689, 0.07, 'Peacocks', 'Blue birds strut and call at her feet among the fallen blossoms.'),
    sp(0.214, 0.918, 0.07, 'Pond', 'Ducks float among lotus pads in the lower corner of the painted page.'),
], ['Cleveland Museum of Art: Gaudi Ragini', 'https://clevelandart.org/art/1975.40'])
A('CMA314448', 'A European Woman Pouring Wine', 'A woman with long black ringlets glances sideways as she pours from a red glass bottle.\nPainters at the court of Mewar in the early eighteenth century enjoyed fanciful figures loosely based on European prints. The green beret is meant to look foreign, while the pearls and jewels are thoroughly Indian.', [
    sp(0.404, 0.397, 0.08, 'Sidelong glance', 'Shaded in black and white, the face recalls an engraving.'),
    sp(0.497, 0.146, 0.11, 'Green beret', 'The broad hat with its pink band signals a visitor from afar.'),
    sp(0.311, 0.73, 0.08, 'Bottle and cup', 'Her hands hold the vessel above the patterned sill with its border.'),
], ['Cleveland Museum of Art: A European Woman Pouring Wine', 'https://clevelandart.org/art/2018.143'])
A('CMA314502', 'Portrait of Rao Shiv Singh Chandrawat', 'A Rajput ruler is shown to the chest in strict profile against a deep brown ground.\nThe painting comes from Jodhpur in about 1720. A patterned blue turban with a yellow band, a pearl and ruby earring and a plain white coat present the sitter with dignity, while fine lines model the brow and moustache.', [
    sp(0.225, 0.386, 0.06, 'Eye and brow', 'A large almond eye and arched brow are drawn with great care.'),
    sp(0.48, 0.209, 0.11, 'Turban', 'Small flowers dot the cloth, with a golden plume at the back.'),
    sp(0.555, 0.47, 0.05, 'Earring', "Two pearls and a ruby suggest the wearer's wealth and high standing."),
], ['Cleveland Museum of Art: Portrait of Rao Shiv Singh Chandrawat', 'https://clevelandart.org/art/2018.196'])
A('CMA314230', 'A Mandi Noble Receives a Guest', 'Two bearded and moustached nobles greet each other against a pale green ground.\nPainted in the hill kingdom of Mandi in the early eighteenth century, the scene records courtly manners. One man wears a plumed turban and mauve robe, the other presses his hands together in respect. The bare backdrop keeps attention on the pair.', [
    sp(0.445, 0.390, 0.06, 'Raised hand', 'The man in mauve lifts his palm in a gesture of greeting.'),
    sp(0.716, 0.438, 0.06, 'Folded hands', 'His visitor bows slightly with palms joined in a polite reply.'),
    sp(0.344, 0.73, 0.09, 'Flowing robe', 'The wide pleated skirt falls in crisp stripes to the ankles.'),
], ['Cleveland Museum of Art: A Mandi Noble Receives a Guest', 'https://clevelandart.org/art/2018.99'])
A('CMA314503', 'Abhai Singh Watching the Swings at Teej', 'Women swing from a tree and sing while a haloed king on a white horse looks on.\nTeej is a festival that welcomes the monsoon, celebrated above all by women. The painting from Jodhpur, made about 1740, shows Maharaja Abhai Singh and attendants beside rows of figures against a deep green grove.', [
    sp(0.322, 0.323, 0.08, 'Swing', 'Two young women ride high on the ropes beneath a curving branch.'),
    sp(0.685, 0.565, 0.08, 'The Maharaja', 'Mounted on a prancing horse, the ruler raises his gaze.'),
    sp(0.241, 0.605, 0.09, 'Onlookers', 'A close band of women cheer the swingers from below.'),
], ['Cleveland Museum of Art: Abhai Singh Watching the Swings at Teej', 'https://clevelandart.org/art/2018.197'])
A('CMA101358', 'Shah Jahan', 'The Mughal emperor appears in profile inside a small oval, hung with ropes of pearls.\nThe artist Hashim, whose signature sits behind the neck, probably painted this portrait jewel soon after Shah Jahan took the throne in 1628. The new ruler had chosen to wear a full beard, a sign of greater religious strictness.', [
    sp(0.628, 0.563, 0.07, 'Profile', 'Delicate stippling models the face with quiet precision and soft shading.'),
    sp(0.447, 0.449, 0.11, 'Turban', 'A deep red turban carries a jewelled ornament and dark plume.'),
    sp(0.558, 0.835, 0.09, 'Pearls', 'Strands of pearls and gems lie over the pale robe.'),
], ['Cleveland Museum of Art: Shah Jahan', 'https://clevelandart.org/art/1920.1969'])

# Batch 206: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA137212', 'Waterfall Landscape after Old Masters', 'A white waterfall drops from a high cleft above wooded slopes and winding paths.\nMei Qing painted this leaf in 1690 in an album that rethinks the manners of earlier artists. Lively dots and dry strokes build the foliage, and the poem at the upper left is written as boldly as the hills are drawn.', [
    sp(0.643, 0.295, 0.07, 'Waterfall', 'A broad white stream tumbles from the notch between dark cliffs.'),
    sp(0.193, 0.234, 0.09, 'Inscription', 'Strong columns of writing with red seals fill the upper left.'),
    sp(0.468, 0.81, 0.08, 'Path and travellers', 'Tiny figures make their way along the foot of the slope.'),
], ['Cleveland Museum of Art: Waterfall Landscape after Old Masters', 'https://clevelandart.org/art/1962.157.9'])
A('CMA153352', 'Landscape in the Style of Chao Yuan', 'A small pavilion shelters among tall slender trees below rounded, pale mountains.\nZhai Dakun painted this leaf in 1775, taking the fourteenth century painter Chao Yuan as a model. Soft washes and repeated strokes on darkened silk create a quiet retreat of the kind that scholars long imagined. The mood is hushed and still.', [
    sp(0.758, 0.755, 0.07, 'Pavilion', 'A thatched roof and open rails stand half hidden by trunks.'),
    sp(0.758, 0.595, 0.1, 'Tall trees', 'Thin upright trunks with fine foliage rise in a close group.'),
    sp(0.46, 0.209, 0.09, 'Far peaks', 'Pale pointed hills fade one behind another into the distance.'),
], ['Cleveland Museum of Art: Landscape in the Style of Chao Yuan', 'https://clevelandart.org/art/1986.49.4'])
A('CMA160737', 'Grotto Mountain', 'A forested hill rises to a lone pine above a cave where small figures gather.\nSong Xu painted this view for an album of famous scenic places around Wuxing in southeastern China. Travel to such sites was fashionable in the sixteenth century, and every ridge, field and path is set out like a guide.', [
    sp(0.498, 0.354, 0.09, 'Tall pine', 'A single great tree crowns the middle of the mountain.'),
    sp(0.362, 0.862, 0.06, 'Cave', 'Visitors in coloured robes sit inside the bright rocky opening.'),
    sp(0.112, 0.177, 0.08, 'Place name and note', 'The name of the place heads a short account of it.'),
], ['Cleveland Museum of Art: Grotto Mountain', 'https://clevelandart.org/art/1998.78.5'])
A('CMA148348', 'Scholar in a Waterside Pavilion', 'A man in white sits in a thatched pavilion on the water, beside a tangle of bare old trees.\nWang Gai painted this album leaf in 1677. Reeds recede in soft horizontal strokes toward an empty sky, while the dark twisting branches in front give the calm scene a strong accent.', [
    sp(0.246, 0.727, 0.07, 'Seated scholar', 'From under the straw roof he looks out over the water.'),
    sp(0.722, 0.522, 0.12, 'Bare trees', 'Knotted black trunks throw thin branches high above the bank.'),
    sp(0.214, 0.178, 0.09, 'Poem', 'A short verse with a red seal sits in the upper left.'),
], ['Cleveland Museum of Art: Scholar in a Waterside Pavilion', 'https://clevelandart.org/art/1975.64.7'])
A('CMA160727', "Immortal's Peak", 'Steep wooded ridges surround a deep valley, with temple halls perched high at the right.\nSong Xu painted this leaf for an album of places worth visiting near Wuxing. Hundreds of small pines and careful dots of colour make the climb feel long, rewarding the eye that follows the stream upward.', [
    sp(0.905, 0.318, 0.07, 'Temple', 'Red framed halls stand on a shelf near the summit.'),
    sp(0.814, 0.558, 0.08, 'Cascade', 'A pale ribbon of water winds down between the slopes.'),
    sp(0.112, 0.12, 0.08, 'Place name and note', 'Writing at the upper left names the peak and describes it.'),
], ["Cleveland Museum of Art: Immortal's Peak", 'https://clevelandart.org/art/1998.78.12'])
A('CMA150932', 'Landscape Ink Play', 'Dark mountains surge through mist above a small boat sailing on calm water.\nFang Congyi was a Daoist priest as well as a painter of the Yuan dynasty. Wet, free strokes make the peaks seem to rush and churn, a striking contrast with the quiet craft crossing below. The effect is bold and free.', [
    sp(0.613, 0.678, 0.06, 'Boat', 'A tiny sail and hull glide across the pale open space.'),
    sp(0.29, 0.292, 0.11, 'Surging peaks', 'Rough heavy ink piles the summits into a leaning wave.'),
    sp(0.888, 0.209, 0.07, 'Writing and seals', "The artist's words and red seals mark the upper right."),
], ['Cleveland Museum of Art: Landscape Ink Play', 'https://clevelandart.org/art/1982.34'])
A('CMA151028', 'Boy Tending a Water Buffalo', 'A child in a straw hat rides a water buffalo beneath a slender, leafy tree.\nHua Yan, one of the Eight Eccentrics of Yangzhou, painted this leaf in 1745 to illustrate an old line of verse. Light, fresh touches and much open paper catch the cool air after a spring shower.', [
    sp(0.824, 0.476, 0.06, 'Rider', 'Under a broad hat the young herder rests on the broad back.'),
    sp(0.824, 0.695, 0.07, 'Buffalo', 'The great animal lowers its horned head toward the ground.'),
    sp(0.081, 0.28, 0.08, 'Verse', 'A single column of writing speaks of light rain and spring.'),
], ['Cleveland Museum of Art: Boy Tending a Water Buffalo', 'https://clevelandart.org/art/1982.68.12'])
A('CMA143166', 'Bamboo and Ducks by a Rushing Stream', 'Tall stems of bamboo lean over a swirling stream and a dark rounded boulder.\nMa Yuan was a leading court painter of the Southern Song, admired for scenes that leave much to suggestion. Here the flowing water and arching leaves are set on one side, and the small ducks reward patient looking.', [
    sp(0.679, 0.282, 0.11, 'Bamboo leaves', 'Crisp pointed leaves cluster against the warm brown silk of the scroll.'),
    sp(0.305, 0.700, 0.07, 'Ducks', 'Small birds paddle in the current below the bank at the left.'),
    sp(0.792, 0.772, 0.08, 'Boulder', 'A heavy dark rock turns the stream aside at the lower right.'),
], ['Cleveland Museum of Art: Bamboo and Ducks by a Rushing Stream', 'https://clevelandart.org/art/1967.145'])
A('CMA148077', 'Landscape with Two Boatmen', 'A boat with two passengers drifts past a snowy looking shore, a house and blossoming trees.\nZeng Yandong painted this view in a miniature album of 1822. Quick scratchy strokes and touches of pink give a sketchbook freshness, with the writing above crowding in as part of the design. The touch feels spontaneous.', [
    sp(0.783, 0.83, 0.07, 'Boatmen', 'Two small figures sit at either end of the low craft.'),
    sp(0.732, 0.239, 0.09, 'House', 'A two storey roof rises among the branches behind a gate.'),
    sp(0.183, 0.176, 0.11, 'Inscription', 'Lively characters and seals fill the upper left corner of the leaf.'),
], ['Cleveland Museum of Art: Landscape with Two Boatmen', 'https://clevelandart.org/art/1975.11.a'])
A('CMA173659', 'Landscape with the Poet Tao Yuanming', 'A poet leans against a twisting pine beside green water, while an attendant works at a table.\nTao Yuanming gave up official life for poetry and his garden, and later painters often portrayed him. This round fan uses rich greens and blues to set the retreat apart from the busy world.', [
    sp(0.753, 0.71, 0.07, 'Poet', 'Seated on a spotted skin, he gazes across the water.'),
    sp(0.214, 0.731, 0.06, 'Attendant', 'A figure bends over a low table at the left.'),
    sp(0.681, 0.312, 0.11, 'Pine', 'Heavy boughs reach across the upper right of the fan.'),
], ['Cleveland Museum of Art: Landscape with the Poet Tao Yuanming', 'https://clevelandart.org/art/1915.702'])
A('CMA137206', 'River Gorge in the Style of Old Masters', 'A rocky gorge opens between cliffs, with a cottage by the stream and a misty mountain behind.\nMei Qing made this leaf in 1690 as part of an album of landscapes after earlier painters. Two friends sit on a ledge at the right, enjoying a view that the viewer is invited to share.', [
    sp(0.407, 0.785, 0.07, 'Cottage', 'A tiled roof and fence sit among slender trees near the stream.'),
    sp(0.722, 0.554, 0.05, 'Friends on the ledge', 'Two small figures talk under a leaning pine on the right side.'),
    sp(0.264, 0.308, 0.1, 'Mountain', 'Its pale summit looms above a belt of soft cloud.'),
], ['Cleveland Museum of Art: River Gorge in the Style of Old Masters', 'https://clevelandart.org/art/1962.157.3'])
A('CMA149625', 'An Ancient Tree', 'A gnarled old tree twists out from a rocky bank, thick with tiny clustered leaves.\nChen Hongshou painted this leaf for a double album after ancient masters. The knotted trunk and antler like branches are drawn with a firm, patient line that turns age itself into ornament. The effect is rich and very calm.', [
    sp(0.471, 0.689, 0.07, 'Trunk', 'The dark leaning stem is full of hollows and knots.'),
    sp(0.706, 0.417, 0.11, 'Leaf clusters', 'Small pale rosettes are repeated with great care across the crown.'),
    sp(0.235, 0.793, 0.07, 'Rocks and red plants', 'Bright sprigs grow among the stones at the foot of the tree.'),
], ['Cleveland Museum of Art: An Ancient Tree', 'https://clevelandart.org/art/1979.27.2.20'])
A('CMA160735', 'Mount Wuzhan', 'Twin green ridges rise above a cluster of temple buildings tucked into a fold of the hills.\nSong Xu painted this leaf around 1588 for an album of views around Wuxing. Rows of little pines line the crests, and travellers at the bottom hint that the mountain was a place for outings.', [
    sp(0.427, 0.508, 0.08, 'Temple buildings', 'Red walls and grey roofs nestle where the slopes meet.'),
    sp(0.407, 0.884, 0.07, 'Travellers', 'Small figures walk among the trees near the lower edge.'),
    sp(0.102, 0.133, 0.08, 'Place name and note', "The mountain's name is written large beside a short note."),
], ['Cleveland Museum of Art: Mount Wuzhan', 'https://clevelandart.org/art/1998.78.3'])
A('CMA142574', 'Reminiscences of the Qinhuai River, Pavilion in Mist', 'A thatched pavilion with two figures sits above dense foliage, under a dark mountain wrapped in cloud.\nShitao painted the leaf in an album recalling sites along the Qinhuai River near Nanjing. Wet pooled ink makes the trees soft and heavy, as if seen through fresh rain. The quiet feels complete.', [
    sp(0.419, 0.637, 0.07, 'Pavilion', 'Two people rest under the pale straw roof beside the trees.'),
    sp(0.576, 0.355, 0.11, 'Mountain', 'Round dark dots cap the ridge that rises through the mist.'),
    sp(0.93, 0.918, 0.05, 'Red seals', 'Small stamps glow against the ink in the lower right.'),
], ['Cleveland Museum of Art: Reminiscences of the Qinhuai River, Pavilion in Mist', 'https://clevelandart.org/art/1966.31.3'])
A('CMA135655', 'Zhong Kui Supported by Ghosts', 'The demon queller Zhong Kui staggers beneath a flowering tree, propped up by small ghostly helpers.\nLuo Ping of Yangzhou was famous for painting ghosts. In popular belief Zhong Kui guards against evil spirits, but here the mighty protector is shown merry and unsteady, with a humorous touch. The line is quick and very sure.', [
    sp(0.447, 0.553, 0.06, 'Zhong Kui', 'His bearded face lolls above a loose, open robe and trailing sash.'),
    sp(0.692, 0.689, 0.07, 'Helpers', 'Ghostly figures brace the hero from either side with some effort.'),
    sp(0.529, 0.188, 0.11, 'Flowering tree', 'Pale branches with fine leaves fill the upper part of the tall scroll.'),
], ['Cleveland Museum of Art: Zhong Kui Supported by Ghosts', 'https://clevelandart.org/art/1959.185'])
A('CMA148346', 'Waterfall and Lodge, after an Old Master', 'A long waterfall descends past a looming peak toward a lodge wrapped in bands of cloud.\nWang Gai made this leaf in 1677. He models rocks and mist with soft grey tones alone, so that the white of the paper becomes both water and drifting vapour. The stillness there is very deep.', [
    sp(0.142, 0.242, 0.07, 'Waterfall', 'A thin bright thread falls down the left side of the whole leaf.'),
    sp(0.671, 0.727, 0.09, 'Lodge', 'Low roofs and a railed terrace sit beside the stream.'),
    sp(0.488, 0.506, 0.1, 'Cloud bank', 'A soft white bank separates the dwelling from the heights.'),
], ['Cleveland Museum of Art: Waterfall and Lodge, after an Old Master', 'https://clevelandart.org/art/1975.64.5'])
A('CMA95204', 'Bamboo in the Wind', 'Slender bamboo bends beside a pierced garden rock on a tall panel of darkened silk.\nMa Yu painted the work in 1724. Bamboo stood for the upright character of a gentleman, who bends with hardship without breaking, and the leaves all sway together as though a gust passed through. The whole mood is brisk.', [
    sp(0.398, 0.292, 0.09, 'Swaying leaves', 'Sharp dark blades stream to one side in layered sprays.'),
    sp(0.398, 0.668, 0.08, 'Rock', 'A weathered stone full of hollows stands behind the stems.'),
    sp(0.473, 0.104, 0.06, 'Inscription', 'A few small columns of writing sit near the top.'),
], ['Cleveland Museum of Art: Bamboo in the Wind', 'https://clevelandart.org/art/1915.96'])
A('CMA160725', 'Mount Shenchang', "A broad hill with halls on its shoulder rises beyond a wide river dotted with boats.\nSong Xu painted this view around 1588 for an album of Wuxing's scenery. Fields, groves and villages spread along the shore in clear bands, giving a sense of a settled and prosperous countryside. The view is wide and calm.", [
    sp(0.193, 0.187, 0.07, 'Hilltop halls', 'Tiled roofs stand among pines near the crest of the broad mountain.'),
    sp(0.651, 0.67, 0.08, 'Boats', 'Small sails move across the calm pale water of the wide river.'),
    sp(0.854, 0.121, 0.09, 'Place name and note', 'Writing at the upper right identifies the mountain and tells its story.'),
], ['Cleveland Museum of Art: Mount Shenchang', 'https://clevelandart.org/art/1998.78.10'])
A('CMA148345', 'Boats in a Misty Gorge', 'Boats ride a pale stretch of water between steep cliffs, with a waterfall and a bridge behind.\nWang Gai painted this leaf in 1677. Faint washes of rose and grey give the rocks a gentle warmth, and the open mist in the middle lets the vessels seem to float. The air feels very still.', [
    sp(0.732, 0.686, 0.08, 'Moored boats', 'Masts cluster beneath the overhanging rocks at the right of the steep gorge.'),
    sp(0.315, 0.531, 0.06, 'Sailing boat', 'A lone sail glides out across the middle of the water.'),
    sp(0.549, 0.133, 0.08, 'Waterfall', 'White water threads down the cleft above the bridge near the gorge head.'),
], ['Cleveland Museum of Art: Boats in a Misty Gorge', 'https://clevelandart.org/art/1975.64.4'])
A('CMA160741', 'The Market at Hexi', 'Clouds drift along a river valley where pine covered slopes lead to a riverside town.\nSong Xu painted this leaf around 1588 as one of his views of the Wuxing region. A small bridge, roofs and boats crowd the right bank, a busy note set against the soft white vapour.', [
    sp(0.875, 0.584, 0.08, 'Town', "Houses line the water's edge at the right beside the boats."),
    sp(0.681, 0.596, 0.06, 'Bridge', 'A low arched crossing links the two banks over the quiet stream.'),
    sp(0.407, 0.449, 0.11, 'Rolling mist', 'Billowing white forms fill the middle of the valley of the river valley.'),
], ['Cleveland Museum of Art: The Market at Hexi', 'https://clevelandart.org/art/1998.78.9'])
A('CMA148222', 'Conversation in a Thatched Hut', 'Two scholars in white sit talking inside a thatched hut among bamboo, banana plants and blue green rocks.\nThis Southern Song round fan frames the meeting with spindly bare trees and steep stone. The rich mineral colours heighten the sense of a secluded, cultivated life. The mood is quiet and thoughtful.', [
    sp(0.325, 0.636, 0.08, 'Two scholars', 'They face each other across a low table indoors of the hut.'),
    sp(0.569, 0.245, 0.11, 'Bare trees', 'Thin dark branches spread high above the roof of the thatched hut.'),
    sp(0.732, 0.669, 0.1, 'Blue green rocks', 'Bright mineral pigments model the crags beside the hut at the right.'),
], ['Cleveland Museum of Art: Conversation in a Thatched Hut', 'https://clevelandart.org/art/1975.21'])
A('CMA149959', 'Evening Snow on River and Sky', 'Snow covered banks frame a wide dark river under a heavy evening sky.\nTani Buncho painted this leaf in 1788 from the series of Eight Views of Xiao-Xiang, a theme born in Chinese poetry and loved in Japan. Riders cross the near shore while boats and white peaks recede into the gloom.', [
    sp(0.374, 0.845, 0.07, 'Riders', 'Tiny travellers on mounts make their way through the snow.'),
    sp(0.671, 0.227, 0.1, 'Poems', 'Several inscriptions hang in the sky at the top of the painted sheet.'),
    sp(0.193, 0.357, 0.06, 'Distant boats', 'Small craft dot the grey water far off across the river.'),
], ['Cleveland Museum of Art: Evening Snow on River and Sky', 'https://clevelandart.org/art/1980.188.2'])
A('CMA86113', 'Landscape with a Rocky Shore', 'A flat topped headland with three firs juts into still water beneath a rounded hill.\nUnkoku Toyo worked in a lineage that traced itself to the great ink painter Sesshu. Crisp outlines on the cliff and soft washes on the far mountain leave wide areas of bare paper as mist and sea.', [
    sp(0.418, 0.626, 0.08, 'Firs', 'Three upright trees stand on the brow of the cliff.'),
    sp(0.369, 0.803, 0.09, 'Headland', 'Angular strokes describe the layered rock dropping to the water.'),
    sp(0.418, 0.292, 0.09, 'Distant hill', 'A smooth dome rises softly out of the haze on the far shore.'),
], ['Cleveland Museum of Art: Landscape with a Rocky Shore', 'https://clevelandart.org/art/2015.469.2'])
A('CMA86115', 'A Scholar Viewing a Valley', 'A lone figure stands at a railing and looks across a misty gulf toward sharp peaks and a pagoda.\nThe scene follows a type linked with the Chinese painter Ma Yuan, in which a retired official contemplates nature. Painted in Japan in ink with touches of colour, it invites the viewer to pause beside him.', [
    sp(0.31, 0.741, 0.06, 'Scholar', 'Dressed in pale robes, he pauses by the terrace rail.'),
    sp(0.155, 0.136, 0.08, 'Pagoda', 'A tiered tower rises above temple roofs on the height.'),
    sp(0.713, 0.397, 0.11, 'Sharp peaks', 'Slanting strokes of ink cut the cliffs out of the mist.'),
], ['Cleveland Museum of Art: A Scholar Viewing a Valley', 'https://clevelandart.org/art/2015.593'])
A('CMA155666', 'One Hundred Birds', 'A great old willow on a rock is alive with birds that wheel, perch and call.\nThis Japanese painting in ink uses dense washes for the twisted trunk and tiny quick marks for the flock. Such gatherings of countless birds were a wish for harmony and plenty. The whole scene feels full of sound.', [
    sp(0.277, 0.626, 0.1, 'Old trunk', 'A massive twisting stem climbs from the lower left of the rock.'),
    sp(0.72, 0.282, 0.11, 'Flock', 'Small birds scatter across the grey sky to the right.'),
    sp(0.406, 0.115, 0.08, 'Willow', 'Trailing fronds hang from the top of the rock above the flock.'),
], ['Cleveland Museum of Art: One Hundred Birds', 'https://clevelandart.org/art/1991.10'])
A('CMA155800', 'Prunus', 'A long plum branch curves down the panel, covered in small buds and open blossoms.\nAttributed to Kano Einō, a head of the Kyoto Kano studio, the painting uses ink alone on plain paper. The sweeping bough and the fine twigs make a lively rhythm against the empty ground. The effect is fresh and spare.', [
    sp(0.641, 0.282, 0.09, 'Great bough', 'One thick limb arches from upper right toward the left.'),
    sp(0.406, 0.595, 0.09, 'Blossoms', 'Tiny rounded flowers are dotted along the slender shoots of the plum.'),
    sp(0.068, 0.058, 0.06, 'Seal', 'A red stamp sits in the top left corner of the panel.'),
], ['Cleveland Museum of Art: Prunus', 'https://clevelandart.org/art/1991.123'])
A('CMA145374', 'Flowers and Birds in a Spring Landscape, with Ducks', "Two ducks swim past a grassy bank while a white heron drops from the pale sky.\nThe painting is attributed to Kano Motonobu, who shaped the Kano school into Japan's leading studio. Great stretches of bare paper become water and air, with small precise touches for the birds and reeds.", [
    sp(0.499, 0.789, 0.07, 'Swimming ducks', 'The pair moves side by side through gentle ripples near the bank.'),
    sp(0.189, 0.323, 0.07, 'Heron', 'With legs trailing, it descends toward the water below the bird.'),
    sp(0.809, 0.803, 0.08, 'Grasses', 'Fine upright blades grow along the sloping shore beside the birds.'),
], ['Cleveland Museum of Art: Flowers and Birds in a Spring Landscape, with Ducks', 'https://clevelandart.org/art/1970.6.2'])
A('CMA145376', 'Flowers and Birds in a Spring Landscape, with Pheasants', 'A pair of bright pheasants perches on a rock beneath blooming peonies, with mountains far behind.\nAttributed to Kano Motonobu, the work joins crisp Chinese style ink rocks with rich colour in the birds and flowers. Sparrows dart through the open air and lead the eye into the distance. The colours glow warmly.', [
    sp(0.415, 0.637, 0.08, 'Pheasants', 'Red and green plumage marks the male beside his mate.'),
    sp(0.567, 0.563, 0.09, 'Peonies', 'Large pale blooms crowd above the birds on the rock.'),
    sp(0.581, 0.25, 0.06, 'Flying birds', 'Small sparrows swoop across the empty sky above the far snow.'),
], ['Cleveland Museum of Art: Flowers and Birds in a Spring Landscape, with Pheasants', 'https://clevelandart.org/art/1970.6.4'])
A('CMA156873', 'Chinese Sages', "A group of old men in long robes and a child stand talking beneath a pine near a waterfall.\nAttributed to Kano Tan'yu, the leading painter to the shogunate, the picture turns to Chinese worthies, a favoured subject for warrior patrons. Brisk outlines and pale washes keep the gathering light and dignified.", [
    sp(0.427, 0.773, 0.1, 'Gathering', 'The bearded sages lean toward one another in conversation under the tree.'),
    sp(0.803, 0.681, 0.08, 'Waterfall', 'Water falls softly behind the figures on the right of the pine tree.'),
    sp(0.712, 0.313, 0.09, 'Pine', 'A dark bough stretches over from the upper right of the whole picture.'),
], ['Cleveland Museum of Art: Chinese Sages', 'https://clevelandart.org/art/1992.83'])
A('CMA79572', 'Rocks and Waves', 'Curling waves crash around jagged rocks under a golden haze.\nAttributed to Kano Motonobu, this painting turns moving water into looping, patterned lines. The solid slanting crags in the foreground hold firm against the churning sea that stretches upward toward the horizon. The sense of force is very vivid.', [
    sp(0.452, 0.762, 0.09, 'Rock', 'A tall slanting crag rises from the foam and breaking surf.'),
    sp(0.393, 0.438, 0.11, 'Waves', 'Lines curl and fork to show the restless water of the deep sea.'),
    sp(0.492, 0.094, 0.09, 'Golden haze', 'A warm band of mist closes the top of the scene.'),
], ['Cleveland Museum of Art: Rocks and Waves', 'https://clevelandart.org/art/2015.462'])
A('CMA160491', 'Daoist Immortal', 'An immortal rides a horse on a cloud, while a traveller below sprawls on the ground and stares up.\nHanabusa Itchō, known for wit and lively figures, paints the marvel with quick ink strokes. The empty paper between the two men makes the leap from earth to sky feel vast.', [
    sp(0.742, 0.271, 0.09, 'Immortal and horse', 'Riding on a puff of cloud, they float away upward.'),
    sp(0.281, 0.733, 0.08, 'Astonished man', 'He twists on the ground with his broad hat to see the sight.'),
    sp(0.081, 0.772, 0.06, 'Brushed characters', 'Brushed characters stand beside the left edge of the painted sheet.'),
], ['Cleveland Museum of Art: Daoist Immortal', 'https://clevelandart.org/art/1998.293'])
A('CMA146212', 'Lions and Tigers in Peony and Bamboo', 'A great curly maned lion prowls across a golden screen toward rocks and white peonies.\nYamaguchi Sekkei, trained in the Kano tradition, painted the screen in 1668. Gold leaf served as a bright background that also reflected light into dim rooms, and the beasts play across its six panels. The joke is gentle and clear.', [
    sp(0.244, 0.577, 0.09, 'Lion', 'Its swirling mane and spotted coat fill the left panels.'),
    sp(0.773, 0.309, 0.08, 'Peonies', 'Large white flowers bloom against the gold at the right.'),
    sp(0.753, 0.68, 0.09, 'Rock and companion', 'A second beast clambers about the dark boulder beside the beasts.'),
], ['Cleveland Museum of Art: Lions and Tigers in Peony and Bamboo', 'https://clevelandart.org/art/1972.10.1'])
A('CMA314368', 'Rama and Sita Enthroned', 'Rama and Sita sit beneath a canopy while monkeys, a bear and princes pay their respects.\nThe scene closes the Ramayana epic, when Rama returns from fourteen years of exile. The monkey and bear allies who helped to rescue Sita are honoured alongside the courtiers in this Pahari painting. The mood is bold and festive.', [
    sp(0.487, 0.501, 0.07, 'Rama and Sita', 'The blue skinned hero sits beside his queen on the throne.'),
    sp(0.244, 0.595, 0.08, 'Animal allies', 'Monkeys and a bear stand with folded hands before the throne.'),
    sp(0.548, 0.209, 0.09, 'Canopy', 'A rose coloured dome crowns the golden seat above the royal pair.'),
], ['Cleveland Museum of Art: Rama and Sita Enthroned', 'https://clevelandart.org/art/2018.117'])
A('CMA154766', 'Malar Ragini, Krishna with Flute', 'Krishna plays the flute among women holding instruments, under dark monsoon clouds and calling peacocks.\nPaintings like this Rajasthani one give visual form to a musical mode. The blossoming trees, storm sky and dancing birds all evoke the season of rains that the melody celebrates. The court is calm and orderly.', [
    sp(0.516, 0.563, 0.06, 'Krishna', 'The blue skinned flute player stands at the centre of the dancing group.'),
    sp(0.525, 0.323, 0.07, 'Peacock', 'A great fan of feathers spreads above the trees among the trees.'),
    sp(0.502, 0.157, 0.1, 'Storm clouds', 'Curling grey shapes and lightning fill the sky above the grove.'),
], ['Cleveland Museum of Art: Malar Ragini, Krishna with Flute', 'https://clevelandart.org/art/1989.343'])
A('CMA136474', 'Kakubha Ragini', 'A woman stands alone holding garlands while two peacocks approach her in a flowering grove.\nThis early seventeenth century painting pictures a musical mode through the image of a longing lover. The bright yellow ground and thick foliage heighten the solitude of the figure at the centre. The scene feels full of motion.', [
    sp(0.451, 0.582, 0.07, 'Woman', 'In red and pale cloth, she waits with garlands in hand.'),
    sp(0.300, 0.692, 0.07, 'Peacock', 'A blue bird stands close at the left of the grove.'),
    sp(0.53, 0.23, 0.09, 'Flowering branches', 'Slender leaves and blossoms arch over the clearing of the quiet grove.'),
], ['Cleveland Museum of Art: Kakubha Ragini', 'https://clevelandart.org/art/1960.50'])
A('CMA160049', 'A Lohan and Attendant', 'A haloed elder sits among green and blue hills with a red table, while a small attendant kneels.\nLohans were enlightened disciples of the Buddha who protect the teaching. This Tibetan painting of the seventeenth century borrows its landscape and bright mineral colour from Chinese models. The mood is tender and still.', [
    sp(0.376, 0.48, 0.07, 'Lohan', 'The bald elder wears layered robes within a pale halo.'),
    sp(0.834, 0.783, 0.06, 'Attendant', 'A crouching figure reaches up toward the master beside the table.'),
    sp(0.327, 0.157, 0.09, 'Pine', 'A twisted tree spreads its needles over the seat of the painted elder.'),
], ['Cleveland Museum of Art: A Lohan and Attendant', 'https://clevelandart.org/art/1997.306'])
A('CMA150085', 'Lovers and an Old Woman', 'A blue skinned prince in yellow looks up toward a lady at a high window, as an old woman stands at the door.\nPainted at Kishangarh in Rajasthan, the work sets a tender meeting at dusk. The red curtain, dark sky and carefully drawn terrace give the scene a quiet charge.', [
    sp(0.319, 0.543, 0.07, 'Prince', 'Gold patterned robes make him stand out on the terrace.'),
    sp(0.814, 0.184, 0.06, 'Lady at the window', 'She looks down from a small arched opening beside the tower.'),
    sp(0.714, 0.616, 0.06, 'Old woman', 'A figure in white waits beside the hanging curtain of the doorway.'),
], ['Cleveland Museum of Art: Lovers and an Old Woman', 'https://clevelandart.org/art/1980.29'])
A('CMA118630', 'Akbar Mounting His Horse', 'An emperor steps up to his horse among rocks, cattle and antelope, with attendants behind.\nThis leaf comes from a history of the reign of Akbar. It is drawn mostly in monochrome washes with a few areas of brighter colour, a delicate manner known in Persian as half pen. The effect is very hushed.', [
    sp(0.376, 0.449, 0.07, 'Akbar and horse', 'He places a foot to mount the dark steed while attendants wait.'),
    sp(0.515, 0.689, 0.1, 'Cattle', 'Pale humped oxen rest and stand in the foreground of the drawing.'),
    sp(0.515, 0.918, 0.08, 'Antelope', 'Pairs of deer spar and graze along the bottom edge of the page.'),
], ['Cleveland Museum of Art: Akbar Mounting His Horse', 'https://clevelandart.org/art/1939.65'])
A('CMA162524', 'Raja Riding a Horse', 'A nobleman in purple coat and red hat rides a pale horse with a flowing black mane.\nKalighat painters of Kolkata made such bold pictures quickly for sale near the temple. Sweeping brush strokes shade the rounded forms, and the plain ground lets the colours ring out. The detail rewards close looking.', [
    sp(0.422, 0.23, 0.08, 'Rider', 'A moustached face sits below a feathered red hat of the elegant figure.'),
    sp(0.876, 0.397, 0.09, "Horse's head", 'A striped black mane falls beside the large eye of the pale mount.'),
    sp(0.657, 0.841, 0.07, 'Legs and boot', 'Red trousers end in a black shoe at the flank.'),
], ['Cleveland Museum of Art: Raja Riding a Horse', 'https://clevelandart.org/art/2003.161'])

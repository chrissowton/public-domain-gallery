# Batch 225: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA154759', 'Krishna Summoning the Cows', 'Cows stream toward Krishna through a grove as a black storm sky flickers with golden lightning.\nPainted in the Pahari hill kingdoms of northern India around 1785, the page shows the young god as a herdsman who gathers his cattle before the monsoon rain breaks.', [
    sp(0.549, 0.421, 0.07, 'Krishna', 'The blue skinned herdsman stands tall among the trees and his herd.'),
    sp(0.793, 0.136, 0.08, 'Lightning', 'Fine gold lines zigzag across the dark monsoon clouds above.'),
    sp(0.254, 0.792, 0.09, 'Cattle', 'White, black and brown cows crowd together along the winding stream.'),
], ['Cleveland Museum of Art: Krishna Summoning the Cows', 'https://clevelandart.org/art/1989.339'])
A('CMA146117', 'Krishna Returns with the Cowherds to Braj', 'Krishna and his friends share a meal by the river, then drive the herd home to the white houses of the village.\nThis page from a Bhagavata Purana, painted in the northern hills around 1830, tells both moments in one green landscape, with a great serpent lying among the slopes.', [
    sp(0.193, 0.544, 0.08, 'Shared meal', 'Cowherds sit on the grass around their blue skinned companion.'),
    sp(0.264, 0.103, 0.06, 'God on a swan', 'A crowned deity on a white bird looks down from the clouds.'),
    sp(0.895, 0.588, 0.07, 'Village', 'White buildings at the right mark the end of the journey.'),
], ['Cleveland Museum of Art: Krishna Returns with the Cowherds to Braj', 'https://clevelandart.org/art/1971.301'])
A('CMA170848', 'Shamsa with Portrait of Aurangzeb', 'A many pointed sunburst of gold and blue surrounds a tiny portrait of an emperor.\nSuch medallions, called shamsas, opened the royal albums of the Mughal court. This one, from the Kevorkian Album, is associated with the painter Bichitr and frames Aurangzeb at its centre.', [
    sp(0.505, 0.501, 0.06, 'Portrait', 'A small profile of the emperor sits inside the central roundel.'),
    sp(0.505, 0.313, 0.08, 'Sunburst', 'Interlocking petals of fine ornament radiate outward like light from the centre.'),
    sp(0.505, 0.793, 0.06, 'Inscription', 'A short line of writing sits below the great medallion.'),
], ['Cleveland Museum of Art: Shamsa with Portrait of Aurangzeb', 'https://clevelandart.org/art/2013.331'])
A('CMA314378', "Rama's Brothers Set Out from Ayodhya", 'A long procession leaves a walled city, with riders, elephants and banners filing between white walls.\nPainted in the Pahari hills around 1777, this page from the Ramayana shows Bharata and Shatrughna setting out to find their exiled brother Rama and his companion Lakshmana.', [
    sp(0.59, 0.574, 0.08, 'The princes', 'Richly dressed riders travel at the heart of the column.'),
    sp(0.773, 0.178, 0.08, 'Garden', 'Blossoming trees and neat beds lie beyond the palace walls.'),
    sp(0.142, 0.388, 0.07, 'Palace gate', 'Followers pour out of the doorway on the left side.'),
], ["Cleveland Museum of Art: Rama's Brothers Set Out from Ayodhya", 'https://clevelandart.org/art/2018.119'])
A('CMA170880', 'Court Lady Pouring Wine', 'A woman in a green veil is shown in profile inside an oval, holding a small cup.\nMade about 1760, probably in Lucknow, this album page has the refined finish of late Mughal portraiture. Pearls and fine transparent cloth are picked out against a dark ground.', [
    sp(0.491, 0.371, 0.06, 'Profile', 'The face is drawn with a single clear line and delicate shading.'),
    sp(0.676, 0.603, 0.05, 'Cup', 'Her hennaed hands hold a little vessel before her at chest height.'),
    sp(0.407, 0.510, 0.06, 'Green veil', 'The soft green drape falls from her head over one shoulder.'),
], ['Cleveland Museum of Art: Court Lady Pouring Wine', 'https://clevelandart.org/art/2013.348'])
A('CMA170865', 'A Princess on a Terrace with Attendants at Night', 'A princess leans back on cushions before a white pavilion while companions attend her under a black sky.\nThis Mughal style painting was made at Farrukhabad about 1760. Orange and green robes and a red edged awning glow against the darkness.', [
    sp(0.414, 0.211, 0.08, 'Awning', 'A striped red canopy shades the open front of the pavilion.'),
    sp(0.333, 0.706, 0.06, 'Princess', 'The central figure reclines against cushions and raises one arm.'),
    sp(0.810, 0.754, 0.07, 'Attendants', 'A row of women sit facing her on the carpet.'),
], ['Cleveland Museum of Art: A Princess on a Terrace with Attendants at Night', 'https://clevelandart.org/art/2013.341'])
A('CMA170830', 'An Ambassador before Humayun', 'An emperor sits enthroned beneath a canopy while an envoy and courtiers gather, and horses wait below.\nThe Mughal painter Miskin made this around 1610. Crowded groups and rocky ground lead the eye upward to the ruler at the centre of the court.', [
    sp(0.321, 0.313, 0.07, 'Enthroned ruler', 'The emperor sits on a raised seat under the tiled canopy.'),
    sp(0.384, 0.803, 0.07, 'Meeting', 'Two robed men clasp hands in the lower part of the scene.'),
    sp(0.75, 0.835, 0.07, 'Horse', 'A saddled horse and its groom stand at the right.'),
], ['Cleveland Museum of Art: An Ambassador before Humayun', 'https://clevelandart.org/art/2013.320'])
A('CMA314473', 'Maru Ragini', 'A young man in white leads a kneeling camel among flowering plants and tall dark trees.\nThis Rajput page belongs to a Ragamala, a series that pictures musical melodies as scenes. Maru is linked with desert journeys, and the bright yellow ground suggests heat.', [
    sp(0.383, 0.543, 0.06, 'Young man', "He stands in a white coat holding the animal's lead."),
    sp(0.622, 0.605, 0.07, 'Camel', 'The animal bends its neck, with a red cloth across its back.'),
    sp(0.319, 0.313, 0.08, 'Trees', 'Dense dark crowns rise against the yellow background of the page.'),
], ['Cleveland Museum of Art: Maru Ragini', 'https://clevelandart.org/art/2018.168'])
A('CMA314490', 'Krishna Under a Canopy', 'Krishna rests on a cushion beneath a slanting awning while two women attend him.\nPainted in Rajasthan around 1680, the page uses flat bright colour and crisp outlines. White domes and a flock of birds complete the palace setting.', [
    sp(0.532, 0.678, 0.07, 'Krishna', 'The blue god in yellow cloth sits at ease with a flower.'),
    sp(0.309, 0.23, 0.08, 'White domes', 'Rounded roofs of a pavilion rise against the blue sky.'),
    sp(0.303, 0.741, 0.07, 'Attendant', 'A woman in a red skirt holds up a round fan.'),
], ['Cleveland Museum of Art: Krishna Under a Canopy', 'https://clevelandart.org/art/2018.184'])
A('CMA314223', 'Raja Hari Sen of Mandi', 'A ruler stands in profile in a white robe and orange turban, one hand on a long sword.\nThis portrait from the hill kingdom of Mandi, painted around 1650, borrows the Mughal custom of showing a sitter full length against a plain green ground.', [
    sp(0.479, 0.198, 0.07, 'Turban and face', 'An orange turban tops a face with a full dark moustache.'),
    sp(0.423, 0.626, 0.07, 'Sword', 'The sheathed weapon serves as a staff under his hands.'),
    sp(0.471, 0.887, 0.06, 'Slippers', 'Pointed pink shoes are planted firmly on the ground below the white robe.'),
], ['Cleveland Museum of Art: Raja Hari Sen of Mandi', 'https://clevelandart.org/art/2018.96'])
A('CMA314487', 'Maharao Ram Singh II of Kota Worships Brij Nathji', 'A ruler and a priest stand on either side of a richly adorned image of the god in its shrine.\nMade in Kota in the 1830s, it shows Ram Singh II honouring Brij Nathji, a form of Krishna held as patron of the royal house, dressed here as a bridegroom.', [
    sp(0.498, 0.516, 0.08, 'The deity', 'A dark image wears garlands, jewels and a tall headdress.'),
    sp(0.112, 0.619, 0.08, 'Ruler', 'He stands with palms joined in reverence before the god.'),
    sp(0.736, 0.568, 0.08, 'Attendant', 'A man in white waves a whisk beside the shrine.'),
], ['Cleveland Museum of Art: Maharao Ram Singh II of Kota Worships Brij Nathji', 'https://clevelandart.org/art/2018.181'])
A('CMA314498', 'Nanda and the Elders in Council with the Cowherds', "A small gathering sits among tall trees beside a river, with cattle nearby and a pale meadow beyond.\nThis Rajasthani page from the Bhagavata Purana, around 1695, shows Krishna's foster father Nanda taking counsel with the village elders.", [
    sp(0.488, 0.619, 0.07, 'Council', 'The elders sit facing one another in a clearing among the palms.'),
    sp(0.254, 0.465, 0.08, 'Grove', 'Rounded dark trees and palms are spaced across the land.'),
    sp(0.138, 0.697, 0.06, 'Cattle', 'Cows and calves gather near the left edge of the scene below the trees.'),
], ['Cleveland Museum of Art: Nanda and the Elders in Council with the Cowherds', 'https://clevelandart.org/art/2018.192'])
A('CMA314442', 'The Elephant of Maharana Jai Singh Catches a Horse by the Tail', 'A charging elephant seizes the tail of a fleeing horse as men with poles run beside them.\nPainted in Mewar around 1680, it records a lively episode involving a royal elephant. The plain green ground makes every gesture and outstretched leg easy to follow.', [
    sp(0.397, 0.496, 0.09, 'Elephant', 'The great animal gallops with trunk extended and bright trappings.'),
    sp(0.824, 0.403, 0.07, 'Horse and rider', 'The brown horse rears away as its tail is caught.'),
    sp(0.529, 0.791, 0.07, 'Runners', 'Attendants on foot hurry to bring the elephant under control.'),
], ['Cleveland Museum of Art: The Elephant of Maharana Jai Singh Catches a Horse by the Tail', 'https://clevelandart.org/art/2018.137'])
A('CMA314465', 'Sultan Ibrahim ibn Adham Visited by Angels', 'Winged visitors bring dishes to a holy man seated in a rocky landscape, while another sits in a pink grotto.\nPainted in Rajasthan about 1740, it tells of a ruler who gave up his throne of Balkh for a life of devotion.', [
    sp(0.753, 0.503, 0.07, 'The ascetic', 'A white bearded man sits cross legged beneath a great tree.'),
    sp(0.214, 0.615, 0.08, 'Second holy man', 'Another elder rests within a hollow of pink rock below the sky.'),
    sp(0.478, 0.601, 0.08, 'Visitors', 'Graceful figures approach carrying covered dishes toward the seated holy man.'),
], ['Cleveland Museum of Art: Sultan Ibrahim ibn Adham Visited by Angels', 'https://clevelandart.org/art/2018.160'])
A('CMA162475', 'Vishnu and Lakshmi', 'The dark skinned god Vishnu sits beside his consort Lakshmi, with a small winged figure below.\nThis is a Kalighat painting from Kolkata, about 1890. Such quickly brushed sheets were sold to pilgrims near the Kali temple, and are admired for their bold sweeping line.', [
    sp(0.447, 0.313, 0.07, 'Vishnu', 'Crowned and dark, he sits with several arms raised beside the goddess.'),
    sp(0.739, 0.397, 0.06, 'Lakshmi', 'Draped in red, the goddess leans close beside him of the throne.'),
    sp(0.612, 0.845, 0.06, 'Garuda', 'The bird like mount of the god appears beneath the seat.'),
], ['Cleveland Museum of Art: Vishnu and Lakshmi', 'https://clevelandart.org/art/2003.132'])
A('CMA162525', 'Annapurna and Shiva', 'The goddess Annapurna, haloed in green rays, offers food to the god Shiva.\nMade in the Kalighat style in Kolkata about 1890, it shows the goddess of nourishment with a few confident strokes and broad washes of red, yellow and grey.', [
    sp(0.289, 0.23, 0.07, 'Annapurna', 'Her face is framed by a crown and a ring of green rays.'),
    sp(0.673, 0.23, 0.06, 'Shiva', 'The pale god wears his matted hair piled high on his head.'),
    sp(0.442, 0.49, 0.06, 'Offering', 'Their hands meet where food passes from one to the other.'),
], ['Cleveland Museum of Art: Annapurna and Shiva', 'https://clevelandart.org/art/2003.162'])
A('CMA141755', 'Brahma Hides the Cowherds and the Calves in a Cave', 'A four headed god flies on a white swan while small figures are tucked inside a mountain cave.\nThis Basohli page from a Bhagavata Purana, about 1763, shows Brahma testing Krishna by spiriting away his companions and their calves.', [
    sp(0.311, 0.242, 0.07, 'Brahma', 'The many headed creator rides his swan across the sky.'),
    sp(0.702, 0.813, 0.06, 'Cave', 'Herders peer out from a dark opening in the slope.'),
    sp(0.315, 0.645, 0.09, 'Hills', 'Streaked pink and grey rocks fill the lower half of the composition.'),
], ['Cleveland Museum of Art: Brahma Hides the Cowherds and the Calves in a Cave', 'https://clevelandart.org/art/1965.335'])
A('CMA153198', 'Krishna Playing the Flute and Other Episodes', 'A grid of small scenes tells several stories from the life of Krishna at once.\nPainted in the Malwa region around 1650 from the Bhagavata Purana, the page uses strong blocks of red, blue and white to separate one event from the next.', [
    sp(0.488, 0.626, 0.09, 'Central circle', 'Companions sit in a ring around the god within red ground.'),
    sp(0.173, 0.658, 0.08, 'Cows', 'A line of white cattle moves across the left side.'),
    sp(0.854, 0.802, 0.08, 'Great creature', 'A huge white head with open jaws fills the corner.'),
], ['Cleveland Museum of Art: Krishna Playing the Flute and Other Episodes', 'https://clevelandart.org/art/1986.174'])
A('CMA153373', 'Radha and Krishna Seated on a Balcony', 'The divine lovers sit together in a high white pavilion while women wait in the court below.\nThis Pahari painting of about 1760 sets the pair against the evening, framed by arches and a leafy tree.', [
    sp(0.516, 0.386, 0.07, 'Radha and Krishna', 'The couple are framed by the arch of the balcony.'),
    sp(0.344, 0.814, 0.08, 'Women below', 'Figures in red and white stand talking in the courtyard.'),
    sp(0.906, 0.532, 0.07, 'Tree', 'Thick dark foliage rises along the right edge of the painting.'),
], ['Cleveland Museum of Art: Radha and Krishna Seated on a Balcony', 'https://clevelandart.org/art/1986.61'])
A('CMA141659', 'The Approach of Krishna', 'Krishna stands holding a flower as a woman sits with a companion inside a curtained pavilion.\nThis page from a Rasamanjari, a poem classifying lovers and their moods, was painted in the hills around 1665. Flat red and yellow heighten the drama of the meeting.', [
    sp(0.254, 0.566, 0.08, 'Krishna', 'The blue god in a yellow lower garment waits outside.'),
    sp(0.716, 0.596, 0.08, 'The heroine', 'She sits on a patterned carpet with her confidante inside the pavilion.'),
    sp(0.702, 0.134, 0.07, 'Domed roof', 'Small grey towers crown the pavilion above the curtained room.'),
], ['Cleveland Museum of Art: The Approach of Krishna', 'https://clevelandart.org/art/1965.249'])
A('CMA101359', 'Portrait of Emperor Jahangir Riding an Elephant', 'A great elephant strides across rocky ground with a rider on its neck, drawn mostly in fine line.\nThis Mughal drawing, from the first half of the eighteenth century, looks back to the emperor Jahangir, and is set within gilded borders.', [
    sp(0.547, 0.397, 0.09, 'Elephant', "Delicate shading gives weight to the animal's folded skin of the painted page."),
    sp(0.514, 0.261, 0.06, 'Rider', 'The mounted figure sits high, holding a long goad in one hand.'),
    sp(0.096, 0.543, 0.04, 'Gilded border', 'Bands of gold leaf patterns frame the drawing around the whole drawing.'),
], ['Cleveland Museum of Art: Portrait of Emperor Jahangir Riding an Elephant', 'https://clevelandart.org/art/1920.1970'])
A('CMA154765', 'Kanhara Ragini', 'Hunters and courtiers meet below rocky hills where a dark elephant runs and animals graze.\nThis Ragamala page from the Bundi and Kota school, about 1760, pictures a melody sung in praise of Krishna for overcoming an elephant demon.', [
    sp(0.303, 0.292, 0.07, 'Elephant', 'The dark animal bounds across the upper hills of the painted page.'),
    sp(0.51, 0.553, 0.08, 'Meeting', 'Richly dressed men stand talking beside a slender tree at the centre.'),
    sp(0.676, 0.762, 0.06, 'White horse', 'A saddled horse waits at the lower right of the page.'),
], ['Cleveland Museum of Art: Kanhara Ragini', 'https://clevelandart.org/art/1989.342'])
A('CMA155590', 'Vishnu and Lakshmi on Garuda', 'Vishnu and Lakshmi ride through a golden sky on the back of the great green bird Garuda.\nPainted in Bundi around 1750, the page gives the divine mount sweeping wings and a lotus seat for the couple.', [
    sp(0.559, 0.308, 0.08, 'Divine couple', 'The blue god and his consort sit close on a lotus.'),
    sp(0.234, 0.385, 0.07, 'Garuda', 'The bird has a green human form with a hooked beak.'),
    sp(0.458, 0.744, 0.09, 'Wings', 'Long banded feathers spread beneath the riders and fill the lower sky.'),
], ['Cleveland Museum of Art: Vishnu and Lakshmi on Garuda', 'https://clevelandart.org/art/1990.38'])
A('CMA117676', 'Krishna and Balarama Approaching Mathura', "The two brothers walk toward a walled city with cattle leaping around them.\nThis Kota painting of the 1740s is from the story of Krishna's journey to Mathura, where he would confront the tyrant Kamsa.", [
    sp(0.146, 0.463, 0.06, 'The brothers', 'One blue and one fair, they stride side by side.'),
    sp(0.305, 0.537, 0.08, 'Cattle', 'Cows and calves prance along the road of the scene below the trees.'),
    sp(0.722, 0.488, 0.08, 'City pavilion', 'Men sit under a striped canopy within the walls of the city.'),
], ['Cleveland Museum of Art: Krishna and Balarama Approaching Mathura', 'https://clevelandart.org/art/1938.302'])
A('CMA125582', 'Radha and Krishna Caught in a Storm', 'Under rolling dark clouds, Krishna holds Radha close while others hurry across the hill.\nThis early Mughal period painting, about 1618, turns a sudden monsoon shower into a tender moment, with simple buildings set against black hills.', [
    sp(0.708, 0.511, 0.07, 'The couple', 'They shelter together at the right of the scene of the hill.'),
    sp(0.49, 0.095, 0.09, 'Storm clouds', 'Heavy rounded clouds roll across the top of the darkened sky above.'),
    sp(0.208, 0.626, 0.08, 'Running figures', 'Women and a cloaked man rush for cover from the rain.'),
], ['Cleveland Museum of Art: Radha and Krishna Caught in a Storm', 'https://clevelandart.org/art/1947.503'])
A('CMA140479', 'Krishna and Radha under Mount Govardhan', 'A swirling ink drawing shows a mountain lifted over a crowd as rain and serpentine clouds lash around.\nMade in Kota about 1720, it treats the story of Krishna raising Mount Govardhan to shelter the villagers from the storms of Indra.', [
    sp(0.464, 0.313, 0.09, 'Mountain', 'Loops of rapid line build the lifted hill and its trees.'),
    sp(0.81, 0.47, 0.06, 'White passage', 'Opaque white corrects and highlights figures beneath a parasol on the right.'),
    sp(0.433, 0.908, 0.08, 'Creatures', 'Birds and animals are scrawled along the bottom of the drawing.'),
], ['Cleveland Museum of Art: Krishna and Radha under Mount Govardhan', 'https://clevelandart.org/art/1964.389'])
A('CMA146202', 'Kakubha Ragini', 'A woman holding garlands walks among peacocks before a flame red hill.\nThis Ragamala page, probably from Jaipur around 1750, pictures the melody Kakubha as a lady longing for an absent lover, with verses written above.', [
    sp(0.533, 0.616, 0.07, 'The heroine', 'She stands alone in a golden skirt, garlands in hand.'),
    sp(0.287, 0.699, 0.07, 'Peacocks', 'The birds crane toward her from the rocks on either side.'),
    sp(0.492, 0.121, 0.09, 'Verses', 'Lines of poetry on a yellow band describe the mood.'),
], ['Cleveland Museum of Art: Kakubha Ragini', 'https://clevelandart.org/art/1971.92'])
A('CMA161772', 'Saindhavi Ragini of the Sri Raga Family', 'Three women stand in a flowering garden beside a brightly coloured domed pavilion.\nPainted in the early seventeenth century in a popular Mughal manner, this Ragamala page sets a small jewel like scene within wide plain margins and verse.', [
    sp(0.325, 0.562, 0.08, 'Three women', 'They stand together against a yellow flowered ground in the garden.'),
    sp(0.641, 0.288, 0.08, 'Pavilion', 'A tiered dome and red eaves crown the building on the right.'),
    sp(0.447, 0.095, 0.09, 'Verse', 'Black lettering describes the musical mode above the small painted scene.'),
], ['Cleveland Museum of Art: Saindhavi Ragini of the Sri Raga Family', 'https://clevelandart.org/art/2001.112'])
A('CMA162479', 'Rama and Sita Enthroned', 'Rama and Sita sit in state beneath a red parasol as Hanuman bows low before them.\nThis leaf comes from a Kalighat album made in Kolkata about 1890. Lively colour and simple shapes present a much loved scene from the Ramayana.', [
    sp(0.414, 0.468, 0.07, 'Rama', 'The green skinned hero sits crowned at the centre of the throne.'),
    sp(0.478, 0.194, 0.07, 'Parasol', 'The red umbrella is a sign of royal dignity over the throne.'),
    sp(0.465, 0.863, 0.07, 'Hanuman', 'The faithful monkey stretches out in devotion at their feet.'),
], ['Cleveland Museum of Art: Rama and Sita Enthroned', 'https://clevelandart.org/art/2003.134'])
A('CMA115986', 'Couple Playing Chaupar on a Terrace', 'A man and woman bend over a cross shaped game while attendants look on.\nThis lightly drawn study from the Kangra school, about 1795, shows how painters laid out a composition in fine line before colour was added.', [
    sp(0.337, 0.49, 0.07, 'Woman player', 'She leans forward to make her move on the cloth board.'),
    sp(0.827, 0.501, 0.07, 'Man player', 'Her partner sits opposite against a large cushion as he plays.'),
    sp(0.582, 0.637, 0.07, 'Game board', 'The long arms of the chaupar cloth lie between them.'),
], ['Cleveland Museum of Art: Couple Playing Chaupar on a Terrace', 'https://clevelandart.org/art/1936.683'])
A('CMA170776', 'A Dancing Dervish and Three Musicians', 'An old dervish dances with flying sleeves as three companions make music and look on.\nThis small page from a collection of poems by Urfi was made in the Deccan in 1637, and is set within layers of flowered borders.', [
    sp(0.485, 0.407, 0.06, 'Dervish', 'His long red sleeves whirl above his head as he dances.'),
    sp(0.45, 0.657, 0.06, 'Drummer', 'A seated musician holds a round frame drum near the dancer.'),
    sp(0.265, 0.584, 0.04, 'Floral border', 'Gold scrolls and blossoms surround the little scene on every side.'),
], ['Cleveland Museum of Art: A Dancing Dervish and Three Musicians', 'https://clevelandart.org/art/2013.288'])
A('CMA97500', 'Emperor Shah Jahan on Horseback', 'A haloed emperor rides in profile, a long spear over his shoulder, as tiny angels hover above.\nThis late seventeenth century Mughal drawing is mostly fine line with touches of red, set within a patterned pink border.', [
    sp(0.409, 0.397, 0.06, 'Emperor', 'His head is ringed by a halo, a mark of imperial status.'),
    sp(0.621, 0.511, 0.08, 'Horse', 'The animal lifts one foreleg in a measured step across the page.'),
    sp(0.424, 0.209, 0.06, 'Angels', 'Two small winged figures float in the sky above the rider.'),
], ['Cleveland Museum of Art: Emperor Shah Jahan on Horseback', 'https://clevelandart.org/art/1917.1065'])
A('CMA162491', 'Dusmanta Garlanding Shakuntala', 'A prince in purple places a garland on a woman in red.\nThis Kalighat painting of about 1890 pictures the marriage of Dushyanta and Shakuntala, a story told in the Mahabharata and made famous by the playwright Kalidasa.', [
    sp(0.276, 0.417, 0.08, 'Dushyanta', 'The mustached prince wears a plumed turban and black boots.'),
    sp(0.697, 0.522, 0.08, 'Shakuntala', 'She stands modestly in a long red sari with lowered eyes.'),
    sp(0.584, 0.209, 0.07, 'Garland', 'His raised hands pass the strand over her head as they marry.'),
], ['Cleveland Museum of Art: Dusmanta Garlanding Shakuntala', 'https://clevelandart.org/art/2003.141'])

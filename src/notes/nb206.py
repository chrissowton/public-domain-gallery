# Batch 206: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA153348', 'Landscape in the Style of Jing Hao', 'Rounded mountains rise above a village half hidden among winter trees beside a wide river.\nZhai Dakun painted this leaf in 1775, naming the tenth century master Jing Hao as his model. Such homage was central to Chinese painting of the Qing period, when an artist showed learning by rethinking an old manner in personal brushwork.', [
    sp(0.171, 0.193, 0.09, 'Inscription', 'Columns of brisk calligraphy in the upper left name the model.'),
    sp(0.25, 0.824, 0.08, 'Village', "Small roofs nestle among slender trees close to the water's edge."),
    sp(0.736, 0.48, 0.12, 'Rounded peaks', 'Stroked slopes and dark dots build up the heavy mountain mass.'),
], ['Cleveland Museum of Art: Landscape in the Style of Jing Hao', 'https://clevelandart.org/art/1986.49.11'])
A('CMA143243', 'Peonies, from a Desk Album', 'Three red orange blooms on long stems lean out from a mass of deeply cut leaves.\nZhang Ruoai, a scholar official at the Qianlong court, painted this small album of flowers and birds. He outlines every petal and leaf with care and lets the open paper on the left give the heavy heads room to nod.', [
    sp(0.183, 0.535, 0.07, 'Full bloom', 'Layers of ruffled petals shade from pink at the edge to deep red.'),
    sp(0.61, 0.423, 0.06, 'Half hidden flower', 'A third head peeps out from among the leaves of the plant.'),
    sp(0.844, 0.338, 0.11, 'Jagged leaves', 'Sharp green fingers spread across the right hand page of the album.'),
], ['Cleveland Museum of Art: Peonies, from a Desk Album', 'https://clevelandart.org/art/1967.193.e'])
A('CMA143247', 'Gossiping Sparrows', 'Two sparrows chatter at each other on a slender flowering branch.\nThis page comes from a little album of flowers and birds by Zhang Ruoai, who served the Qing court in the eighteenth century. The lively turn of the heads and open beaks make a tiny drama against the plain paper and soft blue grass.', [
    sp(0.468, 0.255, 0.07, 'Upper sparrow', 'It leans down from the twig with its beak pointed downward.'),
    sp(0.641, 0.61, 0.07, 'Lower sparrow', 'Upside down and calling back, it spreads its tail below.'),
    sp(0.122, 0.312, 0.09, 'Trunk and blossom', 'Small white flowers cluster on the branch that enters from the left.'),
], ['Cleveland Museum of Art: Gossiping Sparrows', 'https://clevelandart.org/art/1967.193.i'])
A('CMA142651', 'Pine-shaded Monastery on a Cloudy Mountain', 'A broad sweep of folded mountains surrounds groves of pine and a sheltered monastery.\nGu Chao, active in the late eighteenth century, works here on a long sheet with crisp, dry lines. Bands of blank space become cloud and water, parting the ridges so that the eye can wander slowly from one side to the other.', [
    sp(0.366, 0.41, 0.09, 'Cloud covered ridge', 'Pale slopes rise from mist at the left of the scroll.'),
    sp(0.803, 0.634, 0.08, 'Monastery', 'Roofs appear between the pines in a fold of the mountain.'),
    sp(0.183, 0.634, 0.08, 'Winding water', 'Thin lines trace a stream meandering across the open ground.'),
], ['Cleveland Museum of Art: Pine-shaded Monastery on a Cloudy Mountain', 'https://clevelandart.org/art/1966.375'])
A('CMA147926', 'Narcissus and Rocks', 'Long blade leaves of narcissus fan out beside a pitted garden stone.\nLu Tianru painted in the early Ming dynasty. The narcissus blooms in winter around the new year and was loved as a sign of purity and good fortune. Fine outlines on the warm, aged silk give the plant a graceful, almost weightless movement.', [
    sp(0.497, 0.626, 0.12, 'Arching leaves', 'Slender strips curve and cross in every direction over the stone.'),
    sp(0.529, 0.49, 0.07, 'Small blossoms', 'Little pale flowers hide among the upper leaves of the plant.'),
    sp(0.818, 0.803, 0.08, 'Garden rock', 'A knobbed stone anchors the composition at the lower right.'),
], ['Cleveland Museum of Art: Narcissus and Rocks', 'https://clevelandart.org/art/1974.28'])
A('CMA94600', 'Court Ladies in the Imperial Palace', 'Dozens of tiny women move through halls and terraces that climb a wooded mountainside.\nThe scroll belongs to the Yuan dynasty and imagines life inside a vast palace. Blue green roofs, red columns and drooping willows are drawn with fine ruled lines, a manner used by Chinese painters for splendid buildings of the past.', [
    sp(0.427, 0.386, 0.08, 'Upper terrace', 'Ladies in pale gowns gather along the railed gallery above the court.'),
    sp(0.555, 0.595, 0.08, 'Courtyard', 'Groups stroll and talk among the buildings and trees of the palace.'),
    sp(0.598, 0.877, 0.09, 'Willows', 'Dark trailing boughs screen the water at the foot of the scroll.'),
], ['Cleveland Museum of Art: Court Ladies in the Imperial Palace', 'https://clevelandart.org/art/1915.106'])
A('CMA148235', 'Egrets in the Snow', 'Two white egrets rest on a snowy rock beneath bamboo and heavy icicles.\nFan Qi, a Nanjing painter, made this leaf in the early 1650s. White pigment picks out snow, ice and feathers against silk washed a soft grey, while red berries add warmth to the winter stillness. The mood is still and cold.', [
    sp(0.360, 0.584, 0.07, 'Perched egret', 'It draws its long neck down into the plumage against the cold.'),
    sp(0.515, 0.672, 0.07, 'Its companion', 'The second bird bends forward with its bill near the rock.'),
    sp(0.259, 0.159, 0.1, 'Icicles and leaves', 'Frosted sprays hang down from the upper edge of the leaf.'),
], ['Cleveland Museum of Art: Egrets in the Snow', 'https://clevelandart.org/art/1975.22.10'])
A('CMA160125', 'Buffalo and Boy in an Autumn Landscape', 'A herdboy rides a water buffalo beneath trees turning red beside a calm river.\nThe fan shaped leaf is linked with Yan Ciping, a painter of the Southern Song court known for buffalo. Scenes of the ox and herdsman stood for a simple rural life, and in Chan Buddhism for the taming of the mind.', [
    sp(0.501, 0.686, 0.06, 'Boy and buffalo', 'The small rider passes quietly along the bank under the branches.'),
    sp(0.568, 0.48, 0.12, 'Red leaves', 'Thousands of tiny touches colour the autumn crown of the large tree.'),
    sp(0.721, 0.323, 0.08, 'Far hills', 'Soft rounded slopes fade into the evening behind the water.'),
], ['Cleveland Museum of Art: Buffalo and Boy in an Autumn Landscape', 'https://clevelandart.org/art/1997.86'])
A('CMA94607', 'Portrait of Madam Han', 'A woman in a brilliant red robe and jewelled headdress sits squarely facing the viewer.\nThe Ming dynasty ancestor portrait records Madam Han with the formal dignity owed to the dead. Her crown with dangling ornaments and the embroidered badge show the rank she held through her family. The pose is calm and frontal.', [
    sp(0.496, 0.125, 0.08, 'Headdress', 'A blue and gilt crown hangs with strings of beads at each side.'),
    sp(0.496, 0.344, 0.08, 'Rank badge', "The embroidered square marks her standing as an official's wife."),
    sp(0.496, 0.835, 0.11, 'Robe and throne', 'Broad red folds spread over the carved seat and footrest.'),
], ['Cleveland Museum of Art: Portrait of Madam Han', 'https://clevelandart.org/art/1915.112'])
A('CMA152410', 'Imaginary Portrait of Shundai Dazai', "A scholar kneels in a pale blue jacket, turning with an alert and friendly glance.\nTani Buncho never knew Dazai Shundai, a noted Confucian writer who died in 1747, and so he imagined him. Quick, sure strokes and light washes make the man feel present, with a friend's inscription beside him.", [
    sp(0.563, 0.314, 0.08, 'Lively face', 'A sidelong look and faint smile suggest a mind at work.'),
    sp(0.22, 0.188, 0.1, 'Inscription', "Large characters record the scholar's name and honour him beside the figure."),
    sp(0.702, 0.678, 0.11, 'Formal trousers', 'Bold grey strokes describe the stiff pleated cloth as he kneels.'),
], ['Cleveland Museum of Art: Imaginary Portrait of Shundai Dazai', 'https://clevelandart.org/art/1985.248'])
A('CMA172606', 'Deer beneath a Pine', 'A stag turns its head toward a resting doe under a twisting old pine.\nToda Tadanaka painted this in 1801 as part of a set of symbols of long life. Both deer and the evergreen pine wish the viewer many years, and fine brushwork on silk gives the fur and rocks a soft richness.', [
    sp(0.356, 0.49, 0.08, 'Standing stag', 'Antlers raised, it looks back over its spotted shoulder toward the doe.'),
    sp(0.686, 0.741, 0.07, 'Resting doe', 'Folded on the grass, she lifts her nose to meet the gaze.'),
    sp(0.305, 0.125, 0.11, 'Pine boughs', 'Dense green needles spread from the upper trunk across the scroll.'),
], ['Cleveland Museum of Art: Deer beneath a Pine', 'https://clevelandart.org/art/2015.86.2'])
A('CMA150872', 'Falcon', 'A hooded grey falcon sits proudly on a draped perch.\nThis is an example of Otsu-e, pictures made quickly and sold to travellers near the town of Otsu. A trained falcon was a lucky charm for a good harvest, and the flat shapes and repeated feather marks give the bird great decorative force.', [
    sp(0.401, 0.114, 0.07, 'Head and beak', 'The hooked bill curves sharply over the pale breast of the falcon.'),
    sp(0.538, 0.313, 0.09, 'Feather pattern', 'Rows of dark scalloped strokes cover the folded wing of the bird.'),
    sp(0.667, 0.584, 0.08, 'Perch and cloth', "A red band and cords mark the falconer's stand beneath the bird."),
], ['Cleveland Museum of Art: Falcon', 'https://clevelandart.org/art/1982.27'])
A('CMA152408', 'Mandarin Duck', 'A single mandarin duck glides past a stand of bending reeds.\nSesson Shukei, a Zen priest who painted in eastern Japan in the sixteenth century, varies dry and wet strokes and pale and dark ink to capture the quiet of the moment. Mandarin ducks usually appear in pairs, so this one seems especially alone.', [
    sp(0.59, 0.586, 0.1, 'The duck', 'Sail like feathers rise above the back as it floats.'),
    sp(0.163, 0.335, 0.12, 'Reeds', 'Long pointed leaves sweep across the left of the sheet.'),
    sp(0.061, 0.74, 0.06, 'Painted characters', "The painter's name stands in bold characters near the edge."),
], ['Cleveland Museum of Art: Mandarin Duck', 'https://clevelandart.org/art/1985.246'])
A('CMA145424', 'Three Sparrows', 'Three small sparrows fly across a wide and nearly empty field of paper.\nNagasawa Rosetsu painted this around 1793 as part of a set of sliding doors that also showed puppies and chrysanthemums. A faint circle shows where a door pull once sat. The empty space makes the birds seem quick and light.', [
    sp(0.114, 0.365, 0.06, 'Leading bird', 'With wings raised it heads toward the left edge of the scroll.'),
    sp(0.324, 0.386, 0.06, 'Second sparrow', 'Its brown cap and dark bib are brushed in a few strokes.'),
    sp(0.895, 0.532, 0.05, 'Old door pull', "The pale ring records the painting's former life as a sliding panel."),
], ['Cleveland Museum of Art: Three Sparrows', 'https://clevelandart.org/art/1970.71.4'])
A('CMA151529', 'Welcoming Descent of Jizo', 'Jizo steps down on two lotus blossoms, carried on a golden cloud through the dark.\nJizo is a bodhisattva who puts off Buddhahood in order to help others, and appears as a shaven headed monk. This thirteenth century Japanese scroll shows Jizo arriving to save a suffering believer, with rays of light spreading all around.', [
    sp(0.449, 0.261, 0.07, 'Face and halo', 'A calm face is ringed by a circle and fine golden rays.'),
    sp(0.665, 0.386, 0.04, 'Jewel', 'The raised hand holds a jewel that grants wishes for those in need.'),
    sp(0.485, 0.856, 0.11, 'Lotus on clouds', 'Each foot rests on a flower above the swirling vapour.'),
], ['Cleveland Museum of Art: Welcoming Descent of Jizo', 'https://clevelandart.org/art/1983.75'])
A('CMA153776', 'Genre Figures', 'Townspeople stride along, carrying their gear and gazing up at something beyond the frame.\nTakebe Socho painted these figures around 1816, turning folding screen panels that were later remounted as three scrolls. His easy line and light colour catch faces, patched clothes and companions with warmth and humour. The figures seem caught mid step.', [
    sp(0.212, 0.488, 0.07, 'Man with a sword', 'Craning his neck, he looks up with an open mouth.'),
    sp(0.529, 0.326, 0.07, 'Small animal', "A white creature perches high on a walker's hand raised hand."),
    sp(0.783, 0.338, 0.07, 'Falconer', 'A wide brimmed hat shades a traveller with a bird.'),
], ['Cleveland Museum of Art: Genre Figures', 'https://clevelandart.org/art/1987.72'])
A('CMA155381', 'Monkeys', 'An adult monkey grooms its young as they huddle close on a grassy bank.\nMori Sosen was famous for monkeys, which he studied closely from life. Countless fine hairs over soft washes make the fur seem thick and warm, and the pink faces give the family a gentle, absorbed intimacy.', [
    sp(0.366, 0.374, 0.09, 'Attentive parent', "Head bowed, the older monkey searches the little one's fur."),
    sp(0.58, 0.575, 0.06, 'Young monkey', 'A small pink face peers out from the shelter of the group.'),
    sp(0.712, 0.748, 0.08, 'Grasses', 'A few crisp leaves of fern frame the animals at the right side.'),
], ['Cleveland Museum of Art: Monkeys', 'https://clevelandart.org/art/1990.129'])
A('CMA86104', 'Coastal Landscape', 'Cliffs and pines hang in mist above a wide inlet where a small boat lies.\nThe ink painting is given to Iwasa Matabei, working around 1600. He lets the pale paper stand for water and air, and adds lines of poetry at the left, so that picture and words share the same quiet mood.', [
    sp(0.553, 0.287, 0.1, 'Great cliff', 'A rounded headland looms softly through the haze on the far side.'),
    sp(0.427, 0.83, 0.05, 'Boat', 'A tiny craft marks the scale of the water and rocks.'),
    sp(0.132, 0.267, 0.1, 'Poem', 'Flowing characters fill the empty sky on the left of the sheet.'),
], ['Cleveland Museum of Art: Coastal Landscape', 'https://clevelandart.org/art/2015.507'])
A('CMA148698', 'Lonely Temple in Autumn Mountains', 'A tall narrow scroll climbs past waterfalls and autumn trees to a bulging summit.\nHoashi Kyou, born in southern Japan, studied painting and Chinese literature in Kyoto. In 1869 he added a long poem in Chinese style at the top, describing friends who lose track of the way while talking among the colours of autumn.', [
    sp(0.328, 0.209, 0.1, 'Overhanging peak', 'A great knob of rock curls over the valley and river below.'),
    sp(0.234, 0.501, 0.07, 'Waterfall', 'A pale thread drops between the dark slopes of the scroll.'),
    sp(0.883, 0.114, 0.09, 'Poem', 'Neat columns of verse share the sky with the mountain.'),
], ['Cleveland Museum of Art: Lonely Temple in Autumn Mountains', 'https://clevelandart.org/art/1976.151'])
A('CMA79581', 'Bodhidharma', 'A bearded, wide eyed monk rises from a few broad strokes of robe.\nBodhidharma, who carried Zen teaching from India to China, was a favourite subject of Japanese temple painters. This portrait, attributed to Unkei Eii, combines a finely drawn face with a bold outline for the body, which suggests intense inner concentration.', [
    sp(0.471, 0.593, 0.07, 'Fierce gaze', 'Round staring eyes and heavy brows fix the viewer with real force.'),
    sp(0.472, 0.835, 0.08, 'Robe', 'Thick black lines sweep around the hidden hands and folded arms.'),
    sp(0.584, 0.146, 0.08, 'Inscription', 'A verse in small characters hangs above the head of the bearded monk.'),
], ['Cleveland Museum of Art: Bodhidharma', 'https://clevelandart.org/art/2015.472'])
A('CMA157150', 'Welcoming Descent of Amida Buddha', 'A golden Buddha stands on lotus flowers against a deep blue ground.\nAmida was believed to come at the moment of death to lead believers to the Pure Land. Japanese painters of the Kamakura period made such images to be set before the dying, with the gilded figure glowing out of the dark.', [
    sp(0.505, 0.355, 0.06, 'Golden face', 'Lowered eyes look down toward the one being welcomed by the faithful.'),
    sp(0.484, 0.23, 0.09, 'Halo', 'Fine rings of gold surround the head like a soft lamp.'),
    sp(0.505, 0.803, 0.08, 'Lotus and cloud', 'Flowers underfoot carry the figure down from paradise to the believer.'),
], ['Cleveland Museum of Art: Welcoming Descent of Amida Buddha', 'https://clevelandart.org/art/1993.42'])
A('CMA170876', 'Jesus among the Doctors', 'A haloed youth kneels in a garden pavilion while a crowd presses around.\nMir Kalan Khan, who worked in Lucknow in the eighteenth century, adapts a European print of the young Jesus in the Temple to the Mughal page. Domed architecture, a fountain and a richly flowered border turn the scene into something new.', [
    sp(0.487, 0.553, 0.07, 'The young Jesus', 'In blue with a halo, he kneels at the centre of attention.'),
    sp(0.252, 0.428, 0.07, 'Seated reader', 'An elderly teacher studies a sheet from a raised seat.'),
    sp(0.504, 0.814, 0.07, 'Fountain garden', 'A basin and flowering trees fill the foreground of the painted scene.'),
], ['Cleveland Museum of Art: Jesus among the Doctors', 'https://clevelandart.org/art/2013.346'])
A('CMA97502', 'Portrait of Mirza Muizz', 'A Mughal courtier stands in profile in a long green coat over a white robe.\nFormal full length portraits against a plain ground were a specialty of Mughal court painters. The name written at the top identifies the sitter, while the dagger, sash and yellow shoes show rank and elegance.', [
    sp(0.55, 0.386, 0.06, 'Profile', 'A red turban crowns the carefully drawn bearded face and reddish hair line.'),
    sp(0.653, 0.563, 0.06, 'Dagger and hands', 'Clasped hands rest near the weapon tucked at the waist of the portrait.'),
    sp(0.567, 0.054, 0.08, 'Name', 'Script along the top edge says who is pictured here.'),
], ['Cleveland Museum of Art: Portrait of Mirza Muizz', 'https://clevelandart.org/art/1917.1067'])
A('CMA314129', 'A Couple in Their Chamber at Early Morning', 'A man stretches as he wakes while a woman kneels to speak to him.\nThe page gives the musical mode Vigadha, a son of Shri Raga, the form of a morning scene. It comes from the Pahari hills of northern India around 1700, where painters loved flat fields of strong red and yellow.', [
    sp(0.334, 0.602, 0.07, 'Stretching man', 'Arms raised over his head, he shakes off sleep in bright orange dress.'),
    sp(0.799, 0.715, 0.07, 'Kneeling woman', 'She lifts one hand as if to catch his attention of the house front.'),
    sp(0.432, 0.221, 0.1, 'Upper storey', 'Niches with bottles and rolled curtains crown the painted house.'),
], ['Cleveland Museum of Art: A Couple in Their Chamber at Early Morning', 'https://clevelandart.org/art/2018.88'])
A('CMA314436', 'Three Musicians before a King', 'A king sits beneath a canopy and listens to two sages and a drummer.\nThis page stands for Shri Raga, one of the chief musical modes of India. Painted in Malwa around 1650, it uses a strict palace frame, bright red panel and black sky to set the players and their royal listener in a timeless court.', [
    sp(0.445, 0.729, 0.07, 'Blue sage', 'He plays a long stringed instrument before the throne of the king.'),
    sp(0.656, 0.605, 0.07, 'Listening king', 'Seated with a band about the legs, the ruler pays close attention.'),
    sp(0.263, 0.689, 0.07, 'Drummer', 'A standing player beats a barrel shaped drum with both hands.'),
], ['Cleveland Museum of Art: Three Musicians before a King', 'https://clevelandart.org/art/2018.131'])
A('CMA152325', 'A Lady and Her Confidante', 'Two women talk on a lawn beside a great white palace.\nPainted in Kishangarh in Rajasthan around 1800, the page gives much of its space to terraces, awnings and ranks of arched windows. The lady sits on a low platform while her companion leans in, gesturing as if to give advice.', [
    sp(0.775, 0.835, 0.07, 'Lady on the seat', 'In pink, she holds herself still and listens with great poise.'),
    sp(0.548, 0.835, 0.06, 'Confidante', 'Kneeling in yellow, she raises a hand to make her point.'),
    sp(0.508, 0.376, 0.14, 'White palace', "Balconies and striped awnings are drawn with a ruler's care."),
], ['Cleveland Museum of Art: A Lady and Her Confidante', 'https://clevelandart.org/art/1985.187'])
A('CMA314444', 'A Heroine and Her Paramour, Malavi Ragini', 'Two scenes are stacked one above the other: a lady attended indoors and lovers in a garden.\nThe page personifies the musical mode Malavi and was painted in Mewar around 1695. Dancers and musicians surround the couple with his garland, while peacocks and a sun with a human face look on from above.', [
    sp(0.601, 0.461, 0.08, 'Royal lady', 'Attendants wait on her outside the bed chamber in the upper scene.'),
    sp(0.619, 0.715, 0.07, 'The couple', 'The noble holds his companion close and offers flowers to his beloved.'),
    sp(0.77, 0.063, 0.05, 'Sun with a face', 'A golden disc watches the whole scene from the upper corner.'),
], ['Cleveland Museum of Art: A Heroine and Her Paramour, Malavi Ragini', 'https://clevelandart.org/art/2018.139'])
A('CMA154764', 'Devagandhara Ragini, an Ascetic in Retreat', 'A thin ascetic sits outside a white shrine while lions, deer and birds rest nearby.\nPaintings of musical modes often set a mood with landscape. For Devagandhara an artist of the Bundi and Kota school around 1760 shows a holy life so peaceful that wild and gentle animals lie together without fear.', [
    sp(0.607, 0.700, 0.05, 'Ascetic', 'With matted hair and a lean body, the holy man meditates.'),
    sp(0.217, 0.803, 0.09, 'Resting lion', 'A white lion lies calmly in the foreground of the painted page.'),
    sp(0.633, 0.340, 0.1, 'Shrine', 'A small domed building with a dark doorway marks the retreat.'),
], ['Cleveland Museum of Art: Devagandhara Ragini, an Ascetic in Retreat', 'https://clevelandart.org/art/1989.341'])
A('CMA314452', 'Maharana Ari Singh II and His Consort', 'A Mewar ruler walks hand in hand with his beloved across a white terrace.\nAri Singh reigned from 1761 to 1773, and the golden halo marks royal rank. Attendants carry a sunshade and fan, a golden chamber waits behind, and a band of dark trees and deep blue sky closes the scene.', [
    sp(0.473, 0.658, 0.07, 'Royal couple', 'The haloed ruler and his consort stroll side by side.'),
    sp(0.452, 0.348, 0.11, 'Golden chamber', 'A tilted pavilion with arched panels stands open for them.'),
    sp(0.264, 0.772, 0.05, 'Attendant', 'A woman follows holding a round sunshade behind the pair.'),
], ['Cleveland Museum of Art: Maharana Ari Singh II and His Consort', 'https://clevelandart.org/art/2018.147'])
A('CMA314485', 'Krishna and Consort on a Palace Balcony', 'Blue skinned Krishna sits with his beloved above a crowd of musicians at dawn.\nThis page from Kota illustrates a son of the musical mode Bhairav and was painted around 1770. Horns and clapping rise from below, a guard tells his beads, and a thin moon still hangs in the rosy morning sky.', [
    sp(0.589, 0.419, 0.06, 'Krishna and consort', 'The pair look down from the high covered balcony beside each other.'),
    sp(0.359, 0.584, 0.08, 'Musicians', 'Players lift horns and beat time beneath them for the divine couple.'),
    sp(0.649, 0.737, 0.05, 'Guard', 'He sits at ease by the door with a rosary.'),
], ['Cleveland Museum of Art: Krishna and Consort on a Palace Balcony', 'https://clevelandart.org/art/2018.179'])
A('CMA125460', "A Noble of Shah Jahan's Court", 'A nobleman stands in profile holding a staff and a round shield.\nThe lightly tinted drawing dates from the 1640s and is set into an album page sprinkled with golden flowers. Mughal painters made many such portraits, recording the courtiers of Shah Jahan with careful line and restraint. The plain ground sets off the pose.', [
    sp(0.406, 0.344, 0.06, 'Face and turban', 'Fine strokes model the features under a wrapped headcloth of the noble.'),
    sp(0.516, 0.647, 0.07, 'Shield', 'A large round shield hangs at the side of the standing man.'),
    sp(0.125, 0.125, 0.09, 'Flowered border', 'Gold blossoms scatter over the blue green page of the album page.'),
], ["Cleveland Museum of Art: A Noble of Shah Jahan's Court", 'https://clevelandart.org/art/1947.4'])
A('CMA124017', 'Rooster', 'A white and grey cock stands tall on a flat green ground.\nThe Mughal emperor Jahangir asked court artists to paint remarkable birds and animals as truly as they could. With its sharp beak, spurred feet and fierce eye, this one may have been a champion fighter, painted around 1620.', [
    sp(0.37, 0.386, 0.05, 'Head', 'A red comb and bright eye give the bird a proud air.'),
    sp(0.416, 0.543, 0.08, 'Plumage', 'Flecks and fine lines describe each white and grey feather.'),
    sp(0.355, 0.699, 0.07, 'Spurred feet', 'One foot lifts in a strutting step across the green ground.'),
], ['Cleveland Museum of Art: Rooster', 'https://clevelandart.org/art/1944.501'])
A('CMA143304', 'The Heroine Who Is Faithfully Loved', 'A lady leans on a red cushion and confides in her friend while her husband waits outside.\nThe page illustrates the Rasamanjari, a Sanskrit poem that sorts heroines by their moods in love. She longs for him yet holds back, and he remains patient and devoted. It was painted in the hills of northern India around 1710.', [
    sp(0.325, 0.587, 0.07, 'The heroine', 'Seated against the cushion, she speaks of her feelings to her friend.'),
    sp(0.58, 0.573, 0.07, 'Her friend', 'The confidante listens closely from across the carpet beside her seat.'),
    sp(0.834, 0.559, 0.09, 'Waiting husband', 'He stands outside holding a long white scarf for a kind word.'),
], ['Cleveland Museum of Art: The Heroine Who Is Faithfully Loved', 'https://clevelandart.org/art/1967.239'])
A('CMA167579', 'Portrait of a Prince with a Hawk', 'A young prince in white stands behind a low parapet, a hawk on his gloved hand.\nThis eighteenth century Mughal portrait sits small within a broad border of faint gold flowers. The plumed turban, pearls and fine sash proclaim high birth, and hawking was a favourite royal sport. The dark backdrop sharpens the figure.', [
    sp(0.422, 0.481, 0.05, 'The hawk', 'The white bird perches calmly on the raised glove of its young owner.'),
    sp(0.516, 0.438, 0.05, 'Prince', 'A clear profile is topped by a feathered turban against the dark ground.'),
    sp(0.491, 0.668, 0.07, 'Parapet and flowers', 'A carved rail and blossoms close the foreground of the small picture.'),
], ['Cleveland Museum of Art: Portrait of a Prince with a Hawk', 'https://clevelandart.org/art/2009.316'])
A('CMA314472', 'Woman Feeding Deer, Todi Ragini', 'A woman carrying a lute offers grass to deer in a flowering wood.\nTodi is a musical mode imagined as a young woman whose playing draws the deer to her. This page from Amber, painted around 1610, sets her orange skirt and sheer sari against dark round trees and a bright sky.', [
    sp(0.542, 0.638, 0.06, 'The musician', 'She turns to the left and holds out a tuft of grass.'),
    sp(0.28, 0.71, 0.08, 'Deer', 'The graceful animals come forward without any fear or threat of harm.'),
    sp(0.254, 0.23, 0.11, 'Dark trees', 'Dense crowns of leaves shelter the clearing on every side.'),
], ['Cleveland Museum of Art: Woman Feeding Deer, Todi Ragini', 'https://clevelandart.org/art/2018.167'])
A('CMA154338', 'Vairochana as Vajrasattva', 'A golden Buddha in a jewelled crown sits enthroned among rows of smaller deities.\nThis Tibetan painting of the later twelfth century shows Vairochana, the gesture of the hands signifying supreme awakening. A small ritual thunderbolt rests on the raised finger, linking the figure with Vajrasattva. The colours remain warm and deep.', [
    sp(0.474, 0.207, 0.07, 'Crowned face', 'A tall diadem frames the calm golden features of the seated figure.'),
    sp(0.495, 0.469, 0.06, 'Hand gesture', 'One hand grasps the raised finger of the other just below the chest.'),
    sp(0.608, 0.897, 0.11, 'Lower row', 'Small figures in red niches line the base of the whole painting.'),
], ['Cleveland Museum of Art: Vairochana as Vajrasattva', 'https://clevelandart.org/art/1989.104'])
A('CMA169359', 'Vivacha Ragaputra', 'A nobleman sits on a low platform in a yellow field while attendants wait on him.\nThe page represents Vivacha, one of the sons in a family of musical modes. Painted in the Himachal hills in the early eighteenth century, it uses pure flat colour, a red border and one rounded tree to striking effect.', [
    sp(0.551, 0.48, 0.07, 'Seated lord', 'Resting on a bolster, he extends a hand as he speaks.'),
    sp(0.776, 0.344, 0.06, 'Fly whisk', 'A servant waves a whisk above his head to cool his master.'),
    sp(0.226, 0.689, 0.07, 'Kneeling man', 'A bearded figure holds sticks beneath the tree close beside the seat.'),
], ['Cleveland Museum of Art: Vivacha Ragaputra', 'https://clevelandart.org/art/2011.214'])
A('CMA314499', 'Shri Raga', 'A royal couple share wine as a musician and a horse headed player perform for them.\nThe page from Bikaner, dated 1695, was made for a series marking Diwali. The second player is Tumbaru, a divine musician thought to bring the kingdom prosperity, and the ideal king is given the likeness of the reigning ruler.', [
    sp(0.603, 0.689, 0.09, 'Royal couple', 'They lean together on a carpet, holding the wine while listening to music.'),
    sp(0.226, 0.803, 0.08, 'Musicians', 'Kneeling on the grass, they play vina and cymbals for the royal pair.'),
    sp(0.648, 0.209, 0.11, 'Red awning', 'A bright canopy shades the chamber and its bed over the seated couple.'),
], ['Cleveland Museum of Art: Shri Raga', 'https://clevelandart.org/art/2018.193'])
A('CMA314433', 'Rama, Sita and Lakshmana Visit a Sage', 'The exiled prince Rama, blue skinned and carrying a bow, bows to a hermit at his door.\nThis page from a Ramayana painted in Malwa around 1650 shows Rama with Sita and Lakshmana during their years in the forest. The hermitage looks surprisingly rich, with marble inlay and a golden arched window.', [
    sp(0.27, 0.584, 0.07, 'Rama', 'He leans forward respectfully with bow in hand toward the holy man.'),
    sp(0.466, 0.563, 0.06, 'The sage', 'Hands folded, the holy man welcomes the travellers to his hermitage.'),
    sp(0.761, 0.605, 0.1, 'Hermitage', 'A yellow arch and niches with vessels fill the right side.'),
], ['Cleveland Museum of Art: Rama, Sita and Lakshmana Visit a Sage', 'https://clevelandart.org/art/2018.129'])
A('CMA124169', 'Portrait of Raja Bikramajit', "A nobleman stands on a turquoise ground, hands resting on a sword.\nThe Mughal portrait of about 1620 identifies Raja Bikramajit, shown in profile in a sheer white robe, yellow shawl and red turban. Its album border of naturalistic flowers reflects the court's love of close observation. The plain ground keeps the sitter clear.", [
    sp(0.648, 0.368, 0.05, 'Profile', 'The bearded face turns sharply to the right beneath the red turban.'),
    sp(0.603, 0.489, 0.08, 'Shawl and sword', 'A golden wrap falls over the hands on the hilt.'),
    sp(0.197, 0.209, 0.1, 'Flower border', 'Irises and other blooms are painted one by one with great care.'),
], ['Cleveland Museum of Art: Portrait of Raja Bikramajit', 'https://clevelandart.org/art/1945.170'])
A('CMA314464', 'Woman Addressing a Peacock, Gujari Ragini', 'A woman with a vina sits outside her chamber and turns to a displaying peacock.\nGujari is a musical mode imagined as a woman singing of her beloved while they are apart. Her song has drawn the bird to dance, two yellow birds take wing, and a red border frames the Rajasthani page of about 1680.', [
    sp(0.514, 0.616, 0.07, 'The singer', 'Holding the vina, she reaches out toward the bird as it dances.'),
    sp(0.765, 0.668, 0.06, 'Peacock', 'With its tail fanned, the male dances to her tune.'),
    sp(0.752, 0.25, 0.08, 'Plantain tree', 'Broad pale leaves rise behind the garden wall and frame the pavilion.'),
], ['Cleveland Museum of Art: Woman Addressing a Peacock, Gujari Ragini', 'https://clevelandart.org/art/2018.159'])

# Batch 219: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA79571', 'Cliffs above a Misty River', 'Sharp peaks and a thin waterfall rise above a river where boats drift past thatched houses and leaning pines.\nThe Japanese painter Judō worked in the sixteenth century, following Chinese models of ink landscape. Bands of mist divide the busy shore from the heights, so the eye climbs upward in slow stages.', [
    sp(0.077, 0.474, 0.06, 'Waterfall', 'A narrow white fall drops between dark rocks on the left side.'),
    sp(0.414, 0.620, 0.07, 'Band of mist', 'Soft pale vapour separates the foreground from the towering cliffs above.'),
    sp(0.342, 0.761, 0.04, 'Leaning pine', 'A crooked trunk reaches out over the water near the lower houses.'),
], ['Cleveland Museum of Art: Cliffs above a Misty River', 'https://clevelandart.org/art/2015.461'])
A('CMA152437', 'Landscape with Boaters', 'A boat full of people pushes off from a rocky shore toward a walled town, a pagoda and far blue hills.\nKimura Kenkadō, a scholar and collector of Osaka, imagined a Chinese scene here around 1800. He used colour very sparingly to tell one kind of tree from another, leaving much of the paper bare for water.', [
    sp(0.182, 0.918, 0.06, 'Boaters', 'A small group sets out across the open water from the shore.'),
    sp(0.124, 0.361, 0.05, 'Pagoda', 'A slim tower crowns a steep peak above the middle distance.'),
    sp(0.657, 0.692, 0.09, 'Pines', 'Tall trees with flat tufted crowns stand on the near bank.'),
], ['Cleveland Museum of Art: Landscape with Boaters', 'https://clevelandart.org/art/1985.265'])
A('CMA160680', 'Monkeys on a Rock Ledge', 'Two monkeys rest on a rocky ledge while one reaches up to pull at a leafy branch.\nMori Sosen was famous in Japan for his monkeys, which he studied closely from life. Feathery, soft brushwork gives their fur real warmth, in contrast with the firm dark strokes of the twisting tree.', [
    sp(0.518, 0.554, 0.08, 'Reaching monkey', 'One animal stretches a long arm up toward the leaves overhead.'),
    sp(0.289, 0.734, 0.09, 'Resting companion', 'The second monkey crouches, its back turned in a soft mass of fur.'),
    sp(0.510, 0.226, 0.1, 'Twisting branches', 'Knotted branches and scattered leaves spread across the upper part of the silk.'),
], ['Cleveland Museum of Art: Monkeys on a Rock Ledge', 'https://clevelandart.org/art/1998.425.2'])
A('CMA448459', 'Pomegranate', 'A ripe pomegranate has burst open on its twig, showing clusters of pink seeds among green leaves.\nTsubaki Chinzan painted this album leaf in 1841. Colour is laid on softly without hard outlines, a manner he used to give fruit and flowers a fresh, moist look against the warm silk.', [
    sp(0.489, 0.633, 0.06, 'Open fruit', 'Split skin reveals tightly packed seeds painted in bright rosy tones.'),
    sp(0.458, 0.200, 0.05, 'Leaves', 'Blue green leaves with fine veins curl from the slender twig above.'),
    sp(0.114, 0.916, 0.05, 'Lower stem', 'A leaf and twig trail below the heavy fruit and balance it.'),
], ['Cleveland Museum of Art: Pomegranate', 'https://clevelandart.org/art/1976.56.d'])
A('CMA156866', 'Minamoto no Nakakuni Visits Lady Kogō', 'A pale moon hangs over dark hills and drifting mist, while autumn plants stand beside the quiet ground below.\nKiyohara Yukinobu, one of the best known women painters of early modern Japan, made this as one part of a set of three scrolls. The wide empty silk suggests the stillness of a night search.', [
    sp(0.464, 0.310, 0.04, 'Moon', 'A round pale disc glows softly high in the evening sky.'),
    sp(0.351, 0.523, 0.08, 'Hills', 'Dark rounded summits float above a soft bank of low mist.'),
    sp(0.277, 0.884, 0.08, 'Autumn plants', 'Small flowering stems rise from the ground near the lower edge.'),
], ['Cleveland Museum of Art: Minamoto no Nakakuni Visits Lady Kogō', 'https://clevelandart.org/art/1992.77.2'])
A('CMA161888', 'Bird on a Lotus Bud', "A small dark bird perches on top of a slender lotus stem that bends under its weight.\nKano Tan'yū, head of the leading official school of painting in seventeenth century Japan, needed only a few strokes here. The tall narrow scroll is left almost empty, which makes the little bird seem alert and alone.", [
    sp(0.415, 0.567, 0.06, 'Bird', 'A sleek dark bird sits upright with its long tail pointing down.'),
    sp(0.438, 0.651, 0.04, 'Lotus bud', 'A soft grey bud serves as a perch at the top of the stalk.'),
    sp(0.110, 0.437, 0.05, 'Seal', 'A red seal and signature mark the empty paper on the left.'),
], ['Cleveland Museum of Art: Bird on a Lotus Bud', 'https://clevelandart.org/art/2001.165'])
A('CMA156870', 'Sparrows on Blossoming Plum', "Two sparrows perch close together on an old plum trunk that sends thin flowering twigs across the silk.\nThis scroll of 1661, attributed to Kano Tan'yū, was one of a set of three. Heavy wet strokes model the trunk, while fine lines and small blossoms promise the coming of spring.", [
    sp(0.447, 0.477, 0.06, 'Sparrows', 'The pair huddle side by side among the first white blossoms.'),
    sp(0.530, 0.818, 0.1, 'Old trunk', 'A rough, mossy limb rises diagonally from the lower edge.'),
    sp(0.392, 0.338, 0.07, 'Blossoms', 'Small open flowers dot the angular twigs that reach leftward.'),
], ['Cleveland Museum of Art: Sparrows on Blossoming Plum', 'https://clevelandart.org/art/1992.80.1'])
A('CMA151338', 'Fish and Rock', 'Two slender fish glide through shallow water beside a dark, jagged rock painted in broad washes.\nThe Japanese painter Rinkyo made this scroll around the late sixteenth or early seventeenth century as one of a pair. The bare upper paper lets the small scene below feel deep, cool and silent.', [
    sp(0.723, 0.782, 0.05, 'Upper fish', 'One fish turns downward with its body curved like a brush stroke.'),
    sp(0.353, 0.694, 0.09, 'Rock', 'Layered ink washes and dots build a craggy outcrop in the stream.'),
    sp(0.081, 0.412, 0.04, 'Seal', 'A square red seal stands out against the pale ink ground.'),
], ['Cleveland Museum of Art: Fish and Rock', 'https://clevelandart.org/art/1983.186.1'])
A('CMA128950', 'White-Robed Kannon', 'A figure in flowing robes sits at ease on a rock above rippling water, ringed by a faint halo.\nKannon, the Buddhist embodiment of mercy, is drawn here in ink alone around 1200. The sketch comes from the Kōzan-ji temple in Kyoto, and its quick, varied lines suit the plain taste of early Zen.', [
    sp(0.542, 0.416, 0.06, 'Face', 'Calm lowered eyes and a tall crown give the deity gentle dignity.'),
    sp(0.542, 0.226, 0.1, 'Halo', 'A single thin circle surrounds the head and shoulders in pale ink.'),
    sp(0.377, 0.692, 0.08, 'Rock seat', 'Thick, swift strokes describe the craggy stone beside the water.'),
], ['Cleveland Museum of Art: White-Robed Kannon', 'https://clevelandart.org/art/1951.540'])
A('CMA79568', 'Sparrows and Bamboo', 'Two sparrows balance on a bending stem of bamboo beside several columns of flowing poetry.\nShiken Saidō was a Zen monk trained in Kyoto who also designed a temple garden. His ink birds are plump and watchful, and the large empty ground gives the written lines equal space with the picture.', [
    sp(0.189, 0.571, 0.07, 'Nearer bird', 'A round sparrow grips the stem and looks toward the writing.'),
    sp(0.087, 0.447, 0.06, 'Second bird', 'Its companion rests just above with its head turned away.'),
    sp(0.797, 0.295, 0.1, 'Poem', 'Vertical columns of brushed characters fill the right side of the sheet.'),
], ['Cleveland Museum of Art: Sparrows and Bamboo', 'https://clevelandart.org/art/2015.457'])
A('CMA79931', 'Bamboo and Plum', 'White plum blossoms open along a twisting old trunk that rises among upright stems of bamboo.\nSesson Shūkei, a painter and monk of the sixteenth century, made this as one side of a set of three, flanking a figure of the demon queller Zhong Kui. It was suited to the new year.', [
    sp(0.348, 0.415, 0.08, 'White blossoms', 'Pale flowers cluster on the thin shoots that climb upward.'),
    sp(0.579, 0.692, 0.08, 'Old trunk', 'A gnarled limb bends sharply and carries a dark hollow.'),
    sp(0.671, 0.118, 0.1, 'Bamboo leaves', 'Crisp pointed leaves hang in loose groups near the top.'),
], ['Cleveland Museum of Art: Bamboo and Plum', 'https://clevelandart.org/art/2015.503'])
A('CMA133024', 'Lonely Temple and Towering Cliff', 'A tall pillar of rock rises from the mist above a cluster of pines and temple roofs, with verses above.\nThis ink painting of about 1480 comes from the circle of Kenkō Shōkei, a monk painter of eastern Japan. Most of the paper is left open, joining water, sky and distance.', [
    sp(0.642, 0.553, 0.06, 'Cliff', 'A sheer column of stone towers over the trees on the right.'),
    sp(0.729, 0.776, 0.08, 'Mist', 'Unpainted paper and faint washes suggest water stretching into haze.'),
    sp(0.526, 0.172, 0.09, 'Inscriptions', 'Lines of poetry and red seals occupy the top of the scroll.'),
], ['Cleveland Museum of Art: Lonely Temple and Towering Cliff', 'https://clevelandart.org/art/1955.45'])
A('CMA164624', 'Su Shi and Pan Lang', 'Across two folding screens, scholars travel on foot and by donkey through a wide, quiet landscape.\nUnkoku Tōgan painted this pair in the early seventeenth century. The subjects are Su Shi and Pan Lang, Chinese poets of the Song era and earlier who were both banished by their rulers. Their journeys carry the mood.', [
    sp(0.407, 0.233, 0.07, 'Poet in a broad hat', 'A robed traveller stands under a tree beside a loaded donkey.'),
    sp(0.58, 0.759, 0.07, 'Rider', 'A figure sits backward on the mount and looks at the scenery.'),
    sp(0.732, 0.864, 0.05, 'Attendant', 'A small servant leads the way with a stick in hand.'),
], ['Cleveland Museum of Art: Su Shi and Pan Lang', 'https://clevelandart.org/art/2006.135'])
A('CMA149660', 'Landscape with a Distant Temple', 'Steep pinnacles rise above a wooded hill crossed by a winding path, with water lying beyond.\nThis unsigned Japanese ink painting of the seventeenth century invites the viewer to follow a traveller down from the temple buildings above. Dense dark strokes near the base give way to faint washes in the heights.', [
    sp(0.449, 0.166, 0.09, 'Peaks', 'Pale columns of rock stand high in the misty distance.'),
    sp(0.347, 0.497, 0.08, 'Temple roofs', 'Several small buildings nestle among the trees on the crest.'),
    sp(0.628, 0.775, 0.08, 'Path', 'A stepped trail winds down the slope toward the foreground.'),
], ['Cleveland Museum of Art: Landscape with a Distant Temple', 'https://clevelandart.org/art/1979.52'])
A('CMA127046', 'Monkey Hanging on to a Branch', 'A young monkey stretches out on a bank and tugs at a branch loaded with small dark berries.\nMori Sosen painted this in 1780. Broad soft washes create the thick fur with very few outlines, while the face and the leaves are touched in with careful detail, making the moment lively and funny.', [
    sp(0.361, 0.543, 0.07, 'Face', 'Bright eyes and a pink muzzle peer up toward the fruit.'),
    sp(0.305, 0.245, 0.09, 'Berries', 'Dark fruit and curling leaves hang along the thin twigs.'),
    sp(0.827, 0.723, 0.05, 'Outstretched foot', 'A dark paw sticks out to the right as the animal balances.'),
], ['Cleveland Museum of Art: Monkey Hanging on to a Branch', 'https://clevelandart.org/art/1949.381'])
A('CMA98293', 'Dancing Courtesan', 'A woman in layered robes patterned with large flowers bends gracefully with her head tilted to one side.\nKaigetsudō Doshin worked in an Edo studio known for images of high ranking courtesans of the Yoshiwara district. Bold black outlines and flat rich colour show off the fashion as much as the sitter.', [
    sp(0.271, 0.243, 0.05, 'Face', 'A small calm face with black swept hair leans toward the shoulder.'),
    sp(0.705, 0.607, 0.07, 'Flower pattern', 'Large blue blossoms scatter over the pale and brown cloth.'),
    sp(0.745, 0.898, 0.05, 'Hem', 'Trailing red and white edges curl around the unseen feet.'),
], ['Cleveland Museum of Art: Dancing Courtesan', 'https://clevelandart.org/art/1917.97'])
A('CMA152425', 'Courtesan beneath Cherry Blossoms', 'A woman holding her long robes walks beneath a flowering cherry tree on a soft spring day.\nIkeda Eisen, best known for woodblock prints of fashionable women, painted this scroll in the early to mid nineteenth century. The dark patterned kimono and red underlayer stand out against the pale blossom and sky.', [
    sp(0.485, 0.390, 0.05, 'Hair ornaments', 'Several long pins fan out from the tall, glossy coiffure.'),
    sp(0.547, 0.173, 0.1, 'Cherry blossom', 'Clusters of white flowers spread overhead from a leaning trunk.'),
    sp(0.487, 0.734, 0.07, 'Robes', 'A lifted fold shows bright red fabric beneath the dark kimono.'),
], ['Cleveland Museum of Art: Courtesan beneath Cherry Blossoms', 'https://clevelandart.org/art/1985.253'])
A('CMA140324', 'Winter Landscape by Moonlight', 'Snowy peaks, pines and pavilions give way to a broad expanse of water under a faint moon.\nThis unsigned Japanese screen of the sixteenth century belongs to a pair. It shows the influence of Chinese ink painting, and its wide blank passages make the cold night feel very large. The scale dwarfs every human presence.', [
    sp(0.206, 0.434, 0.07, 'Snow peaks', 'White mountains are formed by leaving the paper bare against grey sky.'),
    sp(0.379, 0.680, 0.07, 'Pavilion', 'Buildings and trees gather on a rocky point above the water.'),
    sp(0.485, 0.432, 0.02, 'Moon', 'A small pale disc shines quietly over the distant shore.'),
], ['Cleveland Museum of Art: Winter Landscape by Moonlight', 'https://clevelandart.org/art/1964.279.2'])
A('CMA448491', 'Autumn Cliffs beside the River', 'Bare trees cling to a steep bank above a river, with a small pavilion raised on posts below.\nYoshitsugu Haizan painted this album leaf in the late nineteenth or early twentieth century. Loose ink, touches of soft colour and bold calligraphy share the page with an easy freedom. The mood is calm and open.', [
    sp(0.841, 0.852, 0.08, 'Pavilion', 'A stilted building overlooks the water at the lower right.'),
    sp(0.769, 0.382, 0.1, 'Cliff trees', 'Dark twigs bristle along the slope that climbs to the right.'),
    sp(0.137, 0.199, 0.09, 'Inscription', 'Large vigorous characters and a signature fill the upper left.'),
], ['Cleveland Museum of Art: Autumn Cliffs beside the River', 'https://clevelandart.org/art/1997.247.l'])
A('CMA152854', 'Wagtails and Narcissus', 'Two long tailed wagtails stand on a rock in shallow water beneath flowering narcissus.\nThe painter Eison worked in Japan in the middle of the sixteenth century. Crisp dark feathers, pale petals and sweeping leaf strokes are arranged with economy, giving a quiet sense of late winter turning to spring.', [
    sp(0.395, 0.664, 0.08, 'Wagtails', 'The two birds bend and watch the water from their rocky perch.'),
    sp(0.772, 0.083, 0.09, 'Narcissus', 'Pale blossoms nod above long, slender blades of dark leaves.'),
    sp(0.521, 0.842, 0.1, 'Rock', 'Broad wet washes shape the stone where the birds rest.'),
], ['Cleveland Museum of Art: Wagtails and Narcissus', 'https://clevelandart.org/art/1985.90'])
A('CMA156790', 'Turtle in a Lotus Pond', 'A turtle lifts its head toward a large fallen lotus leaf on an otherwise empty sheet.\nThis unsigned Japanese painting of the eighteenth century uses ink with great restraint. The broad veined leaf and the small patient animal are set low down, leaving the spotted paper to stand for still water and air.', [
    sp(0.579, 0.611, 0.07, 'Turtle', 'The animal stretches its neck upward as if looking ahead.'),
    sp(0.272, 0.750, 0.11, 'Lotus leaf', 'Radiating veins spread across the wide, curled and drooping leaf.'),
    sp(0.737, 0.237, 0.1, 'Open space', 'A large plain area gives the little scene room to breathe.'),
], ['Cleveland Museum of Art: Turtle in a Lotus Pond', 'https://clevelandart.org/art/1992.384'])
A('CMA153354', 'Ten Thousand Bamboos in Mist and Rain', 'Clumps of bamboo and a tall rounded peak fade in and out of damp haze around a half hidden house.\nZhai Dakun painted this album leaf in 1775. Blurred ink on warm silk captures the look of rainy weather, so that forms seem to surface and sink as one looks.', [
    sp(0.366, 0.25, 0.09, 'Peak', 'A soft rounded summit looms faintly behind the drifting mist.'),
    sp(0.501, 0.49, 0.08, 'Hidden house', 'The outlines of a roof and frame show dimly through the haze.'),
    sp(0.786, 0.459, 0.09, 'Bamboo', 'Dense clusters of short strokes suggest wet leaves bending together.'),
], ['Cleveland Museum of Art: Ten Thousand Bamboos in Mist and Rain', 'https://clevelandart.org/art/1986.49.6'])
A('CMA160740', 'Fushan Monastery', 'Tall pines shelter a red walled temple on a hilltop above fields, streams and distant water.\nSong Xu painted this album leaf around 1588 as part of a series of scenic places around Lake Tai. It reflects a growing appetite in his day for visiting and picturing famous local sites.', [
    sp(0.513, 0.450, 0.06, 'Temple', 'Reddish walls and grey roofs sit among the pine trunks.'),
    sp(0.534, 0.326, 0.1, 'Pines', 'A crown of dark green branches rises above the hill.'),
    sp(0.861, 0.236, 0.09, 'Inscription', 'The place name and a short account are written at upper right.'),
], ['Cleveland Museum of Art: Fushan Monastery', 'https://clevelandart.org/art/1998.78.8'])
A('CMA95206', 'Tall Peaks above a Mountain Stream', 'Towering ridges rise in soft folds above mist, a winding stream and a small waterside pavilion.\nRen Yu painted this hanging scroll in 1892 as one of a set of four seasons. He was the youngest and most unusual of the Four Rens, a family of painters well known in Shanghai.', [
    sp(0.520, 0.173, 0.1, 'Summit', 'The highest mass of rock curls upward near the top.'),
    sp(0.440, 0.491, 0.09, 'Mist', 'White haze divides the near hills from the peaks behind.'),
    sp(0.796, 0.895, 0.07, 'Pavilion', "A small building with railings waits at the water's edge."),
], ['Cleveland Museum of Art: Tall Peaks above a Mountain Stream', 'https://clevelandart.org/art/1915.97.1'])
A('CMA161025', 'Wild Geese among Reeds in Snow', 'Several geese gather among frosted reeds on a cold shore while another flies in above them.\nBian Shoumin, a painter of the early eighteenth century, was known for wild geese. To Chinese scholars these migrating birds called up autumn, partings and longing, moods that the pale washes reinforce. The cold is almost felt.', [
    sp(0.259, 0.732, 0.08, 'Resting geese', 'A close group feeds and watches at the edge of the water.'),
    sp(0.749, 0.168, 0.06, 'Flying goose', 'A single bird descends toward the others from the upper right.'),
    sp(0.147, 0.225, 0.08, 'Poem', 'Columns of writing with red seals stand at the upper left.'),
], ['Cleveland Museum of Art: Wild Geese among Reeds in Snow', 'https://clevelandart.org/art/1999.260.l'])
A('CMA132923', 'Waiting for the Moon', 'A robed figure stands alone among tall trees near a hut, looking up toward a small circle of moon.\nZha Shibiao painted this album leaf in 1684, showing himself at leisure as its title suggests. Dry and wet ink, many bare spaces and a few dotted leaves make an airy evening scene.', [
    sp(0.391, 0.698, 0.06, 'Figure', 'A man in long robes pauses with his head raised.'),
    sp(0.785, 0.073, 0.04, 'Moon', 'A single thin ring of ink marks the rising moon.'),
    sp(0.637, 0.392, 0.1, 'Trees', 'Slender trunks and soft grey crowns frame the open clearing.'),
], ['Cleveland Museum of Art: Waiting for the Moon', 'https://clevelandart.org/art/1955.37.12'])
A('CMA173760', 'Plants and Insects', 'Tall flowering plants grow beside a rock on a sandy bank while butterflies hover nearby.\nThis unsigned Chinese silk painting dates from the Ming dynasty. Careful outlines and soft colour, now darkened with age, record leaves, petals and small creatures with patient attention. The garden feels still and close, as if seen from a low bank on a warm afternoon.', [
    sp(0.279, 0.170, 0.08, 'Red flowers', 'Large ruffled pink blooms crown the tall, upright leafy stems.'),
    sp(0.585, 0.092, 0.06, 'Butterfly', 'A dark winged insect flutters just above the tallest plant.'),
    sp(0.337, 0.627, 0.08, 'Garden rock', 'A pierced, curling stone sits at the base of the stems.'),
], ['Cleveland Museum of Art: Plants and Insects', 'https://clevelandart.org/art/1915.711'])
A('CMA161022', 'Geese Resting by the Water', 'Two geese stand in the shallows and others settle beneath a clump of bending reeds.\nBian Shoumin was admired for his wild geese, which Chinese scholars linked with the sadness of autumn parting. Pale grey washes make sand and water, leaving the dark birds as clear accents. The scene feels hushed.', [
    sp(0.866, 0.600, 0.06, 'Watchful goose', 'One bird raises its head and looks across the water.'),
    sp(0.345, 0.893, 0.07, 'Feeding birds', 'A pair of geese huddle low among the fallen reed stems.'),
    sp(0.448, 0.415, 0.09, 'Reeds', 'Thin arching leaves lean across the centre of the sheet.'),
], ['Cleveland Museum of Art: Geese Resting by the Water', 'https://clevelandart.org/art/1999.260.i'])
A('CMA160739', 'Yellow Dragon Cave', 'Ridges bristling with trees climb to a small pavilion, while two travellers walk a path below.\nSong Xu painted this view around 1588 for an album of scenic places near Lake Tai. Countless dotted touches and rippling contour lines give the rocky hill a restless energy. The path suggests a day spent climbing.', [
    sp(0.213, 0.089, 0.05, 'Pavilion', 'A tiny roofed shelter crowns the ridge on the left.'),
    sp(0.832, 0.860, 0.06, 'Travellers', 'Two walkers make their way up the path at lower right.'),
    sp(0.144, 0.935, 0.06, 'Hut', 'A tiled house stands among pines in the near corner.'),
], ['Cleveland Museum of Art: Yellow Dragon Cave', 'https://clevelandart.org/art/1998.78.7'])
A('CMA314505', 'Asavari Ragini', 'A woman in a skirt of leaves sits among brightly coloured rocks and speaks to a snake as others approach.\nThis Indian page of the early eighteenth century illustrates a musical mode from a Ragamala series, in which melodies are imagined as people and scenes. Orange, pink and green make the wilderness glow.', [
    sp(0.394, 0.503, 0.07, 'Heroine', 'Jewels and a fine veil adorn the woman as she raises her hand.'),
    sp(0.504, 0.433, 0.04, 'Snake', 'A dark cobra rears to face her, charmed by her presence.'),
    sp(0.618, 0.24, 0.09, 'Tree', 'Clusters of leaves and yellow blooms spread above the orange ground.'),
], ['Cleveland Museum of Art: Asavari Ragini', 'https://clevelandart.org/art/2018.199'])
A('CMA113025', 'Head of a Beauty', 'A woman is shown in strict profile with long dark hair, a sheer veil and strings of pearls.\nThis Indian study of about 1750 is drawn mostly in fine grey line with touches of gold and colour. The crisp contour of face and eye follows an ideal of beauty more than an individual likeness.', [
    sp(0.692, 0.48, 0.06, 'Profile eye', 'A long curved eye and arched brow give the face its grace.'),
    sp(0.499, 0.689, 0.08, 'Jewels', 'Ropes of pearls and pendants circle the throat and chest.'),
    sp(0.515, 0.094, 0.08, 'Writing', 'Lines of elegant script run across the top of the sheet.'),
], ['Cleveland Museum of Art: Head of a Beauty', 'https://clevelandart.org/art/1932.117'])
A('CMA136959', 'Pancham Raga', 'A crowned man sits on a low seat inside a red walled pavilion, attended by two women.\nThis Indian page of about 1660 to 1680 pictures a musical mode called Pancham, part of a series that turns melodies into scenes. Flat bright colour and crisp patterns fill the small space.', [
    sp(0.611, 0.637, 0.06, 'Seated prince', 'He lifts a hand as he speaks from his cushioned seat.'),
    sp(0.672, 0.494, 0.05, 'Fly whisk', 'An attendant waves a white tuft of hair above his head.'),
    sp(0.502, 0.241, 0.09, 'Roof', 'A tiled pavilion and white kiosks stand against the dark sky.'),
], ['Cleveland Museum of Art: Pancham Raga', 'https://clevelandart.org/art/1961.43'])
